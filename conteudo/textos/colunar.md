# ideia
## Um arquivo é uma fila, e a tabela precisa caber nela
Uma tabela tem duas dimensões. Um arquivo tem uma: é uma fila de bytes, do primeiro ao último. Toda forma de guardar uma tabela é uma resposta à mesma pergunta: em que ordem as células entram na fila? A tese de Abadi abre com essa observação e aponta os dois caminhos evidentes, linha após linha ou coluna após coluna [@abaditese2008, p. 3].

::: definicao Arranjos por linha, por coluna e por grupo
Seja uma tabela com $n$ linhas e $c$ colunas, e seja $x_{i,j}$ a célula da linha $i$ na coluna $j$.

No arranjo **por linha**, $x_{i,j}$ vem antes de $x_{k,l}$ quando $i < k$, ou quando $i = k$ e $j < l$.

No arranjo **por coluna**, $x_{i,j}$ vem antes de $x_{k,l}$ quando $j < l$, ou quando $j = l$ e $i < k$.

No arranjo **por grupo de linhas**, a tabela é cortada em faixas de $g$ linhas. As faixas ficam em sequência, e dentro de cada faixa vale o arranjo por coluna.
:::

O terceiro arranjo contém os outros dois. Com $g = 1$, cada faixa é uma linha, e ele vira o primeiro. Com $g = n$, há uma faixa só, e ele vira o segundo. O tamanho do grupo é, portanto, um botão que vai de um extremo ao outro. O Parquet usa esse arranjo do meio.

```svg alt="Três fitas com os mesmos dezoito valores. Na primeira, a, b e c se alternam; na segunda, cada letra forma um bloco; na terceira, há dois grupos, cada um com um bloco de cada letra" legenda="Cada quadrado é um valor e cada letra é uma coluna. Para somar a coluna a, siga os quadrados azuis: espalhados na primeira fita, juntos na segunda, em dois pedaços na terceira."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="14" y="28" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">por linha</text><rect x="14.0" y="38" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="23.0" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="34.6" y="38" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="43.6" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="55.2" y="38" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="64.2" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="75.8" y="38" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="84.8" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="96.4" y="38" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="105.4" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="117.0" y="38" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="126.0" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="137.6" y="38" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="146.6" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="158.2" y="38" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="167.2" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="178.8" y="38" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="187.8" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="199.4" y="38" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="208.4" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="220.0" y="38" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="229.0" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="240.6" y="38" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="249.6" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="261.2" y="38" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="270.2" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="281.8" y="38" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="290.8" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="302.4" y="38" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="311.4" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="323.0" y="38" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="332.0" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="343.6" y="38" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="352.6" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="364.2" y="38" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="373.2" y="59" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><text x="14" y="106" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">por coluna</text><rect x="14.0" y="116" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="23.0" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="34.6" y="116" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="43.6" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="55.2" y="116" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="64.2" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="75.8" y="116" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="84.8" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="96.4" y="116" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="105.4" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="117.0" y="116" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="126.0" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="137.6" y="116" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="146.6" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="158.2" y="116" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="167.2" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="178.8" y="116" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="187.8" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="199.4" y="116" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="208.4" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="220.0" y="116" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="229.0" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="240.6" y="116" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="249.6" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="261.2" y="116" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="270.2" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="281.8" y="116" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="290.8" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="302.4" y="116" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="311.4" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="323.0" y="116" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="332.0" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="343.6" y="116" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="352.6" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="364.2" y="116" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="373.2" y="137" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><text x="14" y="184" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">por grupo de linhas</text><rect x="14.0" y="194" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="23.0" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="34.6" y="194" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="43.6" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="55.2" y="194" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="64.2" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="75.8" y="194" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="84.8" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="96.4" y="194" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="105.4" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="117.0" y="194" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="126.0" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="137.6" y="194" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="146.6" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="158.2" y="194" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="167.2" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="178.8" y="194" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="187.8" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="205.4" y="194" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="214.4" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="226.0" y="194" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="235.0" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="246.6" y="194" width="18" height="30" rx="3" fill="#6aaeff" stroke="none"/><text x="255.6" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">a</text><rect x="267.2" y="194" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="276.2" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="287.8" y="194" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="296.8" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="308.4" y="194" width="18" height="30" rx="3" fill="#facc15" stroke="none"/><text x="317.4" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">b</text><rect x="329.0" y="194" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="338.0" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="349.6" y="194" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="358.6" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><rect x="370.2" y="194" width="18" height="30" rx="3" fill="#34d399" stroke="none"/><text x="379.2" y="215" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">c</text><text x="107" y="244" fill="#a9b7c6" font-size="15" text-anchor="middle">grupo 0</text><text x="298" y="244" fill="#a9b7c6" font-size="15" text-anchor="middle">grupo 1</text></svg>
```

As três ordens guardam a mesma informação. Nenhuma célula some nem aparece. O que muda é a **vizinhança**: quais valores ficam lado a lado. Vizinhança importa por dois motivos. O disco, a rede e a memória entregam bytes em pedaços contínuos, então vale mais quem está ao lado do que você quer. E um compressor aproveita semelhança entre vizinhos.

## O arranjo do meio nasceu na memória, não no arquivo
Em 1985, uma proposta chamada DSM dividiu a tabela em uma relação por atributo, para não ler o que a consulta não pede. O custo aparecia depois: juntar de novo as partes de cada registro [@ailamaki2001, p. 169].

Em 2001, Ailamaki e colegas olharam para outro gargalo, o caminho entre a memória e o processador. Eles mantiveram em cada página de disco as mesmas linhas de antes e reorganizaram só o interior da página, com os valores de cada atributo juntos. Chamaram o arranjo de **PAX**. A leitura do disco não mudava em nada. Mesmo assim, consultas de seleção e atualizações em memória ficaram de 17% a 25% mais rápidas, e a espera do processador por dados caiu ao menos 75% em relação à página por linha [@ailamaki2001, p. 169].

Esse resultado separa duas ideias que costumam vir coladas. Ler menos do disco é um ganho. Aproveitar melhor cada pedaço que chega ao processador é outro. A PAX entrega o segundo sem o primeiro.

O grupo de linhas do Parquet e o do ORC são PAX em escala maior [@zeng2023, p. 150]. A página de poucos quilobytes virou uma faixa de muitos megabytes. Com pedaços desse tamanho, cada bloco de coluna já é uma leitura contínua, e o arranjo passa a dar os dois ganhos.

A tese de Zukowski levou a generalização adiante: uma tabela pode ser partida em grupos de colunas, e cada grupo vira um conjunto de blocos PAX. O arranjo por coluna e o PAX puro são casos particulares dessa família [@zukowski2009, p. 81].

## Dos bancos por coluna aos arquivos abertos
A ideia comercial é antiga. O artigo do C-Store, de 2005, já cita Sybase IQ, Addamark e KDB como produtos por coluna em uso [@stonebraker2005, p. 1]. O que o C-Store e o MonetDB/X100 trouxeram foi um conjunto de técnicas de execução: operar sobre dados comprimidos e processar valores em lotes.

Os formatos de arquivo vieram com o Hadoop. Primeiro apareceram dois formatos por linha, o SequenceFile e o Avro. Em 2011 veio o RCFile, por coluna. Dois anos depois saíram o ORC e, um mês mais tarde, o Parquet, criado por Twitter e Cloudera [@zeng2023, p. 149]. O Parquet tomou emprestados o PAX e o método do Dremel, do Google, para guardar listas e objetos aninhados em colunas [@melnik2010].

Há uma diferença de propósito entre as duas gerações. Um banco por coluna controla o dado e o programa que o lê. Um formato aberto controla só o dado, e muitos programas o leem. Por isso ele muda devagar: um arquivo escrito com uma codificação nova é ilegível para o leitor antigo.

## Quatro decisões que os nomes escondem
"JSON, Avro ou Parquet" parece uma escolha entre três coisas do mesmo tipo. São quatro decisões independentes, e cada formato é uma combinação delas.

| Decisão | JSON por linha | Avro | Parquet |
|---|---|---|---|
| Como o valor é escrito | texto | binário | binário |
| Onde fica o esquema | em lugar nenhum; os nomes se repetem | no cabeçalho do arquivo | no rodapé do arquivo |
| Ordem das células | por linha | por linha | por coluna, em grupos |
| Unidade que se comprime | o que quem grava escolher | bloco de registros | página de uma coluna |

Separar as decisões evita um erro comum de diagnóstico. Quem troca JSON por Parquet e vê o arquivo encolher tende a dar o crédito às colunas. Mas mudaram quatro coisas ao mesmo tempo. A parte `preveja` mede uma de cada vez.

A separação também explica um resultado de 2011 com Hadoop. Trocar texto por formato binário, sem mudar a ordem, já deu cerca de três vezes mais desempenho. O formato por coluna veio depois, e somou outro ganho, de uma ordem de grandeza nos trabalhos estudados [@floratou2011, p. 419].

## "Banco colunar" quer dizer duas coisas
Há uma confusão de vocabulário que atrapalha buscas, vagas e decisões. Sistemas como o HBase são chamados de NoSQL colunar, ou de coluna larga. Neles, cada valor tem uma coordenada: chave da linha, família de colunas, coluna e instante. A chave da linha é o caminho de acesso, e o sistema serve para ler e gravar linhas únicas entre bilhões [@santos2019, p. 9-14].

Isso é quase o oposto do Parquet, que serve para varrer muitas linhas de poucas colunas. O parentesco está no nome e na ideia de agrupar colunas, e não na carga que cada um atende.

A pesquisa brasileira mostra os dois lados. Uma dissertação da UnB migrou o cálculo de resultado gerencial de um banco para o HBase, com três famílias de colunas, uma para cada tabela de origem. O processo passou de cerca de 30 horas para perto de duas horas e meia [@santos2019, p. 35]. A comparação troca muitas coisas de uma vez: banco, máquinas, paralelismo e desenho da tabela. Ela não isola o efeito do arranjo, e o autor não afirma isso. Outra, da USP, adaptou ao HBase um teste padronizado de consultas analíticas, justamente porque os testes existentes tinham sido feitos para bancos relacionais centralizados [@scabora2016].

Quando alguém disser "vamos usar um banco colunar", pergunte: para buscar uma linha pela chave, ou para somar uma coluna inteira? A resposta separa os dois sentidos.

# imagine
## O que as fichas e as folhas ensinam, e onde param
A analogia acerta em três pontos. As folhas só funcionam se todas mantêm a **mesma ordem** de pessoas: a terceira linha de cada folha é a mesma pessoa. É assim que um formato por coluna remonta o registro, pela posição, sem repetir um identificador em cada folha. Ela acerta também no custo de juntar uma ficha, que exige abrir todas as folhas. E acerta em um detalhe menos visível: se uma pessoa sai do clube, é preciso mexer em todas as folhas no mesmo lugar.

Ela engana em dois pontos. O primeiro é a escala. No clube, abrir uma folha custa quase o mesmo que abrir uma ficha. Em um computador, o custo de **ir buscar** e o de **trazer** são separados, e na rede o primeiro pode dominar. A parte `rodar` faz essa conta.

O segundo é que as folhas da analogia não encolhem. Uma folha de cidades com 900 vezes a palavra Recife tem 900 linhas. No arquivo, ela vira uma palavra e uma contagem. Essa diferença, e não o número de folhas, responde pela maior parte do número que surpreendeu você na previsão.

A analogia também esconde o grupo de linhas. Um clube com dez milhões de pessoas não usaria uma folha de nomes com dez milhões de linhas. Usaria um maço de folhas para cada bloco de sócias, com um índice na última página. Esse maço é o grupo, e esse índice é o rodapé.

# preveja
## Três previsões que costumam falhar
A primeira previsão ruim é proporcional: "leio uma de três colunas, então leio um terço". Ela supõe que as colunas pesam o mesmo. No exemplo da aula, `valor` tem 618 bytes e `id` tem 8.425. A fração lida depende do **peso** das colunas pedidas, e não da quantidade.

A segunda dá o crédito todo às colunas. A terceira dá o crédito todo ao formato binário. O experimento abaixo muda uma decisão por vez e deixa as duas para trás.

::: experimento Um degrau de cada vez, de JSON a Parquet
Os mesmos 900 pedidos são gravados de cinco modos. Antes de rodar, arrisque: gravar os números em binário, por linha e sem nomes, ocupa mais ou menos que o Parquet sem dicionário?
```python rodar
import json
import struct
import pyarrow as pa
import pyarrow.parquet as pq

n = 900
colunas = {
    "id": list(range(n)),
    "cidade": ["Recife"] * n,
    "valor": list(range(9)) * 100,
}
tabela = pa.table(colunas)
linhas = tabela.to_pylist()

texto = "\n".join(map(json.dumps, linhas))
listas = json.dumps(colunas)
fixo = b"".join(struct.pack("<qI6sq", r["id"], 6, r["cidade"].encode(), r["valor"]) for r in linhas)


def gravada(nome, **opcoes):
    pq.write_table(tabela, nome, compression="none", **opcoes)
    grupo = pq.ParquetFile(nome).metadata.row_group(0)
    return [grupo.column(i).total_compressed_size for i in range(3)]


simples = gravada("simples.parquet", use_dictionary=False)
codigos = gravada("codigos.parquet")
print("JSON por linha, nomes repetidos:", len(texto))
print("JSON por coluna, nomes uma vez: ", len(listas))
print("binário por linha, sem nomes:   ", len(fixo))
print("Parquet sem dicionário:", sum(simples), simples)
print("Parquet com dicionário:", sum(codigos), codigos)
```
:::

Leia de cima para baixo.

- **Os nomes e a pontuação repetidos** custavam mais da metade do JSON. Escrever os nomes uma vez, ainda em texto, leva de 39.489 para 16.121 bytes.
- **O binário de largura fixa** ocupa 23.400 bytes. É *mais* que o texto por coluna. Um número pequeno como 7 ocupa um caractere em texto e oito bytes como inteiro de 64 bits.
- **Trocar linha por coluna**, sem mais nada, quase não muda o total: 23.603 contra 23.400. A diferença são cabeçalhos.
- **Os códigos** fazem o arquivo cair para 9.120 bytes. Os códigos dependem das colunas, porque só uma coluna inteira tem poucos valores distintos.

```svg alt="Quatro barras com o tamanho do arquivo e, em verde, o que a soma precisa ler: 39.489, 23.400, 7.275 e 618 bytes" legenda="A barra cinza é o arquivo; a verde é o que a soma lê. Trocar linha por coluna não encolhe o arquivo: encolhe a parte verde. O dicionário encolhe as duas."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><rect x="14" y="12" width="14" height="14" rx="3" fill="#475569" stroke="none"/><text x="34" y="24" fill="#a9b7c6" font-size="15" text-anchor="start">arquivo inteiro</text><rect x="190" y="12" width="14" height="14" rx="3" fill="#34d399" stroke="none"/><text x="210" y="24" fill="#34d399" font-size="15" text-anchor="start">lido para somar</text><text x="14" y="54" fill="#e6edf3" font-size="15" text-anchor="start">JSON por linha</text><rect x="14" y="61" width="276.4" height="16" rx="3" fill="#475569" stroke="none"/><rect x="14" y="61" width="276.4" height="16" rx="3" fill="#34d399" stroke="none"/><text x="294.4" y="74" fill="#e6edf3" font-size="15" text-anchor="start">39.489 lidos</text><text x="14" y="100" fill="#e6edf3" font-size="15" text-anchor="start">binário por linha</text><rect x="14" y="107" width="163.8" height="16" rx="3" fill="#475569" stroke="none"/><rect x="14" y="107" width="163.8" height="16" rx="3" fill="#34d399" stroke="none"/><text x="181.8" y="120" fill="#e6edf3" font-size="15" text-anchor="start">23.400 lidos</text><text x="14" y="146" fill="#e6edf3" font-size="15" text-anchor="start">Parquet sem dicionário</text><rect x="14" y="153" width="165.2" height="16" rx="3" fill="#475569" stroke="none"/><rect x="14" y="153" width="50.9" height="16" rx="3" fill="#34d399" stroke="none"/><text x="183.2" y="166" fill="#e6edf3" font-size="15" text-anchor="start">7.275 lidos</text><text x="14" y="192" fill="#e6edf3" font-size="15" text-anchor="start">Parquet com dicionário</text><rect x="14" y="199" width="63.8" height="16" rx="3" fill="#475569" stroke="none"/><rect x="14" y="199" width="4.3" height="16" rx="3" fill="#34d399" stroke="none"/><text x="81.8" y="212" fill="#e6edf3" font-size="15" text-anchor="start">618 lidos</text></svg>
```

A conclusão tem duas partes. Trocar a ordem das células não comprime. Ela dá duas *permissões*: a de ler um pedaço do arquivo e a de aplicar um código que só funciona entre valores parecidos. O tamanho menor vem do código.

## Binário não quer dizer pequeno
A intuição de que formato binário é sempre menor também falha fora deste exemplo. Viotti e Kinderkhedia compararam 13 especificações binárias compatíveis com JSON em documentos reais do acervo SchemaStore, que reúne mais de 400. As que dispensam esquema, como BSON e MessagePack, perderam para o JSON comprimido, na mediana e na média. As que usam esquema, como Avro e Protocol Buffers, ganharam. Com compressão e em formato sequencial, ganharam em todos os casos testados [@viotti2022, p. 1].

O motivo é o mesmo do primeiro degrau. O que pesa em um documento JSON pequeno são os nomes e a estrutura. Um formato binário sem esquema continua carregando os nomes. Um compressor comum já elimina boa parte dessa repetição. Só o esquema, conhecido dos dois lados, permite não escrever os nomes.

Um exemplo do estudo dá a dimensão. Para um arquivo de configuração de 1.159 bytes em JSON, o Avro produziu 201 bytes e o BSON, 1.295 [@viotti2022, p. 92]. É um documento só, com muita repetição, e não vale como média.

::: limite O que essa evidência não diz
O estudo mede **tamanho**, e não velocidade. Os documentos são de configuração, em geral um por arquivo. Um arquivo com milhões de eventos iguais tem outra estatística: o compressor vê a repetição entre registros. Para esse caso, meça com os seus dados.
:::

# rodar
## O ganho máximo é uma divisão, e dá para fazê-la antes
Chame de $w_j$ a largura média, em bytes, da coluna $j$ já codificada, e de $Q$ o conjunto de colunas que a consulta pede. A largura da linha é $W = \sum_j w_j$, e a das colunas pedidas é $w_Q = \sum_{j \in Q} w_j$. Para varrer $n$ linhas, o arranjo por linha lê $nW$ bytes e o arranjo por coluna lê $n w_Q$. A razão entre os dois é

$$ \frac{nW}{n\,w_Q} = \frac{W}{w_Q} $$

Ela não depende de $n$. Se a consulta pede uma fração $1/N$ dos bytes, o teto do ganho em leitura é $N$. Harizopoulos e colegas chegaram a esse limite com dois motores escritos do zero, iguais em tudo menos na ordem do disco: a vantagem da coluna tende a 1 quando a consulta pede todos os atributos e chega a $N$ quando ela pede um enésimo da linha [@harizopoulos2006, p. 488].

Essa é a primeira conta a fazer em uma escolha de formato. Para os relatórios da parte de arquitetura, com 3 de 50 colunas de peso parecido, o teto é $50/3 \approx 16{,}7$. Se as três colunas pedidas forem textos longos e as outras 47 forem códigos, o teto pode ser 2.

## Quando o teto não é atingido: pedidos e espera
Ler $w_Q$ bytes espalhados em muitos pedaços não custa o mesmo que lê-los juntos. Suponha um meio de armazenamento com espera $L$ por pedido e vazão $B$. Os pedidos são feitos em série, e a consulta precisa de $p$ pedaços. Ler o arquivo por linha inteiro custa um pedido.

::: teorema Ponto de virada entre linha e coluna
Com pedidos em série, o arranjo por coluna é mais rápido exatamente quando
$$ n > \frac{(p-1)\,L\,B}{W - w_Q} $$
:::
::: demonstracao
O tempo por linha é $L + nW/B$. O tempo por coluna é $pL + n w_Q/B$. A coluna vence quando $pL + n w_Q / B < L + nW/B$. Passando os termos, $(p-1)L < n(W - w_Q)/B$. Como $W > w_Q$ quando alguma coluna fica de fora, dividir por $(W-w_Q)/B$ preserva a desigualdade e dá o resultado. O modelo e a prova são desta aula.
:::

Um exemplo com números inventados: linha de 400 bytes, consulta que pede 24, três colunas em oito grupos de linhas, ou seja, $p = 24$. Com $L = 30$ ms e $B = 1000$ MB/s, a virada fica em

$$ n = \frac{23 \times 0{,}03 \times 10^9}{376} \approx 1{,}8 \text{ milhão de linhas} $$

Abaixo disso, ler o arquivo inteiro por linha seria mais rápido, mesmo trazendo quase 17 vezes mais bytes. O numerador traz o produto $LB$, que é quanto o meio poderia ter entregado enquanto você esperava. Em um disco local ele é pequeno. Em um armazenamento de objetos, de que trata a aula [aula:objeto], ele chega a dezenas de megabytes.

::: experimento A mesma tabela, dois lugares
Um arquivo de 1.000 MB com 50 colunas de 20 MB. Mude a espera, a vazão e o número de blocos.
```python rodar
def tempo_ms(pedidos, megabytes, espera_ms, mb_por_s):
    return pedidos * espera_ms + megabytes / mb_por_s * 1000


def comparar(espera_ms, mb_por_s, blocos):
    por_linha = tempo_ms(1, 1000, espera_ms, mb_por_s)
    for k in (1, 3, 10, 25, 50):
        em_serie = tempo_ms(k * blocos, k * 20, espera_ms, mb_por_s)
        vence = "coluna" if em_serie < por_linha else "linha"
        print(f"  {k:2} colunas: {em_serie:8.0f} ms  {vence}")
    print(f"  arquivo por linha: {por_linha:.0f} ms")


print("disco local, 0,1 ms e 2000 MB/s, 8 blocos")
comparar(0.1, 2000, 8)
print("rede, 30 ms e 1000 MB/s, 8 blocos")
comparar(30, 1000, 8)
print("rede, 30 ms e 1000 MB/s, 1 bloco")
comparar(30, 1000, 1)
```
:::

No disco local, a coluna ganha até quase todas as colunas serem pedidas. Na rede, com oito blocos por coluna, ela perde já com dez colunas. Com um bloco por coluna, a virada anda para perto de 21. Os dados e a consulta são os mesmos.

```svg alt="Gráfico do tempo pelo número de colunas pedidas. A reta do arquivo por linha é horizontal; a de oito blocos por coluna a cruza perto de 4 colunas e a de um bloco perto de 21" legenda="A altura é o tempo na rede do exemplo, com pedidos em série. Os pontos amarelos marcam onde a coluna deixa de ganhar: perto de 4 colunas com 8 blocos, perto de 21 com 1 bloco."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M50 20v190h330" fill="none" stroke="#64748b" stroke-width="2"/><path d="M50 92h320" stroke="#6aaeff" stroke-width="3" fill="none"/><path d="M50 210L88 31" stroke="#f472b6" stroke-width="3" stroke-dasharray="7 4" fill="none"/><path d="M50 210L255 26" stroke="#34d399" stroke-width="3" fill="none"/><circle cx="75" cy="92" r="6" fill="#facc15"/><circle cx="182" cy="92" r="6" fill="#facc15"/><text x="372" y="83.55" fill="#6aaeff" font-size="15" text-anchor="end">arquivo por linha</text><text x="94" y="38" fill="#f472b6" font-size="15" text-anchor="start">8 blocos</text><text x="210" y="150" fill="#34d399" font-size="15" text-anchor="start">1 bloco por coluna</text><text x="114.0" y="230" fill="#a9b7c6" font-size="15" text-anchor="middle">10</text><text x="178.0" y="230" fill="#a9b7c6" font-size="15" text-anchor="middle">20</text><text x="242.0" y="230" fill="#a9b7c6" font-size="15" text-anchor="middle">30</text><text x="306.0" y="230" fill="#a9b7c6" font-size="15" text-anchor="middle">40</text><text x="370.0" y="230" fill="#a9b7c6" font-size="15" text-anchor="middle">50</text><text x="215" y="252" fill="#a9b7c6" font-size="15" text-anchor="middle">colunas pedidas, de 50</text></svg>
```

Leitores de verdade fogem do pior caso de dois modos: fazem muitos pedidos ao mesmo tempo e juntam faixas vizinhas em um pedido só. Com paralelismo perfeito, a espera é paga uma vez, e a coluna volta a ganhar. O modelo em série vale como alerta: quem lê coluna por coluna em um laço, com um pedido de cada vez, está no lado ruim do gráfico. O estudo de Zeng e colegas observou o efeito: em S3, ler um Parquet exige várias idas (o tamanho do rodapé, o rodapé e os blocos), e o tempo de leitura continua visível mesmo com várias linhas de execução [@zeng2023, p. 156].

## O processador também pode ser o gargalo
Até aqui, o tempo foi só de leitura. O modelo de Harizopoulos junta os dois lados. A taxa de linhas por segundo é a menor entre a do disco e a do processador:

$$ R = \min(R_{\text{disco}}, R_{\text{cpu}}) $$

Os autores resumem a máquina em um número, **cpdb**: quantos ciclos de processador passam no tempo em que o disco entrega um byte. O computador do estudo tinha 18 com três discos, e 54 com um só [@harizopoulos2006, p. 497]. Com cpdb alto, o disco é lento em relação ao processador. A leitura manda, e a coluna ganha na proporção dos bytes. Com cpdb baixo, o processador manda, e o custo de juntar valores de várias colunas aparece. No modelo deles, a linha só tem vantagem possível quando ela é estreita, com menos de 20 bytes, e o processador é o recurso escasso [@harizopoulos2006, p. 488].

O modelo tem quase vinte anos, e o seu valor hoje está na pergunta: qual é o recurso escasso na *sua* máquina? A resposta mudou de lado várias vezes. Em 2023, com discos NVMe, Zeng e colegas mediram tempo de leitura desprezível perto do tempo de decodificar [@zeng2023, p. 156]. No S3, a resposta depende da espera, da vazão da rede e de quantas máquinas leem.

## Guardar por coluna e continuar pensando por linha
Se o ganho fosse só de bytes lidos, um arquivo por coluna resolveria em qualquer banco. Abadi, Madden e Hachem testaram essa hipótese em 2008, com um banco comercial por linha e o C-Store, em 13 consultas de um teste de vendas com 60 milhões de linhas na tabela de fatos [@abadi2008].

O banco por linha levou em média 25,7 segundos no desenho tradicional. Com uma tabela por coluna, levou 79,9. Com um índice por coluna, 221,2 [@abadi2008, p. 10]. Imitar colunas o deixou de três a quase nove vezes *mais lento*.

A causa principal é concreta. Cada tabela de uma coluna carregava, por linha, cerca de 8 bytes de cabeçalho e 4 de identificador, além do valor. Uma coluna de inteiros ocupava de 0,7 a 1,1 GB. No C-Store, 240 MB [@abadi2008, p. 9]. Varrer quatro dessas tabelas custava o mesmo que varrer a tabela inteira. E, para remontar a linha, o banco fazia junções caras, porque não sabia que as partes estavam na mesma ordem.

O segundo experimento é o mais instrutivo. Os autores guardaram dentro do C-Store linhas inteiras, só com as colunas de que cada consulta precisava. O volume lido era o mínimo nos dois casos. O tempo médio foi de 4,0 segundos por coluna e 25,9 com as linhas [@abadi2008, p. 9]. Mais de seis vezes de diferença, com leitura parecida. O resto do ganho está na **execução**.

Para localizá-lo, eles desligaram as técnicas uma a uma.

```svg alt="Cinco barras com o tempo médio do C-Store: 4,0 segundos com tudo ligado, 6,4, 7,5, 14,7 e 41,0 com tudo desligado" legenda="Tempo médio das 13 consultas no mesmo sistema por coluna. De cima para baixo, saem técnicas de execução. O dado continua por coluna em todas as barras, e a última é dez vezes mais lenta."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="14" y="26" fill="#e6edf3" font-size="15" text-anchor="start">tudo ligado</text><rect x="14" y="33" width="29.3" height="18" rx="3" fill="#34d399" stroke="none"/><text x="49.3" y="48" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">4,0 s</text><text x="14" y="76" fill="#e6edf3" font-size="15" text-anchor="start">sem processar em blocos</text><rect x="14" y="83" width="46.8" height="18" rx="3" fill="#6aaeff" stroke="none"/><text x="66.8" y="98" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">6,4 s</text><text x="14" y="126" fill="#e6edf3" font-size="15" text-anchor="start">sem junção invisível (blocos ligados)</text><rect x="14" y="133" width="54.9" height="18" rx="3" fill="#6aaeff" stroke="none"/><text x="74.9" y="148" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">7,5 s</text><text x="14" y="176" fill="#e6edf3" font-size="15" text-anchor="start">sem compressão nem junção invisível</text><rect x="14" y="183" width="107.6" height="18" rx="3" fill="#facc15" stroke="none"/><text x="127.6" y="198" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">14,7 s</text><text x="14" y="226" fill="#e6edf3" font-size="15" text-anchor="start">sem nada disso: monta a linha no início</text><rect x="14" y="233" width="300.0" height="18" rx="3" fill="#fb8b8b" stroke="none"/><text x="320.0" y="248" fill="#e6edf3" font-size="16" text-anchor="start" font-weight="700">41,0 s</text></svg>
```

- **Processar em blocos**: aplicar a operação a um lote de valores, em vez de chamar uma função por valor.
- **Compressão**: além de ler menos, operar direto sobre o código. Rendeu quase duas vezes em média, e dez vezes nas consultas que usavam as colunas ordenadas.
- **Junção invisível**: transformar o filtro da dimensão em um filtro sobre a chave na tabela de fatos.
- **Materialização tardia**: adiar a montagem da linha até o fim do plano. Rendeu quase três vezes, porque os filtros descartam a maior parte das linhas antes que alguém gaste tempo montando-as [@abadi2008, p. 12].

A primeira técnica tem uma história própria. Em 2005, o MonetDB/X100 mostrou que os bancos da época usavam mal o processador porque interpretavam o plano linha por linha. Processar vetores de valores de uma coluna deixou o motor de dez a cem vezes mais rápido que a tecnologia anterior, no teste dos autores [@boncz2005, p. 1]. O arranjo por coluna em memória é o que torna esse laço curto e previsível.

Com tudo desligado, o C-Store passou a se comportar como um banco por linha, embora o disco continuasse por coluna.

::: experimento Contar sem abrir
Uma coluna ordenada com 150 mil valores tem só 30 sequências. A contagem pode ser feita sobre as sequências. Os números entre parênteses são o resultado e quantos passos o laço deu.
```python rodar
from itertools import groupby


def montar_dias():
    return [d for d in range(1, 31) for _ in range(5000)]


dias = montar_dias()
sequencias = [(v, len(list(g))) for v, g in groupby(dias)]


def contar_valor_a_valor(minimo):
    passos = contagem = 0
    for dia in dias:
        passos += 1
        contagem += dia >= minimo
    return contagem, passos


def contar_por_sequencia(minimo):
    passos = contagem = 0
    for dia, tamanho in sequencias:
        passos += 1
        contagem += tamanho if dia >= minimo else 0
    return contagem, passos


print("valor a valor:", contar_valor_a_valor(21))
print("por sequência:", contar_por_sequencia(21))
```
:::

Cinco mil vezes menos passos, com o mesmo resultado, e nada foi descomprimido. Esse ganho não existe em um formato comprimido por gzip: ali é preciso abrir tudo para olhar um valor. É por isso que a tese de Abadi defende um executor desenhado para colunas, em vez de um banco comum com arquivos por coluna [@abaditese2008, p. 3].

::: debate A coluna exige um banco novo?
**Abadi, Madden e Hachem** concluem que, sem mudanças profundas no motor, um banco por linha não alcança o desempenho de um por coluna [@abadi2008]. **Bruno**, da Microsoft, contestou no ano seguinte. Ele concorda que uma tabela por coluna falha, e pela mesma razão: o identificador obrigatório impede comprimir. Mas mostra que estruturas auxiliares, montadas em um banco comum e sem alterações, reproduzem muitos dos ganhos. Admite limites nas consultas mais complexas e prevê que os bancos tradicionais absorveriam a técnica [@bruno2009, p. 1-2].

Os dois podem estar certos, porque testam coisas diferentes. Os primeiros recusam a imitação genérica, uma tabela por coluna. O segundo monta estruturas pensadas para o conjunto de consultas, como visões materializadas. Elas também foram a melhor opção do banco por linha no estudo de 2008, com 10,2 segundos. A pergunta que resta é de custo: quem mantém as estruturas quando as consultas mudam?
:::

# linhas
## Os 618 bytes, abertos à mão
A linha 12 do programa mostra 618 bytes para 900 valores de 64 bits, que ocupariam 7.200. A especificação das codificações do Parquet permite refazer essa conta [@parquetenc].

A coluna tem duas partes. A **página de dicionário** guarda cada valor distinto uma vez: nove inteiros de oito bytes, 72 bytes. A **página de dados** guarda, no lugar de cada valor, a posição dele no dicionário. Nove posições cabem em 4 bits, porque $2^3 < 9 \le 2^4$. Então 900 códigos ocupam 450 bytes. O resto são cabeçalhos, a marca de valores presentes e o arredondamento de que trata o próximo experimento.

De modo geral, uma coluna com $n$ valores e $d$ distintos, de largura $w$ bytes, ocupa cerca de

$$ d\,w + \frac{n \lceil \log_2 d \rceil}{8} \text{ bytes} $$

contra $n w$ sem dicionário. A troca compensa quando $d$ é pequeno perto de $n$. Isso é comum: em uma coleção de dados reais, mais de 80% das colunas inteiras e 60% das de texto tinham menos de um valor distinto a cada cem linhas [@zeng2023, p. 153].

::: experimento Ler a página sem a biblioteca
O programa grava a coluna `valor`, pega os bytes crus da página de dados e desfaz os códigos seguindo a especificação. A coluna aqui não aceita ausentes, e por isso tem 615 bytes em vez de 618.
```python rodar
import pyarrow as pa
import pyarrow.parquet as pq


def varint(dados, i):
    valor, desloca = 0, 0
    while True:
        byte = dados[i]
        valor |= (byte & 127) << desloca
        i, desloca = i + 1, desloca + 7
        if byte < 128:
            return valor, i


def abrir_codigos(dados, largura, total):
    saida, i = [], 0
    while len(saida) < total:
        cabeca, i = varint(dados, i)
        if cabeca & 1:
            tamanho = (cabeca >> 1) * largura
            bits = int.from_bytes(dados[i : i + tamanho], "little")
            for k in range((cabeca >> 1) * 8):
                saida.append(bits >> (k * largura) & (2**largura - 1))
        else:
            tamanho = (largura + 7) // 8
            codigo = int.from_bytes(dados[i : i + tamanho], "little")
            saida += [codigo] * (cabeca >> 1)
        i += tamanho
    return saida[:total]


valores = list(range(9)) * 100
pq.write_table(
    pa.table({"valor": valores}).cast(pa.schema([pa.field("valor", pa.int64(), nullable=False)])),
    "v.parquet",
    compression="none",
)
bloco = pq.ParquetFile("v.parquet").metadata.row_group(0).column(0)
bruto = open("v.parquet", "rb").read()
fim = bloco.dictionary_page_offset + bloco.total_compressed_size
paginas = bruto[bloco.data_page_offset : fim]
corpo = paginas[-(1 + 2 + 904 * 4 // 8) :]
print("coluna inteira:", bloco.total_compressed_size, "bytes")
print("largura do código:", corpo[0], "bits")
print("cabeçalho da sequência:", varint(corpo, 1)[0])
codigos = abrir_codigos(corpo[1:], corpo[0], 900)
print("primeiros códigos:", codigos[:12])
print("volta aos valores:", codigos == valores)
```
:::

O primeiro byte do corpo é a largura do código, 4. Depois vêm **sequências**, cada uma com um cabeçalho. O último bit do cabeçalho diz o tipo. Se é 1, seguem códigos empacotados, em grupos de oito. Se é 0, segue um único código, repetido o número de vezes que o cabeçalho informa. O 127 quer dizer: empacotada, com 63 grupos de oito, ou 504 códigos. Uma segunda sequência traz os que faltam. Como os grupos têm oito códigos, 900 vira 904, e os quatro que sobram são ignorados.

O byte do número 127 é um **varint**: usa sete bits por byte para o valor e um bit para dizer se o número continua. Você vai revê-lo no Avro.

## O dicionário pode atrapalhar, e atrapalhou aqui
A coluna `id` ocupou 8.425 bytes. Sem compressão nenhuma, 900 inteiros ocupam 7.200. O Parquet a deixou *maior*.

A explicação está na fórmula acima, com $d = n$. O dicionário guarda os 900 valores, 7.200 bytes. Depois, cada linha guarda um código de 10 bits, mais 1.125 bytes. O dicionário não economizou nada e cobrou os códigos. O programa que grava Parquet tenta, por padrão, o dicionário em toda coluna, qualquer que seja o tipo, e só desiste quando ele passa de um limite, 1 MB nas configurações estudadas [@zeng2023, p. 150]. Novecentos valores não chegam perto do limite.

::: experimento Três codificações para o mesmo identificador
A codificação delta guarda a diferença entre vizinhos. Compare a coluna em ordem e a mesma coluna embaralhada.
```python rodar
import io
import pyarrow as pa
import pyarrow.parquet as pq


def bytes_da_coluna(valores, **opcoes):
    saida = io.BytesIO()
    tabela = pa.table({"id": valores})
    pq.write_table(tabela, saida, compression="none", **opcoes)
    grupo = pq.ParquetFile(saida).metadata.row_group(0)
    return grupo.column(0).total_compressed_size


def tres_modos(rotulo, valores):
    padrao = bytes_da_coluna(valores)
    puro = bytes_da_coluna(valores, use_dictionary=False)
    delta = bytes_da_coluna(
        valores,
        use_dictionary=False,
        column_encoding={"id": "DELTA_BINARY_PACKED"},
    )
    print(f"{rotulo}: padrão {padrao}, puro {puro}, delta {delta}")


em_ordem = list(range(900))
misturado = sorted(em_ordem, key=lambda i: i * 577 % 900)
tres_modos("em ordem", em_ordem)
tres_modos("misturado", misturado)
print("mesmos números:", sorted(misturado) == em_ordem)
```
:::

Em ordem, a coluna cai de 8.425 para 99 bytes. Embaralhada, para 1.305. As outras duas codificações não veem diferença entre as duas, porque nenhuma olha para o vizinho. A informação que a codificação delta aproveita é a **ordem**, e a ordem não aparece no esquema nem na contagem de distintos.

Quem escolhe bem? Zeng e colegas defendem o dicionário como padrão, por causa da pouca variedade dos dados reais, e reconhecem que falta um seletor para quando ele falha [@zeng2023, p. 155]. O BtrBlocks põe a escolha no centro: tira uma amostra de cada bloco e testa as codificações candidatas [@kuschewski2023]. O preço é gravar mais devagar, e ter um formato com mais casos para todo leitor implementar.

## Quantas sequências uma ordem produz
Guardar valor e contagem rende quando a coluna tem poucas **sequências**, isto é, trechos de valores iguais. Ordenar a tabela cria sequências. Mas só se ordena uma tabela de um jeito, e as colunas disputam essa ordem.

::: teorema Limite de sequências em ordem lexicográfica
Ordene uma tabela de $n$ linhas pelas colunas $1, 2, \dots, c$, nessa prioridade, e seja $N_j$ o número de valores distintos da coluna $j$. A coluna $i$ tem no máximo $\min(n,\; N_1 N_2 \cdots N_i)$ sequências.
:::
::: demonstracao
Considere os prefixos formados pelas $i$ primeiras colunas. Na ordem lexicográfica, as linhas com o mesmo prefixo ficam juntas, em um único trecho. Dentro do trecho, a coluna $i$ é constante, porque faz parte do prefixo. Então o número de sequências da coluna $i$ não passa do número de prefixos distintos, que é no máximo $N_1 \cdots N_i$. Uma sequência tem ao menos uma linha, então também não passa de $n$.
:::

Some o limite sobre as colunas e a recomendação aparece: ponha primeiro a coluna com **menos valores distintos**. Ela entra em todos os produtos, então um $N_1$ grande estraga todas as colunas seguintes.

::: experimento Seis ordens para a mesma tabela
Vinte mil pedidos, com 3 status, 40 cidades e 2.000 clientes. Conte as sequências nas três colunas somadas.
```python rodar
import itertools
import random


def sequencias(tabela):
    total = 0
    for coluna in zip(*tabela):
        total += 1 + sum(a != b for a, b in zip(coluna, coluna[1:]))
    return total


def ordenar(tabela, chave):
    return sorted(tabela, key=lambda p: [p[i] for i in chave])


sorteio = random.Random(8)
nomes = ("status", "cidade", "cliente")
tamanhos = (3, 40, 2000)
listas = [sorteio.choices(range(t), k=20000) for t in tamanhos]
pedidos = list(zip(*listas))
print("sem ordem:", sequencias(pedidos))
for chave in itertools.permutations(range(3)):
    posto = ordenar(pedidos, chave)
    rotulo = ", ".join(nomes[i] for i in chave)
    print(f"{rotulo}: {sequencias(posto)}")
```
:::

Status, cidade, cliente dá 19.343, a menor soma. O limite do teorema para essa ordem é $3 + 120 + 20.000 = 20.123$. Começar pelo cliente dá até 33.081. A economia toda vem das duas colunas de poucos valores. A terceira continua com quase uma sequência por linha em qualquer ordem que não a favoreça.

A regra é boa, e não é sempre ótima. Lemire e Kaser provaram que, em tabelas uniformes com muitos valores, ordenar pelas colunas em cardinalidade crescente é assintoticamente ótimo. Provaram também que achar a melhor ordem das linhas é NP-difícil, e que achar a melhor ordem das colunas também é [@lemirekaser2011, p. 1-2]. Na prática, usa-se a regra e mede-se.

Há uma tensão com outra finalidade. A mesma ordem decide quais trechos uma consulta pode pular pelos mínimos e máximos, assunto da aula [aula:parquet]. A coluna que melhor comprime pode não ser a que os filtros usam.

## O que se perde ao separar as colunas
Comprimir coluna a coluna tem um custo que raramente se menciona. Se a cidade determina o estado, guardar os dois separados paga duas vezes pela mesma informação. A entropia de Shannon mede quanto.

A **entropia** $H(X)$ é o número médio mínimo de bits por valor para guardar uma longa lista de valores independentes com a distribuição de $X$.

::: teorema Separar colunas nunca ganha da linha inteira
Para colunas $X_1, \dots, X_c$ de uma linha sorteada,
$$ H(X_1, \dots, X_c) \le \sum_{j=1}^{c} H(X_j) $$
com igualdade se, e somente se, as colunas são independentes.
:::
::: demonstracao
Seja $p(x)$ a probabilidade da linha $x = (x_1, \dots, x_c)$ e $q(x) = \prod_j p_j(x_j)$ o produto das probabilidades de cada coluna. A diferença entre os lados é
$$ \sum_j H(X_j) - H(X_1,\dots,X_c) = \sum_x p(x) \log_2 \frac{p(x)}{q(x)} $$
Como $\ln t \le t - 1$, com igualdade só em $t = 1$, vale
$$ -\sum_x p(x) \ln \frac{p(x)}{q(x)} = \sum_x p(x) \ln \frac{q(x)}{p(x)} \le \sum_x p(x)\left(\frac{q(x)}{p(x)} - 1\right) \le 1 - 1 = 0 $$
com as somas sobre as linhas de $p(x) > 0$. Logo a diferença é maior ou igual a zero. Ela é zero só se $q(x) = p(x)$ em todas elas, que é a definição de independência. O resultado é clássico; a prova está escrita aqui para ser conferida.
:::

::: experimento Data de envio e data de chegada
O envio cai em um de mil dias. A chegada vem de um a sete dias depois. Compare guardar as duas datas separadas, juntas, ou o envio e a diferença.
```python rodar
import random
from collections import Counter
from math import log2


def entropia(valores):
    n = len(valores)
    return -sum(c / n * log2(c / n) for c in Counter(valores).values())


sorteio = random.Random(8)
envio = sorteio.choices(range(1000), k=200000)
espera = sorteio.choices(range(1, 8), k=200000)
chegada = list(map(sum, zip(envio, espera)))
separadas = entropia(envio) + entropia(chegada)
juntas = entropia(list(zip(envio, chegada)))
print(f"envio: {entropia(envio):.2f} bits por linha")
print(f"chegada: {entropia(chegada):.2f} bits por linha")
print(f"separadas: {separadas:.2f}   juntas: {juntas:.2f}")
print(f"envio e diferença: {entropia(envio) + entropia(espera):.2f}")
```
:::

Separadas, 19,93 bits por linha. Juntas, 12,75. O valor teórico é $\log_2 1000 + \log_2 7 \approx 12{,}77$. A diferença, 7,2 bits por linha, é o preço de fingir que as datas não se conhecem. Guardar a **diferença** em vez da segunda data recupera quase tudo, e mantém duas colunas.

O Parquet não faz isso entre colunas. Raman e Swart propuseram, em 2006, codificar juntas as colunas ligadas entre si, e provaram que o método deles fica a no máximo 4,3 bits por linha da entropia [@raman2006, p. 858]. Em 2024, o Corra voltou à ideia para formatos abertos, com a diferença em relação a uma coluna de referência, e relatou economia de 58,3% em uma data de recebimento do teste TPC-H e de 53,7% em um código postal de dados reais [@corra2024, p. 1].

Há mais uma informação escondida na tabela, e ela costuma ser inútil: a ordem das linhas. Uma tabela relacional é um conjunto, sem ordem. Se as $m$ linhas são todas diferentes, há $m!$ filas possíveis para o mesmo conjunto, e guardar uma delas em particular gasta até $\log_2 m!$ bits. Para 900 linhas são 7.540 bits, ou 943 bytes. Raman e Swart usam essa folga: ordenam as linhas codificadas e guardam diferenças [@raman2006, p. 858-860]. É a mesma razão por que ordenar antes de gravar um Parquet costuma encolhê-lo.

## O Avro, byte a byte
O registro em Avro é escrito campo após campo, na ordem do esquema, sem nomes e sem separadores. Inteiros usam varint com **zigue-zague**, que alterna positivos e negativos (0, −1, 1, −2 viram 0, 1, 2, 3) para que números pequenos de qualquer sinal fiquem curtos. Textos levam o tamanho antes [@avrospec].

::: experimento Um registro em dez bytes
O programa segue a especificação para três campos. Confira na saída: `0c` é o tamanho 6 em zigue-zague, e os seis bytes seguintes são as letras de Recife.
```python rodar
def varint(numero):
    zigue = numero * 2 if numero >= 0 else -numero * 2 - 1
    saida = bytearray()
    while zigue > 127:
        saida.append(zigue & 127 | 128)
        zigue >>= 7
    return bytes(saida + bytes([zigue]))


def texto(palavra):
    dados = palavra.encode()
    return varint(len(dados)) + dados


esquema = [("id", varint), ("cidade", texto), ("valor", varint)]


def registro(linha):
    return b"".join(grava(linha[campo]) for campo, grava in esquema)


pedido = {"id": 300, "cidade": "Recife", "valor": 45}
print(
    "300 vira",
    varint(300).hex(" "),
    "e -1 vira",
    varint(-1).hex(),
)
print("registro:", registro(pedido).hex(" "))
print("bytes:", len(registro(pedido)))
todos = b"".join(registro({"id": i, "cidade": "Recife", "valor": i % 9}) for i in range(900))
print("900 pedidos:", len(todos), "bytes")
```
:::

Os 900 pedidos ocupam 8.936 bytes, *menos* que os 9.120 do Parquet com dicionário. Se a tarefa é guardar ou transmitir tudo, o formato por linha empata ou ganha neste exemplo. O Parquet ganha quando a tarefa é somar uma coluna: 618 contra 8.936.

Repare no que falta no registro: nada nele diz que o segundo campo é uma cidade. Sem o esquema de quem escreveu, os bytes são ilegíveis. Por isso o arquivo Avro leva o esquema no cabeçalho, e depois uma sequência de blocos. Cada bloco informa quantos registros tem, seu tamanho e, no fim, uma marca de 16 bytes sorteada para aquele arquivo [@avrospec]. A marca permite que um leitor caia no meio de um arquivo grande, procure a próxima marca e comece dali. É assim que várias máquinas dividem um arquivo por linha.

Na leitura, valem dois esquemas: o de quem escreveu e o de quem lê. A especificação define como casá-los, campo por nome, com valores padrão e com promoções como a de `int` para `long` [@avrospec]. Como usar isso sem quebrar ninguém é assunto da aula [aula:evolucao].

## Listas dentro de colunas
JSON aceita uma lista dentro de um registro. Como guardar em uma coluna os itens de um pedido, se cada pedido tem um número diferente deles? Guardar só os valores perde a fronteira entre os pedidos.

A solução do Dremel, adotada pelo Parquet, anexa a cada valor dois números pequenos. O **nível de repetição** diz em que lista do caminho o valor é uma continuação, e zero abre um registro novo. O **nível de definição** diz até onde o caminho existe, e distingue lista ausente, lista vazia e item ausente [@melnik2010, p. 332].

```svg alt="À esquerda, quatro pedidos com listas de itens; à direita, seis entradas da coluna, cada uma com o nível de repetição r, o nível de definição d e o valor" legenda="Leia cada linha da direita. r=0 abre um pedido novo, r=1 continua a lista. d diz até onde o caminho existe: 0 sem lista, 1 lista vazia, 2 item ausente, 3 item presente."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="14" y="24" fill="#6aaeff" font-size="16" text-anchor="start" font-weight="700">pedidos</text><text x="212" y="24" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">coluna de itens</text><rect x="14" y="38" width="160" height="62" rx="6" fill="#17202c" stroke="#6aaeff"/><text x="24" y="74.0" fill="#e6edf3" font-size="15" text-anchor="start">[café, pão]</text><rect x="14" y="108" width="160" height="27" rx="6" fill="#17202c" stroke="#6aaeff"/><text x="24" y="126.5" fill="#e6edf3" font-size="15" text-anchor="start">[ ] lista vazia</text><rect x="14" y="143" width="160" height="27" rx="6" fill="#17202c" stroke="#6aaeff"/><text x="24" y="161.5" fill="#e6edf3" font-size="15" text-anchor="start">ausente</text><rect x="14" y="178" width="160" height="62" rx="6" fill="#17202c" stroke="#6aaeff"/><text x="24" y="214.0" fill="#e6edf3" font-size="15" text-anchor="start">[chá, ausente]</text><rect x="212" y="38" width="174" height="27" rx="5" fill="#17202c" stroke="#facc15"/><text x="222" y="57" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">r=0</text><text x="264" y="57" fill="#c084fc" font-size="15" text-anchor="start" font-weight="700">d=3</text><text x="308" y="57" fill="#e6edf3" font-size="15" text-anchor="start">café</text><path d="M176 51h32" stroke="#64748b" stroke-width="2"/><rect x="212" y="73" width="174" height="27" rx="5" fill="#17202c" stroke="#475569"/><text x="222" y="92" fill="#a9b7c6" font-size="15" text-anchor="start" font-weight="700">r=1</text><text x="264" y="92" fill="#c084fc" font-size="15" text-anchor="start" font-weight="700">d=3</text><text x="308" y="92" fill="#e6edf3" font-size="15" text-anchor="start">pão</text><path d="M176 86h32" stroke="#64748b" stroke-width="2"/><rect x="212" y="108" width="174" height="27" rx="5" fill="#17202c" stroke="#facc15"/><text x="222" y="127" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">r=0</text><text x="264" y="127" fill="#c084fc" font-size="15" text-anchor="start" font-weight="700">d=1</text><text x="308" y="127" fill="#a9b7c6" font-size="15" text-anchor="start">vazia</text><path d="M176 121h32" stroke="#64748b" stroke-width="2"/><rect x="212" y="143" width="174" height="27" rx="5" fill="#17202c" stroke="#facc15"/><text x="222" y="162" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">r=0</text><text x="264" y="162" fill="#c084fc" font-size="15" text-anchor="start" font-weight="700">d=0</text><text x="308" y="162" fill="#a9b7c6" font-size="15" text-anchor="start">ausente</text><path d="M176 156h32" stroke="#64748b" stroke-width="2"/><rect x="212" y="178" width="174" height="27" rx="5" fill="#17202c" stroke="#facc15"/><text x="222" y="197" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">r=0</text><text x="264" y="197" fill="#c084fc" font-size="15" text-anchor="start" font-weight="700">d=3</text><text x="308" y="197" fill="#e6edf3" font-size="15" text-anchor="start">chá</text><path d="M176 191h32" stroke="#64748b" stroke-width="2"/><rect x="212" y="213" width="174" height="27" rx="5" fill="#17202c" stroke="#475569"/><text x="222" y="232" fill="#a9b7c6" font-size="15" text-anchor="start" font-weight="700">r=1</text><text x="264" y="232" fill="#c084fc" font-size="15" text-anchor="start" font-weight="700">d=2</text><text x="308" y="232" fill="#a9b7c6" font-size="15" text-anchor="start">ausente</text><path d="M176 226h32" stroke="#64748b" stroke-width="2"/><text x="200" y="262" fill="#a9b7c6" font-size="15" text-anchor="middle">r=0 abre um pedido novo</text></svg>
```

::: experimento Desmontar e remontar
Quatro pedidos: um com dois itens, um com lista vazia, um sem lista e um com um item ausente. A última linha mostra o que restaria sem os níveis.
```python rodar
def desmontar(pedidos):
    coluna = []
    for pedido in pedidos:
        if pedido is None:
            coluna.append((0, 0, None))
        elif not pedido:
            coluna.append((0, 1, None))
        for i, item in enumerate(pedido or []):
            nivel = 2 if item is None else 3
            coluna.append((0 if i == 0 else 1, nivel, item))
    return coluna


def remontar(coluna):
    pedidos = []
    for repete, define, item in coluna:
        if repete == 0:
            pedidos.append(None if define == 0 else [])
        if define >= 2:
            pedidos[-1].append(item)
    return pedidos


pedidos = [["café", "pão"], [], None, ["chá", None]]
coluna = desmontar(pedidos)
for repete, define, item in coluna:
    print(f"r={repete} d={define} {item}")
print("voltou igual:", remontar(coluna) == pedidos)
print("sem níveis:", [item for _, _, item in coluna if item])
```
:::

::: teorema A codificação não perde nada
Para uma lista opcional de itens opcionais, `remontar(desmontar(P)) = P` para toda sequência $P$ de pedidos.
:::
::: demonstracao
Cada pedido gera ao menos uma entrada, e a primeira entrada dele, e só ela, tem $r = 0$. Então os zeros marcam exatamente os inícios dos pedidos, e resta provar o resultado para um pedido. Há três casos. Pedido ausente gera só $(0, 0)$, e `remontar` devolve ausente, porque nenhum outro caso produz $d = 0$. Lista vazia gera só $(0, 1)$, e `remontar` abre uma lista e não acrescenta nada, porque $d < 2$. Lista com $k \ge 1$ itens gera $k$ entradas na mesma ordem, todas com $d \ge 2$. A primeira abre a lista, e cada uma acrescenta seu item, presente se $d = 3$ e ausente se $d = 2$. Nos três casos o pedido volta igual.
:::

O artigo do Dremel afirma o resultado geral, com qualquer profundidade, e omite a prova por falta de espaço [@melnik2010, p. 332]. Tente estendê-la: a indução é sobre a profundidade do caminho.

O ORC guarda outra coisa: para cada lista, o tamanho, e para cada campo opcional, um bit de presença. A troca é clara. Com níveis, ler um campo exige só a coluna dele, mas a informação sobre os pais se repete em todos os filhos. Com tamanhos, nada se repete, e a leitura precisa também das colunas dos pais [@melnik2020, p. 3467-3468].

# quebre
## O JSON aceita mais do que você imagina
O erro da parte curta, um número entre aspas, é o mais visível porque dá exceção. Há três que passam calados, e os três estão previstos na norma ou tolerados por bibliotecas.

::: experimento Três perdas sem mensagem de erro
Leia o mesmo inteiro com e sem a conversão para binary64, um objeto com nome repetido e um valor que a norma proíbe.
```python rodar
import json

original = '{"conta": 9007199254740993, "valor": 0.1}'
em_python = json.loads(original)
em_binario64 = json.loads(original, parse_int=float)
print("inteiro exato:", em_python["conta"])
print("como binary64:", int(em_binario64["conta"]))
print("perda:", em_python["conta"] - int(em_binario64["conta"]))

repetido = '{"valor": 30, "valor": 45}'
print("último nome vence:", json.loads(repetido))
print(
    "todos os pares:",
    json.loads(repetido, object_pairs_hook=list),
)
print("fora da norma, e aceito:", json.loads('{"valor": NaN}'))
```
:::

**Inteiros grandes.** A RFC 8259 permite que cada programa limite a precisão dos números. Ela recomenda contar só com binary64, o formato de ponto flutuante mais comum, em que os inteiros são exatos entre $-(2^{53}) + 1$ e $2^{53} - 1$ [@rfc8259]. O Python lê o inteiro exato. Uma linguagem que guarda todo número em binary64 devolve outro, com uma unidade a menos. Se o número identifica uma conta, é a conta de outra pessoa. O remédio usual é mandar identificadores longos como texto, com o tipo declarado no contrato.

**Nomes repetidos.** A norma diz que os nomes *deveriam* ser únicos. Quando não são, o comportamento é imprevisível: muitos programas ficam com o último, outros dão erro, outros devolvem todos [@rfc8259]. Dois sistemas que discordam sobre qual `valor` vale são também um problema de segurança, porque um pode validar o primeiro e o outro pagar o segundo.

**NaN e infinito.** A gramática não os permite [@rfc8259], e a biblioteca do Python os aceita por padrão. O arquivo que você gerou sem erro pode ser recusado por quem o recebe.

Avro e Parquet fecham as três portas do mesmo modo: o tipo está no esquema, e cada campo aparece uma vez. Isso não torna o dado correto. Um `valor` negativo continua sendo um inteiro válido.

## Buscar uma linha em um arquivo por coluna
Um erro de projeto frequente é servir uma tela de detalhe, que mostra um registro, direto de arquivos Parquet pensados para relatórios.

::: experimento Quanto se abre para ler uma linha
Uma tabela de 100 mil linhas e oito colunas de inteiros. O programa lê, no cabeçalho da primeira página de cada coluna, quantos bytes é preciso abrir para chegar a uma linha.
```python rodar
import io
import pyarrow as pa
import pyarrow.parquet as pq


def tamanho_da_pagina(bruto, inicio):
    # O segundo campo do cabeçalho é o tamanho, em varint.
    i, valor, desloca = inicio + 3, 0, 0
    while True:
        valor |= (bruto[i] & 127) << desloca
        if bruto[i] < 128:
            return valor >> 1
        i, desloca = i + 1, desloca + 7


def montar(n):
    return pa.table({f"c{i}": [(j * 7919 + i) % 99991 for j in range(n)] for i in range(8)})


tabela = montar(100000)
for linhas in (20000, 2000, 200):
    saida = io.BytesIO()
    pq.write_table(
        tabela,
        saida,
        compression="none",
        use_dictionary=False,
        max_rows_per_page=linhas,
        write_batch_size=200,
    )
    bruto = saida.getvalue()
    grupo = pq.ParquetFile(saida).metadata.row_group(0)
    lidos = sum(tamanho_da_pagina(bruto, grupo.column(i).data_page_offset) for i in range(8))
    print(f"{linhas:5} linhas por página: abrir {lidos:7} bytes")
print("a linha pedida tem", 8 * 8, "bytes de dados")
```
:::

Com 20 mil linhas por página, abrem-se 1,28 milhão de bytes para obter 64. A razão entre o que se lê e o que se queria se chama **amplificação de leitura**, e aqui ela é de 20 mil vezes. Páginas de 200 linhas a reduzem para 200 vezes. O preço são mais cabeçalhos.

Por muito tempo isso foi tratado como uma fraqueza natural das colunas. Um estudo de 2025 contesta. Ajustando o tamanho de página e outras opções, o mesmo Parquet ficou mais de 60 vezes mais rápido em leitura aleatória do que com as opções padrão, em um disco NVMe [@pace2025, p. 1]. O dicionário era um dos vilões: com ele ligado, em dados sorteados, o desempenho caía para 2% do ideal [@pace2025, p. 9]. Os autores são os criadores de um formato concorrente, o Lance, o que recomenda cautela com a parte em que o Lance vence. Mas o resultado sobre o Parquet joga contra o interesse deles, e por isso convence mais.

Em um armazenamento de objetos a conta é outra. O mesmo artigo mede que leituras menores que cerca de 100 KB não ficam mais rápidas no S3 [@pace2025, p. 1]. Diminuir a página abaixo disso economiza bytes e não economiza tempo.

## Gravar uma linha por vez
O arranjo por coluna só existe depois que há várias linhas para arranjar. Gravar registro por registro desfaz o formato.

::: experimento O custo do rodapé
Primeiro, 100 linhas com cada vez mais colunas. Depois, 1.000 linhas de três colunas, em grupos cada vez menores.
```python rodar
import io
import pyarrow as pa
import pyarrow.parquet as pq


def medir(colunas, linhas, por_grupo):
    tabela = pa.table({f"c{i:04}": list(range(linhas)) for i in range(colunas)})
    saida = io.BytesIO()
    pq.write_table(
        tabela,
        saida,
        compression="none",
        row_group_size=por_grupo,
    )
    bruto = saida.getvalue()
    rodape = int.from_bytes(bruto[-8:-4], "little")
    return len(bruto), rodape


for colunas in (10, 100, 1000):
    total, rodape = medir(colunas, 100, 100)
    print(f"{colunas:4} colunas: rodapé {rodape:7} de {total:7} bytes")
print()
for por_grupo in (1000, 100, 10, 1):
    total, rodape = medir(3, 1000, por_grupo)
    print(f"{por_grupo:4} linhas por grupo: {total:7} bytes")
```
:::

Com um grupo por linha, o arquivo tem 624 mil bytes em vez de 29 mil, 21 vezes mais. Cada grupo repete, para cada coluna, endereço, tamanho, codificação e estatísticas. Com uma linha por grupo, a descrição pesa mais que o descrito. É o arranjo por linha com o custo do arranjo por coluna.

A saída usual é a que o C-Store já propunha: uma área pequena que aceita gravações, uma área grande otimizada para leitura e um processo que move os dados em lotes de uma para a outra [@stonebraker2005, p. 2]. Em uma plataforma de dados, o papel da primeira área costuma ser de um formato por linha, como Avro, ou de um log. O problema irmão, de muitos arquivos pequenos, está na aula [aula:particao].

A primeira metade da saída mostra outra falha. O rodapé cresce com o número de colunas, cerca de 200 bytes por coluna em cada grupo, mesmo que a consulta peça uma só. Zeng e colegas mediram o tempo de ler dez colunas de tabelas de até dez mil. O tempo de interpretar o rodapé cresceu quase em linha reta com a largura da tabela, porque o rodapé precisa ser lido do começo ao fim [@zeng2023, p. 157]. Tabelas tão largas existem: são as de atributos para treinar modelos. Nelas, a frase "coluna lê só o que você pede" deixa de valer para os metadados.

## Quem grava paga, e quem lê ganha
O processo que move os dados de uma área para a outra parece um detalhe. Na prática, é onde duas equipes costumam brigar, porque o trabalho cai em uma e o benefício, na outra. A cena é composta e fictícia, com números inventados.

Uma empresa opera 64 turbinas de vento. O programa de cada uma, mantido pela equipe de Adauto, grava uma linha de JSON por segundo. São 5.529.600 linhas por dia, perto de 1,66 GB. Keiko, que estuda o desempenho do parque, usa 3 dos 40 campos. O relatório mensal dela lê 49,8 GB para aproveitar uma parte pequena. Em Parquet, as três colunas somariam cerca de 2 GB.

Ela escreve a Adauto: "vocês precisam gravar em Parquet". Ele responde: "o arquivo está certo, o seu relatório é que é pesado". Passam três semanas.

### O que cada um está protegendo
Adauto pensa na madrugada. Quando uma turbina para às 3h, a pessoa de plantão abre o arquivo em qualquer editor e lê a última linha. Se faltar energia, perde-se um segundo. Com Parquet, o programa teria de juntar linhas na memória antes de gravar. Um arquivo por hora arrisca perder até uma hora, a que explicaria a parada. Um arquivo por minuto dá 92.160 arquivos por dia, e desfaz o ganho de Keiko.

Keiko pensa no fim do mês. O relatório leva a manhã inteira, e é dela que a diretoria cobra. Ela já pediu duas vezes e ouviu que a prioridade era outra.

Nenhum dos dois está errado sobre o formato: cada um escolheu pela **sua** leitura. E a frase de Keiko tem um defeito que ela não percebe. "Vocês precisam" descreve um ganho que é só dela.

### O que se sabe sobre trabalho de um e ganho de outro
Leysia Palen e Jonathan Grudin estudaram por que as agendas eletrônicas de grupo fracassaram nas empresas nos anos 1980 e pegaram nos anos 1990. O obstáculo inicial era este: cada pessoa trabalhava mais para manter a agenda em dia, e quem marcava reunião é que ganhava [@palen2003, p. 21 do PDF].

Muita gente achava que só uma ordem de cima resolveria. Nas duas empresas estudadas, o uso chegou a pelo menos 75% sem ordem. O que mudou, segundo o estudo, foi o trabalho extra ter diminuído e o programa ter ganhado recursos que serviam também a quem preenchia, como o lembrete de compromisso [@palen2003, p. 10, 20 e 21 do PDF].

São duas empresas de tecnologia, com entrevistas e questionários respondidos por quem quis, e o próprio estudo avisa que outras ferramentas podem não seguir o padrão. A ponte entre uma agenda e um arquivo de turbina é desta aula. Ela sugere duas perguntas antes de qualquer formato: **como o trabalho extra diminui, e o que quem grava passa a ganhar?**

### A conversão precisa de dono
| Desenho | Quem trabalha mais | O que se perde |
|---|---|---|
| A turbina grava Parquet | equipe de Adauto | até uma hora de registro em uma queda de energia |
| Tudo continua em JSON | Keiko, todo mês | a manhã do relatório, e a chance de fazer perguntas novas |
| A turbina grava JSON; de hora em hora, um programa converte | quem cuidar do programa | duas cópias, e até uma hora de atraso |

O terceiro é o caminho técnico conhecido. A pergunta que trava a reunião vem depois: quem cuida do programa? Adauto diz que não pediu nada disso. Keiko diz que não sabe operar serviço. O chefe dos dois sugere "a gente vê isso depois", e assim nascem os programas sem dono.

Keiko muda a proposta. O programa fica com a equipe dela, que é quem ganha. Ele também avisa quando uma turbina passa dez minutos sem mandar linha, coisa que hoje a equipe de Adauto descobre abrindo 64 arquivos. Em troca, ela pede uma coisa só: aviso de duas semanas antes de um campo mudar de nome ou de unidade.

O custo fica à vista. O JSON é guardado por 15 dias, cerca de 25 GB, para que uma falha na conversão não perca nada. Por isso ninguém acorda quando ela falha: o relatório atrasa até as 10h, e Keiko aceitou isso por escrito. E a equipe dela, de três pessoas, passa a ter um serviço para manter, o que vai custar algum estudo que ela gostaria de fazer.

::: exercicio Peça um trabalho cujo ganho é seu
Uma equipe que não responde a você precisa mudar o que grava, e quem ganha é você. Escreva o pedido em até sete frases.
:::
::: solucao
Uma versão: "Oi, Adauto. Leio 49,8 GB por mês para usar três campos, e isso leva a minha manhã. O ganho dessa mudança é meu, então a conversão fica com a minha equipe, e a turbina continua gravando como hoje. Entendi que a última linha legível às 3h é o que vocês não podem perder; confere? O programa pode avisar vocês quando uma turbina ficar muda por dez minutos. O que eu preciso de vocês é um aviso de duas semanas antes de mudar um campo. Isso cabe, ou pesa em algum lugar que eu não estou vendo?"

**Correção, de 0 a 5.** Diz de quem é o ganho (1). Mostra que entendeu o que o outro protege, e pergunta se entendeu certo (1). Assume parte do trabalho (1). Oferece algo que serve ao outro, e não um favor qualquer (1). Pede uma coisa pequena e verificável, com espaço para o não (1).
:::

**Um degrau acima.** Uma principal, diante de "formato errado", pergunta quem lê, quem grava e quem paga a passagem de um para o outro. Uma diretora nota que Adauto é medido por turbina parada e Keiko, por relatório entregue. Ninguém é medido pelo dado que atravessa as duas áreas, e por isso a conversão ficou três semanas sem dono.

## Compressão em dobro nem sempre ajuda
Depois dos códigos leves, os formatos costumam aplicar um compressor geral, como Snappy ou Zstd. O hábito vem de quando o disco era o gargalo. Três estudos recentes mostram que o efeito depende de quem espera por quem.

| Estudo | Onde | O que mediram |
|---|---|---|
| Zeng e outros (2023) | processador, vários discos | Zstd só acelerou a varredura nos discos lentos; no NVMe, atrasou |
| Kuschewski e outros (2023) | leitura do S3 em rede de 100 Gbit/s | Parquet com Zstd usou 24,8 Gbit/s da rede e custou 1,77 vez a varredura do formato proposto |
| Luo e outros (2026) | placa gráfica, um a quatro discos | comprimir só quando reduz ao menos 10% ajudou, mas só com quatro discos |

No primeiro, o arquivo caiu de 34 para 25 MB, e a economia de leitura não pagou o trabalho de abrir [@zeng2023, p. 156]. O segundo explica uma armadilha de medição. O Parquet com Zstd abria dados a mais de 50 GB por segundo na memória, bem acima dos 12,5 da rede. Parecia que a rede era o limite. Mas aquela taxa conta bytes **depois** de abertos. Para encher a rede, o que importa é a taxa em bytes **comprimidos**, que é a primeira dividida pela razão de compressão [@kuschewski2023, p. 11-12]. Um formato que comprime cinco vezes precisa abrir cinco vezes mais rápido que a rede.

Na placa gráfica, Zeng e colegas viram o contrário do que tinham visto no processador: o Zstd *melhorou* a varredura, porque a transferência dominava [@zeng2023, p. 159]. Luo e colegas acharam o efeito dependente do número de discos [@luo2026, p. 3].

A regra que sobrevive aos três é condicional: comprima mais quando a transferência for o gargalo, e menos quando for o processador. Para arquivar, em que se lê pouco e se paga por mês guardado, o critério é outro, o preço do espaço.

## O texto é lento, mas não tanto quanto se diz
"JSON é lento" costuma vir sem número. Langdale e Lemire mostraram um leitor completo, que valida o texto, processando gigabytes por segundo em um único núcleo. Em um arquivo de mensagens, ele leu a 2,2 GB por segundo, contra 0,8 e 1,0 de dois concorrentes conhecidos pela velocidade [@langdale2019, p. 17]. Várias bibliotecas populares ficavam mais de dez vezes atrás [@langdale2019, p. 18].

Duas lições. Primeiro, a distância entre duas bibliotecas de JSON pode ser maior que a distância entre JSON e um formato binário. Troque a biblioteca antes de trocar o formato, se a leitura do texto for o gargalo medido. Segundo, o limite de fundo continua: o leitor de JSON precisa passar por todos os bytes para achar os separadores. Nenhuma velocidade de leitura dá a ele a permissão de pular uma coluna.

## O que desconfiar em um teste de formatos
- **Dado sintético uniforme.** Testes como o TPC-H geram valores uniformes. Menos de 5% das colunas reais estudadas eram assim [@zeng2023, p. 152-153]. Dado uniforme esconde o ganho do dicionário e das sequências.
- **Formato confundido com biblioteca.** Zeng e colegas mediram uma versão da biblioteca Arrow em C++. Outra biblioteca, para o mesmo arquivo, dá outro número. Luo e colegas atribuem à configuração o que se dizia do formato [@luo2026, p. 1].
- **Sistema comparado com sistema.** Abadi e colegas evitaram comparar bancos diferentes, e desmontaram um só [@abadi2008, p. 8]. Mesmo ali, a ordem em que se desligam as técnicas influi no crédito de cada uma. A materialização tardia saiu por último, quando as outras já não estavam. O fator de quase três é o efeito dela *naquela posição*. Esta ressalva é da aula.
- **Autor do teste e do formato.** BtrBlocks e Lance foram avaliados por quem os criou. Isso não os invalida, e pede repetição independente.

# agora
## Exercícios, do cálculo à prova
::: exercicio 1. Conte os bytes
Uma tabela tem 10 milhões de linhas e 50 colunas de 8 bytes, sem compressão. Um relatório soma três delas. Quantos bytes lê cada arranjo, e qual é a razão?
:::
::: solucao
Por linha: $10^7 \times 50 \times 8 = 4 \times 10^9$ bytes, 4 GB. Por coluna: $10^7 \times 3 \times 8 = 2{,}4 \times 10^8$, 240 MB. A razão é $50/3 \approx 16{,}7$. Rodapé e cabeçalhos ficaram de fora, e somam pouco se os grupos forem grandes.
:::

::: exercicio 2. Leia as sequências à mão
A largura do código é 4 bits. Decodifique os bytes `10 07` e depois `03 10 32 54 76`, em hexadecimal.
:::
::: solucao
`10` é 16 em decimal, binário 10000. O último bit é 0, então é uma repetição, de $16/2 = 8$ vezes. O valor é `07`: oito vezes o código 7.

`03` é binário 11. O último bit é 1, então são códigos empacotados, com $3 \gg 1 = 1$ grupo de oito. Cada byte traz dois códigos, primeiro os 4 bits baixos. `10` dá 0 e 1; `32` dá 2 e 3; `54` dá 4 e 5; `76` dá 6 e 7. O resultado é 0, 1, 2, 3, 4, 5, 6, 7.
:::

::: exercicio 3. Quando repetir vence empacotar
Uma sequência repetida custa um byte de cabeçalho e um de valor, com código de 4 bits. Empacotar custa 4 bits por valor. A partir de que comprimento a repetição ocupa menos? Compare com o limite 8 do Parquet.
:::
::: solucao
A repetição custa 16 bits. Empacotar $r$ valores custa $4r$. A repetição vence quando $4r > 16$, ou seja, $r \ge 5$. O Parquet espera por 8 porque os empacotados vêm em grupos de oito: interromper um grupo no meio tem custo. O limite está fixo nas implementações, e o estudo de Zeng o critica por isso: dados com repetições de comprimento 7 não aproveitam nada [@zeng2023, p. 150]. O ORC usa 3, comprime mais e decodifica mais devagar em repetições curtas.
:::

::: exercicio 4. Escolha a ordem de gravação
Uma tabela de vendas tem 10 milhões de linhas, 5 regiões, 200 produtos e 1 milhão de clientes. Calcule o limite de sequências para região, produto, cliente e para cliente, produto, região. Depois diga por que alguém escolheria a segunda.
:::
::: solucao
Região primeiro: $5 + 1.000 + 10^7$, pois $5 \times 200 \times 10^6 = 10^9$ passa de $n$. As duas primeiras colunas somam 1.005 sequências.

Cliente primeiro: $10^6 + \min(10^7, 2 \times 10^8) + 10^7 = 2{,}1 \times 10^7$. O limite dobra, e região e produto quase não comprimem.

A segunda ordem serve se a consulta dominante busca as compras de **um cliente**. As linhas dele ficam juntas, e o leitor pula o resto. Comprimir e pular são objetivos diferentes. Decida pela consulta que mais pesa, e meça o tamanho que isso custa.
:::

::: exercicio 5. Quatro situações, quatro formatos
Escolha e justifique: (a) um evento por vez entre dois serviços; (b) cinco anos de vendas para relatórios; (c) resposta de uma API pública; (d) tela que mostra um pedido pelo número.
:::
::: solucao
(a) Avro, ou outro binário com esquema. O registro é lido inteiro, é pequeno, e os dois lados precisam combinar mudanças. Parquet seria pior: um registro por arquivo paga o rodapé inteiro.

(b) Parquet, em grupos grandes. Poucas colunas de muitas linhas.

(c) JSON. O valor é qualquer pessoa conseguir ler sem ferramenta. Identificadores longos vão como texto.

(d) Nenhum dos três, se há muitas buscas: é trabalho para um banco com índice, como na aula [aula:indice]. Se as buscas forem raras, Parquet ordenado pelo número e com páginas pequenas pode servir. Diga qual latência é aceitável antes de decidir.
:::

::: exercicio 6. O pior caso de separar colunas
Nível de qualificação. Construa uma tabela de $c$ colunas em que comprimir cada coluna separada gaste $c$ vezes a entropia da linha. Prove que não existe caso pior. Depois explique por que, mesmo assim, os formatos separam as colunas.
:::
::: solucao
**Construção.** Faça todas as colunas iguais: $X_1 = X_2 = \dots = X_c = X$, com $H(X) > 0$. A linha inteira é determinada por $X$, então $H(X_1,\dots,X_c) = H(X)$. A soma das separadas é $c\,H(X)$. A razão é $c$.

**Não há pior.** Cada coluna é função da linha, e uma função não tem mais entropia que o seu argumento: $H(X_j) \le H(X_1, \dots, X_c)$. Somando para $j$ de 1 a $c$, $\sum_j H(X_j) \le c\, H(X_1, \dots, X_c)$. Então a razão nunca passa de $c$.

**Por que separar.** A conta de entropia é do arquivo inteiro. A consulta lê parte dele. Codificar colunas juntas obriga a ler uma para obter a outra. Se a consulta pede só a cidade, e ela foi codificada em relação ao estado, os bytes dos dois vêm. O bom projeto junta colunas que são **correlacionadas e pedidas juntas**, e deixa as demais sozinhas. Escolher os pares exige conhecer a carga de consultas, e quem define um formato aberto não a conhece.
:::

## Um roteiro de pesquisa que cabe em um mês
**Pergunta.** Em dados abertos brasileiros, com que frequência o dicionário padrão do Parquet *aumenta* uma coluna, e quanto se ganharia com uma regra barata de escolha?

**Por que vale.** Vimos uma coluna de identificadores crescer com o dicionário. Zeng e colegas defendem o dicionário como padrão, com dados que são em maioria de fora do Brasil, e pedem um seletor para os casos ruins.

**Método.**
1. Escolha 30 tabelas públicas de portais de dados abertos, com a regra de escolha escrita antes de olhar os arquivos. Registre data e endereço.
2. Para cada coluna, grave com dicionário, sem dicionário e, se for inteira, com delta. Sem compressão geral, e depois com Zstd.
3. Meça o tamanho e a razão entre valores distintos e linhas. Repita com a tabela na ordem original e com ela embaralhada.
4. Proponha uma regra que olhe só as primeiras mil linhas. Ajuste em 20 tabelas e teste nas outras 10.

**Resultado principal.** A fração dos bytes totais economizada pela regra nas dez tabelas de teste, com intervalo por reamostragem de *tabelas*, e não de colunas. Colunas da mesma tabela se parecem.

**Ameaças.** Dados abertos já passaram por uma exportação, que pode ter mudado a ordem. Tamanho não é tempo: uma codificação menor pode ser mais lenta. E o resultado vale para a versão da biblioteca que você usou, que deve ser informada.

# lembrar
## O que está decidido e o que está em disputa
Está bem estabelecido, por medições de grupos diferentes ao longo de vinte anos, que análises de poucas colunas ganham com o arranjo por coluna, que os códigos leves são a parte mais valiosa da compressão e que o executor precisa saber operar sobre eles. Também está estabelecido que o arranjo por linha é melhor para gravar e ler registros inteiros, um a um.

O resto desta parte é o que as obras recentes tratam como aberto.

::: debate O Parquet precisa ser substituído?
**Sim, dizem alguns.** Zeng e colegas listam limites do desenho: rodapé que se lê do começo ao fim, compressão ligada por padrão, poucos pontos de divisão para placas gráficas [@zeng2023, p. 148-149]. BtrBlocks e Lance são propostas de formato novo.

**Ainda não, dizem outros.** Luo e colegas atingiram até 125 GB por segundo em uma placa gráfica com arquivos Parquet comuns, só com outra configuração, e concluem que o problema atribuído ao formato era, na maior parte, de opções mal escolhidas [@luo2026, p. 1]. O próprio trabalho do Lance mostra um Parquet mais de 60 vezes melhor depois de ajustado [@pace2025, p. 1].

**O que pesa.** Um formato aberto vale pelo número de programas que o leem. Uma melhora de 20% raramente paga a perda disso. Uma melhora de dez vezes, em uma carga que cresce, pode pagar. Liu e colegas, ao comparar Arrow, Parquet e ORC, não acharam um vencedor geral, e sugerem projetar juntas a forma em memória e a forma em disco [@liu2023, p. 3044].
:::

## Quatro perguntas em aberto e como atacá-las
::: aberto 1. Como guardar dados aninhados
**Pergunta.** Níveis de repetição ou tamanhos com presença: qual é melhor, e para que dados? Os autores do Dremel, dez anos depois, chamam de trabalho futuro a medição dessa troca [@melnik2020, p. 3468]. Zeng e colegas viram diferença só em aninhamentos fundos, com dados sintéticos [@zeng2023, p. 157].

**Método.** Um acervo real de JSON aninhado, com profundidade e presença variadas. As duas codificações na **mesma** biblioteca, para não medir a biblioteca. **Dado.** Bytes lidos e tempo para um campo, dois campos irmãos e o registro inteiro.

**Ameaça.** Acervos públicos têm poucos esquemas fundos. **O que mudaria a conclusão.** Uma carga em que os campos irmãos são quase sempre lidos juntos favorece os tamanhos.
:::

::: aberto 2. Quando usar a ligação entre colunas
**Pergunta.** Dá para achar, sozinho, os pares de colunas que vale codificar juntos? O Corra mostra o ganho em pares já conhecidos [@corra2024, p. 1]. Achar os pares em uma tabela de mil colunas é outra história: são quase 500 mil pares.

**Método.** Amostrar linhas, estimar $H(X_i) + H(X_j) - H(X_i, X_j)$ e testar só os pares promissores. **Dado.** Economia real contra a prevista, e o custo de ler uma coluna que não foi pedida. **Ameaça.** A entropia estimada em amostra pequena é menor que a real quando há muitos valores distintos. Isso cria ligações que não existem. **O que mudaria a conclusão.** Se as consultas raramente pedem as duas colunas juntas, a economia de espaço vira custo de leitura.
:::

::: aberto 3. Um só arquivo para varrer e para buscar
**Pergunta.** Um arquivo pode servir bem a relatórios e a buscas de uma linha, como as que alimentam sistemas de busca por semelhança? O Lance afirma que sim, em disco local [@pace2025].

**Método.** Repetir o estudo por um grupo independente, com três meios: NVMe, rede e armazenamento de objetos. Medir a latência do percentil 99 e não só a vazão. **Dado.** Uma mistura de varredura e busca em proporções diferentes. **Ameaça.** O tamanho da memória que guarda índices muda o resultado; fixe-o e informe. **O que mudaria a conclusão.** Se a espera por pedido dominar, nenhum arranjo interno resolve, e a resposta passa a ser cache.
:::

::: aberto 4. Quem escolhe as opções
**Pergunta.** Tamanho de grupo, tamanho de página, codificação e compressão devem ser fixados por quem grava, sem saber quem vai ler? Os três estudos de compressão da parte anterior dão respostas diferentes para meios diferentes.

**Método.** Registrar as leituras reais de um conjunto de tabelas por um mês, reescrever os arquivos com opções escolhidas a partir delas e comparar com um grupo de controle. **Dado.** Custo total: leitura, processador e a própria reescrita. **Ameaça.** As consultas mudam *porque* a tabela ficou rápida. **O que mudaria a conclusão.** Se o custo de reescrever passar do ganho em um ano, o padrão fixo vence.
:::

## O que levar desta aula
Pergunte primeiro **o que será lido**, e com que frequência. Calcule $W/w_Q$ antes de discutir formatos. Lembre que são quatro decisões, e que cada uma tem o seu efeito: texto ou binário, onde mora o esquema, a ordem das células e o código de cada coluna. Meça com os seus dados, na ordem em que eles chegam, no lugar onde serão lidos.

E guarde a diferença entre os dois ganhos. A ordem por coluna dá a **permissão** de ler menos. O código dá o **tamanho** menor. Um executor que entende o código dá o **tempo** menor. Faltando o terceiro, os dois primeiros rendem bem menos do que prometem.
