# ideia
## Uma CTE dá nome a uma consulta dentro de outra
Quem programa conhece a construção por outro caminho: é a variável local. `WITH totais AS (...)` liga um nome a uma expressão, e o nome vale até o fim do comando. A diferença é que a expressão, aqui, é uma tabela inteira.

::: definicao CTE sem recursão
Em `WITH v AS (q) p`, o resultado é o da consulta `p` em que cada menção a `v` foi trocada por `(q)`. O nome `v` vale nas etapas seguintes e na consulta final, e não existe fora do comando.
:::

A definição por **substituição** é a mais curta e resolve quase toda dúvida de leitura. Ela diz que uma CTE não é um passo no tempo. Não há um momento em que `totais` "roda" antes de `maior`. Há um texto grande, escrito em pedaços com nome.

Os manuais, porém, não descrevem todos a mesma coisa. Compare quatro frases:

| Fonte | O que a CTE é | Imagem que fica |
|---|---|---|
| SQLite | uma visão que dura um comando [@sqlitewith] | uma definição |
| Neumann e Leis, 2024 | visões passageiras [@neumann2024, p. 2 do PDF] | uma definição |
| PostgreSQL 19 | tabelas temporárias que existem para uma consulta [@pgwith] | um resultado |
| El-Helw e colegas, 2015 | uma tabela temporária que existe para uma consulta, para não repetir a execução [@elhelw2015, p. 1704] | um resultado |

Definição ou resultado? Para uma consulta comum, as duas imagens dão a mesma resposta, e escolher é questão de gosto. Elas se separam em três casos: quando a expressão pode dar valores diferentes a cada vez, quando ela altera dados e quando se pergunta quanto a consulta custa. Os três voltam ao longo da aula, e em cada um as duas imagens fazem previsões opostas.

## Dar nome não aumenta o que se pode perguntar, e encolhe o texto
A CTE sem recursão acrescenta algum poder ao SQL? Pela definição, não: tudo o que se escreve com ela se escreve sem ela, trocando nomes por parênteses. O que muda é o tamanho.

::: teorema O preço de não ter nomes
Existe uma família de consultas com $n$ etapas, cada uma escrita em um texto de tamanho fixo, cuja versão sem CTE, obtida por substituição, contém $2^n$ cópias da primeira etapa.
:::
::: demonstracao
Seja $e_0$ uma consulta qualquer e, para $i = 1, \dots, n$, seja $e_i$ uma etapa que menciona $e_{i-1}$ duas vezes, como uma junção dela com ela mesma. O texto com nomes tem $n + 1$ etapas de tamanho fixo. Seja $c_i$ o número de cópias de $e_0$ no texto de $e_i$ depois da substituição. Então $c_0 = 1$ e $c_i = 2 c_{i-1}$, o que dá $c_n = 2^n$.
:::

```svg alt="À esquerda, quatro etapas em sequência, cada uma ligada duas vezes à seguinte. À direita, a mesma consulta aberta: uma caixa no topo, depois duas, quatro e oito cópias da primeira etapa" legenda="Compare a última fileira. Com nomes, a etapa e0 é escrita uma vez; sem nomes, oito. Cada etapa a mais dobra a fileira de baixo."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="62" y="28" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">com nomes</text><text x="260" y="28" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">sem nomes</text><path d="M124 14V256" stroke="#33445a"/><path d="M62 85Q38 98 62 111" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M62 85Q86 98 62 111" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M62 141Q38 154 62 167" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M62 141Q86 154 62 167" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M62 197Q38 210 62 223" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M62 197Q86 210 62 223" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="43.0" y="55" width="38" height="30" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="62" y="75" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">e3</text><rect x="43.0" y="111" width="38" height="30" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="62" y="131" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">e2</text><rect x="43.0" y="167" width="38" height="30" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="62" y="187" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">e1</text><rect x="43.0" y="223" width="38" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="62" y="243" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">e0</text><path d="M262 85L200 111" stroke="#a9b7c6" stroke-width="1.5"/><path d="M262 85L324 111" stroke="#a9b7c6" stroke-width="1.5"/><path d="M200 141L169 167" stroke="#a9b7c6" stroke-width="1.5"/><path d="M200 141L231 167" stroke="#a9b7c6" stroke-width="1.5"/><path d="M324 141L293 167" stroke="#a9b7c6" stroke-width="1.5"/><path d="M324 141L355 167" stroke="#a9b7c6" stroke-width="1.5"/><path d="M169 197L154 223" stroke="#a9b7c6" stroke-width="1.5"/><path d="M169 197L184 223" stroke="#a9b7c6" stroke-width="1.5"/><path d="M231 197L216 223" stroke="#a9b7c6" stroke-width="1.5"/><path d="M231 197L246 223" stroke="#a9b7c6" stroke-width="1.5"/><path d="M293 197L278 223" stroke="#a9b7c6" stroke-width="1.5"/><path d="M293 197L308 223" stroke="#a9b7c6" stroke-width="1.5"/><path d="M355 197L340 223" stroke="#a9b7c6" stroke-width="1.5"/><path d="M355 197L370 223" stroke="#a9b7c6" stroke-width="1.5"/><rect x="248.0" y="55" width="28" height="30" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="262" y="75" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">e3</text><rect x="186.0" y="111" width="28" height="30" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="200" y="131" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">e2</text><rect x="310.0" y="111" width="28" height="30" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="324" y="131" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">e2</text><rect x="155.0" y="167" width="28" height="30" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="169" y="187" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">e1</text><rect x="217.0" y="167" width="28" height="30" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="231" y="187" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">e1</text><rect x="279.0" y="167" width="28" height="30" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="293" y="187" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">e1</text><rect x="341.0" y="167" width="28" height="30" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="355" y="187" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">e1</text><rect x="140.0" y="223" width="28" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="154" y="243" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">e0</text><rect x="170.0" y="223" width="28" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="184" y="243" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">e0</text><rect x="202.0" y="223" width="28" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="216" y="243" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">e0</text><rect x="232.0" y="223" width="28" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="246" y="243" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">e0</text><rect x="264.0" y="223" width="28" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="278" y="243" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">e0</text><rect x="294.0" y="223" width="28" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="308" y="243" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">e0</text><rect x="326.0" y="223" width="28" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="340" y="243" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">e0</text><rect x="356.0" y="223" width="28" height="30" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="370" y="243" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">e0</text></svg>
```

Dez etapas curtas viram um texto com 1.024 cópias da primeira. Ninguém escreveria isso à mão, mas ferramentas que geram SQL chegam perto. A figura mostra o que o nome faz: a consulta com CTE é um **grafo**, em que uma etapa pode alimentar várias. A consulta expandida é uma **árvore**, em que cada uso tem a sua cópia. O teorema fala do texto. Se o banco também calcula cada cópia, o problema deixa de ser de leitura e vira de custo, assunto de "Rode".

```python rodar
def expandir(etapas):
    pronta = {}
    for nome, texto in etapas:
        for antiga, corpo in pronta.items():
            texto = texto.replace(antiga, "(" + corpo + ")")
        pronta[nome] = texto
    return texto


for n in (1, 2, 5, 10):
    etapas = [("e0", "SELECT * FROM viagens")]
    for i in range(1, n + 1):
        antes = f"e{i - 1}"
        etapas.append((f"e{i}", f"SELECT * FROM {antes} UNION ALL SELECT * FROM {antes}"))
    com_nomes = sum(len(texto) for _, texto in etapas)
    aberta = expandir(etapas)
    print(
        f"{n:>2} etapas: {com_nomes:>4} letras com nomes,",
        f"{len(aberta):>6} sem,",
        aberta.count("viagens"),
        "cópias",
    )
```

## A palavra `RECURSIVE` muda a natureza da coisa
Há uma segunda construção com quase a mesma escrita. Em `WITH RECURSIVE`, a etapa pode mencionar **a si mesma**. A substituição deixa de servir como definição, porque nunca terminaria. O manual do PostgreSQL marca bem a fronteira: sem a palavra, `WITH` é uma conveniência de escrita; com ela, faz o que o SQL padrão não faria de outro modo [@pgwith]. Seguir uma hierarquia de profundidade desconhecida é o exemplo clássico.

A recursão entrou no padrão SQL em 1999 e, segundo Hirn e Grust, tornou a linguagem capaz de expressar qualquer cálculo [@hirn2023, p. 1]. Neumann e Leis acham o nome infeliz: a construção executa um caso base e depois repete um passo sobre o resultado anterior, o que é **repetição**, e não recursão como nas outras linguagens [@neumann2024, p. 2 do PDF]. A aula [aula:recursao] mostra a recursão de verdade em Python. Guarde a diferença, porque um dos erros da parte "Linha a linha" nasce dela.

## Vizinhos com que a CTE é confundida
| Vizinho | Quanto dura | Guarda dados? | Use quando |
|---|---|---|---|
| Subconsulta no `FROM` | o lugar onde está escrita | não | a etapa é curta e usada uma vez |
| CTE | um comando | o banco decide | a consulta tem etapas que merecem nome |
| View | até alguém apagar | não | várias consultas precisam da mesma regra |
| Tabela temporária | a sessão | sim | várias consultas usam o mesmo resultado, ou você quer índice e estatística |
| View materializada | até alguém apagar | sim, e envelhece | muita leitura, e um atraso aceitável |
| Função com parâmetro | até alguém apagar | não | a etapa muda conforme um valor de entrada |

A última linha aponta uma limitação de fundo. Neumann e Leis comparam views e CTEs a funções sem parâmetros: dão nome e permitem reúso, mas não deixam passar uma tabela como argumento [@neumann2024, p. 1 do PDF]. Se você escreve três CTEs quase iguais, uma para cada região, está batendo nesse limite. A saída está fora do `WITH`: uma coluna a mais no agrupamento, uma função de tabela ou, em projetos, os modelos da aula [aula:dbt] e as macros da aula [aula:macro].

# imagine
## As tigelas acertam a leitura e enganam sobre o trabalho
A cozinha acerta o que importa para quem lê: cada tigela tem um nome, contém uma coisa só, e o passo seguinte a usa sem reabrir a embalagem dos ingredientes.

Ela engana em quatro pontos.

**A tigela existe; a CTE talvez não.** Na bancada, a cebola foi picada uma vez e está ali. No banco, a etapa pode ser calculada uma vez e guardada, calculada de novo a cada uso, ou dissolvida na consulta final a ponto de não haver um momento em que ela exista.

**A ordem do texto não é a do trabalho.** Quem cozinha segue a receita de cima para baixo. O banco pode começar pelo fim: se a consulta final só quer a linha Azul, ele leva esse filtro até a leitura da tabela e nunca soma a Verde.

**Tigela esquecida ainda dá trabalho.** Se ninguém usa o molho, alguém o fez à toa. Em um banco, uma etapa que não é mencionada pode ser eliminada sem mudar o resultado, e a de quem só ela dependia também [@elhelw2015, p. 1710-1711]. A exceção são as etapas que alteram dados, que rodam até o fim mesmo sem leitura [@pgwith].

**A sobra vai para a geladeira.** A da CTE, não. O comando seguinte começa com a bancada vazia, como mostrou a parte "Quebre".

# preveja
## O que já se mediu sobre pessoas e etapas
A afirmação "CTE deixa a consulta mais legível" está em manuais, em guias de estilo e na parte curta desta aula. Que evidência existe?

Procuramos um experimento que comparasse a leitura da mesma consulta com CTE e com subconsultas aninhadas, e **não encontramos nesta busca**. Há quatro estudos ao redor da pergunta, e cada um mede outra coisa.

**Escrever em etapas ajudou em um experimento.** Davulcu e colegas deram a 24 estudantes duas tarefas longas, descritas passo a passo. Em uma delas, a pessoa usava SQL comum. Na outra, um SQL com um disfarce: `nome = (consulta);`, uma linha por etapa, que por baixo vira um `WITH`. Com o disfarce, as pessoas gastaram 52% do tempo [@davulcu2023, p. 428 e 434]. O detalhe mais curioso está nas observações: ninguém usou `WITH` nas tarefas de SQL comum, embora a turma o tivesse estudado [@davulcu2023, p. 432-433].

Leia com cuidado o que isso prova. A versão rápida era a sintaxe inventada, e não a CTE. As tarefas foram escolhidas por serem feitas de passos, o que favorece qualquer escrita em passos. E os próprios autores apontam que apresentar uma novidade cria vontade de usá-la [@davulcu2023, p. 435]. O estudo sugere que nomear etapas ajuda a *escrever* consultas longas. Sobre *ler*, não diz nada.

**Uma linguagem mais procedural já venceu antes.** Em 1981, Welty e Stemple compararam o SQL com uma linguagem em que a consulta é escrita como uma sequência de operações. Nas perguntas difíceis, quem usou a linguagem em sequência escreveu respostas melhores [@welty1981].

**A sintaxe do `WITH` atrapalha quem começa.** Neumann e Leis analisaram 130.998 consultas digitadas em um site usado sobretudo por estudantes. No conjunto todo, 38% deram erro. Entre as que continham `WITH`, só 45% estavam corretas, isto é, 55% não estavam [@neumann2024, p. 1-2 do PDF]. A comparação pede cuidado: quem usa `WITH` provavelmente está tentando algo mais difícil. Os erros que eles listam são de pontuação: falta de vírgula entre etapas, vírgula depois da última, `WITH` repetido, parênteses ausentes.

**Consultas aninhadas parecem difíceis a quem estuda.** Em uma pesquisa de opinião na tese de Obaido, na África do Sul, com 161 estudantes, 96,3% concordaram que consultas aninhadas são difíceis [@obaido2022, p. 107]. É percepção, e não desempenho.

Junte as peças e a recomendação sobrevive com outra justificativa. Há indício de que pensar em etapas ajuda a escrever. Há certeza de que a construção é comum: em uma semana de consultas de ferramentas de relatório em uma nuvem comercial, 25% usavam CTE [@szlang2025, p. 5128]. Que ela facilite a leitura é uma crença razoável, amplamente compartilhada, à espera de um experimento. A parte "Agora" propõe um.

## Três previsões que costumam falhar
**O nome pode esconder uma tabela.** O que a consulta abaixo conta?

```sql rodar
CREATE TABLE viagens (linha VARCHAR, passageiros INTEGER);
INSERT INTO viagens VALUES ('Azul', 30), ('Azul', 20),
  ('Verde', 40), ('Verde', 45), ('Rosa', 10), ('Rosa', 15);

WITH viagens AS (
    SELECT * FROM viagens WHERE passageiros >= 20
)
SELECT count(*) AS linhas FROM viagens;
```

Dentro dos parênteses, `viagens` é a tabela, porque a etapa ainda não existe. Fora deles, é a etapa. A resposta é 4. A consulta é válida, e quem lê só a última linha conta 6. Funciona como em qualquer linguagem em que um nome local encobre um global, e o conserto é o mesmo: não reuse o nome. `viagens_cheias` custa sete letras.

**A etapa não promete ordem.** Um `ORDER BY` dentro da CTE não obriga a consulta final a devolver as linhas nessa ordem. Uma etapa é uma tabela, e tabela não tem ordem. Quem ordena é o último `SELECT`, como a aula já disse, e a exceção aparente é o `ORDER BY` com `LIMIT`, em que a ordem escolhe *quais* linhas entram.

**A etapa pode ser calculada mais de uma vez.** Aqui as duas imagens da primeira parte se separam. Sorteie um número em uma etapa e use-o duas vezes. Os dois usos veem o mesmo número?

::: experimento Definição ou resultado?
Preveja `true` ou `false` para cada consulta. A segunda pede ao banco que não guarde a etapa.
```sql rodar
WITH sorteio AS (SELECT random() AS r)
SELECT a.r = b.r AS mesmo_numero FROM sorteio AS a, sorteio AS b;

WITH sorteio AS NOT MATERIALIZED (SELECT random() AS r)
SELECT a.r = b.r AS mesmo_numero FROM sorteio AS a, sorteio AS b;
```
:::

A primeira responde `true`: a etapa foi calculada uma vez, e os dois usos leram o resultado. A segunda responde `false`: a definição foi copiada, e cada cópia sorteou o seu. As duas palavras a mais, `NOT MATERIALIZED`, parecem um ajuste de desempenho e mudaram a **resposta**. A documentação do DuckDB lista a presença de função volátil entre os motivos para não embutir a etapa por conta própria [@duckwith], e a do PostgreSQL também só embute consultas sem funções desse tipo [@pgwith]. Uma ordem explícita passou por cima da proteção.

# rodar
## Guardar ou embutir: a conta que o banco faz
Diante de uma etapa usada $n$ vezes, o banco tem dois caminhos. **Embutir**: copiar a definição em cada uso e deixar cada cópia se adaptar ao lugar onde caiu. **Materializar**: calcular uma vez, guardar e ler $n$ vezes.

::: teorema Ponto de equilíbrio
Seja $C$ o custo de calcular a etapa, $W$ o de gravar o resultado e $L$ o de lê-lo, com $L < C$. Se todos os usos precisam da etapa inteira, materializar é mais barato exatamente quando
$$ n > \frac{C + W}{C - L} $$
:::
::: demonstracao
Embutir custa $nC$. Materializar custa $C + W + nL$. A desigualdade $C + W + nL < nC$ equivale a $C + W < n(C - L)$, e $C - L$ é positivo.
:::

```svg alt="Gráfico de custo por número de usos. Embutir parte do zero e sobe 40 por uso; guardar parte de 100 e sobe 20 por uso. As retas se cruzam em 5 usos, com custo 200" legenda="Calcular custa 40, gravar 60 e ler 20, valores inventados. À esquerda do ponto amarelo, copiar é mais barato; à direita, calcular uma vez e reler."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M56 238H380" stroke="#33445a"/><text x="48" y="243" fill="#a9b7c6" font-size="15" text-anchor="end">0</text><path d="M56 178H380" stroke="#33445a"/><text x="48" y="183" fill="#a9b7c6" font-size="15" text-anchor="end">100</text><path d="M56 118H380" stroke="#33445a"/><text x="48" y="123" fill="#a9b7c6" font-size="15" text-anchor="end">200</text><path d="M56 58H380" stroke="#33445a"/><text x="48" y="63" fill="#a9b7c6" font-size="15" text-anchor="end">300</text><path d="M56 238.0L344 46" stroke="#fb8b8b" stroke-width="3"/><path d="M56 178L373 72" stroke="#34d399" stroke-width="3" stroke-dasharray="8 5"/><circle cx="236" cy="118" r="7" fill="#facc15"/><text x="221.6" y="81" fill="#fb8b8b" font-size="16" text-anchor="end" font-weight="700">embutir</text><text x="99.19999999999999" y="142" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">guardar</text><text x="246.79999999999998" y="148" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">empate em 5 usos</text><text x="92" y="258" fill="#a9b7c6" font-size="15" text-anchor="middle">1</text><text x="128" y="258" fill="#a9b7c6" font-size="15" text-anchor="middle">2</text><text x="164" y="258" fill="#a9b7c6" font-size="15" text-anchor="middle">3</text><text x="200" y="258" fill="#a9b7c6" font-size="15" text-anchor="middle">4</text><text x="236" y="258" fill="#a9b7c6" font-size="15" text-anchor="middle">5</text><text x="272" y="258" fill="#a9b7c6" font-size="15" text-anchor="middle">6</text><text x="308" y="258" fill="#a9b7c6" font-size="15" text-anchor="middle">7</text><text x="344" y="258" fill="#a9b7c6" font-size="15" text-anchor="middle">8</text><text x="210" y="280" fill="#a9b7c6" font-size="15" text-anchor="middle">número de usos da etapa</text><text x="8" y="22" fill="#a9b7c6" font-size="15" text-anchor="start">custo</text></svg>
```

O lado direito é sempre maior que 1, então materializar uma etapa usada uma vez só nunca compensa nesse modelo. El-Helw e colegas adotam isso como regra fixa no otimizador que descrevem: etapa com um uso é sempre embutida [@elhelw2015, p. 1710]. Se o resultado é pequeno e caro de calcular, como um agrupamento de milhões de linhas em cem, $W$ e $L$ são quase nulos, e dois usos já pagam a gravação.

A hipótese "todos os usos precisam da etapa inteira" é a que falha na prática. Se um dos usos filtra, a cópia embutida pode calcular só o pedaço dele. Com $C_i$ para o custo da cópia adaptada ao uso $i$, a comparação passa a ser entre $\sum_i C_i$ e $C + W + nL$. Um dos $C_i$ pode ser mil vezes menor do que $C$.

## O mesmo resultado com trabalhos diferentes
Dá para ver as duas estratégias no plano. O programa monta 10.000 viagens de 100 linhas de ônibus, numeradas de 0 a 99, e pergunta ao DuckDB quantas viagens cada estratégia somou.

::: experimento Contar viagens somadas em vez de segundos
A etapa soma os passageiros por linha de ônibus. Os quatro finais filtram de modos diferentes. Preveja o caso mais econômico e o mais caro.
```python rodar
import json

import duckdb

banco = duckdb.connect()
banco.execute("SET threads = 1")
banco.execute("""CREATE TABLE viagens AS
SELECT i % 100 AS linha, i % 7 AS passageiros
FROM range(10000) AS t(i)""")


def somadas(consulta):
    texto = banco.execute("EXPLAIN (ANALYZE, FORMAT JSON) " + consulta).fetchone()[1]
    fila, total, guardou = json.loads(texto)["operator"], 0, False
    while fila:
        no = fila.pop()
        fila += no.get("children", [])
        guardou |= no["name"] == "CTE"
        if "HASH_GROUP_BY" in no["name"]:
            total += no["children"][0]["intermediate_rows"]
    return total, "guardou" if guardou else "embutiu"


etapa = """WITH totais AS {} (SELECT linha,
  sum(passageiros) AS total FROM viagens GROUP BY linha) """
par = """SELECT count(*) FROM totais AS a
JOIN totais AS b ON a.total > b.total"""
finais = {
    "um uso, filtrado": "SELECT total FROM totais WHERE linha = 5",
    "dois usos, sem filtro": par,
    "dois usos, um filtrado": par + " WHERE b.linha = 5",
    "dois usos, dois filtros": par + " WHERE b.linha = 5 AND a.linha = 7",
}
for nome, final in finais.items():
    for modo in ("", "MATERIALIZED", "NOT MATERIALIZED"):
        linhas, jeito = somadas(etapa.format(modo) + final)
        print(f"{nome:23} {modo or 'livre':16} {jeito} {linhas:6}")
```
:::

Leia a coluna da direita por grupos.

**Um uso.** O banco embutiu a etapa e levou o filtro `linha = 5` *através* do agrupamento, até a leitura: cem viagens somadas em vez de dez mil. Isso é correto porque o filtro usa a coluna do `GROUP BY`, e um grupo inteiro passa ou não passa.

**Dois usos sem filtro.** É o caso do teorema: guardar soma cada viagem uma vez, e duas cópias somariam o dobro. A última linha do grupo surpreende. Mandamos não guardar, e o plano guardou. Depois de copiar a definição, o otimizador encontrou dois trechos idênticos e os reuniu em uma etapa que ele mesmo criou. Essa eliminação de trechos repetidos existe em outros sistemas e funciona até em consultas sem nenhum `WITH` [@elhelw2015, p. 1712-1713].

**Dois usos, um filtrado.** As cópias já não são iguais, e `NOT MATERIALIZED` cumpre o que diz. A cópia filtrada quase não custa, então embutir perde por pouco. Se a cópia guardada fosse cara de gravar, embutir ganharia.

**Dois usos, dois filtros.** Aqui o DuckDB guardou a etapa e mesmo assim somou só 200 viagens. Ele juntou os dois filtros com um "ou", levou `linha = 5 OR linha = 7` para dentro da etapa e refez cada filtro na saída. É a técnica que El-Helw e colegas descrevem para guardar sem calcular à toa [@elhelw2015, p. 1710]. O manual do PostgreSQL 19 avisa que lá isso não acontece: uma etapa com vários usos é calculada como foi escrita [@pgwith].

O experimento também mostra por que não convém decorar a regra do manual. A documentação do DuckDB 2.0 cita, entre as condições para embutir, que a etapa não faça agregação agrupada [@duckwith]. No nosso primeiro caso ela fazia, e foi embutida. O plano mostra o que aconteceu; o manual descreve a intenção. A aula [aula:indice] ensina a ler o plano com calma.

## Quanto isso pesa em um sistema grande
El-Helw e colegas mediram o efeito em um banco distribuído de oito máquinas, com 5 terabytes e as 48 consultas de um teste padrão que contêm CTE. O otimizador deles, que decide caso a caso, gastou 43% menos tempo total do que o anterior, que sempre embutia [@elhelw2015, p. 1714]. Nas 34 consultas em que a escolha fazia diferença, embutir sempre foi, em média, 44% pior, e quatro vezes pior no caso extremo. Mas nunca embutir também tem seu fracasso: em duas consultas, cuja etapa se reduzia a poucas centenas de linhas depois do filtro, não embutir dobrou o tempo [@elhelw2015, p. 1715].

São números de fabricante, sobre o próprio produto, em um teste sintético. Os autores dizem que não compararam com outros bancos e que algumas consultas pioraram, por erro nas estimativas [@elhelw2015, p. 1714]. O que se aproveita é o desenho do resultado: **nenhuma das duas regras fixas vence sempre**.

Há ainda um terceiro caminho, que evita tanto a cópia quanto a gravação. Bruno e colegas mostram, para o Amazon Athena, que certas consultas com dois usos da mesma etapa podem ser **fundidas** em uma passagem só. O exemplo principal deles é conhecido: calcular um total por grupo e juntá-lo de volta para comparar cada linha com a média do grupo. Uma função de janela faz o mesmo lendo os dados uma vez, e a troca cortou a latência daquela consulta em 48% [@bruno2022, p. 2 do PDF]. Quem conhece a aula [aula:janela] pode fazer a troca à mão, e o texto também fica mais curto.

## O conselho envelhece mais depressa que a sintaxe
Em 2015, El-Helw e colegas descreviam o PostgreSQL como um banco que trata a CTE como um meio de **isolar** uma parte da consulta: calculada à parte, sem receber filtros de fora [@elhelw2015, p. 1706]. Muita gente usava isso de propósito, como uma barreira contra escolhas ruins do otimizador. O manual da versão 19 descreve outra regra [@pgwith]:

| Situação | PostgreSQL 19 | DuckDB 2.0 |
|---|---|---|
| Um uso, sem função volátil | embute | embute, salvo exceções |
| Dois usos ou mais | guarda | guarda |
| `AS MATERIALIZED` | guarda | guarda |
| `AS NOT MATERIALIZED` | embute | embute, e pode reunir cópias iguais |
| Etapa que altera dados | roda uma vez, até o fim | recomenda `MATERIALIZED` |

As duas documentações concordam hoje, e isso pode mudar. A lição para quem lê artigos e ouve conselhos é perguntar *qual banco e qual versão*. "CTE é lenta" foi uma boa advertência em um banco, em uma época. "CTE é de graça" é a frase errada do momento.

E um conselho de escrita que não envelhece: use as palavras `MATERIALIZED` e `NOT MATERIALIZED` só depois de ver o plano, com um comentário que diga por quê. Elas congelam uma decisão que dependia do volume dos dados, e o volume muda.

# linhas
## A troca por nome é uma igualdade, sob uma hipótese
A definição por substituição promete que guardar e embutir dão a mesma resposta. O sorteio da parte anterior quebrou a promessa. Eis a condição.

::: teorema Guardar e embutir coincidem
Seja $q$ uma consulta **determinística**: avaliada duas vezes sobre os mesmos dados, devolve a mesma tabela. Então, em um comando que lê um único estado do banco e não o altera, avaliar $q$ uma vez e ler o resultado $n$ vezes dá o mesmo que avaliar $q$ em cada um dos $n$ usos.
:::
::: demonstracao
Todos os usos ocorrem sobre o mesmo estado. Por hipótese, cada avaliação de $q$ devolve a mesma tabela $T$. No primeiro modo, a consulta final recebe $T$ nos $n$ lugares, porque lê a cópia guardada. No segundo, recebe $T$ nos $n$ lugares, porque cada avaliação a produz. A consulta final tem as mesmas entradas nos dois modos. Para várias etapas, aplique o argumento a uma por vez, na ordem em que aparecem.
:::

Cada palavra da hipótese tem um modo próprio de falhar:
- **Funções voláteis.** `random()`, geradores de identificador e contadores de sequência.
- **`LIMIT` sem ordem completa.** `SELECT * FROM viagens LIMIT 10` não é determinística: qualquer grupo de dez linhas obedece ao pedido. Usada duas vezes e embutida, pode entregar dois grupos. Inclua no `ORDER BY` uma chave que desempate.
- **Soma de ponto flutuante.** A ordem das parcelas muda os últimos algarismos, e em execução paralela a ordem varia. Dois cálculos do mesmo total podem diferir na última casa, e uma comparação com `=` entre eles falha. Use tipo decimal.

A mesma equivalência serve de instrumento de teste. Niu e colegas escreveram a mesma etapa como view, como CTE e como tabela temporária, compararam as respostas e, onde diferiam, acharam um defeito do banco. Foram 64 defeitos em quatro sistemas conhecidos, 63 confirmados por quem os mantém [@niu2026, p. 1]. Trocar a escrita e comparar é um recurso ao alcance de qualquer pessoa que desconfie de um resultado.

## Etapas que alteram dados não são visões
No PostgreSQL e, desde a versão 2.0, no DuckDB, uma etapa pode ser um `INSERT`, `UPDATE` ou `DELETE` que devolve as linhas afetadas. É útil para mover linhas de uma tabela a outra em um comando só. E é onde a imagem de receita, uma coisa depois da outra, mais engana.

No PostgreSQL, todas as partes do comando veem a mesma fotografia do banco, tirada no início. Se uma etapa aumenta os preços e a consulta final lê a **tabela**, ela enxerga os preços antigos. Para ver os novos, precisa ler o que a etapa **devolveu** [@pgwith]. Vejamos o DuckDB.

```sql rodar
CREATE TABLE produtos AS SELECT * FROM
  (VALUES (1, 10), (2, 20)) AS t(id, preco);

WITH novos AS (
    UPDATE produtos SET preco = preco * 2 RETURNING *
)
SELECT (SELECT sum(preco) FROM novos) AS pela_etapa,
       (SELECT sum(preco) FROM produtos) AS pela_tabela;
```

Na versão 2.0.1, os dois caminhos deram 60. Pelo que o manual do PostgreSQL descreve, lá a segunda coluna seria 30. O mesmo texto, dois bancos, dois números, nenhum erro. A recomendação vale nos dois: em um comando com etapa que altera dados, **leia só o que ela devolve**, e nunca a tabela que ela mexeu.

## Escolher o que guardar é um problema difícil
Com uma etapa, a decisão é a desigualdade do ponto de equilíbrio. Com $k$ etapas que se usam entre si, há $2^k$ combinações, e a decisão sobre uma muda a conta das outras. O programa abaixo tenta todas para três etapas em sequência. Os custos são inventados para a aula.

::: experimento Guardar uma etapa muda o valor de guardar outra
A consulta final usa `ranking` duas vezes, `resumo` uma e `limpa` uma. A etapa `limpa` é grande: gravá-la custa 80 e lê-la custa 40. Qual das oito opções vence?
```python rodar
from itertools import combinations

calcular = {"limpa": 100, "resumo": 40, "ranking": 5}
usa = {"limpa": [], "resumo": ["limpa"], "ranking": ["resumo"]}
final = ["ranking", "ranking", "resumo", "limpa"]
gravar = {"limpa": 80, "resumo": 6, "ranking": 6}
ler = {"limpa": 40, "resumo": 2, "ranking": 2}


def custo(guardadas):
    def obter(e):
        return ler[e] if e in guardadas else fazer(e)

    def fazer(e):
        return calcular[e] + sum(obter(f) for f in usa[e])

    preparo = sum(fazer(e) + gravar[e] for e in guardadas)
    return preparo + sum(obter(e) for e in final)


opcoes = [g for n in range(4) for g in combinations(calcular, n)]
for g in sorted(opcoes, key=custo):
    print(f"{custo(g):>4}  guarda: {', '.join(g) or 'nada'}")
```
:::

Sozinha, guardar `limpa` parece um bom negócio: baixa o custo de 530 para 470. Mas, depois que `resumo` está guardada, guardar `limpa` *piora* a conta, de 262 para 322, porque quase ninguém mais precisa dela. O benefício de uma etapa depende do que já foi guardado. Quem decide etapa por etapa, sem voltar atrás, pode parar em uma combinação ruim.

O problema tem nome, **otimização de várias consultas**, e uma literatura longa. Roy e colegas lembram que o espaço de busca cresce de forma duplamente exponencial com o tamanho das consultas, e que por isso a técnica foi tida como impraticável. A proposta deles é gulosa: guardar primeiro a etapa que mais economiza, recalcular os benefícios e repetir [@roy1999, p. 1-2]. Eles também notam que o melhor plano conjunto pode usar, para uma das consultas, um plano que sozinho não seria o melhor, só para criar uma parte em comum [@roy1999, p. 2].

Zhou e colegas atacaram outra parte: descobrir sozinho as partes *parecidas*, e não só as iguais, e construir uma etapa que cubra todas [@zhou2007]. O assunto segue vivo. Em 2026, Bruno, Galindo-Legaria e Joshi ainda descrevem como limitada a capacidade dos otimizadores de reaproveitar trechos quase iguais, que nascem de consultas escritas aos poucos e de reúso parcial por `WITH` [@bruno2026, p. 623]. Para quem escreve, a consequência é direta: duas etapas que diferem por um filtro podem ser calculadas duas vezes. Uma etapa mais larga, com o filtro nos usos, ajuda o banco a perceber.

## Por que o banco pode travar esperando por si mesmo
Uma etapa guardada cria um produtor e vários consumidores dentro do mesmo plano. Em execução paralela, isso abre a porta a um **impasse**. El-Helw e colegas dão o exemplo de uma junção que pede primeiro as linhas do lado esquerdo. Se o lado esquerdo só lê a etapa, e a etapa está pendurada para ser calculada do lado direito, o esquerdo espera pelo direito, e o direito só começa quando o esquerdo terminar. Há um caso pior, que depende dos dados: se um filtro não devolve nada, o banco pula o outro lado da junção, e com ele o cálculo da etapa que um terceiro lugar vai ler [@elhelw2015, p. 1708].

A solução deles é um operador que obriga a etapa a terminar antes de o resto começar. Custa um pouco de paralelismo e compra a garantia. É a mesma troca que aparece em qualquer sistema com filas, e um bom exemplo de que "calcular uma vez e guardar" esconde decisões de engenharia.

## O que nenhuma consulta sem recursão responde
A pergunta "de quais cidades se chega a quais outras, com qualquer número de paradas" parece pedir só mais uma junção. Pede infinitas. Vale entender por quê, porque o argumento diz onde a CTE comum acaba e a recursiva começa.

::: teorema Um número fixo de junções não alcança qualquer distância
Nenhuma consulta feita de seleções por igualdade, projeções, junções e uniões, com ou sem CTEs e sem recursão, devolve em todo grafo exatamente os pares $(a, b)$ com caminho de $a$ até $b$.
:::
::: demonstracao
Substitua as CTEs. Sobra uma união de consultas, e em cada uma a tabela de ligações é mencionada um número fixo de vezes. Seja $k$ o maior desses números. Cada linha da resposta nasce de uma escolha de no máximo $k$ ligações.

Tome um grafo que é uma fila de $k + 1$ ligações, de $a$ até $b$. Se a consulta está certa, ela devolve $(a, b)$ usando no máximo $k$ ligações. Sobra ao menos uma que não foi usada. Apague-a. As ligações usadas continuam lá, e a consulta não tem como notar a falta, porque só combina linhas que existem. Ela ainda devolve $(a, b)$. Mas o caminho foi cortado, e a resposta está errada.
:::

O teorema não impede uma resposta para cada tamanho. Dobrar a distância a cada etapa faz $k$ CTEs alcançarem distância $2^k$, e o nome é o que impede o texto de explodir.

```python rodar
import duckdb

banco = duckdb.connect()
banco.execute("""CREATE TABLE ligacoes AS
SELECT i AS de, i + 1 AS para FROM range(20) AS t(i)""")
for etapas in range(6):
    texto = "WITH c0 AS (SELECT * FROM ligacoes)"
    for i in range(1, etapas + 1):
        texto += f""", c{i} AS (SELECT * FROM c{i - 1} UNION
  SELECT a.de, b.para FROM c{i - 1} AS a
  JOIN c{i - 1} AS b ON b.de = a.para)"""
    pares, longe = banco.execute(
        f"{texto} SELECT count(*), max(para - de) FROM c{etapas}"
    ).fetchone()
    print(f"{etapas} etapas: {pares:>3} pares, até {longe:>2}")
```

Com cinco etapas, uma fila de 20 ligações está resolvida, com seus 210 pares. Uma de 33 não estaria. Para usar esse recurso é preciso saber o tamanho antes de escrever, e a recursão é o que dispensa saber.

O argumento da ligação apagada só vale para consultas que combinam linhas. O SQL tem mais: nega, agrupa, conta e faz contas. Com isso, ele responde perguntas que a álgebra relacional pura não responde, como comparar o tamanho de duas tabelas. Será que algum truque com `COUNT` e aritmética decide se há caminho? Libkin observou que a crença geral de que não há era, por muito tempo, citada com provas que tratavam só da álgebra pura [@libkin2003, p. 3 do PDF]. A prova para o SQL com agregação veio por outra ideia, a de que uma consulta é míope.

::: definicao Consulta local
O **raio** de visão de uma consulta sobre grafos é um número $r$ tal que a resposta para um par $(a, b)$ só depende do desenho do grafo até a distância $r$ de $a$ e de $b$, sem distinguir desenhos iguais. A distância conta ligações sem olhar o sentido das setas. Uma consulta é **local** se tem um raio que serve para todos os grafos.
:::

Libkin prova que toda consulta de grafo em uma álgebra que modela o SQL básico, com agrupamento e quaisquer funções de agregação e de aritmética, é local, desde que os identificadores dos pontos só possam ser comparados por igualdade [@libkin2003, p. 9 e 13 do PDF]. O que falta para concluir cabe em um parágrafo.

::: teorema Ter caminho não é uma pergunta local
Não existe raio que sirva para decidir, em todo grafo, se há caminho de um ponto a outro.
:::
::: demonstracao
Suponha que $r$ sirva. Tome uma fila longa, com todas as setas para a direita, e dois pontos: $a$, e mais adiante $b$, separados por pelo menos $2r + 2$ ligações e ambos a mais de $r$ das pontas. Até a distância $r$, o que se vê ao redor de $a$ é um trecho de fila com $r$ pontos de cada lado. Ao redor de $b$ se vê a mesma coisa. Os dois trechos não se tocam.

Então o desenho visto a partir do par $(a, b)$ é igual ao visto a partir de $(b, a)$: troque um trecho pelo outro. A consulta tem de dar a mesma resposta para os dois pares. Mas há caminho de $a$ para $b$, e não há de $b$ para $a$.
:::

```svg alt="Fila de pontos com setas para a direita. Dois trechos tracejados, em volta de a e em volta de b, mostram desenhos idênticos e não se tocam" legenda="Uma consulta míope só enxerga dentro dos tracejados. Como os dois são iguais, ela não sabe dizer qual vem antes."
<svg viewBox="0 0 400 214" font-family="system-ui"><rect width="400" height="214" fill="#0f1419"/><path d="M10 96H388" stroke="#a9b7c6" stroke-width="2"/><rect x="38" y="62" width="132" height="68" rx="14" fill="#17202c" stroke="#6aaeff" stroke-width="2" stroke-dasharray="7 5"/><path d="M38 96H170" stroke="#a9b7c6" stroke-width="2"/><text x="104" y="52" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">o que se vê de a</text><rect x="230" y="62" width="132" height="68" rx="14" fill="#17202c" stroke="#c084fc" stroke-width="2" stroke-dasharray="7 5"/><path d="M230 96H362" stroke="#a9b7c6" stroke-width="2"/><text x="296" y="52" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">o que se vê de b</text><circle cx="8" cy="96" r="5" fill="#e6edf3"/><path d="M23 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="40" cy="96" r="5" fill="#e6edf3"/><path d="M55 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="72" cy="96" r="5" fill="#e6edf3"/><path d="M87 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="104" cy="96" r="8" fill="#6aaeff"/><path d="M119 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="136" cy="96" r="5" fill="#e6edf3"/><path d="M151 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="168" cy="96" r="5" fill="#e6edf3"/><path d="M183 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="200" cy="96" r="5" fill="#e6edf3"/><path d="M215 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="232" cy="96" r="5" fill="#e6edf3"/><path d="M247 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="264" cy="96" r="5" fill="#e6edf3"/><path d="M279 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="296" cy="96" r="8" fill="#c084fc"/><path d="M311 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="328" cy="96" r="5" fill="#e6edf3"/><path d="M343 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="360" cy="96" r="5" fill="#e6edf3"/><path d="M375 90l9 6-9 6z" fill="#a9b7c6"/><circle cx="392" cy="96" r="5" fill="#e6edf3"/><text x="104" y="122" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">a</text><text x="296" y="122" fill="#c084fc" font-size="16" text-anchor="middle" font-weight="700">b</text><text x="200" y="168" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">raio 2: os dois desenhos são iguais</text><text x="200" y="192" fill="#facc15" font-size="15" text-anchor="middle">há caminho de a até b, e não de b até a</text></svg>
```

Junte as duas partes e fica provado que o SQL sem recursão, nessas condições, não decide se há caminho, use o agregado que quiser. A condição importa, e Libkin insiste nela. Se os identificadores também puderem ser comparados com $<$, como em qualquer banco real, a prova deixa de valer. Mostrar que o SQL continua incapaz separaria classes de complexidade que ninguém sabia separar [@libkin2003, p. 25-27 do PDF]. E com aritmética de frações e funções numéricas sem limite, toda consulta computável passa a ser exprimível, ao preço de codificar o banco inteiro em um número com milhares de algarismos [@libkin2003, p. 28-29 do PDF]. A frase honesta é: sem recursão, *não se conhece* consulta de tamanho fixo e uso razoável que responda, e há prova de que não existe quando os identificadores não têm ordem.

## A repetição do `WITH RECURSIVE` é um laço com memória curta
Agora a segunda construção. Hirn e Grust descrevem a execução como um laço, igual ao dos manuais [@hirn2023, p. 1-2]:
1. Rode a consulta inicial. Ponha as linhas no resultado e em uma **mesa de trabalho**.
2. Rode o passo recursivo lendo *só* a mesa de trabalho.
3. Ponha as linhas novas no resultado. Elas viram a nova mesa.
4. Repita até a mesa ficar vazia.

Com `UNION`, linhas que já apareceram são descartadas. Com `UNION ALL`, não. Isso decide se o laço termina.

::: teorema Quando a repetição para
Se o passo recursivo só devolve valores que já existem em um conjunto finito $D$, e a etapa tem $c$ colunas, a versão com `UNION` para depois de no máximo $|D|^c$ repetições que produzem alguma linha.
:::
::: demonstracao
Toda linha possível é uma sequência de $c$ valores de $D$, e há $|D|^c$ delas. Com `UNION`, cada repetição que não esvazia a mesa acrescenta ao menos uma linha inédita ao resultado. Uma linha inédita só pode ser acrescentada uma vez. Logo o número de repetições produtivas não passa do número de linhas possíveis.
:::

A hipótese sobre $D$ é violada com frequência sem que se perceba. Uma coluna `distancia + 1` cria valores novos a cada volta. O manual do PostgreSQL avisa: com uma coluna de profundidade, trocar `UNION ALL` por `UNION` não interrompe o laço em um grafo com ciclo [@pgwith].

::: experimento Um passeio em um mapa com volta
As ligações vão de A a B, de B a C, de C de volta a A e de C a D. A primeira consulta termina. A segunda só termina porque limitamos os passos.
```sql rodar
CREATE TABLE ligacoes AS SELECT * FROM
  (VALUES ('A', 'B'), ('B', 'C'), ('C', 'A'), ('C', 'D'))
    AS t(de, para);

WITH RECURSIVE alcance(ponto) AS (
    SELECT 'A'
    UNION
    SELECT l.para FROM alcance AS a
    JOIN ligacoes AS l ON l.de = a.ponto
)
SELECT string_agg(ponto, ' ' ORDER BY ponto) AS pontos
FROM alcance;

WITH RECURSIVE passeio(ponto, passos) AS (
    SELECT 'A', 0
    UNION ALL
    SELECT l.para, p.passos + 1 FROM passeio AS p
    JOIN ligacoes AS l ON l.de = p.ponto WHERE p.passos < 9
)
SELECT ponto, count(*) AS vezes, min(passos) AS menor_distancia
FROM passeio GROUP BY ponto ORDER BY ponto;
```
:::

A segunda consulta visita A quatro vezes e D três. Com `UNION ALL`, cada linha é um **caminho**, e não um lugar. Se a etapa seguinte somasse um valor por ponto, somaria uma vez por caminho: é o defeito da aula [aula:joindup] em outra roupa. Em uma lista de componentes de um produto, contar caminhos é exatamente o que se quer, porque a mesma peça entra em duas montagens. Em um organograma, não.

::: exemplo Quantos parafusos há em uma bicicleta
Uma bicicleta tem 2 rodas e 1 quadro. Cada roda leva 4 parafusos, e o quadro leva 6. O passo recursivo multiplica as quantidades ao descer, e a soma final junta os caminhos.
```sql rodar
CREATE TABLE montagem AS SELECT * FROM
  (VALUES ('bicicleta', 'roda', 2), ('bicicleta', 'quadro', 1),
    ('roda', 'parafuso', 4), ('quadro', 'parafuso', 6))
    AS t(item, parte, quantidade);

WITH RECURSIVE dentro(parte, quantidade) AS (
    SELECT parte, quantidade FROM montagem WHERE item = 'bicicleta'
    UNION ALL
    SELECT m.parte, d.quantidade * m.quantidade
    FROM dentro AS d JOIN montagem AS m ON m.item = d.parte
)
SELECT parte, count(*) AS caminhos, sum(quantidade) AS total
FROM dentro GROUP BY parte ORDER BY parte;
```
São $2 \cdot 4 + 1 \cdot 6 = 14$ parafusos, por dois caminhos. Trocar por `UNION` seria um erro à espera de uma coincidência: se os dois caminhos dessem a mesma quantidade, um deles sumiria.
:::

## Por que o padrão desconfia de agregação dentro da recursão
A soma do exemplo está **fora** da recursão, e não por estilo. Vários bancos recusam `GROUP BY` ou `NOT EXISTS` sobre a etapa dentro do passo recursivo. A razão é o que "resultado" significa quando algo se define por si mesmo.

Veja a etapa como a solução de uma equação, $T = F(T)$: o conjunto que, passado pelo cálculo, devolve ele mesmo. Uma equação pode ter várias soluções ou nenhuma. Quando $F$ é **monótona**, isto é, quando mais linhas na entrada nunca tiram linhas da saída, existe uma solução que é a menor de todas, e o laço a encontra.

::: teorema A menor solução, encontrada de baixo para cima
Seja $F$ uma função monótona sobre os subconjuntos de um conjunto finito de linhas. A sequência $N_0 = \varnothing$, $N_{i+1} = F(N_i)$ cresce até parar em um conjunto $N$ com $F(N) = N$, e $N$ está contido em qualquer outra solução de $T = F(T)$.
:::
::: demonstracao
**Cresce.** $N_0 = \varnothing \subseteq N_1$. Se $N_{i-1} \subseteq N_i$, a monotonia dá $F(N_{i-1}) \subseteq F(N_i)$, isto é, $N_i \subseteq N_{i+1}$. **Para.** Uma sequência crescente de subconjuntos de um conjunto finito só pode aumentar um número finito de vezes; quando $N_{i+1} = N_i$, vale $F(N_i) = N_i$. **É a menor.** Seja $S = F(S)$. Então $N_0 = \varnothing \subseteq S$, e, se $N_i \subseteq S$, a monotonia dá $N_{i+1} = F(N_i) \subseteq F(S) = S$. Logo $N \subseteq S$.
:::

Sem monotonia, a garantia some. A regra "uma linha está em $T$ se não está em $T$" corresponde a $F(T) = D \setminus T$, que não tem solução nenhuma. O laço ficaria alternando entre tudo e nada. Agregações também quebram a monotonia: ao chegar uma linha nova, a contagem antiga deixa de valer e teria de ser retirada.

Hirn e Grust veem nessa exigência a origem das restrições de escrita que tornam a recursão em SQL penosa, e propõem abandonar a leitura por equação e assumir o laço como definição [@hirn2023, p. 1]. É uma troca real: ganha-se liberdade e perde-se a certeza de que o resultado não depende da ordem das voltas. A saída segura, aceita em todos os sete bancos de um levantamento recente, é a **agregação estratificada**: termine a recursão em uma etapa e agregue na seguinte [@herlihy2025, p. 5:5], como fizemos com os parafusos.

## Até onde a recursão chega
A menor solução é também uma régua. Se o passo só devolve valores que já estão no banco, o teorema da parada diz que há no máximo $|D|^c$ voltas, e cada volta é uma consulta comum. O trabalho total é um polinômio no tamanho dos dados: pode ser grande, e nunca explode como $2^n$.

O resultado mais bonito da área diz que a volta também vale. Immerman e, de modo independente, Vardi mostraram no começo dos anos 1980 que o cálculo relacional com um operador de menor ponto fixo, sobre dados com uma ordem total, expressa *exatamente* as consultas que podem ser respondidas em tempo polinomial [@immerman1986, p. 1-2 do PDF; @green2013, p. 126]. De um lado há uma definição de lógica, sem relógio nem memória. Do outro, uma medida de tempo de máquina. São o mesmo conjunto de perguntas.

A ordem é indispensável. Sem ela, o ponto fixo não sabe decidir se uma tabela tem um número par de linhas [@immerman1986, p. 5 do PDF]. Em SQL isso soa absurdo, porque `count(*) % 2` responde. É que o SQL tem contagem e ordem de fábrica, e as linguagens da teoria não têm. Convém guardar os botões separados:

| Linguagem | Chega a | Não chega a |
|---|---|---|
| Junções e uniões, sem recursão | caminhos até um tamanho fixo | "existe caminho?" |
| SQL com agregação, sem recursão, identificadores sem ordem | comparar contagens, médias | "existe caminho?" |
| Ponto fixo, sem ordem | "existe caminho?" | paridade |
| Ponto fixo, com ordem | todo problema de tempo polinomial | o que exige mais que tempo polinomial |
| `WITH RECURSIVE` que cria valores novos | qualquer cálculo | garantia de que termina |

A última linha explica uma aparente contradição. Lemos que o SQL recursivo é capaz de qualquer cálculo e também que a recursão com `UNION` sempre termina. As duas coisas valem para usos diferentes. Enquanto o passo só copia valores, o universo é finito e a parada é garantida. Quando ele calcula `n + 1` ou concatena textos, o universo é infinito, e com a potência total vem o laço que pode não acabar. Se a sua recursão não precisa criar valores, não crie: é a diferença entre as duas últimas linhas.

::: lema Recursão linear é um passeio
Considere uma etapa recursiva com `UNION` em que a etapa aparece uma vez no passo, sem agregação nem negação sobre ela. Monte um grafo cujos pontos são todas as linhas possíveis, com uma seta de $t$ para $u$ quando o passo, aplicado só à linha $t$, devolve $u$. O resultado da etapa é o conjunto dos pontos alcançáveis a partir das linhas da consulta inicial.
:::
::: demonstracao
Como a etapa aparece uma vez, cada linha nova nasce de uma única linha da volta anterior, combinada com tabelas comuns. Voltando de mãe em mãe chega-se a uma linha inicial, e isso é um caminho no grafo. No outro sentido, se há um caminho de $i$ setas, a linha do fim é produzida até a volta $i$, por indução em $i$. O `UNION` só evita repetir pontos já visitados.
:::

Assim, "existe caminho?" não é *um* uso da recursão linear. É o único, visto na escala das linhas. A pergunta que o SQL comum não responde é exatamente a que o `WITH RECURSIVE` do padrão acrescenta. O que depende de emendar dois resultados recursivos fica além: a passagem para a forma linear só existe para classes restritas de consultas [@shaikhha2026, p. 1].

Immerman provou ainda que uma única aplicação do ponto fixo é suficiente para tudo o que várias aplicações intercaladas expressam [@immerman1986, p. 1-2 do PDF]. Há uma versão modesta disso ao alcance de quem escreve SQL. A maioria dos bancos recusa duas etapas que se mencionam mutuamente [@shaikhha2026, p. 1], e a saída é fundi-las em uma, com uma coluna que diz de qual das duas é a linha.

::: exemplo Duas recursões mútuas em uma só
Queremos os pontos a que se chega de A em número par de passos e os de número ímpar. "Par" depende de "ímpar", e vice-versa.
```sql rodar
CREATE TABLE ligacoes AS SELECT * FROM
  (VALUES ('A', 'B'), ('B', 'C'), ('C', 'A'), ('C', 'D'))
    AS t(de, para);

WITH RECURSIVE chega(tipo, ponto) AS (
    SELECT 'par', 'A'
    UNION
    SELECT CASE c.tipo WHEN 'par' THEN 'ímpar' ELSE 'par' END,
           l.para
    FROM chega AS c JOIN ligacoes AS l ON l.de = c.ponto
)
SELECT tipo, string_agg(ponto, ' ' ORDER BY ponto) AS pontos
FROM chega GROUP BY tipo ORDER BY tipo;
```
A volta A-B-C-A tem três passos, então quem dá uma volta troca de paridade, e todo ponto aparece nas duas listas. Há dois tipos e quatro pontos, logo no máximo oito linhas: o laço para.
:::

## A memória curta está certa só para passos lineares
O passo recursivo lê apenas as linhas da volta anterior. Por que isso não perde nada?

::: teorema A mesa de trabalho é suficiente para passos lineares
Seja $P$ o passo recursivo, visto como função de conjuntos, com $P(A \cup B) = P(A) \cup P(B)$. Seja $N_0 = q$ e $N_{i+1} = q \cup P(N_i)$ o cálculo que relê **tudo** a cada volta. Seja $U_0 = \Delta_0 = q$, com $\Delta_{i+1} = P(\Delta_i) \setminus U_i$ e $U_{i+1} = U_i \cup \Delta_{i+1}$, o cálculo que lê só a mesa. Então $U_i = N_i$ para todo $i$.
:::
::: demonstracao
Por indução, com a hipótese $U_i = N_i$ e $U_{i-1} = N_{i-1}$. Como $U_i = U_{i-1} \cup \Delta_i$, a propriedade de $P$ dá $P(N_i) = P(N_{i-1}) \cup P(\Delta_i)$. Então $N_{i+1} = q \cup P(N_{i-1}) \cup P(\Delta_i) = N_i \cup P(\Delta_i)$. Do outro lado, $U_{i+1} = U_i \cup (P(\Delta_i) \setminus U_i) = U_i \cup P(\Delta_i)$, que é a mesma coisa. Para $i = 0$, $N_1 = q \cup P(q)$ e $U_1 = q \cup P(q)$.
:::

A propriedade usada vale quando a etapa aparece **uma vez** no passo, em uma junção com tabelas comuns. Se ela aparece duas vezes, $P(A \cup B)$ inclui pares com um lado em $A$ e outro em $B$, que não estão em $P(A)$ nem em $P(B)$. Esses pares são o que se perde.

::: experimento Onze caminhos onde há quinze
Cinco ligações em fila: A-B-C-D-E-F. São quinze pares "de onde, até onde". A segunda consulta tenta ser esperta e emenda caminhos já achados entre si, para chegar em menos voltas.
```sql rodar
CREATE TABLE ligacoes AS SELECT * FROM (VALUES ('A', 'B'),
  ('B', 'C'), ('C', 'D'), ('D', 'E'), ('E', 'F')) AS t(de, para);

WITH RECURSIVE c(de, para) AS (
    SELECT * FROM ligacoes
    UNION
    SELECT c.de, l.para FROM c JOIN ligacoes AS l ON l.de = c.para
)
SELECT count(*) AS um_por_vez FROM c;

WITH RECURSIVE c(de, para) AS (
    SELECT * FROM ligacoes
    UNION
    SELECT x.de, y.para FROM c AS x JOIN c AS y ON y.de = x.para
)
SELECT count(*) AS emendando FROM c;

WITH RECURSIVE c(de, para) AS (
    SELECT * FROM ligacoes
    UNION
    SELECT x.de, y.para FROM c AS x
    JOIN recurring.c AS y ON y.de = x.para
)
SELECT count(*) AS com_memoria FROM c;
```
:::

```svg alt="Tabela triangular dos quinze pares da fila de A a F, com a distância de cada um. Os de distância 1, 2 e 4 foram achados; os de distância 3 e 5 se perderam" legenda="Cada casa é um par, e o número é a distância. Só as potências de 2 aparecem, porque cada volta emenda apenas o que a volta anterior acabou de achar."
<svg viewBox="0 0 400 308" font-family="system-ui"><rect width="400" height="308" fill="#0f1419"/><text x="200" y="22" fill="#a9b7c6" font-size="15" text-anchor="middle">até onde</text><text x="14" y="166" fill="#a9b7c6" font-size="15" text-anchor="start">de</text><text x="129" y="50" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">B</text><text x="171" y="50" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">C</text><text x="213" y="50" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">D</text><text x="255" y="50" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">E</text><text x="297" y="50" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">F</text><text x="92" y="87" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">A</text><rect x="110" y="62" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="129" y="87" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">1</text><rect x="152" y="62" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="171" y="87" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">2</text><rect x="194" y="62" width="38" height="38" rx="6" fill="#3a1d22" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="213" y="87" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">3</text><rect x="236" y="62" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="255" y="87" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">4</text><rect x="278" y="62" width="38" height="38" rx="6" fill="#3a1d22" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="297" y="87" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">5</text><text x="92" y="129" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">B</text><rect x="152" y="104" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="171" y="129" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">1</text><rect x="194" y="104" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="213" y="129" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">2</text><rect x="236" y="104" width="38" height="38" rx="6" fill="#3a1d22" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="255" y="129" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">3</text><rect x="278" y="104" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="297" y="129" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">4</text><text x="92" y="171" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">C</text><rect x="194" y="146" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="213" y="171" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">1</text><rect x="236" y="146" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="255" y="171" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">2</text><rect x="278" y="146" width="38" height="38" rx="6" fill="#3a1d22" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="297" y="171" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">3</text><text x="92" y="213" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">D</text><rect x="236" y="188" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="255" y="213" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">1</text><rect x="278" y="188" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="297" y="213" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">2</text><text x="92" y="255" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">E</text><rect x="278" y="230" width="38" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="297" y="255" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">1</text><text x="70" y="296" fill="#34d399" font-size="15" text-anchor="start">cheio: achado</text><text x="220" y="296" fill="#fb8b8b" font-size="15" text-anchor="start">tracejado: perdido</text></svg>
```

Nenhuma mensagem. A primeira volta emenda ligações de tamanho 1 e acha as de tamanho 2. A segunda só enxerga as de tamanho 2 e acha as de 4. As de tamanho 3 exigiriam emendar uma de 1 com uma de 2, e as de 1 já saíram da mesa. A terceira consulta usa `recurring.c`, uma extensão do DuckDB que dá acesso a tudo o que já foi achado, e recupera os quinze.

O defeito não é particular de um produto. Shaikhha, Herlihy e Ngo relatam que DuckDB, Hyper, MonetDB e ClickHouse aceitam essa consulta e devolvem um resultado incompleto em silêncio, enquanto o PostgreSQL a recusa [@shaikhha2026, p. 4]. O padrão SQL só admite a forma linear [@shaikhha2026, p. 1]. Em um levantamento de sete bancos, Herlihy e colegas distinguem recursos *suportados* de recursos apenas *aceitos pela sintaxe*, e a recursão não linear do DuckDB está na segunda coluna [@herlihy2025, p. 5:4]. A regra prática: no passo recursivo, mencione a etapa uma vez só.

## Um filtro pode entrar na recursão se a coluna não muda
Em uma hierarquia, quase sempre se quer a equipe de *uma* pessoa. Há dois modos de escrever: calcular as equipes de todas e filtrar no fim, ou começar pela pessoa. Os resultados são iguais; o trabalho, não.

::: teorema Empurrar o filtro para o início
Suponha que o passo recursivo copie a coluna $c$ sem alterá-la e que o que ele faz com uma linha dependa só dessa linha. Então filtrar o resultado final por uma condição sobre $c$ dá o mesmo que filtrar a consulta inicial.
:::
::: demonstracao
Cada linha do resultado descende de uma linha inicial por uma cadeia de passos. Como $c$ é copiada em cada passo, a linha final tem o mesmo $c$ da inicial, e a condição vale em uma se e somente se vale na outra. Filtrar no fim conserva exatamente as cadeias que começam em linhas aprovadas, e são essas as produzidas quando se filtra no início. As demais linhas não interferem, porque cada passo olha uma linha por vez.
:::

```sql rodar
CREATE TABLE pessoas AS
SELECT i AS id, CASE WHEN i > 0 THEN (i - 1) // 3 END AS chefe
FROM range(1093) AS t(i);

WITH RECURSIVE equipe(topo, id) AS (
    SELECT id, id FROM pessoas
    UNION ALL
    SELECT e.topo, p.id FROM equipe AS e
    JOIN pessoas AS p ON p.chefe = e.id
)
SELECT count(*) AS linhas_criadas,
       count(*) FILTER (topo = 4) AS da_pessoa_4 FROM equipe;

WITH RECURSIVE equipe(topo, id) AS (
    SELECT id, id FROM pessoas WHERE id = 4
    UNION ALL
    SELECT e.topo, p.id FROM equipe AS e
    JOIN pessoas AS p ON p.chefe = e.id
)
SELECT count(*) AS linhas_criadas FROM equipe;
```

A primeira cria 7.108 linhas para aproveitar 121. A segunda cria as 121. Burzańska, em uma tese na Universidade de Varsóvia, transformou essa troca em regras automáticas e deu à coluna copiada o nome de invariante da árvore. Nos testes dela, com três bancos, as consultas reescritas foram cerca de dez vezes mais rápidas quando a profundidade passava de três [@burzanska2011, p. 76-82]. São tabelas pequenas e máquinas de 2010; o fator depende de quanto o filtro corta.

Não conte com o banco para fazer isso sozinho. Escreva o filtro na consulta inicial.

## Quando a coluna muda, calcule antes quem interessa
O teorema anterior pede que o passo copie a coluna do filtro. Muitas recursões úteis não copiam nenhuma. Pergunte quem está no mesmo nível hierárquico que a pessoa 400. A definição natural é: a chefia geral está no nível de si mesma, e duas pessoas estão no mesmo nível se seus chefes estão. O passo troca as duas colunas, e o filtro `x = 400` não pode entrar no início, onde só existe a pessoa 0.

A saída, dos anos 1980, tem nome de truque: **conjuntos mágicos**. Bancilhon, Maier, Sagiv e Ullman propuseram reescrever as regras para que o cálculo de baixo para cima produza menos fatos irrelevantes [@bancilhon1985]. A ideia cabe em uma frase: antes de calcular a resposta, calcule *sobre quem* a resposta vai ser perguntada. Para saber o nível de 400, será preciso saber o do chefe de 400, o do chefe do chefe, e de mais ninguém. Esse conjunto também é uma recursão, e pequena.

::: experimento A mesma resposta com quinhentas vezes menos linhas
São 1.093 pessoas em sete níveis, três subordinados por chefe. `interessa` é o conjunto mágico. A única mudança em `nivel` é uma junção com ele.
```sql rodar
CREATE TABLE pessoas AS
SELECT i AS id, CASE WHEN i > 0 THEN (i - 1) // 3 END AS chefe
FROM range(1093) AS t(i);

WITH RECURSIVE nivel(x, y) AS (
    SELECT 0, 0
    UNION ALL
    SELECT p.id, q.id FROM nivel AS n
    JOIN pessoas AS p ON p.chefe = n.x
    JOIN pessoas AS q ON q.chefe = n.y
)
SELECT count(*) AS linhas_criadas,
       count(*) FILTER (x = 400) AS colegas_de_400 FROM nivel;

WITH RECURSIVE interessa(x) AS (
    SELECT 400
    UNION
    SELECT p.chefe FROM interessa AS i
    JOIN pessoas AS p ON p.id = i.x WHERE p.chefe IS NOT NULL
),
nivel(x, y) AS (
    SELECT 0, 0
    UNION ALL
    SELECT p.id, q.id FROM nivel AS n
    JOIN pessoas AS p ON p.chefe = n.x
    JOIN interessa AS i ON i.x = p.id
    JOIN pessoas AS q ON q.chefe = n.y
)
SELECT (SELECT count(*) FROM interessa) AS interessam,
       count(*) AS linhas_criadas,
       count(*) FILTER (x = 400) AS colegas_de_400 FROM nivel;
```
:::

A primeira cria 597.871 pares para aproveitar 729. A segunda acha as 7 pessoas que interessam e cria 1.093 pares. Verificamos no plano que o DuckDB 2.0.1 não faz essa troca sozinho: com `WHERE x = 400` no fim, a recursão ainda produziu as 597.871 linhas, e o filtro veio depois.

A receita geral usa a linguagem de regras do Datalog. Uma regra $H \leftarrow B_1, \dots, B_n$ se lê "vale $H$ se valem $B_1$ até $B_n$". Para cada fato $A$, escreva $m(A)$ para "alguém perguntou por $A$", guardando só as colunas conhecidas na hora da pergunta.

::: definicao Transformação mágica
Dado um programa $P$ e uma pergunta $Q$, o programa mágico tem: (1) para cada regra de $P$, a regra $H \leftarrow m(H), B_1, \dots, B_n$; (2) para cada $B_i$, a regra $m(B_i) \leftarrow m(H), B_1, \dots, B_{i-1}$; (3) o fato $m(Q)$. É a forma simples usada por Drabent [@drabent2010, p. 3].
:::

A regra 2 diz: se perguntaram por $H$, e os primeiros $i - 1$ passos deram certo, vai-se perguntar por $B_i$. No exemplo, $m$ é a tabela `interessa`.

::: teorema A transformação não muda a resposta
Um fato $A$ que responde a $Q$ é deduzido pelo programa mágico se e somente se é deduzido por $P$.
:::
::: demonstracao
**Nada a mais.** Em uma dedução do programa mágico, apague os fatos $m(\cdot)$. As regras do tipo 1 viram regras de $P$. Sobra uma dedução em $P$.

**Nada a menos.** Mostramos algo mais forte: se $P$ deduz $A$ e o programa mágico deduz $m(A)$, então ele deduz $A$. Por indução no tamanho da dedução de $A$ em $P$. A última regra usada foi $A \leftarrow B_1, \dots, B_n$, e cada $B_i$ tem uma dedução menor. De $m(A)$ e da regra 2 sai $m(B_1)$; pela hipótese de indução, sai $B_1$. De $m(A)$ e $B_1$ sai $m(B_2)$, e daí $B_2$. Seguindo assim, saem todos os $B_i$, e a regra 1 dá $A$. Para a pergunta, $m(Q)$ é dado pela regra 3. A prova é desta aula; Drabent dá outra, também curta, que descreve o programa mágico como o registro das perguntas feitas por uma execução de cima para baixo [@drabent2010, p. 3-4].
:::

A observação de Drabent é a melhor forma de lembrar a técnica. Uma execução que começa pela pergunta só visita o que interessa, e refaz trabalho. Uma que começa pelos dados não refaz, e visita tudo. O conjunto mágico leva para a segunda a lista de visitas da primeira.

O ganho não é garantido. Calcular o conjunto e juntá-lo a cada volta tem custo, e, se quase todos interessam, só sobra o custo. O texto de referência de Green e colegas avisa que uma escolha ruim de quais informações passar adiante, e em que ordem, pode deixar a consulta mais lenta do que a original [@green2013, p. 144-145]. Wassell mediu os dois lados em uma dissertação na Cidade do Cabo: a mesma reescrita baixou de 1.025 para 206 segundos em dados com forma de árvore e só de 300 para 237 em dados com forma de cilindro [@wassell1990, p. 112]. São tempos de 1990. O que permanece é a dependência da forma dos dados.

A técnica saiu do Datalog para o SQL em 1990. Mumick, Pirahesh e Ramakrishnan a estenderam a programas com linhas repetidas e agregação, que o Datalog clássico não tem [@mumick1990, p. 264-265], e um artigo irmão, do mesmo ano, relata, por experimentos, que ela é muitas vezes melhor do que as técnicas usuais mesmo em consultas *sem* recursão [@mumick1990b]. A versão sem recursão você já conhece: juntar com uma lista de chaves relevantes antes de agrupar uma tabela grande. Quando escreve uma CTE `clientes_do_mes` e a usa para restringir as seguintes, você está fazendo um conjunto mágico à mão.

Burzańska compara as duas ideias desta parte. A dela filtra na primeira volta e aceita qualquer condição; a mágica cria tabelas e junções a mais e filtra em todas as voltas; e podem ser usadas juntas [@burzanska2011, p. 86]. Em resumo: se a coluna do filtro é copiada, filtre no início. Se muda, calcule quem interessa.

## A recursão ainda está sendo redesenhada
Quem escreve algoritmos de grafo em SQL esbarra em dois incômodos: o resultado só cresce, e o passo esquece tudo o que não está na mesa. Hirn e Grust propõem variantes em que o resultado funciona como um dicionário, com linhas substituídas pela chave. Para achar as partes conectadas de seis grafos reais, a variante com chave guardou uma linha por ponto, onde a versão padrão chegava a mais de cem milhões, e o tempo caiu de nove a 278 vezes [@hirn2023, p. 3-4]. Müller, em uma dissertação do mesmo grupo, acrescenta ao PostgreSQL várias mesas de trabalho, pilhas e tabelas de espalhamento, para evitar as cópias de linhas que a memória curta obriga a fazer [@muller2023, p. v]. Parte dessas ideias chegou ao DuckDB, com `USING KEY` e o acesso `recurring` do experimento.

# quebre
## Defeitos que passam sem mensagem
O erro da aula, usar a etapa no comando seguinte, tem a virtude de falhar em voz alta. Estes não falham.

| Defeito | O que se vê | Como prevenir |
|---|---|---|
| Etapa com o nome de uma tabela | contagens menores, sem explicação | prefixo ou nome que descreva o conteúdo |
| Recursão que menciona a etapa duas vezes | resultado incompleto | uma menção por passo; conferir com um caso pequeno |
| `UNION ALL` em dados com ciclo | consulta que não termina | `UNION`, ou guardar o caminho percorrido |
| `UNION ALL` em dados com dois caminhos | totais repetidos | saber se uma linha é um lugar ou um caminho |
| Função volátil em etapa usada duas vezes | números que não batem entre si | guardar em uma tabela temporária |
| Ler a tabela que outra etapa alterou | valor antigo ou novo, conforme o banco | ler só o que o `RETURNING` devolve |
| `SELECT *` em todas as etapas | colunas que aparecem ou somem quando a origem muda | listar as colunas na primeira etapa |
| Etapa que muda o grão sem dizer | total multiplicado adiante | comentar "uma linha por" em cada etapa |

O último liga esta aula à anterior. Cada etapa é uma tabela, e cada tabela tem um grão. Uma consulta de seis etapas tem seis chances de trocar o que a linha representa. O hábito que mais ajuda custa uma linha por etapa:

```sql rodar
CREATE TABLE viagens AS SELECT * FROM
  (VALUES (1, 'Azul', 30), (2, 'Azul', 20), (3, 'Verde', 40))
    AS t(id, linha, passageiros);
CREATE TABLE avisos AS SELECT * FROM
  (VALUES (1, 'atraso'), (1, 'lotação'), (3, 'atraso'))
    AS t(viagem_id, tipo);

WITH
-- uma linha por viagem
com_avisos AS (
    SELECT v.id, v.linha, v.passageiros,
           count(a.tipo) AS avisos
    FROM viagens AS v
    LEFT JOIN avisos AS a ON a.viagem_id = v.id
    GROUP BY v.id, v.linha, v.passageiros
),
-- uma linha por linha de ônibus
por_linha AS (
    SELECT linha, sum(passageiros) AS passageiros,
           sum(avisos) AS avisos
    FROM com_avisos GROUP BY linha
)
SELECT * FROM por_linha ORDER BY linha;
```

O comentário é verificável: `SELECT count(*), count(DISTINCT id) FROM com_avisos` tem de dar dois números iguais. Um teste que nasce de um comentário vale mais do que os dois separados.

## O nome da etapa conta o que a consulta fazia calada
Dividir em etapas obriga a dar nome a cada uma. Às vezes o nome mostra uma regra que ninguém tinha dito em voz alta. A fundação de bolsas de música, as pessoas e os números desta cena são fictícios.

Otília recebeu uma consulta de 140 linhas, toda aninhada, que gera a lista de candidatos para a banca. Pediram que ela deixasse aquilo legível. Este é o miolo do que ela escreveu, com oito inscrições no lugar de 1.180:

```sql rodar
CREATE TABLE inscricoes AS SELECT * FROM (VALUES
  (1, 'violino', true), (2, 'canto', true), (3, 'flauta', false),
  (4, 'viola', true), (5, 'canto', false), (6, 'trompa', true),
  (7, 'harpa', false), (8, 'canto', true))
  AS t(id, instrumento, tem_comprovante);

WITH
-- uma linha por inscrição que chegou no prazo
no_prazo AS (SELECT * FROM inscricoes),
-- uma linha por inscrição sem comprovante de renda
sem_comprovante AS (
    SELECT * FROM no_prazo WHERE NOT tem_comprovante
),
-- uma linha por inscrição que vai à banca
para_banca AS (
    SELECT * FROM no_prazo WHERE tem_comprovante
)
SELECT (SELECT count(*) FROM no_prazo) AS no_prazo,
       (SELECT count(*) FROM sem_comprovante) AS sem_comprovante,
       (SELECT count(*) FROM para_banca) AS para_banca;
```

Na base real, a etapa do meio tinha 212 pessoas. O edital não diz que falta de comprovante elimina. Diz que o documento "poderá ser solicitado". Ninguém tinha pedido nada às 212.

Otília tinha dado à etapa o primeiro nome que veio: `invalidas`. Leu de novo e parou. A palavra era um julgamento, e era ela quem o estava fazendo.

### Três pessoas, uma condição
Valdir coordena o edital. A regra é dele, de 2023: "não dá para ligar para duzentas pessoas com duas na secretaria, tira quem veio incompleto". Era uma solução para um ano difícil, e ninguém a revogou. Kauê escreveu a consulta original e pôs a condição na linha 97, sem comentário, porque a ordem veio em uma conversa. Marta preside a banca e assina a ata dizendo que avaliou "todos os inscritos no prazo". Ela não sabia.

Quando Otília mostrou a tabela, Valdir pediu: "não dá para juntar essa etapa com a de cima? A consulta fica mais curta". Ficaria. O resultado seria o mesmo, como prova a igualdade das etapas. Ele não estava tramando nada. Tinha medo de que, com nome e número, a regra parecesse uma escolha dele contra as pessoas, quando para ele tinha sido falta de gente.

| Nome da etapa | O que faz com quem lê |
|---|---|
| `invalidas` | dá por decidido que a inscrição não vale |
| `filtro_2` | esconde que há uma decisão |
| `sem_comprovante` | diz o fato, e deixa a decisão para quem deve tomá-la |
| `removidas_por_ordem_de_valdir` | transforma uma consulta em acusação |

Otília ficou com `sem_comprovante` e não juntou as etapas. Explicou a Valdir: "Se eu juntar, daqui a um ano outra pessoa acha a condição e pensa que foi escondida. Com o nome, dá para ver que faltou braço". E combinaram levar a Marta a contagem, com duas saídas.

A primeira era pedir o documento às 212, com dez dias de prazo. O resultado sairia depois da data anunciada, e os 968 completos esperariam por algo que não fizeram. A segunda era manter o calendário, publicar a regra e o número, e abrir prazo de recurso. Marta escolheu a primeira. Vieram 131 comprovantes. A aula inaugural mudou de data, dois professores não puderam ir, e a secretaria trabalhou no sábado. O defeito era velho, e quem pagou por ele foi a edição que o achou.

### Quem escolhe o nome escolhe um ponto de vista
Dror Feitelson e colegas pediram a 334 pessoas que dessem nomes a variáveis e funções nas mesmas situações. A chance de duas escolherem o mesmo nome teve mediana de 6,9%. Mas, dado um nome, a maioria costumava entender o que ele queria dizer [@feitelson2022]. Outra equipe com um autor em comum refez partes do estudo e chegou ao mesmo quadro. Ela separa os conceitos do nome em três: os que todos incluem, os que mostram visões diferentes e os opcionais [@alpern2024, p. 1].

Junte as duas metades. O nome não é forçado pela situação, então alguém o escolheu. E quem lê aceita o que ele diz sem estranhar. É por isso que `invalidas` passaria pela revisão. Os experimentos tratam de código, e não de editais. O peso político da escolha é leitura desta aula. Também é dela o limite: um nome honesto mostrou a regra, e quem a mudou foi Marta, que tinha autoridade para isso.

::: exercicio Batize a etapa
Uma consulta de uma cooperativa de crédito tira da campanha de empréstimo quem mora em três bairros. O comentário diz "alto risco". Você está dividindo a consulta em etapas. Dê nome à etapa e escreva, em até cinco frases, o que você pergunta e a quem.
:::
::: solucao
Nome: `fora_por_bairro`. Ele diz o critério que a consulta usa. `alto_risco` repete uma conclusão que a consulta não demonstra.

Uma versão: "Patrícia, ao organizar a consulta da campanha, vi que ela tira 1.900 pessoas pelo bairro onde moram. O comentário diz 'alto risco', e não achei de onde vem. Quem definiu a regra, e com que dado? Enquanto isso, deixo a etapa separada e com a contagem à vista, sem mudar o resultado. Como bairro pode estar no lugar de renda ou de cor, quero ouvir também a área de conformidade antes da próxima campanha."

**Correção, de 0 a 5.** O nome descreve o critério, sem julgar nem esconder (1). Traz o número de pessoas atingidas (1). Pergunta a origem da regra sem supor má intenção (1). Não muda o resultado por conta própria, nem deixa tudo como estava em silêncio (1). Leva o risco de discriminação ao canal certo (1).
:::

**Um degrau acima.** Uma principal pede que toda etapa que tira gente mostre a contagem no resultado, e que o comentário diga quem decidiu e quando a regra vence. Uma diretora ouve outra coisa: "não dá para ligar para duzentas pessoas" era um pedido de verba, feito em 2023 e respondido por um `WHERE`. Ela procura quantos outros pedidos assim estão sendo atendidos em silêncio por uma consulta.

## Quando a divisão em etapas atrapalha
Dividir demais também é defeito, e tem sinais.

**Etapas que só repassam.** Uma etapa que faz `SELECT * FROM anterior WHERE ...` e nada mais obriga a pessoa a abrir outro nome para achar um filtro. Una as duas, a não ser que o nome explique uma regra do negócio: `viagens_validas` merece existir, `passo2` não.

**Etapas usadas por outras consultas.** Se três relatórios copiam o mesmo `WITH`, a regra tem três donos. Passe-a para uma view ou para um modelo, como na aula [aula:dbt], e deixe o `WITH` para o que é só daquela consulta.

**Etapas demais para testar.** Uma CTE não pode ser testada de fora. Quando a consulta passa de uma tela, o custo aparece no conserto, e não na leitura. Shute e colegas, que propõem uma outra sintaxe para o SQL, apontam dois limites que valem mesmo para quem não vai adotá-la: cada etapa repete o esqueleto `WITH ... AS (SELECT * FROM ...)`, e dentro de cada uma o fluxo continua de dentro para fora, começando pelo `FROM` [@shute2024, p. 2 do PDF].

**A falsa segurança da sintaxe.** Em consultas geradas por modelos de linguagem, dividir em etapas testáveis ajuda. Pham e colegas fazem o modelo escrever CTEs, executar cada uma e corrigir com base no erro. Sem a execução das CTEs e da consulta final, a exatidão caiu de 70,4% para 57,8%; sem a execução da consulta final apenas, caiu para 64,0% [@pham2026, p. 11 do PDF]. A diferença entre os dois cortes, cerca de seis pontos, sugere que *testar as etapas* tem valor próprio. Uma etapa que roda, porém, não é uma etapa certa: todas as do quadro acima rodam.

::: limite O que estes resultados não cobrem
As medidas de desempenho vêm de um teste sintético, em 2015, e de um fabricante em 2022. Os estudos com pessoas usaram estudantes, em sessões curtas, com consultas que elas não teriam de manter depois. As contagens de linhas desta aula são do DuckDB 2.0.1, com tabelas pequenas, e outra versão pode decidir de outro modo. As igualdades provadas em "Linha a linha" não dependem de nada disso, desde que as hipóteses valham.
:::

# agora
## Exercícios do básico ao de qualificação
::: exercicio Dar nomes a uma consulta aninhada
Reescreva com CTEs, sem mudar o resultado. Escolha nomes que digam o que é uma linha de cada etapa.
```sql
SELECT linha FROM (
  SELECT linha, sum(passageiros) AS s FROM (
    SELECT * FROM viagens WHERE passageiros > 10) AS x
  GROUP BY linha) AS y
WHERE s > (SELECT avg(passageiros) FROM viagens);
```
:::
::: solucao
```sql rodar
CREATE TABLE viagens AS SELECT * FROM
  (VALUES ('Azul', 30), ('Azul', 20), ('Verde', 40),
    ('Verde', 45), ('Rosa', 10), ('Rosa', 15))
    AS t(linha, passageiros);

WITH viagens_cheias AS (
    SELECT linha, passageiros FROM viagens WHERE passageiros > 10
),
total_por_linha AS (
    SELECT linha, sum(passageiros) AS total
    FROM viagens_cheias GROUP BY linha
),
media_geral AS (
    SELECT avg(passageiros) AS media FROM viagens
)
SELECT t.linha FROM total_por_linha AS t
CROSS JOIN media_geral AS m
WHERE t.total > m.media ORDER BY t.linha;
```
Escrever a consulta em ordem revela uma dúvida que os parênteses escondiam: a média usa **todas** as viagens, e o total usa só as cheias. É de propósito? A consulta original não responde. Com a etapa `media_geral` à vista, alguém vai perguntar.
:::

::: exercicio Prever as voltas
Em uma fila de $n$ pontos ligados em sequência, sem ciclo, quantas voltas produzem linhas quando se calculam todos os pares "de onde, até onde" pela forma linear, começando pelas ligações? Quantas linhas tem o resultado? Confira com o experimento de A a F.
:::
::: solucao
Há $n - 1$ ligações, que são os pares de distância 1. A volta $i$ acha os de distância $i + 1$. A maior distância é $n - 1$, então são $n - 2$ voltas produtivas, mais uma vazia que encerra. Os pares são todos os $(a, b)$ com $a$ antes de $b$: $n(n-1)/2$. Com $n = 6$, são 4 voltas e 15 pares, como no experimento.
:::

::: exercicio Calcular o ponto de equilíbrio
Uma etapa custa 40 para calcular, 60 para gravar e 20 para ler. A partir de quantos usos compensa guardar? E se um dos usos tiver um filtro que reduza a cópia dele a um custo de 2?
:::
::: solucao
$n > (40 + 60)/(40 - 20) = 5$. Com cinco usos há empate, em 200. A partir de seis, guardar vence.

Com o uso filtrado, embutir custa $40(n - 1) + 2$ e guardar custa $100 + 20n$. A desigualdade $100 + 20n < 40n - 38$ dá $n > 6{,}9$: são necessários sete usos. Um único filtro bom adiou a decisão em um uso. Se o filtro também puder entrar na etapa guardada, a conta muda de novo, mas só quando *todos* os usos têm filtro: o "ou" de um filtro com "tudo" é tudo.
:::

::: exercicio Um grafo com ciclo e uma coluna de distância
A consulta deveria dar a menor distância de A a cada ponto. Diga por que `UNION` não a salva, e conserte de um modo que termine em qualquer grafo.
```sql
WITH RECURSIVE d(ponto, passos) AS (
  SELECT 'A', 0
  UNION
  SELECT l.para, d.passos + 1
  FROM d JOIN ligacoes AS l ON l.de = d.ponto)
SELECT ponto, min(passos) FROM d GROUP BY ponto;
```
:::
::: solucao
As linhas `('A', 0)`, `('A', 3)` e `('A', 6)` são diferentes, então `UNION` guarda todas. A coluna `passos` cria valores sem fim, e a hipótese do teorema de parada falha.

Um limite resolve, desde que se saiba qual. Em um grafo com $n$ pontos, um caminho mais curto nunca repete ponto, então tem no máximo $n - 1$ passos.
```sql rodar
CREATE TABLE ligacoes AS SELECT * FROM
  (VALUES ('A', 'B'), ('B', 'C'), ('C', 'A'), ('C', 'D'))
    AS t(de, para);

WITH RECURSIVE pontos AS (
    SELECT de AS ponto FROM ligacoes
    UNION SELECT para FROM ligacoes
),
d(ponto, passos) AS (
    SELECT 'A', 0
    UNION
    SELECT l.para, d.passos + 1
    FROM d JOIN ligacoes AS l ON l.de = d.ponto
    WHERE d.passos < (SELECT count(*) - 1 FROM pontos)
)
SELECT ponto, min(passos) AS distancia
FROM d GROUP BY ponto ORDER BY ponto;
```
O `UNION` agora cumpre um papel: com `passos` limitado a $n$ valores, há no máximo $n^2$ linhas. Com `UNION ALL`, o número de linhas seria o de caminhos, que pode crescer de modo exponencial com $n$. Guardar o caminho em uma lista e recusar pontos repetidos também termina, mas percorre todos os caminhos simples, que podem ser muitos.
:::

::: exercicio O filtro que não pode entrar
Na consulta da equipe, a pessoa acrescenta a coluna `nivel`, que começa em 0 e soma 1 a cada passo, e quer só as linhas com `nivel = 2`. Ela põe `WHERE nivel = 2` na consulta inicial. O que acontece? Qual hipótese falhou? E a condição `nivel <= 2`, onde pode entrar?
:::
::: solucao
A consulta inicial só tem linhas de nível 0. O filtro elimina todas, a mesa começa vazia, e o resultado é vazio. A hipótese que falhou é a de que a coluna seja copiada sem alteração: `nivel` muda a cada passo, e o valor inicial não informa o final.

`nivel <= 2` também não é invariante, mas tem outra propriedade: como o nível só cresce, uma linha que passou de 2 só gera linhas acima de 2. Então o filtro pode entrar no **passo recursivo**, na forma `WHERE e.nivel < 2`, e podar a repetição. Em geral, uma condição pode podar o passo quando, uma vez falsa, permanece falsa em toda a descendência. A igualdade `nivel = 2` pode ser dividida nas duas: poda com `< 2` no passo e filtro com `= 2` no fim.
:::

::: exercicio Escrever um conjunto mágico
A etapa abaixo calcula todos os pares "origem, destino", acrescentando ligações pela **esquerda**. Só interessam os destinos a partir de A. Mostre que o filtro não pode ir para a consulta inicial, ache o conjunto mágico e reescreva.
```sql
WITH RECURSIVE c(de, para) AS (
  SELECT de, para FROM ligacoes
  UNION
  SELECT l.de, c.para FROM ligacoes AS l JOIN c ON c.de = l.para)
SELECT para FROM c WHERE de = 'A';
```
:::
::: solucao
O passo troca `de` por `l.de`. Filtrar a consulta inicial por `de = 'A'` deixaria só as ligações que saem de A, e os caminhos longos nascem de ligações que saem de outros pontos.

Para responder por A, o passo pergunta pelos vizinhos de A, depois pelos vizinhos deles. O conjunto mágico é o dos pontos alcançáveis a partir de A.
```sql rodar
CREATE TABLE ligacoes AS SELECT * FROM (VALUES ('A', 'B'),
  ('B', 'C'), ('X', 'Y'), ('Y', 'Z'), ('Z', 'W')) AS t(de, para);

WITH RECURSIVE interessa(ponto) AS (
    SELECT 'A'
    UNION
    SELECT l.para FROM interessa AS i
    JOIN ligacoes AS l ON l.de = i.ponto
),
c(de, para) AS (
    SELECT l.de, l.para FROM ligacoes AS l
    JOIN interessa AS i ON i.ponto = l.de
    UNION
    SELECT l.de, c.para FROM ligacoes AS l
    JOIN interessa AS i ON i.ponto = l.de
    JOIN c ON c.de = l.para
)
SELECT string_agg(para, ' ' ORDER BY para) FILTER (de = 'A')
         AS destinos, count(*) AS linhas_criadas FROM c;
```
Os pares do trecho X-Y-Z-W, que são seis, não foram calculados. E há uma ironia proveitosa: o próprio conjunto mágico, sem o A, já é a resposta. Escrita pela direita, a recursão copia a coluna `de`, o filtro entra no início e a mágica é desnecessária. Antes de aplicar a técnica, veja se a recursão pode ser escrita na outra direção. A de mesmo nível não pode, porque cresce dos dois lados.
:::

::: exercicio Nível de qualificação: quando a memória curta perde
Considere o passo não linear $P(X) = X \circ X$, que emenda pares: $(a, c)$ está em $X \circ X$ se há $b$ com $(a, b)$ e $(b, c)$ em $X$. Os dados iniciais são as ligações de uma fila de $n$ pontos. A execução lê só a mesa de trabalho. (a) Determine exatamente que distâncias aparecem no resultado. (b) Quantos pares se perdem com $n = 6$? (c) Escreva o passo correto usando a mesa $\Delta$ e o acumulado $U$, e prove que ele não perde nada.
:::
::: solucao
**(a)** Afirmação: a mesa da volta $i$ tem exatamente os pares de distância $2^i$. Para $i = 0$ são as ligações. Se a mesa tem os de distância $2^i$, emendar dois deles dá distância $2^{i+1}$, e todo par a essa distância se obtém passando pelo ponto do meio. Nenhum deles é repetido, porque a distância é nova. Logo o resultado tem as distâncias que são **potências de 2** e nenhuma outra.

**(b)** Em uma fila de 6 pontos há $6 - k$ pares à distância $k$. As distâncias 1, 2 e 4 dão $5 + 4 + 2 = 11$. Faltam as distâncias 3 e 5, com $3 + 1 = 4$ pares. O experimento confirma: 11 de 15.

**(c)** O passo correto é $P'(\Delta, U) = (\Delta \circ U) \cup (U \circ \Delta)$, em que $U$ já inclui $\Delta$. É preciso mostrar que todo par novo de $U_i \circ U_i$ está nele ou já foi achado. Escreva $U_i = U_{i-1} \cup \Delta_i$. Então
$$ U_i \circ U_i = (U_{i-1} \circ U_{i-1}) \cup (\Delta_i \circ U_i) \cup (U_i \circ \Delta_i) $$
porque um par formado por um elemento de cada parte cai em um dos dois últimos termos. O primeiro termo já foi calculado na volta anterior, logo está em $U_i$. Assim, $U_i \cup P'(\Delta_i, U_i) = U_i \cup (U_i \circ U_i)$: cada volta equivale a reler tudo, e a igualdade com o cálculo completo segue por indução, como no caso linear.

O experimento com `recurring.c` usou só $\Delta \circ U$ e acertou. Não foi sorte. Para este problema, um termo é suficiente em qualquer grafo: por indução, $U_i$ tem todos os pares de distância até $2^i$. Um par $(a, c)$ com distância $k$ entre $2^i + 1$ e $2^{i+1}$ passa por um ponto $b$ à distância exata $2^i$ de $a$, em um caminho mais curto. O par $(a, b)$ foi achado na última volta, porque antes dela só havia distâncias menores, e está em $\Delta_i$. O par $(b, c)$ tem distância $k - 2^i \le 2^i$ e está em $U_i$. Para outros passos não lineares, a dispensa de um termo precisa de prova própria.
:::

## Um experimento que falta, e cabe em um semestre
A pergunta: *a mesma consulta é entendida mais depressa, ou com menos erro, escrita com CTEs ou com subconsultas aninhadas?*

1. **Material.** Oito consultas de duas a cinco etapas, cada uma em duas escritas com o **mesmo resultado** e os **mesmos nomes**. Este ponto decide o estudo: a subconsulta também aceita apelido, e comparar CTE com nome contra subconsulta sem nome mediria o nome.
2. **Tarefa.** A pessoa lê e responde o que sai para uma tabela pequena. Outra tarefa: achar um defeito plantado. Ler e consertar podem dar resultados diferentes.
3. **Desenho.** Cada participante vê as duas escritas, em consultas diferentes, com a ordem sorteada. Assim, a pessoa é comparada consigo mesma.
4. **Amostra.** Faça um piloto com dez pessoas para estimar a variação e só então calcule o tamanho. Registre a análise antes de colher os dados.
5. **Análise.** Tempo e acerto juntos. Uma escrita que faz responder depressa e errado não venceu.

Ameaças à validade: estudantes que aprenderam uma forma primeiro; consultas curtas, em que nada faz diferença; e a formatação, que precisa ser igual em cuidado nas duas. Um resultado nulo seria valioso. Muita regra de estilo se apoia nessa crença.

# lembrar
## O que é prova, o que é medida e o que é escolha
| Afirmação | Tipo | O que a derrubaria |
|---|---|---|
| Sem recursão, a CTE não aumenta o que se pode perguntar | prova | nada, pela definição por substituição |
| Sem nomes, o texto pode crescer como $2^n$ | prova, com exemplo | nada |
| Guardar e embutir dão a mesma resposta | prova, sob hipótese | função volátil, `LIMIT` sem desempate, etapa que altera dados |
| A mesa de trabalho não perde linhas | prova, para passo linear | mencionar a etapa duas vezes |
| Junções e uniões em número fixo não decidem se há caminho | prova | nada |
| O SQL sem recursão não decide se há caminho | prova, se os identificadores só se comparam por igualdade | com ordem, a questão equivale a separar classes de complexidade |
| Calcular antes quem interessa não muda a resposta | prova | nada; o ganho de tempo, sim, depende dos dados |
| Decidir caso a caso vence regras fixas | medida, em um teste padrão | outro volume, outro banco |
| Escrever em etapas é mais rápido | medida, com 24 estudantes e outra sintaxe | tarefa que não seja feita de passos |
| CTE é mais legível que subconsulta | crença comum | o experimento da parte "Agora" |

::: debate Consertar o SQL por dentro, por fora ou deixar como está?
**Por dentro.** Shute e colegas, no Google, acrescentam ao SQL um encadeamento com `|>`, em que cada operação recebe a tabela da anterior. A consulta passa a ser lida na ordem em que os dados fluem, e muitos `WITH` deixam de ser necessários. O argumento deles é de adoção: línguas novas não desalojaram o SQL, então é melhor estendê-lo [@shute2024, p. 1-2 do PDF].

**Por fora.** Neumann e Leis acham que o problema é a gramática irregular e propõem outra linguagem sobre os mesmos fundamentos, com funções que recebem tabelas. O argumento deles é de abstração: nomear não é suficiente se a etapa não aceita parâmetros [@neumann2024, p. 1 do PDF].

**Como está.** A favor do `WITH` há um fato de peso: ele já funciona em quase todo banco, e um quarto das consultas de relatório o usa [@szlang2025, p. 5128].

As três posições concordam em um ponto. O que ajuda é a consulta poder ser lida como uma sequência de tabelas com nome. Discordam sobre quanto isso vale em troca de uma migração. Nenhuma apresenta um experimento com pessoas que compare as três, e as duas primeiras vêm de quem propõe a mudança.
:::

## Perguntas em aberto e como atacá-las
::: aberto Reconhecer etapas quase iguais
Os otimizadores aproveitam trechos idênticos e ainda têm pouca capacidade de fundir trechos parecidos [@bruno2026, p. 623].

*Pergunta:* em consultas reais, quanto do trabalho repetido vem de etapas que diferem só por um filtro ou por uma coluna? *Método:* normalizar os planos de um registro de consultas, agrupar os semelhantes e estimar a economia de uma etapa comum. *Dado:* o registro da sua própria equipe, porque o maior levantamento recente não publicou as consultas, por privacidade [@szlang2025, p. 5127]. *Ameaça:* economia estimada não é economia medida. *O que mudaria a conclusão:* que a gravação da etapa comum custasse mais do que a repetição evitada.
:::

::: aberto Avisar quando a recursão está errada
Herlihy e colegas mostram que um verificador de tipos pode recusar, antes da execução, consultas recursivas que dariam erro, resultado errado ou laço sem fim. A garantia vale para quem escreve a consulta dentro da linguagem deles [@herlihy2025, p. 5:1-5:3].

*Pergunta:* as mesmas verificações podem ser feitas sobre SQL em texto, com que taxa de alarmes falsos? *Método:* um analisador que procure menção dupla da etapa, coluna que cresce e falta de `UNION`, aplicado a consultas publicadas em projetos abertos. *Dado:* repositórios com `WITH RECURSIVE`. *Ameaça:* consultas publicadas já foram corrigidas, e os defeitos aparecem menos do que na escrita. *O que mudaria a conclusão:* muitos casos em que a menção dupla é inofensiva.
:::

::: aberto Etapas escritas por máquina, lidas por pessoas
Sistemas que geram SQL já usam CTEs para se corrigir [@pham2026, p. 1 do PDF]. A avaliação deles olha o resultado final.

*Pergunta:* uma consulta gerada em etapas permite que uma pessoa ache o erro com mais frequência do que uma gerada de uma vez? *Método:* dar a analistas consultas geradas, metade com defeito, nas duas formas. *Dado:* respostas erradas de sistemas públicos. *Ameaça:* etapas bem nomeadas podem dar uma confiança que não merecem, e por isso é preciso medir também as consultas certas recusadas e as erradas aceitas. *O que mudaria a conclusão:* mais erros aceitos na forma em etapas.
:::

## Como continuar
Comece pelo manual do seu banco, na página do `WITH`: as do PostgreSQL e do SQLite são curtas e trazem os exemplos de hierarquia e de grafo. Depois leia as duas primeiras páginas de Hirn e Grust, que põem lado a lado os quatro laços. O artigo de El-Helw e colegas é a porta de entrada para o otimizador, e as seções 1 e 6 já bastarão para mudar o modo como você lê um plano. Para a teoria, comece pelas quatro primeiras páginas de Libkin, escritas para quem vem da prática, e pelo segundo e terceiro capítulos de Green e colegas. Quem quiser a prova de que recursão em SQL pode competir com sistemas dedicados encontra em Shaikhha e colegas um retrato recente, com os limites de cada banco.

E da próxima vez que escrever `WITH`, faça duas perguntas para cada etapa: o que é uma linha aqui, e o que mudaria se o banco calculasse isto duas vezes?
