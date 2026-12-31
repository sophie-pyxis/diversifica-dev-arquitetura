# ideia
## Três decisões chegam à reunião com um nome só
A parte curta separou duas perguntas: que forma tem a dimensão e o que se constrói primeiro. Na prática há uma terceira, escondida atrás das outras duas: **onde mora o detalhe**.

| Decisão | Um lado | O outro lado |
|---|---|---|
| Forma da dimensão | estrela: a hierarquia inteira na linha do produto | floco: uma tabela por nível |
| Ordem da construção | um processo por vez, até o painel | uma base integrada antes dos painéis |
| Casa do detalhe | no modelo dimensional, junto dos resumos | na base normalizada; os recortes saem dela |

As três são independentes. Dá para ter uma base central em terceira forma normal que entrega estrelas, ou processos entregues um a um com dimensões em floco. "Somos Kimball" e "somos Inmon" descrevem pacotes prontos dessas respostas. Pergunte pelas três, e muita discussão termina na primeira meia hora.

Margy Ross, do lado de Kimball, põe a briga nas duas últimas linhas da tabela. Para ela, as diferenças fundamentais são a exigência de uma estrutura normalizada antes do modelo dimensional e o tratamento do dado mais fino [@ross2004]. A forma da dimensão nem entra na lista.

## A forma tem uma definição exata
::: definicao Hierarquia, estrela e floco
Uma **hierarquia** é uma cadeia de regras $A_0 \to A_1 \to \dots \to A_k$: cada produto tem uma categoria, e cada categoria tem um setor. Na **estrela**, uma tabela guarda $A_0, A_1, \dots, A_k$ juntos. No **floco**, há uma tabela para cada seta, ligada à seguinte por uma chave.
:::

As setas são as dependências funcionais de [aula:normal]. Lida assim, a estrela para na segunda forma normal, porque setor depende de categoria, que não é chave. O floco vai até a terceira.

Mark Levene e George Loizou deram ao floco uma teoria própria em 2003. Para eles, o esquema é uma árvore com o fato na raiz, e a estrela é o caso particular em que a árvore tem **altura um** [@levene2003, p. 9]. Provaram que, em um floco bem formado, cada tabela pode ser atualizada sozinha, desde que as referências continuem valendo, sem que o conjunto se contradiga [@levene2003, p. 4 e 13]. É a garantia que a estrela da parte curta não tinha quando alguém escreveu "livros" com minúscula.

E terminam com uma frase que os defensores do floco citam pouco. Como o fato domina o tamanho do banco, não está claro que normalizar as dimensões compense a perda de simplicidade [@levene2003, p. 19].

## Entre a tabela única e o floco há uma escala
Daniel Moody e Mark Kortink mostram que estrela e floco são dois pontos de uma linha mais comprida. Eles partem do modelo normalizado e aplicam uma operação, **recolher a hierarquia**: copiar o nível de cima para dentro do nível de baixo. Quanto mais se recolhe, menos tabelas e mais repetição [@moody2000, p. 5-6 e 5-11].

```svg alt="Cinco formas em ordem: da tabela única, com uma tabela e muita repetição, ao floco, com muitas tabelas e nenhuma" legenda="Cada linha é um ponto da escala de Moody e Kortink. Os números de quadrados e círculos são ilustrativos: mostram o sentido da troca, e não uma medida."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="150" y="24" fill="#a9b7c6" font-size="15" text-anchor="start">tabelas</text><text x="300" y="24" fill="#a9b7c6" font-size="15" text-anchor="start">repetição</text><text x="136" y="58" fill="#6aaeff" font-size="15" text-anchor="end" font-weight="700">tabela única</text><rect x="150" y="44" width="10" height="18" rx="2" fill="#6aaeff"/><circle cx="306" cy="53" r="6" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="322" cy="53" r="6" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="338" cy="53" r="6" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="354" cy="53" r="6" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="370" cy="53" r="6" fill="none" stroke="#6aaeff" stroke-width="3"/><text x="136" y="96" fill="#34d399" font-size="15" text-anchor="end" font-weight="700">em terraços</text><rect x="150" y="82" width="10" height="18" rx="2" fill="#34d399"/><rect x="163" y="82" width="10" height="18" rx="2" fill="#34d399"/><rect x="176" y="82" width="10" height="18" rx="2" fill="#34d399"/><circle cx="306" cy="91" r="6" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="322" cy="91" r="6" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="338" cy="91" r="6" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="354" cy="91" r="6" fill="none" stroke="#34d399" stroke-width="3"/><text x="136" y="134" fill="#facc15" font-size="15" text-anchor="end" font-weight="700">estrela</text><rect x="150" y="120" width="10" height="18" rx="2" fill="#facc15"/><rect x="163" y="120" width="10" height="18" rx="2" fill="#facc15"/><rect x="176" y="120" width="10" height="18" rx="2" fill="#facc15"/><rect x="189" y="120" width="10" height="18" rx="2" fill="#facc15"/><rect x="202" y="120" width="10" height="18" rx="2" fill="#facc15"/><circle cx="306" cy="129" r="6" fill="none" stroke="#facc15" stroke-width="3"/><circle cx="322" cy="129" r="6" fill="none" stroke="#facc15" stroke-width="3"/><circle cx="338" cy="129" r="6" fill="none" stroke="#facc15" stroke-width="3"/><text x="136" y="172" fill="#c084fc" font-size="15" text-anchor="end" font-weight="700">estrela em grupo</text><rect x="150" y="158" width="10" height="18" rx="2" fill="#c084fc"/><rect x="163" y="158" width="10" height="18" rx="2" fill="#c084fc"/><rect x="176" y="158" width="10" height="18" rx="2" fill="#c084fc"/><rect x="189" y="158" width="10" height="18" rx="2" fill="#c084fc"/><rect x="202" y="158" width="10" height="18" rx="2" fill="#c084fc"/><rect x="215" y="158" width="10" height="18" rx="2" fill="#c084fc"/><circle cx="306" cy="167" r="6" fill="none" stroke="#c084fc" stroke-width="3"/><circle cx="322" cy="167" r="6" fill="none" stroke="#c084fc" stroke-width="3"/><text x="136" y="210" fill="#f472b6" font-size="15" text-anchor="end" font-weight="700">floco</text><rect x="150" y="196" width="10" height="18" rx="2" fill="#f472b6"/><rect x="163" y="196" width="10" height="18" rx="2" fill="#f472b6"/><rect x="176" y="196" width="10" height="18" rx="2" fill="#f472b6"/><rect x="189" y="196" width="10" height="18" rx="2" fill="#f472b6"/><rect x="202" y="196" width="10" height="18" rx="2" fill="#f472b6"/><rect x="215" y="196" width="10" height="18" rx="2" fill="#f472b6"/><rect x="228" y="196" width="10" height="18" rx="2" fill="#f472b6"/><rect x="241" y="196" width="10" height="18" rx="2" fill="#f472b6"/><rect x="254" y="196" width="10" height="18" rx="2" fill="#f472b6"/><rect x="267" y="196" width="10" height="18" rx="2" fill="#f472b6"/><text x="300" y="210" fill="#a9b7c6" font-size="15" text-anchor="start">nenhuma</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" begin="0s" repeatCount="indefinite" path="M143 40V232"/></circle><text x="200" y="254" fill="#a9b7c6" font-size="15" text-anchor="middle">recolher sobe; separar desce</text></svg>
```

O quarto ponto da escala é uma proposta deles, a **estrela em grupo**: uma estrela que só separa em outra tabela o pedaço de hierarquia que duas dimensões dividem [@moody2000, p. 5-9]. "Linha a linha" mostra por que esse pedaço merece tratamento especial. Para os autores, nenhum dos dois extremos, estrela pura ou floco puro, é a melhor resposta.

## Cada escola conta a outra em uma versão mais fraca
Vale ler os dois lados na fonte, porque o retrato que um faz do outro é o que costuma chegar às reuniões.

**Bill Inmon** voltou ao assunto em dezembro de 2025. Para ele, a essência da fábrica corporativa é ter um lugar que dá a palavra final sobre qual dado está certo, e o único fornecedor dos recortes é esse lugar. Ele admite que isso é demorado e trabalhoso. Descreve a primeira versão da arquitetura de Kimball como cópia de dados das aplicações, rápida e sem integração, e diz que as dimensões conformadas vieram depois, cobrindo só parte dos atributos [@inmon2025].

**Margy Ross** respondia a isso já em 2004. Para ela, o trabalho de Kimball planeja o acordo entre áreas desde o começo. Normalizar, por si só, não pressiona ninguém a resolver diferenças: um modelo em terceira forma normal pode guardar três cadastros de cliente que não se falam. E guardar o detalhe duas vezes custa caro [@ross2004].

Os dois concordam em um ponto, e ele vale mais do que a briga: recortes feitos por área, sem combinar nada, não se sustentam.

::: debate O que cada lado tem razão em temer
**Inmon teme** que "depois a gente integra" nunca chegue. A dimensão conformada depende de um acordo que ninguém é obrigado a fazer, e [aula:conforme] mostra por que ele falha.

**Ross teme** que a base perfeita seja construída para ninguém. Ela mede o sucesso pelo uso, e não pela qualidade do modelo.

Os dois vendem cursos, livros e consultoria. Nenhum dos textos traz medição.
:::

## Vizinhos com que se confunde
- **Tabela larga única.** É a ponta esquerda da escala. Quanto espaço ela ocupa em sistemas reais está em [aula:oltp].
- **Bronze, silver e gold**, em [aula:medallion]. Dizem o que foi conferido em cada camada, e não a forma das tabelas.
- **Malha de dados**, em [aula:mesh2]. Muda quem é dono; cada dono ainda escolhe a forma.
- **Data Vault**, em [aula:vault]. É outra resposta para a base integrada: em vez de decidir quem tem razão antes de gravar, grava o que cada sistema disse.

# imagine
## Os canos acertam no preço e enganam na água
A cidade dos dez bairros mostra bem a troca. Quem cava a rede inteira paga meses antes da primeira torneira. Quem vai por bairro abre torneiras cedo e depende de todos usarem o mesmo cano.

A imagem engana em três pontos.

**A água é a mesma em todo lugar.** Em dados, não. O cano pode encaixar com perfeição e trazer de cada bairro uma definição diferente de "cliente". Medida de cano é a parte barata do acordo.

**Cano enterrado custa caro para trocar.** Uma estrela gerada por programa pode ser apagada e refeita na mesma noite, se a origem ainda estiver guardada. Isso torna a segunda estratégia menos arriscada do que a obra sugere, e só enquanto ninguém editar a estrela à mão.

**Ninguém pergunta quem mora no último bairro.** A ordem das entregas é uma decisão sobre pessoas. Quem fica em décimo passa anos no balde. A parte "Veja rodar" põe essa espera em uma conta.

# preveja
## Três apostas antes de seguir
1. Que parte do espaço se poupa ao transformar uma dimensão de 10 mil produtos em floco?
2. Pessoas entendem melhor uma estrela do que um modelo relacional comum? Em quanto?
3. Uma equipe entrega cada área em dois meses. Outra gasta seis meses na base e depois um mês por área. Com oito áreas, quem termina antes? E quem fez as áreas esperarem menos?

A terceira tem uma resposta que parece contradição. Ela está na próxima parte.

## O espaço que o floco poupa é quase sempre pequeno
A estrela repete os nomes de cima em cada membro da dimensão. O custo é o número de membros vezes o tamanho dos nomes, e o número de vendas não entra na conta.

```python rodar
def sobra(membros, fatos, bytes_nomes, bytes_fato=40):
    repetido = membros * bytes_nomes
    total = fatos * bytes_fato + membros * (60 + bytes_nomes)
    return repetido, repetido / total


casos = {
    "produtos, 10 mil": (10_000, 50_000_000),
    "clientes, 2 milhões": (2_000_000, 50_000_000),
    "clientes, 40 milhões": (40_000_000, 50_000_000),
}
for nome, (membros, fatos) in casos.items():
    bytes_, parte = sobra(membros, fatos, bytes_nomes=40)
    print(f"{nome:<21}{bytes_ / 1e6:>8,.1f} MB{parte:>8.2%}")
```

Os tamanhos são inventados e não incluem compressão. No caso comum, a economia é de dois centésimos de um por cento. Ela só pesa quando a dimensão tem quase tantas linhas quanto o fato. Ney de Carvalho, em dissertação de 2003 na Universidade Federal de Pernambuco, relata a mesma crítica com os números de Kimball e Ross: as dimensões ocupariam menos de 10% do espaço, e a economia do floco não chegaria a 1% [@carvalho2003, p. 55].

Quem defende o floco pelo disco está usando o argumento mais fraco que ele tem.

## "A estrela é mais compreensível" foi testado, e não ganhou
O Kimball Group recomenda evitar o floco porque as pessoas teriam dificuldade de entendê-lo e percorrê-lo [@kimballfloco]. É uma opinião de quem viu muitos projetos. David Schuff, Karen Corral e Ozgur Turetken compararam a estrela com o esquema relacional tradicional em um experimento. O tipo de esquema não mudou de modo significativo o desempenho em reconhecer o que o modelo contém. Na tarefa de **propor mudanças** no modelo, o relacional foi até um pouco melhor. Os autores notam que isso contradiz achados anteriores [@schuff2011].

Lemos só o resumo, que não diz quantas pessoas participaram nem quem eram. O estudo também não compara estrela com floco, e não mede quem escreve consultas todos os dias. Ele tira a certeza da frase, e não a inverte. O experimento de Bowen e colegas, em [aula:normal], aponta para o outro lado: mais expressividade e mais tamanho pioraram as consultas.

A regra prática que sobra: não decida pela compreensão alheia sem mostrar os dois desenhos a três pessoas que vão usá-los.

# rodar
## Três junções não custam três vezes uma
No exemplo da livraria, a estrela fez uma junção, e o floco, três. O trabalho também triplicou? Depende da ordem.

Conte **buscas**: cada vez que uma linha precisa achar o seu par em outra tabela. Se a consulta começa pelas vendas e vai subindo, cada venda faz três buscas. Se começa pela ponta, ela monta primeiro a dimensão inteira, que é pequena, e cada venda busca uma vez.

::: teorema O floco resolvido antes custa quase o mesmo
Seja $F$ o número de fatos e $D_0, D_1, \dots, D_k$ o número de linhas em cada nível da hierarquia, do mais fino ao mais alto. Percorrer a hierarquia a partir dos fatos custa $(k+1)F$ buscas. Montar antes a dimensão custa $D_0 + D_1 + \dots + D_{k-1}$ buscas, mais $F$.
:::
::: demonstracao
No primeiro caso, cada fato busca o produto, depois a categoria, e assim até o nível $k$: são $k+1$ buscas por fato. No segundo, cada linha do nível $i$, com $i < k$, busca uma vez o seu pai. O resultado tem uma linha por membro do nível mais fino, e cada fato busca nela uma vez. A escolha é entre multiplicar $F$ e somar os níveis.
:::

```python rodar
import duckdb

b = duckdb.connect()
b.execute("""
CREATE TABLE setor AS SELECT range AS id FROM range(5);
CREATE TABLE categoria AS SELECT range AS id,
  range % 5 AS setor_id FROM range(50);
CREATE TABLE produto AS SELECT range AS id,
  range % 50 AS categoria_id FROM range(2000);
CREATE TABLE venda AS SELECT range % 2000 AS produto_id,
  range % 7 AS valor FROM range(200000);
""")


def linhas(tabela):
    pedido = f"SELECT count(*) FROM {tabela}"
    return b.execute(pedido).fetchall()[0][0]


v, p, c = map(linhas, ("venda", "produto", "categoria"))
print("venda primeiro:   ", f"{v + v + v:>7,} buscas")
print("dimensão primeiro:", f"{c + p + v:>7,} buscas")
print("estrela:          ", f"{v:>7,} buscas")
```

São 202.050 contra 200 mil da estrela: 1% a mais. O programa conta linhas e aplica a fórmula; ele não mede tempo. A diferença que se sente em um banco vem de outra parte: de o otimizador **achar** a boa ordem.

A pesquisa recente tirou muito peso dessa parte. Bailu Ding e colegas estudaram consultas em estrela e em floco com filtros que eliminam linhas cedo. Com hipóteses que eles declaram (chaves únicas do lado da dimensão, filtros sem erro, uma família de planos), a melhor ordem está entre $n + 1$ candidatas, em vez de um número que cresce exponencialmente. O resultado é o mesmo para as duas formas [@ding2020, p. 5 e 7]. Junyi Zhao e colegas puseram no DuckDB uma técnica que reduz as tabelas antes de juntá-las. Entre ordens sorteadas da mesma consulta, a pior levou no máximo 1,6 vez o tempo da melhor, para as consultas sem ciclo, que incluem estrelas e flocos [@zhao2025].

Isso não quer dizer que o seu banco já faça isso. Quer dizer que "floco é lento" virou uma afirmação sobre um produto e uma versão, e não sobre a forma. Meça no seu.

## Quem começa pela base pode terminar antes e fazer esperar mais
Agora a ordem da construção. Um modelo pequeno mostra o que está em disputa.

- **Base primeiro.** A base leva $B$ meses. Depois, cada área leva $h$ meses, porque os dados já estão integrados.
- **Por partes.** Não há base. Cada área leva $k$ meses, com $k > h$, porque cada uma refaz um pedaço da integração.

Meça duas coisas: o mês em que a última área recebe e a **espera total**, a soma dos meses que cada área passou sem nada.

::: teorema Dois empates diferentes
Com $m$ áreas entregues em fila, a base primeiro **termina** antes quando $m > \dfrac{B}{k-h}$. Ela só tem **espera total** menor quando $m > \dfrac{2B}{k-h} - 1$.
:::
::: demonstracao
A área de número $i$ recebe no mês $B + hi$ em um caso e $ki$ no outro. Para a última, $i = m$, e $B + hm < km$ equivale a $m > B/(k-h)$. Somando para $i$ de 1 a $m$, as esperas são $mB + h\frac{m(m+1)}{2}$ e $k\frac{m(m+1)}{2}$. A primeira é menor quando $mB < (k-h)\frac{m(m+1)}{2}$, isto é, $m + 1 > \frac{2B}{k-h}$.
:::

```python rodar
def espera(areas, base, por_area):
    return sum(base + por_area * i for i in range(1, areas + 1))


print("áreas  fim: base  parte   espera: base  parte")
for m in (2, 5, 6, 8, 11, 14):
    fim_b, fim_p = 6 + 1 * m, 2 * m
    esp_b, esp_p = espera(m, 6, 1), espera(m, 0, 2)
    print(f"{m:>5}{fim_b:>11}{fim_p:>7}{esp_b:>15}{esp_p:>7}")
```

```svg alt="Duas faixas por número de áreas. A base termina antes a partir de 6 áreas e só faz esperar menos a partir de 11" legenda="Entre as linhas tracejadas, as duas escolas têm razão ao mesmo tempo: uma olha o fim da obra, a outra olha a espera."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><rect x="40" y="60" width="132" height="52" fill="#34d399"/><rect x="172" y="60" width="198" height="52" fill="#6aaeff"/><rect x="40" y="150" width="242" height="52" fill="#34d399"/><rect x="282" y="150" width="88" height="52" fill="#6aaeff"/><text x="40" y="50" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">quem termina antes</text><text x="40" y="140" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">quem faz esperar menos</text><text x="106.0" y="92" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">partes</text><text x="227.0" y="92" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">base</text><text x="106" y="182" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">partes</text><text x="326.0" y="182" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">base</text><path d="M172 60V120M282 60V120M172 150V212M282 150V212" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><text x="172" y="232" fill="#facc15" font-size="17" text-anchor="middle" font-weight="700">6</text><text x="282" y="232" fill="#facc15" font-size="17" text-anchor="middle" font-weight="700">11</text><text x="227.0" y="232" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">disputa</text><text x="40" y="232" fill="#a9b7c6" font-size="15" text-anchor="middle">1</text><text x="370" y="232" fill="#a9b7c6" font-size="15" text-anchor="middle">15</text><text x="200" y="256" fill="#a9b7c6" font-size="15" text-anchor="middle">número de áreas</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" begin="0s" repeatCount="indefinite" path="M40 218H370"/></circle></svg>
```

Com oito áreas, a base termina no mês 14, e as partes, no 16. Mesmo assim, as áreas esperaram 84 meses somados em um caso e 72 no outro. É a resposta da terceira aposta. Entre 6 e 11 áreas, **as duas escolas têm razão**: uma sobre o fim da obra, a outra sobre o caminho. Quem dirige o programa olha a data final. Quem dirige uma área olha a própria torneira.

O modelo é desta aula, e os números são inventados. Ele deixa de fora três coisas. Projetos longos às vezes são cancelados, o que favorece quem entregou algo. O acordo entre áreas pode mudar e obrigar a refazer partes, o que favorece a base. E $k$ não é constante: com dimensões conformadas, a segunda área reaproveita o que a primeira combinou, e $k$ cai na direção de $h$. Ao pé da letra, conformar é o que faz a segunda estratégia compensar.

# linhas
## "A mesma informação" vale com duas condições
O Kimball Group diz que a dimensão achatada contém exatamente a mesma informação do floco [@kimballfloco]. A primeira passada repetiu essa ideia. Ela é verdadeira para os membros que estão em uso, e falha em um lugar que só aparece quando alguém procura o que **não** vendeu.

::: teorema Quando estrela e floco se equivalem
Junte as tabelas do floco para formar a estrela. O floco pode ser recuperado dela, por projeção, se e somente se todo membro de cada nível tem pelo menos um descendente no nível mais fino.
:::
::: demonstracao
A junção mantém os produtos, cada um com a sua categoria e o seu setor, supondo que nenhuma referência falte. Projetar a estrela em (categoria, setor) devolve os pares que têm algum produto.

**Se** todo membro tem descendente, nenhum par falta. Nenhum sobra, porque cada linha da estrela veio de pares que existem no floco. **Só se:** se um setor não tem produto, ele não aparece em linha nenhuma da estrela. O floco com esse setor e o floco sem ele geram a mesma estrela, e nada nela diz de qual veio.
:::

```sql rodar
CREATE TABLE setor AS SELECT * FROM (VALUES
  (1, 'Livros'), (2, 'Papelaria'), (3, 'Discos')) AS t(id, nome);
CREATE TABLE produto AS SELECT * FROM (VALUES
  (1, 'Romance', 1), (2, 'Poesia', 1), (3, 'Caderno', 2))
  AS t(id, nome, setor_id);

CREATE TABLE estrela AS
SELECT p.id, p.nome, s.nome AS setor
FROM produto AS p JOIN setor AS s ON s.id = p.setor_id;

SELECT s.nome AS setor, count(e.id) AS produtos_na_estrela
FROM setor AS s LEFT JOIN estrela AS e ON e.setor = s.nome
GROUP BY s.nome ORDER BY s.nome;

DELETE FROM estrela WHERE id = 3;
SELECT DISTINCT setor FROM estrela ORDER BY setor;
```

Discos existe, tem gente contratada e ainda não tem produto. A estrela não sabe dele. Quando o último caderno sai do cadastro, a papelaria some também. São as anomalias de inserção e de exclusão de [aula:normal], agora em um painel: "setores sem venda" responde vazio, e todos acham ótimo.

O conserto não exige floco no painel. Exige que a lista de setores exista em algum lugar além da estrela.

## Cada seta do floco é uma chance de perder linhas
O outro lado também tem o seu defeito. A definição de hierarquia supõe que todo produto tem categoria. O produto cadastrado às pressas não tem.

```sql rodar
CREATE TABLE venda AS SELECT * FROM (VALUES
  (1, 30), (2, 50), (3, 20), (4, 60)) AS t(produto_id, valor);
CREATE TABLE produto AS SELECT * FROM (VALUES
  (1, 10), (2, 10), (3, 20), (4, NULL)) AS t(id, categoria_id);
CREATE TABLE categoria AS SELECT * FROM (VALUES
  (10, 'Livros'), (20, 'Papelaria')) AS t(id, setor);

SELECT coalesce(c.setor, 'TOTAL') AS setor, sum(v.valor) AS total
FROM venda AS v
JOIN produto AS p ON p.id = v.produto_id
JOIN categoria AS c ON c.id = p.categoria_id
GROUP BY ROLLUP (c.setor) ORDER BY total;

SELECT coalesce(c.setor, 'sem categoria') AS setor,
       sum(v.valor) AS total
FROM venda AS v
JOIN produto AS p ON p.id = v.produto_id
LEFT JOIN categoria AS c ON c.id = p.categoria_id
GROUP BY ALL ORDER BY total;
```

Entraram 160, e o primeiro relatório soma 100. Ninguém recebeu erro. Na estrela, a linha do produto 4 existiria com o setor vazio, e a venda apareceria em um grupo sem nome, feio e visível.

Quando uma soma por nível pode ser calculada da soma do nível de baixo, a área chama isso de **sumarizabilidade**. Carlos Hurtado, Claudio Gutierrez e Alberto Mendelzon trataram do caso em que membros do mesmo nível têm ancestrais de tipos diferentes, e propuseram regras que um programa confere [@hurtado2005]. Lemos só o resumo.

Na prática, há dois remédios. Crie um membro "sem categoria" em cada nível, com chave própria, para que toda referência encontre par. E confira, a cada carga, o total por setor contra o total sem junção.

## Duas dimensões que dividem um pedaço
Quem compra mora em uma cidade. A loja também fica em uma cidade. Achate as duas dimensões, e a hierarquia cidade, estado e região passa a existir duas vezes, preenchida por duas cargas. Um dia, uma delas põe Itabira em outra região, e "vendas para gente da própria região" muda sem que ninguém tenha se mudado.

Moody e Kortink chamam de **garfo** o ponto em que uma entidade é ancestral em duas dimensões. A regra deles: recolha a hierarquia até encontrar um garfo; no garfo, pare e deixe uma tabela à parte, com ele e tudo o que está acima [@moody2000, p. 5-9]. Dá para achar os garfos por programa.

```python rodar
pais = {
    "venda": ["cliente", "loja", "produto"],
    "cliente": ["cidade", "perfil"],
    "loja": ["cidade"],
    "produto": ["categoria"],
    "categoria": ["setor"],
    "cidade": ["estado"],
}
FATO = "venda"


def acima(nome):
    achados = {nome}
    for pai in pais.get(nome, []):
        achados |= acima(pai)
    return achados


def bifurcacoes():
    dims = {d: acima(d) for d in pais[FATO]}
    comuns = {n for n in set().union(*dims.values()) if sum(n in s for s in dims.values()) > 1}
    return {n for n in comuns if not any(n in pais.get(o, []) for o in comuns)}


garfos = bifurcacoes()
print("tabela à parte:", sorted(garfos))
separadas = set().union(*(acima(g) for g in garfos))
for dim in pais[FATO]:
    print(f"{dim}:", sorted(acima(dim) - separadas))
```

```svg alt="Venda aponta para cliente, loja e produto; cliente e loja apontam para a mesma cidade, que sai para uma tabela à parte" legenda="Siga os pontos: dois caminhos diferentes chegam à cidade. Ali se para de recolher. Produto não divide nada e fica inteiro em uma linha."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><path d="M170 226L78 176M200 226V176M230 226L322 176M78 140L125 96M200 140L155 96M140 60V50" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><rect x="150" y="226" width="100" height="36" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200.0" y="249.5" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">venda</text><rect x="28" y="140" width="100" height="36" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="78.0" y="163.5" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">cliente</text><rect x="150" y="140" width="100" height="36" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200.0" y="163.5" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">loja</text><rect x="272" y="140" width="100" height="36" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="322.0" y="163.5" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">produto</text><rect x="90" y="60" width="100" height="36" rx="7" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><text x="140.0" y="83.5" fill="#0f1419" font-size="16" text-anchor="middle" font-weight="700">cidade</text><rect x="90" y="14" width="100" height="36" rx="7" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="140.0" y="37.5" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">estado</text><text x="208" y="84" fill="#f472b6" font-size="15" text-anchor="start" font-weight="700">garfo: duas setas</text><text x="208" y="38" fill="#f472b6" font-size="15" text-anchor="start">tabela à parte</text><text x="262" y="250" fill="#c084fc" font-size="15" text-anchor="start">tudo em uma linha</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="3s" begin="0s" repeatCount="indefinite" path="M170 226L78 176V140L125 96"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3s" begin="-1.5s" repeatCount="indefinite" path="M200 226V140L155 96"/></circle></svg>
```

Produto, categoria e setor ficam em uma linha só. Cidade e estado saem para uma tabela, e as duas dimensões apontam para ela. É um floco em um único lugar, posto ali por um motivo que dá para escrever em uma frase. Os autores lembram que uma visão pode devolver a estrela completa a quem consulta [@moody2000, p. 5-10].

## Com história, a vantagem do floco some
O desafio da parte curta contou duas linhas para mudar na estrela e uma no floco. A conta vale quando se **sobrescreve**. Se o painel precisa mostrar o nome que valia em cada data, com uma versão nova por mudança ([aula:scd]), ela vira ao contrário.

::: teorema A versão nova desce a hierarquia
Suponha que cada fato chega à hierarquia só por igualdade de chaves, e que uma versão nova recebe chave nova. Se um membro ganha uma versão e fatos antigos devem continuar na anterior, todo descendente dele que tenha fatos dos dois lados da data também precisa de uma versão nova.
:::
::: demonstracao
Tome um produto com um fato antes e um depois da mudança do setor. Os dois fatos precisam chegar a versões diferentes do setor. Se os dois usassem a mesma chave de produto, seguiriam o mesmo caminho de igualdades e chegariam ao mesmo setor. Então as chaves de produto diferem, e há duas versões do produto. O mesmo argumento vale para a categoria no meio do caminho.
:::

```python rodar
def versoes(filhos, no):
    return 1 + sum(versoes(filhos, f) for f in filhos.get(no, []))


def hierarquia(categorias, produtos):
    filhos = {"Livros": [f"c{i}" for i in range(categorias)]}
    for c in list(filhos["Livros"]):
        filhos[c] = [f"{c}-p{i}" for i in range(produtos)]
    return filhos


for categorias, produtos in ((2, 1), (12, 50), (40, 200)):
    filhos = hierarquia(categorias, produtos)
    print(
        f"{categorias * produtos:>5} produtos:",
        f"estrela {categorias * produtos:>5},",
        f"floco {versoes(filhos, 'Livros'):>5}",
    )
```

```svg alt="Dois flocos iguais. Ao sobrescrever, só o setor muda. Ao guardar a história, setor, duas categorias e quatro produtos ganham linha nova" legenda="Os quadrados de baixo são produtos. Caixa cheia é linha gravada. Com uma chave por versão, a mudança de cima desce até o último nível."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="100" y="24" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">sobrescrever</text><text x="300" y="24" fill="#f472b6" font-size="16" text-anchor="middle" font-weight="700">guardar a história</text><path d="M100 74L54 110M100 74L146 110M54 146L34 184M54 146L76 184M146 146L124 184M146 146L166 184" stroke="#a9b7c6" stroke-width="2"/><rect x="54" y="38" width="92" height="36" rx="7" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="100.0" y="61.5" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">setor</text><rect x="12" y="110" width="84" height="36" rx="7" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="54.0" y="133.5" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">categ.</text><rect x="104" y="110" width="84" height="36" rx="7" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="146.0" y="133.5" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">categ.</text><rect x="18" y="184" width="32" height="30" rx="5" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><rect x="60" y="184" width="32" height="30" rx="5" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><rect x="108" y="184" width="32" height="30" rx="5" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><rect x="150" y="184" width="32" height="30" rx="5" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="100" y="240" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">1 linha muda</text><path d="M300 74L254 110M300 74L346 110M254 146L234 184M254 146L276 184M346 146L324 184M346 146L366 184" stroke="#a9b7c6" stroke-width="2"/><rect x="254" y="38" width="92" height="36" rx="7" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><text x="300.0" y="61.5" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">setor</text><rect x="212" y="110" width="84" height="36" rx="7" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><text x="254.0" y="133.5" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">categ.</text><rect x="304" y="110" width="84" height="36" rx="7" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><text x="346.0" y="133.5" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">categ.</text><rect x="218" y="184" width="32" height="30" rx="5" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><rect x="260" y="184" width="32" height="30" rx="5" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><rect x="308" y="184" width="32" height="30" rx="5" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><rect x="350" y="184" width="32" height="30" rx="5" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><text x="300" y="240" fill="#f472b6" font-size="16" text-anchor="middle" font-weight="700">7 linhas novas</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="0s" repeatCount="indefinite" path="M300 74L254 110V146L234 184"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-1.2s" repeatCount="indefinite" path="M300 74L346 110V146L366 184"/></circle></svg>
```

Mudar o nome de um setor com 600 produtos cria 600 linhas na estrela e 613 no floco: 1 setor, 12 categorias e 600 produtos. Se todos os produtos vendem dos dois lados da data, o floco nunca grava menos.

Há uma saída, que é a hipótese do teorema virada do avesso: buscar o setor por chave estável **e data**. O floco grava uma linha só, e toda consulta passa a carregar uma condição de período em cada nível. O trabalho saiu da carga e foi para quem pergunta.

## Quando o floco ganha
| Situação | Por que separar | O que mostrar a quem consulta |
|---|---|---|
| Duas dimensões dividem um pedaço de hierarquia | uma fonte só para as duas | visão em estrela |
| O nível de cima muda toda semana e a história não importa | uma linha em vez de milhares | visão em estrela |
| A dimensão tem quase o tamanho do fato | aí o espaço pesa | a própria tabela, se for medida |
| O nível de cima tem outro dono | cada dono grava na sua tabela | visão em estrela |
| Existem níveis sem membros abaixo | a estrela não os guarda | lista à parte |

Repare na última coluna. Quase sempre dá para **guardar** separado e **mostrar** junto. A pergunta "estrela ou floco?" costuma ser duas: uma sobre gravação, outra sobre leitura.

# quebre
## Consertar a grafia não conserta quem escreve
O conserto da parte curta gera a estrela de novo a partir das tabelas normalizadas. Falta a pergunta que decide se ele dura: **por que alguém a editou à mão?** Quase sempre foi porque o painel estava errado às quatro da tarde e o caminho certo levaria três dias. Tirar a permissão sem encurtar o caminho produz uma planilha ao lado.

Três perguntas mostram se uma estrela é mesmo derivada:
1. Se eu apagá-la hoje, ela volta igual amanhã?
2. Alguém tem permissão de escrever nela fora da carga?
3. Quando um nome está errado, em quantas horas a correção chega ao painel pelo caminho oficial?

A segunda é a que as equipes conferem. A terceira prevê a resposta da segunda daqui a seis meses.

## O que os estudos sobre Kimball e Inmon não dizem
A comparação mais citada é a de Thilini Ariyachandra. Na tese de 2004, ela ouviu especialistas e analisou respostas de 235 empresas com repositório central, 105 com barramento de dimensões e 44 com recortes independentes [@ariyachandra2004, p. 238]. Os resultados sobre sucesso estão em [aula:quandovault]: os independentes ficaram atrás, e entre os outros dois não apareceu diferença. Aqui interessam os limites, porque o estudo costuma ser usado como juiz.

| O que se ouve | O que o estudo permite dizer |
|---|---|
| "Kimball é mais rápido, está provado" | o repositório central custou mais e demorou mais, e também tinha escopo maior; a autora diz que a diferença pode vir do escopo [@ariyachandra2004, p. 236] |
| "Com pressa, a empresa escolhe o barramento" | foi a tendência observada, com significância só marginal, abaixo de 0,1 [@ariyachandra2004, p. 218] |
| "Então as duas são iguais" | não apareceu diferença nas medidas dela; as duas arquiteturas foram ficando parecidas com os anos [@ariyachandra2004, p. 235] |
| "O estudo diz qual serve para mim" | a autora escreve que ele não responde a isso [@ariyachandra2004, p. 248] |

A amostra não foi sorteada, e quem respondeu costumava ter participado da escolha. É de 2004: os bancos por coluna e a nuvem mudaram o preço de várias peças desde então.

Um estudo anterior, de Barbara Wixom e Hugh Watson, ouviu pares de pessoas em 111 organizações. Apoio da direção, recursos, participação de quem usa e equipe capaz aparecem ligados ao êxito da implantação. Fontes variadas e sem padrão aumentam os problemas técnicos [@wixom2001]. Lemos só o resumo. Repare que a forma das tabelas não está entre os fatores que ele testou, e por isso ele não a absolve nem a condena.

## Quatro erros que vestem o nome de uma escola
**"Somos Kimball, então cada área faz a sua."** Isso é a terceira opção da livraria, a dos modelos separados, com um nome melhor. Sem dimensão combinada, não há barramento.

**"Somos Inmon, então ninguém vê nada até a base ficar pronta."** Nem Moody e Kortink, que começam pelo modelo da empresa, pedem isso: recomendam fazer a base central por etapas, a partir das áreas mais importantes [@moody2000, p. 5-11].

**"Floco, porque normalizado é mais certo."** Está certo para gravar. Quem consulta recebe o mapa de todas as tabelas e a tarefa de não errar o caminho.

**"Estrela, porque o Kimball Group manda."** O texto dele diz "em geral" ao recomendar achatar as hierarquias de profundidade fixa [@kimballachatada]. Uma árvore de cargos, sem profundidade fixa, já está fora do conselho.

## O painel que ficou pronto antes da base
A rede de albergues Pouso Leve, as pessoas e os números desta cena são fictícios.

São três casas e cinco sistemas. Há dez meses, Zuleica integra tudo em uma base central. Dois sistemas estão prontos, e ninguém de fora viu nada ainda. A previsão do primeiro painel é para daqui a quatro meses.

Benício cuida das reservas. Toda quinta ele decide o preço das camas vazias do fim de semana, e decidia de memória. Samira, que trabalha com ele, cansou de esperar. Em três semanas, fez uma estrela no próprio computador: noites, casas e tipos de cama. Funciona.

Na reunião das sócias, a diretora, Wanda, abriu com o número de Samira: "74% de ocupação". Olavo, do financeiro, tinha outro na mão: 67%.

```sql rodar
CREATE TABLE noite AS SELECT * FROM (VALUES
  ('Serra', 120, 78, 12), ('Praia', 160, 118, 10),
  ('Centro', 120, 72, 6)) AS t(casa, camas, pagas, trocas);

SELECT sum(pagas + trocas) AS ocupadas, sum(pagas) AS pagas,
       round(100 * sum(pagas + trocas) / sum(camas)) AS pct_ocupadas,
       round(100 * sum(pagas) / sum(camas)) AS pct_pagas
FROM noite;
```

As 28 camas de diferença são de voluntários, que trocam trabalho por hospedagem. Para Benício, cama com alguém dentro não se vende. Para Olavo, cama que não paga não quita a parcela do empréstimo. Os dois números estão certos.

Zuleica disse, baixo, mas todo mundo ouviu: "é para isso que serve uma base". Benício respondeu que há dez meses ele escuta essa frase.

### O que cada um defende
**Zuleica** viu, no emprego anterior, onze painéis feitos por área levarem dois anos para serem conciliados. Ela não quer mandar em Samira. Quer não viver aquilo de novo. E sabe que, se cada área resolver o seu, a verba da base não se renova.

**Benício** perde dinheiro em toda quinta sem número. Ele não é contra integrar. Ele é contra ser o último.

**Samira** fez o melhor trabalho do ano dela e ouviu, na frente das sócias, que ele é um problema. Também não contou a ninguém uma coisa que a incomoda: a região de cada casa foi digitada por ela, de cabeça.

**Olavo** ficou calado sobre um fato. Ele usa a planilha antiga e não pretende largá-la até alguém provar que a nova fecha.

### A explicação mais comum vem antes da pior
É tentador ler a estrela de Samira como disputa de território. Stefan Klotz e colegas revisaram 107 publicações sobre sistemas que as áreas fazem por conta própria. Os motivos que mais aparecem são sistemas oficiais que não atendem e falta de entendimento entre a área e a tecnologia, cada um em 41% dos textos. A demora da equipe central aparece em 21%, e a perda de poder da área, em 4% [@klotz2022, p. 23 a 25]. São porcentagens de **textos que tratam do tema**, e não de casos no mundo. Servem para escolher por onde começar a conversa.

A mesma revisão não dá razão completa a Benício. Falta de integração e dados que se contradizem estão entre os riscos mais citados, em 28% dos textos. E a dependência de uma ou duas pessoas que sabem manter a peça também aparece [@klotz2022, p. 24 e 26]. Sobre proibir, os autores registram que o efeito pode ser limitado [@klotz2022, p. 25].

### A estrela muda de casa
Zuleica podia pedir que o painel saísse do ar até a base ficar pronta. Teria razão na forma e perderia o único leitor entusiasmado que a base já teve. Podia também deixar como está e torcer. Em um ano, seriam cinco estrelas em cinco computadores.

Ela chamou Samira antes de chamar Benício. Perguntou o que ela mudaria se tivesse mais uma semana. Samira contou das regiões. O cadastro de casas, com região e dono, era uma das duas coisas prontas na base. Ninguém sabia, porque ninguém tinha sido avisado.

O combinado ocupou meia página:
- a estrela passa a ser gerada na base, com o cadastro de casas de lá, e o código continua com o nome de Samira;
- "ocupação" sai do vocabulário; ficam **camas ocupadas**, de Benício, e **camas pagas**, de Olavo, na mesma tabela;
- a base deixa de ser entregue por sistema e passa a ser entregue por painel, com as reservas primeiro.

O último item é o que dói. Lavanderia e manutenção, que eram as próximas, esperam mais cinco meses. Zuleica foi dizer isso a Ivo, da manutenção, que tinha cedido uma pessoa contando com a data. Ele não achou bom, e tinha motivo.

Samira perdeu a liberdade de mudar a tabela na quinta à tarde: agora há revisão, e ela leva até dois dias. Em agosto, uma correção de feriado não saiu a tempo, e três noites foram vendidas com o preço antigo. Benício lembrou a todos disso por semanas. Em setembro, o painel de camas pagas fechou com a planilha de Olavo pela primeira vez, e ele a aposentou sem anunciar.

::: exercicio Responda ao "eu avisei"
Você lidera a base central. A área comercial mostrou à diretoria um painel próprio, com um número que você sabe estar incompleto. A diretora escreve: "por que eles conseguiram em três semanas e vocês não?". Responda em até sete linhas.
:::
::: solucao
Uma versão: "Porque eles escolheram uma pergunta e nós escolhemos todas. O painel deles responde bem a *quantas camas estão ocupadas* e ainda não separa as que pagam, por isso difere do financeiro em 7 pontos. Proponho trazê-lo para a base em duas semanas, com o cadastro de casas que já está pronto, e com o nome de quem o fez. Também mudo o nosso plano: a partir de agora, cada etapa termina em um painel usado por alguém. O custo é que manutenção e lavanderia ficam para depois de março. Preciso que você confirme essa ordem até sexta, porque eu avisei o Ivo de outra data."

**Correção, de 0 a 5.** Responde à pergunta sem se defender nem diminuir a outra equipe (1). Explica a diferença do número com o que cada um conta (1). Aproveita o que a área fez e dá o crédito (1). Muda algo no próprio plano, e não só no dos outros (1). Diz quem perde com a nova ordem e devolve essa escolha a quem pode fazê-la (1).
:::

**Um degrau acima.** Uma principal lê "três semanas contra dez meses" como um aviso sobre o tamanho das próprias entregas, e procura o que já está pronto e ninguém conhece. Quem dirige olha para a pergunta que não fez. Wanda aprovou catorze meses de obra e nunca pediu a data do primeiro uso. Depois elogiou em público o número mais rápido, sem perguntar o que ele contava. As duas equipes aprenderam com isso: uma, que integrar não rende aplauso; a outra, que mostrar antes de combinar rende.

::: limite O que estas contas não garantem
O modelo da espera supõe áreas de tamanho igual, entregues uma por vez, sem cancelamento. A conta de buscas não mede tempo: cache, compressão e paralelismo ficam de fora. A cascata de versões vale para junções por igualdade de chaves. Não encontramos, nesta busca, um estudo que construísse o mesmo conjunto de dados pelos dois caminhos e medisse os dois.
:::

# agora
## Exercícios do básico ao de qualificação
::: exercicio Separe as três decisões
Uma equipe descreve o que faz: "carregamos tudo em tabelas normalizadas, área por área. Cada painel lê uma visão com o fato e as dimensões achatadas. O detalhe fica nas tabelas normalizadas, e as visões chegam até ele". Diga a forma, a ordem e a casa do detalhe. É Kimball ou Inmon?
:::
::: solucao
**Forma:** estrela para quem lê, normalizada para quem grava. **Ordem:** por área. **Detalhe:** guardado uma vez, na base normalizada, e visível nas visões dimensionais.

Não é nenhum dos dois pacotes. Tem a base normalizada de Inmon, a entrega por partes de Kimball e o detalhe acessível em forma dimensional, que Ross exige. O nome não ajuda. Perguntaria outra coisa: quem combina o que é "cliente" quando a segunda área chegar?
:::

::: exercicio Ache o garfo
Uma escola de dança tem o fato **aula dada**, ligado a aluno, professora e sala. O aluno mora em um bairro, e o bairro tem uma cidade. A professora também mora em um bairro. A sala fica em uma unidade, e a unidade fica em uma cidade. Quais tabelas saem da estrela, pela regra de Moody e Kortink?
:::
::: solucao
Aluno e professora dividem **bairro**. Sala alcança cidade por outro caminho, que passa por unidade e não por bairro. Logo cidade também é comum às três dimensões.

Bairro é um garfo entre aluno e professora. Cidade recebe setas de bairro e de unidade, e é outro garfo. Saem duas tabelas: bairro, e cidade com o que estiver acima dela. Bairro aponta para cidade.

O programa da aula daria só bairro, porque descarta todo membro comum que tenha um filho comum. Ele serve quando as dimensões se encontram uma vez só. Para o caso geral, conte as **setas** que chegam a cada entidade vindas de dentro das dimensões: duas ou mais, é garfo.
:::

::: exercicio Os dois empates
A base leva 4 meses, e cada área, 1 mês depois dela. Sem base, cada área leva 3 meses. Com quantas áreas a base termina antes? Com quantas a espera total é menor? Confira com três áreas.
:::
::: solucao
Termina antes com $m > 4/(3-1) = 2$. Espera menor com $m > 2 \cdot 4/2 - 1 = 3$. Com três áreas, a base termina no mês 7 e as partes, no 9. A espera é $5 + 6 + 7 = 18$ nos dois casos: empate exato. Aqui os dois limites quase se tocam, porque integrar em cada área sai muito caro. Quanto menor a base e maior o trabalho repetido, menos espaço sobra para a discussão.
:::

::: exercicio Esta estrela veio mesmo de um floco?
Você recebeu uma dimensão achatada e quer recuperar as tabelas de cima. Escreva a consulta que diz se isso é possível para a seta categoria → setor, e explique o que fazer com o que ela achar.
:::
::: solucao
```sql rodar
CREATE TABLE dim_produto AS SELECT * FROM (VALUES
  (1, 'Poesia', 'Livros'), (2, 'Romance', 'livros'),
  (3, 'Romance', 'Livros'), (4, 'Cadernos', 'Papelaria'),
  (5, 'Agendas', 'Papelaria'), (6, 'Agendas', 'Presentes'))
  AS t(id, categoria, setor);

SELECT categoria, list(DISTINCT setor ORDER BY setor) AS setores,
       count(*) AS produtos
FROM dim_produto
GROUP BY categoria
HAVING count(DISTINCT setor) > 1
ORDER BY categoria;
```
Romance tem dois setores por grafia. Agendas tem dois por decisão: talvez alguém venda agendas como presente. O primeiro caso se corrige na origem. O segundo diz que a seta não existe, e que setor é atributo do **produto**. Normalizar à força apagaria essa decisão. A consulta aponta os dois do mesmo jeito, e só uma pessoa os distingue.
:::

::: exercicio Quando reaproveitar muda o vencedor
No modelo da aula, cada área sem base leva $k$ meses. Suponha agora que o trabalho extra encolha com o reaproveitamento: a área $i$ leva $h + g\,r^{\,i-1}$ meses, com $0 < r < 1$. Prove que, se $B \ge \dfrac{g}{1-r}$, a base **nunca** termina antes, com qualquer número de áreas. Aplique a $B = 6$, $h = 1$, $g = 1$ e $r = \text{0,8}$.
:::
::: solucao
Sem base, a última de $m$ áreas recebe no mês
$$ mh + g\sum_{i=1}^{m} r^{\,i-1} = mh + g\,\frac{1 - r^m}{1 - r} < mh + \frac{g}{1-r} $$
Com base, no mês $B + mh$. Se $B \ge g/(1-r)$, a primeira expressão é menor para todo $m$.

Nos números dados, $g/(1-r) = 5 < 6$. A base nunca alcança. Sem reaproveitamento, com $r = 1$, ela passava à frente depois de 6 áreas. O que decide é $r$, a parte do trabalho de integração que cada área **ainda** precisa refazer. Dimensões conformadas são um nome para baixar $r$. Se ninguém mantém o acordo, $r$ volta a 1, e a estratégia por partes perde a vantagem sem que ninguém perceba o momento.
:::

::: exercicio Nível de qualificação: a rede de planetários
Uma rede pública fictícia tem 12 planetários e cinco sistemas: bilheteria, agenda de escolas, loja, manutenção e doações. (1) A secretaria de educação quer, em dez semanas, um painel de visitas de escolas por região; dele depende a renovação de um convênio. (2) O líder técnico estima 8 meses para a base e 1 mês por painel depois; sem base, 2,5 meses por painel. É ele quem conduziria a base. (3) O mapa de regiões mudou duas vezes no ano. Bilheteria e agenda usam regiões, cada uma com a sua lista. (4) Dois planetários estão em obra e não tiveram visita; o conselho quer vê-los no relatório. (5) A única pessoa que entende a agenda sai em quatro meses.

Proponha forma, ordem e casa do detalhe. Mostre a conta e diga onde ela não decide.
:::
::: solucao
**A conta.** Com cinco painéis, a base termina no mês $8 + 5 = 13$, e as partes, em $5 \times \text{2,5} = \text{12,5}$. O empate está em $8/\text{1,5} \approx \text{5,3}$ áreas. Meio mês em treze não decide nada: um erro de 10% em qualquer estimativa inverte o resultado. A espera decide: $5 \cdot 8 + 15 = 55$ meses contra $\text{2,5} \times 15 = \text{37,5}$. E quem estimou tem interesse em uma das respostas, o que não o torna desonesto; peça a mesma estimativa a outra pessoa.

**Ordem.** Agenda de escolas primeiro, por dois motivos independentes: o convênio e a pessoa que sai. Dez semanas são menos do que 2,5 meses, então o primeiro painel precisa encolher: visitas por região e mês, sem loja nem bilheteria.

**Forma.** Região é um garfo entre agenda e bilheteria, muda com frequência e precisa de uma lista só. Fica em tabela própria, com data de vigência se o convênio comparar períodos. Todo o resto pode ser achatado. Quem consulta lê uma visão em estrela.

**Planetários em obra.** A estrela montada a partir das visitas não os mostra. O relatório parte da lista de planetários, com zero e o motivo.

**Casa do detalhe.** Uma linha por visita agendada, guardada uma vez. Duas respostas são defensáveis: normalizada, se bilheteria vier logo depois; dimensional, se o convênio for a única certeza. Nos dois casos, guarde o arquivo bruto da agenda desde a primeira semana, porque o conhecimento sobre ela vai embora.

**O que não se sabe.** Se o mapa de regiões vai mudar outra vez, e quem decide. Essa pergunta vale mais do que a escolha entre as escolas.

**Correção, de 0 a 10.** Faz as duas contas e percebe que o prazo final não decide (3). Põe a agenda primeiro pelos dois motivos e corta o escopo (2). Trata região como tabela à parte, com o motivo (2). Mostra os dois planetários (1). Nota o interesse de quem estimou sem acusá-lo (1). Pergunta quem decide o mapa (1). Quem responde "Kimball" ou "Inmon" e para aí fica abaixo de 3.
:::

## Uma pesquisa que cabe em três semanas
**Pergunta.** Na sua organização, quem lê as dimensões se sai melhor com a estrela ou com o floco?

**Método.** Escolha uma dimensão com três níveis e monte as duas versões, com os mesmos dados. Escreva oito perguntas: quatro de leitura e quatro de mudança ("onde você poria este campo?"). Sorteie quem começa por qual versão. Meça acertos e tempo.

**Dado.** De doze a vinte pessoas que consultam dados no trabalho. Separe quem escreve SQL de quem usa ferramenta de arrastar.

**Ameaças.** Quem já usa uma das formas parte na frente. A segunda versão se beneficia da primeira, e por isso a ordem é sorteada. Com vinte pessoas, só diferenças grandes aparecem.

**O que mudaria a conclusão.** Se a estrela ganhar na leitura e perder na mudança, como sugere o experimento de Schuff e colegas, guarde a versão separada para quem modela e mostre a junta para quem pergunta.

# lembrar
## O que é prova, o que foi medido e o que é escolha
| Afirmação | De que tipo é |
|---|---|
| A estrela devolve o floco se, e somente se, todo membro tem descendente | provado nesta aula |
| A base pode terminar antes e fazer as áreas esperarem mais | provado, dentro de um modelo com áreas iguais |
| Com história e chaves por versão, o floco não grava menos | provado, para junções por igualdade |
| Atualizar uma tabela do floco por vez não cria contradição | provado por Levene e Loizou, com chaves e referências em ordem [@levene2003] |
| A estrela não foi mais compreensível do que o relacional | medido em um experimento, lido no resumo [@schuff2011] |
| Barramento e base central não diferiram em sucesso | medido por questionário, em 2004 [@ariyachandra2004] |
| Evitar o floco | recomendação de quem ensina o método [@kimballfloco] |
| Quem espera primeiro | escolha, e de quem dirige |

**Até onde lemos.** Das 14 obras desta aula, três foram lidas só no resumo: as de Schuff e colegas, Hurtado e colegas, e Wixom e Watson. Os textos de Inmon, de Ross e do Kimball Group são de partes interessadas, e servem para saber o que cada lado defende.

::: debate A forma ainda importa?
**Menos do que antes.** Os planos de consulta para floco e estrela têm a mesma complexidade sob certas hipóteses [@ding2020], e há técnicas que tornam a ordem das junções quase indiferente [@zhao2025]. O espaço nunca foi um bom argumento. Se a visão esconde a forma, quem consulta não a vê.

**Continua importando.** Alguém grava, alguém corrige e alguém propõe a próxima coluna. A forma decide quantas pessoas podem mudar o mesmo nome. E uma dimensão achatada perde, sem aviso, o membro que não tem filho.

**A leitura da aula.** O argumento da velocidade envelheceu. O de quem escreve, não.
:::

## Perguntas em aberto
::: aberto Onde parar de recolher
Levene e Loizou deixam em aberto um algoritmo eficiente para construir esquemas na forma que propõem, e notam que falta um modelo de custo para decidir a altura da árvore [@levene2003, p. 19]. **Como investigar:** registrar por um mês as consultas de uma dimensão e calcular o custo de cada ponto da escala, da tabela única ao floco. **Ameaça:** as consultas de hoje foram moldadas pela forma de hoje. **Mudaria a conclusão:** se o custo quase não variar, a escolha fica com quem grava.
:::

::: aberto Os mesmos dados, dois caminhos
Falta um estudo que construa o mesmo conjunto pelas duas ordens e acompanhe por anos. Ariyachandra sugere testar o ajuste entre arquitetura e circunstância, em vez de procurar a melhor em geral [@ariyachandra2004, p. 248]. **Como investigar:** acompanhar unidades de uma mesma empresa que comecem na mesma época por ordens diferentes, medindo o mês do primeiro uso real. **Ameaça:** a unidade com pressa escolhe a entrega por partes, e a pressa também muda o resto.
:::

::: aberto Quanto do acordo se reaproveita
O exercício mostrou que o vencedor depende de $r$, a parte da integração que cada área nova refaz. Não encontramos, nesta busca, quem o tenha medido. **Como investigar:** no histórico do repositório, contar para cada área quantas tabelas de dimensão foram criadas e quantas foram só usadas. **Ameaça:** reaproveitar uma dimensão ruim também conta como reaproveitar.
:::

## Para a segunda-feira
Pegue a dimensão mais usada da sua equipe e responda por escrito: ela pode ser apagada hoje e voltar igual amanhã? Existe algum membro de cima que ela não mostra? Quem corrige um nome, e em quantas horas?

Depois olhe a fila de entregas e faça uma pergunta que não está em nenhum dos livros: **quem é o último, e alguém já contou a ele?**

O próximo passo é [aula:vault], que troca a pergunta "quem tem razão?" por "quem disse, e quando?". A comparação dos três modelos, com o mesmo caso, está em [aula:tresmod].
