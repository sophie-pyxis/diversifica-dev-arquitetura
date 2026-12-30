# ideia
## Partir é escolher o que cada arquivo promete
Quem consulta uma tabela grande quer ler o mínimo. O motor só consegue pular um arquivo quando sabe, sem abri-lo, que nada ali interessa. A partição é a forma mais antiga de dar essa certeza: todo o arquivo dentro de `dia=2/` promete conter só o dia 2.

::: definicao Particionamento e poda
Seja $T$ um conjunto de linhas. Um **particionamento** é uma família de arquivos $\{F_1, \dots, F_n\}$, sem linha repetida e sem linha perdida:

$$ T = F_1 \cup \dots \cup F_n, \qquad F_i \cap F_j = \emptyset \ \text{ se } i \ne j $$

Cada arquivo leva um **resumo** $r(F_i)$, uma afirmação verdadeira sobre todas as linhas dele. Dada uma consulta com filtro $q$, a **poda** descarta $F_i$ quando $r(F_i)$ prova que nenhuma linha satisfaz $q$.
:::

A definição separa duas coisas que a pasta mistura. A primeira é **onde cada linha mora**. A segunda é **o que se sabe de cada arquivo**. Na partição por pasta, o resumo é o nome da pasta: "todas as linhas têm `dia` igual a 2". Em um rodapé Parquet, o resumo é "todos os valores de `dia` estão entre 2 e 5". Os dois servem para podar. O segundo não exige pasta nenhuma.

Um erro de poda só pode acontecer para um lado. O resumo pode ser vago e fazer o motor abrir um arquivo inútil. Ele nunca pode ser falso, porque aí uma linha sumiria da resposta. A equipe do Snowflake descreve a própria poda nesses termos: falso positivo é aceito, falso negativo é proibido [@zimmerer2025, seção 2.1].

## Três ideias antigas que se juntaram
A partição que vemos hoje no lago de dados tem três origens, com objetivos diferentes.

**Distribuir trabalho e dado.** Nos bancos distribuídos, partir uma tabela servia para pôr cada pedaço perto de quem o usa. A tese de Cristina Ciferri, na Universidade Federal de Pernambuco, levou a ideia aos armazéns de dados: ela propõe cinco algoritmos que recebem as dimensões escolhidas para o corte e partem, com o mesmo critério, os dados detalhados e todos os resumos calculados a partir deles [@ciferri2002, p. 1]. O caso de estudo são dados de nascimentos de Belo Horizonte. Cada distrito sanitário fica com a sua parte, e quem trabalha ali vai do total ao detalhe sem sair do próprio pedaço [@ciferri2002, p. 241]. A pergunta que guia o corte é "quem vai perguntar o quê, e onde".

**Guardar um resumo por bloco.** Em 1998, Guido Moerkotte propôs guardar mínimo, máximo, soma e contagem de cada bloco de linhas em arquivos à parte. Com blocos de 4 KB e uma data de 4 bytes, cada resumo ocupa um milésimo da tabela [@moerkotte1998, p. 478]. Ele classifica os blocos em três grupos: os que qualificam por inteiro, os que se descartam por inteiro e os **ambivalentes**, que precisam ser abertos. O ganho vem de haver poucos ambivalentes.

**Transformar valor em nome de pasta.** O Hive, criado no Facebook, guardou cada partição em um subdiretório com o valor no caminho, como `ds=20090101/ctry=US` [@thusoo2009, p. 1626]. Foi uma escolha prática: o sistema de arquivos já sabia listar pastas, e o motor ganhou poda sem ler nenhum arquivo. É esse o formato que `write_to_dataset` grava na aula.

Moerkotte também deu nome ao motivo pelo qual tabelas de fatos podam bem por data mesmo sem ninguém pedir. As linhas chegam ao armazém pouco depois do fato, então a ordem de chegada e a data andam juntas. Ele chama isso de distribuição diagonal [@moerkotte1998, p. 479]. Quase trinta anos depois, a documentação da Databricks usa o mesmo fenômeno como argumento para **não** partir: tabelas sem partição já ficam agrupadas pela ordem de ingestão [@databrickspart2026].

## A mesma palavra, quatro decisões
Quatro decisões costumam receber o nome de partição. Elas têm custos e donos diferentes.

| Decisão | O que muda | Quem enxerga |
|---|---|---|
| Partição por pasta | cada valor da coluna vira um conjunto de arquivos separado | quem grava, quem lê e, no Hive, quem escreve a consulta |
| Agrupamento (*clustering*) | a ordem das linhas entre os arquivos | o motor, pelos resumos |
| Divisão entre máquinas | que servidor é dono de cada pedaço | o sistema inteiro; é a aula [aula:shard] |
| Partição de um tópico | que fila recebe cada mensagem | quem produz e quem consome; é a aula [aula:chave] |

Esta aula trata das duas primeiras. A diferença entre elas é o tipo de promessa. A pasta faz uma promessa **exata**, e por isso obriga: um arquivo não pode misturar dois dias. O agrupamento faz uma promessa **aproximada**: os valores vizinhos ficam perto, e o arquivo pode misturar dois dias se isso o deixar com um tamanho bom. A pasta fixa a fronteira e deixa o tamanho variar. O agrupamento fixa o tamanho e deixa a fronteira variar. Quase tudo o que vem a seguir sai dessa troca.

## Partir ajuda em mais do que leitura
Se o único benefício fosse pular arquivos, a pasta teria poucos defensores. Ela ainda resolve três problemas de operação.

- **Descartar o passado.** Apagar um mês inteiro é retirar da tabela um conjunto de arquivos que só contém aquele mês. Nenhuma linha é reescrita.
- **Reprocessar um período.** Quando a carga de terça saiu errada, substituir a partição de terça é uma troca de arquivos com limite claro. A aula [aula:backfill] usa essa propriedade.
- **Separar quem grava.** Dois programas que mexem em partições diferentes tocam conjuntos de arquivos disjuntos, o que reduz conflitos em tabelas com log. A palavra é "reduz". A equipe que opera o AutoComp no LinkedIn viu compactações em partições distintas da mesma tabela Iceberg entrarem em conflito, na versão 1.2.0 [@gruenheid2025, seção 4.4].

A pergunta de projeto, então, tem duas partes. Que filtro as consultas usam? E que unidade a operação precisa trocar, apagar ou refazer? Se as duas respostas são "o dia", a partição por dia rende duas vezes.

# imagine
## Onde a gaveta ensina e onde ela engana
A cena das gavetas acerta em dois pontos: abrir custa sempre o mesmo, e a etiqueta permite não abrir. Ela engana em três.

Uma pessoa abre uma gaveta por vez. Um motor de consulta abre centenas ao mesmo tempo, então o tempo total não é a soma das aberturas. O que se soma é o trabalho: cada abertura continua ocupando um lugar na fila, um pedido pago e um registro no plano.

Quem abre a gaveta de maio pega todas as redações de maio. Um leitor de Parquet pega só as colunas pedidas, em pedaços. Um arquivo grande não obriga a ler o arquivo inteiro. É por isso que "arquivo grande" e "leitura grande" são decisões separadas.

E a gaveta esconde a melhor alternativa da aula. Imagine um arquivo de aço único, com as redações em ordem de data e uma folha na frente dizendo "de 3 a 9 de maio, posição 40". Ninguém precisa de uma gaveta por dia para achar maio. A folha é o resumo, e a ordem é o que torna o resumo útil.

# preveja
## A intuição conta bytes; o sistema cobra por arquivo
A resposta errada mais comum é "o mesmo espaço", porque o dado é o mesmo. O experimento mostra quanto pesa a embalagem quando as linhas por arquivo variam.

```python rodar
from pathlib import Path
import pyarrow as pa
import pyarrow.parquet as pq


def bytes_por_linha(linhas):
    colunas = {"dia": [1] * linhas, "passageiro": range(linhas)}
    pq.write_table(pa.table(colunas), "um.parquet")
    return Path("um.parquet").stat().st_size / linhas


for linhas in (1, 100, 10_000, 1_000_000):
    print(f"{linhas:>9} linhas: {bytes_por_linha(linhas):7.1f} bytes cada")
```

Com uma linha, são 791 bytes para guardar dois números. Com cem linhas, 13 bytes por linha. Depois de dez mil, a embalagem some na conta e só a compressão continua melhorando. A forma da curva é $c(n) = e/n + d$, em que $e$ é a embalagem fixa e $d$ o custo do dado. Enquanto $e/n$ domina, dobrar o arquivo quase divide o custo por dois. Depois, dobrar não muda quase nada. O mesmo desenho aparece no tempo de leitura, na próxima parte.

## Quanto um filtro de verdade costuma pular
Existe um segundo erro de previsão, este de gente experiente: supor que as consultas reais leem boa parte da tabela, como nos testes padronizados.

Zimmerer e colegas mediram a carga de todos os clientes do Snowflake durante alguns dias de novembro de 2024. No conjunto da plataforma, 99,4% dos blocos foram pulados. No TPC-H, um teste padronizado muito usado, com a tabela já agrupada por data, a média foi 28,7% e a mediana por consulta foi 8,3% [@zimmerer2025, seções 1 e 8.3]. A conclusão deles é que o teste padronizado esconde a importância da poda.

O número de 99,4% pede duas leituras cuidadosas. Ele é um total da plataforma, e nesse total as tabelas enormes pesam muito mais do que as pequenas. Não quer dizer que a consulta típica pule isso. A distribuição por consulta conta outra história: entre as consultas com filtro, 36% podaram cerca de 90% ou mais dos blocos, e em torno de 27% não podaram **nada** [@zimmerer2025, seção 3.3]. Os autores dão duas causas possíveis para esse grupo: ou todos os blocos tinham linhas que serviam, ou os dados estavam espalhados e os intervalos eram largos demais. A segunda causa é o assunto desta aula.

O outro cuidado é de origem. São autores que trabalhavam na empresa, com dados que só ela tem. Ninguém de fora repete a medida.

## A tabela que não precisava de partição
Falta a pergunta anterior a todas: a sua tabela é grande? Um estudo da frota do Amazon Redshift, em 2024, contou as linhas das tabelas dos clientes. A maioria tem menos de um milhão de linhas, e 98% têm menos de um bilhão [@vanrenen2024, seção 5.2].

Um milhão de linhas com 50 bytes cada, comprimidas, dão 50 MB. É **um** arquivo de tamanho modesto. Partir essa tabela por dia em três anos cria mais de mil arquivos de 50 KB. A previsão correta, na maior parte dos casos, é que a partição não ajudará em nada, e a decisão desta aula começa por aí. A conta dos 50 bytes é um exemplo da aula, não um dado do estudo.

# rodar
## O tamanho em que a espera empata com o dado
Todo pedido a um armazenamento remoto tem uma espera fixa e um tempo que cresce com o tamanho. Durner, Leis e Neumann, da Universidade Técnica de Munique, mediram as duas partes no Amazon S3 e propuseram um modelo com mediana de cerca de 30 ms de espera e 20 ms por MiB [@durner2023, seção 2.8].

::: teorema Tamanho de equilíbrio
Se um pedido de tamanho $s$ demora $a + b s$, a fração do tempo que traz dado é

$$ u(s) = \frac{b s}{a + b s} = \frac{s}{s + s^*}, \qquad s^* = \frac{a}{b} $$

Para desperdiçar no máximo uma fração $\varepsilon$ do tempo em espera, é preciso $s \ge s^* \, \frac{1 - \varepsilon}{\varepsilon}$.
:::

::: demonstracao
Dividindo numerador e denominador por $b$ sai a primeira igualdade. O desperdício é $1 - u(s) = \frac{s^*}{s + s^*}$. Exigir $\frac{s^*}{s + s^*} \le \varepsilon$ equivale a $s^* \le \varepsilon s + \varepsilon s^*$, isto é, $s \ge s^* (1 - \varepsilon) / \varepsilon$.
:::

```python rodar
ESPERA = 30  # ms até o primeiro byte
POR_MIB = 20  # ms para cada MiB
ponto = ESPERA / POR_MIB
print(f"tamanho de equilíbrio: {ponto} MiB")
for mib in (0.1, 1, 2, 8, 16, 128):
    util = mib / (mib + ponto)
    print(f"{mib:>5} MiB: {util:4.0%} do tempo traz dado")
```

```svg alt="Barras com a parte útil do tempo de leitura por tamanho: 6% em 100 KB, 40% em 1 MiB, 57% em 2 MiB, 84% em 8 MiB, 91% em 16 MiB e 99% em 128 MiB" legenda="Barras cheias valem mais. O maior salto acontece antes de 8 MiB; depois de 16 MiB, crescer rende pouco. Modelo com 30 ms de espera e 20 ms por MiB."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><text x="16" y="24" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Parte do tempo que traz dado</text><text x="84" y="60" fill="#a9b7c6" font-size="15" text-anchor="end">100 KB</text><rect x="94" y="44" width="230" height="21" rx="3" fill="#3a2226" stroke="#fb8b8b"/><rect x="94" y="44" width="14" height="21" rx="3" fill="#34d399"/><text x="334" y="60" fill="#34d399" font-size="15" text-anchor="start">6%</text><text x="84" y="92" fill="#a9b7c6" font-size="15" text-anchor="end">1 MiB</text><rect x="94" y="76" width="230" height="21" rx="3" fill="#3a2226" stroke="#fb8b8b"/><rect x="94" y="76" width="92" height="21" rx="3" fill="#34d399"/><text x="334" y="92" fill="#34d399" font-size="15" text-anchor="start">40%</text><text x="84" y="124" fill="#a9b7c6" font-size="15" text-anchor="end">2 MiB</text><rect x="94" y="108" width="230" height="21" rx="3" fill="#3a2226" stroke="#fb8b8b"/><rect x="94" y="108" width="131" height="21" rx="3" fill="#34d399"/><text x="334" y="124" fill="#34d399" font-size="15" text-anchor="start">57%</text><text x="84" y="156" fill="#a9b7c6" font-size="15" text-anchor="end">8 MiB</text><rect x="94" y="140" width="230" height="21" rx="3" fill="#3a2226" stroke="#fb8b8b"/><rect x="94" y="140" width="194" height="21" rx="3" fill="#34d399"/><text x="334" y="156" fill="#34d399" font-size="15" text-anchor="start">84%</text><text x="84" y="188" fill="#a9b7c6" font-size="15" text-anchor="end">16 MiB</text><rect x="94" y="172" width="230" height="21" rx="3" fill="#3a2226" stroke="#fb8b8b"/><rect x="94" y="172" width="210" height="21" rx="3" fill="#34d399"/><text x="334" y="188" fill="#34d399" font-size="15" text-anchor="start">91%</text><text x="84" y="220" fill="#a9b7c6" font-size="15" text-anchor="end">128 MiB</text><rect x="94" y="204" width="230" height="21" rx="3" fill="#3a2226" stroke="#fb8b8b"/><rect x="94" y="204" width="227" height="21" rx="3" fill="#34d399"/><text x="334" y="220" fill="#34d399" font-size="15" text-anchor="start">99%</text><rect x="94" y="246" width="14" height="14" fill="#34d399"/><text x="114" y="258" fill="#34d399" font-size="15" text-anchor="start">traz dado</text><rect x="224" y="246" width="14" height="14" fill="#3a2226" stroke="#fb8b8b"/><text x="244" y="258" fill="#fb8b8b" font-size="15" text-anchor="start">só espera</text></svg>
```

O ponto de equilíbrio é 1,5 MiB. Um arquivo de 100 KB passa 94% do tempo esperando. A partir de 8 MiB, a espera pesa menos de um quinto. Os autores chegam à mesma região por outro caminho: somam o preço do pedido e o preço da máquina parada, e concluem que pedidos de 8 a 16 MiB dão o melhor equilíbrio entre custo e vazão [@durner2023, seção 2.5].

## Pedido de 16 MiB não quer dizer arquivo de 16 MiB
Aqui mora uma confusão frequente, e ela explica por que as recomendações parecem brigar. Veja os números de cada fonte.

| Fonte | Número | Do que é o número |
|---|---|---|
| Durner e colegas, S3 | 8 a 16 MiB | **pedido**, que pode ser um trecho de um arquivo [@durner2023, seção 2.5] |
| Snowflake | 50 a 500 MB, antes de comprimir | bloco da tabela [@zimmerer2025, seção 2] |
| LinkedIn, Iceberg sobre HDFS | 512 MB | arquivo-alvo da compactação [@gruenheid2025, seção 2] |
| Delta Lake na Databricks, em 2020 | 1 GB | arquivo-alvo do `OPTIMIZE` [@armbrust2020, p. 3418] |
| Databricks, em dezembro de 2026 | 1 GB no mínimo | **partição**, que pode ter vários arquivos [@databrickspart2026] |

Nenhum contradiz o outro. O leitor pede trechos: um arquivo de 1 GB é lido em dezenas de pedidos paralelos de 16 MiB. O tamanho do pedido resolve a espera da rede. O tamanho do arquivo resolve outra conta, a dos **metadados**: quantos nomes, resumos e tarefas o plano precisa carregar.

Refaça com isso o exemplo da parte curta: 23.040 gravações por dia, cada uma com 2 MB, somam 46.080 MB. Compactar em arquivos de 128 MB leva de 23.040 para 360 arquivos, 64 vezes menos. Mas quem lê o dia inteiro em pedidos de 16 MB faz 2.880 pedidos, 8 vezes menos, e não 64. O ganho anunciado depende de qual dos dois custos dominava. Se a consulta passava o tempo planejando, o fator é próximo de 64. Se passava lendo, é próximo de 8. Os tamanhos desta conta são inventados.

## Onde nascem os arquivos pequenos: na gravação em paralelo
A pasta por dia cria uma pasta por dia. O que surpreende é a quantidade de arquivos **dentro** dela. Quem grava em paralelo divide as linhas entre vários gravadores, e cada gravador abre o próprio arquivo em cada pasta que encontra.

::: teorema Arquivos em uma gravação paralela
Se $n$ linhas são repartidas por igual entre $W$ gravadores, e cada linha cai em uma de $P$ pastas com a mesma chance e de forma independente, o número esperado de arquivos é

$$ E = W P \left( 1 - \left( 1 - \tfrac{1}{P} \right)^{n/W} \right) $$
:::

::: demonstracao
Um arquivo existe para o par (gravador, pasta) quando ao menos uma das $n/W$ linhas do gravador cai na pasta. A chance de nenhuma cair é $(1 - 1/P)^{n/W}$. Há $W P$ pares, e a esperança de uma soma é a soma das esperanças, mesmo que os pares dependam uns dos outros.
:::

```python rodar
import random


def previsto(gravadores, pastas, linhas):
    vazia = (1 - 1 / pastas) ** (linhas / gravadores)
    return gravadores * pastas * (1 - vazia)


def contado(gravadores, pastas, linhas, sorte):
    pares = {(n % gravadores, sorte.randrange(pastas)) for n in range(linhas)}
    return len(pares)


sorte = random.Random(8)
for pastas in (4, 30, 365, 10_000):
    p = previsto(50, pastas, 100_000)
    c = contado(50, pastas, 100_000, sorte)
    print(f"{pastas:>6} pastas: previsto {p:7.0f}, contado {c:6}")
```

A fórmula tem dois regimes. Com poucas pastas, todo gravador encontra todas elas, e o resultado é $W P$: 50 gravadores e 365 dias já dão 18 mil arquivos para cem mil linhas. Com muitas pastas, quase toda linha cai sozinha, e o resultado se aproxima de $n$, um arquivo por linha. No caso de dez mil pastas, são noventa mil arquivos para cem mil linhas.

O conserto é redistribuir as linhas pela coluna da partição **antes** de gravar, para que cada pasta fique com um gravador. O número cai para perto de $P$. Em troca, há uma passagem de dados pela rede, e a pasta mais cheia vira o gravador mais lento. O artigo do LinkedIn aponta que a maior parte dos arquivos pequenos nascia assim, em programas de usuários que ninguém ajustou, e não na carga central: antes de qualquer compactação, 83% dos arquivos do sistema tinham menos de 128 MB [@gruenheid2025, seções 2 e 7].

# linhas
## O caminho de um arquivo que não será lido
Entre a consulta e o dado há uma escada. Cada degrau descarta mais e custa mais para consultar.

| Degrau | O que se sabe ali | Preço de olhar |
|---|---|---|
| Nome da pasta | valor exato da coluna de partição | listar pastas, ou ler o log |
| Resumo no log ou no manifesto | mínimo e máximo de cada coluna, por arquivo | ler poucos arquivos de metadados |
| Rodapé do Parquet | mínimo e máximo por grupo de linhas | um ou dois pedidos **por arquivo** |
| Índice de página | mínimo e máximo por página | mais um pedido por arquivo |
| Dado | as linhas | ler e descomprimir |

O terceiro degrau engana. Ele parece barato porque o rodapé é pequeno, mas é preciso ir até cada arquivo. Os autores do Delta Lake contam que, em armazenamento de nuvem, conferir os rodapés pode demorar mais do que a própria consulta [@armbrust2020, p. 3411]. Por isso as tabelas abertas copiam os resumos para o log, assunto de [aula:tabelaaberta]: o segundo degrau existe para não precisar do terceiro.

## A lógica da poda tem três respostas
Comparar um intervalo com um filtro não dá sim ou não. Dá "não há", "talvez haja" e "todas as linhas servem".

```python rodar
NAO, TALVEZ, TUDO = 0, 1, 2


def maior(resumo, corte):
    menor, maximo = resumo
    if maximo <= corte:
        return NAO
    return TUDO if menor > corte else TALVEZ


def e(a, b):
    return min(a, b)


def ou(a, b):
    return max(a, b)


arquivos = {
    "A": {"dia": (1, 3), "tarifa": (4, 8)},
    "B": {"dia": (3, 9), "tarifa": (6, 7)},
    "C": {"dia": (8, 9), "tarifa": (6, 9)},
}
for nome, r in arquivos.items():
    dia, tarifa = maior(r["dia"], 3), maior(r["tarifa"], 5)
    palavras = ("pula", "abre", "serve inteiro")
    print(f"{nome}: E {palavras[e(dia, tarifa)]}, OU {palavras[ou(dia, tarifa)]}")
```

::: teorema A poda por intervalos nunca perde uma linha
Se cada comparação simples devolve "pula" só quando nenhuma linha do arquivo a satisfaz, e "serve inteiro" só quando todas a satisfazem, então o mínimo (para E) e o máximo (para OU) mantêm essa propriedade em qualquer filtro montado com E e OU.
:::

::: demonstracao
Por indução no tamanho do filtro. As comparações simples valem por hipótese. Seja $p \wedge q$. O mínimo é "pula" quando ao menos um lado é "pula"; nenhuma linha satisfaz esse lado, logo nenhuma satisfaz os dois. O mínimo é "serve inteiro" só quando os dois lados o são, e então toda linha satisfaz ambos. Para $p \vee q$, o máximo é "pula" só quando os dois lados são "pula", e nenhuma linha satisfaz nenhum deles. É "serve inteiro" quando um lado o é, e toda linha satisfaz esse lado.
:::

O teorema garante que nada se perde. Ele não garante que tudo o que é inútil será descartado. No arquivo B, se uma linha tem dia 9 e tarifa 6 e as outras têm dia 3, a resposta "abre" está certa. Em outro arquivo, com dois "talvez" ligados por E, pode ser que nenhuma linha satisfaça os dois ao mesmo tempo, e ele será aberto à toa. O resumo guarda cada coluna sozinha e não sabe como elas se combinam.

A resposta "serve inteiro" tem uso próprio. Moerkotte já a usava em 1998 para responder contagens sem abrir o bloco [@moerkotte1998, p. 479]. O Snowflake a usa para consultas com `LIMIT`: se um bloco serve inteiro e tem linhas suficientes, nenhum outro precisa ser aberto. O truque é rodar a poda duas vezes, a segunda com o filtro negado. O que a negação descarta por completo é o que serve por inteiro [@zimmerer2025, seção 4.2].

## Resumo sem ordem quase não serve
Ter mínimo e máximo em todos os arquivos não garante nada. Se as linhas estão embaralhadas, cada arquivo tem um pouco de tudo.

::: teorema Chance de pular um arquivo embaralhado
Considere $m$ valores independentes de uma mesma distribuição contínua, e um alvo $c$ com uma fração $\theta$ dos valores abaixo dele. O arquivo pode ser pulado no filtro "igual a $c$" com probabilidade

$$ \theta^m + (1 - \theta)^m $$
:::

::: demonstracao
O arquivo é pulado quando $c$ fica fora do intervalo, isto é, quando todos os valores estão abaixo de $c$ (chance $\theta^m$) ou todos estão acima (chance $(1-\theta)^m$). Os dois casos não acontecem juntos.
:::

Com $\theta = 0{,}5$ e mil linhas por arquivo, a chance é $2 \cdot 0{,}5^{1000}$, zero para qualquer efeito prático. Só valores muito extremos escapam. O experimento confere as duas pontas.

```python rodar
import random


def pulados(valores, por_arquivo, alvo):
    blocos = [valores[i : i + por_arquivo] for i in range(0, len(valores), por_arquivo)]
    fora = [b for b in blocos if alvo < min(b) or alvo > max(b)]
    return len(fora), len(blocos)


def sortear(quantos, sorte):
    return [sorte.random() for _ in range(quantos)]


valores = sortear(100_000, random.Random(8))
for nome, dados in (
    ("na ordem de chegada", valores),
    ("depois de ordenar", sorted(valores)),
):
    for alvo in (0.5, 0.001):
        fora, total = pulados(dados, 1000, alvo)
        print(f"{nome}, alvo {alvo}: pula {fora} de {total}")
print(f"previsto para 0.001: {100 * 0.999**1000:.0f} de 100")
```

A diferença entre pular 0 e pular 99 arquivos não veio de mais metadados. Veio de ordenar. Este é o mecanismo provável por trás de parte daqueles 27% de consultas que não podaram nada, e explica por que a primeira pergunta diante de uma consulta lenta é "em que ordem estas linhas foram gravadas?".

## Duas colunas: o que nenhum arranjo consegue
Se ordenar por dia ajuda o filtro por dia, por que não ajudar também o filtro por loja? Porque há um limite, e ele vale para pastas, ordenação, curvas e qualquer método aprendido.

::: teorema Piso para dois filtros
Uma tabela tem uma linha para cada par $(x, y)$, com $x$ e $y$ em $\{1, \dots, L\}$. As $L^2$ linhas estão em $n$ arquivos de $m$ linhas cada, com $nm = L^2$. Para **qualquer** arranjo, e mesmo com metadados perfeitos, o número médio de arquivos abertos entre os filtros "$x$ igual a um valor" e "$y$ igual a um valor" é ao menos $\sqrt{n}$.
:::

::: demonstracao
Seja $a_i$ o número de valores distintos de $x$ no arquivo $i$ e $b_i$ o de $y$. As linhas do arquivo são pares distintos, então $a_i b_i \ge m$, e pela desigualdade das médias $a_i + b_i \ge 2\sqrt{a_i b_i} \ge 2 \sqrt{m}$.

Some os arquivos abertos em todos os $2L$ filtros. O arquivo $i$ é aberto em exatamente $a_i + b_i$ deles. O total é ao menos $2 n \sqrt{m}$, e a média é ao menos

$$ \frac{2 n \sqrt{m}}{2L} = \frac{n \sqrt{m}}{\sqrt{n m}} = \sqrt{n} $$
:::

O piso é alcançado quando cada arquivo é um quadrado de lado $\sqrt{m}$. A curva entrelaçada, conhecida como *Z-order*, faz isso: ela intercala os bits das duas colunas e ordena pelo número resultante.

```python rodar
LADO, POR_ARQUIVO = 64, 64


def entrelacar(x, y):
    return sum((x >> b & 1) << 2 * b + 1 | (y >> b & 1) << 2 * b for b in range(6))


def media_tocada(ordem, consulta):
    pontos = sorted(
        ((x, y) for x in range(LADO) for y in range(LADO)),
        key=ordem,
    )
    tocados = {}
    for posicao, ponto in enumerate(pontos):
        arquivo = posicao // POR_ARQUIVO
        tocados.setdefault(consulta(ponto), set()).add(arquivo)
    return sum(map(len, tocados.values())) / len(tocados)


ordens = {
    "só por x": lambda p: p,
    "entrelaçada": lambda p: entrelacar(*p),
}
for nome, ordem in ordens.items():
    fx = media_tocada(ordem, lambda p: p[0])
    fy = media_tocada(ordem, lambda p: p[1])
    print(f"{nome}: filtro em x {fx:.0f}, em y {fy:.0f}, média {(fx + fy) / 2}")
```

```svg alt="Duas grades de oito por oito com 16 arquivos cada. À esquerda, arquivos são faixas verticais finas e a linha pedida cruza oito. À direita, são quadrados e a linha cruza quatro" legenda="Cada contorno é um arquivo com quatro linhas da tabela. A faixa amarela é o filtro em y. O quadrado é a forma que menos se deixa cruzar pelos dois lados. Exemplo menor que o do código, com 16 arquivos."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="100" y="24" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Ordenar só por x</text><text x="300" y="24" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Curva entrelaçada</text><rect x="24" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="43" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="62" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="81" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="100" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="119" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="138" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="157" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="24" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="43" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="62" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="81" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="100" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="119" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="138" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="157" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="24" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="43" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="62" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="81" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="100" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="119" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="138" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="157" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="24" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="43" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="62" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="81" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="100" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="119" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="138" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="157" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="24" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="43" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="62" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="81" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="100" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="119" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="138" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="157" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="24" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="43" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="62" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="81" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="100" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="119" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="138" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="157" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="24" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="43" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="62" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="81" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="100" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="119" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="138" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="157" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="24" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="43" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="62" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="81" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="100" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="119" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="138" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="157" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><path d="M24 38v152" stroke="#6aaeff" stroke-width="2"/><path d="M43 38v152" stroke="#6aaeff" stroke-width="2"/><path d="M62 38v152" stroke="#6aaeff" stroke-width="2"/><path d="M81 38v152" stroke="#6aaeff" stroke-width="2"/><path d="M100 38v152" stroke="#6aaeff" stroke-width="2"/><path d="M119 38v152" stroke="#6aaeff" stroke-width="2"/><path d="M138 38v152" stroke="#6aaeff" stroke-width="2"/><path d="M157 38v152" stroke="#6aaeff" stroke-width="2"/><path d="M176 38v152" stroke="#6aaeff" stroke-width="2"/><path d="M24 38h152M24 190h152" stroke="#6aaeff" stroke-width="2"/><rect x="224" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="243" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="262" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="281" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="300" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="319" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="338" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="357" y="38" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="224" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="243" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="262" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="281" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="300" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="319" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="338" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="357" y="57" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="224" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="243" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="262" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="281" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="300" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="319" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="338" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="357" y="76" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="224" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="243" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="262" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="281" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="300" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="319" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="338" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="357" y="95" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="224" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="243" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="262" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="281" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="300" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="319" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="338" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="357" y="114" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="224" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="243" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="262" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="281" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="300" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="319" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="338" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="357" y="133" width="19" height="19" fill="#facc15" fill-opacity="0.35"/><rect x="224" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="243" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="262" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="281" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="300" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="319" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="338" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="357" y="152" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="224" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="243" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="262" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="281" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="300" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="319" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="338" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><rect x="357" y="171" width="19" height="19" fill="#17202c" fill-opacity="1"/><path d="M24 114h152" stroke="#6aaeff" stroke-width="2"/><path d="M224 38v152M224 38h152" stroke="#34d399" stroke-width="2"/><path d="M262 38v152M224 76h152" stroke="#34d399" stroke-width="2"/><path d="M300 38v152M224 114h152" stroke="#34d399" stroke-width="2"/><path d="M338 38v152M224 152h152" stroke="#34d399" stroke-width="2"/><path d="M376 38v152M224 190h152" stroke="#34d399" stroke-width="2"/><text x="100" y="214" fill="#6aaeff" font-size="15" text-anchor="middle">16 arquivos finos</text><text x="100" y="236" fill="#facc15" font-size="15" text-anchor="middle">filtro em y abre 8</text><text x="300" y="214" fill="#34d399" font-size="15" text-anchor="middle">16 arquivos quadrados</text><text x="300" y="236" fill="#facc15" font-size="15" text-anchor="middle">filtro em y abre 4</text></svg>
```

Com 64 arquivos, ordenar só por $x$ dá 1 e 64, média 32,5. A curva dá 8 e 8, e o piso é $\sqrt{64} = 8$. Repare no preço: o filtro por $x$ ficou oito vezes mais caro. A curva não melhora tudo. Ela troca o ótimo de uma pergunta pelo aceitável de duas, e só compensa quando as duas são feitas.

A mesma conta, com $d$ colunas, dá um piso de $n^{1 - 1/d}$. O exercício de qualificação pede a prova. Os números mostram por que os produtos limitam a quantidade de colunas de agrupamento:

| Colunas | Arquivos abertos, de 1.024 | Parte da tabela |
|---|---|---|
| 1 | 1 | 0,1% |
| 2 | 32 | 3% |
| 3 | 102 | 10% |
| 4 | 181 | 18% |
| 6 | 323 | 31% |

O piso supõe colunas independentes, em que todas as combinações existem. Colunas ligadas entre si, como data do pedido e data da entrega, escapam dele: ordenar por uma já quase ordena a outra.

A documentação da Databricks descreve o mesmo efeito sem a fórmula. Ela aceita até quatro chaves de agrupamento, avisa que, em tabelas menores que 10 TB, quatro chaves podem render menos que duas quando o filtro usa uma só, e diz que a diferença some conforme a tabela cresce [@databrickscluster2026]. O piso explica o fim da frase: a **parte** da tabela que se lê é $n^{-1/d}$, que encolhe quando há mais arquivos.

## Alguém paga pelo arranjo, e costuma ser quem ninguém ouviu
O piso diz que duas perguntas independentes não ficam baratas ao mesmo tempo. Ele não diz **qual** delas deve pagar. Essa parte é decidida por gente, às vezes sem que ninguém perceba que decidiu. A cena é composta e fictícia, com números inventados.

Uma transportadora guarda as encomendas em 1.024 arquivos, agrupados por **cliente**. Há dois usos. Todo dia, às 6h, a diretora Graziela abre o relatório do maior cliente. E as agências perguntam, 1.500 vezes por dia, "o que chega para mim?", que filtra por **agência de destino**. Clientes mandam para toda parte, e as duas colunas são quase independentes.

O modelo desta aula dá a conta. Suponha um pedido de 16 MiB por arquivo, 0,35 segundo cada, com 8 pedidos ao mesmo tempo.

| Arranjo | Relatório da diretora | Uma busca de agência | Espera das agências por dia | Arquivos por dia |
|---|---|---|---|---|
| Por cliente (hoje) | 0,35 s | 44,8 s | 18 h 40 min | 1.536.001 |
| Curva das duas | 1,4 s | 1,4 s | 35 min | 48.032 |
| Por agência | 44,8 s | 0,35 s | 8 min 45 s | 2.524 |

### Como se chegou a isso sem vilão
Moacir, que cuida da tabela, herdou o arranjo. A nota de dois anos atrás diz: "cliente primeiro, a diretora abre às 6h". Ele já pensou em mudar e desistiu. "Não vou ser eu a deixar o relatório da Graziela lento."

Ondina coordena as agências e mandou três mensagens: "o sistema está lento". Sem número e sem exemplo, foram para a fila geral. Do lado dela, a resposta soa como descaso. Do lado de quem recebe, a mensagem é igual a outras vinte.

E Graziela não sabe de nada. Ninguém lhe perguntou se 45 segundos às 6h seriam um problema. O arranjo protege uma vontade que ela **nunca disse** ter.

James Detert e Amy Edmondson estudaram essas regras não escritas sobre quando é arriscado falar com quem manda. Elas ajudam a explicar o silêncio no trabalho além do que outros fatores já explicavam [@detert2011]. Lemos o resumo. Ele autoriza levar a sério o medo de Moacir, e não diz quantas vezes esse medo tem fundamento.

### Somar tudo também não é neutro
A tabela parece encerrar o caso: são 1.500 buscas contra uma. Cuidado. Kunjir e colegas estudaram um problema próximo, a divisão de uma memória rápida entre equipes, e abrem o artigo com um exemplo inventado em que quem perde é a direção. Escolher pelo total deixa de fora os relatórios de quem manda, e continua deixando quando se dá a eles peso 50% maior [@kunjir2015, p. 1 e 2]. Nos testes com cargas misturadas, a política que só olhava o total rendeu muito e teve índice de justiça muito baixo, e as que buscavam equilíbrio ficaram com um saldo bem melhor. Com um tipo só de carga, estas renderam quase o mesmo que ela [@kunjir2015, p. 11]. São cargas geradas por programa, e memória não é arquivo.

A lição serve para os dois lados. O critério "quem manda primeiro" esconde o custo das agências. O critério "o maior total" esconderia para sempre quem pergunta pouco e precisa muito, como a pessoa que investiga uma fraude uma vez por mês. Escreva o critério antes de olhar quem ganha com ele.

### A conversa que ninguém teve
Moacir leva a tabela a Graziela, com uma recomendação: agrupar por agência e deixar o relatório das 6h pronto às 5h30, em uma tabela pequena. Ela responde: "às 6h eu quero o número certo. Pode ser o das 5h30, se isso estiver escrito nele. Mas, em reunião com cliente, eu abro outro na hora".

A última frase muda a proposta. Fora do relatório pronto, abrir um cliente qualquer custará 44,8 segundos. Moacir diz isso ali, e não depois. Graziela aceita, com uma condição: rever em três meses, com a contagem de quantas vezes ela esperou. A tabela pequena ganha dono, que é ele, e mais uma carga para vigiar de madrugada.

::: exercicio Pergunte a quem manda
Um arranjo caro para muita gente existe por causa de uma pessoa importante, e você desconfia que ela não sabe. Escreva a mensagem a ela, em até cinco frases.
:::
::: solucao
Uma versão: "Graziela, o seu relatório das 6h abre em menos de um segundo porque a tabela foi organizada para ele. O efeito é que cada busca das agências leva 45 segundos, 1.500 vezes por dia. Recomendo inverter: as buscas caem para menos de um segundo, e o seu relatório chega pronto, com os números das 5h30. O que piora para você: abrir outro cliente na hora levará uns 45 segundos. Isso atrapalha alguma situação que eu não conheço?"

**Correção, de 0 a 5.** Mostra os dois lados com número (1). Recomenda, em vez de só relatar (1). Diz o que piora para ela, sem esconder no fim (2). Faz uma pergunta cuja resposta pode mudar o plano (1). Perde ponto quem acusa ("por sua causa") e quem pede desculpa por perguntar.
:::

**Um degrau acima.** Uma principal procura, em cada chave de partição, a frase "porque fulana usa", e vai conferir com a fulana. Uma diretora aprende algo menos confortável: quanto mais alto o cargo, mais gente organiza o trabalho em torno do que imagina que você quer. Vale perguntar, uma vez por trimestre, "o que está mais difícil para vocês por minha causa?".

## Qual curva, e com que pesos
A curva entrelaçada é a mais usada nos produtos, e não é a melhor em todo caso. Uma medida clássica é o número de trechos contínuos em que a curva quebra uma área pedida. A curva de Hilbert foi por muito tempo a referência nessa medida. Xu, Nguyen e Tirthapura provaram em 2018 que ela pode ficar longe do ótimo: em duas dimensões, para áreas quadradas, a distância pode crescer com $\sqrt{N}$, em que $N$ é o número de células. Eles propõem outra curva, que fica perto do ótimo para quadrados de qualquer tamanho [@xu2018, seção I].

Antes de trocar de curva por causa desse resultado, veja o que ele mede. O número de trechos importa quando cada trecho custa um salto no disco. Em arquivos de 1 GB sobre armazenamento de objetos, o que custa é abrir mais um arquivo, e trechos vizinhos caem no mesmo. A transferência do teorema para o lago de dados é uma hipótese a testar, e esta leitura é da aula.

Outra linha mexe nos pesos. A curva comum dá a mesma quantidade de bits a cada coluna. Gao, Ding, Sudhir e Madden deixam o número de bits variar e o aprendem a partir das consultas; relatam até 1,6 vez menos tempo e até 2 vezes menos linhas lidas do que com pesos iguais [@gao2024]. No nosso exemplo, dar todos os bits a $x$ é a ordenação simples, e dar metade a cada é a curva. Os pesos percorrem o caminho entre as duas.

## Procurar o melhor corte é difícil no sentido matemático
E se, em vez de escolher uma coluna, o sistema olhasse as consultas do mês passado e procurasse o corte que mais pula? Liwen Sun, na tese dele em Berkeley, formulou o problema assim: dadas as linhas e uma lista de consultas, dividir em blocos de tamanho igual para maximizar o total de linhas puladas. Ele provou que o problema é NP-difícil [@sun2017, seção 3.4.2]. Não se conhece algoritmo que garanta a melhor resposta em tempo razoável para tabelas grandes, e a maioria da área acredita que não exista.

O caminho prático são heurísticas. A comparação dele, no TPC-H, com 80 consultas de teste, é a mais instrutiva que lemos para esta aula, porque inclui o que uma equipe faria à mão [@sun2017, seção 3.7.3]:

| Arranjo | Partições ou blocos | Linhas lidas |
|---|---|---|
| Uma partição por data | cerca de 2.300 | 25,5% |
| Mês, região, segmento e quantidade, escolhidos à mão | cerca de 9.000 | 19,2% |
| Mês e, dentro dele, blocos guiados pelas consultas | cerca de 8.000 | 3,9% |
| O que as consultas de fato precisavam | | 0,7% |

Quadruplicar as partições à mão economizou seis pontos. Usar quase o mesmo número de blocos, com fronteiras escolhidas pelas consultas, economizou mais de vinte.

Yang e colegas atacaram o mesmo problema com uma árvore: cada nó corta os dados por um filtro que aparece nas consultas, e cada folha vira um bloco com tamanho mínimo. Uma versão escolhe o corte de maior ganho imediato. Outra aprende por tentativa e recompensa. Em dois registros reais de erros de uma empresa, a partição por data de chegada, que era a usada em produção, lia 100% das linhas. A árvore gulosa leu 3,1% e 1,7%, e a aprendida, 0,4% e 0,2% [@yang2020, tabela 2]. Por data não podava nada porque as consultas não filtravam por data de modo útil. A coluna errada, mesmo muito bem partida, equivale a coluna nenhuma.

## A poda que só existe depois que a consulta começa
Há filtros que ninguém escreveu. Uma consulta junta a tabela de viagens com a de linhas de ônibus e pede só as linhas da zona norte. A tabela de viagens não tem a coluna "zona", então nenhum resumo ajuda no planejamento. Durante a execução, porém, o motor lê primeiro a tabela pequena, descobre que as linhas pedidas são 12, 15 e 40, e só então olha os resumos da grande. Os arquivos que não podem ter 12, 15 nem 40 são pulados.

No Snowflake, entre as consultas em que essa poda agiu, metade eliminou 72% ou mais dos blocos do lado grande, e cerca de 13% eliminaram todos [@zimmerer2025, seção 6.3]. Para o projeto da tabela, a consequência é direta: a chave de **junção** mais usada concorre com a data como coluna de ordenação, mesmo que nunca apareça em um `WHERE`. Olhar só os filtros escritos leva a escolher a coluna errada.

# quebre
## O filtro existe e a poda não acontece
A partição só ajuda quando o motor consegue ligar o filtro à promessa. Quatro consultas sobre a mesma tabela, partida em 365 dias:

```python rodar
import re
import duckdb

duckdb.sql("""
    COPY (SELECT i % 365 AS dia, i AS viagem, i % 24 AS hora
          FROM range(3650) t(i))
    TO 'lago' (FORMAT parquet, PARTITION_BY (dia))""")


def arquivos_lidos(filtro):
    plano = duckdb.sql(f"""EXPLAIN SELECT count(viagem)
        FROM read_parquet('lago/*/*.parquet',
             hive_partitioning=true)
        WHERE {filtro}""").fetchall()[0][1]
    achado = re.search(r"(\d+)/(\d+)", plano)
    return achado.group() if achado else "todos"


for filtro in (
    "dia = 40",
    "dia BETWEEN 40 AND 46",
    "hora = 7",
    "viagem = 40",
):
    print(f"{filtro}: abre {arquivos_lidos(filtro)}")
```

As duas primeiras usam a coluna da pasta. As duas últimas não a mencionam. A última é a mais traiçoeira: a viagem 40 só pode estar no dia 40, e quem conhece a carga sabe disso. O motor não sabe, porque ninguém lhe contou que `dia` foi calculado a partir de `viagem`. "Todos" quer dizer aqui que os 365 arquivos precisam ser visitados, ao menos no rodapé.

O caso real é a data. A tabela é partida por `dia`, a consulta filtra por `momento >= '2026-05-02 10:00'`, e tudo é lido. Em tabelas no estilo do Hive, a solução foi pedir às pessoas que escrevessem os dois filtros. A especificação do Iceberg ataca a causa: a tabela guarda a **transformação** ("dia é a data de `momento`"), e o leitor deriva o filtro de partição a partir do filtro da coluna. Quem consulta não precisa saber como a tabela foi partida [@iceberg2026, seção Partitioning].

## A média esconde a cauda
"Pelo menos 1 GB por partição" costuma ser conferido com uma divisão. Os dados reais raramente se repartem por igual. Suponha 2.000 GB partidos por cidade, em que a segunda maior tem metade da primeira, a terceira um terço, e assim por diante.

```python rodar
def tamanhos(total_gb, valores):
    soma = sum(1 / k for k in range(1, valores + 1))
    return [total_gb / soma / k for k in range(1, valores + 1)]


for cidades in (50, 200, 1000):
    gb = tamanhos(2000, cidades)
    media = sum(gb) / cidades
    pequenas = sum(1 for g in gb if g < 1)
    print(
        f"{cidades:>4} cidades: média {media:5.1f} GB, "
        f"maior {gb[0]:.0f} GB, abaixo de 1 GB: {pequenas}"
    )
```

Com mil cidades, a média é 2 GB e passa na regra. Mesmo assim, 733 das mil partições ficam abaixo de 1 GB, e a maior tem 267 GB. As dez maiores concentram 39% do dado, e as 267 menores somam 4%. A regra aplicada à média aprovou um desenho em que três de cada quatro pastas são pequenas e uma é grande demais para uma tarefa só. Confira sempre a distribuição: mediana, menor, maior e a parte do dado que está em pastas pequenas. A hipótese de um sobre a posição é uma escolha da aula para imitar concentrações comuns, e a sua tabela terá outra forma.

## O custo que não aparece na consulta
Arquivos demais também pesam em quem guarda os nomes. No HDFS, um único servidor mantém todos os nomes na memória. Em 2011, Shvachko registrou o caso de um conjunto de máquinas do Yahoo com 70 milhões de arquivos e 80 milhões de blocos usando 50 GB de memória nesse servidor [@shvachko2011, p. 8]. São cerca de 330 bytes por objeto, tenha ele 1 KB ou 128 MB. O texto já observava que o tamanho médio dos arquivos vinha **caindo** ano a ano, com a chegada de usos mais variados.

O armazenamento de objetos não tem esse servidor único, e o problema muda de lugar. O S3 anuncia ao menos 3.500 gravações e 11.000 leituras por segundo para cada prefixo particionado, e aumenta a capacidade aos poucos [@s3perf2026]. Uma consulta que abre cem mil arquivos em um mesmo prefixo leva no mínimo nove segundos só para emitir os pedidos, se esse for o teto. Em uma tabela aberta, os nomes vão para o log, e passam a pesar no planejamento.

## Compactar não atravessa fronteiras
Quando a pasta é pequena, a compactação não salva o desenho. Ela junta arquivos da mesma partição e para na fronteira [@databrickspart2026]. Uma tabela partida por dia e loja, com 219 mil pastas de poucos megabytes, continua com 219 mil arquivos no melhor caso. A equipe do AutoComp descobriu o mesmo ao errar uma previsão: em um caso citado, a redução de arquivos foi superestimada em 28%, e uma das causas apontadas é o estimador contar os arquivos pequenos da tabela inteira sem descontar as fronteiras [@gruenheid2025, seção 7].

Trocar a coluna da pasta exige regravar a tabela. No Iceberg, a especificação permite mudar o esquema de partição sem reescrever: os arquivos antigos guardam o esquema antigo, os novos usam o novo, e o planejamento trata cada grupo com o seu [@iceberg2026, seção Partition Evolution]. O custo não some. Enquanto os arquivos antigos existirem, as consultas sobre eles podam pela regra velha.

## A ordem envelhece a cada carga
Ordenar resolve o dia da ordenação. Na carga seguinte chegam linhas com todos os valores outra vez.

::: teorema Camadas que se sobrepõem
Se cada uma de $k$ cargas é ordenada por dentro, e todas cobrem a mesma faixa de valores, um filtro de igualdade abre ao menos um arquivo de cada carga que contém o valor. O número de arquivos abertos cresce como $k$, mesmo que cada carga esteja perfeitamente ordenada.
:::

::: demonstracao
Um valor presente na carga pertence a alguma linha, e essa linha está em um arquivo cujo intervalo o contém, então o arquivo não pode ser pulado. Cargas diferentes têm arquivos diferentes, e as contagens se somam.
:::

```python rodar
import random


def abertos(arquivos, alvo):
    return sum(1 for a in arquivos if a[0] <= alvo <= a[-1])


def fatiar(linhas, tamanho=1000):
    linhas = sorted(linhas)
    return [linhas[i : i + tamanho] for i in range(0, len(linhas), tamanho)]


def comparar(dias, sorte, alvo=0.42):
    cargas = [[sorte.random() for _ in range(10_000)] for _ in range(dias)]
    camadas = [a for carga in cargas for a in fatiar(carga)]
    tudo = fatiar([v for carga in cargas for v in carga])
    return abertos(camadas, alvo), len(camadas), abertos(tudo, alvo)


for dias in (1, 7, 30):
    antes, total, depois = comparar(dias, random.Random(8))
    print(f"{dias:>2} cargas: abre {antes} de {total}; ", end="")
    print(f"com tudo reordenado, abre {depois}")
```

Depois de trinta cargas, o filtro abre trinta arquivos onde um seria suficiente. A partição por **data de chegada** não sofre disso, porque cada carga cai em uma pasta nova e nunca se sobrepõe às outras. É a vantagem de cortar pela coluna que cresce com o tempo. Para qualquer outra coluna, a ordem precisa ser refeita de tempos em tempos, e refazer é reescrever. O custo dessa manutenção é o assunto de [aula:viagem].

## Como ler os números desta literatura
Quatro cuidados valem para quase todo gráfico de "dados pulados".

**Bloco pulado não é tempo ganho.** Na tese de Sun, a leitura caiu cinco vezes em relação ao melhor arranjo manual, e o tempo com dados em disco, entre três e quatro [@sun2017, seção 3.7.3]. Sempre sobra trabalho que a poda não toca, como junções e agrupamentos.

**O passado precisa parecer com o futuro.** Os métodos guiados por consultas treinam em um período e são avaliados em outro parecido. Yang e colegas declaram essa hipótese no enunciado: as próximas linhas seguem a distribuição das atuais [@yang2020, seção 2.1]. Tsunami, de Ding e colegas, foi desenhado porque o antecessor perdia desempenho com colunas ligadas entre si e com consultas concentradas em uma região, situações que os autores consideram comuns [@ding2020, seção 1].

**Quem mede costuma vender.** Snowflake, Databricks e LinkedIn relatam sistemas próprios. Isso não invalida o número, e pede que você repita a medida na sua carga.

**O adversário importa.** O ganho de 1.000 vezes contra "nenhuma partição" pode ser de 3 vezes contra uma tabela ordenada por data. Procure sempre a comparação com o arranjo sem esforço.

# agora
## Antes de partir, meça a tabela que você tem
Toda decisão desta aula cabe em uma lista de arquivos com pasta e tamanho. As tabelas abertas guardam essa lista no log. Aqui ela é inventada: 40 pastas, em que uma tem arquivos de 900 MB e as outras têm arquivos minúsculos.

```sql rodar
create table arquivos as
  select range as arquivo, range % 40 as pasta,
         case when range % 40 = 0 then 900
              else 3 + range % 5 end as mb
  from range(400);
select count(distinct pasta) as pastas,
       count(*) as arquivos,
       round(median(mb), 1) as mediana_mb,
       round(100.0 * count(*) filter (mb < 128) / count(*))
         as pct_pequenos,
       round(100.0 * sum(mb) filter (mb < 128) / sum(mb))
         as pct_do_dado
from arquivos;
```

As duas últimas colunas precisam ser lidas juntas. Quase todos os arquivos são pequenos (98%), e eles guardam só 18% do dado. Se a consulta mais comum lê a pasta grande, compactar as outras não a acelera. Se ela varre tudo, são 390 aberturas para menos de um quinto do conteúdo.

O roteiro de decisão, na ordem:

1. A tabela inteira tem quantos GB? Abaixo de 1 TB, a recomendação da Databricks é não partir [@databrickspart2026].
2. Que coluna aparece no filtro da maioria das consultas, contada no histórico e não na memória de alguém?
3. Quantos valores ela tem, e como o dado se reparte entre eles? Olhe a mediana e a cauda.
4. A operação precisa apagar ou refazer blocos inteiros por essa mesma coluna?
5. Se a resposta a 2 ou 3 é ruim, ordene ou agrupe em vez de partir.

## Exercícios
::: exercicio Quanto da espera você paga
Uma tabela tem 10.000 arquivos de 0,5 MiB. Use o modelo de 30 ms de espera e 20 ms por MiB. Calcule o tempo total de trabalho para ler tudo, antes e depois de juntar em arquivos lidos em pedidos de 16 MiB. Depois diga quanto cai o tempo de relógio com 100 pedidos em paralelo.
:::
::: solucao
Antes: $10{.}000 \times (30 + 0{,}5 \times 20) = 400{.}000$ ms, ou 400 s de trabalho. São 5.000 MiB no total. Depois: $5{.}000/16 = 312{,}5$, isto é, 313 pedidos, com $312{,}5 \times 30 + 5{.}000 \times 20 \approx 109{,}4$ s. O trabalho cai 3,7 vezes. Com 100 pedidos em paralelo, se nada mais limitar, cai de cerca de 4 s para cerca de 1,1 s. O paralelismo divide os dois lados por 100 e não muda a razão. Ele só esconde o desperdício de quem olha o relógio, e a fatura continua a mostrar 10.000 pedidos em vez de 313.
:::

::: exercicio Explosão na gravação
Um programa com 200 gravadores escreve 2 milhões de linhas por carga em uma tabela partida por dia e loja. Cada carga toca 3 dias e 300 lojas. Estime os arquivos criados por carga e proponha duas mudanças.
:::
::: solucao
São $P = 900$ pastas e $n/W = 10{.}000$ linhas por gravador. A chance de um gravador não encontrar uma pasta é $(1 - 1/900)^{10000} \approx e^{-11{,}1} \approx 0{,}000015$. O número esperado é praticamente $200 \times 900 = 180{.}000$ arquivos, com 11 linhas cada. Primeira mudança: redistribuir por dia e loja antes de gravar, o que leva a cerca de 900 arquivos. Segunda: tirar a loja da partição e ordenar por ela dentro do dia, o que permite 3 pastas com poucos arquivos cada. A segunda resolve a causa, porque 2.200 linhas por pasta ainda é muito pouco.
:::

::: exercicio O melhor número de pastas
Uma consulta lê sempre uma pasta inteira. Planejar custa $\alpha$ por pasta existente, e ler custa $\beta$ por GB. A tabela tem $V$ GB, repartidos por igual em $P$ pastas. Ache o $P$ que minimiza o custo e diga o que acontece com o tamanho da melhor pasta quando a tabela cresce.
:::
::: solucao
O custo é $T(P) = \alpha P + \beta V / P$. A derivada é $\alpha - \beta V / P^2$, que zera em $P^* = \sqrt{\beta V / \alpha}$. A segunda derivada, $2 \beta V / P^3$, é positiva, então é um mínimo. A pasta ideal tem $V / P^* = \sqrt{\alpha V / \beta}$ GB. Ela **cresce** com a raiz do tamanho da tabela: quadruplicar o dado pede o dobro de pastas, cada uma com o dobro do tamanho.

```python rodar
from math import sqrt


def custo(pastas, gb, por_pasta_ms, por_gb_ms):
    return pastas * por_pasta_ms + gb / pastas * por_gb_ms


GB, PASTA, LEITURA = 2000, 2, 400
melhor = sqrt(GB * LEITURA / PASTA)
print(f"melhor número de pastas: {melhor:.0f}")
for pastas in (24, 365, 632, 5000, 100_000):
    segundos = custo(pastas, GB, PASTA, LEITURA) / 1000
    print(f"{pastas:>7} pastas: {segundos:6.1f} s, {GB / pastas:7.2f} GB por pasta")
```

O mínimo é largo. Com 365 pastas em vez de 632, a consulta demora 2,9 s em vez de 2,5 s. Errar por muito é que custa: 24 pastas dão 33 s, e cem mil dão 200 s. Os parâmetros são inventados. A forma da curva é o que se leva daqui.
:::

```svg alt="Curva em forma de U: 33 segundos com 24 pastas, mínimo de 2,5 segundos com 632 e 200 segundos com cem mil" legenda="Leia da esquerda para a direita. À esquerda, cada pasta é grande demais para ler; à direita, há pastas demais para planejar. Eixos em escala logarítmica, com números inventados."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="16" y="24" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Pastas de menos e pastas demais custam caro</text><path d="M50 40v170h335" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><path d="M65 97L72 103L78 110L85 116L92 123L99 129L106 135L113 142L119 148L126 154L133 160L140 165L147 170L154 175L160 179L167 182L174 183L181 184L188 184L195 182L201 179L208 175L215 171L222 166L229 160L236 154L242 148L249 142L256 136L263 130L270 123L277 117L283 110L290 104L297 97L304 91L311 84L318 78L324 71L331 65L338 58L345 52L352 45L359 39" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="65" cy="97" r="6" fill="#facc15"/><text x="76.77732182035169" y="100.76671299981442" fill="#facc15" font-size="15" text-anchor="start">24 pastas: 33 s</text><circle cx="181" cy="184" r="6" fill="#facc15"/><text x="181.2588004191556" y="170.15897222157656" fill="#facc15" font-size="15" text-anchor="middle">632: 2,5 s</text><circle cx="362" cy="36" r="6" fill="#facc15"/><text x="349.59999999999997" y="40.11830536652519" fill="#facc15" font-size="15" text-anchor="end">cem mil: 200 s</text><text x="385" y="232" fill="#a9b7c6" font-size="15" text-anchor="end">mais pastas →</text><text x="56" y="54" fill="#a9b7c6" font-size="15" text-anchor="start">mais tempo ↑</text></svg>
```

::: exercicio Um filtro que poda pouco
Uma coluna tem 40% de valores nulos, espalhados ao acaso, e a consulta filtra `coluna = 7`. Os arquivos têm mil linhas e estão ordenados por essa coluna, com os nulos no fim. Quantos arquivos são abertos? E se o resumo do arquivo não registrar que ele só tem nulos?
:::
::: solucao
Com a ordenação, os 60% de valores presentes ficam em ordem e só os arquivos cujo intervalo contém 7 são abertos, um ou poucos. Os 40% finais têm apenas nulos, e um arquivo assim não tem mínimo nem máximo. Se o resumo traz a contagem de nulos e a de linhas, o motor vê que são iguais e pula. Se não traz, a ausência de resumo precisa ser lida como "talvez", e **40% dos arquivos são abertos** para não achar nada. A regra geral vem da definição: sem uma afirmação verdadeira que exclua o arquivo, ele é aberto.
:::

::: exercicio O piso em d colunas (nível de qualificação)
Uma tabela tem uma linha para cada ponto de $\{1, \dots, L\}^d$, em $n$ arquivos de $m$ linhas, com $nm = L^d$. Prove que, em qualquer arranjo, a média de arquivos abertos entre todos os filtros de igualdade em uma coluna é ao menos $n^{1 - 1/d}$. Diga quando há igualdade.
:::
::: solucao
Seja $a_{ij}$ o número de valores distintos da coluna $j$ no arquivo $i$. As linhas do arquivo cabem no produto dos conjuntos de valores, logo $\prod_j a_{ij} \ge m$. Pela desigualdade entre média aritmética e geométrica,

$$ \sum_{j=1}^{d} a_{ij} \ge d \left( \prod_j a_{ij} \right)^{1/d} \ge d \, m^{1/d} $$

Há $dL$ filtros. O arquivo $i$ é aberto em $\sum_j a_{ij}$ deles, então a soma das aberturas é ao menos $n d m^{1/d}$. Com $L = (nm)^{1/d}$, a média é ao menos

$$ \frac{n \, d \, m^{1/d}}{d \, (nm)^{1/d}} = n^{1 - 1/d} $$

As duas desigualdades viram igualdade quando cada arquivo é um produto completo ($\prod_j a_{ij} = m$) com lados iguais ($a_{ij} = m^{1/d}$). Isso exige que $m^{1/d}$ seja inteiro e divida $L$. A curva entrelaçada satisfaz as condições quando $L = 2^k$ e $m = 2^{dr}$.
:::

::: exercicio Por que o melhor corte é NP-difícil (nível de qualificação)
Parta $N$ linhas em dois blocos de tamanho $N/2$ para maximizar a soma, sobre as consultas, das linhas puladas. Reduza a este o problema de cortar um hipergrafo em duas metades iguais atravessando o mínimo de arestas, que é NP-difícil. A redução é de Sun [@sun2017, seção 3.4.2]; escreva a sua prova.
:::
::: solucao
Dado o hipergrafo com $N$ vértices e arestas $e_1, \dots, e_k$, crie uma linha por vértice e uma consulta por aresta. A consulta $j$ seleciona as linhas dos vértices de $e_j$. Um bloco é pulado pela consulta $j$ quando não contém vértice de $e_j$.

Fixe uma divisão em metades. Se $e_j$ cabe inteira em um lado, o outro bloco é pulado, e a consulta pula $N/2$ linhas. Se $e_j$ atravessa o corte, nenhum bloco é pulado. Com $c$ arestas atravessadas, o total pulado é $\frac{N}{2}(k - c)$. Como $N$ e $k$ são fixos, maximizar as linhas puladas é o mesmo que minimizar $c$. A construção é polinomial. Um algoritmo eficiente para o corte de tabelas resolveria o problema do hipergrafo.
:::

## Um roteiro de pesquisa que cabe em seis semanas
**Pergunta.** Em uma carga real, quanto da poda perdida vem da falta de ordem, e quanto vem de consultas que de fato precisam de muitas linhas?

**Por que importa.** Zimmerer e colegas viram cerca de 27% de consultas com filtro e nenhuma poda, e listam as duas causas sem separá-las [@zimmerer2025, seção 3.3]. Só a primeira tem conserto.

**Método.** Tome um conjunto público de viagens de táxi ou de ônibus e um histórico de consultas da sua equipe, sem dados pessoais. Para cada consulta, calcule três números: arquivos abertos no arranjo atual, arquivos com ao menos uma linha que serve, e o piso $\lceil k/m \rceil$, em que $k$ é o número de linhas que servem. A distância entre o primeiro e o segundo é resumo impreciso. Entre o segundo e o terceiro, é falta de ordem.

**Ameaças à validade.** Um só conjunto de dados; consultas de poucas pessoas; colunas ligadas entre si, que favorecem qualquer ordem. Relate por consulta, não pela média do total, e publique o código do cálculo.

# lembrar
## Pasta ou agrupamento: quem defende o quê
::: debate Fronteira fixa contra tamanho fixo
**A favor do agrupamento.** A documentação da Databricks, atualizada em dezembro de 2026, recomenda agrupamento para todas as tabelas gerenciadas e diz que a maioria das tabelas com menos de 100 TB não precisa de partição [@databrickspart2026]. O argumento é o desta aula: a fronteira fixa cria pastas pequenas, e trocar de coluna custa uma regravação.

**A favor da partição.** Os arranjos aprendidos mais fortes não a abandonam. Sun parte por mês e só depois divide dentro do mês, e assim cada mês pode ser inserido, retirado e reorganizado sozinho [@sun2017, seção 3.6]. No LinkedIn, a carga central mantém partições por hora e depois por dia, com arquivos perto de 512 MB, e o problema dos arquivos pequenos está nas tabelas derivadas [@gruenheid2025, seção 2].

**Em que condição cada lado tem razão.** A partição ganha quando a fronteira é também uma unidade de operação, a coluna tem poucos valores, e cada valor traz muito dado. O agrupamento ganha quando o filtro é o único motivo, os tamanhos são desiguais, ou ninguém sabe ainda como a tabela será consultada. Essa última situação é a de quase toda tabela nova.
:::

Repare no que une os dois lados. Ninguém defende partir por uma coluna com um valor por linha, e ninguém dispensa os resumos por arquivo.

## O que ainda está em aberto
::: aberto Reorganizar com mais de um objetivo
Compactar junta arquivos pequenos. Agrupar melhora a poda. As duas operações reescrevem dados e disputam a mesma verba. O artigo do AutoComp escolhe o que compactar por uma soma ponderada de ganho e custo, e registra como trabalho futuro tratar os objetivos sem fundi-los em um número e incluir o agrupamento na decisão [@gruenheid2025, seção 8].

**Como investigar.** Pergunta: com uma verba fixa de reescrita, quando agrupar rende mais do que compactar? Método: simular uma tabela que cresce, com um histórico de consultas público, e comparar políticas pela mesma quantidade de GB reescritos. Ameaça à validade: o resultado depende da rapidez com que as consultas mudam, então varie essa rapidez de propósito.
:::

::: aberto Testes padronizados que se pareçam com a vida real
O TPC-H subestima a poda, e quem mede cargas reais é quem pode vê-las. Zimmerer e colegas pedem testes com filtros mais seletivos, junções com lados pequenos e consultas com `LIMIT` [@zimmerer2025, seção 8.3]. O estudo da frota do Redshift chega a críticas próximas por outros dados: tamanhos com cauda longa e repetição alta de consultas, que os testes não têm [@vanrenen2024, seções 4 e 5].

**Como investigar.** Pergunta: que propriedades mínimas um gerador de consultas precisa copiar para que a ordem entre dois arranjos seja a mesma do ambiente real? Dado: estatísticas publicadas das frotas. Ameaça: um gerador ajustado a uma empresa pode reproduzir os vícios dela.
:::

::: aberto Quando reaprender o arranjo
Os métodos guiados por consultas supõem que o futuro repita o passado. Yang e colegas dizem que, em geral, nenhuma função de corte tem garantia para dados que ainda não chegaram [@yang2020, seção 2.1]. Falta uma regra bem fundamentada para decidir quando o arranjo envelheceu a ponto de pagar uma reescrita.

**Como investigar.** Trate como um problema de decisão em sequência: a cada dia, manter ou reescrever. Compare a política com a de quem conhece o futuro inteiro, e meça a razão entre os custos no pior caso.
:::

## O que faria esta aula mudar de resposta
A recomendação "comece sem partição" depende de três fatos que podem mudar. O primeiro é haver resumos por arquivo fora do arquivo. Se você guarda Parquet solto, sem log, a pasta volta a ser o único degrau barato, e partir cedo faz mais sentido. O segundo é a espera por pedido: se ela cair de 30 ms para 1 ms, o tamanho de equilíbrio cai de 1,5 MiB para cerca de 50 KiB, e arquivos pequenos deixam de assustar na leitura, embora continuem a pesar nos metadados. O terceiro é o tamanho mínimo que cada plataforma recomenda, um número de produto, que já mudou e mudará outra vez.

O que não depende de versão é o piso. Com duas perguntas independentes, alguém paga $\sqrt{n}$. Projetar o arranjo é escolher quem.
