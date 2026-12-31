# ideia
## Uma tabela do Protheus guarda duas perguntas dentro de cada linha
A primeira passada deu a regra: para cada tabela, só o ativo e a filial certa. Falta dizer que tipo de coisa é essa regra, porque disso depende onde ela deve morar.

Em um banco comum, a tabela `clientes` contém os clientes. A linha existe ou não existe. No Protheus, a tabela física contém **candidatos** a cliente. Duas colunas decidem quais valem para quem está perguntando: a marca `D_E_L_E_T_` diz se a linha ainda conta, e a coluna de filial diz para qual unidade ela conta. A tabela que a pessoa imagina, "os clientes desta loja", não está gravada em lugar nenhum. Ela é o resultado de um filtro.

::: definicao Tabela física, parte ativa e tabela vista
Seja $T$ a tabela física e $f$ a filial de quem pergunta. A **parte ativa** é $A(T) = \sigma_{D\_E\_L\_E\_T\_ = \text{espaço}}(T)$, as linhas sem marca. Seja $g_T(f)$ o texto de filial que a tabela $T$ grava para quem está em $f$: em branco se ela é compartilhada, $f$ se ela é exclusiva. A **tabela vista** por $f$ é $V_f(T) = \sigma_{\text{filial} = g_T(f)}(A(T))$. Uma consulta $Q$ é **bem filtrada** quando a resposta dela depende só das tabelas vistas: $Q(T_1,\dots,T_n) = Q(V_f(T_1),\dots,V_f(T_n))$. (Formulação desta aula.)
:::

A definição muda a conversa. "Colocar o filtro" parece um cuidado de quem escreve bem. "Consultar a tabela vista" é uma questão de **qual tabela** foi consultada. Quem esquece a marca não fez uma consulta imprecisa sobre clientes. Fez uma consulta precisa sobre outro conjunto.

## A regra tem cinquenta anos, e o ERP a aplica só do lado de dentro
Em 1974, Michael Stonebraker e Eugene Wong descreveram o controle de acesso do INGRES, um dos primeiros bancos relacionais. A ideia: a consulta da pessoa é **modificada** antes de rodar, de modo que a versão modificada não tenha como violar o acesso [@stonebraker1974]. Quem pergunta escreve sobre a tabela inteira. O sistema acrescenta o filtro. Ninguém depende da memória de ninguém.

Trinta anos depois, Shariq Rizvi e colegas partiram do ponto em que o mercado tinha parado: o controle por linha costuma ficar no código da aplicação, o que traz muitas desvantagens, e eles propõem declará-lo no banco, por visões de autorização [@rizvi2004].

O Protheus fica no meio dos dois. Dentro dele, o material público da TOTVS mostra peças que ajudam a escrever a consulta certa: a função `FWxFilial` dá o texto de filial de cada tabela, `RetSQLName` dá o nome físico, e a macro `%notDel%` vira o filtro da marca nos blocos de SQL embutido [@totvsquery; @totvsbanco]. Ainda é a pessoa quem escreve cada uma. Do lado de fora, quem abre o banco com uma ferramenta de relatório não tem nenhuma delas. Encontra a tabela física e uma convenção que o banco desconhece.

Por isso a mesma empresa pode ter telas certas e painéis errados sobre os mesmos dados. A tela consulta tabelas vistas. O painel consulta tabelas físicas.

## Três marcas parecidas que respondem a perguntas diferentes
| Marca | A pergunta que ela responde | Quem sabe a resposta |
|---|---|---|
| Exclusão lógica | Este registro ainda vale? | A linha, em `D_E_L_E_T_` |
| Filial | Para qual unidade ele vale? | A linha e o dicionário, em `X2_MODO` |
| Bloqueio ou cancelamento | Ele vale, mas pode ser usado? | Um campo de negócio da tabela |

A terceira linha engana. O exemplo público da TOTVS que conta clientes usa os dois filtros de sempre e ainda exclui quem tem `A1_MSBLQL` igual a `1`, com o comentário "não bloqueado" [@totvspadroes]. Cliente bloqueado não é cliente apagado: o cadastro existe, aparece na tela e tem histórico. Contar "clientes ativos" sem dizer de qual das duas coisas se fala produz dois números corretos e uma discussão. Que campo cada tabela usa, e com que valores, é pergunta para o dicionário, na aula [aula:protheusdic].

A filial também tem um vizinho que confunde. Do ponto de vista do banco, o desenho é o de vários moradores na mesma tabela, com uma coluna dizendo de quem é cada linha. Flávio Sousa, em tese de doutorado na Universidade Federal do Ceará, descreve esse modelo de tabela compartilhada, em que algumas linhas correspondem a cada inquilino, e registra que faltavam estudos detalhados sobre o isolamento e a segurança dele [@sousa2013, p. 22]. A aula [aula:tenant] trata da escolha entre os modelos. A diferença aqui é que as filiais não são clientes estranhos entre si. São partes da mesma empresa, que às vezes **querem** ver as linhas umas das outras. O filtro separa por padrão, e não por segredo.

# imagine
## O livro da portaria acerta na margem e esconde quem decide a folha
**Onde acerta.** O asterisco não some com o recado, e a leitura depende de quem lê. O livro está certo o tempo todo. O erro acontece na voz de quem o lê para os outros.

**Onde engana.** No livro, o olho vê a margem e o recado juntos. Em uma consulta, a margem é uma coluna que só aparece se alguém pedir. Um relatório com doze colunas bonitas não mostra que a marca existia. Outra diferença: na portaria, o recado cancelado e o recado novo ficam a três linhas de distância. No banco, o cadastro antigo e o novo têm o **mesmo código**, e a junção pega os dois sem hesitar.

**O que esconde.** A página dos telefones úteis "vale para todo mundo" porque alguém decidiu assim. Um bloco com zelador próprio pode querer a sua página. No Protheus, essa decisão tem endereço, o modo de compartilhamento da tabela, e a parte Quebre de propósito mostra o que acontece quando duas áreas discordam dela.

# preveja
## O erro que ninguém corrige é o que devolve um número
A pergunta da primeira passada tinha três respostas, e a mais traiçoeira era 300. É o total de quem se lembra do cadastro repetido e supõe que as duas notas dobram. Só a de 100 dobra: a loja 01 tem dois cadastros, um deles apagado, e a loja 02 tem um só. Sem o filtro do cliente, a filial 01 somaria 250. Prever o valor errado exige saber quantas cópias cada linha encontra. A aula [aula:joindup] mostra a conta geral.

Toni Taipalus, Mikko Siponen e Tero Vartiainen analisaram mais de 33 mil consultas escritas por 237 estudantes de um curso introdutório de bancos de dados. Um dos grupos de defeito deles se chama erro de expressão, e o membro que apareceu em todas as consultas pedidas foi a **expressão que falta**: a condição que ninguém escreveu [@taipalus2018, p. 17]. A proporção de consultas com algum erro desse grupo foi de 9,3% a 59,5%, conforme o exercício [@taipalus2018, p. 20]. Os autores observam que o erro de sintaxe é o que a pessoa acha e corrige com menos esforço, porque há uma mensagem [@taipalus2018, p. 21].

São estudantes, e não analistas com dez anos de casa. O que a pesquisa sustenta aqui é o mecanismo: uma condição ausente é um erro **lógico**. O banco não tem como avisar, porque a consulta é válida e responde a outra pergunta.

Stefan Brass e Christian Goldberg estudaram o caso contrário, a condição que se contradiz e devolve sempre vazio. Em uma questão de prova que analisaram, 10 de 70 estudantes escreveram uma condição impossível, e os bancos da época a executavam sem aviso [@brass2004, p. 1]. É o caso da colega do desafio desta aula: comparar a filial em branco com `01` não é proibido, só nunca é verdade.

## Dois filtros dos cinco não mudam nada hoje
Antes de ler a saída, tente prever. O programa abaixo refaz a consulta certa da aula e retira um filtro de cada vez. Quais retiradas mudam o total de 220?

```python rodar
import sqlite3

banco = sqlite3.connect(":memory:")
banco.executescript("""
CREATE TABLE SA1990 (A1_FILIAL, A1_COD, A1_LOJA, D_E_L_E_T_);
INSERT INTO SA1990 VALUES
  ('  ', '000001', '01', ' '),
  ('  ', '000001', '01', '*'),
  ('  ', '000001', '02', ' ');
CREATE TABLE SF2990 (F2_FILIAL, F2_DOC, F2_CLIENTE, F2_LOJA,
                     F2_VALBRUT, D_E_L_E_T_);
INSERT INTO SF2990 VALUES
  ('01', '000010', '000001', '01', 100, ' '),
  ('01', '000011', '000001', '02',  50, ' '),
  ('02', '000010', '000001', '01',  70, ' '),
  ('01', '000012', '000001', '01', 999, '*');
""")

FILTROS = {
    "cliente ativo": "c.D_E_L_E_T_ = ' '",
    "filial do cliente": "c.A1_FILIAL = '  '",
    "loja do cliente": "c.A1_LOJA = n.F2_LOJA",
    "nota ativa": "n.D_E_L_E_T_ = ' '",
    "filial da nota": "n.F2_FILIAL IN ('01', '02')",
}


def total(sem=None):
    usados = [f for nome, f in FILTROS.items() if nome != sem]
    return banco.execute(
        "SELECT sum(F2_VALBRUT) FROM SF2990 n JOIN SA1990 c"
        " ON c.A1_COD = n.F2_CLIENTE WHERE " + " AND ".join(usados)
    ).fetchone()[0]


certo = total()
print("com os cinco filtros:", certo)
for nome in FILTROS:
    t = total(sem=nome)
    print(f"sem {nome:<18} {t:>5}  diferença {t - certo:>5}")
```

Três retiradas gritam e duas ficam em silêncio. Tirar a filial do cliente não muda nada, porque todo cadastro desta cópia tem a filial em branco. Tirar a lista de filiais também não, porque a lista contém todas.

O silêncio é o problema. Quem testa a consulta hoje conclui que os dois filtros são enfeite, apaga, e o teste continua verde. No dia em que alguém transformar o cadastro em exclusivo, ou abrir a filial 03, o relatório muda sem que nenhuma linha dele tenha mudado. **Um filtro que não faz diferença nos dados de hoje é uma aposta sobre os dados de amanhã.** Brass e Goldberg dizem algo parecido de outro defeito: ele é difícil de achar em teste porque não ocorre sempre, e se a pessoa supõe que os dados cumprem uma condição que ninguém garante, a consulta passa em todos os testes [@brass2004, p. 4].

# rodar
## O tamanho do erro cabe em uma conta de duas parcelas
O caso da aula vai de 220 para 3657, e alguém nota. O caso perigoso é o pequeno. Dá para prever quanto ele vale.

::: teorema Quanto se soma a mais
Sejam $v_i$ o valor de cada nota da tabela física, $m_i$ o número de cadastros que ela encontra na junção sem filtro, e suponha que toda nota ativa tenha exatamente um cadastro ativo. O total sem filtros excede o total certo em
$$ E = \sum_{i\ \text{apagada}} v_i\, m_i \;+\; \sum_{i\ \text{ativa}} v_i\,(m_i - 1) $$
:::
::: demonstracao
A junção repete a nota $i$ uma vez para cada cadastro encontrado, então o total sem filtros é $\sum_i v_i m_i$ sobre todas as notas. O total certo é $\sum_{i\ \text{ativa}} v_i$, porque cada ativa encontra um só cadastro ativo. Separe a primeira soma em apagadas e ativas e subtraia. Todos os termos são positivos ou zero quando os valores são positivos: as duas parcelas **nunca se compensam**. $\square$
:::

No caso da aula, as três notas ativas valem 220 e encontram 3 cadastros cada uma, por causa da junção só pelo código. A segunda parcela é $220 \times 2 = 440$. A primeira é $999 \times 3 = 2997$. A soma dá 3437, e $220 + 3437 = 3657$.

A última frase da prova importa. Um erro que às vezes soma e às vezes subtrai aparece como oscilação, e alguém pergunta. Este só empurra para cima. Um painel de vendas alguns pontos acima do real combina com o que todos gostariam de ver.

::: exemplo Dois por cento, com a origem à vista
Uma empresa inventada tem R\$ 10 milhões em notas ativas no mês. As notas apagadas somam 1% disso, e os clientes com um cadastro antigo apagado respondem por 1% das vendas. Com a chave de junção completa, as ativas acrescentam $10{,}0 \times 0{,}01 = 0{,}1$ milhão. As apagadas acrescentam 0,1 milhão, mais 1% delas em dobro, que é 0,001. O painel mostra 10,201 milhões, ou 2,01% a mais. É o "erro de 2%" que a primeira passada previu: nenhuma das duas causas, sozinha, passaria de 1%.
:::

## Provar que a consulta está certa com uma linha apagada de propósito
Conferir o total contra outro sistema ajuda, quando existe outro sistema. Há um teste que dispensa saber a resposta certa. Se a consulta é bem filtrada, **acrescentar lixo não pode mudar o resultado**. Então acrescente.

::: teorema O clone apagado encontra o filtro que falta
Seja $Q$ uma contagem (`count(*)`) sobre junções internas, com condições só de igualdade e filtros por linha, em que cada tabela aparece uma vez. Suponha que $Q$ não menciona o número interno do registro nem a marca de exclusão de uma tabela $T$. Escolha uma linha ativa de $T$ que participe de alguma linha do resultado, copie-a com a marca `*` e um número interno novo. A contagem aumenta.
:::
::: demonstracao
Tome uma linha do resultado formada por $t \in T$ e por linhas das outras tabelas. O clone $t'$ tem em todas as colunas os mesmos valores de $t$, menos na marca e no número interno, que $Q$ não menciona. Logo $t'$ satisfaz todas as condições que $t$ satisfaz, com as mesmas companheiras, e forma uma linha nova do resultado. As antigas continuam lá, porque acrescentar linhas a uma junção interna não retira nenhuma. $\square$
:::

O teorema vale ao contrário do que se costuma esperar de um teste. Em geral, um teste que passa não prova muito. Aqui, para essa família de consultas, **um clone por tabela** decide: se a contagem não mudou, o filtro da marca está presente naquela tabela. O mesmo raciocínio serve para a filial, copiando a linha com o código de outra unidade.

```python rodar
import sqlite3

NOTAS = [
    ("01", "000010", "000001", "01", 100, " "),
    ("01", "000011", "000001", "02", 50, " "),
    ("02", "000010", "000001", "01", 70, " "),
]
CLIENTES = [
    ("  ", "000001", "01", " "),
    ("  ", "000001", "02", " "),
]
JUNTA = (
    "SELECT count(*) FROM SF2990 n JOIN SA1990 c"
    " ON c.A1_COD = n.F2_CLIENTE AND c.A1_LOJA = n.F2_LOJA"
)
CONSULTAS = {
    "ingênua": JUNTA,
    "filtra só a nota": JUNTA + " WHERE n.D_E_L_E_T_ = ' '",
    "completa": JUNTA + " WHERE n.D_E_L_E_T_ = ' ' AND c.D_E_L_E_T_ = ' ' AND c.A1_FILIAL = '  '",
}


def contar(consulta, notas, clientes):
    b = sqlite3.connect(":memory:")
    b.execute(
        "CREATE TABLE SF2990 (F2_FILIAL, F2_DOC, F2_CLIENTE, F2_LOJA, F2_VALBRUT, D_E_L_E_T_)"
    )
    b.execute("CREATE TABLE SA1990 (A1_FILIAL, A1_COD, A1_LOJA, D_E_L_E_T_)")
    b.executemany("INSERT INTO SF2990 VALUES (?,?,?,?,?,?)", notas)
    b.executemany("INSERT INTO SA1990 VALUES (?,?,?,?)", clientes)
    return b.execute(consulta).fetchone()[0]


def apagada(linha):
    return linha[:-1] + ("*",)


print("consulta           base  +nota*  +cliente*  veredito")
for nome, q in CONSULTAS.items():
    base = contar(q, NOTAS, CLIENTES)
    n = contar(q, NOTAS + [apagada(NOTAS[0])], CLIENTES)
    c = contar(q, NOTAS, CLIENTES + [apagada(CLIENTES[0])])
    ok = "passa" if base == n == c else "falha"
    print(f"{nome:<18} {base:>4} {n:>7} {c:>10}  {ok}")
```

A segunda consulta é a mais comum na vida real. Alguém ouviu falar da marca e a colocou na tabela principal. O clone da nota não a incomoda, e o clone do cliente a denuncia.

```svg alt="Uma linha ativa é copiada com asterisco; com o filtro a contagem continua 3, sem o filtro vira 5" legenda="Leia de cima para baixo. O lixo é acrescentado de propósito. Só a consulta sem filtro percebe a presença dele."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><rect x="14" y="14" width="176" height="74" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="102" y="42" font-size="16" font-weight="700" fill="#e6edf3" text-anchor="middle">linha ativa, copiada</text><text x="102" y="70" font-size="15" fill="#34d399" text-anchor="middle">000001 | 01 | ativo</text><path d="M190 51H208" stroke="#94a3b8" stroke-width="2.5"/><path d="M218 51l-10-6v12z" fill="#94a3b8"/><rect x="220" y="14" width="166" height="74" rx="10" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 4"/><text x="303" y="42" font-size="16" font-weight="700" fill="#e6edf3" text-anchor="middle">mesma linha, com *</text><text x="303" y="70" font-size="15" fill="#fb8b8b" text-anchor="middle">000001 | 01 | *</text><path d="M303 88V118H105V142M303 118V142" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M105 152l-6-10h12zM303 152l-6-10h12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M303 88V118H105V142"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M303 88V142"/></circle><rect x="14" y="154" width="182" height="90" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="105" y="188" font-size="16" fill="#e6edf3" text-anchor="middle">filtro presente</text><text x="105" y="222" font-size="20" font-weight="700" fill="#34d399" text-anchor="middle">3 continua 3</text><rect x="212" y="154" width="174" height="90" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="299" y="188" font-size="16" fill="#e6edf3" text-anchor="middle">filtro ausente</text><text x="299" y="222" font-size="20" font-weight="700" fill="#fb8b8b" text-anchor="middle">3 vira 5</text></svg>
```

Três cuidados. O teste roda em uma **cópia** pequena, como a deste programa, e nunca na base do ERP. Um `DISTINCT` ou um `max` pode engolir o clone e deixar o teste verde com o filtro ausente, porque esses resumos ignoram repetição. E o teorema fala de tabelas que aparecem uma vez: se a mesma tabela entra duas vezes, como cliente e como transportadora, o clone denuncia que falta filtro em alguma das duas, sem dizer em qual.

A ideia de mostrar o erro com poucas linhas também foi estudada. Zhengjie Miao, Sudeepa Roy e Jun Yang construíram uma ferramenta que, diante de uma consulta errada, procura o menor conjunto de linhas em que ela e a consulta certa discordam, e a usaram com uma turma de graduação [@miao2019, p. 1-2]. O argumento serve para a sua reunião: um colega aceita quatro linhas na tela com mais boa vontade do que uma diferença de 0,8% em milhões.

# linhas
## Na junção externa, o lugar do filtro muda a pergunta
Na primeira passada, os filtros do cliente ficaram junto da junção, e o da nota ficou no `WHERE`. Com junção interna, tanto faz: mover a condição de um lugar para outro devolve as mesmas linhas. Com `LEFT JOIN`, que mantém as linhas da esquerda mesmo sem par, a posição decide o resultado.

Imagine duas notas ativas. O cadastro de um dos clientes foi apagado depois da venda.

```sql rodar
WITH notas(doc, cliente, valor) AS (
  VALUES ('000010', '000001', 100), ('000013', '000009', 40)
), clientes(cod, nome, apagado) AS (
  VALUES ('000001', 'Padaria Aurora', ' '),
         ('000009', 'Café do Porto', '*')
)
SELECT 'filtro no WHERE' AS onde, count(*) AS notas,
       sum(valor) AS total
FROM notas LEFT JOIN clientes ON cod = cliente
WHERE apagado = ' '
UNION ALL
SELECT 'filtro no ON', count(*), sum(valor)
FROM notas
LEFT JOIN clientes ON cod = cliente AND apagado = ' '
ORDER BY notas;
```

Com o filtro no `WHERE`, a nota do cliente apagado desaparece, e o total cai de 140 para 100. A consulta escreveu "traga todas as notas" e logo em seguida "só as que têm cliente ativo". O `LEFT JOIN` virou uma junção interna sem que ninguém o apagasse. Com o filtro no `ON`, a nota fica, com o nome do cliente ausente.

```svg alt="Nota 10 tem cliente ativo e nota 13 tem cliente apagado; filtro no WHERE devolve 100 e filtro no ON devolve 140" legenda="A linha tracejada liga a nota ao cadastro apagado. No WHERE, a falta do par leva a nota embora. No ON, ela fica."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><g font-size="16" fill="#e6edf3" text-anchor="middle"><rect x="14" y="14" width="116" height="42" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="72" y="41">nota 10</text><rect x="14" y="70" width="116" height="42" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="72" y="97">nota 13</text><rect x="216" y="14" width="170" height="42" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="301" y="41">cliente ativo</text><rect x="216" y="70" width="170" height="42" rx="8" fill="#3a1f24" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 4"/><text x="301" y="97">cliente apagado</text></g><path d="M132 35H214" stroke="#34d399" stroke-width="3"/><path d="M132 91H214" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 5"/><g fill="#e6edf3"><rect x="14" y="130" width="372" height="48" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="28" y="160" font-size="16" font-weight="700">filtro no WHERE</text><text x="372" y="160" font-size="16" fill="#fb8b8b" text-anchor="end">só a nota 10: 100</text><rect x="14" y="190" width="372" height="48" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="28" y="220" font-size="16" font-weight="700">filtro no ON</text><text x="372" y="220" font-size="16" fill="#34d399" text-anchor="end">as duas notas: 140</text></g></svg>
```

A regra cabe em uma frase. **O filtro da tabela que pode faltar vai na condição da junção; o da tabela que manda vai no `WHERE`.** O contrário também falha: pôr a marca da nota no `ON` de um `LEFT JOIN` não elimina a nota apagada, porque a esquerda sempre volta. Por isso muita gente prefere filtrar cada tabela antes, em uma subconsulta ou em uma visão. Fica igual nos dois tipos de junção, e a definição de tabela vista aparece escrita.

Repare no que a versão certa fez com a venda de um cliente apagado: ela a contou. O dinheiro entrou. Apagar o cadastro não desfaz a nota, e quem decide se ela aparece com "cliente removido" ou fica de fora é a área que usa o número.

## Os espaços do campo contam, ou não, conforme o banco
A aula usou dois espaços na filial. Quantos espaços tem a sua? A TOTVS responde "depende" em um lugar curioso: o esquema público da mensagem de pedido registra que a filial do Protheus pode ter de 2 a 12 posições, conforme a configuração [@ttalkorder]. No exemplo do dicionário no material para quem desenvolve, `A1_FILIAL` aparece com 8 [@totvsdicionario].

Se o campo tem oito espaços e a consulta compara com dois, o resultado depende do banco que está por baixo. O manual do SQL Server diz que ele segue o padrão SQL-92 e completa a menor cadeia com espaços antes de comparar, de modo que `'abc'` e `'abc '` são iguais na maioria das comparações, com exceção do `LIKE` [@mssqlespacos]. O manual do PostgreSQL faz a diferença pelo **tipo** da coluna: em `character(n)`, os espaços do fim não contam; em `character varying` e `text`, contam [@pgcaracteres]. O programa imita os dois comportamentos com duas regras de comparação do SQLite.

```python rodar
import sqlite3

banco = sqlite3.connect(":memory:")
banco.executescript("""
CREATE TABLE rigida (A1_FILIAL TEXT);
CREATE TABLE tolerante (A1_FILIAL TEXT COLLATE RTRIM);
""")
for tabela in ("rigida", "tolerante"):
    banco.execute(f"INSERT INTO {tabela} VALUES (?)", (" " * 8,))

print("espaços no filtro   rígida  tolerante")
for n in (0, 2, 8):
    achou = [
        banco.execute(
            f"SELECT count(*) FROM {t} WHERE A1_FILIAL = ?",
            (" " * n,),
        ).fetchone()[0]
        for t in ("rigida", "tolerante")
    ]
    print(f"{n:>17} {achou[0]:>8} {achou[1]:>10}")
```

A coluna rígida devolve vazio para quem errou o número de espaços. A tolerante perdoa. Uma consulta que funcionou durante anos em um banco pode voltar vazia depois de copiada para outro, com os mesmos dados e o mesmo texto. Ao levar tabelas para análise, combine se os espaços do fim ficam ou saem, em **todas** as tabelas, antes da primeira junção. É assunto da aula [aula:protheusextrair].

Vale notar uma diferença: com a filial em branco, vazio e espaços podem ser iguais em um banco e diferentes em outro. Quem escreve `= ''` hoje testa o banco, e não a regra.

A mesma dúvida vale para a marca. Uma ferramenta de cópia que apara os espaços transforma `' '` em `''`, e então `D_E_L_E_T_ = ' '` pode não achar **nenhuma** linha ativa. Trocar por `<> '*'` parece mais seguro e abre outra porta: se a cópia gravou ausência no lugar do espaço, a comparação com ausência não é verdadeira, e as linhas ativas somem do mesmo jeito. Não há forma mágica. Conte os valores distintos da marca no destino, uma vez, e escreva o filtro para o que está lá.

## A filial é um código com andares
"Compartilhada" e "exclusiva" parecem duas opções. O dicionário guarda três colunas de modo: `X2_MODO` para a filial, `X2_MODOUN` para a unidade de negócio e `X2_MODOEMP` para a empresa, cada uma com `C` ou `E` [@totvscolunas]. Um grupo pode querer um cadastro de produtos único, um de clientes por empresa e o estoque por loja.

O programa modela essa ideia: um código com três partes, em que cada parte compartilhada vira espaço. O tamanho das partes e o formato são **escolhas deste exemplo**. Confirme com quem administra o ambiente como o seu código é montado.

```python rodar
TAMANHOS = {"empresa": 2, "unidade": 2, "filial": 4}


def filial_gravada(codigo, modos):
    """Modelo da aula: nível em modo C vira espaço em branco."""
    partes, inicio = [], 0
    for nivel, tamanho in TAMANHOS.items():
        pedaco = codigo[inicio : inicio + tamanho]
        partes.append(pedaco if modos[nivel] == "E" else " " * tamanho)
        inicio += tamanho
    return "".join(partes)


CASOS = {
    "toda compartilhada": "CCC",
    "uma por empresa": "ECC",
    "uma por unidade": "EEC",
    "uma por filial": "EEE",
}
for nome, letras in CASOS.items():
    modos = dict(zip(TAMANHOS, letras))
    a = filial_gravada("01SP0001", modos)
    b = filial_gravada("01SP0002", modos)
    print(f"{nome:<19} [{a}]  mesma linha para as duas? {a == b}")
```

```svg alt="Quatro formas de gravar a filial, com partes em branco nos níveis compartilhados" legenda="Cada linha é um modo. Caixa tracejada é espaço em branco. Entre tudo em branco e tudo preenchido há dois meios-termos."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="196" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">empresa</text><text x="260" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">unidade</text><text x="340" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">filial</text><text x="156" y="69" font-size="15" fill="#e6edf3" text-anchor="end">toda compartilhada</text><rect x="166" y="42" width="60" height="40" rx="6" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 4"/><rect x="230" y="42" width="60" height="40" rx="6" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 4"/><rect x="294" y="42" width="92" height="40" rx="6" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 4"/><text x="156" y="121" font-size="15" fill="#e6edf3" text-anchor="end">por empresa</text><rect x="166" y="94" width="60" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="196" y="121" font-size="18" font-weight="700" fill="#6aaeff" text-anchor="middle">01</text><rect x="230" y="94" width="60" height="40" rx="6" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 4"/><rect x="294" y="94" width="92" height="40" rx="6" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 4"/><text x="156" y="173" font-size="15" fill="#e6edf3" text-anchor="end">por unidade</text><rect x="166" y="146" width="60" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="196" y="173" font-size="18" font-weight="700" fill="#6aaeff" text-anchor="middle">01</text><rect x="230" y="146" width="60" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="260" y="173" font-size="18" font-weight="700" fill="#6aaeff" text-anchor="middle">SP</text><rect x="294" y="146" width="92" height="40" rx="6" fill="#17202c" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 4"/><text x="156" y="225" font-size="15" fill="#e6edf3" text-anchor="end">por filial</text><rect x="166" y="198" width="60" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="196" y="225" font-size="18" font-weight="700" fill="#6aaeff" text-anchor="middle">01</text><rect x="230" y="198" width="60" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="260" y="225" font-size="18" font-weight="700" fill="#6aaeff" text-anchor="middle">SP</text><rect x="294" y="198" width="92" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="340" y="225" font-size="18" font-weight="700" fill="#6aaeff" text-anchor="middle">0001</text></svg>
```

Dois avisos saem daí. O primeiro é que "em branco" pode ser parcial: `01SP` seguido de quatro espaços não é vazio nem é a filial. Quem escreveu "se está em branco, vale para todas" erra nesse caso. O segundo é que juntar pela filial da nota só funciona quando as duas tabelas têm o mesmo modo. O próprio dicionário registra relações entre tabelas em `SX9`, com uma coluna para o vínculo de filial, e a TOTVS descreve uma configuração em que os dois lados precisam ter o mesmo modo [@totvscolunas]. Quem monta o relatório pode ler essa informação em vez de adivinhá-la.

## A ordem do WHERE não acelera; a coluna que falta atrasa
O material da TOTVS para desenvolvimento aconselha escrever as condições do `WHERE` na mesma ordem das colunas do índice, para ajudar o otimizador [@totvsquery]. O conselho deixa a consulta mais legível. Como regra de desempenho, ele precisa de cuidado. SQL descreve o resultado, e o banco escolhe o caminho. O manual do PostgreSQL diz que a ordem de avaliação das partes de uma expressão não é definida [@pgexpressoes], e Brass e Goldberg lembram que o otimizador deve ter liberdade para escolhê-la [@brass2004, p. 5].

```python rodar
import sqlite3

banco = sqlite3.connect(":memory:")
banco.executescript("""
CREATE TABLE SF2990 (F2_FILIAL TEXT, F2_DOC TEXT, F2_SERIE TEXT,
                     F2_VALBRUT INTEGER, D_E_L_E_T_ TEXT);
CREATE INDEX SF29901 ON SF2990 (F2_FILIAL, F2_DOC, F2_SERIE);
""")


def usa_indice(filtro):
    sql = "EXPLAIN QUERY PLAN SELECT F2_VALBRUT FROM SF2990 WHERE "
    plano = banco.execute(sql + filtro).fetchone()[-1]
    return "SF29901" in plano


ATIVO = "D_E_L_E_T_ = ' '"
for nome, filtro in {
    "em ordem": f"F2_FILIAL='01' AND F2_DOC='1' AND {ATIVO}",
    "trocada": f"{ATIVO} AND F2_DOC='1' AND F2_FILIAL='01'",
    "sem filial": f"F2_DOC='1' AND {ATIVO}",
}.items():
    print(f"{nome:<12} usa o índice? {usa_indice(filtro)}")
```

As duas primeiras usam o índice. A terceira perdeu a **primeira coluna** dele e não usa. Nos índices que a TOTVS lista como mais comuns, a filial vem na frente [@totvsquery]. Então esquecer a filial custa duas vezes: mistura as unidades e deixa o banco procurar sem o índice. A aula [aula:indice] explica por que a primeira coluna pesa tanto.

::: limite O que este teste cobre
O programa mostra o plano do SQLite em uma tabela vazia. Ele refuta "a ordem do texto sempre importa", e não mede tempo em SQL Server, Oracle ou PostgreSQL. Para a sua base, leia o plano lá.
:::

## Apagar deixa a chave ocupada, a não ser que alguém diga o contrário
Se a linha apagada continua na tabela, o que acontece quando a padaria é cadastrada de novo com o mesmo código? Uma chave única comum recusaria, porque a antiga ainda está lá. Uma chave que ignora as apagadas aceita. O PostgreSQL chama isso de índice único parcial e o define como unicidade entre as linhas que satisfazem uma condição, sem restringir as outras [@pgparcial].

```python rodar
import sqlite3

banco = sqlite3.connect(":memory:")
banco.executescript("""
CREATE TABLE SA1990 (A1_FILIAL, A1_COD, A1_LOJA, A1_NOME,
                     D_E_L_E_T_, R_E_C_N_O_ INTEGER PRIMARY KEY);
CREATE UNIQUE INDEX chave ON SA1990 (A1_FILIAL, A1_COD, A1_LOJA)
  WHERE D_E_L_E_T_ = ' ';
""")


def tentar(rotulo, sql):
    try:
        banco.execute(sql)
        print(f"{rotulo:<28} aceito")
    except sqlite3.IntegrityError:
        print(f"{rotulo:<28} recusado: chave repetida")


NOVO = "INSERT INTO SA1990 VALUES ('  ', '000001', '01', "
tentar("cadastro antigo", NOVO + "'Padaria', ' ', 1)")
tentar("segundo cadastro ativo", NOVO + "'Padaria', ' ', 2)")
tentar(
    "apagar o antigo",
    "UPDATE SA1990 SET D_E_L_E_T_ = '*' WHERE R_E_C_N_O_ = 1",
)
tentar("cadastro novo", NOVO + "'Padaria Aurora', ' ', 3)")
tentar(
    "trazer o antigo de volta",
    "UPDATE SA1990 SET D_E_L_E_T_ = ' ' WHERE R_E_C_N_O_ = 1",
)
```

A última linha é a que surpreende. Apagar parecia reversível: seria só tirar o asterisco. Deixou de ser quando o código foi reutilizado. A exclusão lógica promete um desfazer que vale **até alguém ocupar o lugar**.

Isso também explica por que uma padaria tem dois cadastros com a mesma chave na tabela da aula. Não é sujeira. É o funcionamento normal de um sistema que marca em vez de apagar, e nesta cópia é o número interno, `R_E_C_N_O_`, que separa as duas linhas. Como o Protheus garante a unicidade por dentro, em cada banco, não encontramos descrito nas páginas abertas que lemos. Pergunte a quem administra o ambiente antes de supor.

# quebre
## Dois exemplos do fornecedor que, juntos, devolvem vazio
O erro da colega do desafio aparece também em material de quem conhece o produto. A página da TOTVS sobre consultas mostra, como modelo de filtro obrigatório, clientes com `A1_FILIAL = '01'` [@totvsquery]. A página sobre o dicionário, no mesmo repositório, mostra como modelo de resposta uma tabela de clientes **compartilhada** nos três níveis [@totvsdicionario]. Cada exemplo está certo no seu ambiente imaginado. Quem copia o filtro do primeiro para o ambiente do segundo recebe zero linhas.

O repositório avisa que o material foi feito para agentes de inteligência artificial, que não garante a qualidade final do código e que precisa de revisão humana [@totvsrepo]. Leve o aviso a sério nos dois sentidos. Vale para o código que um assistente escrever com base nele, e vale para o exemplo que você copiar. A pergunta que resolve é sempre a mesma: **qual é o modo desta tabela, neste ambiente, hoje?**

Existe um jeito barato de perceber a diferença entre "não há vendas" e "filtrei errado": junto do resultado, conte as linhas ativas da tabela sem o filtro de filial. Zero no primeiro número e milhares no segundo dizem que a filial não casou.

## Três lugares para guardar a regra, e o que cada um não protege
| Onde a regra mora | O que ela garante | Por onde ela vaza |
|---|---|---|
| Em cada consulta | Nada, só a intenção | Um esquecimento, sem aviso |
| Em uma visão por tabela | Quem usa a visão vê a tabela certa | Quem ainda alcança a tabela física |
| Em uma política por linha, no banco | O filtro entra em toda consulta de quem está sujeito a ela | Donos, administradores e a própria política errada |

A terceira linha é a descendente direta da ideia de 1974. No PostgreSQL, quando a política por linha está ligada e nenhuma foi escrita, o padrão é negar: nenhuma linha aparece [@pgpolitica]. É uma boa propriedade, porque o esquecimento vira ausência, e ausência alguém reclama. O manual também avisa que superusuários e quem tem o atributo de ignorar políticas passam por cima delas, e que o dono da tabela normalmente também [@pgpolitica]. Se o painel se conecta com a conta do dono, a política existe e não faz nada.

Há um uso em que o filtro automático faz mal. O manual dá o exemplo da cópia de segurança: seria desastroso se ela deixasse linhas de fora em silêncio, e por isso existe uma configuração que faz a consulta falhar em vez de filtrar [@pgpolitica]. Leve a ideia para a reconciliação e a auditoria. Quem confere precisa poder perguntar pela tabela inteira, e saber que perguntou.

E uma advertência que não é técnica. Criar visões ou políticas **dentro** do banco do ERP pode mudar o que o fornecedor suporta. Muitas equipes fazem isso em uma cópia. Confirme com o contrato e com quem administra antes de criar qualquer objeto ali.

## Marcar não é eliminar, e guardar tudo também não é permitido
A primeira passada levou a pergunta da entrevista até a pessoa responsável por privacidade. Vale ver o que os textos dizem.

A Lei Geral de Proteção de Dados define **eliminação** como a exclusão de dado ou conjunto de dados armazenado em banco de dados, qualquer que seja o procedimento [@lgpd2018, art. 5º, XIV]. O mesmo texto manda eliminar os dados depois do fim do tratamento e autoriza conservá-los em alguns casos, como o cumprimento de obrigação legal [@lgpd2018, art. 16]. O Código Tributário Nacional manda conservar os livros obrigatórios e os comprovantes dos lançamentos até a prescrição dos créditos ligados a eles [@ctn1966, art. 195, parágrafo único].

A leitura da aula, e não um parecer: um asterisco em uma coluna não exclui o dado, que segue legível para quem consulta a tabela física e para cada cópia feita antes. Ao mesmo tempo, apagar de verdade a nota fiscal porque o cliente pediu pode descumprir outra lei. A resposta quase nunca é por tabela. É por **campo e por prazo**: o telefone de contato pode sair, o documento da nota fica até a data que a área fiscal definir. Quem responde por isso na empresa escreve a lista, e a aula [aula:lgpd] mostra como.

O custo também é conhecido em ordem de grandeza. Supreeth Shastri e colegas adaptaram três bancos de dados às exigências da lei europeia e mediram uma lentidão de 2 a 5 vezes em cargas comuns, atribuída principalmente ao registro e ao monitoramento [@shastri2020, p. 1]. Não foi o Protheus nem a lei brasileira. Serve para desconfiar de quem promete adequação "sem impacto".

## Um "C" ou um "E" que dividiu três pessoas
A Rede Aurora, fictícia, comprou duas padarias em outras cidades. O projeto precisa responder a uma linha do formulário da consultoria: *tabela de clientes, modo da filial*. Você é a referência de dados entre as áreas, e a pergunta chegou como dúvida técnica: "C ou E?".

Antes de responder, faça a conta que ninguém fez. Os números são inventados. O limite de crédito é de 10 mil por cliente, e um mesmo restaurante compra em três filiais.

```python rodar
LIMITE = 10_000
pedidos = [
    ("01", 7_000),
    ("02", 6_000),
    ("03", 8_000),
    ("01", 4_000),
]


def liberar(pedidos, chave_do_saldo):
    saldo, aceitos = {}, []
    for filial, valor in pedidos:
        chave = chave_do_saldo(filial)
        if saldo.get(chave, 0) + valor <= LIMITE:
            saldo[chave] = saldo.get(chave, 0) + valor
            aceitos.append((filial, valor))
    return aceitos, sum(saldo.values())


for nome, chave in {
    "exclusivo": lambda filial: filial,
    "compartilhado": lambda filial: "grupo",
}.items():
    aceitos, exposto = liberar(pedidos, chave)
    print(f"{nome}: vende {len(aceitos)} pedidos, deve {exposto}")
    print("   ", aceitos)
```

Com o cadastro exclusivo, cada filial enxerga o próprio cliente e o próprio limite. O restaurante fica devendo 21 mil a um grupo cujo limite, no papel, é 10 mil. Com o compartilhado, a primeira venda ocupa o limite e as outras três são recusadas: o grupo fica protegido e deixa de vender 14 mil a um cliente que talvez pagasse tudo.

A letra decide, então, **quem carrega o risco e quem perde a venda**. E cada pessoa já sabia disso, do seu jeito.

Noêmia dirige a filial 02. Ela conhece os clientes pelo nome, e a comissão da equipe dela depende de quem "é dela". Já viu um cadastro único em outra empresa: a matriz trocou o endereço de entrega de um cliente, e o caminhão foi para o lugar errado por uma semana. Quando ela pede o exclusivo, defende um atendimento que funciona.

Caio cuida do crédito. No ano passado, um cliente quebrou devendo em duas filiais, e foi ele quem explicou a perda à diretoria. Quando ele pede o compartilhado, pede para não descobrir de novo tarde demais.

Rute coordena a consultoria. Unificar três cadastros exige casar milhares de clientes repetidos, e isso não está no prazo nem no preço combinados. O exclusivo entra no ar na data. Ela disse que é "o padrão neste tipo de projeto". É verdade que é comum. É verdade também que resolve o problema dela.

Ninguém está mentindo. A frase que falta na reunião é a de alguém sem lado na conta: isto não é uma configuração, é a política de crédito e de carteira do grupo, e ela está sendo decidida por quem preenche o formulário.

### A conta que tira a briga do gosto
Seja $m$ a margem sobre a venda e $p$ a chance de o cliente não pagar. Liberar uma venda extra de valor $V$ rende $mV$ se ele paga e custa $(1-m)V$, o que se gastou para produzir, se não paga. O ganho esperado é
$$ (1-p)\,mV - p\,(1-m)V = V\,(m - p) $$
Vale liberar quando a chance de calote é menor que a margem. Com margem de 25%, os 14 mil recusados valem a pena para um cliente com 5% de chance de não pagar, e não valem para um com 30%. A conta supõe perda total e ignora o efeito de várias dívidas somadas, então serve para começar a conversa, e não para aprovar crédito. O que ela mostra é que Noêmia e Caio podem ter razão **sobre clientes diferentes**, e que uma letra única trata todos do mesmo jeito.

### O que recomendar, e o que se perde
A recomendação mais defensável é o cadastro compartilhado, com três condições escritas: o que pertence à filial (endereço de entrega, pessoa de contato, quem atende) fica registrado por filial, em lugar próprio; o limite é do grupo, com uma reserva que cada gerente pode liberar na hora; e a carteira de cada filial é definida por uma regra de comissão, e não por quem digitou o cadastro.

Tem preço, e ele precisa estar na mesma página. A entrada das duas padarias atrasa o tempo de casar os cadastros. Noêmia perde a autonomia de corrigir um cliente sem avisar ninguém. E sobra um trabalho permanente, o de alguém que responde pelo cadastro único, assunto da aula [aula:mestreerp].

Começar pelo exclusivo com data para unificar também é uma resposta razoável, se o grupo aceitar por escrito a exposição de crédito até lá. O que não serve é a data sem dono. Depois que cada filial tiver dois anos de histórico no próprio código, casar os cadastros custa mais, e o provisório vira o desenho.

### O que a pesquisa diz, dos dois lados
Lynne Markus discutiu em 1983 por que as pessoas resistem a um sistema. Umas teorias culpam a pessoa, outras culpam o sistema mal feito. Ela defendeu, com um caso, uma terceira: a resistência nasce do **encontro** entre o desenho do sistema e a distribuição de poder da organização, e essa explicação orienta melhor quem implanta [@markus1983]. Trocar Noêmia por outra gerente não resolveria, porque a outra teria a mesma comissão.

Dale Goodhue, Michael Wybo e Laurie Kirsch questionaram a crença de que integrar dados sempre compensa. O modelo deles põe de um lado a coordenação da organização e, do outro, a perda de autonomia e flexibilidade locais, e conclui que a integração compensa só em certas situações, e provavelmente não para todos os dados [@goodhue1992]. É um argumento a favor do meio-termo acima.

Thomas Gattiker e Dale Goodhue testaram uma versão dessa ideia com questionário em 111 fábricas. A teoria deles prevê que o ERP serve melhor quando as unidades dependem umas das outras e se parecem, e os dados sustentaram as afirmações centrais [@gattiker2005]. Olga Volkoff, Diane Strong e Michael Elmes acompanharam uma implantação por três anos e encontraram problemas de integração ligados às diferenças entre as unidades [@volkoff2005].

Essas quatro obras foram lidas só no resumo, e nenhuma estudou modo de compartilhamento no Protheus. A ponte é da aula: três padarias que dividem clientes dependem muito umas das outras em **crédito** e pouco em **entrega**. A pesquisa sugere integrar o primeiro e deixar o segundo por perto de quem entrega.

::: exercicio A resposta à dúvida técnica
Rute escreve: "Preciso só do C ou do E até as 17h, para não travar a carga." Responda em até dez linhas. Você não tem autoridade para decidir a política de crédito.
:::
::: solucao
Uma resposta possível: "Rute, a letra define se o limite de crédito é por filial ou do grupo. No exemplo que rodei, o mesmo cliente vai a 21 mil com um limite de 10 mil. Isso é decisão do Caio e da Noêmia, com a direção, e não minha nem sua. Levo aos dois hoje uma página com as duas opções e o custo de cada uma. Para não parar você: a carga das tabelas que não dependem disso pode seguir, e deixo a lista em anexo. Se a data obrigar a começar por exclusivo, preciso que a direção aceite a exposição por escrito e diga quem unifica e quando. Volto às 17h com a decisão ou com o nome de quem falta decidir."

**Correção, de 0 a 5.** Um ponto por item: traduz a letra em consequência de negócio com um número; diz de quem é a decisão; oferece um caminho para o prazo dela não parar; não atribui má-fé nem trata a consultoria como adversária; termina com hora e responsável. Tire um ponto de quem responde só "C, por segurança": está certo na técnica e tomou uma decisão que não era sua.
:::

**Um degrau acima.** Quem dirige pode ler a cena e cobrar mais colaboração entre Noêmia e Caio. Olhe antes para o que a própria direção montou: comissão por filial, perda cobrada do crédito e um contrato de consultoria pago pela data de entrada. Os três fizeram o que o incentivo pedia. Enquanto a comissão depender de quem é o dono do cadastro, toda conversa sobre cadastro será sobre comissão, e a tabela de clientes vai continuar recebendo a culpa.

# agora
## Exercícios, do balcão à prova de qualificação
::: exercicio Qual tabela foi consultada?
Um painel mostra 1.240 clientes. A tela do ERP mostra 1.180. A tabela é compartilhada. Dê três explicações possíveis e uma contagem que separa cada uma.
:::
::: solucao
**Apagados no painel.** Conte as linhas por valor de `D_E_L_E_T_`. Se houver 60 marcadas, o painel esqueceu a marca. **Bloqueados.** A tela pode esconder quem está bloqueado, e o painel não. Conte por esse campo entre os ativos. **Grão diferente.** A chave é código mais loja. Se a tela conta códigos e o painel conta linhas, compare `count(*)` com `count(DISTINCT código)`. Repare que as três podem dar 60, então conte antes de corrigir. Corrigir a primeira hipótese porque o número "bate" é um jeito comum de acertar pelo motivo errado.
:::

::: exercicio Ache o defeito
A consulta abaixo quer todas as notas ativas da filial 01, com o nome do cliente quando houver. A tabela de clientes é compartilhada. Diga o que ela devolve de errado e conserte.

`SELECT n.F2_DOC, c.A1_NOME FROM SF2990 n LEFT JOIN SA1990 c ON c.A1_COD = n.F2_CLIENTE AND c.A1_LOJA = n.F2_LOJA AND c.D_E_L_E_T_ = ' ' AND n.D_E_L_E_T_ = ' ' WHERE n.F2_FILIAL = '01' AND c.A1_FILIAL = '  '`
:::
::: solucao
Dois defeitos em sentidos opostos. A marca da nota está no `ON` de uma junção externa: a nota apagada volta mesmo assim, só que sem cliente. E a filial do cliente está no `WHERE`: toda linha sem cliente é eliminada, porque a comparação com um valor ausente não é verdadeira, como explica [aula:null]. O segundo defeito esconde o primeiro. A nota apagada perde o par no `ON` e depois é retirada pelo `WHERE`. O efeito visível é outro: as notas ativas cujo cliente foi apagado somem. Conserto: a marca da nota vai para o `WHERE`, e a filial do cliente vai para o `ON`. Quem consertar só o segundo faz a nota apagada aparecer pela primeira vez e vai jurar que o conserto quebrou o relatório.
:::

::: exercicio Um clone para a filial
Adapte a ideia do clone para testar o filtro de **filial** da tabela de notas em um relatório da filial 01. Que linha você insere? O teste acusa a consulta que usa a lista `('01', '02')`?
:::
::: solucao
Copie uma nota ativa da filial 01 com `F2_FILIAL = '02'` e um número de documento qualquer. Em um relatório só da 01, a contagem não pode mudar. Em um relatório que lista as duas, a contagem **deve** mudar, e o teste, escrito assim, não se aplica. Use então uma filial inventada, como `'99'`: ela não pode entrar em nenhum dos dois. Esse segundo clone é melhor, porque também prova que uma filial nova não entra no relatório sem alguém decidir, como a primeira passada pediu.
:::

::: exercicio Quanto o painel exagera
Em uma empresa inventada, as notas apagadas somam 0,4% do valor das ativas, e 3% das vendas são de clientes com **dois** cadastros antigos apagados. A junção usa a chave completa e não filtra nada. Qual é o exagero, em porcentagem? Qual filtro consertar primeiro?
:::
::: solucao
Cada venda desses clientes encontra 3 cadastros e entra 2 vezes a mais. As ativas acrescentam $0{,}03 \times 2 = 6\%$. As apagadas acrescentam $0{,}4\% \times (1 + 0{,}06) = 0{,}424\%$, supondo a mesma proporção entre elas. O total é 6,424%. O filtro do cliente vale cerca de quinze vezes mais que o da nota, embora a maioria das pessoas se lembre primeiro da nota.
:::

::: exercicio Nível de qualificação: o teste do clone tem limite?
O teorema do clone supõe contagem, junções internas, igualdade e uma ocorrência por tabela. (a) Dê uma consulta sem filtro em que o clone apagado **não** muda o resultado. (b) Prove que, para `sum(valor)`, o clone ainda acusa se o valor da linha copiada for diferente de zero. (c) O que acontece com `NOT EXISTS`?
:::
::: solucao
(a) `SELECT max(F2_VALBRUT)`, ou `SELECT DISTINCT F2_FILIAL`: a cópia repete um valor que já estava lá, e a marca de quem ficou de fora não aparece.

(b) Pela prova do teorema, o clone cria ao menos uma linha nova de resultado e não retira nenhuma. Se a coluna somada vem da linha copiada, cada linha nova soma o mesmo valor $v \ne 0$, e a soma muda por $kv$, com $k \ge 1$. Se vem de outra tabela, cada linha nova repete o valor da companheira. Com valores de sinais opostos nas companheiras, as parcelas poderiam se cancelar. A afirmação vale, então, quando os valores repetidos têm o mesmo sinal, ou quando $k = 1$. Quem respondeu "sempre" perdeu a hipótese.

(c) `NOT EXISTS` **retira** linhas quando se acrescentam dados. Em "clientes sem nota", uma nota apagada e não filtrada faz o cliente sumir da lista. O clone de uma nota de quem já tem nota não muda nada. O teste certo insere uma nota apagada para um cliente **sem** nota e exige que ele continue na lista.

**Correção, de 0 a 10.** Três pontos para (a), com a razão; quatro para (b), dois deles por achar a hipótese do sinal; três para (c), um por perceber que a linha a inserir muda.
:::

## Um roteiro de pesquisa que cabe em três semanas
**Pergunta.** Em um conjunto de consultas reais sobre tabelas com exclusão lógica, qual filtro falta mais: o da tabela principal ou o das tabelas juntadas? **Hipótese.** O das juntadas, porque a pessoa pensa na marca uma vez por consulta. **Dado.** Consultas de painéis da sua equipe, com autorização, sem copiar dados de clientes. **Método.** Um programa lista, para cada tabela da consulta, se há condição sobre a marca; outra pessoa confere à mão uma amostra de 30. **Teste.** Compare as duas proporções dentro da mesma consulta, e não entre consultas diferentes. **Ameaças.** Consultas geradas por ferramenta repetem o mesmo texto e contam várias vezes o mesmo erro; visões já filtradas parecem sem filtro. **O que faria a hipótese cair.** Proporções parecidas depois de retirar as consultas repetidas.

# lembrar
## O que está firme, o que foi medido e o que é leitura da aula
**Provado aqui.** Sem os filtros, o total só erra para mais quando os valores são positivos. Um clone apagado por tabela encontra o filtro que falta, para contagens sobre junções internas com cada tabela uma vez. Liberar crédito extra compensa, em um modelo de uma venda só, quando a chance de calote é menor que a margem.

**Documentado por quem faz o produto, lido em 30 de dezembro de 2026.** O filtro da marca em toda tabela da junção, as três colunas de modo no dicionário, a filial com tamanho de 2 a 12 posições. São páginas públicas da TOTVS no GitHub. A documentação oficial, o TDN, recusa a leitura automática, e não foi aberta para esta aula: confirme nela o que valer para a sua versão.

**Medido por outras pessoas, em outro contexto.** Condição ausente é um erro comum entre estudantes de SQL. Adequar bancos à lei europeia custou de 2 a 5 vezes em desempenho em três sistemas.

**Leitura da aula.** O modo de compartilhamento é uma decisão de política comercial. As fontes sobre poder e integração sustentam a ideia geral, e nenhuma mediu este caso.

## Perguntas em aberto
::: aberto Quem deveria avisar?
Brass e Goldberg esperavam em 2004 que os bancos passassem a emitir avisos para consultas suspeitas [@brass2004, p. 1]. Uma junção em que a tabela tem uma coluna `D_E_L_E_T_` e a consulta não a menciona é um caso fácil de reconhecer por máquina e difícil de perceber por gente. **Como investigar:** ligar um verificador desses por um mês em uma equipe e contar quantos avisos viraram conserto. **Ameaça:** a auditoria tem boas razões para consultar os apagados, e um aviso que sempre toca deixa de ser lido.
:::

::: aberto Quanto tempo uma linha marcada deve viver?
A marca adia uma decisão. Cedo demais, perde-se o rastro que a fiscalização pode pedir. Tarde demais, o dado pessoal fica além da finalidade. Sobre outra família de bancos, a obra da primeira passada mostra que o adiamento tem custo de espaço e de privacidade. Não encontramos, nesta busca, estudo que meça isso em ERPs. **O que mudaria a conclusão:** um levantamento que mostrasse que as linhas marcadas quase nunca são consultadas depois de certo prazo.
:::

## Para a segunda-feira
1. Escolha o painel que mais gente usa. Para cada tabela dele, procure a marca e a filial. Anote as que faltam.
2. Pergunte ao dicionário o modo de cada uma dessas tabelas e escreva ao lado, com a data.
3. Monte uma cópia de dez linhas e rode o clone apagado, um por tabela.
4. Procure `LEFT JOIN` seguido de filtro da tabela da direita no `WHERE`.
5. Descubra quem decidiu que a tabela de clientes é compartilhada ou não. Se ninguém souber, você achou uma decisão sem dono, e ela vale mais que os quatro itens anteriores.

Os próximos passos estão em [aula:protheusdic], para achar o modo e o campo de bloqueio, e em [aula:protheusextrair], para levar a marca junto quando os dados saem do ERP.
