# ideia
## A junção é um produto filtrado, e a contagem sai de uma soma
Na álgebra relacional, uma **relação** é um conjunto de linhas com as mesmas colunas. A definição mais geral de junção parte do produto cartesiano, que combina cada linha de $R$ com cada linha de $S$, e guarda as combinações em que uma condição vale.

::: definicao Junção com condição
Dadas as tabelas $R$ e $S$ e uma condição $\theta$ sobre as colunas das duas, a junção $R \bowtie_\theta S$ é o conjunto dos pares $(r, s)$, com $r$ em $R$ e $s$ em $S$, para os quais $\theta(r, s)$ é verdadeira. Quando $\theta$ só tem igualdades, ela se chama **equijunção**.
:::

A definição diz *o que* sai, e nada sobre *como* calcular. Nenhum banco monta o produto inteiro quando pode evitar. Mesmo assim, ela já responde à pergunta do objetivo desta aula, a de quantas linhas vão sair.

Para uma equijunção em uma chave $k$, chame de $r_k$ o número de linhas de $R$ com a chave $k$ e de $s_k$ o mesmo número em $S$. Cada linha de um lado encontra todas as do outro com a mesma chave:

$$ |R \bowtie S| = \sum_{k} r_k \, s_k $$

A soma percorre as chaves não nulas. Três consequências saem direto dela:
- Se a chave é única em $S$, todo $s_k$ é 0 ou 1. Então o resultado tem no máximo $|R|$ linhas: a junção não multiplica $R$.
- Se, além disso, toda linha de $R$ tem chave preenchida e com par em $S$, o resultado tem exatamente $|R|$ linhas. É a garantia que uma chave estrangeira obrigatória dá.
- Se uma chave se repete dos dois lados, a contribuição dela é um retângulo, $r_k$ por $s_k$. O tamanho das tabelas não limita isso: só o produto $|R| \cdot |S|$ limita.

```svg alt="Grade de cinco linhas de R por cinco linhas de S. A chave a preenche um bloco de 3 por 2, a chave b um bloco de 1 por 2, e as chaves c e d nenhum" legenda="Cada chave comum preenche um retângulo de pares. Some as áreas para prever a contagem: as linhas repetidas de um lado multiplicam as do outro."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="205" y="22" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">linhas de S</text><text x="48" y="154" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">linhas</text><text x="48" y="173" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">de R</text><text x="137" y="50" fill="#c084fc" font-size="16" text-anchor="middle">a</text><text x="171" y="50" fill="#c084fc" font-size="16" text-anchor="middle">a</text><text x="205" y="50" fill="#c084fc" font-size="16" text-anchor="middle">b</text><text x="239" y="50" fill="#c084fc" font-size="16" text-anchor="middle">b</text><text x="273" y="50" fill="#c084fc" font-size="16" text-anchor="middle">d</text><text x="104" y="85" fill="#6aaeff" font-size="16" text-anchor="middle">a</text><rect x="122" y="64" width="30" height="30" rx="4" fill="#34d399" stroke="#34d399"/><text x="137" y="85" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1</text><rect x="156" y="64" width="30" height="30" rx="4" fill="#34d399" stroke="#34d399"/><text x="171" y="85" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1</text><rect x="190" y="64" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="224" y="64" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="258" y="64" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><text x="104" y="119" fill="#6aaeff" font-size="16" text-anchor="middle">a</text><rect x="122" y="98" width="30" height="30" rx="4" fill="#34d399" stroke="#34d399"/><text x="137" y="119" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1</text><rect x="156" y="98" width="30" height="30" rx="4" fill="#34d399" stroke="#34d399"/><text x="171" y="119" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1</text><rect x="190" y="98" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="224" y="98" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="258" y="98" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><text x="104" y="153" fill="#6aaeff" font-size="16" text-anchor="middle">a</text><rect x="122" y="132" width="30" height="30" rx="4" fill="#34d399" stroke="#34d399"/><text x="137" y="153" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1</text><rect x="156" y="132" width="30" height="30" rx="4" fill="#34d399" stroke="#34d399"/><text x="171" y="153" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1</text><rect x="190" y="132" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="224" y="132" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="258" y="132" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><text x="104" y="187" fill="#6aaeff" font-size="16" text-anchor="middle">b</text><rect x="122" y="166" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="156" y="166" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="190" y="166" width="30" height="30" rx="4" fill="#facc15" stroke="#facc15"/><text x="205" y="187" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1</text><rect x="224" y="166" width="30" height="30" rx="4" fill="#facc15" stroke="#facc15"/><text x="239" y="187" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1</text><rect x="258" y="166" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><text x="104" y="221" fill="#6aaeff" font-size="16" text-anchor="middle">c</text><rect x="122" y="200" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="156" y="200" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="190" y="200" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="224" y="200" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><rect x="258" y="200" width="30" height="30" rx="4" fill="#17202c" stroke="#33445a"/><text x="306" y="110" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">3 × 2 = 6</text><text x="306" y="186" fill="#facc15" font-size="16" text-anchor="start" font-weight="700">1 × 2 = 2</text><text x="306" y="220" fill="#a9b7c6" font-size="16" text-anchor="start">c, d: 0</text><text x="200" y="250" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">total: 8 pares</text></svg>
```

O próximo experimento confere a fórmula. A consulta calcula a soma dos produtos sem fazer a junção, e depois faz a junção e conta.

::: experimento A soma dos retângulos bate com a junção
Rode e troque os valores das listas. Tente fazer a junção passar de 20 linhas sem aumentar o número de linhas das tabelas.
```sql rodar
CREATE TABLE r AS SELECT unnest(['a', 'a', 'a', 'b', 'c']) AS k;
CREATE TABLE s AS SELECT unnest(['a', 'a', 'b', 'b', 'd']) AS k;

WITH nr AS (SELECT k, count(*) AS n FROM r GROUP BY k),
     ns AS (SELECT k, count(*) AS n FROM s GROUP BY k)
SELECT nr.k, nr.n AS em_r, ns.n AS em_s, nr.n * ns.n AS retangulo
FROM nr JOIN ns ON ns.k = nr.k
ORDER BY nr.k;

SELECT count(*) AS linhas_da_juncao FROM r JOIN s ON s.k = r.k;
```
:::

Os dois retângulos somam 6 + 2 = 8, o mesmo que a junção devolve. As chaves `c` e `d` contribuem com zero. O primeiro `SELECT` é barato mesmo em tabelas grandes, porque agrupa cada lado antes de juntar. Por isso serve de verificação antes de rodar uma junção de que você desconfia.

## Codd definiu a junção como reconstrução, não como filtro
O artigo que propôs o modelo relacional, em 1970, não começa pelo produto filtrado. Codd pergunta em que condições duas relações podem ser combinadas em uma terceira **sem perder informação**. Para $R$ entre fornecedor e peça e $S$ entre peça e projeto, uma junção de $R$ com $S$ é *qualquer* relação ternária $U$ que, ao ser projetada, devolve $R$ e $S$ [@codd1970, p. 383].

Pode haver várias. A que ele chama de **junção natural** é uma delas:

$$ R * S = \{ (a, b, c) : R(a, b) \wedge S(b, c) \} $$

::: teorema A junção natural é a maior de todas
Toda junção $U$ de $R$ com $S$, no sentido de Codd, está contida em $R * S$.
:::
::: demonstracao
Seja $(a, b, c)$ uma linha de $U$. Como a projeção de $U$ nas duas primeiras colunas é $R$, vale $R(a, b)$. Como a projeção nas duas últimas é $S$, vale $S(b, c)$. Então $(a, b, c)$ satisfaz a definição de $R * S$. A prova é desta aula; o artigo dá a definição e exemplos.
:::

Isto muda a leitura do resultado de uma consulta. A junção natural não descobre quais combinações são verdadeiras no mundo. Ela devolve **todas as combinações compatíveis** com as duas tabelas. Codd chama de *ponto de ambiguidade* o valor que tem mais de um par dos dois lados: é ele que permite mais de uma junção [@codd1970, p. 383-384]. É o retângulo com base e altura maiores que 1 da seção anterior.

O mesmo artigo dá nome ao erro que nasce daí, a **armadilha da conexão**. Se um fornecedor fornece a peça 1, e o projeto X usa a peça 1, seguir os dois elos leva à conclusão de que o fornecedor atende o projeto X. Em geral, isso é falso: a peça 1 do projeto pode ter vindo de outro fornecedor [@codd1970, p. 385]. O SQL não avisa, porque a junção fez o que foi pedido.

::: exemplo A armadilha em uma cooperativa
Uma cooperativa tem duas listas: quais hortas plantam cada verdura e quais feiras vendem cada verdura. Duas hortas plantam couve, e a couve é vendida em duas feiras. A junção pela verdura devolve 4 linhas "horta, feira". Pode ser que cada horta entregue em uma feira só. A pergunta "qual horta entrega em qual feira" precisa de uma terceira tabela, a das entregas. Nenhuma consulta sobre as duas primeiras a recupera.
:::

Codd ainda descreve a **junção cíclica** de três relações, em que a última coluna de uma volta a ser a primeira de outra [@codd1970, p. 384]. Guarde essa forma. Ela reaparece neste texto como a consulta do triângulo, o caso que mostrou, quase quarenta anos depois, que juntar de duas em duas tabelas pode ser um caminho ruim por princípio.

## Três comunidades usam a mesma palavra com regras diferentes
Quem lê um livro de álgebra, um manual de SQL e um artigo de teoria encontra três junções parecidas. As diferenças decidem se um teorema vale para a sua consulta.

| Quem define | Linhas repetidas | Condição | Nulos |
|---|---|---|---|
| Codd, 1970 | não existem: relação é conjunto | igualdade na coluna comum | não aparecem no artigo |
| SQL, na formalização de Guagliardo e Libkin | contam: a tabela é um multiconjunto | qualquer expressão | lógica de três valores |
| Teoria dos limites de tamanho | não existem | igualdade entre atributos | não aparecem |

Guagliardo e Libkin escreveram uma semântica formal para o núcleo do SQL, com multiconjuntos e nulos, e a validaram comparando o resultado com bancos reais em 100 mil consultas geradas ao acaso [@guagliardo2017, p. 27 e 33]. Os autores do limite de tamanho que veremos adiante trabalham com junções naturais e avisam que seus resultados passam para equijunções, mas não para condições quaisquer [@atserias2013, p. 2 da versão aberta].

A consequência prática: a fórmula $\sum r_k s_k$ vale no SQL, com repetição e tudo. Já um limite provado para conjuntos só vale para a sua tabela se ela não tiver linhas repetidas, ou se você multiplicar pelas repetições no fim.

## A junção externa guarda quem sobra e muda as regras da álgebra
A junção à esquerda junta dois resultados: os pares e as linhas da esquerda sem par, completadas com nulos. Escrevendo $R \bowtie^{\ell} S$ para a junção à esquerda e $R \triangleright S$ para a **antijunção** (as linhas de $R$ que não têm par em $S$):

$$ |R \bowtie^{\ell} S| = |R \bowtie S| + |R \triangleright S| $$

A **semijunção** $R \ltimes S$ é a irmã que falta: as linhas de $R$ que têm ao menos um par, cada uma contada uma vez, sem nenhuma coluna de $S$. Semijunção e antijunção repartem $R$ em dois grupos, então $|R \ltimes S| + |R \triangleright S| = |R|$. Elas nunca multiplicam linhas.

::: experimento Oito junções sobre as mesmas duas tabelas
As tabelas são as da aula, com uma pessoa de `id` nulo e uma inscrição sem pessoa. Antes de rodar, escreva as oito contagens.
```sql rodar
CREATE TABLE pessoas (id INTEGER, nome VARCHAR);
INSERT INTO pessoas VALUES (1, 'Ana'), (2, 'Bruno'), (3, 'Célia'),
  (4, 'Davi'), (NULL, 'Eva');
CREATE TABLE inscricoes (pessoa_id INTEGER, atividade VARCHAR);
INSERT INTO inscricoes VALUES
  (1, 'canoa'), (1, 'trilha'), (2, 'trilha'), (5, 'canoa'),
    (NULL, 'canoa');

SELECT 1 AS n, 'INNER' AS tipo, count(*) AS linhas
  FROM pessoas JOIN inscricoes ON id = pessoa_id
UNION ALL SELECT 2, 'LEFT', count(*)
  FROM pessoas LEFT JOIN inscricoes ON id = pessoa_id
UNION ALL SELECT 3, 'RIGHT', count(*)
  FROM pessoas RIGHT JOIN inscricoes ON id = pessoa_id
UNION ALL SELECT 4, 'FULL', count(*)
  FROM pessoas FULL JOIN inscricoes ON id = pessoa_id
UNION ALL SELECT 5, 'SEMI', count(*)
  FROM pessoas SEMI JOIN inscricoes ON id = pessoa_id
UNION ALL SELECT 6, 'ANTI', count(*)
  FROM pessoas ANTI JOIN inscricoes ON id = pessoa_id
UNION ALL SELECT 7, 'CROSS', count(*)
  FROM pessoas CROSS JOIN inscricoes
UNION ALL SELECT 8, 'INNER que casa nulos', count(*)
  FROM pessoas JOIN inscricoes ON id IS NOT DISTINCT FROM pessoa_id
ORDER BY n;
```
:::

Confira as identidades: 6 = 3 + 3 (à esquerda: pares mais antijunção), 2 + 3 = 5 pessoas, e 8 = 3 pares + 3 pessoas sem par + 2 inscrições sem par. A última linha usa `IS NOT DISTINCT FROM`, a comparação que trata dois nulos como iguais. Ela junta Eva à inscrição sem dono, um par que quase nunca faz sentido no mundo: dois "não sei" não são a mesma pessoa. `SEMI JOIN` e `ANTI JOIN` são escritas do DuckDB; em outros bancos, use `EXISTS` e `NOT EXISTS`.

Duas propriedades úteis da junção interna se perdem na externa:
- **Monotonicidade.** Acrescentar uma linha a uma das tabelas nunca retira linhas de uma junção interna. Na junção à esquerda, retira: quando Célia faz a primeira inscrição, a linha "Célia, NULL" some e outra entra no lugar. Quem mantém o resultado atualizado aos poucos precisa saber desfazer o que já publicou. A aula "Juntar dois fluxos" trata desse custo em dados que chegam sem parar.
- **Liberdade de ordem.** A junção interna é associativa e comutativa: o banco pode escolher por onde começar. A externa só permite a troca sob condições, que provaremos em "Linha a linha".

## O que a junção não é
Alguns vizinhos são confundidos com ela, e cada confusão gera um erro diferente.

| Vizinho | Em que difere | Erro de quem confunde |
|---|---|---|
| União (`UNION`) | empilha linhas de mesma forma; a junção põe colunas lado a lado | juntar os meses de janeiro e fevereiro por data e perder quase tudo |
| Chave estrangeira | é uma regra que o banco cobra na gravação; a junção não precisa dela nem a verifica | achar que existe par porque "as tabelas são relacionadas" |
| Busca em planilha | devolve o primeiro par; a junção devolve todos | estranhar que a tabela cresceu |
| Relacionamento do modelo | é um fato do mundo; a junção é só uma combinação compatível | cair na armadilha da conexão |

A chave estrangeira merece uma frase a mais. Ela não é necessária para juntar, mas informa o resultado: com ela, você sabe a contagem antes de rodar. E o otimizador também aproveita essa informação, como veremos. A aula "Entidade, chave e relação" mostra como declará-la.

# imagine
## A excursão acerta a repetição e esconde três coisas
A cena das duas folhas acerta o essencial: quem tem dois pares é chamado duas vezes, e quem não tem par depende de uma decisão. Também acerta que a decisão é sua, e não da folha.

Ela engana em três pontos.

**Só um lado se repete.** Cada pessoa aparece uma vez na lista do grupo. Se a lista tivesse duas linhas para Ana, uma com o telefone antigo e outra com o novo, e ela tivesse duas inscrições, seriam quatro chamadas, e nenhuma linha estaria "errada". O caso perigoso é o retângulo, e a excursão só mostra uma fila.

**Só há um jeito de procurar.** Passar o dedo pelas pessoas e varrer a outra folha a cada nome é um algoritmo, o de laços aninhados. Se as duas folhas estivessem em ordem de número, você poderia descer as duas ao mesmo tempo, sem voltar: é a junção por ordenação. Se as inscrições estivessem em um fichário com uma divisória por número, você iria direto à divisória certa: é a junção por hash. O resultado é o mesmo nas três, e o trabalho pode diferir centenas de vezes.

**Só há duas folhas.** Com seis folhas (pessoas, inscrições, atividades, monitores, ônibus, alergias), alguém decide quais duas cruzar primeiro. Começar pela folha de alergias, que tem três nomes, poupa quase todo o trabalho. Começar por ônibus e atividades, que não têm nada em comum, cria uma pilha de combinações inúteis. Achar a boa ordem é um problema estudado ao menos desde o System R, de 1979 [@selinger1979].

Há ainda o que a folha não consegue mostrar: o número em branco. Na vida, você perguntaria de quem é aquela inscrição. O banco não pergunta. Ele compara com nulo, não obtém "verdadeiro" e segue.

# preveja
## Errar a junção é comum, e o erro costuma ficar
Taipalus e Perälä analisaram as respostas finais de 744 estudantes de três turmas em um curso de banco de dados na Finlândia: 8.773 consultas, das quais 2.765 estavam incorretas. O interesse era o erro **persistente**, aquele que ficou na resposta entregue, embora a tabela correta estivesse visível na tela o tempo todo [@taipalus2019, p. 199-200].

Nos exercícios com mais de uma tabela, o erro de lógica na junção aparece em quase todos. No exercício em que era preciso mostrar colunas de mais de uma tabela, 40% das respostas erradas tinham uma junção errada e 34% tinham uma junção *faltando* [@taipalus2019, p. 200, tabela 2]. Os erros de sintaxe, que geram mensagem, foram corrigidos com mais frequência do que os de lógica, que não geram. É a razão de esta aula insistir em prever a contagem: o banco não vai avisar.

Leia os números com os limites do estudo. São turmas de uma universidade, com exercícios desenhados para provocar certos erros, e a frequência é sobre respostas erradas, não sobre todas. Um resultado do mesmo estudo mostra o quanto isso pesa: a autojunção teve 41% e 62% de acerto em dois exercícios, contra 24% em um trabalho anterior de outros autores [@taipalus2019, p. 201].

Um estudo posterior perguntou a 249 estudantes de seis universidades, em quatro países, o que pensavam ao escolher uma resposta. Todas as concepções erradas testadas apareceram em alguma medida, de 1% a 52% [@miedema2023, p. 1-3]. Uma delas interessa aqui: há quem acredite que a condição `ON c.id = s.id` **funde** as duas colunas em uma, e por isso não vê ambiguidade ao pedir `id` sem prefixo [@miedema2023, p. 8]. A condição compara e nada mais. As duas colunas continuam lá, e em uma junção externa podem ter valores diferentes: uma preenchida, a outra nula.

O mesmo artigo traz uma lição de método. A pergunta sobre junção esquecida tinha ambiguidades e era comprida demais para a tela, e os autores avisam que o resultado dela não é confiável [@miedema2023, p. 9]. Não o usamos.

## Com nulos, a intuição e o padrão discordam
Uma pesquisa com 175 participantes, três quartos deles profissionais, pediu que montassem a resposta que gostariam de receber de consultas com nulos. Das 175 pessoas, 94 chegaram ao fim [@toussaint2022, p. 2613 e 2616]. Para consultas sem negação, incluindo junções, mais de 90% concordaram com o SQL em cada item. Com `NOT IN`, só 15,4% concordaram: 84,5% queriam mais linhas do que o SQL devolve [@toussaint2022, p. 2619-2620, tabela 3].

O próximo experimento mostra por quê. As duas consultas parecem dizer "pessoas sem inscrição".

::: experimento Duas perguntas parecidas, duas respostas
Preveja quantas linhas saem de cada uma. Os dados são os mesmos, com uma inscrição de pessoa nula.
```sql rodar
CREATE TABLE pessoas AS SELECT *
  FROM (VALUES (1, 'Ana'), (2, 'Bruno'), (3, 'Célia'), (4, 'Davi'))
    AS t(id, nome);
CREATE TABLE inscricoes AS SELECT *
  FROM (VALUES (1), (1), (2), (5), (NULL)) AS t(pessoa_id);

SELECT nome FROM pessoas WHERE id NOT IN (SELECT pessoa_id
  FROM inscricoes);

SELECT nome FROM pessoas AS p
WHERE NOT EXISTS (SELECT 1
  FROM inscricoes AS i WHERE i.pessoa_id = p.id)
ORDER BY nome;
```
:::

`3 NOT IN (1, 1, 2, 5, NULL)` equivale a "3 é diferente de 1, e de 2, e de 5, e de nulo". O último termo é desconhecido, a conjunção nunca chega a verdadeira, e nenhuma pessoa passa. Um único nulo em uma tabela de milhões de linhas esvazia o resultado. `NOT EXISTS` só pergunta se alguma linha satisfez a condição, e nulo não satisfaz. É a antijunção que a pessoa queria.

Há uma discussão de fundo sobre isso. Libkin e Peterfreund mostram que o núcleo do SQL poderia usar a lógica comum de dois valores sem perder capacidade de expressão, e relatam que as pessoas consultadas preferiram essa leitura. Os próprios autores tratam a consulta como confirmação inicial, e pedem um estudo maior antes de mudar a linguagem [@libkin2020, p. 1-2]. Enquanto o padrão não muda, prefira `NOT EXISTS`.

## Um roteiro de quatro perguntas prevê a contagem
Antes de rodar uma junção, responda nesta ordem:
1. Em cada lado, a chave é única? Se for em um deles, a junção não multiplica o outro.
2. Há chave nula? Ela nunca forma par com `=`.
3. Toda chave de um lado existe no outro? Se não, quem sobra decide entre `INNER` e `LEFT`.
4. O que cada linha do resultado representa? Se você não consegue completar "uma linha por...", a consulta ainda não está pronta.

A terceira pergunta tem uma pegadinha de contagem. Em uma junção à esquerda, `count(*)` conta a linha guardada sem par, e `count(coluna_da_direita)` não conta.

```sql rodar
CREATE TABLE pessoas AS SELECT *
  FROM (VALUES (1, 'Ana'), (2, 'Bruno'), (3, 'Célia'))
    AS t(id, nome);
CREATE TABLE inscricoes AS SELECT *
  FROM (VALUES (1, 'canoa'), (1, 'trilha'), (2, 'trilha'))
    AS t(pessoa_id, atividade);

SELECT p.nome, count(*) AS linhas, count(i.atividade) AS inscricoes
FROM pessoas AS p LEFT JOIN inscricoes AS i ON i.pessoa_id = p.id
GROUP BY p.nome ORDER BY p.nome;
```

Célia tem 1 linha e 0 inscrições. Um relatório com `count(*)` diria que ela se inscreveu em algo. Quando o que se soma é dinheiro, a multiplicação tem uma aula própria, "A junção que duplica dinheiro".

# rodar
## O mesmo resultado, três quantidades de trabalho
O SQL descreve o resultado. O banco escolhe entre três famílias de algoritmo:
- **Laços aninhados.** Para cada linha de $R$, percorre $S$ inteira. Faz $|R| \cdot |S|$ comparações e aceita qualquer condição, inclusive desigualdade.
- **Ordenação e intercalação.** Ordena os dois lados pela chave e avança nos dois ao mesmo tempo. Aproveita uma ordem que já exista.
- **Hash.** Monta uma tabela de espalhamento com um lado, chamado de **construção**, e consulta essa tabela com cada linha do outro, a **sondagem**. Só serve para igualdade.

O programa abaixo conta os passos de cada uma em dois casos. É Python porque queremos ver os laços, que o SQL esconde. Ele não mede tempo: mede comparações e visitas, que não mudam de uma máquina para outra.

::: experimento Contar passos em vez de segundos
Preveja: em qual caso a junção por hash perde a vantagem?
```python rodar
def lacos(r, s):
    passos = linhas = 0
    for a in r:
        for b in s:
            passos += 1
            linhas += a == b
    return passos, linhas


def espalhamento(r, s):
    tabela, passos, linhas = {}, 0, 0
    for a in r:
        passos += 1
        tabela[a] = tabela.get(a, 0) + 1
    for b in s:
        passos += 1 + tabela.get(b, 0)
        linhas += tabela.get(b, 0)
    return passos, linhas


def intercalacao(r, s):
    r, s = sorted(r), sorted(s)
    i = j = passos = linhas = 0
    while i < len(r) and j < len(s):
        passos += 1
        if r[i] < s[j]:
            i += 1
        elif r[i] > s[j]:
            j += 1
        else:
            chave, m, n = r[i], 0, 0
            while i < len(r) and r[i] == chave:
                i, m = i + 1, m + 1
            while j < len(s) and s[j] == chave:
                j, n = j + 1, n + 1
            passos += m * n
            linhas += m * n
    return passos, linhas


casos = {
    "chave única em R": (list(range(1000)), list(range(1000)) * 5),
    "uma chave só": ([7] * 1000, [7] * 5000),
}
for nome, (r, s) in casos.items():
    for algoritmo in (lacos, espalhamento, intercalacao):
        passos, linhas = algoritmo(r, s)
        cabeca = f"{nome:17} {algoritmo.__name__:13}"
        print(f"{cabeca} passos {passos:>9} linhas {linhas:>8}")
```
:::

No primeiro caso, 5 milhões de comparações viram 11 mil passos. No segundo, ninguém ganha: o próprio **resultado** tem 5 milhões de linhas, e produzi-las já custa isso. A conta da intercalação não inclui a ordenação, que acrescenta um trabalho da ordem de $n \log n$ em cada lado que chega desordenado.

O modelo de custo que fica é este, para equijunção por hash em memória:

$$ \text{custo} \approx |R| + |S| + |R \bowtie S| $$

As duas primeiras parcelas são inevitáveis para quem lê as tabelas. A terceira é a que explode. Nenhum algoritmo a evita quando ela é a resposta final. Quando ela é só um passo no meio do caminho, evitar é possível, e é disso que trata quase toda a pesquisa apresentada em "Linha a linha".

## O otimizador precisa adivinhar o tamanho antes de juntar
Para escolher o algoritmo e a ordem, o banco estima a **cardinalidade**, isto é, o número de linhas de cada resultado intermediário. A fórmula clássica já aparece no System R, em 1979, como um fator de seletividade [@selinger1979, tabela 1], e continua no PostgreSQL. Com $d_R$ e $d_S$ valores distintos da chave em cada lado:

$$ \text{estimativa} = \frac{|R| \cdot |S|}{\max(d_R, d_S)} $$

Ela decorre de duas hipóteses. **Uniformidade:** cada valor aparece o mesmo número de vezes, ou seja, $r_k = |R|/d_R$ e $s_k = |S|/d_S$. **Inclusão:** todos os valores do lado com menos valores distintos existem no outro, então há $\min(d_R, d_S)$ chaves em comum. Substituindo na soma dos retângulos:

$$ \min(d_R, d_S) \cdot \frac{|R|}{d_R} \cdot \frac{|S|}{d_S} = \frac{|R| \cdot |S|}{\max(d_R, d_S)} $$

Uma terceira hipótese entra quando há filtros. **Independência:** a fração que passa em dois filtros é o produto das frações. Leis e colegas listam as três como a base do estimador do PostgreSQL [@leis2015, p. 206].

A fórmula acerta quando uma chave estrangeira aponta para uma chave primária. Ela falha quando as chaves são desiguais. No experimento a seguir, 998 linhas se repartem por 100 chaves, com a chave 1 aparecendo 200 vezes, a 2 aparecendo 100, a 3, 66, e assim por diante. A tabela se junta com cópias dela mesma, sempre pela mesma chave.

::: experimento O erro se multiplica a cada junção
A coluna `erro` é quantas vezes o tamanho real passa do estimado.
```sql rodar
CREATE TABLE visitas AS
SELECT k FROM range(1, 101) AS chaves(k), range(0, 200 // k)
  AS copias(i);

SELECT count(*) AS linhas, count(DISTINCT k) AS chaves,
  max(n) AS maior_grupo
FROM (SELECT k, count(*) OVER (PARTITION BY k) AS n FROM visitas);

WITH grupos AS (SELECT k, count(*)::DOUBLE AS n
  FROM visitas GROUP BY k),
     total AS (SELECT sum(n) AS linhas, count(*) AS chaves
       FROM grupos)
SELECT j AS juncoes,
       sum(n ^ (j + 1))::BIGINT AS tamanho_real,
       round(max(linhas ^ (j + 1) / chaves ^ j))::BIGINT
         AS estimado,
       round(sum(n ^ (j + 1)) / max(linhas ^
         (j + 1) / chaves ^ j), 1) AS erro
FROM grupos, total, range(1, 6) AS passos(j)
GROUP BY j ORDER BY j;

SELECT count(*) AS confere_com_2_juncoes
FROM visitas AS a JOIN visitas AS b ON b.k = a.k
  JOIN visitas AS c ON c.k = a.k;
```
:::

Com uma junção, o erro é de 6,5 vezes. Com três, passa de 1.700. Com cinco, de 600 mil. O gráfico tem escala logarítmica, e a distância entre as linhas cresce quase em linha reta: o erro é multiplicado por um fator a cada passo, e não somado.

```svg alt="Gráfico em escala logarítmica: de uma a cinco junções, o tamanho real sobe de 65 mil para 65 trilhões e o estimado de 10 mil para 99 milhões" legenda="Cada faixa horizontal vale mil vezes a de baixo. As duas linhas quase retas mostram que o fator de erro se multiplica a cada junção."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M66 238H350" stroke="#33445a"/><text x="6" y="234.0" fill="#a9b7c6" font-size="15" text-anchor="start">mil</text><path d="M66 185H350" stroke="#33445a"/><text x="6" y="181.2" fill="#a9b7c6" font-size="15" text-anchor="start">1 milhão</text><path d="M66 132H350" stroke="#33445a"/><text x="6" y="128.39999999999998" fill="#a9b7c6" font-size="15" text-anchor="start">1 bilhão</text><path d="M66 80H350" stroke="#33445a"/><text x="6" y="75.6" fill="#a9b7c6" font-size="15" text-anchor="start">1 trilhão</text><path d="M74 206 L140 168 L206 128 L272 88 L338 48" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle cx="74" cy="206" r="4.5" fill="#fb8b8b"/><circle cx="140" cy="168" r="4.5" fill="#fb8b8b"/><circle cx="206" cy="128" r="4.5" fill="#fb8b8b"/><circle cx="272" cy="88" r="4.5" fill="#fb8b8b"/><circle cx="338" cy="48" r="4.5" fill="#fb8b8b"/><path d="M74 220 L140 203 L206 185 L272 168 L338 150" fill="none" stroke="#6aaeff" stroke-width="3" stroke-dasharray="7 5"/><circle cx="74" cy="220" r="4.5" fill="#6aaeff"/><circle cx="140" cy="203" r="4.5" fill="#6aaeff"/><circle cx="206" cy="185" r="4.5" fill="#6aaeff"/><circle cx="272" cy="168" r="4.5" fill="#6aaeff"/><circle cx="338" cy="150" r="4.5" fill="#6aaeff"/><text x="262" y="62" fill="#fb8b8b" font-size="16" text-anchor="end" font-weight="700">tamanho real</text><text x="350" y="182" fill="#6aaeff" font-size="16" text-anchor="end" font-weight="700">estimado</text><text x="74" y="260" fill="#a9b7c6" font-size="15" text-anchor="middle">1</text><text x="140" y="260" fill="#a9b7c6" font-size="15" text-anchor="middle">2</text><text x="206" y="260" fill="#a9b7c6" font-size="15" text-anchor="middle">3</text><text x="272" y="260" fill="#a9b7c6" font-size="15" text-anchor="middle">4</text><text x="338" y="260" fill="#a9b7c6" font-size="15" text-anchor="middle">5</text><text x="206" y="281" fill="#a9b7c6" font-size="15" text-anchor="middle">número de junções</text></svg>
```

Ioannidis e Christodoulakis demonstraram esse comportamento em 1991: sob o modelo deles, o erro máximo do resultado cresce exponencialmente com o número de junções [@ioannidis1991, p. 268 e 271]. Uma versão curta do argumento cabe aqui.

::: teorema Erros relativos se multiplicam
Suponha uma estimativa obtida como produto, $\widehat{n} = c_0 \cdot f_1 \cdots f_j$, em que cada fator estimado difere do verdadeiro por um fator de no máximo $1 + d$, com $d > 0$. Então a estimativa pode diferir do valor real por $(1 + d)^{j+1}$, e esse limite é atingido.
:::
::: demonstracao
Escreva cada fator estimado como o verdadeiro vezes $e_i$, com $1/(1+d) \le e_i \le 1 + d$. O quociente entre estimado e real é $e_0 e_1 \cdots e_j$, que fica entre $(1+d)^{-(j+1)}$ e $(1+d)^{j+1}$. Se todos os erros apontam para o mesmo lado, $e_i = 1+d$ para todo $i$, o limite superior é atingido. A prova é desta aula, para um modelo mais simples do que o do artigo.
:::

Isto tem uma consequência desconfortável. Se cada fator erra só 20%, dez fatores já permitem um erro de $1{,}2^{10}$, cerca de 6 vezes. Os erros também podem se cancelar, e muitas vezes se cancelam. O teorema fala do pior caso, não do caso típico.

## Em dados reais, os erros têm tamanho e direção
Leis e colegas mediram isso com um conjunto de dados de cinema, de 21 tabelas, e 113 consultas com 3 a 16 junções. Compararam cinco sistemas e mais de 100 mil estimativas com os tamanhos verdadeiros. No PostgreSQL, a parcela de estimativas erradas por um fator de 10 ou mais foi de 16% com uma junção, 32% com duas e 52% com três. Todos os sistemas tenderam a **subestimar** [@leis2015, p. 205-208].

A causa que eles apontam é a correlação que atravessa a junção. Atores nascidos em Paris participam mais de filmes franceses do que a média. Uma coluna está na tabela de pessoas, a outra na de filmes, e nenhuma estatística de tabela isolada vê a relação [@leis2015, p. 210].

O programa abaixo monta um caso desses e pergunta ao DuckDB o que ele esperava e o que encontrou. Um festival tem 1.000 peças, 100 delas corais, e 1.000 artistas, 100 deles sopranos. No elenco, peça coral só tem soprano, e soprano só canta em peça coral.

::: experimento Estimado e real no plano do banco
A consulta pede as linhas do elenco em que a peça é coral e a voz é soprano. Leia de baixo para cima: as leituras vêm antes das junções.
```python rodar
import json

import duckdb

banco = duckdb.connect()
banco.execute("SET threads = 1")
banco.execute("""
CREATE TABLE pecas AS
  SELECT i AS id, CASE WHEN i < 100 THEN 'coral' ELSE 'outra' END
    AS tipo
  FROM range(1000) t(i);
CREATE TABLE artistas AS
  SELECT i AS id, CASE WHEN i < 100 THEN 'soprano' ELSE 'outra' END
    AS voz
  FROM range(1000) t(i);
CREATE TABLE elenco AS
  SELECT p.id AS peca_id, a.id AS artista_id
  FROM pecas p JOIN artistas a
  ON (p.id < 100) = (a.id < 100) AND (p.id + a.id) % 10 = 0;
""")
consulta = """
SELECT count(*) FROM elenco e
JOIN pecas p ON p.id = e.peca_id
JOIN artistas a ON a.id = e.artista_id
WHERE p.tipo = 'coral' AND a.voz = 'soprano'
"""
total = banco.execute("SELECT count(*) FROM elenco").fetchone()[0]
print("linhas no elenco:", total)
texto = banco.execute("EXPLAIN (ANALYZE, FORMAT JSON) " + consulta)
plano = json.loads(texto.fetchone()[1])


def mostrar(no, recuo=0):
    extra = no.get("extra_info", {})
    if "Estimated Cardinality" in extra:
        tabela = extra.get("Table", "").split(".")[-1]
        nome = "  " * recuo + no["name"] + " " + tabela
        estimado = extra["Estimated Cardinality"]
        real = no["intermediate_rows"]
        print(f"{nome:27} estimado {estimado:>6}  real {real:>6}")
        recuo += 1
    for filho in no.get("children", []):
        mostrar(filho, recuo)


mostrar(plano["operator"][0])
```
:::

Compare as duas colunas. O banco esperava 19.285 linhas na junção de cima e encontrou 1.000. Se ele conhecesse as proporções exatas, 1.000 em 82.000 para cada filtro, e supusesse independência, esperaria $82000 \cdot (1000/82000)^2 \approx 12$ linhas. Uma conta erra para mais e a outra para menos, porque nenhuma sabe que os dois filtros escolhem **as mesmas** linhas. Os números estimados pertencem à versão do DuckDB usada aqui e podem mudar em outra. O real, não.

Repare também na leitura do elenco: ela devolve 1.000 linhas, e não 82.000. O banco usou as chaves já encontradas nas tabelas pequenas para descartar linhas durante a leitura, antes de juntar. É a ideia de semijunção trabalhando dentro do plano, e voltaremos a ela. Para ler planos com calma, veja "Índice e plano de execução" e, para o Spark, "Ler o plano de execução".

# linhas
## `ON` e `WHERE` se separam só na junção externa
Em uma junção interna, mover uma condição do `ON` para o `WHERE` não muda o resultado: as duas filtram pares. Na externa, o `ON` age antes de completar com nulos e o `WHERE` age depois. A parte "Quebre" mostrou o efeito. Aqui está a regra exata.

Diga que uma condição $p$ **rejeita nulos** em $S$ quando ela não é verdadeira em nenhuma linha cujas colunas de $S$ estejam todas nulas. `atividade = 'trilha'` rejeita. `atividade IS NULL` não rejeita, e `coalesce(atividade, 'trilha') = 'trilha'` também não.

::: teorema Quando a junção à esquerda vira interna
Se $p$ rejeita nulos em $S$, então filtrar $R \bowtie^{\ell} S$ por $p$ dá o mesmo que filtrar $R \bowtie S$ por $p$.
:::
::: demonstracao
O resultado de $R \bowtie^{\ell} S$ são os pares de $R \bowtie S$ mais uma linha para cada $r$ sem par, com as colunas de $S$ nulas. Nas linhas do segundo grupo, $p$ não é verdadeira, por hipótese, e o filtro descarta todas. No primeiro grupo, os dois lados filtram as mesmas linhas pela mesma condição. Logo, os resultados são iguais.
:::

O teorema explica o erro da aula e dá ao banco uma otimização correta: trocar a junção externa pela interna, que tem mais liberdade de ordem. O programa mostra o DuckDB fazendo isso. Ele lê no plano o tipo de junção que o banco escolheu.

```python rodar
import duckdb

banco = duckdb.connect()
banco.execute("SET threads = 1")
banco.execute("""
CREATE TABLE pessoas AS SELECT i AS id FROM range(1000) t(i);
CREATE TABLE inscricoes AS
  SELECT i % 500 AS pessoa_id, i % 7 AS dia FROM range(3000) t(i);
""")
base = """SELECT count(*) FROM pessoas p
LEFT JOIN inscricoes i ON i.pessoa_id = p.id """
filtros = ("", "WHERE i.dia = 3", "WHERE i.dia IS NULL", "WHERE coalesce(i.dia, 3) = 3")
for filtro in filtros:
    plano = banco.execute("EXPLAIN " + base + filtro).fetchone()[1]
    tipo = plano.split("Join Type:")[1].split()[0]
    linhas = banco.execute(base + filtro).fetchone()[0]
    nome = filtro or "(sem filtro)"
    print(f"{nome:29} junção {tipo:6} {linhas:>5} linhas")
```

Só o filtro que rejeita nulos virou `INNER`. O tipo `RIGHT` nos outros casos é a mesma junção à esquerda com os lados trocados: o banco preferiu montar a tabela de hash com o outro lado. Com `coalesce`, saem 929 linhas: 429 inscrições do dia 3 e as 500 pessoas sem inscrição, que o `coalesce` fez passar por inscritas no dia 3. É um defeito real de relatórios, criado por quem quis "tratar o nulo".

## A junção externa só é associativa sob condição
Para a interna, $(R \bowtie S) \bowtie T = R \bowtie (S \bowtie T)$ quando cada condição usa só as tabelas que estão ao seu alcance. Para a externa, o contraexemplo tem uma linha em cada tabela.

```sql rodar
CREATE TABLE r AS SELECT 1 AS a;
CREATE TABLE s AS SELECT 2 AS b, 7 AS c;
CREATE TABLE t AS SELECT 9 AS d;

SELECT 'primeiro r com s' AS ordem, a, b, c, d
FROM (r LEFT JOIN s ON a = b) LEFT JOIN t ON c = d OR c IS NULL
UNION ALL
SELECT 'primeiro s com t', a, b, c, d
FROM r LEFT JOIN (s LEFT JOIN t ON c = d OR c IS NULL) ON a = b;
```

Na primeira ordem, a linha de `r` fica sem par em `s`, chega à segunda junção com `c` nulo, e a condição `c IS NULL` a casa com `t`. Na segunda, `s` e `t` se juntam antes, e `c` vale 7: não há casamento com `t`. As duas consultas são válidas e respondem a perguntas diferentes.

::: teorema Condição suficiente para reagrupar junções à esquerda
Seja $p$ uma condição entre $R$ e $S$, e $q$ uma condição entre $S$ e $T$ que rejeita nulos em $S$. Então
$$ (R \bowtie^{\ell}_p S) \bowtie^{\ell}_q T = R \bowtie^{\ell}_p (S \bowtie^{\ell}_q T) $$
:::
::: demonstracao
Tome uma linha $r$ de $R$ e veja o que ela produz de cada lado.

**Caso 1: $r$ tem pares em $S$.** À esquerda, cada par $(r, s)$ segue para a segunda junção e produz $(r, s, t)$ para cada $t$ com $q(s, t)$, ou $(r, s, \text{nulos})$ se não houver nenhum. À direita, $S \bowtie^{\ell}_q T$ tem, para o mesmo $s$, exatamente essas terminações. Como $p$ só olha $r$ e $s$, a junção com $r$ mantém todas. Os dois lados coincidem, com as mesmas repetições.

**Caso 2: $r$ não tem par em $S$.** À esquerda, a primeira junção produz $(r, \text{nulos})$. Como $q$ rejeita nulos em $S$, nenhum $t$ casa, e o resultado é $(r, \text{nulos}, \text{nulos})$. À direita, toda linha de $S \bowtie^{\ell}_q T$ traz um $s$ de verdade, porque $S$ é o lado guardado. Então $p$ falha em todas, e sai a mesma linha.
:::

O papel da hipótese fica visível no caso 2: sem ela, $T$ poderia casar com uma linha que não existe. O resultado é conhecido na literatura de otimização. O livro de Moerkotte o traz com as demais equivalências e nota que as provas originais, de Galindo-Legaria, valiam só para conjuntos [@moerkotte2026, p. 262-263]. A prova acima conta as repetições e vale para as tabelas do SQL.

O PostgreSQL usa essa liberdade: a documentação diz que a maior parte dos casos com `LEFT JOIN` ou `RIGHT JOIN` pode ser rearranjada em alguma medida, e que só `FULL JOIN` fixa a ordem por completo [@pgjoin]. Para a pessoa que escreve, sobra uma regra de leitura: depois de um `LEFT JOIN`, toda condição sobre a tabela da direita, inclusive no `ON` de uma junção seguinte, precisa responder à pergunta "e se for nulo?".

### Às vezes a junção inteira é redundante
Se a chave é única em $S$ e a consulta não usa nenhuma coluna de $S$, a junção à esquerda não faz nada.

::: lema Junção à esquerda sem efeito
Se `S.k` é única, então $R \bowtie^{\ell} S$, projetada nas colunas de $R$, é igual a $R$, com as mesmas repetições.
:::
::: demonstracao
Cada linha de $R$ tem zero ou um par em $S$. Com um par, ela sai uma vez. Sem par, ela também sai uma vez, completada com nulos. As colunas de $R$ não mudam em nenhum dos dois casos.
:::

Para a junção interna, é preciso mais: que toda linha de $R$ tenha par, o que uma chave estrangeira obrigatória garante. É assim que uma restrição declarada vira informação de desempenho. Consultas geradas por ferramentas de relatório costumam juntar dimensões que ninguém pediu, e o lema diz quando elas podem sair.

O lema autoriza o banco a retirar a junção. Não obriga. Nos testes feitos para esta aula, o DuckDB 2.0.1 manteve a junção no plano mesmo com a chave primária declarada. Confira o plano do seu banco antes de contar com isso. Se a junção continua lá, retire-a da consulta à mão: o lema garante que o resultado não muda.

## Por dentro do hash: a memória necessária é uma raiz quadrada
A junção por hash em memória tem duas fases. A construção lê o lado menor e guarda cada linha na posição dada por uma função $h$ da chave. A sondagem lê o outro lado e, para cada linha, olha só a posição $h(k)$. Linhas de chaves iguais caem na mesma posição, então nenhum par se perde. Chaves diferentes podem colidir, e por isso a chave verdadeira é comparada no fim.

E quando o lado menor não cabe na memória? A ideia, desenvolvida no projeto japonês GRACE e refinada por Shapiro, é **particionar**: aplicar outra função de hash aos dois lados e gravar cada um em $B$ pedaços. Linhas com a mesma chave vão para o pedaço de mesmo número, então o pedaço $i$ de $R$ só precisa encontrar o pedaço $i$ de $S$.

```svg alt="As tabelas R e S são divididas em quatro pedaços pela mesma função. Cada pedaço de R encontra só o de mesmo número de S. O terceiro pedaço de R é bem maior que os outros" legenda="Linhas de mesma chave caem no pedaço de mesmo número, então cada par de pedaços se resolve sozinho na memória. O pedaço em vermelho mostra quando o plano falha."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="48" y="26" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">R</text><text x="352" y="26" fill="#c084fc" font-size="17" text-anchor="middle" font-weight="700">S</text><text x="200" y="26" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">pares de pedaços</text><rect x="22" y="40" width="52" height="204" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="1.5"/><rect x="326" y="40" width="52" height="204" rx="5" fill="#17202c" stroke="#c084fc" stroke-width="1.5"/><path d="M74 142 C100 142 100 57.0 122 57.0" fill="none" stroke="#6aaeff" stroke-width="1.5"/><path d="M326 142 C300 142 300 57.0 278 57.0" fill="none" stroke="#c084fc" stroke-width="1.5"/><rect x="124" y="40" width="64" height="34" rx="4" fill="#6aaeff" opacity=".32"/><rect x="212" y="40" width="64" height="34" rx="4" fill="#c084fc" opacity=".32"/><text x="156" y="63.0" fill="#e6edf3" font-size="15" text-anchor="middle">R1</text><text x="244" y="63.0" fill="#e6edf3" font-size="15" text-anchor="middle">S1</text><path d="M188 57.0H212" stroke="#34d399" stroke-width="3"/><path d="M74 142 C100 142 100 99.0 122 99.0" fill="none" stroke="#6aaeff" stroke-width="1.5"/><path d="M326 142 C300 142 300 99.0 278 99.0" fill="none" stroke="#c084fc" stroke-width="1.5"/><rect x="124" y="82" width="64" height="34" rx="4" fill="#6aaeff" opacity=".32"/><rect x="212" y="82" width="64" height="34" rx="4" fill="#c084fc" opacity=".32"/><text x="156" y="105.0" fill="#e6edf3" font-size="15" text-anchor="middle">R2</text><text x="244" y="105.0" fill="#e6edf3" font-size="15" text-anchor="middle">S2</text><path d="M188 99.0H212" stroke="#34d399" stroke-width="3"/><path d="M74 142 C100 142 100 163.0 122 163.0" fill="none" stroke="#6aaeff" stroke-width="1.5"/><path d="M326 142 C300 142 300 163.0 278 163.0" fill="none" stroke="#c084fc" stroke-width="1.5"/><rect x="124" y="124" width="64" height="78" rx="4" fill="#6aaeff" opacity=".32"/><rect x="212" y="124" width="64" height="40" rx="4" fill="#c084fc" opacity=".32"/><text x="156" y="169.0" fill="#e6edf3" font-size="15" text-anchor="middle">R3</text><text x="244" y="150" fill="#e6edf3" font-size="15" text-anchor="middle">S3</text><path d="M188 144H212" stroke="#fb8b8b" stroke-width="3"/><path d="M74 142 C100 142 100 227.0 122 227.0" fill="none" stroke="#6aaeff" stroke-width="1.5"/><path d="M326 142 C300 142 300 227.0 278 227.0" fill="none" stroke="#c084fc" stroke-width="1.5"/><rect x="124" y="210" width="64" height="34" rx="4" fill="#6aaeff" opacity=".32"/><rect x="212" y="210" width="64" height="34" rx="4" fill="#c084fc" opacity=".32"/><text x="156" y="233.0" fill="#e6edf3" font-size="15" text-anchor="middle">R4</text><text x="244" y="233.0" fill="#e6edf3" font-size="15" text-anchor="middle">S4</text><path d="M188 227.0H212" stroke="#34d399" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M74 142 C100 142 100 57 122 57"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M326 142 C300 142 300 57 278 57"/></circle><text x="200" y="266" fill="#fb8b8b" font-size="15" text-anchor="middle">R3 é grande: uma chave concentrada</text></svg>
```

::: teorema Memória suficiente em duas passadas
Seja $|R|$ o tamanho do lado menor em blocos de disco e $M$ a memória em blocos. Se os pedaços ficam do mesmo tamanho, duas passadas bastam quando $M$ é cerca de $\sqrt{|R|}$.
:::
::: demonstracao
Na primeira passada, cada pedaço precisa de um bloco de memória para acumular linhas antes de gravar. Então o número de pedaços é no máximo $M$. Na segunda, cada pedaço de $R$, de tamanho $|R|/M$, tem de caber em $M$ blocos. Isso pede $|R|/M \le M$, ou seja, $M \ge \sqrt{|R|}$. O bloco extra para ler a entrada e a folga da tabela de hash mudam a constante, não a raiz.
:::

O tamanho do lado maior não aparece: ele é lido em fluxo contra a tabela do pedaço. Shapiro dá a mesma ordem de grandeza e um exemplo da época: com 4 MB de memória, dava para juntar uma relação menor de até 325 MB [@shapiro1986, p. 240]. O algoritmo **híbrido** dele guarda o primeiro pedaço na memória em vez de gravá-lo, e domina os outros que o artigo compara, no modelo analítico do artigo, para relações grandes [@shapiro1986, p. 239 e 250].

A hipótese frágil é "pedaços do mesmo tamanho". Uma chave que concentra metade das linhas põe metade da tabela em um pedaço só, e nenhuma função de hash divide linhas de chave igual. É o mesmo retângulo de sempre, agora como problema de memória. Se o banco derrama em disco com frequência, veja a chave mais repetida antes de pedir mais memória.

::: debate Ordenar ou espalhar?
A disputa tem quase cinquenta anos, e a resposta mudou com a máquina e com a pergunta.

**1979.** O System R só escolhia entre laços aninhados e intercalação ordenada. Citava um estudo segundo o qual, exceto para relações muito pequenas, um dos dois era sempre ótimo ou quase [@selinger1979, seção 5]. Junção por hash não estava entre as opções.

**1986.** Shapiro conclui que, com memória suficiente e relações grandes, os algoritmos de hash são os mais eficientes. Ele observa que os sistemas comerciais da época não os tinham [@shapiro1986, p. 240].

**2013.** Com instruções que comparam vários valores de uma vez, outros grupos previam a volta da ordenação. Balkesen e colegas reimplementaram as duas famílias com o mesmo cuidado, e o hash particionado continuou na frente na maior parte dos casos. A ordenação só se aproxima com entradas muito grandes [@balkesen2013, p. 85 e 96].

**2021.** Bandle, Giceva e Neumann puseram o hash particionado dentro de um sistema completo e mediram as 59 junções do TPC-H. Ele trouxe ganho perceptível em **uma**. O experimento isolado usava linhas estreitas e quase sempre com par, e consultas de verdade têm linhas largas e muitas sem par [@bandle2021, p. 168-169].

Os dois últimos estudos não se contradizem. Um pergunta qual algoritmo é mais rápido sozinho, e o outro, qual compensa em um sistema. Para quem escolhe um banco, a segunda pergunta é a que importa. A ordenação segue útil quando os dados já chegam em ordem, quando a saída precisa de ordem e em condições de desigualdade.
:::

## Na desigualdade, o modo de escrever escolhe o algoritmo
Hash não ajuda quando a condição é "a visita caiu dentro do período da campanha". Duas chaves próximas vão para posições sem relação nenhuma. A ordenação ajuda, porque o que satisfaz `a.x < c.x` fica junto, no começo ou no fim da lista ordenada.

O experimento pede ao DuckDB cinco junções entre as mesmas tabelas e mostra o operador que ele escolheu. As duas últimas condições são **equivalentes**: a distância entre os números é no máximo 2.

::: experimento Cinco condições, quatro operadores
Preveja qual das cinco obriga o banco a comparar tudo com tudo.
```python rodar
import re

import duckdb

banco = duckdb.connect()
banco.execute("SET threads = 1")
banco.execute("""
CREATE TABLE a AS SELECT i AS x, i + 5 AS y FROM range(3000) t(i);
CREATE TABLE c AS
  SELECT i * 2 AS x, i * 2 + 3 AS y FROM range(3000) t(i);
""")
condicoes = (
    "a.x = c.x",
    "a.x < c.x",
    "a.x <= c.y AND c.x <= a.y",
    "abs(a.x - c.x) <= 2",
    "a.x BETWEEN c.x - 2 AND c.x + 2",
)
for condicao in condicoes:
    consulta = "SELECT count(*) FROM a JOIN c ON " + condicao
    plano = banco.execute("EXPLAIN " + consulta).fetchone()[1]
    operador = re.search(r"─ ([A-Z][A-Za-z ]* Join) ", plano)[1]
    linhas = banco.execute(consulta).fetchone()[0]
    print(f"{condicao:32} {operador:21} {linhas:>8}")
```
:::

`Blockwise Nl Join` são os laços aninhados, em blocos. O banco caiu neles com `abs(a.x - c.x) <= 2` porque a função mistura as colunas dos dois lados, e não sobra nada para ordenar. A mesma pergunta escrita com `BETWEEN` deixa uma coluna de cada lado da comparação, e o banco usou um operador de intervalos, que trabalha com as tabelas ordenadas. As duas devolvem 7.499 linhas. Com 3.000 linhas por tabela, a diferença é invisível. Com 3 milhões, uma delas faz 9 trilhões de comparações.

A regra que fica: **isole de cada lado da comparação as colunas de uma tabela só**. É a versão, para junções, do que "Índice e plano de execução" mostra com `upper(prato)`. E repare na contagem de `a.x < c.x`: 6,7 milhões de linhas a partir de 3.000 e 3.000. Em uma desigualdade solta, boa parte do produto passa, e nenhum algoritmo deixa isso barato. Quase sempre falta um limite do outro lado.

## Escolher a ordem é um problema difícil de verdade
Com duas tabelas, há uma junção. Com dez, o número de árvores possíveis passa de 17 bilhões.

::: teorema Quantas árvores de junção existem
O número de árvores binárias com $n$ tabelas nas folhas, contando como diferentes as que trocam os lados de uma junção, é
$$ \frac{(2n-2)!}{(n-1)!} $$
:::
::: demonstracao
Por indução. Para $n = 1$, há uma árvore, e a fórmula dá $0!/0! = 1$. Uma árvore com $n - 1$ folhas tem $2n - 3$ nós, contando folhas e junções. Para incluir a tabela $n$, escolha um desses nós e ponha acima dele uma junção nova entre a subárvore que estava ali e a tabela $n$, que pode ficar à esquerda ou à direita. São $2(2n-3)$ escolhas, e cada árvore com $n$ folhas surge exatamente uma vez: retire a folha $n$ e a junção que a segurava, e você volta à árvore de onde ela veio. Então o total se multiplica por $2(2n-3)$ a cada passo. E
$$ \frac{(2n-2)!}{(n-1)!} = \frac{(2n-2)(2n-3)}{n-1} \cdot \frac{(2n-4)!}{(n-2)!} = 2(2n-3) \cdot \frac{(2n-4)!}{(n-2)!} $$
o que completa a indução.
:::

A fórmula aparece no livro de Moerkotte com a tabela dos valores: 1.680 para cinco tabelas e 17.643.225.600 para dez [@moerkotte2026, p. 42 e 45].

O System R mostrou que não é preciso visitar todas. A observação é que, depois de juntar um conjunto de tabelas, o custo do que falta não depende da ordem usada *dentro* do conjunto. Então o melhor plano para um conjunto usa os melhores planos dos seus subconjuntos. É **programação dinâmica**: resolva os pares, depois os trios, e guarde o vencedor de cada conjunto. O artigo guarda no máximo $2^n$ soluções, vezes o número de ordenações úteis [@selinger1979, seção 5].

::: experimento Um otimizador em vinte linhas
O custo de um plano é a soma dos tamanhos dos resultados intermediários e do final. Rodamos o mesmo algoritmo duas vezes: com as seletividades verdadeiras e com uma delas errada.
```python rodar
from itertools import combinations

LINHAS = {"A": 1_000, "B": 10_000, "C": 10_000, "D": 1_000}
REAL = {"AB": 1_000, "BC": 100, "CD": 10_000}
ESTIMADA = REAL | {"BC": 1_000_000}


def tamanho(grupo, divide):
    total = 1
    for tabela in grupo:
        total *= LINHAS[tabela]
    for par, divisor in divide.items():
        if set(par) <= set(grupo):
            total //= divisor
    return total


def otimizar(tabelas, divide):
    melhor = {t: (0, t) for t in tabelas}
    for k in range(2, len(tabelas) + 1):
        for grupo in map("".join, combinations(tabelas, k)):
            opcoes = []
            for m in range(1, k):
                for lado in map("".join, combinations(grupo, m)):
                    resto = "".join(sorted(set(grupo) - set(lado)))
                    a, b = melhor[lado], melhor[resto]
                    custo = a[0] + b[0] + tamanho(grupo, divide)
                    opcoes.append((custo, f"({a[1]} {b[1]})"))
            melhor[grupo] = min(opcoes)
    return melhor[tabelas]


print("com os números reais:   ", *otimizar("ABCD", REAL))
print("com a estimativa errada:", *otimizar("ABCD", ESTIMADA))
passos = [tamanho(g, REAL) for g in ("BC", "BCD", "ABCD")]
print("o segundo plano, na vida real:")
print(" + ".join(map(str, passos)), "=", sum(passos))
```
:::

O algoritmo fez tudo certo nas duas vezes. Com a estimativa errada, ele acreditou pagar 120 e pagou 1.200.000, contra 111.000 do melhor plano. Um erro em **uma** seletividade custou quase onze vezes. Nenhuma busca mais completa conserta isso, porque a busca já era completa.

```svg alt="Duas árvores de junção das tabelas A, B, C e D. A da esquerda junta A com B e C com D e soma 111 mil linhas. A da direita começa por B com C, produz um milhão de linhas e soma 1,2 milhão" legenda="O número em cada caixa é o tamanho real do resultado daquela junção. As duas árvores terminam na mesma resposta. O que muda é o que se produz antes dela."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M200 20V282" stroke="#33445a"/><text x="100" y="26" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">números reais</text><text x="300" y="26" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">estimativa errada</text><path d="M100 74L54 124" stroke="#a9b7c6" stroke-width="1.5"/><path d="M100 74L148 124" stroke="#a9b7c6" stroke-width="1.5"/><path d="M54 154L30 194" stroke="#a9b7c6" stroke-width="1.5"/><path d="M54 154L78 194" stroke="#a9b7c6" stroke-width="1.5"/><path d="M148 154L124 194" stroke="#a9b7c6" stroke-width="1.5"/><path d="M148 154L172 194" stroke="#a9b7c6" stroke-width="1.5"/><rect x="54.0" y="44" width="92" height="30" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="100" y="65" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">100.000</text><rect x="15.0" y="124" width="78" height="30" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="54" y="145" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">10.000</text><rect x="109.0" y="124" width="78" height="30" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="148" y="145" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">1.000</text><circle cx="30" cy="209" r="15" fill="#6aaeff" opacity=".3"/><text x="30" y="215" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">A</text><circle cx="78" cy="209" r="15" fill="#6aaeff" opacity=".3"/><text x="78" y="215" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">B</text><circle cx="124" cy="209" r="15" fill="#6aaeff" opacity=".3"/><text x="124" y="215" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">C</text><circle cx="172" cy="209" r="15" fill="#6aaeff" opacity=".3"/><text x="172" y="215" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">D</text><path d="M330 74L296 98" stroke="#a9b7c6" stroke-width="1.5"/><path d="M330 74L372 104" stroke="#a9b7c6" stroke-width="1.5"/><path d="M296 128L268 152" stroke="#a9b7c6" stroke-width="1.5"/><path d="M296 128L338 158" stroke="#a9b7c6" stroke-width="1.5"/><path d="M268 182L244 215" stroke="#a9b7c6" stroke-width="1.5"/><path d="M268 182L292 215" stroke="#a9b7c6" stroke-width="1.5"/><rect x="280.0" y="44" width="92" height="30" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="326" y="65" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">100.000</text><rect x="244.0" y="98" width="92" height="30" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="290" y="119" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">100.000</text><rect x="218.0" y="152" width="100" height="30" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="268" y="173" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">1.000.000</text><circle cx="376" cy="118" r="15" fill="#6aaeff" opacity=".3"/><text x="376" y="124" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">A</text><circle cx="344" cy="172" r="15" fill="#6aaeff" opacity=".3"/><text x="344" y="178" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">D</text><circle cx="244" cy="230" r="15" fill="#6aaeff" opacity=".3"/><text x="244" y="236" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">B</text><circle cx="292" cy="230" r="15" fill="#6aaeff" opacity=".3"/><text x="292" y="236" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">C</text><text x="100" y="278" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">soma: 111.000</text><text x="300" y="278" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">soma: 1.200.000</text></svg>
```

O problema geral é NP-difícil. Ibaraki e Kameda provaram isso para um tipo de árvore e de custo, e o caso com árvores quaisquer também é difícil. Para consultas em cadeia sem produto cartesiano, há algoritmo polinomial. Alguns casos intermediários seguem sem resposta, como o de consultas em árvore com planos de forma livre [@moerkotte2026, p. 45-46]. Por isso os sistemas limitam a busca. O PostgreSQL usa, por padrão, um algoritmo genético a partir de 12 itens no `FROM` [@pggeqo].

Duas dissertações da Universidade Federal do Paraná estudaram essa troca por dentro do PostgreSQL. Lange comparou o algoritmo genético com a otimização em duas fases em consultas sintéticas de 10 a 100 relações. Em consultas em cadeia, círculo e grade com 20 ou mais relações, a otimização em duas fases achou planos melhores. Em estrela, ela perdeu qualidade em relação ao método genético à medida que o número de relações crescia [@lange2010, p. 82 e 85-86]. Bini adaptou o algoritmo de Kruskal, das árvores geradoras, e destacou a **previsibilidade**: o método genético sorteia, e a mesma consulta pode receber planos muito diferentes [@bini2009, p. viii e 61]. Nenhum dos dois métodos ganha sempre, e a forma da consulta decide.

## Um teto garantido sai das frequências ordenadas
A estimativa clássica pode errar para os dois lados. Para nunca errar para baixo, guarde mais do que o tamanho e o número de valores distintos. Guarde a **sequência de graus**: as frequências das chaves, da maior para a menor, sem dizer de que chave são. É a estatística usada pelo SafeBound [@deeds2022, p. 2-3].

::: teorema Teto pela sequência de graus
Sejam $f_1 \ge f_2 \ge \cdots$ e $g_1 \ge g_2 \ge \cdots$ as sequências de graus da chave em $R$ e em $S$, completadas com zeros. Então
$$ |R \bowtie S| \le \sum_i f_i\, g_i \le \sqrt{\sum_i f_i^2} \cdot \sqrt{\sum_i g_i^2} $$
:::
::: demonstracao
O tamanho real é $\sum_k r_k s_k$, em que os $r_k$ são os $f_i$ em alguma ordem e os $s_k$ são os $g_i$ em outra. Suponha duas chaves em que $r$ é maior na primeira e $s$ é maior na segunda. Trocar os dois valores de $s$ entre elas muda a soma em $(r_1 - r_2)(s_2 - s_1) \ge 0$, ou seja, não a diminui. Repita até as duas listas ficarem ordenadas juntas. A soma final é $\sum f_i g_i$. A segunda desigualdade é Cauchy-Schwarz.
:::

O primeiro teto é o melhor possível com essa informação: as duas tabelas podem mesmo ter as chaves mais frequentes em comum. O segundo troca precisão por economia, porque resume cada coluna em um número só. O LpBound segue esse caminho com várias normas ao mesmo tempo, e o limite AGM reaparece ali como o caso em que só se conhece o tamanho das tabelas [@zhang2025, p. 6-7 e 10].

::: experimento Três tabelas que a estatística clássica não distingue
As três têm 1.000 linhas e 10 chaves. Em `mesma`, a chave concentrada é a mesma de `r`. Em `oposta`, é outra. Em `uniforme`, não há concentração.
```sql rodar
CREATE TABLE r AS
SELECT CASE WHEN i < 991 THEN 0 ELSE i - 990 END AS k
FROM range(1000) AS t(i);
CREATE TABLE lados AS
SELECT 'mesma' AS caso, k FROM r
UNION ALL SELECT 'oposta', 9 - k FROM r
UNION ALL SELECT 'uniforme', i % 10 FROM range(1000) AS t(i);

WITH f AS (SELECT count(*) AS n,
                  row_number() OVER (ORDER BY count(*) DESC) AS i
           FROM r GROUP BY k),
     g AS (SELECT caso, count(*) AS n,
                  row_number() OVER (PARTITION BY caso
                                     ORDER BY count(*) DESC) AS i
           FROM lados GROUP BY caso, k),
     reais AS (SELECT caso, count(*) AS tamanho
               FROM r JOIN lados USING (k) GROUP BY caso)
SELECT caso, 1000 * 1000 // 10 AS estimado,
       any_value(tamanho) AS tamanho_real,
       sum(f.n * g.n)::BIGINT AS teto
FROM f JOIN g USING (i) JOIN reais USING (caso)
GROUP BY caso ORDER BY caso;
```
:::

A estimativa é 100.000 nos três casos. O teto acerta em cheio em `mesma` e em `uniforme`, e nunca fica abaixo do real. Em `oposta`, ele diz 982.090 para uma junção de 1.990 linhas. Esse é o preço de um teto: ele não sabe *quais* chaves são frequentes, só *quantas*. Ele impede o plano desastroso e, de vez em quando, assusta o otimizador sem motivo. O debate da última parte volta a essa escolha.

## Em ciclos, juntar de duas em duas é um erro de princípio
Até aqui, um plano ruim era azar ou estimativa errada. Existe um caso em que **todos** os planos de duas em duas tabelas são ruins. É a junção cíclica de Codd: três tabelas, $R(a,b)$, $S(b,c)$ e $T(a,c)$. Se as três são a lista de conexões de uma rede, o resultado são os triângulos.

O teto do tamanho desse resultado foi estabelecido por Atserias, Grohe e Marx. A versão para o triângulo tem prova curta.

::: teorema Limite do triângulo
Se $R$, $S$ e $T$ não têm linhas repetidas, então $|R(a,b) \bowtie S(b,c) \bowtie T(a,c)| \le \sqrt{|R| \cdot |S| \cdot |T|}$.
:::
::: demonstracao
Escreva $R(a,b) = 1$ se a linha existe e 0 se não existe, e o mesmo para as outras. O tamanho do resultado é
$$ Q = \sum_{(b,c) \in S} w(b,c), \qquad w(b,c) = \sum_a R(a,b)\, T(a,c) $$
A desigualdade de Cauchy-Schwarz diz que o quadrado de uma soma de produtos é no máximo o produto das somas dos quadrados. Aplicada à soma sobre as $|S|$ linhas de $S$, com fatores 1 e $w$:
$$ Q^2 \le |S| \cdot \sum_{b,c} w(b,c)^2 $$
Aplicada de novo, dentro de $w$, e usando que $0^2 = 0$ e $1^2 = 1$:
$$ w(b,c)^2 \le \Big( \sum_a R(a,b) \Big) \Big( \sum_a T(a,c) \Big) $$
O primeiro fator só depende de $b$, e o segundo, só de $c$. Somando sobre todos os $b$ e $c$, o produto das somas é $|R| \cdot |T|$. Logo $Q^2 \le |S| \cdot |R| \cdot |T|$.
:::

O limite é atingido: se $a$, $b$ e $c$ têm $m$ valores cada um e as três tabelas trazem todas as combinações, cada tabela tem $m^2$ linhas e o resultado tem $m^3 = \sqrt{m^2 \cdot m^2 \cdot m^2}$.

Com $N$ linhas em cada tabela, o resultado tem no máximo $N^{3/2}$ linhas. Mas a primeira junção de um plano comum pode ter da ordem de $N^2$. Ngo, Ré e Rudra dão a família de exemplos que usaremos, uma rede em **estrela** em que um único vértice se liga a todos os outros. Nela, qualquer plano de duas em duas tabelas produz um intermediário quadrático para uma resposta linear [@ngo2013, seção 2.1].

::: experimento O intermediário que ninguém pediu
Cada tamanho $m$ cria uma rede com $2m + 1$ conexões, sem repetição. `meio` é o que a primeira junção produz, e `teto` é $N^{3/2}$.
```sql rodar
CREATE TABLE rede AS
WITH tamanhos AS (SELECT unnest([100, 200, 400, 800]) AS m)
SELECT m, 0 AS de, i AS para FROM tamanhos, range(0, m + 1) AS t(i)
UNION
SELECT m, i, 0 FROM tamanhos, range(0, m + 1) AS t(i);

WITH conexoes AS (SELECT m, count(*) AS n FROM rede GROUP BY m),
     caminhos AS (SELECT r.m, count(*) AS meio
                  FROM rede r
                  JOIN rede s ON s.m = r.m AND s.de = r.para
                  GROUP BY r.m),
     fechados AS (SELECT r.m, count(*) AS triangulos
                  FROM rede r
                  JOIN rede s ON s.m = r.m AND s.de = r.para
                  JOIN rede t ON t.m = r.m AND t.de = r.de
                  AND t.para = s.para GROUP BY r.m)
SELECT m, n, meio, triangulos, floor(n ^ 1.5)::BIGINT AS teto
FROM conexoes JOIN caminhos USING (m) JOIN fechados USING (m)
ORDER BY m;
```
:::

Quando a rede dobra, `triangulos` dobra e `meio` quadruplica. Com 1.601 conexões, a primeira junção produz 642.401 linhas para entregar 2.401.

```svg alt="À esquerda, rede em estrela com um vértice 0 ligado a todos. À direita, três barras: cada tabela com 1.601 linhas, a primeira junção com 642.401 e a resposta com 2.401" legenda="A primeira junção lista todos os caminhos de duas conexões, e qualquer par de pontas forma um pelo centro. A forma larga no meio dá o nome de problema do diamante. Barras fora de escala."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M104 128L182 128" stroke="#33445a" stroke-width="2"/><circle cx="182" cy="128" r="8" fill="#6aaeff"/><path d="M104 128L172 167" stroke="#facc15" stroke-width="4"/><circle cx="172" cy="167" r="8" fill="#facc15"/><path d="M104 128L143 196" stroke="#33445a" stroke-width="2"/><circle cx="143" cy="196" r="8" fill="#6aaeff"/><path d="M104 128L104 206" stroke="#33445a" stroke-width="2"/><circle cx="104" cy="206" r="8" fill="#6aaeff"/><path d="M104 128L65 196" stroke="#33445a" stroke-width="2"/><circle cx="65" cy="196" r="8" fill="#6aaeff"/><path d="M104 128L36 167" stroke="#33445a" stroke-width="2"/><circle cx="36" cy="167" r="8" fill="#6aaeff"/><path d="M104 128L26 128" stroke="#33445a" stroke-width="2"/><circle cx="26" cy="128" r="8" fill="#6aaeff"/><path d="M104 128L36 89" stroke="#facc15" stroke-width="4"/><circle cx="36" cy="89" r="8" fill="#facc15"/><path d="M104 128L65 60" stroke="#33445a" stroke-width="2"/><circle cx="65" cy="60" r="8" fill="#6aaeff"/><path d="M104 128L104 50" stroke="#33445a" stroke-width="2"/><circle cx="104" cy="50" r="8" fill="#6aaeff"/><path d="M104 128L143 60" stroke="#33445a" stroke-width="2"/><circle cx="143" cy="60" r="8" fill="#6aaeff"/><path d="M104 128L172 89" stroke="#33445a" stroke-width="2"/><circle cx="172" cy="89" r="8" fill="#6aaeff"/><circle cx="104" cy="128" r="17" fill="#fb8b8b"/><text x="104" y="134" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">0</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M36 89L104 128L172 167"/></circle><text x="104" y="244" fill="#facc15" font-size="15" text-anchor="middle">todo caminho passa no 0</text><rect x="280.0" y="56" width="40" height="12" rx="4" fill="#6aaeff"/><text x="300" y="48" fill="#a9b7c6" font-size="15" text-anchor="middle">cada tabela</text><text x="300" y="87" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">1.601</text><rect x="212.0" y="118" width="176" height="12" rx="4" fill="#fb8b8b"/><text x="300" y="110" fill="#a9b7c6" font-size="15" text-anchor="middle">primeira junção</text><text x="300" y="149" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">642.401</text><rect x="278.0" y="180" width="44" height="12" rx="4" fill="#34d399"/><text x="300" y="172" fill="#a9b7c6" font-size="15" text-anchor="middle">resposta</text><text x="300" y="211" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">2.401</text></svg>
```

O limite do triângulo é um caso de um teorema geral. Pense na consulta como um conjunto de atributos, com cada tabela cobrindo alguns. Uma **cobertura fracionária** dá a cada tabela $i$ um peso $x_i \ge 0$, de modo que cada atributo receba peso total de pelo menos 1.

::: teorema Limite AGM
Para toda cobertura fracionária $x$ da consulta, $|Q| \le \prod_i |R_i|^{x_i}$. Com a melhor cobertura, o limite não pode ser reduzido por mais do que um fator que depende só da consulta.
:::
::: demonstracao Ideia da parte superior
Sorteie uma linha do resultado, todas com a mesma chance. A **entropia** desse sorteio, a medida da incerteza em bits, é $\log_2 |Q|$. Olhe só as colunas da tabela $i$: o que se vê é uma linha de $R_i$, então a entropia dessa parte é no máximo $\log_2 |R_i|$. O lema de Shearer diz que, quando os pesos cobrem cada atributo, a entropia do todo é no máximo a soma ponderada das entropias das partes. Logo $\log_2 |Q| \le \sum_i x_i \log_2 |R_i|$, e elevar 2 aos dois lados dá o limite.
:::

O enunciado, a prova completa e a construção que mostra que o limite é justo estão em Atserias, Grohe e Marx [@atserias2013, p. 2-8 da versão aberta]. Para o triângulo, os pesos $1/2, 1/2, 1/2$ dão a cada atributo duas metades, uma de cada tabela que o contém, e devolvem a raiz do produto. Para uma junção comum $R(a,b) \bowtie S(b,c)$, só os pesos $1, 1$ cobrem $a$ e $c$, e o limite é $|R| \cdot |S|$: em junções de duas tabelas, o pior caso é mesmo o produto.

## Juntar por atributo, e não por tabela, atinge o limite
Existe algoritmo que gaste tempo proporcional ao limite? Ngo, Porat, Ré e Rudra deram o primeiro para todas as junções naturais, em 2012 [@ngo2012, p. 1]. Pouco depois, Veldhuizen mostrou que o algoritmo já usado em um sistema comercial, o *leapfrog triejoin*, tinha a mesma garantia, a menos de um fator logarítmico [@veldhuizen2012, p. 1].

A ideia comum é trocar a unidade de trabalho. Em vez de completar uma tabela por vez, fixe um **atributo** por vez: escolha um valor de $a$, depois um de $b$ compatível, depois os de $c$ que estão ao mesmo tempo nas duas listas que restam. Para essa última etapa, percorra a lista **menor** e consulte a maior.

::: teorema Tempo da junção por atributo no triângulo
Com índices prontos, fixar $a$, depois $b$, e percorrer a menor das duas listas de $c$ custa, sem contar a fixação dos pares $(a,b)$, no máximo $\sqrt{|R| \cdot |S| \cdot |T|}$ passos.
:::
::: demonstracao
Para cada $(a,b)$ em $R$, o custo é o mínimo entre $s_b$, o número de linhas de $S$ com esse $b$, e $t_a$, o número de linhas de $T$ com esse $a$. O mínimo de dois números não passa da raiz do produto, então o custo total é no máximo $\sum_{(a,b) \in R} \sqrt{s_b\, t_a}$. Por Cauchy-Schwarz, com um fator 1 para cada linha de $R$, isso é no máximo $\sqrt{|R|} \cdot \sqrt{\sum_{(a,b) \in R} s_b\, t_a}$. A soma de dentro só cresce se incluirmos todos os pares $(a,b)$, e aí ela vale $\big(\sum_b s_b\big)\big(\sum_a t_a\big) = |S| \cdot |T|$.
:::

O programa conta passos na mesma rede em estrela.

```python rodar
def comparar(m):
    rede = {(0, i) for i in range(m + 1)}
    rede |= {(i, 0) for i in range(m + 1)}
    vizinhos = {}
    for de, para in rede:
        vizinhos.setdefault(de, set()).add(para)
    duas_a_duas = sum(len(vizinhos[b]) for a, b in rede)
    por_atributo = triangulos = 0
    for a, b in rede:
        listas = vizinhos[b], vizinhos[a]
        menor, maior = sorted(listas, key=len)
        por_atributo += 1 + len(menor)
        triangulos += len(menor & maior)
    return len(rede), duas_a_duas, por_atributo, triangulos


print("conexões  duas a duas  por atributo  triângulos")
for m in (100, 200, 400, 800):
    print("{:8} {:12} {:13} {:11}".format(*comparar(m)))
```

De 642.401 para 4.002 passos na maior rede. O ganho não veio de adivinhar melhor: o algoritmo não usou estatística nenhuma. Ele escolhe, para cada valor, o lado mais curto, e assim trata o vértice concentrado de um modo e os outros de outro. Ngo, Ré e Rudra leem assim o resultado: a causa do problema é a velha **assimetria** das chaves, e estes algoritmos são uma forma ótima de contorná-la [@ngo2013, p. 2].

Isso não faz deles a escolha padrão. Freitag e colegas puseram um algoritmo desse tipo no sistema Umbra. Trocar todas as junções por ele deixou as consultas comuns do TPC-H e do JOB mais lentas do que com junções de duas em duas, porque é preciso montar as estruturas de todas as tabelas. A versão deles decide caso a caso, e só usa a junção múltipla quando o intermediário cresceria. E mesmo na busca de triângulos em redes pequenas, o plano comum do próprio Umbra empatou com ela. A diferença apareceu no padrão de quatro vértices e nas redes grandes [@freitag2020, p. 1899-1900]. Propostas posteriores tentam apagar a fronteira. O Free Join trata os dois estilos como extremos de uma mesma família de planos [@wang2023, p. 1]. Outra linha separa cada junção em "achar os pares" e "expandir os pares", e adia a expansão [@birler2024, p. 3215]. Kaboli, em dissertação na Universidade de Edimburgo, estende a unificação a implementações por hash e por ordenação [@kaboli2024].

## Sem ciclos, dá para limpar as tabelas antes
Quando a consulta não tem ciclos, vale uma garantia ainda melhor, conhecida desde 1981. O **algoritmo de Yannakakis** usa semijunções para tirar de cada tabela as linhas que não participam de nenhum resultado, e só depois junta [@yannakakis1981; @koutris2026, p. 1].

::: experimento Limpar antes de juntar
Três tabelas em cadeia. A última só tem 5 linhas, e quase nada das primeiras sobrevive a ela.
```sql rodar
CREATE TABLE r AS SELECT i AS a, i % 10 AS b
  FROM range(1000) AS t(i);
CREATE TABLE s AS SELECT i % 10 AS b, i AS c
  FROM range(1000) AS t(i);
CREATE TABLE t AS SELECT i * 100 AS c, i AS d
  FROM range(5) AS t(i);

SELECT (SELECT count(*)
  FROM r JOIN s USING (b)) AS meio_sem_limpar,
       (SELECT count(*)
         FROM r JOIN s USING (b) JOIN t USING (c)) AS resultado;

CREATE TABLE s_limpa AS SELECT * FROM s SEMI JOIN t USING (c);
CREATE TABLE r_limpa AS SELECT *
  FROM r SEMI JOIN s_limpa USING (b);

SELECT (SELECT count(*) FROM s_limpa) AS s_limpa,
       (SELECT count(*) FROM r_limpa) AS r_limpa,
       (SELECT count(*)
         FROM r_limpa JOIN s_limpa USING (b)) AS meio_limpo,
       (SELECT count(*)
         FROM r_limpa JOIN s_limpa USING (b)
           JOIN t USING (c)) AS resultado;
```
:::

O intermediário caiu de 100.000 para 500 linhas, o tamanho da resposta. Uma passada de volta, de $R$ para $T$, completaria a limpeza no caso geral. Aqui, ela não mudaria nada.

::: teorema Depois da limpeza completa, nenhum passo passa da resposta
Se as tabelas não têm linhas repetidas, a consulta é acíclica e devolve todas as colunas, e toda linha de toda tabela participa de algum resultado, então toda junção parcial de tabelas vizinhas na árvore tem no máximo tantas linhas quanto a resposta.
:::
::: demonstracao
Tome uma linha da junção parcial de um conjunto conectado de tabelas da árvore. Escolha uma tabela vizinha ainda fora do conjunto. Como a consulta é acíclica, as colunas que ela divide com o conjunto estão todas na tabela a que ela se liga. A linha dessa tabela que está na junção parcial participa de algum resultado, logo tem par na vizinha. A junção parcial se estende. Repetindo, ela chega a um resultado completo. Duas linhas parciais diferentes diferem em alguma coluna, e as extensões guardam essa coluna, então geram respostas diferentes. Há, portanto, pelo menos uma resposta para cada linha parcial.
:::

O custo total fica proporcional à entrada mais a saída, para **qualquer** instância, e sem depender de estimativa. É uma promessa mais forte do que a de pior caso. Mesmo assim, nenhum sistema dominante implementa o algoritmo original: as três passadas custam caro, e um experimento citado pelos autores de uma revisão de 2026 mediu 2,4 vezes mais tempo, em média, do que junções comuns [@koutris2026, p. 1].

A versão prática troca a semijunção exata por um **filtro de Bloom**, um resumo pequeno que responde "talvez esteja" ou "com certeza não está". Zhao e colegas puseram essa ideia no DuckDB e sortearam 200 ordens de junção por consulta. Sem ela, a pior ordem do JOB, entre planos lineares, custou até 371 vezes a melhor. Com ela, até 1,6 vez; com planos de forma livre, até 7,7 [@zhao2025, p. 2 e 7]. A garantia vale para consultas acíclicas, que eram 94% das avaliadas. O título do artigo fala em derrubar o mito da ordem das junções. O resultado sustenta uma frase mais modesta: para consultas acíclicas, neste sistema e nestes testes, a ordem passou a importar pouco.

### Quanto custa um "talvez"
Um filtro de Bloom é uma fileira de $m$ bits, todos em zero no começo. Para guardar uma chave, $h$ funções de hash escolhem $h$ posições, que passam a valer 1. Para testar uma chave, olham-se as posições dela: se alguma vale 0, a chave não foi guardada. Se todas valem 1, talvez tenha sido, ou talvez outras chaves tenham ligado aqueles bits.

Com $n$ chaves guardadas, cada bit escapa de todos os $hn$ sorteios com probabilidade $(1 - 1/m)^{hn} \approx e^{-hn/m}$. Tratando os bits como independentes, a chance de um falso "talvez" é

$$ \Pr[\text{falso talvez}] \approx \left( 1 - e^{-hn/m} \right)^h $$

```python rodar
from hashlib import sha256
from math import exp


def posicoes(chave, bits, funcoes):
    for f in range(funcoes):
        resumo = sha256(f"{f}:{chave}".encode()).digest()
        yield int.from_bytes(resumo[:8], "big") % bits


def medir(por_chave, funcoes, guardadas=2000, de_fora=20000):
    bits = por_chave * guardadas
    filtro = bytearray(bits)
    for chave in range(guardadas):
        for p in posicoes(chave, bits, funcoes):
            filtro[p] = 1
    enganos = 0
    for chave in range(guardadas, guardadas + de_fora):
        lugares = posicoes(chave, bits, funcoes)
        enganos += all(filtro[p] for p in lugares)
    return enganos / de_fora


print("bits por chave  medido  previsto")
for por_chave, funcoes in ((4, 3), (8, 6), (10, 7), (16, 11)):
    previsto = (1 - exp(-funcoes / por_chave)) ** funcoes
    medido = medir(por_chave, funcoes)
    print(f"{por_chave:14} {medido:7.2%} {previsto:9.2%}")
```

Dez bits por chave deixam passar cerca de 1% das linhas inúteis. Uma chave de 8 bytes ocupa 64 bits, então o filtro custa menos de um sexto da lista de chaves. E o erro só tem um lado: ele pode guardar uma linha a mais, que a junção descarta depois, mas nunca joga fora uma linha que faria falta. É essa assimetria que permite usar um teste impreciso dentro de um cálculo exato. Ela se perde se o filtro precisar carregar valores para uma soma, limite que a revisão de 2026 também aponta [@koutris2026, p. 2].

## Com muitas máquinas, o custo é o que viaja
Em um cluster, a parcela cara deixa de ser a comparação e passa a ser a rede. Há duas saídas para juntar duas tabelas: copiar a pequena para todos, ou repartir as duas pela chave. As aulas "Shuffle: o custo de reagrupar" e "Estratégias de junção" mostram como o Spark faz e escolhe. Aqui interessa o que é **possível**.

O modelo de Beame, Koutris e Suciu tem $p$ servidores e conta duas coisas: o número de rodadas de troca e a **carga**, a maior quantidade de dados que um servidor recebe em uma rodada [@koutris2015; @beame2013, p. 3]. Para o triângulo, o plano usual gasta duas rodadas e faz viajar o intermediário gigante. O algoritmo HyperCube faz em uma só.

Organize os $p$ servidores em um cubo de lado $p^{1/3}$. Cada servidor tem um endereço de três coordenadas, uma para $a$, uma para $b$, uma para $c$. Uma linha $(a, b)$ de $R$ conhece duas coordenadas, $h_1(a)$ e $h_2(b)$, e não conhece a terceira. Então ela é copiada para os $p^{1/3}$ servidores daquela fileira. O triângulo $(a, b, c)$ se encontra no servidor $(h_1(a), h_2(b), h_3(c))$, que recebeu as três linhas.

```svg alt="Cubo de 4 por 4 por 4 servidores. Uma fileira de quatro, com as mesmas coordenadas de a e b, está destacada" legenda="Cada cubinho é um servidor. A linha (a, b) conhece duas coordenadas e é copiada ao longo da terceira. O servidor certo de cada triângulo recebe as três linhas dele."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><rect x="138" y="44" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="172" y="44" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="206" y="44" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="240" y="44" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="138" y="78" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="172" y="78" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="206" y="78" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="240" y="78" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="138" y="112" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="172" y="112" width="30" height="30" rx="4" fill="#facc15" stroke="#facc15" stroke-opacity="1" fill-opacity="1"/><rect x="206" y="112" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="240" y="112" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="138" y="146" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="172" y="146" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="206" y="146" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="240" y="146" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="112" y="64" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="146" y="64" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="180" y="64" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="214" y="64" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="112" y="98" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="146" y="98" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="180" y="98" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="214" y="98" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="112" y="132" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="146" y="132" width="30" height="30" rx="4" fill="#facc15" stroke="#facc15" stroke-opacity="1" fill-opacity="1"/><rect x="180" y="132" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="214" y="132" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="112" y="166" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="146" y="166" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="180" y="166" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="214" y="166" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="86" y="84" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="120" y="84" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="154" y="84" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="188" y="84" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="86" y="118" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="120" y="118" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="154" y="118" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="188" y="118" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="86" y="152" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="120" y="152" width="30" height="30" rx="4" fill="#facc15" stroke="#facc15" stroke-opacity="1" fill-opacity="1"/><rect x="154" y="152" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="188" y="152" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="86" y="186" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="120" y="186" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="154" y="186" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="188" y="186" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="60" y="104" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="94" y="104" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="128" y="104" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="162" y="104" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="60" y="138" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="94" y="138" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="128" y="138" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="162" y="138" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="60" y="172" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="94" y="172" width="30" height="30" rx="4" fill="#facc15" stroke="#facc15" stroke-opacity="1" fill-opacity="1"/><rect x="128" y="172" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="162" y="172" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="60" y="206" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="94" y="206" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="128" y="206" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="162" y="206" width="30" height="30" rx="4" fill="#17202c" stroke="#6aaeff" stroke-opacity="0.55" fill-opacity="0.82"/><rect x="172" y="112" width="30" height="30" rx="4" fill="#facc15" stroke="#0f1419" stroke-width="2"/><rect x="146" y="132" width="30" height="30" rx="4" fill="#facc15" stroke="#0f1419" stroke-width="2"/><rect x="120" y="152" width="30" height="30" rx="4" fill="#facc15" stroke="#0f1419" stroke-width="2"/><rect x="94" y="172" width="30" height="30" rx="4" fill="#facc15" stroke="#0f1419" stroke-width="2"/><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.4s" repeatCount="indefinite" path="M109 187L187 127"/></circle><text x="126" y="264" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">h2(b)</text><text x="54" y="178" fill="#6aaeff" font-size="16" text-anchor="end" font-weight="700">h1(a)</text><text x="242" y="226" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">h3(c)</text><path d="M198 234L276 174" stroke="#6aaeff" stroke-width="2"/><text x="392" y="122" fill="#facc15" font-size="15" text-anchor="end" font-weight="700">a linha (a, b)</text><text x="392" y="142" fill="#facc15" font-size="15" text-anchor="end">vai a 4 dos</text><text x="392" y="162" fill="#facc15" font-size="15" text-anchor="end">64 servidores</text></svg>
```

A conta da carga: são $3N$ linhas, cada uma com $p^{1/3}$ cópias, divididas por $p$ servidores.

$$ \frac{3N \cdot p^{1/3}}{p} = \frac{3N}{p^{2/3}} $$

::: experimento A carga com e sem uma chave concentrada
São 64 servidores em um cubo de lado 4. Na primeira rede, nenhuma chave se repete. Na segunda, toda linha de $R$ tem o mesmo $b$. O programa simula só o endereçamento, sem rede nem disco.
```python rodar
import random
from collections import Counter

N, LADO = 6000, 4
SERVIDORES = LADO**3
sorteio = random.Random(7)


def embaralhada():
    return sorteio.sample(range(N), N)


def pares():
    return list(zip(embaralhada(), embaralhada()))


def carga_repartindo(r, s):
    h = embaralhada()
    recebe = Counter(h[b] % SERVIDORES for a, b in r)
    recebe.update(h[b] % SERVIDORES for b, c in s)
    return max(recebe.values())


def carga_no_cubo(r, s, t):
    h1, h2, h3 = embaralhada(), embaralhada(), embaralhada()
    recebe = Counter()
    for x in range(LADO):
        recebe.update((h1[a] % LADO, h2[b] % LADO, x) for a, b in r)
        recebe.update((x, h2[b] % LADO, h3[c] % LADO) for b, c in s)
        recebe.update((h1[a] % LADO, x, h3[c] % LADO) for a, c in t)
    return max(recebe.values())


def medir(nome, r, s, t):
    print(nome)
    print(f"  repartir R e S por b: {carga_repartindo(r, s):>5}")
    print(f"  cubo com R, S e T:    {carga_no_cubo(r, s, t):>5}")


print("carga prevista no cubo:", 3 * N // LADO**2)
medir("sem repetição", pares(), pares(), pares())
concentrada = list(zip(range(N), [0] * N))
medir("um b concentrado", concentrada, pares(), pares())
```
:::

Sem repetição, o cubo recebe perto do previsto, 1.125. Repartir por $b$ parece melhor, mas faz só a primeira de duas junções. Com a chave concentrada, a repartição por $b$ manda a tabela $R$ inteira para um servidor, e o cubo só dobra a carga: as linhas de mesmo $b$ ainda se espalham pelos valores de $a$ e pelas cópias. A tese de Koutris mostra que o HyperCube resiste melhor à concentração do que os planos paralelos usuais [@koutris2015, resumo].

### Tratar as chaves pesadas à parte
Para uma junção de duas tabelas, a saída usual contra a concentração é antiga: descobrir as chaves pesadas e tratá-las de outro modo [@koutris2015, p. 55]. Uma linha de chave pesada da tabela grande pode ficar em qualquer servidor, desde que a linha correspondente da tabela pequena vá para todos.

Quando uma chave é pesada? A carga ideal de cada servidor é $|R|/p$. Uma chave com mais linhas do que isso estoura a carga sozinha, por melhor que seja o hash. Esse é o corte natural, e ele tem uma consequência boa: não pode haver mais do que $p$ chaves acima dele, porque cada uma consome mais de $|R|/p$ das $|R|$ linhas. A lista de exceções é sempre curta.

```python rodar
import random
from collections import Counter

SERVIDORES = 64
sorteio = random.Random(7)
vendas = [0] * 30_000
vendas += sorteio.choices(range(1, 1000), k=30_000)
clientes = list(range(1000))
destino = sorteio.sample(range(1000), 1000)


def carga(corte):
    pesadas = {k for k, n in Counter(vendas).items() if n > corte}
    recebe = Counter()
    for i, k in enumerate(vendas):
        recebe[(i if k in pesadas else destino[k]) % SERVIDORES] += 1
    for k in clientes:
        copias = range(SERVIDORES) if k in pesadas else [destino[k]]
        recebe.update(c % SERVIDORES for c in copias)
    return max(recebe.values()), len(pesadas), sum(recebe.values())


ideal = len(vendas) // SERVIDORES
print("carga ideal:", ideal)
for nome, corte in (("só hash", len(vendas)), ("com corte", ideal)):
    maior, pesadas, total = carga(corte)
    print(f"{nome:10} maior {maior:>6}  pesadas {pesadas}  total {total}")
```

Uma chave concentra metade das vendas. Só com hash, um servidor recebe 30 vezes a carga ideal, e os outros 63 esperam por ele. Com o corte, a maior carga fica perto da ideal, ao preço de 63 linhas copiadas a mais. Nos números do exemplo, inventados para a aula, o ganho é quase de graça. Ele deixa de ser quando a chave é pesada **dos dois lados**: aí o próprio resultado é um retângulo enorme, e só resta reparti-lo entre servidores.

### Existe um piso para uma rodada só
Beame, Koutris e Suciu também provam um piso. Em uma rodada, a carga de uma consulta conectada não pode ficar abaixo de cerca de $N / p^{1/\tau^*}$, em que $\tau^*$ é a **cobertura fracionária de vértices** da consulta: pesos nos atributos, em vez de pesos nas tabelas. Para o triângulo, $\tau^* = 3/2$, e o cubo atinge o piso em dados sem concentração [@beame2013, p. 3-4]. Dobrar o número de máquinas, então, divide a carga por $2^{2/3}$, cerca de 1,6, e não por 2. Nenhuma ferramenta escapa disso em uma rodada só.

Na outra ponta, há o caso comum do armazém de dados: uma tabela de fatos enorme com várias dimensões. Brito, em tese na USP, mostrou que no Hadoop o gargalo dessas junções em estrela era o derrame em disco e a rede. Combinando Spark com filtros de Bloom ou com difusão, reduziu o tempo em pelo menos 38%, em um cluster de 21 nós [@brito2017]. É a mesma ideia de limpar antes de juntar, aplicada à rede.

# quebre
## Seis defeitos que não geram mensagem
O filtro no lugar errado é um membro de uma família. Todos os casos abaixo rodam sem erro.

| Defeito | O que se vê | Teste que pega |
|---|---|---|
| Filtro da direita no `WHERE` | linhas a menos | comparar `count(*)` com o da tabela da esquerda |
| Chave repetida onde deveria ser única | linhas e somas a mais | contar chaves com mais de uma linha |
| Parte da chave esquecida | linhas a mais, em grupos regulares | comparar com a chave declarada das tabelas |
| Nulo em `NOT IN` | resultado vazio | trocar por `NOT EXISTS` e comparar |
| Chaves escritas de modos diferentes | linhas a menos | antijunção nos dois sentidos |
| Junção pela coluna errada de mesmo nome | número plausível | escrever a condição com `ON`, por extenso |

O quinto é o mais comum em integração de sistemas: `007` em um lado e `7` no outro, espaço no fim, acento digitado de dois modos. Os testes de contagem não apontam a causa, mas a antijunção mostra as linhas que sobraram, e dez delas costumam revelar o padrão. O sexto vem de `NATURAL JOIN`, que junta por **todas** as colunas de mesmo nome. Se alguém cria a coluna `atualizado_em` nas duas tabelas, a junção muda de significado sem ninguém editar a consulta.

```sql rodar
CREATE TABLE lojas AS SELECT *
  FROM (VALUES (1, 'Centro', '2026-01-05'),
    (2, 'Norte', '2026-01-05')) AS t(loja_id, nome, atualizado_em);
CREATE TABLE vendas AS SELECT *
  FROM (VALUES (1, 30, '2026-01-05'), (1, 45, '2026-01-06'),
    (2, 20, '2026-01-06')) AS t(loja_id, valor, atualizado_em);

SELECT count(*) AS linhas, sum(valor) AS total
  FROM vendas NATURAL JOIN lojas;
SELECT count(*) AS linhas, sum(valor) AS total
  FROM vendas JOIN lojas USING (loja_id);
```

O total caiu de 95 para 30, e 30 é um número que ninguém estranharia.

## O total que caiu e agradou
O quinto defeito da tabela, visto de perto, tem uma versão que custa caro: a linha que não encontra o seu **preço**. A excursão agora é mensal. Uma tabela guarda quantas pessoas foram a cada atividade, e outra, o preço por pessoa. Em abril estreou o rapel, e ninguém o cadastrou na tabela de preços. Os valores são inventados.

```sql rodar
CREATE TABLE idas AS SELECT *
  FROM (VALUES ('março', 'trilha', 30), ('março', 'canoa', 30),
    ('abril', 'trilha', 32), ('abril', 'canoa', 24),
    ('abril', 'rapel', 14)) AS t(mes, atividade, pessoas);
CREATE TABLE precos AS SELECT *
  FROM (VALUES ('trilha', 60), ('canoa', 90)) AS t(atividade, preco);

SELECT mes, sum(pessoas * preco) AS total
FROM idas JOIN precos USING (atividade)
GROUP BY mes ORDER BY mes DESC;

SELECT mes, count(*) AS itens, count(preco) AS com_preco,
       CASE WHEN count(*) = count(preco)
            THEN sum(pessoas * preco) END AS total
FROM idas LEFT JOIN precos USING (atividade)
GROUP BY mes ORDER BY mes DESC;
```

A primeira consulta diz que o gasto caiu de 4.500 para 4.080, uns 9%. O rapel saiu da conta porque a junção interna descarta quem não tem par. A segunda guarda todos os itens, conta quantos têm preço e só publica o total quando a cobertura está completa. Em abril, ela mostra 3 itens, 2 com preço e nenhum total.

Agora a cena. Davi coordena as excursões e recebeu o primeiro número na sexta-feira. No sábado, contou à associação que tinha economizado. Célia cuida do relatório de custos: ela não escolhe as atividades nem os preços, e responde pelo número. Na segunda, achou o furo. O preço do rapel era 110, o que dá 1.540 a mais. Abril tinha custado 5.620: um **aumento** de quase 25%.

Repare que ninguém estranhou a queda. Se o total tivesse subido 9%, alguém teria aberto a planilha no mesmo dia. Peter Ditto e David Lopez estudaram isso em três experimentos: informação que combina com a conclusão desejada é examinada com menos rigor, e quem recebia um resultado de exame ruim demorava mais a aceitá-lo e queria repeti-lo com mais frequência do que quem recebia um bom [@ditto1992]. Lemos o resumo. Eram exames e pessoas em laboratório, e a passagem para um relatório de custo é nossa. A regra que sai daí custa um minuto: **confira a boa notícia com o rigor que você daria à má.**

Célia tinha uma escolha desconfortável. Podia corrigir o número em silêncio no relatório de maio, e deixar Davi descobrir em público. Podia escrever para todo mundo e corrigi-lo diante da associação. Ligou para ele primeiro. Contou o que houve, com o valor, e disse que o relatório corrigido sairia às 17h. Davi ficou bravo, e com alguma razão: o número errado tinha saído da mesa dela. Ela disse isso antes que ele dissesse. A correção saiu às 17h, assinada pelos dois.

O custo de avisar primeiro é o tempo. Durante quatro horas, a associação continuou com a informação errada. Se alguém fosse decidir algo com ela nessa tarde, a ordem certa seria outra: avisar a todos já, e a Davi no mesmo minuto.

Sobrou a pergunta que a consulta não responde: **de quem é a tabela de preços?** Bruno faz as contratações e disse que só negocia. Davi disse que só escolhe. Célia, que só usa, estava virando dona por falta de outra pessoa. É comum: quem recusa um dado costuma recusar a cobrança que vem com ele. O que destravou foi trocar "dono da tabela" por uma tarefa com tamanho conhecido: quem fecha a contratação grava o preço no mesmo dia, dois minutos, umas três vezes por mês. Bruno aceitou isso. Tinha recusado algo sem fim.

Ficou combinado também o que a tela faz quando falta um preço. Ela não mostra um total menor. Mostra **o último mês fechado**, com o nome do mês e o aviso "abril em aberto: falta 1 preço de 3 itens". O relatório atrasa às vezes, e essa é a parte de que Davi não gosta. Na prática da autora, que é experiência e não pesquisa, atraso com motivo escrito desgasta menos a confiança do que um número que muda depois de comemorado. Quando bloquear e quando seguir com aviso está em [aula:gate].

::: exercicio A ligação de Célia
Escreva as três primeiras frases que Célia diz a Davi. Ele já contou a economia à associação.
:::

::: solucao
"Davi, o número de abril que eu te mandei na sexta estava errado, e o erro foi do relatório. Faltou o preço do rapel: o gasto foi 5.620, e não 4.080, então subiu em vez de cair. Quero te contar antes de corrigir para os outros, às 17h, e combinar com você como a associação fica sabendo."

**Critérios.** O fato vem na primeira frase? O valor certo aparece? Ela assume a parte dela sem culpar Bruno, que não está na conversa? Há uma hora marcada, que não depende de Davi concordar? Quem começou com "sabe aquele número?" fez o outro adivinhar. Quem perguntou "tudo bem se eu corrigir?" pôs em votação o que não se vota.
:::

Um degrau acima, quem é principal não procura o próximo furo na mão: põe a contagem de itens sem preço como teste em todo relatório que multiplica. Quem dirige faz a pergunta que ninguém fez no sábado, de preferência em voz alta e para as boas notícias: "e o que ficou de fora desta conta?".

## O pior plano vem de confiar demais em uma estimativa baixa
Quando a estimativa diz "uma linha", laços aninhados parecem a escolha mais barata. Se vierem cem mil, o banco percorre a outra tabela cem mil vezes. Leis e colegas isolaram esse caso no PostgreSQL 9.4. As consultas que não terminavam em tempo razoável tinham quase todas uma junção por laços, sem índice, escolhida por causa de uma estimativa baixa demais. Proibir essa opção eliminou os casos sem fim e não deixou nenhuma consulta mais lenta. Com mais uma mudança, a tabela de hash que cresce durante a execução, menos de 4% das consultas ficaram acima de duas vezes o tempo obtido com os números verdadeiros [@leis2015, p. 209].

A lição é de engenharia, não de estatística: um ganho pequeno não paga um risco de perda enorme. Ela também tem limite. Isso foi com índices só nas chaves primárias. Com índices também nas chaves estrangeiras, 40% das consultas passaram de duas vezes [@leis2015, p. 210]. Mais índices melhoram o desempenho geral, segundo os autores, e tornam a tarefa do otimizador mais difícil. Uma pessoa que cria um índice e vê **outra** consulta piorar não está imaginando coisas.

Existe uma garantia para quem consegue limitar o erro. Chame de **erro q** o fator entre o estimado e o real, sempre maior ou igual a 1. Moerkotte, Neumann e Steidl provaram que, se todas as estimativas intermediárias têm erro q de no máximo $q$, o plano escolhido custa no máximo $q^4$ vezes o ótimo, sob as hipóteses de custo do artigo [@moerkotte2009, p. 982]. Com $q = 2$, já são 16 vezes. O teorema mostra por que se mede o erro como razão, e também por que garantias desse tipo consolam pouco.

## O que a literatura corrigiu em si mesma
Um campo que mede tempo de máquina também erra. Quatro casos ajudam a ler o próximo artigo com cuidado.

**Um resultado foi corrigido.** Os autores do estudo de 2015 avisam, dez anos depois, que os números sobre a busca de ordem na versão de conferência estavam errados por um problema no tratamento dos dados, e que a versão de revista traz os corretos [@leis2025, p. 5532]. Muita gente ainda cita a primeira. Esta aula só usa dela as partes de estimativa e de execução.

**Uma tendência se inverteu com outros dados.** No conjunto de cinema, os sistemas subestimam. No SQLStorm, com mais de 18 mil consultas geradas por modelo de linguagem sobre dados reais, os mesmos autores observam o contrário: superestimação à medida que as junções aumentam [@leis2025, p. 5533; @schmidt2025, p. 4144]. As consultas novas têm agregações, junções externas e até condições de junção incorretas, que o conjunto antigo não tinha [@schmidt2025, p. 4153]. "Bancos subestimam junções" é uma frase sobre um teste, e não uma lei.

**Um ganho sumiu quando a avaliação ficou justa.** Lehmann, Sulimov e Stockinger padronizaram o modo de treinar e testar otimizadores aprendidos. Dependendo de como as consultas são divididas entre treino e teste, o PostgreSQL comum venceu quase todos os experimentos [@lehmann2024, p. 1565].

**A média escondeu a perda.** Praciano, em dissertação na Universidade Federal do Ceará, pôs um modelo de aprendizado no lugar do estimador do PostgreSQL. As estimativas melhoraram. Na consulta de maior ganho, o tempo caiu de mais de 40 mil para cerca de 5 mil, na unidade do gráfico. Na de maior perda, subiu de 70 mil para 160 mil, e o ganho total não passou de 2,5% [@praciano2020, p. 101]. Um relatório que mostrasse só a melhor consulta contaria outra história.

::: limite O que estes estudos não dizem sobre o seu banco
Quase todos usam uma máquina, dados que cabem na memória e consultas de leitura, sem gravação simultânea. O conjunto de cinema tem 3,6 GB em texto. Os próprios autores escrevem que ele não é representativo de cargas reais e que é pequeno demais para sistemas distribuídos [@leis2025, p. 5533]. Use os estudos para saber **o que medir**. O número que decide é o da sua consulta, com os seus dados.
:::

## Quando não juntar
A junção tem um custo que nem sempre vale:
- **Se você só quer saber se existe par**, use `EXISTS`. A semijunção não multiplica linhas e dispensa o `DISTINCT` posto depois para consertar a multiplicação.
- **Se os dois lados têm muitas linhas por chave**, agregue antes. Juntar pagamentos com visitas pela pessoa cria o retângulo; juntar o total de pagamentos com o total de visitas cria uma linha por pessoa.
- **Se a mesma junção roda milhares de vezes por dia sobre dados que mudam pouco**, guarde o resultado e aceite atualizá-lo. É troca de leitura por gravação, e a repetição guardada pode ficar velha.

# agora
## Exercícios do básico ao de qualificação
Tente cada um antes de abrir a solução. Os primeiros pedem contagem, os do meio pedem consulta e estimativa, e os últimos pedem prova.

::: exercicio Contar sem rodar
A tabela `alunos` tem 30 linhas, com `id` único. A tabela `notas` tem 100 linhas: 90 apontam para 25 alunos diferentes, 6 apontam para um aluno que não existe e 4 têm `aluno_id` nulo. Quantas linhas saem de `INNER`, `LEFT` (alunos à esquerda), `RIGHT`, `FULL`, `SEMI` e `ANTI` (alunos à esquerda)?
:::
::: solucao
`INNER`: 90, uma por nota com par, porque `id` é único. `ANTI`: 30 - 25 = 5. `SEMI`: 25. `LEFT`: 90 + 5 = 95. `RIGHT`: 100, porque cada nota sai exatamente uma vez, com ou sem aluno. `FULL`: 90 + 5 + 10 = 105. Confira pelas identidades: 25 + 5 = 30 e 95 + 10 = 105.
:::

::: exercicio Os limites do tamanho
$R$ tem 1.000 linhas e 50 chaves distintas. $S$ tem 200 linhas e 20 chaves distintas. Nenhuma chave é nula. Qual é o menor e o maior tamanho possível de $R \bowtie S$? Qual é a estimativa clássica?
:::
::: solucao
O menor é 0, se nenhuma chave coincide.

Para o maior, concentre as repetições em uma chave comum. $R$ precisa de ao menos uma linha para cada uma das outras 49 chaves, então a chave concentrada tem até 951 linhas. Em $S$, sobram 19 chaves, e a concentrada tem até 181. Se as outras 19 chaves de $S$ também existem em $R$, cada uma contribui com 1. O total é $951 \cdot 181 + 19 = 172.150$.

É o máximo porque mover uma linha da chave $i$ para a chave $j$ em $R$ muda a soma em $s_j - s_i$. Então vale a pena levar tudo o que puder para a chave com maior $s$, e o argumento é simétrico em $S$.

A estimativa clássica é $1000 \cdot 200 / 50 = 4.000$. O intervalo real vai de 0 a 172.150. As quatro estatísticas do enunciado não dizem mais do que isso.
:::

::: exercicio Consertar e provar
Esta consulta deveria listar **todas** as lojas com o total vendido em março. Ela perde lojas. Conserte de dois modos e diga por que os dois são equivalentes.
```sql
SELECT l.nome, sum(v.valor) AS total
FROM lojas AS l LEFT JOIN vendas AS v ON v.loja_id = l.id
WHERE v.mes = 3
GROUP BY l.nome;
```
:::
::: solucao
```sql rodar
CREATE TABLE lojas AS SELECT *
  FROM (VALUES (1, 'Centro'), (2, 'Norte'), (3, 'Sul'))
    AS t(id, nome);
CREATE TABLE vendas AS SELECT *
  FROM (VALUES (1, 3, 30), (1, 3, 45), (2, 2, 20))
    AS t(loja_id, mes, valor);

SELECT l.nome, coalesce(sum(v.valor), 0) AS total
FROM lojas AS l
  LEFT JOIN vendas AS v ON v.loja_id = l.id AND v.mes = 3
GROUP BY l.nome ORDER BY l.nome;

SELECT l.nome, coalesce(sum(v.valor), 0) AS total
FROM lojas AS l LEFT JOIN (SELECT *
  FROM vendas WHERE mes = 3) AS v ON v.loja_id = l.id
GROUP BY l.nome ORDER BY l.nome;
```
São equivalentes porque um par $(l, v)$ satisfaz `v.loja_id = l.id AND v.mes = 3` se e somente se $v$ está na tabela filtrada e satisfaz a igualdade. Os pares são os mesmos, logo as lojas sem par também são. Isso vale para condições que só olham a tabela **não preservada**. Uma condição sobre `lojas` no `ON` não elimina loja nenhuma: só faz com que ela fique sem par.

Agrupar por nome supõe nomes únicos. Se houver duas lojas "Centro", agrupe por `l.id, l.nome`.
:::

::: exercicio Um teto com uma estatística só
Você conhece $|R|$, $|S|$ e a maior frequência da chave em cada lado, $r_{\max}$ e $s_{\max}$. Dê um teto para $|R \bowtie S|$ e prove. Depois compare-o com o teto da raiz dos quadrados, da parte "Linha a linha", na tabela de visitas juntada com ela mesma.
:::
::: solucao
Cada linha de $R$ encontra no máximo $s_{\max}$ linhas, então $|R \bowtie S| \le |R| \cdot s_{\max}$. Pelo mesmo motivo, $|R \bowtie S| \le |S| \cdot r_{\max}$. Vale o menor dos dois. Quando a chave é única em $S$, $s_{\max} = 1$, e o teto vira $|R|$: a regra do começo da aula é um caso deste.
```sql rodar
CREATE TABLE visitas AS
SELECT k FROM range(1, 101) AS chaves(k), range(0, 200 // k)
  AS copias(i);

WITH g AS (SELECT k, count(*) AS n FROM visitas GROUP BY k)
SELECT sum(n * n)::BIGINT AS tamanho_real,
       (sum(n) * max(n))::BIGINT AS teto_do_maximo,
       round(sqrt(sum(n * n)) * sqrt(sum(n * n)))::BIGINT
         AS teto_dos_quadrados
FROM g;
```
O teto dos quadrados é exato quando a tabela se junta com ela mesma, porque as duas sequências são proporcionais, a condição de igualdade em Cauchy-Schwarz. O do máximo passa três vezes do real, mas usa um número que qualquer banco obtém contando as linhas de cada chave e tomando a maior contagem. Em uma junção longa, os tetos se encadeiam por multiplicação, e a folga também: por isso vale guardar mais do que o máximo.
:::

::: exercicio Achar o limite AGM
Calcule a melhor cobertura fracionária e o limite, com $N$ linhas em cada tabela, para: (a) a cadeia $R(a,b) \bowtie S(b,c) \bowtie T(c,d)$; (b) o ciclo de quatro $R(a,b) \bowtie S(b,c) \bowtie T(c,d) \bowtie U(d,a)$; (c) a estrela $R(a,b) \bowtie S(a,c) \bowtie T(a,d)$.
:::
::: solucao
**(a)** Só $R$ contém $a$ e só $T$ contém $d$, então $x_R = x_T = 1$. Com isso, $b$ e $c$ já estão cobertos, e $x_S = 0$. O limite é $N^2$.

**(b)** Somando as quatro exigências ($x_R + x_U \ge 1$, $x_R + x_S \ge 1$, $x_S + x_T \ge 1$ e $x_T + x_U \ge 1$), cada peso aparece duas vezes, então a soma dos pesos é ao menos 2. Os pesos $1/2$ atingem 2. O limite é $N^2$. O ciclo de quatro, ao contrário do triângulo, não fica abaixo de $N^2$.

**(c)** Os atributos $b$, $c$ e $d$ aparecem em uma tabela cada, então os três pesos são 1, e o limite é $N^3$. É atingido quando $a$ tem um único valor.

Para provar que uma cobertura é ótima, ache pesos nos **atributos** que somem o mesmo e não passem de 1 em nenhuma tabela. É a dualidade da programação linear. Em (a), ponha 1 em $a$ e em $d$. Em (b), $1/2$ em cada um dos quatro. Em (c), 1 em $b$, $c$ e $d$.
:::

::: exercicio Nível de qualificação: quando agregar antes é correto
Seja $R(k, x)$ e $S(k, y)$, com repetições nos dois lados e sem nulos. Prove que, para cada $k$,
$$ \sum_{(r, s) \in R \bowtie S,\; r.k = k} r.x = s_k \cdot \sum_{r \in R,\; r.k = k} r.x $$
Use o resultado para dizer exatamente quando a soma de $x$ depois da junção está certa. Depois decida se o mesmo vale para `max(x)` e para `avg(x)`.
:::
::: solucao
Fixe $k$. Os pares com essa chave são todas as combinações das $r_k$ linhas de $R$ com as $s_k$ linhas de $S$. Cada linha $r$ aparece em exatamente $s_k$ pares. Trocando a ordem da soma, cada $r.x$ entra $s_k$ vezes, o que dá a igualdade.

A soma total depois da junção é $\sum_k s_k X_k$, com $X_k$ a soma de $x$ na chave $k$. Ela é igual a $\sum_k X_k$ para **quaisquer** valores de $x$ se e somente se $s_k = 1$ para toda chave de $R$. Se algum $s_k \ne 1$, ponha $x = 1$ em uma linha dessa chave e 0 nas outras, e as somas diferem. Logo, somar depois é seguro exatamente quando a chave é única em $S$ e toda chave de $R$ tem par.

Para `max`, repetir valores não muda o máximo. A única exigência é que nenhuma chave se perca, isto é, $s_k \ge 1$. Para `avg` dentro de uma chave, numerador e denominador são multiplicados por $s_k$, e a média se mantém se $s_k \ge 1$. A média **geral**, não: ela passa a pesar cada chave por $s_k$. Uma chave com cem pares domina o resultado, e nenhum total estranho aparece para avisar.
:::

## Um roteiro de pesquisa que cabe em quatro semanas
A pergunta: *nas consultas que a sua equipe roda, em que forma de consulta a estimativa do banco erra mais?* Ela é pequena, usa dados que você já tem e raramente foi respondida para a sua organização.

1. **Amostra.** Sorteie 50 consultas com três junções ou mais do registro de consultas de uma semana. Sorteie, em vez de escolher as lentas: a lentidão é efeito do erro, e escolher por ela enviesa a resposta.
2. **Medida.** Para cada operador do plano, colha linhas estimadas e reais com `EXPLAIN ANALYZE`, em uma cópia dos dados. Calcule o erro q e guarde a direção: para mais ou para menos.
3. **Classificação.** Anote, por junção, se a chave é única em um lado, se há filtro nas duas tabelas, se há nulos na chave e a profundidade no plano. Faça isso antes de olhar o erro.
4. **Análise.** Mostre a mediana e os percentis 90 e 95 por grupo. Médias de erro q são dominadas por um único caso extremo.
5. **Intervenção.** Escolha uma causa e mude uma coisa: atualizar estatísticas, criar estatística de várias colunas, declarar uma chave. Meça de novo as mesmas consultas, inclusive as que não deveriam mudar.

O PostgreSQL permite estatísticas sobre dependências entre colunas de uma mesma tabela [@pgstats]. Elas não cobrem a correlação que atravessa a junção. Se o seu maior erro estiver ali, você chegou ao problema aberto da próxima parte.

As ameaças à validade são três. Uma semana pode não representar o mês. Consultas repetidas contam várias vezes, então agrupe as iguais. E as consultas canceladas por demora, que são as mais interessantes, não terminam e não têm número real: registre quantas foram, porque excluí-las em silêncio faz o banco parecer melhor do que é.

# lembrar
## O que está provado, o que foi medido e o que é escolha
| Afirmação | Que tipo é | O que a derrubaria |
|---|---|---|
| A junção interna tem $\sum_k r_k s_k$ linhas | prova | nada, para igualdade |
| Um filtro que rejeita nulos torna interna a junção à esquerda | prova | nada, com a definição dada |
| Planos de duas em duas tabelas podem custar $N^2$ para uma resposta de tamanho $N$ | prova, com exemplo | nada, para consultas em ciclo |
| Os sistemas subestimam junções | medida, em um conjunto de dados | já não vale no SQLStorm |
| O hash particionado compensa | medida, dependente do contexto | largura da linha, fração com par, o sistema em volta |
| Prefira `NOT EXISTS` a `NOT IN` | recomendação | coluna declarada `NOT NULL`, em que os dois coincidem |

::: debate Estimar melhor, limitar por cima ou deixar de depender?
Três grupos respondem ao mesmo problema, o de escolher um plano sem saber os tamanhos.

**Estimar melhor, com aprendizado.** Kipf e colegas treinaram uma rede com consultas e seus tamanhos reais, mirando a correlação que atravessa junções, e relatam estimativas bem melhores [@kipf2018, p. 1]. Han e colegas puseram os métodos dentro do PostgreSQL. Os que modelam os dados trouxeram ganho notável, a maioria dos outros quase não melhorou a linha de base, e o erro q não previu bem o tempo da consulta [@han2021, p. 1-2]. Wang e colegas concluem que os modelos são mais precisos em dados parados, mas caros de treinar, e que não acompanham atualizações rápidas [@wangx2021, p. 1640].

**Limitar por cima.** Um teto garantido evita o desastre da estimativa baixa demais. O SafeBound usa a sequência de graus da chave, isto é, quantas vezes cada valor se repete, e relata tempo total até 80% menor do que o do PostgreSQL [@deeds2022, p. 1]. O LpBound resume os graus em normas e resolve um programa linear, na linha do limite AGM. Os autores reconhecem que ele ainda não trata condições de intervalo entre tabelas nem consultas aninhadas, e que pode superestimar bastante [@zhang2025, p. 1 e 25].

**Depender menos.** Perron e colegas propõem parar no meio, contar e replanejar, com ganho de 27% nas 20 consultas mais longas do teste [@perron2019, p. 1]. Os filtros da família de Yannakakis tornam a ordem quase indiferente nas consultas acíclicas [@zhao2025].

Leis e colegas, dez anos depois do estudo que reabriu o assunto, observam que os métodos aprendidos ainda não tiveram adoção ampla, que estimativas heurísticas costumam ficar mais perto do valor real do que os tetos, e que as técnicas de execução continuam melhores quando a ordem é boa. Eles esperam uma combinação [@leis2025, p. 5534-5535]. Do outro lado, Wu relata, em tese de 2026, preditores leves em uso em bancos comerciais, desenhados junto com o sistema, e não para vencer em precisão [@wu2026]. As duas afirmações cabem juntas: adoção pontual não é adoção ampla.
:::

A leitura desta aula, que não é a de nenhum dos estudos: os três grupos trocam o tipo de erro. O primeiro reduz o erro típico, o segundo elimina uma direção do erro, e o terceiro diminui o preço de errar. Para um sistema que atende gente, a cauda importa mais do que a média, e isso favorece os dois últimos.

## Problemas em aberto e como atacá-los
::: aberto Correlação que atravessa a junção
**Pergunta.** Que resumo pequeno e atualizável dos dados permite estimar uma junção filtrada dos dois lados, com erro limitado?
**Estado.** O estudo de 2015 chamou o tema de fronteira [@leis2015, p. 210]. A retrospectiva de 2025 diz que ainda falta uma solução robusta [@leis2025, p. 5534].
**Método.** Comparar resumos de mesmo tamanho em bytes, e não modelos de tamanhos livres. Medir tempo de plano, tempo após atualização e percentil 99, e não só o erro q mediano.
**Dados.** O conjunto de cinema, o STATS e um registro real anonimizado.
**Ameaça.** Ajustar-se ao teste: os autores do JOB alertam para esse risco no próprio conjunto [@leis2025, p. 5535].
**O que mudaria a conclusão.** Um limite inferior: uma prova de que resumos abaixo de certo tamanho não conseguem.
:::

::: aberto Ainda precisamos do otimizador?
**Pergunta.** Se algoritmos ótimos por instância tornam a ordem pouco importante, o que sobra para o otimizador?
**Estado.** Uma revisão de 2026 registra o debate: um método vai bem com qualquer plano, e em outros um plano melhor ainda dá execução mais rápida. Usar todos os índices disponíveis também segue em aberto [@koutris2026, p. 4].
**Método.** Fixar o sistema e variar só a ordem, com e sem a redução por semijunção, em consultas com índices, agregação e junções externas.
**Dados.** Consultas acíclicas e cíclicas, separadas, com a fração de linhas sem par controlada.
**Ameaça.** Se quase toda linha tem par, limpar é desperdício. O resultado depende dessa fração, que precisa ser relatada.
**O que mudaria a conclusão.** Cargas reais em que a ordem ainda valha mais de duas vezes depois da redução.
:::

::: aberto Achar um triângulo em tempo quase linear
**Pergunta.** Existe algoritmo que decide se há **algum** triângulo entre $m$ conexões em tempo quase proporcional a $m$?
**Estado.** Decidir é diferente de listar. Com multiplicação rápida de matrizes de expoente $\omega$, dá para decidir em cerca de $m^{2\omega/(\omega+1)}$, o que chegaria a $m^{4/3}$ se $\omega$ fosse 2. Supõe-se que tempo quase linear seja impossível, mas é uma hipótese, e muitos limites para consultas cíclicas dependem dela [@mengel2025, p. 5].
**Método.** Teoria: reduções entre problemas e novos algoritmos.
**O que mudaria a conclusão.** Um algoritmo quase linear derrubaria a hipótese e os limites que se apoiam nela.
:::

::: aberto Que consultas têm ordem ótima em tempo polinomial?
**Pergunta.** Achar a melhor árvore livre, sem produto cartesiano, para consultas cujo grafo é uma árvore: polinomial ou NP-difícil?
**Estado.** A edição de 2026 do livro de Moerkotte marca o caso como aberto, entre a cadeia, que é polinomial, e o grafo geral, que é NP-difícil [@moerkotte2026, p. 45].
**Método.** Procurar uma redução a partir de um problema de partição, ou uma propriedade de troca que permita ordenar os ramos.
**Ameaça.** O resultado depende da função de custo. Um teorema para "soma dos intermediários" pode não valer para um custo com memória limitada.
:::

Ngo reuniu em 2018 outras perguntas teóricas, entre elas se o limite baseado em entropia, o mais justo de todos, é sequer computável [@ngo2018, p. 19]. A lista tem alguns anos: antes de investir em uma delas, procure quem a citou desde então.

## Como continuar estudando
Três leituras abertas, nesta ordem. O artigo de Leis e colegas de 2015 mostra como isolar as partes de um sistema em um experimento [@leis2015]. O levantamento de Ngo, Ré e Rudra apresenta os algoritmos ótimos a partir do triângulo [@ngo2013]. O livro de Moerkotte, ainda em construção e de acesso livre, traz as provas das equivalências e as tabelas de complexidade [@moerkotte2026].

Neste curso, "A junção que duplica dinheiro" trata do retângulo com valores, "Índice e plano de execução" ensina a ler a escolha do banco, e "Estratégias de junção" leva a decisão para o Spark.
