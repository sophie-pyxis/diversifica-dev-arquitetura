# ideia
## Uma parte do programa está escrita em linhas de tabela
A primeira passada usou o dicionário como quem usa um índice de livro: para achar. Ele é mais do que isso. O guia da TOTVS afirma que parte do código-fonte do Protheus **está na forma de dicionário de dados** [@tdnguia]. Vale levar a frase ao pé da letra.

Quando alguém cria um campo pela ferramenta de configuração, nenhuma linha de código é escrita. Uma linha entra em `SX3`. Daí em diante, o campo aparece na tela, é gravado e é validado, porque o programa **lê** o dicionário para saber o que fazer. A documentação chama isso de modelo de dados **ativo**: a definição muda, e as telas acompanham [@tdndic].

A palavra tem história. Em 1980, o órgão de padrões do governo dos Estados Unidos publicou um guia sobre sistemas de dicionário de dados. Ele separava dois tipos [@fips76, p. 6-7].

| | Dicionário passivo | Dicionário ativo |
|---|---|---|
| Quem lê | pessoas | pessoas e programas |
| Se a descrição muda | nada acontece no sistema | o sistema muda junto |
| Se o sistema muda | a descrição fica errada, sem aviso | a mudança passou por ela |
| Exemplo de hoje | a planilha de campos da equipe | `SX2`, `SX3` e `SIX`, para os programas do Protheus |

Isso muda o tratamento que ele merece. Um erro na planilha passiva confunde uma pessoa. Um erro no dicionário ativo é **defeito de programa**. A alteração de uma linha de `SX3` pede o mesmo cuidado de uma alteração de código: revisão, teste, registro de quem fez.

::: definicao Dicionário ativo para quem
Um dicionário é **ativo em relação a um programa** quando esse programa obtém dele a definição dos dados, e de nenhum outro lugar. A definição é da aula, tirada do guia de 1980. Ela traz uma consequência: o mesmo dicionário pode ser ativo para um e passivo para outro.
:::

Para as telas do ERP, `SX3` é ativo. Para o relatório que lê o banco por fora, com os nomes dos campos digitados no texto da consulta, ele é passivo. Se um campo muda, a tela acompanha e o relatório quebra. **O problema desta aula mora nessa diferença.**

## Três catálogos descrevem a mesma tabela
Quem consulta o banco por fora encontra três descrições de `SF2990`, e cada uma responde a uma pergunta.

| Catálogo | Quem mantém | O que garante |
|---|---|---|
| O catálogo do banco de dados | o próprio banco | quais colunas **existem**, com o tipo físico |
| `SX2`, `SX3`, `SIX` e parentes | o Protheus e quem o configura | o que cada coluna **significa** e como a tela a usa |
| `TOP_FIELD` | o DBAccess, a camada entre o Protheus e o banco | como converter o texto gravado em data, número ou lógico |

O terceiro surpreende quem chega. O DBAccess guarda em `TOP_FIELD` os tipos que o banco não conhece, e a documentação avisa: se alguém alterar a tabela **direto no banco**, essa informação pode divergir da tabela física, e o sistema funciona mal [@tdnqueries]. Outra página diz que essas tabelas internas só devem ser mexidas pelo próprio DBAccess, e que a estrutura delas pode mudar sem aviso [@tdninternas].

Para a pergunta "a coluna existe?", quem manda é o banco. Para "o que ela quer dizer?", é o `SX3`. Quando os dois discordam, há um defeito a investigar, e a seção seguinte mostra um programa que faz essa busca.

```svg alt="Três catálogos sobre a tabela SF2990: SX3 diz o que significa, para as telas; TOP_FIELD, como converter, para o DBAccess; o banco, o que existe, para o relatório de fora" legenda="Leia cada linha da esquerda para a direita: o catálogo, a pergunta que ele responde e quem depende dele. Quem lê por fora só recebe a terceira linha e precisa buscar a primeira."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><rect x="14" y="14" width="166" height="50" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="26" y="35" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">SX3</text><text x="26" y="55" font-size="15" fill="#e6edf3" text-anchor="start">o que significa</text><text x="392" y="44" font-size="15" fill="#e6edf3" text-anchor="end">telas do ERP</text><path d="M184 39H244" stroke="#34d399" stroke-width="2.5"/><path d="M244 33l10 6l-10 6z" fill="#34d399"/><rect x="14" y="78" width="166" height="50" rx="9" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="26" y="99" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">TOP_FIELD</text><text x="26" y="119" font-size="15" fill="#e6edf3" text-anchor="start">como converter</text><text x="392" y="108" font-size="15" fill="#e6edf3" text-anchor="end">DBAccess</text><path d="M184 103H244" stroke="#facc15" stroke-width="2.5"/><path d="M244 97l10 6l-10 6z" fill="#facc15"/><rect x="14" y="142" width="166" height="50" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="26" y="163" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">banco</text><text x="26" y="183" font-size="15" fill="#e6edf3" text-anchor="start">o que existe</text><text x="392" y="172" font-size="15" fill="#e6edf3" text-anchor="end">relatório de fora</text><path d="M184 167H244" stroke="#6aaeff" stroke-width="2.5"/><path d="M244 161l10 6l-10 6z" fill="#6aaeff"/><path d="M97 194V214" stroke="#a9b7c6" stroke-width="2.5"/><rect x="14" y="214" width="372" height="48" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="244" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">SF2990: a tabela gravada</text><text x="200" y="280" font-size="15" fill="#a9b7c6" text-anchor="middle">três descrições, um objeto</text></svg>
```

## Duas letras no mesmo caderno: a do fornecedor e a da empresa
Para saber o que é padrão e o que é da casa, há duas pistas, e elas respondem a perguntas diferentes.

**O nome da tabela.** O material para desenvolvedores reserva à empresa as tabelas de prefixo `ZZ` e outras que começam por Z [@querybuilder]. A página do `SX2` cita também os prefixos `SZ` e `P` ao falar de tabelas customizadas [@tdnsx2]. Uma lista curta demais deixa tabela da empresa passar por padrão.

**A propriedade do campo.** Em `SX3`, `U` marca campo criado pela empresa. É a pista mais importante, porque muita customização mora **dentro** de tabela padrão. `A1_ZZROTA` está em `SA1`, ao lado dos campos do fornecedor. Quem lista só tabelas `ZZ` conclui que a empresa quase não mexeu no sistema, e erra.

A marca também falha. As regras de atualização preveem um campo que está como `U` no cliente e que, na realidade, é padrão da TOTVS [@tdnupd]. Isso acontece, por exemplo, quando a empresa criou à mão um campo que o fornecedor depois adotou. O dicionário registra quem **disse** ser dono. Em uma auditoria de customização, trate `U` como lista de partida, e não como resultado.

## Vizinhos com que ele é confundido
**Catálogo de dados.** O Goods, do Google, reúne metadados de bilhões de conjuntos de dados para que as pessoas os achem [@halevy2016]. Ele descreve depois, de fora. O dicionário do Protheus manda antes, de dentro.

**Contrato de dados.** O dicionário diz como a tabela **está**. Não promete como ela vai ficar. Uma promessa com versão e aviso é outro objeto, tratado em [aula:protheusrest].

**Glossário.** `F2_VALBRUT` é "valor bruto" em `X3_TITULO`. Se frete entra nesse bruto, o dicionário não responde. A regra mora em código, em parâmetro ou na cabeça de alguém.

A aula vizinha [aula:protheusfilial] cuida dos dois filtros que faltam em toda consulta desta, o de registro apagado e o de filial. A cópia dos dados para análise está em [aula:protheusextrair]. Aqui o assunto é o mapa.

# imagine
## O caderno do armarinho às vezes muda a gaveta
A imagem do caderno acerta em quase tudo: o código da gaveta não diz nada, e o caderno diz. Acerta também nos botões montados na hora, que são os campos virtuais.

Ela engana em um ponto importante. No armarinho, o caderno descreve, e as gavetas ficam onde estão. No Protheus, **escrever no caderno pode mover a gaveta**. Riscar uma linha e escrever outra, pela ferramenta certa, muda a tabela no banco. Riscar por fora da ferramenta deixa caderno e gaveta em desacordo. A documentação alerta que algumas mudanças só chegam ao banco quando são feitas pelo Configurador [@tdnsx3].

A comparação esconde ainda **quem escreve**. O caderno do armarinho tem uma letra só. O dicionário tem pelo menos duas: a do fornecedor, que o atualiza a cada versão, e a da empresa, que cria os seus campos. Às vezes as duas escrevem na mesma linha. A parte mais funda desta aula trata do que acontece então.

E a imagem esconde uma terceira pessoa: quem sabe por que aquela linha está lá. O caderno diz "ZZ1, rotas". Não diz que a rota 4 só existe às quintas.

# preveja
## Quatro palpites razoáveis que falham
**"Pelo nome, eu descubro o que é."** Experimente: `F2_DOC`, `F2_CLIENTE`, `F2_LOJA`. Fácil demais? Agora `F2_VALBRUT` e `F2_ZZOBS2`. O limite tem causa. O nome de campo no Protheus tem no máximo dez posições: prefixo da tabela, sublinhado e o que sobrar. Sobram **sete** letras quando a tabela começa com S, como em `E1_CLIENTE`, e **seis** nas demais, como em `PA1_CLIENT` [@tdnsx3]. Dez posições obrigam a abreviar.

**"Um assistente de IA entende essas siglas."** Entende em parte, e isso foi medido. Jiani Zhang e colegas montaram um teste em que o programa expande nomes de coluna abreviados, com 9.218 pares conferidos por pessoas. Um modelo treinado para a tarefa chegou perto do desempenho humano. Nos exemplos mais difíceis, o melhor acertou 54,7% [@zhang2023, p. 13277].

Kyle Luoma e Arun Kumar foram ao efeito na consulta. Juntaram nove bancos reais, e um deles é um **ERP**: a base de demonstração do SAP Business One, com 2.588 tabelas e 90.477 colunas [@luoma2025, p. 9]. Foi o banco de nomes menos naturais do conjunto: só 24% dos identificadores eram palavras claras [@luoma2025, p. 19]. Trocar os nomes por versões mais legíveis melhorou, em todos os modelos testados, a escolha das tabelas e colunas certas naquele banco. No conjunto dos bancos, tornar os nomes ainda mais obscuros derrubou essa escolha em cerca de 20% [@luoma2025, p. 18].

O estudo tem limites que os autores declaram: nove bancos, correlações de fracas a moderadas e modelos que envelhecem depressa [@luoma2025, p. 22]. Ele não testou o Protheus. A lição que se aproveita é prática: antes de pedir uma consulta a um assistente, entregue a ele as linhas de `SX3` daquelas tabelas. **O dicionário é a tradução que falta.**

**"O banco me diz como as tabelas se ligam."** Em muitos sistemas, a ligação está declarada como chave estrangeira, uma regra do banco. No Protheus, não. A página sobre `SX9` explica: como o produto roda em vários bancos, a integridade entre tabelas é definida **na aplicação**, e não é preciso criar a regra no banco [@tdnsx9]. Quem abre o banco procurando setas entre `SF2` e `SA1` não encontra nenhuma. Elas estão em linhas de `SX9`.

**"Data é data, e valor é valor."** Segundo a documentação do DBAccess, um campo de data é gravado como texto de oito dígitos, e um numérico, como ponto flutuante [@tdnqueries]. A página é de 2017. Confirme no catálogo do seu banco antes de confiar, inclusive nesta frase.

## Um palpite para fazer antes de rodar
A próxima seção compara dicionário e banco em uma tabela pequena. Há sete nomes no total, somando os dois lados. Quantos você espera que estejam **nos dois**?

Escreva o número. A maioria das pessoas que conhece o próprio sistema responde "todos, menos os virtuais". É a resposta que faz ninguém procurar.

# rodar
## Compare o que está descrito com o que existe
A consulta junta o dicionário com o catálogo do próprio banco. O `FULL JOIN` mantém as linhas dos dois lados, inclusive as que não têm par. Os dados são inventados, e o DuckDB faz o papel do banco.

```sql rodar
CREATE TABLE SX3 (campo VARCHAR, tipo VARCHAR, contexto VARCHAR);
INSERT INTO SX3 VALUES
  ('F2_DOC', 'C', 'R'), ('F2_EMISSAO', 'D', ''),
  ('F2_VALBRUT', 'N', 'R'), ('F2_ZZNOME', 'C', 'V'),
  ('F2_ZZPESO', 'N', 'R');
CREATE TABLE SF2990 (F2_DOC VARCHAR, F2_EMISSAO VARCHAR,
  F2_VALBRUT DOUBLE, F2_ZZCARGA VARCHAR, D_E_L_E_T_ VARCHAR);

WITH banco AS (
  SELECT column_name AS campo, data_type AS fisico
  FROM information_schema.columns
  WHERE table_name = 'SF2990'
)
SELECT coalesce(d.campo, b.campo) AS campo,
       d.tipo, d.contexto, b.fisico,
       CASE
         WHEN b.campo LIKE '%\_' ESCAPE '\' THEN 'controle'
         WHEN d.campo IS NULL THEN 'só no banco'
         WHEN d.contexto = 'V' THEN 'só na tela'
         WHEN b.campo IS NULL THEN 'só no dicionário'
         ELSE 'nos dois' END AS onde
FROM SX3 AS d FULL JOIN banco AS b ON b.campo = d.campo
ORDER BY onde, campo;
```

Só **três** dos sete nomes estão nos dois lados. As outras quatro linhas são quatro histórias diferentes.

- `D_E_L_E_T_` é campo de controle, criado pelo DBAccess em toda tabela [@tdnqueries]. A ausência dele no dicionário é esperada. A próxima aula depende dele.
- `F2_ZZNOME` é virtual. Também é esperado.
- `F2_ZZPESO` está descrito e não existe. Alguém criou a linha, e a mudança não chegou ao banco. Uma tela que tente gravar esse campo vai falhar.
- `F2_ZZCARGA` existe e não está descrito. Pode ser sobra de um campo apagado do dicionário, ou coluna criada direto no banco. Tem conteúdo que nenhuma tela mostra.

Repare em `F2_EMISSAO`: o contexto está em branco, e mesmo assim o campo é real. Branco quer dizer real [@tdnsx3]. Uma consulta que filtrasse por `contexto = 'R'` perderia o campo sem avisar. O filtro correto é `contexto <> 'V'`, com cuidado para o valor nulo, se o banco o permitir.

Essas quatro classes esgotam as possibilidades. Seja $B$ o conjunto das colunas do banco e $R$ o dos campos reais do dicionário. O estado saudável é $B = R \cup C$, em que $C$ são os campos de controle. Todo desvio cai em $R \setminus B$, descrito sem existir, ou em $B \setminus (R \cup C)$, existente sem descrição. Dois conjuntos, duas perguntas, e nenhum terceiro caso.

::: experimento Procure as quatro classes no seu banco
Você não precisa de um ERP. Pegue qualquer sistema com uma descrição ao lado: um modelo em Python com as suas tabelas, uma planilha de campos, a documentação de uma API. Extraia os nomes dos dois lados e faça a mesma junção completa.

Antes de rodar, escreva quantos desvios espera. Depois classifique cada um: controle, só na tela, só na descrição, só no banco. Se der zero nas duas últimas, troque um nome de propósito e rode de novo. Uma comparação que nunca acusou nada pode estar certa, ou pode estar comparando a coisa errada. **Teste o alarme antes de confiar no silêncio dele.**
:::

## As outras perguntas que o dicionário responde
A primeira passada apresentou três tabelas. O guia lista catorze [@tdndic]. Cinco delas mudam a vida de quem consulta.

| Pergunta | Tabela | Coluna que responde |
|---|---|---|
| Que tabela é esta, e ela é dividida por filial? | `SX2` | `X2_NOME`, `X2_MODO` |
| O campo existe, e o que os valores `F` ou `L` querem dizer? | `SX3` | `X3_CONTEXT`, `X3_CBOX` |
| Com que outra tabela ela se liga? | `SX9` | `X9_EXPDOM`, `X9_EXPCDOM` |
| Quem preenche este campo sozinho? | `SX7` | `X7_CDOMIN`, `X7_REGRA` |
| Mudar o tamanho deste código afeta quem mais? | `SXG` | o grupo em `X3_GRPSXG` |

As colunas estão na referência pública da TOTVS [@colunas]. A última linha é a menos conhecida e a de maior alcance. Campos de tabelas diferentes podem pertencer a um mesmo **grupo**. Quando o tamanho do código de produto muda no grupo, todos os campos dele mudam juntos, inclusive os que a empresa criou e colocou lá [@tdnsx3]. É uma ideia elegante para quem está dentro. Para o arquivo de largura fixa que a transportadora recebe, é uma quebra que chega de surpresa.

## O dicionário pode escrever a consulta por você
Se as ligações estão em linhas de tabela, um programa pode transformá-las em SQL. É a ideia do dicionário ativo, aplicada a quem lê de fora: em vez de digitar a junção, você a **deriva**. O programa usa três linhas inventadas de `SX9`.

```python rodar
SX2 = {"SF2": "SF2990", "SA1": "SA1990", "ZZ1": "ZZ1990"}
SX9 = [
    ("SA1", "SF2", "A1_COD+A1_LOJA", "F2_CLIENTE+F2_LOJA"),
    ("ZZ1", "SA1", "ZZ1_ROTA", "A1_ZZROTA"),
    ("SA1", "SF2", "A1_COD+A1_LOJA", "STRZERO(F2_X,6)"),
]
CAMPOS = {"A1_COD", "A1_LOJA", "A1_ZZROTA", "ZZ1_ROTA", "F2_CLIENTE", "F2_LOJA"}


def ligacao(dom, cdom, e_dom, e_cdom):
    a, b = e_dom.split("+"), e_cdom.split("+")
    if len(a) != len(b) or not set(a + b) <= CAMPOS:
        return f"-- {cdom} e {dom}: leia à mão: {e_cdom}"
    pares = " AND ".join(f"{dom}.{x} = {cdom}.{y}" for x, y in zip(a, b))
    return f"JOIN {SX2[dom]} AS {dom}\n  ON {pares}"


print("SELECT ...\nFROM", SX2["SF2"], "AS SF2")
for linha in SX9:
    print(ligacao(*linha))
```

A primeira junção saiu inteira, com cliente **e** loja. Quem escreve à mão costuma esquecer a loja, e a primeira passada mostrou o que acontece. A segunda leva do cliente à rota, uma tabela da empresa.

A terceira é o motivo de não automatizar tudo. A documentação diz que as colunas de `SX9` guardam **expressões** na linguagem do ERP [@tdnsx9]. Muitas são só nomes de campo unidos por `+`. Algumas chamam funções, e o texto delas não é SQL. O programa reconhece que não sabe e devolve a linha para uma pessoa. Um gerador que tentasse adivinhar produziria uma consulta que roda e liga as coisas erradas.

Há ainda o que a linha não diz. O gerador precisa de dois filtros que não estão em `SX9`, e trata toda ligação como se fosse certa. Ele escreve o **rascunho**. A cardinalidade, em `X9_LIGDOM` e `X9_LIGCDOM`, avisa quando a junção multiplica linhas: de 1 para N, a soma do lado 1 se repete N vezes.

## Uma tabela que guarda cem listas
`SX5` é a tabela das listas genéricas: estados, tipos de documento, condições. Em vez de uma tabela para cada lista curta, o Protheus guarda todas juntas. Duas colunas formam a chave: `X5_TABELA` diz **qual lista**, e `X5_CHAVE`, qual item [@colunas].

A economia é real, e o erro que ela convida também. Quem junta só por `X5_CHAVE` encontra o item `01` da lista de estados e o `01` de todas as outras. Se 40 listas têm um item `01`, cada nota vira 40 linhas, e o total sai 40 vezes maior. A regra: **em tabela genérica, a lista faz parte da chave.** O número da lista costuma aparecer dentro da validação do campo, em `X3_VALID`. A própria documentação traz o exemplo de um campo de estado validado na lista 12 [@tdnsx3].

## Achar a ligação quando ninguém a escreveu
O `SX9` pode não ter a ligação de uma tabela criada pela empresa. Resta olhar os dados. A ideia tem nome: **dependência de inclusão**. Se todo valor da coluna $X$ aparece na coluna $Y$, escreve-se $X \subseteq Y$, e isso é uma pista de que $X$ aponta para $Y$.

A teoria é de 1982. Marco Antonio Casanova, Ronald Fagin e Christos Papadimitriou estudaram essas dependências e deram regras completas para deduzir umas das outras [@casanova1982]. Jana Bauckmann e colegas trataram do lado prático: em projetos de integração com fontes sem documentação, a inclusão é uma base excelente para **adivinhar** chaves estrangeiras. Eles mostram também que SQL é uma ferramenta ruim para procurá-las em massa [@bauckmann2006]. Lemos os dois resumos.

```python rodar
from itertools import permutations

clientes = [("000001", "01"), ("000001", "02"), ("000002", "01"), ("000003", "01")]
notas = [("000001", "02"), ("000002", "01"), ("000003", "02"), ("000001", "01")]
rotas = ["01", "02", "03", "04"]

colunas = {
    "A1_COD": {c for c, _ in clientes},
    "A1_LOJA": {f for _, f in clientes},
    "F2_CLIENTE": {c for c, _ in notas},
    "F2_LOJA": {f for _, f in notas},
    "ZZ1_ROTA": set(rotas),
}


def candidatas():
    for a, b in permutations(colunas, 2):
        if colunas[a] <= colunas[b]:
            yield a, b


for a, b in candidatas():
    print(f"{a:<10} cabe em {b}")

orfas = sorted(set(notas) - set(clientes))
print("pares de nota sem cliente:", orfas)
```

São seis inclusões entre cinco colunas, e só duas fazem sentido como ligação de nota para cliente. As outras são coincidência ou estão de cabeça para baixo. `F2_LOJA` cabe em `ZZ1_ROTA` porque as duas usam `01` e `02`. Uma ferramenta apressada diria que toda nota tem uma rota.

A última linha é a que paga o esforço. Coluna por coluna, tudo cabe. O **par** `('000003', '02')` não existe no cadastro. Há uma nota para uma loja que ninguém cadastrou. A checagem por coluna não a vê. Meihui Zhang e colegas trabalharam justamente na descoberta de chaves com várias colunas, notando que os trabalhos anteriores se concentravam em uma só [@zhang2010].

::: teorema Quando a coincidência é provável
Seja um domínio com $N$ valores possíveis, dos quais $M$ aparecem na coluna de referência. Uma coluna sem relação com ela, com $k \le M$ valores distintos sorteados do mesmo domínio, cabe inteira na referência com probabilidade $\binom{M}{k}/\binom{N}{k} \le (M/N)^k$.
:::
::: demonstracao
Há $\binom{N}{k}$ conjuntos possíveis de $k$ valores, igualmente prováveis, e $\binom{M}{k}$ deles ficam dentro dos $M$ da referência. A razão é $\prod_{i=0}^{k-1} \frac{M-i}{N-i}$. Como $M \le N$, cada fator satisfaz $\frac{M-i}{N-i} \le \frac{M}{N}$: multiplicando em cruz, $N(M-i) \le M(N-i)$ equivale a $iM \le iN$. O produto de $k$ fatores é no máximo $(M/N)^k$.
:::

Use os dois extremos. Um código de cliente de seis dígitos tem um milhão de valores possíveis. Se 2.000 estão em uso, uma coluna alheia com três valores cabe por acaso com chance de 8 em um bilhão. Um código de **loja** que só varia de `01` a `06`, com cinco desses valores no cadastro, aceita dois valores quaisquer com chance de 67%. **Código longo prova. Código curto coincide.** Por isso a busca por ligações começa pelas colunas de muitos valores, e a loja só entra acompanhada.

::: limite Zero exceções não é uma prova
Jean-Luc Hainaut, que passou décadas recuperando a estrutura de bancos sem documentação, dá uma tabela para ler o resultado dessa checagem. Sem nenhuma exceção: pode ser uma ligação, ou um acidente que amanhã se desfaz. Com poucas: pode não ser ligação, pode ser ligação com dados errados, ou ligação que só vale sob uma condição. Com muitas: não é, ou é condicional [@hainaut2002, seção 5.5]. A contagem faz a pergunta. Quem responde é o programa que grava, a tela ou uma pessoa.
:::

# linhas
## `X2_ARQUIVO`: duas páginas oficiais explicam o final do nome de dois modos
A primeira passada disse para ler o nome físico em `X2_ARQUIVO`, e não montá-lo. Há uma razão a mais, que aparece ao comparar a documentação com ela mesma.

A página do `SX2` descreve o padrão como a chave da tabela, mais o **código da unidade de negócio**, mais o caractere zero [@tdnsx2]. O material para desenvolvedores da mesma TOTVS descreve o final como o código da **empresa** seguido de um zero de preenchimento da filial, e dá `SA1010` como exemplo [@querybuilder]. As duas descrições produzem o mesmo nome em uma instalação simples. Em um grupo com várias empresas e unidades, podem não produzir.

Não é preciso decidir quem tem razão. O nome está gravado em uma coluna. **Ler um valor é melhor do que deduzi-lo de uma regra**, sobretudo quando a regra tem duas versões.

A própria tabela do dicionário tem um nome a descobrir. O material de 2026 manda consultar `sx3` sem final, em minúsculas, e avisa que a versão com final, como `sx3t10`, **não** deve ser usada [@skilldic]. Isso vale para a ferramenta daquele material. No seu banco, liste as tabelas cujo nome começa com `SX` antes de copiar qualquer consulta, inclusive as desta aula.

## `X3_CAMPO` e o filtro que precisa de aparo
Os códigos ficam em colunas de tamanho fixo, com espaços à direita. O material da TOTVS manda usar `TRIM()` ao comparar textos do dicionário, porque sem isso a consulta pode voltar vazia [@skillsql].

No dicionário, que é pequeno, o aparo não pesa. Em uma tabela de milhões de notas, pesa. Aplicar uma função à coluna costuma impedir que o banco use o índice daquela coluna, como explica [aula:indice]. A saída é aparar **o valor que você procura**, ou completá-lo com espaços, e deixar a coluna em paz. Essa recomendação é da aula: verifique o plano de execução no seu banco.

## `X3_TIPO`: a letra do dicionário e o que o banco guarda
| Letra | O que a tela mostra | Como a documentação diz que é gravado |
|---|---|---|
| `C` | texto | texto |
| `N` | número com casas decimais | ponto flutuante de 8 bytes, segundo a nossa leitura |
| `D` | data | texto de 8 posições |
| `L` | sim ou não | texto de 1 posição |
| `M` | texto longo | objeto grande |

A tabela vem da página sobre consultas [@tdnqueries]. Na linha do número, a página fala em ponto flutuante "de 8 dígitos" e explica que é forma binária e cabe muito mais do que 8 algarismos. Lemos isso como 8 bytes, e a interpretação é nossa.

Duas consequências aparecem em relatório. A data em texto ordena certo quando está no formato ano, mês, dia, e não aceita conta: "trinta dias depois" exige conversão. E dinheiro em ponto flutuante faz a soma errar no último centavo.

```sql rodar
CREATE TABLE item (texto VARCHAR, flutua DOUBLE,
                   exato DECIMAL(10, 2));
INSERT INTO item
  SELECT '20261230', 0.10, 0.10 FROM range(10);

SELECT sum(flutua) = 1.0 AS flutuante_fecha,
       sum(exato) = 1.0 AS decimal_fecha,
       round(sum(flutua), 2) = 1.0 AS arredondado_fecha,
       typeof(max(texto)) AS tipo_da_data
FROM item;
```

Dez parcelas de dez centavos **não** somam um real em ponto flutuante, e somam em decimal. Comparar totais com igualdade, no relatório do fechamento, produz diferenças que não existem. Arredonde ao centavo depois da soma, ou converta para decimal na leitura. Quem reconcilia com o ERP precisa combinar **em que passo** se arredonda.

## `X3_CONTEXT`: por que alguém criaria um campo que não existe
O campo virtual parece um capricho e é uma boa decisão de projeto. A documentação dá o motivo: mostrar o nome do cliente ao lado do código, **sem** gravar o nome outra vez em cada nota, evitando redundância [@tdnsx3]. É normalização com conforto. Se o nome mudar no cadastro, a tela mostra o novo.

E aí está a pergunta que o faturamento vai fazer. Uma nota de março, vista em dezembro, mostra que nome? O de dezembro. Quando a lei ou o contrato exigem o nome do dia da emissão, o campo virtual não serve, e alguém precisa ter gravado a cópia. **Virtual responde "agora". Gravado responde "naquele dia".** A diferença entre os dois é a mesma que aparece em [aula:erpcrm], entre o cadastro e o documento.

Um detalhe para quem importa dados: o valor de um campo virtual nasce de uma função, guardada em `X3_RELACAO` ou em `X3_INIBRW` [@tdnsx3]. Se o relatório precisa repetir o cálculo, a receita está lá, na linguagem do ERP. Copiar a receita para o SQL cria uma segunda versão da regra, que vai envelhecer sozinha.

## Colunas que não se leem como texto
Nem toda coluna do dicionário diz o que parece. `X3_USADO`, `X3_RESERV` e `X3_OBRIGAT` guardam códigos internos, e a referência manda interpretá-los com funções próprias do ERP: `X3Uso`, `X3Reserv` e `X3Obrigat` [@colunas]. Quem está de fora não tem essas funções.

O mesmo material traz uma consulta pronta que lista como obrigatórios os campos com `X3_OBRIGAT` preenchido [@skillsql]. É uma aproximação útil, e não a definição. Trate o resultado como hipótese e confira dois campos na tela. Se a tela aceitar gravar sem um deles, a sua leitura está incompleta.

Já as colunas de título são generosas: há título e descrição em português, espanhol e inglês [@tdnsx3]. Um relatório para a matriz de fora pode puxar os nomes de `X3_TITENG`, em vez de uma tradução feita às pressas. Veja antes se estão preenchidos nos campos da empresa. Costumam ser os esquecidos, e a frase é experiência de ofício, sem estudo por trás.

## `X3_NIVEL`: o campo escondido na tela está aberto no banco
O dicionário tem uma coluna de nível. Ao montar a tela, o Protheus compara o nível do campo com o do usuário, e algumas pessoas veem campos que outras não veem [@tdnsx3].

Repare em **quem** faz a comparação: o programa que monta a tela. Uma consulta em SQL não passa por ele. A inferência é da aula, e é desconfortável: a permissão de leitura no banco pode mostrar, a uma analista de dados, o salário ou o limite de crédito que o ERP esconde de quase todos.

```svg alt="A usuária chega à tabela pela tela e passa por um cadeado, X3_NIVEL; o relatório por SQL chega direto ao campo crédito" legenda="Siga os dois caminhos até a tabela. O de cima passa pela comparação de nível. O de baixo, não. É uma inferência da aula sobre onde a verificação acontece."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="14" y="28" width="120" height="56" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="74" y="52" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">usuária</text><text x="74" y="72" font-size="15" fill="#e6edf3" text-anchor="middle">pela tela</text><rect x="14" y="150" width="120" height="56" rx="9" fill="#3a1f2c" stroke="#fb8b8b" stroke-width="2"/><text x="74" y="174" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">relatório</text><text x="74" y="194" font-size="15" fill="#e6edf3" text-anchor="middle">por SQL</text><rect x="284" y="28" width="102" height="178" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="335" y="58" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">SA1990</text><rect x="296" y="76" width="78" height="30" rx="5" fill="#17202c"/><text x="335" y="96" font-size="15" fill="#e6edf3" text-anchor="middle">nome</text><rect x="296" y="116" width="78" height="30" rx="5" fill="#17202c"/><text x="335" y="136" font-size="15" fill="#e6edf3" text-anchor="middle">rota</text><rect x="296" y="156" width="78" height="30" rx="5" fill="#3a3214"/><text x="335" y="176" font-size="15" fill="#facc15" text-anchor="middle">crédito</text><path d="M136 56H186" stroke="#34d399" stroke-width="3"/><path d="M222 56H280" stroke="#34d399" stroke-width="3" stroke-dasharray="6 5"/><path d="M280 50l10 6l-10 6z" fill="#34d399" transform="translate(-8 0)"/><rect x="186" y="30" width="36" height="52" rx="9" fill="#3a3214" stroke="#facc15" stroke-width="2"/><path d="M196 54V47a8 8 0 0 1 16 0V54" fill="none" stroke="#facc15" stroke-width="3"/><rect x="194" y="54" width="20" height="16" rx="3" fill="#facc15"/><text x="204" y="104" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">X3_NIVEL</text><path d="M136 178H280" stroke="#fb8b8b" stroke-width="3"/><path d="M272 172l10 6l-10 6z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.4s" repeatCount="indefinite" path="M136 178H276"/></circle><text x="206" y="166" font-size="15" fill="#fb8b8b" text-anchor="middle">sem cadeado</text><text x="200" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">o cadeado fica na tela, e não na tabela</text></svg>
```

O cuidado tem três partes. Antes de publicar, compare o nível de cada campo usado com o público do relatório. Peça ao time de segurança uma visão sem os campos de nível alto, em vez de acesso à tabela inteira. E escreva na ficha da consulta que campos restritos ela lê. O dicionário **não** marca dado pessoal: nenhuma das colunas que lemos na referência serve para isso [@colunas]. Quem sabe é a pessoa que responde por proteção de dados, e a conversa com ela vem antes da consulta.

## `X3_TRIGGER` e `SX7`: o valor que ninguém digitou
Um campo com `S` em `X3_TRIGGER` dispara regras quando é preenchido. Elas estão em `SX7`: campo de origem, expressão, campo de destino, condição [@colunas]. A pessoa digita o cliente, e a condição de pagamento aparece sozinha.

Para quem analisa, isso muda a interpretação. "Todas as notas têm condição 30 dias" pode ser uma preferência dos clientes, ou o efeito de um gatilho que ninguém corrige. Antes de concluir algo sobre o comportamento das pessoas, veja se o campo é preenchido **por** elas.

Para quem grava, o aviso é mais duro. O material da TOTVS registra que a escrita direta por SQL **não** dispara as validações e os gatilhos do dicionário [@querybuilder]. Uma carga feita por fora deixa o registro com aparência de completo e sem os campos que os gatilhos preencheriam. É um dos motivos de esta aula tratar só de leitura.

## `SX6`: a regra que não está no dado
Às vezes o valor está certo, o campo está certo, e o número não fecha com o do ERP. A regra pode morar em um **parâmetro**. `SX6` guarda os parâmetros do sistema, com nomes que começam por `MV_`, tipo, descrição e conteúdo, e uma coluna de filial [@colunas].

Um parâmetro pode dizer com quantas casas arredondar, que tipo de nota entra em um cálculo ou que data vale como fechamento. Mudar um deles altera o resultado de uma rotina **sem tocar em nenhum campo**. Se o seu relatório repete uma conta do ERP, anote que parâmetros a conta usa, com o valor lido e a data. E copie `SX6` junto com o resto: é ali que mora a resposta para "por que mudou, se ninguém mexeu na consulta?".

## `SIX`: a chave é uma expressão, e a ordem manda
A coluna `CHAVE` lista campos separados por `+`. A primeira passada mostrou que o cliente era o segundo da lista. O caso geral: um índice ordenado por filial, cliente e loja ajuda quem informa filial; ajuda mais quem informa filial e cliente; e ajuda pouco quem informa só a loja. A demonstração está em [aula:indice].

O dicionário acrescenta uma informação que o banco não dá: **para que** o índice foi criado, em `DESCRICAO`, e se é do sistema ou da empresa, em `PROPRI` [@colunas]. Um índice da empresa sem descrição é um pedido de conversa com quem o criou.

## Sete consultas antes da primeira
Quem recebe a tarefa "faça um relatório de notas" pode gastar vinte minutos assim, na ordem:

1. Procure a palavra em `X2_NOME` e em `X3_TITULO`. Anote as tabelas candidatas.
2. Leia `X2_UNICO`, a chave única da tabela, e `X2_MODO`, o compartilhamento.
3. Liste os campos **reais**, com título, tipo e tamanho.
4. Leia `X3_CBOX` dos campos de uma letra. É ali que `F` vira "consumidor final" [@tdnsx3].
5. Procure a tabela dos dois lados do `SX9`.
6. Veja os índices, e se o seu filtro começa pelo começo de um deles.
7. Compare com o catálogo do banco e guarde a diferença com a data.

O passo 4 evita a vergonha mais comum: uma coluna de letras no relatório da diretoria, com legenda inventada.

Dentro do ERP, o caminho é outro. O material de 2026 proíbe abrir `SIX`, `SX2` e `SX3` diretamente no código, e indica funções próprias, como `RetSqlName` e `FWSX3Util` [@querybuilder]. A classe `FWSX3Util` devolve a lista de campos de uma tabela, com a opção de deixar os virtuais de fora [@tdnfwsx3]. A leitura por SQL desta aula é para quem está **fora**, com permissão de leitura, e nunca para gravar.

# quebre
## Quando as duas partes escrevem na mesma linha
A empresa mudou o título de um campo. Seis meses depois, a versão nova do ERP traz outro título para o mesmo campo. Qual fica?

A TOTVS publica as regras, coluna por coluna, para a ferramenta que atualiza o `SX3`. A regra geral respeita quem usa: o que o cliente pode modificar não é sobreposto, com exceções [@tdnupd]. Campo **novo** entra inteiro. Para campo que já existe, três famílias de regra dão conta do essencial.

| Colunas, por exemplo | Regra padrão |
|---|---|
| `X3_TIPO`, `X3_VALID` | o pacote sempre atualiza |
| `X3_CBOX`, `X3_WHEN` | o pacote atualiza se trouxer conteúdo; valor vazio não apaga o que existe |
| `X3_RELACAO`, `X3_VLDUSER` | o pacote só preenche se o destino estiver vazio |

O programa imita as duas últimas famílias e acrescenta uma terceira ideia, a **fusão em três vias**. Cada caso tem três valores: a base, que é o original do fornecedor; o valor do cliente; e o do pacote novo.

```python rodar
def empresa_vence(cliente, novo):
    return cliente if cliente else novo


def pacote_vence(cliente, novo):
    return novo if novo else cliente


def tres_vias(base, cliente, novo):
    if cliente == base:
        return novo
    if novo == base or novo == cliente:
        return cliente
    return "CONFLITO"


# propriedade: (base, cliente, pacote novo)
casos = {
    "só o pacote mudou": ("A", "A", "N"),
    "só a empresa mudou": ("A", "E", "A"),
    "a empresa apagou": ("A", "", "A"),
    "os dois mudaram": ("A", "E", "N"),
    "mesma mudança": ("A", "N", "N"),
}
print(f"{'caso':<19} empresa  pacote   três vias")
for nome, (base, cliente, novo) in casos.items():
    r = [empresa_vence(cliente, novo), pacote_vence(cliente, novo), tres_vias(base, cliente, novo)]
    a, b, c = (x or "(vazio)" for x in r)
    print(f"{nome:<19} {a:<8} {b:<8} {c}")
```

Leia as duas primeiras linhas da saída. "Empresa vence" preserva o que a empresa fez, e perde a melhoria que ninguém tinha tocado. "Pacote vence" traz a melhoria, e apaga o trabalho da empresa. Na terceira linha, a empresa tinha **apagado** um valor de propósito, e as duas regras o trazem de volta. Nenhuma das duas acerta tudo, e isso não é descuido de quem as escreveu.

::: teorema Duas vias não são suficientes
Nenhuma regra que olhe só para o valor do cliente e o valor do pacote consegue, ao mesmo tempo, (1) manter a mudança quando só a empresa mudou e (2) aplicar a novidade quando só o pacote mudou.
:::
::: demonstracao
Tome dois valores diferentes, $x$ e $y$. No mundo 1, a base era $y$, a empresa mudou para $x$ e o pacote manteve $y$. A exigência (1) pede o resultado $x$. No mundo 2, a base era $x$, a empresa não mexeu e o pacote trouxe $y$. A exigência (2) pede $y$. Nos dois mundos, a regra recebe a mesma entrada: cliente $x$, pacote $y$. Ela daria a mesma resposta nos dois, e as respostas pedidas são diferentes. Logo, não existe tal regra.
:::

Falta uma informação, e nenhum esforço a substitui: **o que era antes**. A documentação da TOTVS conta exatamente essa descoberta. No modelo antigo, a ferramenta não sabia se o cliente havia mesmo alterado uma propriedade que ele **podia** alterar. A solução foi baixar o dicionário padrão da versão atual do cliente, comparar e registrar o que ele de fato mudou [@tdnref]. É o dicionário de referência: a base que faltava. Com ele processado, a regra de várias colunas passa a ser "se o cliente não alterou, atualiza" [@tdnupd]. E a partir da versão 12.1.2410 ele é obrigatório para atualizar [@tdnupgrade].

```svg alt="A base A se divide em empresa E e pacote N, que se encontram em um conflito" legenda="Os dois lados saíram do mesmo valor. A base é o que permite ver que ambos mudaram, e a resposta final fica para uma pessoa."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><rect x="140" y="12" width="120" height="46" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="32" font-size="15" fill="#a9b7c6" text-anchor="middle">base</text><text x="200" y="51" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">A</text><rect x="20" y="104" width="130" height="46" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="85" y="124" font-size="15" fill="#34d399" text-anchor="middle">empresa</text><text x="85" y="143" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">E</text><rect x="250" y="104" width="130" height="46" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="315" y="124" font-size="15" fill="#6aaeff" text-anchor="middle">pacote</text><text x="315" y="143" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">N</text><path d="M168 60L104 102M232 60L296 102" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><text x="112" y="84" font-size="15" fill="#a9b7c6" text-anchor="end">mudou</text><text x="288" y="84" font-size="15" fill="#a9b7c6" text-anchor="start">mudou</text><path d="M85 152V182H315V152M200 182V204" stroke="#facc15" stroke-width="2.5" fill="none"/><rect x="120" y="204" width="160" height="40" rx="9" fill="#3a3214" stroke="#facc15" stroke-width="2"/><text x="200" y="230" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">conflito</text><text x="200" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">sem a base, não se sabe quem mudou</text></svg>
```

### Mesmo com três vias, sobra um caso para gente
Quando os dois mudaram, para valores diferentes, a base não resolve. O programa escreve CONFLITO. A regra da TOTVS decide a favor do cliente. As duas escolhas são legítimas, e a segunda tem um custo silencioso: a novidade do fornecedor não entrou, e talvez ninguém saiba.

Comparar três versões é um problema estudado. Sanjeev Khanna, Keshav Kunal e Benjamin Pierce examinaram o `diff3`, ferramenta clássica de fusão de textos, e mostraram que intuições naturais sobre ele são **falsas** em geral. Rodar a fusão duas vezes, por exemplo, pode dar um resultado diferente de rodar uma [@khanna2007, p. 493]. Em textos, parte da dificuldade é alinhar as linhas. No dicionário, a chave faz esse trabalho: `X3_CAMPO` diz qual linha é qual. É um caso mais simples do que o deles, e o conflito verdadeiro continua lá.

### Duas páginas oficiais, dois passados
Uma nota sobre fonte. A página do dicionário de referência usa como exemplo a coluna `X3_F3` e diz que, no modelo antigo, ela **não** seria sobreposta [@tdnref]. A página das regras lista a mesma coluna entre as que o pacote atualiza quando traz conteúdo [@tdnupd]. As duas não combinam sobre o passado. Pode ser mudança no tempo, ou exceção que não achamos. Lemos ambas em 30 de dezembro de 2026. Para uma coluna que importa, o teste em ambiente de homologação vale mais do que a leitura, e a própria TOTVS recomenda atualizar ali primeiro [@tdnupgrade].

### A idade de cada página também é informação
| O que ela sustenta nesta aula | Última alteração declarada |
|---|---|
| Dicionário ativo e ligações em `SX9` | 2012 |
| Tipos gravados e `TOP_FIELD` | 2017 |
| Colunas de `SX3` | 2023 |
| Colunas de `SX2` | 2025 |
| Regras de atualização e versões | 2026 |

Página antiga não é página errada. O desenho geral do dicionário mudou pouco, e o texto de 2012 ainda combina com o material de 2026. O que envelhece primeiro é o detalhe físico: onde o dicionário fica, como um tipo é gravado, qual versão exige o quê. Antes, ele ficava em arquivos no servidor. Desde a versão 12.1.2210, fica obrigatoriamente no banco [@tdnupgrade]. Use a idade para decidir **o que testar**: conceito de página antiga, leia; detalhe físico de página antiga, confira no seu ambiente.

## A linha repetida que ninguém via
Durante muitos anos, o dicionário aceitou duas linhas para o mesmo campo. A partir da versão 12.1.2210, `SX2` e `SX3` passaram a ter chave única, e a TOTVS recomenda procurar duplicidades antes de atualizar. Desde a 12.1.2410, repetição em `SX5` ou `SX6` impede o fim da atualização [@tdnupgrade].

Para quem consulta por fora, a duplicidade tinha um efeito traiçoeiro. A junção entre `SX2` e `SX3` devolvia o campo duas vezes, e uma soma feita em cima dela dobrava. Nenhum erro aparecia. A defesa é uma linha: conte os campos distintos e compare com a contagem simples **antes** de juntar.

## Por que a regra saiu do banco, e o que se perdeu
Deixar a integridade na aplicação é uma escolha com motivo: um produto que roda em PostgreSQL, SQL Server e Oracle evita depender das diferenças entre eles. A escolha também é comum fora dos ERPs.

Panos Vassiliadis e colegas olharam a história de seis projetos abertos que usavam chaves estrangeiras. Os seis eram os **únicos** com chaves em uma coleção maior. Em dois deles, sistemas de publicação de conteúdo, as chaves foram sumindo até não restar nenhuma. Em um, os comentários do código contam o motivo: davam trabalho, e remover era o caminho mais curto [@vassiliadis2019, p. 14-15]. Os autores apontam uma ilusão que serve bem aqui. Quando os valores vêm de listas na tela, quem desenvolve acredita que a consistência está garantida pela aplicação. A crença esquece quem escreve no banco por fora e esquece os defeitos da própria lista [@vassiliadis2019, p. 15].

Dong Qiu, Bixin Li e Zhendong Su chegaram a algo parecido em dez aplicações: a restrição entre tabelas quase não era usada [@qiu2013, p. 130]. Eles mediram também o preço de mudar o esquema. Cada alteração elementar veio com 10 a 100 linhas de código alteradas, em média, e de 60% a 90% das mudanças caíam em 20% das tabelas [@qiu2013, p. 132-133]. São programas abertos, e não ERPs. A segunda medida sugere onde pôr a vigilância: em poucas tabelas, as que mais mudam.

### Como uma regra some aos poucos
O caso contado no estudo merece dois minutos. O projeto começou sem chaves estrangeiras, ganhou dezenas e terminou sem nenhuma [@vassiliadis2019, p. 14-15]. Cada passo teve um motivo.

- Primeiro saíram 22, porque o tipo da coluna de um lado não combinava com o do outro.
- Depois, 10, porque algumas tabelas trocaram de mecanismo de armazenamento e outras não.
- Depois, 3, com um comentário que dizia, em resumo, que aquilo derrubava a gravação e que alguém devia investigar.
- Depois, mais algumas, porque a instalação preenchia as tabelas em ordem alfabética e uma dependia da outra.

Nenhuma dessas pessoas decidiu abrir mão da consistência. Cada uma resolveu o problema do dia. A soma foi uma decisão de arquitetura que ninguém tomou, e só dá para vê-la lendo todas as versões. Um dicionário de empresa muda do mesmo modo: um campo repetido aqui, uma validação desligada ali. É mais um motivo para guardar as cópias diárias por anos, e não só a de ontem.

### O que se perde é a recusa
O que se perde sem a regra no banco é a **recusa**. O banco aceita a nota da loja que não existe. O erro só aparece no relatório, meses depois, como um cliente em branco. A consulta de inclusão da seção anterior faz, depois do fato, o que a regra faria antes.

## Outros defeitos que chegam sem mensagem
**A coluna que passou a significar outra coisa.** O campo é o mesmo, o tipo é o mesmo, e a opção `R` ganhou outro sentido em `X3_CBOX`. Nenhuma comparação de nomes e tipos pega isso. Inclua `X3_CBOX` e `X3_TITULO` na cópia diária.

**O campo real que parou de ser preenchido.** Está no dicionário e no banco, com valores até março. A tela trocou de campo, e o relatório seguiu lendo o antigo. Meça, por mês, quantas linhas têm conteúdo.

**A mudança que tranca a tabela.** Willie Lawrence da Paz Silva estudou, em uma aplicação real e em experimentos, alterações de esquema que deixam os dados inacessíveis enquanto rodam. Chama essas alterações de operações bloqueantes. As soluções sugeridas por profissionais da indústria foram implementadas e testadas no trabalho [@silva2023]. Lemos o resumo. Criar um campo é uma linha no dicionário, e pode ser uma parada em uma tabela enorme.

## O campo que ninguém defendia
A Distribuidora Ipê vai atualizar o sistema. Marta, da consultoria, traz uma proposta boa: remover campos sem uso, porque cada um dos 85 campos da empresa precisa ser testado de novo a cada versão. Ela rodou uma consulta e achou **40 campos vazios nos últimos 90 dias**.

A lista vai para a tela na reunião. Uma das linhas é `A1_ZZOBS2`, descrição "uso interno". Alguém ri.

Rui não ri. Ele cuida do sistema há catorze anos, e a descrição é dele. "Se mexer nisso, vai parar", ele diz. Marta pergunta o quê. "Não lembro agora. Mas vai." Ana, do faturamento, olha para o chão. O silêncio é ruim para os dois. A frase de Rui soa como apego. A pergunta de Marta soa como interrogatório.

Quem conduz a reunião é Joana, da equipe de dados. Ela poderia pedir votação. Pede outra consulta.

```sql rodar
CREATE TABLE campo (nome VARCHAR, descricao VARCHAR,
                    cheio_90d INTEGER, cheio_ano INTEGER);
INSERT INTO campo VALUES
  ('A1_ZZROTA', 'rota', 98, 97),
  ('A1_ZZOBS2', 'uso interno', 0, 3),
  ('F2_ZZTEMP', 'temp', 0, 0), ('F2_ZZSAFRA', 'safra', 0, 41);
CREATE TABLE referencia (nome VARCHAR, onde VARCHAR);
INSERT INTO referencia VALUES
  ('A1_ZZROTA', 'índice'), ('A1_ZZROTA', 'relatório'),
  ('A1_ZZOBS2', 'gatilho'), ('A1_ZZOBS2', 'etiqueta da noite'),
  ('F2_ZZSAFRA', 'relatório');

SELECT c.nome, c.cheio_90d, c.cheio_ano,
       count(r.onde) AS citado,
       CASE WHEN c.cheio_ano = 0 AND count(r.onde) = 0
            THEN 'candidato' ELSE 'perguntar' END AS passo
FROM campo AS c LEFT JOIN referencia AS r ON r.nome = c.nome
GROUP BY 1, 2, 3
ORDER BY c.cheio_90d, c.cheio_ano, c.nome;
```

O campo passou os 90 dias vazio e aparece preenchido 3 vezes no ano. É citado em dois lugares: um gatilho e a etiqueta da expedição da noite. Joana telefona para Bento, que chefia o turno. "É o da carga perigosa", ele responde. "Quando o cliente recebe solvente, a observação sai na etiqueta. Usamos três vezes este ano. Se não sair, o motorista não pode descarregar."

Rui estava certo sobre o fato e não tinha como prová-lo. Marta estava certa sobre o custo e tinha medido a coisa errada. "Vazio há 90 dias" é uma boa definição de **pouco frequente**. O campo da safra, `F2_ZZSAFRA`, também estava vazio, porque era dezembro. Rodada sobre a lista inteira, a consulta mostra que 25 dos 40 campos são citados em algum lugar.

### Noventa dias enxergam pouco
Dá para calcular o quanto a janela da Marta esconde. Suponha que um campo seja usado $k$ vezes por ano, em dias sem relação entre si. A chance de nenhum uso cair nos últimos 90 dias é $(1 - 90/365)^k$.

| Usos por ano | Chance de parecer morto em 90 dias |
|---|---|
| 1 | 75% |
| 3 | 43% |
| 12 | 3% |

Um campo como o da etiqueta parece morto quase metade das vezes. Para ter 95% de chance de ver um uso que acontece três vezes no ano, a janela precisa de uns 230 dias. E o que é sazonal nem segue essa conta: a safra tem mês certo, e uma janela de 90 dias em dezembro **nunca** a veria. Use pelo menos doze meses, e pergunte pelo que acontece a cada dois anos.

### A conta que a proposta não trazia
Retestar um campo custa meia hora, em duas atualizações por ano. Remover 40 campos poupa 40 horas, ou **6 mil reais** por ano, a 150 a hora. O outro lado da conta: uma noite de expedição parada custa 18 mil. Se cada campo removido tem 2% de chance de ser o errado, sem relação entre eles, a chance de acertar um errado em 40 é $1 - 0{,}98^{40}$, ou **55%**. O prejuízo esperado, de quase 10 mil, passa da economia do primeiro ano.

Perguntar a quem usa custa 15 minutos por campo: 10 horas, 1,5 mil. Se a pergunta derruba a chance de erro para 0,2% por campo, o risco dos 40 cai para 8%, e o prejuízo esperado, para cerca de 1,4 mil. Remover **perguntando** compensa. Remover pela lista, não. Os valores são inventados, e a forma da conta é o que se leva: uma chance pequena, repetida 40 vezes, deixa de ser pequena.

### O que estava em jogo para cada um
Marta tem prazo e um contrato por escopo. Cada campo que fica é hora que ela não cobrou. Rui tem catorze anos de decisões que ninguém pediu que ele escrevesse. A lista na tela, com risos, transformou a memória dele em dívida. Bento não estava na reunião, e era quem perderia a noite.

Há pesquisa sobre conhecimento concentrado, em outro terreno. Guilherme Avelino e colegas estimaram, em 133 projetos abertos populares, quantas pessoas precisariam sair para o projeto ficar em apuros. Em 65% deles, **uma ou duas** [@avelino2016, p. 1]. As pessoas consultadas apontaram a documentação como a prática mais eficaz contra isso [@avelino2016, p. 10]. Um segundo estudo do grupo tempera o susto: dos projetos que perderam as suas pessoas centrais, 41% sobreviveram porque outras assumiram [@avelino2019, p. 1]. São projetos abertos, com código à vista de todos. Um campo chamado "uso interno" não dá a quem chega a mesma chance.

Joana tinha escolhas, e nenhuma saía de graça. Manter os 85 campos evita a briga e adia a conta. Remover os 40 no prazo dá razão à lista e arrisca a noite. Ela propôs a terceira: remover só os que ninguém cita e ninguém preencheu no ano, perguntar sobre os outros, e **escrever a resposta no próprio dicionário**. O preço: duas semanas a mais, e Marta precisa explicar o atraso a quem a contratou. Rui precisa de horas livres para uma tarefa que não aparece em relatório nenhum.

O que Joana disse, na frente de todos, foi curto: "Rui, a sua objeção evitou uma parada. O que falta é ela não depender de você estar na sala. Marta, a sua proposta continua de pé, com um filtro melhor."

::: exercicio Uma descrição e um recado
Escreva a descrição de `A1_ZZOBS2` em até 60 letras, de modo que alguém de fora decida certo. Depois escreva a Rui, em até 70 palavras, pedindo a descrição dos outros 24 campos citados. Ele se sentiu exposto na reunião.
:::
::: solucao
**Descrição:** "Aviso de carga perigosa; sai na etiqueta da noite (Bento)". São 57 letras, contando espaços. O limite de 60 é do exercício: confira o tamanho da coluna no seu ambiente.

**Recado:** "Rui, a reunião pôs uma lista na tela sem contar de onde ela veio, e a falha foi minha. Você evitou uma parada. Quero que a sua memória valha mesmo quando você estiver de férias: separei quinta e sexta à tarde, já combinadas com a sua chefia, para escrevermos juntos os 24 campos. Você dita, eu digito, e o registro leva o seu nome. Serve, ou prefere outro jeito?"

**Correção, um ponto cada.** A descrição diz o que quebra e quem sabe? Cabe no espaço? O recado assume a parte de quem escreve? Oferece tempo de verdade, e não só elogio? Deixa uma escolha a Rui? "Favor documentar os campos pendentes até sexta" vale zero, mesmo educado: pede o trabalho e esconde o tempo.
:::

**Um degrau acima.** Quem é principal vê que a descrição "uso interno" foi aceita pelo sistema, por quem revisava e por catorze anos de chefias. O defeito é do processo, e uma regra simples o fecha: campo novo sem finalidade e sem dona não entra. Quem dirige pode ler mais uma linha. A empresa pagava Rui para resolver rápido, e elogiava quando ele resolvia. Nunca pagou pelo registro. A direção comprou velocidade durante catorze anos e recebeu a fatura agora, em uma reunião em que alguém riu da pessoa errada.

# agora
## A cópia diária que avisa antes de quebrar
A decisão da primeira passada foi copiar o dicionário todo dia e comparar. Este é o desenho mínimo que funciona.

**O que copiar.** `SX2`, `SX3`, `SIX`, `SX7`, `SX9` e a lista de colunas do próprio banco. Só as tabelas que alguma consulta publicada usa. Guarde a data em cada linha.

**O que comparar.** Seis perguntas, da mais grave à menos:

| Mudança | O que fazer com a publicação |
|---|---|
| Campo usado sumiu do banco | barra |
| Tipo mudou | barra |
| Tamanho mudou, ou o grupo do campo mudou | barra quem exporta largura fixa; avisa os demais |
| Campo passou de real a virtual, ou o contrário | barra |
| Título ou opções da lista mudaram | avisa, e uma pessoa lê |
| Campo novo | registra, sem aviso |

**O que cada consulta declara.** A lista dos campos que usa, em um arquivo ao lado dela. Sem isso, a comparação avisa sobre tudo, e em um mês ninguém mais lê.

**Quem responde.** Um nome por tabela. O aviso sem dona é ruído com data.

**Quantas tabelas vigiar.** Comece pelas que doem. Suponha 60 tabelas usadas e 100 mudanças por ano. Se a concentração for a que Qiu e colegas viram, de 60% a 90% das mudanças em 20% das tabelas [@qiu2013, p. 133], vigiar as 12 mais ativas pega de 60 a 90 das 100. As outras 48 custam quatro vezes mais e entregam o resto. A proporção é de projetos abertos: use-a para começar, e conte as suas.

**Quantos avisos cabem.** Um aviso só vale se alguém o ler. Se 200 avisos por mês trazem 4 que importam, a pessoa aprende que aviso é barulho: ela acerta 98% das vezes quando ignora. Corte pela lista de campos declarados até sobrar uma dezena, com 4 bons. O trabalho de ajustar avisos não é acabamento. É o que decide se o quinto mês existe.

## Um pedido do começo ao fim: "vendas por rota, até sexta"
A gerente de logística pede o valor das notas por rota de entrega. Joana segue as sete consultas.

1. **Palavra.** "Rota" aparece em `X2_NOME` de `ZZ1` e em `X3_TITULO` de `A1_ZZROTA`. Uma tabela e um campo da empresa. A rota está no **cliente**, e não na nota.
2. **Chave.** `X2_UNICO` de `SA1` traz filial, código e loja. A rota pode mudar por loja.
3. **Campos reais.** `A1_ZZROTA` é real, texto de 2. `F2_VALBRUT` é real, numérico.
4. **Opções.** `X3_CBOX` de `A1_ZZROTA` está vazio. Os nomes das rotas estão em `ZZ1`.
5. **Ligação.** `SX9` liga `SA1` a `SF2` por código e loja. `ZZ1` a `SA1`, por rota.
6. **Índice.** O pedido é por período. Nenhum índice que ela achou começa por data. Consulta pesada: melhor de madrugada, ou na cópia.
7. **Banco.** As colunas existem.

Em vinte minutos, ela tem o rascunho da consulta e **uma pergunta que muda o resultado**: a rota do cliente é a de hoje. Uma loja que mudou da rota 2 para a 5 em outubro leva todas as notas do ano para a 5. O relatório serve para planejar a semana e engana quem quiser avaliar a rota 5 no ano.

Joana escreve antes de codificar: "o valor sai pela rota **atual** do cliente. Para a rota do dia da entrega, precisamos do registro da expedição. Qual das duas você quer?". O dicionário não deu a resposta. Ele mostrou que a pergunta existia.

A pesquisa brasileira já tratou das duas pontas. Gilmar Kavalco estudou, em 2001, o controle automático da evolução dos esquemas que alimentam um armazém de dados a partir de sistemas operacionais [@kavalco2001]. Alexandre Almeida propôs, em 2010, um componente que gera e evolui o banco de um sistema de informação a partir de um modelo de objetos de negócio, com operações prontas para as mudanças [@almeida2010]. Lemos os dois resumos. O primeiro observa a mudança do lado de quem recebe. O segundo a governa do lado de quem cria. O dicionário ativo do Protheus é da segunda família, e a sua cópia diária, da primeira.

## A ficha de um campo da casa
Uma descrição de sessenta letras não conta a história inteira. Para os campos que alguém defende, vale uma ficha fora do dicionário, com o endereço dela na descrição. Esta é a de `A1_ZZOBS2`, preenchida.

| Pergunta | Resposta |
|---|---|
| Para que existe | avisar que o cliente recebe carga perigosa |
| Quem decidiu, e quando | expedição da noite, depois de uma descarga recusada |
| Quem preenche, e com que frequência | cadastro de clientes; cerca de 3 vezes por ano |
| O que quebra se sumir | a etiqueta sai sem o aviso, e o motorista não descarrega |
| Onde é citado | um gatilho e o modelo da etiqueta |
| Quem confirma o fim | a chefia da expedição da noite |
| Rever em | na próxima troca do sistema de etiquetas |

A quarta linha é a que decide. Se ninguém souber preenchê-la, o campo é candidato a sair, e a dúvida vai para quem trabalha com ele. "Não sei" escrito vale mais do que "uso interno".

## Quando não montar tudo isso
- **Uma consulta, uma vez.** Leia as sete consultas da seção anterior, anote a data e siga.
- **Existe uma API publicada que traz o dado.** Ela esconde o dicionário de você, e isso é uma vantagem. Compare o custo em [aula:protheusrest].
- **Ninguém tem permissão de leitura no banco.** Resolva isso por escrito primeiro. Ler sem autorização não é atalho técnico, é incidente.
- **A equipe não tem quem leia os avisos.** Um aviso por semana lido vale mais do que sessenta por dia arquivados.

## Exercícios
::: exercicio 1. Leia três linhas
O que você conclui de cada linha de `SX3`, e que pergunta faria? (a) `A1_ZZCRED`, tipo `N`, contexto em branco, propriedade `U`. (b) `F2_ZZLUCRO`, tipo `N`, contexto `V`. (c) `B1_ZZCOR`, tipo `C`, opções `A=Azul;V=Verde`, e no banco há linhas com `R`.
:::
::: solucao
(a) Campo da empresa, numérico e **gravado**: branco quer dizer real. Pergunta: quem preenche, e em que unidade? (b) Campo da empresa que só existe na tela. Não procure a coluna. Pergunta: qual função calcula, e com que custo ela trabalha? (c) Há um valor fora da lista. Ou a opção `R` existiu e foi retirada, ou alguém gravou por fora. Pergunta: qual a data dessas linhas? Se forem antigas, a lista mudou. Se forem de ontem, há uma porta aberta.
:::

::: exercicio 2. Calcule a coincidência
Um campo da empresa guarda códigos de 4 dígitos, de `0000` a `9999`. Uma tabela de referência tem 3.000 códigos do mesmo domínio. A coluna suspeita tem 5 valores distintos, todos na referência. Qual o limite da chance de isso ser acaso, se os valores fossem sorteados? E com 3.000 trocado por 9.000?
:::
::: solucao
O limite é $(M/N)^k = (0{,}3)^5 = 0{,}24\%$. A inclusão é uma boa pista. Com 9.000, $(0{,}9)^5 = 59\%$. A mesma observação não quer dizer quase nada, porque a referência ocupa quase todo o domínio. Dois avisos: valores reais não são sorteados, e códigos criados em sequência a partir de `0001` se incluem com muito mais frequência. Compare com uma coluna que você **sabe** não ter relação.
:::

::: exercicio 3. Fusão com base
Para cada caso (base, cliente, pacote), dê o resultado em três vias: ("10", "10", "12"); ("10", "15", "10"); ("10", "15", "12"); ("10", "12", "12"); ("", "15", ""). Depois diga em quais deles alguém precisa ser avisado.
:::
::: solucao
"12": só o pacote mudou. "15": só a empresa. Conflito: os dois mudaram. "12": a mesma mudança, sem disputa. "15": a empresa preencheu o que era vazio. O aviso é obrigatório no terceiro caso. Vale avisar também no quarto: a empresa mantinha uma adaptação que agora é padrão, e pode apagá-la da lista de coisas suas.
:::

::: exercicio 4. Prove o limite da comparação diária
Mostre que comparar a cópia de ontem com a de hoje não detecta uma mudança feita e desfeita no mesmo dia. Dê um exemplo em que isso causa dano e um remédio.
:::
::: solucao
A comparação é uma função só das duas cópias. Se o dicionário de hoje é igual ao de ontem, ela devolve "nada mudou", qualquer que tenha sido o caminho entre os dois. Dano: às 10h alguém reduz o tamanho de um campo, a gravação corta os textos, e às 16h o tamanho volta. O dicionário está igual, e os textos foram perdidos. Remédio: registrar o **evento**, com quem e quando, na ferramenta em que a mudança é feita. A fotografia diária confirma o estado. Ela não conta a história.
:::

::: exercicio 5. Escolha a fonte
Uma gerente pergunta: "O CNPJ do cliente cabe no nosso campo novo com letras?" Diga em que ordem você consulta banco, `SX3`, `SXG` e uma pessoa, e por quê.
:::
::: solucao
`SX3` primeiro: tipo e tamanho **declarados**. Se for `C`, letras cabem; se houver máscara ou validação, elas podem recusar, e estão nas colunas vizinhas. `SXG` em seguida: se o campo está em um grupo, mudar um muda todos. Depois o banco: o tamanho **físico** e um valor real de exemplo. A pessoa por último, com a pergunta certa: "que sistemas de fora recebem este campo, e com que largura?". Nenhum dicionário conhece quem está do outro lado do arquivo. A regra do número com letras está em [aula:nfe].
:::

## Um caso de qualificação: a atualização que não quebrou nada
::: exercicio 6. A Moinho Taquari
A empresa, fictícia, atualizou o ERP no sábado. Todos os testes passaram. Na quinta, o custo do frete no painel caiu 12%. Os fatos:
- A comparação diária não acusou nada.
- Nenhum campo mudou de nome nem de tipo.
- `F2_ZZFRETE` é da empresa, real, preenchido por um gatilho em `SX7`.
- A versão nova trouxe um campo padrão para o mesmo fim, e a tela passou a mostrar os dois.
- Desde segunda, 30% das notas têm o campo novo preenchido e o antigo vazio.
- O painel lê só o antigo.
- A analista que criou o campo saiu há dois anos. A descrição diz "frete".

Explique o que houve, o que fazer hoje, o que mudar no processo e como contar isso à diretoria. Uma página.
:::
::: solucao Uma resposta defensável, comentada
**O que houve.** O esquema não mudou de modo que a comparação enxergasse. Mudou o **uso**. Duas portas para o mesmo fato, e o painel olha para uma. Resta conferir se o gatilho continua disparando quando alguém preenche só o campo novo.

**Hoje.** Pôr um aviso no painel com a data de início do problema. Contar quantas notas têm só o novo, só o antigo, os dois e nenhum. Nas que têm os dois, ver se os valores concordam: se não concordam, os campos **não** são o mesmo fato, e somar ou trocar seria um segundo erro. Só depois corrigir a consulta, com a regra escrita.

**Quem decide.** A pergunta "qual campo vale?" é do faturamento e da logística. A equipe de dados mostra a contagem e as consequências. Se decidir sozinha, volta a criar um campo sem história.

**No processo.** Acrescentar três sinais à comparação: campo novo em tabela vigiada passa a avisar **na semana da atualização**; proporção de preenchimento por campo usado, com alarme em queda brusca; e opções e títulos. Escrever a descrição de `F2_ZZFRETE` com origem, regra e dona.

**À diretoria.** "O frete não caiu. Desde segunda, 3 em cada 10 notas registram o valor em um campo que o painel não lia. O número certo sai amanhã às 10h. A atualização funcionou como previsto, e a nossa vigilância não media o que mudou. Passa a medir." Sem culpar a analista que saiu nem a nova versão.

**Critérios de correção, dois pontos cada.** Distingue mudança de esquema e mudança de uso? Testa se os dois campos dizem o mesmo **antes** de juntar? Põe a decisão de significado com as áreas? Propõe um sinal que teria pego o caso? A mensagem começa pelo que a diretoria precisa saber? Quem culpar o fornecedor por "criar campo repetido" perde o ponto do processo: um campo padrão era previsível, e estava na lista de campos novos que ninguém lia.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Que sinal do dicionário prevê que um campo criado pela empresa está mesmo sem uso?

**Método.** Em três empresas que permitam leitura, liste os campos com propriedade `U`. Para cada um, registre: preenchimento em 90 dias e em 24 meses; citação em índice, gatilho, relacionamento e relatório; qualidade da descrição, julgada por duas pessoas. Depois pergunte a quem usa.

**Medida.** Quantos campos "vazios em 90 dias" são declarados em uso, por tipo de sinal. Concordância entre as duas pessoas que julgaram as descrições.

**Ameaças à validade.** Quem responde pode defender o campo por costume. Três empresas não representam o mercado. A leitura do código das customizações fica de fora se a empresa não a permitir, e ali pode estar a citação que falta.

**Cuidado.** Só nomes de campo e contagens saem da empresa, com autorização escrita. Conteúdo de campo, nunca: a observação de um cliente é dado de alguém.

# lembrar
## O que está firme, o que foi medido e o que é escolha
**Firme, por documentação.** O dicionário do Protheus é ativo: as telas o leem. Contexto em branco quer dizer campo real. As ligações entre tabelas ficam em `SX9`, e não no banco. `SX2` e `SX3` têm chave única desde a versão 12.1.2210. Há regras publicadas para quem vence em cada coluna. Tudo lido em 30 de dezembro de 2026, em páginas de idades muito diferentes: algumas são de 2012 e 2017.

**Firme, por prova.** Olhando só o valor do cliente e o do pacote, nenhuma regra acerta os dois casos simples. Uma inclusão por acaso é improvável quando o domínio é grande e provável quando é pequeno. A comparação de duas fotografias não vê o que foi feito e desfeito entre elas.

**Medido, com limite.** Nomes obscuros atrapalham modelos de linguagem na escolha de tabelas e colunas, em nove bancos, um deles de ERP. Alterações de esquema puxam de 10 a 100 linhas de código, em dez projetos abertos. Chaves estrangeiras são raras em projetos abertos, e às vezes são retiradas por dar trabalho.

**Escolha desta aula.** As sete consultas, a tabela de gravidade, a conta dos 40 campos e o texto do recado a Rui. São propostas. Os números do caso são inventados.

**Até onde lemos.** Das 32 fontes desta aula, 8 foram lidas só no resumo: Halevy e colegas; Bauckmann e colegas; Casanova e colegas; Zhang e colegas, de 2010; Aulbach e colegas; Kavalco; Almeida; Silva. Delas afirmamos o que o resumo afirma. Nenhum dos estudos acadêmicos trata do Protheus: **não encontramos, nesta busca, pesquisa revisada por pares sobre o dicionário dele.** O que se diz do produto vem da própria TOTVS.

## O debate de fundo: descrever dentro ou fora do banco
Pôr a definição dos dados em tabelas da aplicação resolve um problema que o banco resolve mal: deixar cada cliente estender o sistema sem tocar no código. Stefan Aulbach e colegas descrevem a mesma situação em programas alugados pela internet, em que muitos clientes dividem um banco. Como o banco não oferece extensão, compartilhamento e evolução, a aplicação os constrói por cima, e o banco vira um **depósito** que guarda sem administrar [@aulbach2011]. Eles veem nisso uma perda, porque funções prontas do banco precisam ser refeitas, e propõem que o banco aprenda a fazer esse trabalho. Lemos o resumo.

Quem defende o caminho da aplicação responde com o resultado: empresas muito diferentes usam o mesmo produto, em três bancos, e cada uma tem os seus campos. A empresa de 85 campos existe porque isso funciona.

As duas posições concordam sobre quem paga: **quem lê por fora**. Para essa pessoa, o banco deixou de contar a história inteira. É a razão de ser desta aula. E é também um argumento para não ler por fora quando houver um contrato publicado.

### Vale imitar a ideia no seu sistema?
Quem vê o dicionário pela primeira vez costuma querer um. Três perguntas esfriam ou confirmam a vontade.

**Quem vai criar campos: clientes ou a sua equipe?** Se for a equipe, uma mudança de código com teste é mais barata e mais segura do que um sistema para mudar o sistema. O dicionário ativo se paga quando muita gente de fora precisa estender sem programar.

**Você aceita refazer parte do banco?** Tipos, validação, ligação entre tabelas, evolução: tudo o que a aplicação assume deixa de ser conferido pelo banco. O trabalho não some, muda de lugar.

**Quem lê por fora vai ter um contrato?** Se a resposta for não, você está criando para outra equipe o problema que esta aula ensina a contornar.

## Perguntas em aberto
::: aberto Um assistente que recebe o dicionário erra menos?
O estudo de Luoma e Kumar propõe visões com nomes mais naturais e mediu o ganho nos seus bancos [@luoma2025, p. 22]. Não encontramos teste com um dicionário de ERP brasileiro. **Como investigar:** as mesmas 50 perguntas, com e sem as linhas de `SX3`, `SX9` e `X3_CBOX`, com resposta conferida por quem conhece o negócio. **Ameaça:** a consulta que roda e responde errado é a mais comum, e contar só as que falham esconde o problema.
:::
::: aberto Dá para detectar mudança de significado?
Nome, tipo e tamanho iguais, uso diferente. A distribuição dos valores muda, e ela também muda no Natal. **Como investigar:** injetar trocas de significado em dados reais anonimizados e medir quantas um monitor de distribuição encontra, e quantos alarmes falsos ele dá em um ano. **Ameaça:** trocas inventadas são mais nítidas do que as da vida.
:::
::: aberto Quem escreve a descrição, e o que a faz sobreviver?
Avelino e colegas ouviram que documentação é a melhor defesa [@avelino2016, p. 10]. Ouvir não é medir. **Como investigar:** sortear campos para receber descrição com finalidade, dona e o que quebra; dois anos depois, contar os que foram removidos por engano ou mantidos sem uso. **Ameaça:** quem participa passa a cuidar melhor de todos os campos, inclusive dos não sorteados.
:::

## O que faria esta aula mudar de conselho
- Se a TOTVS publicasse o dicionário como um contrato com versão e aviso de mudança, a cópia diária viraria peça de museu.
- Se as ligações de `SX9` passassem a ser declaradas também no banco, metade da busca por inclusão perderia o uso.
- Se um estudo mostrasse que assistentes acertam nomes obscuros sem ajuda, a tradução continuaria útil para as pessoas, que também leem.

## Seis hábitos para levar
1. Pergunte ao dicionário o que quer dizer, e ao banco o que existe.
2. Leia o nome da tabela, em vez de montá-lo.
3. Trate contexto em branco como real.
4. Desconfie de inclusão em código curto.
5. Antes de apagar, procure citação e pergunte a quem trabalha à noite.
6. Escreva na descrição o que quebra e quem sabe.

Agora que o mapa está lido, faltam os dois filtros sem os quais toda consulta desta aula mente em produção: o registro apagado e a filial. Siga para [aula:protheusfilial].
