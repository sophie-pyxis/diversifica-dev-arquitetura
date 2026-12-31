# ideia
## Um arquivo pequeno decide o que muitos arquivos grandes querem dizer
[aula:objeto] terminou com um limite: o armazenamento muda uma chave por vez, e nunca duas juntas. Uma tabela tem milhares de arquivos. Como uma mudança que toca trinta deles pode valer inteira ou não valer?

A resposta cabe em uma frase. **Não se mudam os trinta. Muda-se um só, que diz quais trinta valem.**

::: definicao Tabela com log
Uma tabela é um conjunto de arquivos de dados que nunca mudam, mais uma sequência de anotações $c_0, c_1, \dots$ Cada anotação traz conjuntos de arquivos que entram, $E_v$, e que saem, $R_v$. O **estado** na versão $v$ é
$$ S_v = (S_{v-1} \setminus R_v) \cup E_v, \qquad S_{-1} = \emptyset $$
A tabela na versão $v$ são as linhas dos arquivos de $S_v$, e nada mais.
:::

O final da definição é o que mais se esquece. Um arquivo na pasta que não está em $S_v$ **não faz parte da tabela**, ainda que esteja cheio de linhas perfeitas.

```python rodar
log = [
    [("entra", "A")],
    [("entra", "B")],
    [("sai", "A"), ("entra", "C")],
]


def estado(log, versao):
    valem = set()
    for commit in log[: versao + 1]:
        for acao, arquivo in commit:
            if acao == "entra":
                valem.add(arquivo)
            else:
                valem.remove(arquivo)
    return sorted(valem)


disco = {"A", "B", "C", "X"}
for v in range(len(log)):
    valem = estado(log, v)
    print(f"versão {v}: valem {valem}, sobram {sorted(disco - set(valem))}")
```

O arquivo `X` está no disco e não aparece em versão nenhuma. Alguém o gravou e caiu antes de anotar. A especificação do Delta descreve esse caminho em duas fases: primeiro os arquivos de dados, de modo otimista; depois a anotação, que cria a versão [@deltaprotocolo]. Uma queda no meio deixa lixo, e não erro.

## O truque é mais velho que a nuvem
Em 1977, Raymond Lorie propôs que um banco mantivesse dois mapas entre as páginas e o lugar delas no disco: um do estado que está sendo mudado e outro do último estado bom. As páginas novas vão para lugares novos, e, no fim, troca-se o mapa, sem juntar dado nenhum [@lorie1977]. Lemos o resumo. É a mesma jogada: escreva ao lado e troque o apontador.

A versão de hoje guarda o mapa junto dos dados, em arquivos abertos, sem um servidor de banco na frente. É daí que vem o nome. A tabela é **aberta** porque qualquer programa que saiba ler o log e os arquivos consegue usá-la, e porque a regra de leitura está publicada. "Quebre de propósito" mostra o que essa palavra não promete.

Os autores do Delta Lake contam por que precisaram disso. Entre 2014 e 2016, cerca de metade dos chamados de suporte mais sérios da empresa deles vinha de corromper, misturar ou perder desempenho com arquivos soltos na nuvem, como desfazer o estrago de uma carga que caiu no meio [@armbrust2020, p. 3411]. O relato é informal, eles mesmos dizem, e de quem vende a solução.

## Onde fica o ponto que decide
Os formatos concordam na ideia e discordam sobre **onde** mora a troca indivisível.

| Formato | O que é trocado | Quem garante que só um consegue |
|---|---|---|
| Delta Lake | o próximo arquivo numerado do log | o armazenamento, com "grave só se não existir" |
| Iceberg | o apontador para o arquivo de metadados atual | uma trava ou um catálogo |
| Hudi | uma anotação em uma linha do tempo | uma trava |
| DuckLake | linhas em um banco comum | a transação do banco |

As três primeiras linhas seguem a comparação de Jain e colegas, de 2023 [@jain2023, p. 2-3]. A quarta é de 2025 [@ducklake2025]. O mundo não parou: a especificação do Delta hoje aceita também tabelas em que um catálogo ratifica cada anotação [@deltaprotocolo]. A escolha entre formatos é assunto de [aula:iceberg].

## Vizinhos com que se confunde
- **Versionamento do balde.** Guarda versões de **um** objeto. Não sabe que trinta deles mudaram juntos.
- **Backup.** O log permite voltar enquanto os arquivos velhos existirem, na mesma pasta. Quem apaga a pasta perde tudo.
- **Registro de mudanças do banco.** Diz quais linhas mudaram, para outro sistema acompanhar. Veja [aula:cdc].
- **O log do Delta por dentro.** Reconstruí-lo ação por ação está em [aula:deltalog], e não relê-lo inteiro, em [aula:checkpointdelta].

# imagine
## O caderno manda mais do que a prateleira
A cena do caderno acerta no que importa. Ninguém arranca página, e quem lê desde o começo sabe o que vale.

Ela engana em quatro pontos.

**No condomínio, há um porteiro.** Só ele escreve. Na tabela aberta não há porteiro nenhum. Várias pessoas chegam ao caderno ao mesmo tempo, cada uma com a sua linha pronta, e todas querem escrever na linha 8. Quem resolve é o próprio papel, que só aceita uma. "Linha a linha" mostra como.

**A chave que saiu continua na prateleira.** Quem entra na sala e conta as chaves, sem abrir o caderno, conta errado. Esse é o defeito mais comum com tabelas abertas.

**O caderno engrossa.** Um dia, ler desde o início demora mais do que buscar a chave. Aí alguém faz um resumo até a página 200, e a leitura recomeça dali.

**O caderno tem um idioma.** Um dia, alguém começa a anotar com um sinal novo, que economiza tempo. Quem não conhece o sinal precisa parar e perguntar. Se fingir que entendeu, entrega a chave errada.

# preveja
## A pasta soma errado, e sem aviso
A tabela da parte curta tem dois pedidos válidos: 50 e 20. Um colega abre a pasta com o DuckDB e lê todos os arquivos Parquet. Que soma ele encontra?

```python rodar
import duckdb
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

lago = "lago/pedidos"
primeiros = pa.table({"id": [1, 2], "valor": [50, 30]})
write_deltalake(lago, primeiros)
novo = pa.table({"id": [3], "valor": [20]})
write_deltalake(lago, novo, mode="append")
DeltaTable(lago).delete("id = 2")

soma = "SELECT count(*), sum(valor) FROM "
arquivos = f"read_parquet('{lago}/*.parquet')"
print("pela pasta:", duckdb.sql(soma + arquivos).fetchall()[0])
tabela = DeltaTable(lago)
vale = tabela.to_pyarrow_table(engine="datafusion")
print("pelo log:  ", duckdb.sql(soma + "vale").fetchall()[0])
```

Pela pasta, quatro linhas e 150. O pedido 1 aparece duas vezes, uma no arquivo antigo e outra no que o substituiu. O pedido 2, apagado, voltou. Pelo log, duas linhas e 70.

Ninguém recebe erro. Os arquivos são válidos, a consulta também. E, na primeira semana de vida da tabela, antes de qualquer exclusão, a leitura pela pasta teria dado **certo**. O hábito se forma quando funciona, e cobra depois.

## Quatro apostas
**"Apagar uma linha encolhe a tabela."** No dia, ela cresce. O arquivo novo entra, e o velho fica até a limpeza.

**"Se dois programas gravam ao mesmo tempo, um dos dois perde o trabalho."** Perde a corrida, e não o trabalho. Os arquivos de dados já estão gravados. Muitas vezes, só a anotação precisa ser refeita com o número seguinte [@armbrust2020, p. 3416].

**"Transação quer dizer que posso atualizar pedidos e itens juntos."** Aqui, não. Cada tabela tem o seu log, e não há troca indivisível entre dois logs. "Quebre de propósito" volta a isso.

**"Aberta quer dizer que qualquer programa lê."** Qualquer programa que conheça **todos os recursos que a tabela exige**. A lista de exigências fica no log e pode crescer com um comando.

# rodar
## Quem lê escolhe uma foto, e ela não treme
Você abriu a versão 1 e está somando. No meio da soma, alguém apaga um pedido e cria a versão 2. O que acontece com a sua conta?

::: teorema A leitura é estável
Se os arquivos de dados nunca mudam depois de gravados, e se nenhum arquivo de $S_v$ é retirado do disco, então uma leitura da versão $v$ devolve sempre as mesmas linhas, não importa quantas versões surjam durante ou depois dela.
:::
::: demonstracao
O conjunto $S_v$ depende só das anotações de 0 até $v$. Elas também são arquivos que não mudam, então $S_v$ é o mesmo em qualquer momento. As linhas vêm dos arquivos de $S_v$, que existem e têm o conteúdo de sempre. Nenhuma versão posterior aparece nessa conta.
:::

É a leitura por foto de [aula:mvcc], obtida sem guardar versões de linhas: guardam-se arquivos inteiros. A segunda hipótese é a que falha na vida real. A limpeza de arquivos velhos tira do disco o que uma leitura longa ainda queria. O prazo entre as duas coisas é assunto de [aula:viagem].

```svg alt="Três versões à esquerda e três arquivos à direita; a versão 1 aponta para A e B, e a versão 2 aponta para B e C" legenda="A versão é uma lista de setas. A versão 2 cria setas novas e não apaga as antigas, e por isso a leitura da versão 1 não treme."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><rect x="12" y="14" width="104" height="38" rx="5" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="64" y="39" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">versão 0</text><rect x="12" y="62" width="104" height="38" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="64" y="87" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">versão 1</text><rect x="12" y="110" width="104" height="38" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="64" y="135" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">versão 2</text><rect x="230" y="60" width="42" height="52" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="251" y="93" fill="#6aaeff" font-size="20" text-anchor="middle" font-weight="700">A</text><rect x="282" y="60" width="42" height="52" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="303" y="93" fill="#34d399" font-size="20" text-anchor="middle" font-weight="700">B</text><rect x="334" y="60" width="42" height="52" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="355" y="93" fill="#facc15" font-size="20" text-anchor="middle" font-weight="700">C</text><path d="M116 33Q200 34 246 57" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M116 81H226" stroke="#6aaeff" stroke-width="3"/><path d="M116 87Q200 130 282 114" stroke="#6aaeff" stroke-width="3" fill="none"/><path d="M116 129Q240 160 303 116M116 129Q260 176 355 116" stroke="#facc15" stroke-width="2" fill="none" stroke-dasharray="5 4"/><text x="12" y="192" fill="#6aaeff" font-size="15" text-anchor="start">quem lê a 1 usa A e B até o fim</text><text x="12" y="216" fill="#facc15" font-size="15" text-anchor="start">a 2 troca A por C, e não mexe em A</text><circle class="pulso" r="6" fill="#6aaeff"><animateMotion dur="3s" repeatCount="indefinite" path="M116 81H226"/></circle><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M116 129Q260 176 355 116"/></circle></svg>
```

## Quantas gravações por segundo cabem em um log
O preço da simplicidade está na fila. Todas as gravações da tabela disputam a **mesma** próxima anotação.

::: teorema O teto de um log
Se criar uma anotação leva $L$ segundos, e cada gravadora só tenta a versão $v+1$ depois de ver a $v$ criada, a tabela aceita no máximo $1/L$ gravações por segundo, com qualquer número de gravadoras.
:::
::: demonstracao
A versão $v+1$ só começa a ser criada depois que a $v$ existe, e leva $L$. Então entre duas versões seguidas passam ao menos $L$ segundos, e em um segundo cabem no máximo $1/L$.
:::

Os autores do Delta Lake dão a ordem de grandeza: gravar no armazenamento leva de dezenas a centenas de milissegundos, o que limita a tabela a algumas transações por segundo. Dizem também que isso serve a quase todos os usos que viram, porque um trabalho junta muitos dados em uma anotação só [@armbrust2020, p. 3417].

::: teorema O trabalho perdido em uma disputa
Suponha $k$ gravadoras que começam juntas, cada uma com uma anotação, e que tentam em rodadas: em cada rodada, uma consegue e as outras tentam o número seguinte. O total de tentativas é $k(k+1)/2$.
:::
::: demonstracao
Na primeira rodada há $k$ tentativas, na segunda $k-1$, e assim por diante até 1. A soma é $k(k+1)/2$.
:::

Dez gravadoras fazem 55 tentativas para 10 anotações. Cem fazem 5.050. O modelo é desta aula e é pessimista: na prática, elas não andam no mesmo passo. Ele explica por que a solução para muitos gravadores pequenos quase nunca é tentar mais depressa. É **juntar**: dez pedidos em uma anotação custam uma tentativa. [aula:lote] trata dessa escolha.

O tipo de gravação muda o que acontece depois de perder. Quem só acrescenta tenta de novo com o mesmo arquivo. Quem apaga "id = 2" precisa olhar o que a vencedora fez, porque a linha pode ter mudado de arquivo. Esse exame é o controle otimista, de [aula:occ].

## Medido por outros, com quem mediu
Götz e colegas puseram clientes simultâneos sobre uma mesma tabela, com operações pequenas. Com dois já não havia ganho: a vazão de Delta Lake e de Iceberg estagnou [@gotz2026, p. 3216]. Em um teste de vendas, com quatro clientes e várias tabelas, os sistemas baseados nesses formatos abortaram **todas** as transações, e o DuckLake, 99,98% [@gotz2026, p. 3225].

Leia o rodapé antes de assustar alguém. É a carga de um caixa de loja, montada para provocar conflito, em formatos feitos para análise. E os autores estão apresentando um sistema próprio, que abortou 21,92%. O estudo mostra onde a ferramenta não cabe. Não mostra que ela é ruim no que promete.

# linhas
## Linha 9: o instante em que a mudança passa a existir
`write_deltalake` com `append` faz muitas coisas. Só uma delas conta. O artigo do Delta lista o caminho: achar a última versão, ler o que for preciso, gravar os arquivos novos com nomes sorteados e, no quarto passo, criar a anotação seguinte **se ninguém a criou** [@armbrust2020, p. 3416]. Antes do quarto passo, a tabela não mudou. Depois dele, mudou inteira.

::: teorema Uma troca só é suficiente, desde que seja única
Suponha que toda anotação $v$ seja criada com uma operação que só tem sucesso se ela ainda não existir. Então: (a) cada versão tem uma só autora; (b) as versões formam uma sequência única, igual para todos; (c) uma queda em qualquer ponto deixa a tabela na versão anterior ou na nova.
:::
::: demonstracao
(a) Se duas criassem a anotação $v$, a segunda teria tido sucesso com ela já existente, contra a hipótese. (b) Cada número tem um conteúdo só, e quem lê aplica os números em ordem; por isso todos calculam o mesmo $S_v$. (c) Os arquivos de dados gravados antes da anotação não pertencem a nenhum $S_v$. Se a queda vem antes da criação, o estado é o anterior. A criação é indivisível, então não existe meio. Depois dela, o estado é o novo.
:::

O "se ainda não existir" não é um detalhe. Tire-o e veja.

::: experimento A mesma disputa, com e sem a condição
A conta começa com 100. Ana e Bia leem a versão 0 e gravam 20 e 7.
```python rodar
import json

balde = {}


def poe(chave, texto, se_ausente):
    if se_ausente and chave in balde:
        return False
    balde[chave] = texto
    return True


def soma(versao):
    linhas = [json.loads(balde[f"{v:020}"]) for v in range(versao + 1)]
    return sum(linha["valor"] for linha in linhas)


def ultima():
    return max(int(chave) for chave in balde)


def grava(quem, valor, lida, se_ausente):
    tentativas = 1
    texto = json.dumps({"quem": quem, "valor": valor})
    while not poe(f"{lida + 1:020}", texto, se_ausente):
        lida, tentativas = ultima(), tentativas + 1
    return tentativas


for se_ausente in (False, True):
    balde.clear()
    poe(f"{0:020}", '{"quem": "abertura", "valor": 100}', True)
    lida = ultima()
    n = [grava(q, v, lida, se_ausente) for q, v in (("Ana", 20), ("Bia", 7))]
    print(
        "com condição:" if se_ausente else "sem condição:", "tentativas", n, "soma", soma(ultima())
    )
```
:::

```svg alt="À esquerda, a anotação 1 de Bia cobre a de Ana e a soma é 107; à direita, Ana fica com a 1, Bia com a 2, e a soma é 127" legenda="As duas leram a versão 0 e queriam o número 1. A condição só deixa uma ficar com ele, e a outra passa ao 2."
<svg viewBox="0 0 400 220" font-family="system-ui"><rect width="400" height="220" fill="#0f1419"/><text x="100" y="24" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">sem condição</text><text x="300" y="24" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">com condição</text><path d="M200 12V214" stroke="#33445a" stroke-width="2"/><rect x="12" y="40" width="176" height="34" rx="5" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="22" y="62" fill="#a9b7c6" font-size="15" text-anchor="start" font-weight="700">0</text><text x="178" y="62" fill="#e6edf3" font-size="15" text-anchor="end">100</text><rect x="212" y="40" width="176" height="34" rx="5" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="222" y="62" fill="#a9b7c6" font-size="15" text-anchor="start" font-weight="700">0</text><text x="378" y="62" fill="#e6edf3" font-size="15" text-anchor="end">100</text><rect x="12" y="80" width="176" height="34" rx="5" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="22" y="102" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">1</text><text x="178" y="102" fill="#fb8b8b" font-size="15" text-anchor="end">Ana: 20</text><rect x="24" y="92" width="164" height="34" rx="5" fill="#2a1f27" stroke="#facc15" stroke-width="2"/><text x="34" y="114" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">1</text><text x="178" y="114" fill="#facc15" font-size="15" text-anchor="end">Bia: 7</text><rect x="212" y="80" width="176" height="34" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="222" y="102" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">1</text><text x="378" y="102" fill="#34d399" font-size="15" text-anchor="end">Ana: 20</text><rect x="212" y="120" width="176" height="34" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="222" y="142" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">2</text><text x="378" y="142" fill="#facc15" font-size="15" text-anchor="end">Bia: 7</text><text x="100" y="184" fill="#fb8b8b" font-size="17" text-anchor="middle" font-weight="700">107</text><text x="300" y="184" fill="#34d399" font-size="17" text-anchor="middle" font-weight="700">127</text><text x="100" y="206" fill="#a9b7c6" font-size="15" text-anchor="middle">Ana sumiu</text><text x="300" y="206" fill="#a9b7c6" font-size="15" text-anchor="middle">as duas valem</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M100 162V129"/></circle><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M300 162V156"/></circle></svg>
```

Sem condição, a soma é 107. Ana gravou, recebeu confirmação, e a anotação dela foi coberta pela de Bia. Os 20 sumiram sem erro. Com a condição, Bia é recusada, olha o que há de novo, tenta o número seguinte, e a soma fecha em 127.

É a gravação condicional de [aula:objeto], agora com um trabalho importante. Em 2020, o S3 não a oferecia, e os autores do Delta mantinham um serviço à parte só para dizer quem ganhou [@armbrust2020, p. 3416]. Hoje oferece [@s3condicional]. Um pedaço de arquitetura inteiro ficou desnecessário porque o fornecedor acrescentou uma condição a um pedido.

## O armazenamento precisa mesmo saber dizer não
"Compatível com S3" é uma frase de vendedor até você testar essa operação. Em uma dissertação de 2025, na Alemanha, Fischer montou um lakehouse com Delta Lake sobre um armazenamento que se dizia compatível. O Delta parou com um erro 501, "não implementado", e o texto não diz qual operação faltava. Ele trocou de produto e escreveu testes para o novo [@fischer2025, p. 68].

Um erro 501 é a melhor falha possível. A pior é o produto que ignora a condição e responde sucesso: a tabela funciona por meses, até duas cargas coincidirem. Teste com dois gravadores antes de escolher, e não depois.

## Linha 10: abrir é reler
`DeltaTable(caminho)` parece barato porque a tabela é nova. Abrir quer dizer calcular $S_v$, e isso pede as anotações todas. Com uma gravação por minuto, são 1.440 por dia. Por isso, os escritores do Delta gravam, em geral a cada dez versões, um **resumo** do estado até ali [@armbrust2020, p. 3416]. Quem lê pega o último resumo e só as anotações que vieram depois.

Repare que o resumo não faz parte da verdade. Se ele falhar ao ser gravado, nada se perde: o log continua completo. É um princípio que vale copiar. A parte que decide deve ser a menor possível, e tudo o que serve para acelerar deve poder sumir sem estrago.

## O log também sabe pular
Cada arquivo que entra é anotado com o mínimo e o máximo das colunas. Quem procura o pedido 3 descarta, só com o log, os arquivos que vão de 1 a 2. É o segundo degrau da escada de [aula:particao], e a razão de uma tabela com log poder ser mais rápida que a mesma pasta sem ele: o plano se faz sem visitar arquivo por arquivo.

# quebre
## Arrumar a pasta destrói a tabela
O erro da parte curta, um texto em coluna de números, foi barrado antes de virar versão. É a tabela funcionando. Os estragos de verdade vêm de quem trata a pasta como pasta.

| O gesto | A intenção | O que acontece |
|---|---|---|
| apagar os arquivos Parquet mais velhos | liberar espaço | se um deles ainda vale, toda leitura falha; idade não diz nada sobre valer |
| copiar um Parquet para dentro | "acrescentar" dados | nada: o log não o conhece |
| apagar `_delta_log` | "limpar metadados" | a tabela deixa de existir, e sobram arquivos com linhas repetidas e apagadas |
| copiar a pasta durante uma gravação | fazer backup | a cópia pode ter a anotação sem o arquivo, ou o contrário |
| editar um arquivo do log | corrigir um valor | duas pessoas passam a ver histórias diferentes |

A regra que cobre os cinco: na pasta de uma tabela, só escreve quem fala com o log. Dê às pessoas permissão de leitura, e deixe a escrita para os programas.

## Uma tabela é inteira; duas não são
A transação termina na borda de um log. Um pedido entra em `pedidos`, e os itens dele entram em `itens`, em duas anotações. Entre uma e outra, quem lê as duas tabelas vê um pedido sem itens. Se o programa cair ali, a situação fica.

Götz e colegas testaram isso de forma organizada, com uma lista de anomalias conhecidas. Delta Lake e Iceberg, usados sozinhos, falharam na maior parte dos testes, porque cada tabela confirma por si [@gotz2026, p. 3224]. Três saídas, sem precisar trocar de formato:
- **Uma tabela só.** Se as duas coisas mudam sempre juntas, talvez sejam uma. O desenho do dado está em [aula:grao].
- **Uma senha de lote.** As duas gravações levam o mesmo número de carga. Uma terceira tabela, de uma linha, diz qual é o último lote completo, e quem lê filtra por ele. É o truque desta aula, um andar acima.
- **Um coordenador.** Um catálogo ou um banco que confirme as duas. Resolve de vez e acrescenta uma peça de que tudo depende.

## O recurso que fechou a tabela aberta
A tabela traz, no log, a lista de recursos que é preciso conhecer para lê-la. A especificação é dura: quem lê deve implementar **e respeitar** todos os recursos listados [@deltaprotocolo]. Um deles é o **vetor de exclusão**: em vez de regravar um arquivo grande para tirar uma linha, grava-se ao lado a lista das linhas que não valem mais.

No pacote que você usou nesta aula há dois motores de leitura. Só um conhece esse recurso.

::: experimento Um comando, e um dos leitores fica do lado de fora
```python rodar
import pyarrow as pa
from deltalake import DeltaTable, TableFeatures, write_deltalake
from deltalake.exceptions import DeltaProtocolError

lago = "lago/entregas"
write_deltalake(lago, pa.table({"id": [1, 2]}))


def mostra(quando):
    tabela = DeltaTable(lago)
    exige = tabela.protocol()
    print(quando, "| leitor", exige.min_reader_version, "| recursos", exige.reader_features)
    for motor in ("datafusion", "pyarrow"):
        try:
            lida = tabela.to_pyarrow_table(engine=motor)
            print("  ", motor, "leu", lida.num_rows, "linhas")
        except DeltaProtocolError:
            print("  ", motor, "recusou a leitura")


mostra("antes ")
DeltaTable(lago).alter.add_feature(
    TableFeatures.DeletionVectors, allow_protocol_versions_increase=True
)
mostra("depois")
```
:::

Nenhuma linha foi apagada. Nenhum dado mudou. Mudou uma exigência, e um programa que lia a tabela de manhã deixou de ler à tarde. A exigência também pesa sobre quem nem sabia que ela existia.

### A sexta-feira dos 62
O consórcio, as pessoas e os números desta cena são fictícios.

Um consórcio de três cidades guarda as viagens de ônibus em uma tabela aberta. Noemi cuida dos pedidos de quem quer ter o histórico de viagens apagado. Cada pedido obrigava a regravar arquivos de meses, e levava 40 minutos. Havia 300 na fila, e o prazo prometido às pessoas vencia em nove dias. Na quinta à tarde ela ligou os vetores de exclusão. A fila andou inteira em uma hora.

Na sexta, às 6h, o programa que calcula o repasse a 62 pequenas empresas de van não rodou. Ele é de 2022, foi feito por uma pessoa contratada que já saiu, e usa um leitor antigo. A mensagem dizia que a tabela exigia um recurso desconhecido. Josué, que responde pelos repasses, tinha até as 11h para mandar o arquivo ao banco. "Ontem funcionava. Quem mexeu?"

```svg alt="A tabela viagens, com um recurso novo, atende Noemi, é recusada pelo programa de Josué e alimenta uma cópia temporária" legenda="A mesma exigência acelerou um trabalho e parou outro. A cópia religou o repasse e criou mais um lugar em que os dados existem."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><rect x="12" y="80" width="120" height="80" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="72" y="106" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">viagens</text><text x="72" y="130" fill="#e6edf3" font-size="15" text-anchor="middle">exige um</text><text x="72" y="150" fill="#e6edf3" font-size="15" text-anchor="middle">recurso novo</text><rect x="214" y="14" width="174" height="58" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="224" y="38" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">Noemi</text><text x="224" y="60" fill="#e6edf3" font-size="15" text-anchor="start">300 pedidos em 1 h</text><rect x="214" y="92" width="174" height="58" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="224" y="116" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">Josué</text><text x="224" y="138" fill="#e6edf3" font-size="15" text-anchor="start">repasse a 62: parou</text><rect x="214" y="170" width="174" height="58" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="224" y="194" fill="#c084fc" font-size="15" text-anchor="start" font-weight="700">cópia por 90 dias</text><text x="224" y="216" fill="#e6edf3" font-size="15" text-anchor="start">sem o recurso</text><path d="M132 100L210 46" stroke="#34d399" stroke-width="3"/><path d="M132 120H196" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><path d="M190 110l12 20M202 110l-12 20" stroke="#fb8b8b" stroke-width="4"/><path d="M132 142L210 196" stroke="#c084fc" stroke-width="3"/><circle class="pulso" r="6" fill="#34d399"><animateMotion dur="2.6s" repeatCount="indefinite" path="M132 100L210 46"/></circle><circle class="pulso" r="6" fill="#fb8b8b"><animateMotion dur="2.6s" repeatCount="indefinite" path="M132 120H188"/></circle><circle class="pulso" r="6" fill="#c084fc"><animateMotion dur="2.6s" repeatCount="indefinite" path="M132 142L210 196"/></circle></svg>
```

Noemi tinha perguntado antes. Escreveu na segunda ao grupo da plataforma: "vou ligar os vetores de exclusão em `viagens`, alguém vê problema?". Três pessoas responderam com um polegar. Josué não está naquele grupo. Ninguém sabia que o programa dele lia a tabela, porque ele lia direto os arquivos: era aberta.

A primeira reação da sala foi pedir que ela desligasse. Aqui a técnica não ajudou. Desligar o recurso não rebaixa a exigência [@databrickscompat]. É preciso **retirá-lo**, e nem todo recurso sai. Este sai, em versões recentes do motor da Databricks: ele regrava os arquivos que usaram o recurso, e os leitores antigos voltam a ler dali para a frente, mas não as versões do período. Se um programa antigo também **grava** na tabela, o caminho completo pede dois passos com ao menos 24 horas entre eles e apaga a história com mais de um dia [@databricksretirar]. No consórcio, regravar o que 300 pedidos tinham marcado levaria umas oito horas. A própria documentação avisa que a maioria dessas mudanças não tem volta, e manda conferir antes todas as ferramentas, as de hoje e as futuras [@databrickscompat].

### A recusa foi a parte que funcionou
Imagine que o programa de 2022 fosse mais "tolerante": sem conhecer o recurso, ignorasse a exigência e lesse assim mesmo.

```python rodar
arquivo = [("Ana", 50), ("Bia", 30), ("Caio", 20)]
log = {
    "exige": {"vetores de exclusão"},
    "add": {"arquivo": arquivo, "apagadas": {1}},
}


def leitor(conhece, confere):
    falta = log["exige"] - conhece
    if confere and falta:
        return "recusa: não conhece " + ", ".join(falta)
    fora = log["add"]["apagadas"] if not falta else set()
    linhas = [l for i, l in enumerate(arquivo) if i not in fora]
    soma = sum(v for _, v in linhas)
    return f"{len(linhas)} linhas, soma {soma}"


print("novo:               ", leitor({"vetores de exclusão"}, True))
print("antigo, que confere:", leitor(set(), True))
print("antigo, que ignora: ", leitor(set(), False))
```

O leitor que ignora encontra a linha de Bia, que foi apagada, e soma 100 em vez de 70. No consórcio, teria calculado repasses com viagens excluídas, às 6h02, em verde. Ninguém saberia. O programa que parou deu a todos cinco horas para agir.

O Conselho de Arquitetura da Internet publicou em 2023 um documento sobre essa escolha. A regra tradicional dizia: seja rigoroso ao enviar e tolerante ao receber. O texto sustenta que a tolerância com o inesperado, usada sem critério, espalha defeitos: quem chega depois precisa imitar os erros que os outros já aceitam, e o protocolo se deteriora [@rfc9413, seção 4]. Ele ressalva que o conselho vale onde os programas podem ser atualizados com alguma frequência [@rfc9413, seção 3]. O de Josué não podia. É aí que a regra certa machuca.

### O que cada um defendia
**Noemi** defendia 300 pessoas que pediram uma coisa a que podem ter direito, e um prazo que ela não inventou. **Josué** defendia 62 famílias que vivem do repasse, e a sua palavra com elas. **Clarice**, que coordena a plataforma, tinha vendido ao consórcio a ideia de tabela aberta com uma frase, "qualquer um pode ler", e agora ouvia a frase de volta.

Christopher Bogart e colegas estudaram três comunidades de software aberto diante do mesmo problema: uma mudança boa para um lado quebra o outro. Cada comunidade distribui o custo de um jeito, e as diferenças se explicam em grande parte pelos **valores** de cada uma. A sugestão deles é pôr esses valores e trocas à vista [@bogart2016]. Usamos aqui só o resumo; [aula:mapa] conta mais do estudo. O consórcio tinha uma resposta para "quem paga quando a tabela muda?". A resposta era "quem descobrir por último", e ninguém a tinha escolhido.

### Três saídas às 7h40
| Saída | Ganha | Perde |
|---|---|---|
| Retirar o recurso | Josué volta a ler, no fim da tarde | o repasse de hoje, e os pedidos de exclusão voltam a 40 minutos cada |
| Atualizar o programa de 2022 | o problema acaba | três semanas, e uma contratação que ninguém tinha previsto |
| Gravar uma cópia sem o recurso, para o leitor antigo | o repasse sai hoje às 10h | há uma segunda cópia dos dados que as pessoas pediram para apagar |

Fizeram a terceira. Clarice pôs prazo: 90 dias, com o nome dela, e a atualização do programa contratada na mesma semana. A cópia é refeita do zero toda noite, a partir da tabela, para que nenhuma exclusão espere mais de um dia.

Noemi ficou com a parte ingrata. A resposta que ela manda às pessoas dizia "seus dados foram apagados". Passou a dizer "serão apagados de todas as cópias até amanhã". É menos bonito e é verdade. O tempo em que os arquivos antigos ainda guardam as linhas, na própria tabela, é outra parte dessa resposta, e está em [aula:apagardelta]. Prazo e direito, no caso concreto, são com a área de proteção de dados.

O preço que não estava na tabela de saídas apareceu em agosto. A atualização atrasou, os 90 dias viraram 140, e a cópia "temporária" ganhou dois leitores novos, que a acharam mais fácil de ler. Clarice precisou desligá-la duas vezes.

E Josué fez uma coisa que não precisava. Mandou ao grupo a lista dos outros dois programas dele que liam a tabela, antes que alguém perguntasse.

::: exercicio O polegar não é resposta
Você quer ligar um recurso que muda a leitura de uma tabela usada por vários times. Escreva o aviso, em até oito linhas, e diga como saberá quem precisa recebê-lo.
:::
::: solucao
**Quem recebe:** quem leu a tabela nos últimos 90 dias, segundo o registro de acessos do armazenamento, e não segundo o grupo de mensagens. O fechamento de mês e o de trimestre podem ficar fora de uma janela curta.

**Uma versão:** "No dia 14, às 14h, a tabela `viagens` passa a exigir leitores que conheçam vetores de exclusão. Quem usa versão antiga vai receber um erro e parar. O registro mostra 11 programas lendo a tabela, e o seu, `repasse_vans`, está na lista. Há uma cópia de teste em `viagens_teste`, já com o recurso: rode nela até o dia 10 e me responda 'leu' ou 'parou'. Sem a sua resposta, eu não ligo. Se o seu parou, adio e vemos juntos. A mudança é difícil de desfazer, por isso a pressa é menor do que parece."

**Correção, de 0 a 5.** Descobre os leitores por registro, e não por memória (1). Diz a consequência na língua de quem lê (1). Oferece um lugar para testar antes (1). Trata o silêncio como "não", e não como "sim" (1). Avisa que voltar atrás é caro (1). Zera quem só anuncia a data.
:::

**Um degrau acima.** Uma principal deixa de escrever "tabela aberta" no desenho e escreve três coisas no lugar: quais recursos ela exige, quem a lê, e quem pode mudar a exigência. Quem dirige olha para o programa de 2022. Ele pagava 62 empresas toda sexta-feira, e não tinha dono desde que o contrato acabou. A tabela só revelou isso. Pagar uma pessoa para cuidar dele custava menos do que a manhã daquela sexta, e a decisão de não pagar nunca passou pela mesa de ninguém como decisão.

# agora
## Exercícios, do caderno à qualificação
::: exercicio Que arquivos valem?
O log tem: v0 entra A, entra B; v1 sai A, entra C; v2 entra D; v3 sai B, sai C, entra E. Diga $S_1$ e $S_3$. Que arquivos uma limpeza pode apagar, se ninguém precisa voltar antes da versão 2?
:::
::: solucao
$S_1 = \{B, C\}$. $S_2 = \{B, C, D\}$. $S_3 = \{D, E\}$. Para manter as versões 2 e 3 legíveis é preciso guardar B, C, D e E. Só A pode ir.
:::

::: exercicio Teste a pasta
Escreva uma conferência que diga se a leitura direta da pasta daria o mesmo resultado que a tabela. Quando ela diz "igual", você pode ler a pasta?
:::
::: solucao
Compare o conjunto de arquivos Parquet na pasta com $S_v$. Iguais, a leitura direta acerta **hoje**. Não autoriza nada para amanhã: a próxima exclusão, ou uma gravação que caia no meio, muda a resposta. O resultado certo da conferência é "leia pelo log", sempre. Ela serve para outra coisa: medir quanto espaço está ocupado por arquivos que já não valem.
:::

::: exercicio Quanto cabe?
Criar uma anotação leva 150 ms. (a) Quantas por segundo, no máximo? (b) Chegam 400 mudanças por segundo. De que tamanho precisa ser cada lote? (c) Oito gravadoras começam juntas, em rodadas. Quantas tentativas? Quantas foram desperdiçadas?
:::
::: solucao
(a) $1/0{,}15 \approx 6{,}7$. (b) Ao menos $400 \times 0{,}15 = 60$ mudanças por anotação, sem folga nenhuma. Com folga, algumas centenas, ou uma anotação a cada poucos segundos. (c) $8 \cdot 9/2 = 36$ tentativas, 28 delas perdidas. Um só programa que junte o trabalho das oito faz uma tentativa.
:::

::: exercicio O número da versão como trava
Uma colega sugere trocar a gravação condicional por: "liste o log, veja o maior número, grave o seguinte". Mostre a sequência que perde dados. Piora ou melhora se a listagem for sempre atual?
:::
::: solucao
Ana lista e vê 7. Bia lista e vê 7. Ana grava 8. Bia grava 8 por cima. A anotação de Ana sumiu. A listagem estava atual nas duas vezes, então isso não resolve: entre olhar e gravar há um intervalo, e outra pessoa cabe nele. Só a operação que olha **e** grava de uma vez fecha a porta. É o mesmo problema de reservar o último lugar perguntando antes se há lugar.
:::

::: exercicio Duas tabelas, um lote
Desenhe a solução da "senha de lote" para `pedidos` e `itens`. Prove que quem lê pelo lote nunca vê pedido sem itens, e diga o que acontece se a carga cair no meio e recomeçar.
:::
::: solucao
Cada carga tem um número $n$. Ela grava os pedidos com lote $n$, depois os itens com lote $n$, e por último troca, na tabela `pronto`, o número atual por $n$. Quem lê pega primeiro o número $p$ em `pronto` e filtra as duas tabelas por lote até $p$.

**Prova.** Se `pronto` vale $p$, a carga $p$ terminou de gravar as duas tabelas, porque a troca é o último passo, e as anteriores também. As linhas com lote até $p$ já estão nas duas. As de lotes maiores são filtradas. Quem lê vê cargas completas.

**Queda.** Se cair antes da troca, $n$ nunca aparece para ninguém. Ao recomeçar com o mesmo $n$, a carga precisa apagar o que deixou, ou usar um número novo; senão as linhas saem em dobro. É a repetição segura de [aula:idem].

**Limite.** Funciona para acrescentar. Se a carga muda ou apaga linhas antigas, o filtro por lote não esconde a mudança, e quem lê precisa também fixar a versão de cada tabela.
:::

::: exercicio Nível de qualificação: log em arquivos ou em um banco?
Uma secretaria estadual tem 900 tabelas, 40 delas atualizadas a cada minuto por sensores, e o resto por noite. Cinco programas de fornecedores diferentes leem os dados. A equipe tem três pessoas, e uma sabe cuidar de banco. A lei pede que o dado possa sair do fornecedor. Compare guardar os metadados em arquivos com guardá-los em um banco, e recomende.
:::
::: solucao
**A favor dos arquivos.** Nada para manter ligado. A tabela carrega tudo consigo: quem recebe a pasta recebe tudo, o que ajuda a exigência de saída. Cinco leitores diferentes têm mais chance de já conhecer um formato mais antigo.

**A favor do banco.** Quarenta tabelas por minuto em arquivos geram muitos arquivos pequenos e muitas anotações, com limpeza constante. O banco faz isso bem e confirma várias tabelas juntas.

**O que não decide.** Uma anotação por minuto está muito abaixo do teto de algumas por segundo. O argumento da velocidade não se aplica aqui, nem para um lado nem para o outro.

**Uma recomendação.** Arquivos, em um formato que os cinco leitores comprovadamente leem, com as 40 tabelas gravadas a cada cinco minutos, se quem as usa aceitar. Motivos: cinco leitores, uma pessoa só que sabe de banco, e a exigência de saída. **O que mudaria:** precisar atualizar várias tabelas juntas, ou ter um serviço de banco que outra equipe já opera.

**Outra defensável.** Banco gerenciado para as 40, arquivos para o resto. Paga dois jeitos de fazer com uma equipe de três.

**Correção, de 0 a 10.** Testa os cinco leitores, em vez de supor (2). Faz a conta do ritmo e descarta o argumento que não se aplica (2). Pesa a equipe (2). Trata a saída como algo a ensaiar (1). Diz o que a opção escolhida perde (2). Dá um sinal para rever (1).
:::

## Uma pesquisa que cabe em três semanas
**Pergunta.** Quantos programas leem as suas tabelas abertas sem passar pelo log?

**Método.** Ligue o registro de acessos do armazenamento em dez tabelas, por 15 dias. Um leitor correto abre arquivos do log antes dos dados. Separe quem abre Parquet sem ter aberto o log na mesma sessão.

**Dado.** A lista de programas, o dono de cada um, e a diferença entre a soma deles e a da tabela.

**Ameaças.** Um programa pode ter lido o log uma hora antes e guardado. Quinze dias não veem o fechamento do trimestre. E o registro pode identificar pessoas: combine antes para que serve.

# lembrar
## O que é prova, o que foi medido e o que é escolha
| Afirmação | De que tipo é |
|---|---|
| Uma criação única por versão faz a tabela mudar inteira ou não mudar | provado nesta aula |
| Quem lê uma versão não é afetado pelas seguintes | provado, se os arquivos dela continuam no disco |
| Uma tabela aceita no máximo $1/L$ anotações por segundo | provado, no modelo; os autores do Delta falam em algumas por segundo [@armbrust2020] |
| Com muitas gravações pequenas, esses formatos abortam muito | medido, em carga feita para isso, por quem propõe outro sistema [@gotz2026] |
| Um "compatível com S3" pode não servir | observado em um projeto [@fischer2025] |
| Recusar o que não se conhece | escolha: prefere parar a errar |

**Até onde lemos.** Das 12 obras desta aula, duas foram vistas só no resumo: Lorie e Bogart. As páginas de documentação e a especificação foram lidas em 30 de dezembro de 2026. A especificação muda com frequência.

::: debate Metadados em arquivos ou em um banco?
**Em um banco.** Raasveldt e Mühleisen argumentam que os formatos em arquivos já acabaram dependendo de um banco, no catálogo, para trocar o apontador. Se ele está ali, por que não guardar nele todos os metadados? Ganha-se transação entre tabelas e mudança pequena sem arquivo pequeno [@ducklake2025].

**Em arquivos.** Götz e colegas respondem que um coordenador de fora enfraquece o que tornou os formatos abertos úteis, que é qualquer programa entrar sem combinar com ninguém. O sistema deles faz transações entre tabelas só com o armazenamento [@gotz2026, p. 3216-3217].

**O que decide.** Os dois lados têm um produto a defender. Pergunte quem vai ler, e não só quem vai gravar. Muitos leitores que você não controla puxam para arquivos. Muitas mudanças pequenas, feitas por poucos programas seus, puxam para o banco.
:::

## Perguntas em aberto
::: aberto Transações entre tabelas sem coordenador
O caminho de Götz e colegas usa marcações e registros no próprio armazenamento, com um modelo formal publicado [@gotz2026, p. 3223]. **Falta** ver o que acontece quando metade dos programas segue a regra nova e metade não. **Método:** misturar leitores antigos e novos na mesma carga e contar leituras impossíveis. **Ameaça:** em laboratório, todos se comportam.
:::

::: aberto Saber quem lê antes de mudar
A documentação manda conferir todos os leitores atuais e futuros [@databrickscompat], e não diz como. **Pergunta:** que parte dos leitores de uma tabela aberta aparece em algum catálogo? **Dado:** registro de acessos contra catálogo, em algumas organizações. **Mudaria a conclusão:** se quase todos aparecerem, o aviso por catálogo é suficiente.
:::

## Para onde levar isto
- Em [aula:viagem], por quanto tempo voltar atrás e como juntar arquivos.
- Em [aula:occ], o que examinar depois de perder uma corrida.
- Em [aula:iceberg], a comparação entre os formatos.
- Em [aula:contrato], onde escrever a exigência de leitura e quem pode mudá-la.

Duas perguntas para a segunda-feira. **"Quem lê esta pasta sem passar pelo log?"** e "se ligarmos este recurso, qual programa para, e quem recebe a ligação?".
