# ideia
## A chave nasce de três funções, e cada uma falha de um jeito
A parte curta mostrou `md5(upper(trim(x)))`. Vale separar o que há ali dentro, porque quase todo defeito de chave por hash vem de confundir as peças.

::: definicao Chave calculada
Sejam $x_1, \dots, x_n$ as partes de uma chave de negócio. A chave calculada é $k = h(e(c_1(x_1), \dots, c_n(x_n)))$, em que $c_i$ **padroniza** cada parte, $e$ **junta** as partes em um só texto e $h$ é a função de **hash**, que devolve um código de tamanho fixo.
:::

Cada peça tem uma obrigação própria.

| Peça | O que precisa garantir | Falha típica | Sintoma |
|---|---|---|---|
| $c$, padronizar | duas grafias da mesma coisa dão o mesmo texto, e coisas diferentes não | espaço, acento, zero à esquerda | um cliente vira dois, ou dois viram um |
| $e$, juntar | listas diferentes dão textos diferentes | colar sem separador, pular nulo | dois vínculos viram um |
| $h$, resumir | textos diferentes dão códigos diferentes, na prática | código curto demais | colisão ao acaso |

::: teorema Quando a chave identifica
Se $e$ é injetora (nunca dá o mesmo texto para listas diferentes) e $h$ não colide nos textos que a empresa de fato tem, então duas linhas recebem a mesma chave exatamente quando as suas partes padronizadas são iguais.
:::
::: demonstracao
Se as partes padronizadas são iguais, $e$ e $h$, que são funções, devolvem o mesmo valor. No outro sentido, chaves iguais significam que $h$ deu o mesmo código a dois textos. Como $h$ não colide neles, os textos são iguais. Como $e$ é injetora, as listas de partes são iguais.
:::

Repare no que o teorema **não** diz. Ele não garante que partes iguais descrevam o mesmo cliente. Isso depende de $c$ e, antes dela, da escolha da chave de negócio. As três obrigações têm naturezas diferentes: a de $h$ é uma conta de probabilidade, a de $e$ é uma prova que se faz uma vez, e a de $c$ é uma decisão de negócio que ninguém prova. As equipes costumam discutir a primeira, que é a menos arriscada das três.

```svg alt="Três caixas em sequência: padronizar, juntar e resumir. Sob cada uma, a natureza da garantia: decisão de negócio, prova e probabilidade" legenda="Leia da esquerda para a direita. A cor muda porque a garantia muda: uma se decide, uma se prova e uma se calcula."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="200" y="28" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">Três peças, três garantias</text><rect x="10" y="50" width="116" height="62" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="68.0" y="78.0" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">padronizar</text><text x="68.0" y="99.0" fill="#e6edf3" font-size="15" text-anchor="middle">"cl2 " → CL2</text><text x="68" y="144" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">se decide</text><text x="68" y="166" fill="#a9b7c6" font-size="15" text-anchor="middle">com o negócio</text><path d="M127 81H141" stroke="#a9b7c6" stroke-width="2.5"/><rect x="142" y="50" width="116" height="62" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200.0" y="78.0" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">juntar</text><text x="200.0" y="99.0" fill="#e6edf3" font-size="15" text-anchor="middle">1, 12 → 1|12</text><text x="200" y="144" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">se prova</text><text x="200" y="166" fill="#a9b7c6" font-size="15" text-anchor="middle">uma vez</text><path d="M259 81H273" stroke="#a9b7c6" stroke-width="2.5"/><rect x="274" y="50" width="116" height="62" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="332.0" y="78.0" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">resumir</text><text x="332.0" y="99.0" fill="#e6edf3" font-size="15" text-anchor="middle">→ f293...</text><text x="332" y="144" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">se calcula</text><text x="332" y="166" fill="#a9b7c6" font-size="15" text-anchor="middle">com o volume</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.6s" repeatCount="indefinite" path="M10 81H390"/></circle><text x="200" y="204" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">a menos segura é a primeira</text></svg>
```

## O que mudou entre a primeira e a segunda versão do método
Na primeira versão do Data Vault, a chave das tabelas era um número gerado em sequência. Quem carregava um satélite precisava antes achar o número no hub. Isso impunha uma ordem: hubs, depois links, depois satélites. Giebler e colegas resumem a mudança: na versão 2.0, com a chave calculada a partir da chave de negócio, todas as tabelas podem ser carregadas em paralelo [@giebler2019, p. 5].

A troca é clara: a sequência depende do **estado** do banco, e o hash depende só do **texto**. Um segundo sistema, em outra máquina, chega à mesma chave sem perguntar nada. É a etiqueta dos dois terminais.

O ganho tem um preço que se comenta pouco. Jovanović e colegas lembram para que serve uma chave substituta, isto é, um número sem significado: ela deixa a chave natural **mudar** sem levar junto o resto dos dados, o que eles consideram de grande importância prática para integrar sistemas [@jovanovic2012, p. 123]. O hash abre mão disso. Se o código do cliente muda na origem, a chave muda, e a história anterior fica presa à chave antiga. Os dois lados têm razão em condições diferentes: a sequência protege contra a troca do código, e o hash protege contra a dependência entre cargas.

## PIT e bridge não acrescentam fatos
::: definicao Tabela PIT
Dados um hub, satélites $S_1, \dots, S_m$ e uma lista de datas $D$, a PIT tem uma linha para cada chave $k$ e cada data $d \in D$. Em cada linha, para cada satélite $S_j$, ela guarda $p_j(k, d) = \max\{t : (k, t) \in S_j,\ t \le d\}$, ou uma marca de ausência se não há versão até $d$.
:::

A definição deixa ver duas coisas. A PIT guarda **endereços**, e não atributos: a documentação do AutomateDV, um pacote que gera Data Vault com dbt, fala em registrar a chave e a data de carga de cada satélite, para que as consultas usem só junções por igualdade [@autodvpit]. E ela é uma função do que já está nos satélites. Por isso pode ser apagada e refeita.

A **bridge** faz o mesmo com caminhos. Ela percorre um hub e vários links e guarda as chaves encontradas em cada data. A mesma documentação avisa que ela não traz conteúdo de satélite, mas pode trazer contas prontas, no grão escolhido [@autodvbridge]. Essa permissão é útil e perigosa, como mostra a parte "Quebre".

## Vizinhos com que a chave por hash é confundida
| Vizinho | De onde sai | Dois sistemas chegam ao mesmo valor? | Muda se o código de negócio mudar? |
|---|---|---|---|
| Chave por hash | do texto da chave de negócio | sim, com a mesma regra | sim |
| Sequência | de um contador no banco | não | não |
| UUID aleatório | de um sorteio | não | não |
| Chave natural | da própria origem | sim | sim |
| `hashdiff` | do texto dos atributos | sim | não identifica: compara versões |
| Senha guardada | de uma função lenta, com sal | não deve | outro problema, veja [aula:senha] |

A penúltima linha merece atenção. O **hashdiff** é o hash dos atributos de um satélite, usado para saber se algo mudou. Usa a mesma função que a chave, com outra finalidade, e por isso tem outra conta de risco. Ela está em "Linha a linha".

# imagine
## A etiqueta acerta a regra e esconde três problemas
Os dois terminais que escrevem a mesma etiqueta sem se telefonar são uma boa imagem da chave calculada. A comparação falha em três pontos.

**A etiqueta de verdade se lê; o hash não.** Quem vê "MOCHILA AZUL 12/03" percebe um erro de digitação. Quem vê `f2931002` não percebe nada. Por isso o hub guarda também o código original: sem ele, uma chave errada não tem como ser investigada.

**A regra da etiqueta junta objetos diferentes.** Duas mochilas azuis perdidas no mesmo dia recebem a mesma etiqueta, e a culpa não é da caligrafia. Tipo, cor e data não identificam uma mochila. No banco de dados é igual: se a chave de negócio não identifica, o hash repete o engano com perfeição.

**O balcão não guarda história.** A etiqueta diz qual é o objeto. O que aconteceu com ele a cada dia pertence aos satélites, e encontrar o dia certo em vários deles é o trabalho da PIT. Na rede de ônibus, ela seria uma folha pregada na parede: "em 30 de setembro, a ficha válida deste objeto é a de 15 de março".

# preveja
## A intuição erra a colisão nos dois sentidos
"Em uma tabela com bilhões de linhas, o MD5 vai colidir?" As pessoas erram para mais e para menos.

O erro para menos é o **paradoxo do aniversário**. Em um grupo de 23 pessoas, a chance de duas fazerem aniversário no mesmo dia já passa de metade. O motivo é que se comparam pares, e 23 pessoas formam 253 pares [@stevens2012, p. 11]. A chance de alguém fazer aniversário no **seu** dia é outra, bem menor. Preneel, na tese de doutorado de 1993, dá a regra geral: com cerca de $\sqrt{n}$ amostras em um conjunto de $n$ valores, a coincidência passa a ser provável [@preneel1993, p. 43].

O erro para mais aparece até em documentação de ferramenta. A página de hash do AutomateDV diz que, com mais de "alguns bilhões" de linhas, há chance de colisão com MD5 [@autodvhash]. Chance há sempre. A questão é de que tamanho, e isso se calcula.

::: teorema Limite do aniversário
Se $n$ textos diferentes recebem códigos de $b$ bits sorteados de modo uniforme e independente, a chance de haver ao menos uma colisão é no máximo $\dfrac{n(n-1)}{2^{b+1}}$.
:::
::: demonstracao
Há $n(n-1)/2$ pares. Cada par coincide com chance $2^{-b}$. A chance de ocorrer ao menos um de vários eventos é, no máximo, a soma das chances de cada um. A soma é $\frac{n(n-1)}{2} \cdot 2^{-b}$.
:::

O programa abaixo usa a aproximação $1 - e^{-\text{pares}/2^b}$, que continua boa quando a chance deixa de ser pequena.

```python rodar
from math import expm1


def alguma_colisao(n, bits):
    pares = n * (n - 1) // 2
    return -expm1(-pares / 2**bits)


tamanhos = [32, 64, 128, 256]
print("bits  " + "".join(f"{b:>9}" for b in tamanhos))
for n in (10**5, 10**9, 5 * 10**9, 10**12):
    chances = [alguma_colisao(n, b) for b in tamanhos]
    print(f"{n:<6.0e}" + "".join(f"{c:>9.1e}" for c in chances))
```

Leia a coluna de 128 bits, que é a do MD5. Com 5 bilhões de linhas, a chance fica perto de $4 \cdot 10^{-20}$. Com um trilhão, perto de $1{,}5 \cdot 10^{-15}$. Para chegar a uma chance em um milhão seriam precisas cerca de $2{,}6 \cdot 10^{16}$ chaves. O aviso do manual está, portanto, certo em princípio e enganoso na escala.

Agora leia a coluna de 64 bits. Com 5 bilhões de linhas, a chance é de 49%. Esta é a armadilha real: alguém corta o MD5 pela metade para a chave caber em um número inteiro, e o que era desprezível vira cara ou coroa.

::: limite O que a conta supõe
O teorema trata o hash como um sorteio. Para dados comuns, essa é uma hipótese de trabalho aceita. Ela deixa de valer quando alguém **escolhe** os textos para colidir, caso discutido em "Quebre".
:::

## Duas grafias iguais para o olho e diferentes para o hash
Antes de rodar, preveja: em quais destes seis casos `upper(trim(x))` dá a mesma chave?

```sql rodar
CREATE MACRO chave(x) AS md5(upper(trim(x)));
CREATE TABLE casos (caso VARCHAR, a VARCHAR, b VARCHAR);
INSERT INTO casos VALUES
  ('espaço na ponta', 'CL2', ' CL2 '),
  ('tabulação na ponta', 'CL2', 'CL2' || chr(9)),
  ('espaço no meio', 'CL 2', 'CL  2'),
  ('zero à esquerda', '2', '002'),
  ('acento em 1 ou 2 letras', 'JOSÉ', 'JOSE' || chr(769)),
  ('maiúscula com sentido', 'aB3', 'Ab3');
SELECT caso, chave(a) = chave(b) AS mesma_chave
FROM casos;
```

Só o primeiro e o último. O primeiro é o que se queria. O último é um **falso encontro**: em um sistema cujos códigos distinguem maiúsculas, `aB3` e `Ab3` são dois objetos, e a regra os fundiu.

Os quatro do meio são falsas separações, e cada um tem uma causa:
- o `trim` do DuckDB tira espaços, e a tabulação continua lá;
- o espaço no meio do código não está em ponta nenhuma;
- `2` e `002` são o mesmo número e textos diferentes;
- "É" pode ser gravado como uma letra ou como "E" seguido de um acento, e na tela os dois são idênticos.

A lição vale mais que a lista. A função $c$ não sai de um manual: ela sai de **olhar os códigos de cada fonte**. Um teste barato ajuda. Conte quantos códigos diferentes existem antes e depois de padronizar, por fonte. Se o número cai, alguém precisa olhar os pares que se juntaram e dizer se eram mesmo repetidos.

## O que se espera da segunda execução
A previsão da parte curta costuma dar certo para o hub. Para o satélite, muita gente estende o raciocínio: "se rodar duas vezes não muda nada, rodar qualquer lote de novo também não". Isso é falso, e a próxima parte mostra por quê.

# rodar
## A carga do hub é uma união, e por isso aguenta quase tudo
Helland define uma operação **idempotente** como aquela em que uma nova execução não produz mudança substantiva, e observa que cabe à aplicação dizer o que é substantivo [@helland2007, p. 8 do PDF]. No hub, a definição fica precisa.

::: teorema As chaves do hub não dependem da ordem
Seja $K(H)$ o conjunto de chaves do hub e $K(L)$ o de um lote. A carga que insere só o que falta produz $K(H) \cup K(L)$. Logo, carregar os mesmos lotes em qualquer ordem, com qualquer repetição, deixa o hub com as mesmas chaves.
:::
::: demonstracao
Uma chave está no hub depois da carga se já estava ou se veio no lote, o que é a definição de união. A união é comutativa, associativa e idempotente ($A \cup A = A$). Uma sequência de cargas dá a união de todos os lotes, seja qual for a ordem ou a repetição.
:::

O enunciado fala só das **chaves**. As outras colunas do hub, data de carga e origem, seguem outra regra: ficam as do primeiro lote que chegou. Se dois sistemas trazem o cliente CL2 no mesmo dia, a origem registrada depende de qual carga terminou antes. Em um projeto com cargas paralelas, essa coluna pode sair diferente em duas execuções completas. Não é defeito do modelo, mas quem compara dois ambientes linha a linha se assusta. Para eliminar a diferença, guarde a **menor** data e, no empate, a menor origem em ordem alfabética. O mínimo também é comutativo, associativo e idempotente, a mesma família de operações da aula [aula:crdt].

Uma ressalva: a prova supõe uma carga por vez. Se duas sessões verificam ao mesmo tempo que CL2 não existe, as duas inserem. A proteção vem de uma restrição de unicidade, de uma transação com isolamento suficiente ([aula:mvcc]) ou de uma fila por tabela. Muitos bancos analíticos aceitam declarar a chave primária e não a verificam; confira o seu.

## A carga do satélite depende da ordem
O satélite insere uma versão quando ela difere da **última** guardada. A comparação com a última, e não com todas, é proposital: se o plano foi básico, virou pleno e voltou a básico, a volta é um fato e precisa de linha própria.

Só que "a última" depende do que veio antes. A carga do satélite não é uma união. Veja o que acontece quando alguém roda de novo um lote antigo. O programa compara duas regras: na primeira, a linha recebe a data do relógio; na segunda, a data do próprio lote, e lotes mais velhos que a última versão são ignorados.

```python rodar
def carregar(satelite, lote, dia, segura):
    ultima = max(satelite, default=("", None))
    if segura and dia <= ultima[0]:
        return satelite
    if lote == ultima[1]:
        return satelite
    return satelite | {(dia, lote)}


def rodar(ordem, segura):
    satelite = set()
    for dia_do_lote, valor, relogio in ordem:
        dia = dia_do_lote if segura else relogio
        satelite = carregar(satelite, valor, dia, segura)
    return sorted(satelite)


segunda = ("03-02", "básico")
terca = ("03-03", "pleno")
normal = [(*segunda, "03-02"), (*terca, "03-03")]
dobrada = normal + [(*terca, "03-04")]
velha = normal + [(*segunda, "03-04")]

casos = {"normal": normal, "repete a última": dobrada, "repete uma antiga": velha}
for nome, ordem in casos.items():
    print(nome)
    print("  data do relógio:", rodar(ordem, False))
    print("  data do lote:   ", rodar(ordem, True))
```

Repetir a última carga é inofensivo nas duas regras. Repetir a de segunda-feira cria, na primeira regra, uma versão falsa: o satélite passa a dizer que em 4 de março o cliente voltou ao plano básico. Nenhuma mensagem aparece. A operação é idempotente no sentido estrito, $f(f(x)) = f(x)$, e mesmo assim não é segura para reprocesso.

```svg alt="Linha do tempo de um cliente com básico em 2 de março, pleno em 3 de março e uma volta falsa a básico em 4 de março, causada pela repetição do lote antigo" legenda="Os dois primeiros pontos são fatos. O terceiro nasceu de uma repetição: o lote de 2 de março foi lido de novo no dia 4 e pareceu novidade."
<svg viewBox="0 0 400 220" font-family="system-ui"><rect width="400" height="220" fill="#0f1419"/><text x="200" y="34" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">O que o satélite passa a contar</text><text x="320" y="60" fill="#fb8b8b" font-size="15" text-anchor="middle">versão falsa</text><path d="M30 110H380" stroke="#64748b" stroke-width="3"/><circle cx="80" cy="110" r="12" fill="#6aaeff"/><text x="80" y="84" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">básico</text><text x="80" y="146" fill="#a9b7c6" font-size="15" text-anchor="middle">2 de março</text><circle cx="200" cy="110" r="12" fill="#34d399"/><text x="200" y="84" fill="#34d399" font-size="17" text-anchor="middle" font-weight="700">pleno</text><text x="200" y="146" fill="#a9b7c6" font-size="15" text-anchor="middle">3 de março</text><circle cx="320" cy="110" r="12" fill="#fb8b8b"/><text x="320" y="84" fill="#fb8b8b" font-size="17" text-anchor="middle" font-weight="700">básico</text><text x="320" y="146" fill="#a9b7c6" font-size="15" text-anchor="middle">4 de março</text><path d="M312 98l16 24M328 98l-16 24" stroke="#0f1419" stroke-width="3"/><path d="M80 158V182H320V158" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M80 158V182H320V158"/></circle><text x="200" y="208" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">o lote antigo foi lido de novo</text></svg>
```

::: teorema Repetir com a data do lote é seguro
Suponha que cada lote traz sua data, que os lotes foram carregados uma vez em ordem crescente e que a regra insere apenas quando a data do lote é maior que a da última versão **e** o valor difere dela. Então repetir qualquer lote já carregado, em qualquer ordem, não altera o satélite.
:::
::: demonstracao
Seja $u$ a data da última versão guardada e $d$ a do lote repetido. Se $d \le u$, a regra ignora o lote. Se $d > u$, o lote já tinha sido lido depois da última inserção e não gerou linha, o que só acontece quando seu valor é igual ao da última versão. A regra compara de novo, encontra a mesma igualdade e não insere. Nos dois casos o satélite fica igual, e o argumento se repete para o próximo lote.
:::

O teorema tem uma hipótese que a vida quebra: a de que os lotes chegaram em ordem **na primeira vez**. Um lote que nunca foi lido e chega atrasado também tem $d \le u$, e a regra o joga fora em silêncio. Ela protege da repetição e perde o atraso. Distinguir os dois casos exige um registro dos lotes já lidos. A aula [aula:backfill] trata do reprocesso em geral; aqui importa que o satélite, sozinho, não sabe a diferença.

## Dois relógios, e a pergunta que cada um responde
O que fazer com o lote atrasado? Depende do que a coluna de data significa. Snodgrass separa dois tempos: o **tempo de validade**, em que o fato valia no mundo, e o **tempo de transação**, em que o banco o registrou. Uma tabela de tempo de transação só recebe acréscimos, porque não se pode mudar o que esteve gravado ontem [@snodgrass2000, p. 249].

A data de carga do vault é tempo de transação. Logo, o lote atrasado de 2 de março, lido no dia 4, deve entrar com data de carga 4 e com uma segunda coluna dizendo que valia desde o dia 2. A documentação do AutomateDV descreve essa segunda coluna, `EFFECTIVE_FROM`. Diz que as duas juntas permitem perguntar "o que sabíamos e quando" e "o que aconteceu e quando", e avisa que a segunda coluna não faz parte do padrão Data Vault 2.0 [@autodvsat].

| Pergunta | Coluna que filtra |
|---|---|
| O que o banco sabia em 3 de março? | data de carga |
| O que valia em 3 de março, com tudo o que se sabe hoje? | data de efeito |
| O que o banco achava, em 3 de março, que valia em 2 de março? | as duas |

A regra segura do programa usou a data do lote como se fosse a de carga. Isso é aceitável quando os lotes chegam no dia e em ordem. Quando não chegam, você precisa das duas colunas e de uma decisão escrita sobre qual delas ordena as versões.

## Quanto trabalho a PIT evita
Sem a PIT, a consulta que combina dois satélites junta todas as versões de um com todas as do outro e depois descarta. O programa mede isso em uma situação pequena: mil clientes, 36 versões no primeiro satélite, 12 no segundo, e cem clientes que não têm linha no segundo.

```python rodar
import duckdb

b = duckdb.connect()
b.execute("""
CREATE TABLE hub AS SELECT range AS hk FROM range(1000);
CREATE TABLE sat_a AS SELECT hk, range * 10 AS carga, range AS a
  FROM hub, range(36);
CREATE TABLE sat_b AS SELECT hk, range * 30 AS carga, range AS b
  FROM hub, range(12) WHERE hk < 900;
CREATE TABLE pit AS
SELECT h.hk,
  (SELECT max(carga) FROM sat_a AS s
   WHERE s.hk = h.hk AND carga <= 200) AS a_em,
  (SELECT max(carga) FROM sat_b AS s
   WHERE s.hk = h.hk AND carga <= 200) AS b_em
FROM hub AS h
""")


def contar(texto):
    pedido = "SELECT count(*) FROM " + texto
    return b.execute(pedido).fetchone()[0]


print("pares só pela chave:", contar("sat_a JOIN sat_b USING (hk)"))
print(
    "depois do corte de data:",
    contar("sat_a AS x JOIN sat_b AS y USING (hk) WHERE x.carga <= 200 AND y.carga <= 200"),
)
IGUAIS = """pit AS p
{0} JOIN sat_a AS x ON x.hk = p.hk AND x.carga = p.a_em
{0} JOIN sat_b AS y ON y.hk = p.hk AND y.carga = p.b_em"""
print("pela PIT, JOIN:", contar(IGUAIS.format("")))
print("pela PIT, LEFT JOIN:", contar(IGUAIS.format("LEFT")))
```

Com $v_1$ e $v_2$ versões por cliente, a junção só pela chave produz $v_1 \cdot v_2$ pares para cada um. Aqui são $36 \cdot 12 = 432$ pares para cada um dos 900 clientes presentes nos dois, o que dá 388.800. Filtrar pela data antes ajuda: sobram $21 \cdot 7 = 147$ pares por cliente, ou 132.300. A PIT chega a mil linhas, que é a resposta. Com $m$ satélites, o produto tem $m$ fatores, e a PIT continua com uma linha por cliente e data.

São contagens de linhas, e não tempos. Um banco pode evitar parte desse produto com janelas ([aula:janela]) ou com um operador próprio, assunto da próxima parte. A contagem mostra por que o método inventou a PIT, e não quanto a sua consulta vai ganhar.

As duas últimas linhas da saída contam outra história. Com `JOIN` comum, cem clientes sumiram: os que não têm versão no segundo satélite. Esse é o erro mais comum de quem monta a primeira PIT, e ele não dá mensagem. Há duas saídas: usar `LEFT JOIN`, ou inserir em cada satélite uma linha artificial, bem antiga e com atributos vazios, para que toda chave sempre encontre par. A segunda mantém a junção por igualdade e cobra o cuidado de nunca contar essa linha como dado.

# linhas
## Juntar as partes sem ambiguidade tem solução exata
A parte curta trocou `||` por `concat_ws('|', ...)`. A troca resolve o caso `1` e `12`. Ela não torna a junção injetora. O programa compara três maneiras de juntar: colar com um separador e pular nulos, como faz `concat_ws`; usar uma marca para o nulo, como faz o AutomateDV, que escreve `^^` no lugar dele e `||` entre as partes [@autodvhash]; e escrever antes de cada parte o seu tamanho.

```python rodar
def colar(partes):
    return "|".join(p for p in partes if p is not None)


def marcar(partes):
    return "||".join("^^" if p in (None, "") else p for p in partes)


def medir(partes):
    return "".join("-;" if p is None else f"{len(p)}:{p};" for p in partes)


pares = {
    "nulo muda de lugar": (("A", None, "B"), ("A", "B", None)),
    "separador no código": (("A|", "B"), ("A", "|B")),
    "nulo e vazio": (("A", None), ("A", "")),
    "marca no código": (("A", None), ("A", "^^")),
}
print(f"{'par de chaves':<20} colar  marcar medir")
for nome, (x, y) in pares.items():
    juntas = [f(x) == f(y) for f in (colar, marcar, medir)]
    textos = ["igual " if j else "difere" for j in juntas]
    print(f"{nome:<20}", *textos)
```

A primeira falha em dois casos. A segunda corrige o nulo que muda de lugar, que é o mais frequente na prática, e trata nulo e vazio como iguais de propósito, porque arquivos de texto costumam confundir os dois. Ela ainda erra quando o próprio código contém o separador ou a marca. A terceira não erra em nenhum.

::: teorema Tamanho antes do texto é injetor
Escreva cada parte $p$ como `tamanho:p;` e o nulo como `-;`. Listas diferentes de partes dão textos diferentes.
:::
::: demonstracao
Mostramos que a lista pode ser recuperada do texto, da esquerda para a direita. Se o texto acabou, a lista acabou. Se o próximo caractere é `-`, a parte é nula, e o pedaço tem exatamente dois caracteres. Senão, há um número até o primeiro `:`, e esse número só tem dígitos, de modo que o `:` é achado sem dúvida. O número diz quantos caracteres ler, sejam eles quais forem, até separadores. Depois vem o `;`, e a leitura recomeça. Em nenhum ponto há duas opções. Se duas listas dessem o mesmo texto, a leitura devolveria as duas, e ela devolve uma só.
:::

A ideia não é nova. A norma NIST SP 800-185 define uma função, TupleHash, feita para resumir uma **lista** de textos. O exemplo que ela dá é o defeito da nossa parte curta: a lista (`abc`, `d`) deve dar um código diferente da lista (`ab`, `cd`), embora coladas sejam iguais [@nist800185, p. 12]. A solução da norma também codifica o tamanho de cada parte.

Vale trocar tudo por essa forma? Depende dos códigos. Se todas as partes são números ou siglas com formato verificado na entrada, separador e marca resolvem, e o SQL fica legível. Se alguma parte é texto livre, digitado por alguém de fora, a dúvida deixa de ser teórica. O que não funciona é decidir sem olhar.

## O hashdiff tem uma conta de risco própria
Na chave, uma colisão entre **quaisquer** duas linhas da tabela causa dano, e por isso o número de pares importa. No hashdiff, comparam-se só duas versões seguidas do mesmo cliente. Se elas colidirem, o satélite deixa de gravar uma mudança. Com $m$ comparações feitas na vida do sistema, a chance de perder ao menos uma é no máximo $m \cdot 2^{-b}$, sem o quadrado. Um trilhão de comparações com 128 bits dá menos de $3 \cdot 10^{-27}$. O risco de colisão do hashdiff é, portanto, muito menor que o da chave.

O perigo do hashdiff é outro, e aparece sempre: ele muda quando **a receita** muda, mesmo que o dado não mude.

```python rodar
from hashlib import md5


def resumo(linha, colunas):
    texto = "||".join(str(linha.get(c) or "^^") for c in colunas)
    return md5(texto.encode()).hexdigest()


def versoes_novas(guardadas, chegadas, colunas):
    return sum(resumo(chegadas[k], colunas) != antiga for k, antiga in guardadas.items())


def preparar(colunas):
    clientes = {f"CL{i}": {"plano": "pleno", "cidade": "Natal"} for i in range(1000)}
    return ({k: resumo(v, colunas) for k, v in clientes.items()}, clientes)


antes = ["plano", "cidade"]
guardadas, hoje = preparar(antes)
hoje["CL7"]["plano"] = "básico"

print("dia comum:", versoes_novas(guardadas, hoje, antes))
print("com a coluna canal, ainda vazia:", versoes_novas(guardadas, hoje, antes + ["canal"]))
print("com as colunas em outra ordem:", versoes_novas(guardadas, hoje, antes[::-1]))
```

Em um dia comum, mil clientes e uma mudança geram uma versão nova. Quando a equipe acrescenta uma coluna, ainda vazia, todos os hashdiffs mudam, e o satélite ganha mil versões falsas. Trocar a ordem das colunas causa o mesmo. Uma auditoria que conte mudanças por dia verá um pico que nunca aconteceu.

Há três defesas. Fixe a ordem das colunas, e o AutomateDV faz isso por ordem alfabética [@autodvhash]. Ponha atributo novo em um **satélite novo**, que é a forma de o modelo crescer por acréscimo. E, se for preciso mudar a receita, recalcule o hashdiff da última versão guardada com a receita nova antes da próxima carga, em vez de deixar a carga descobrir a diferença.

O hashdiff é necessário? Não. Comparar as colunas uma a uma, com `IS DISTINCT FROM` para os nulos ([aula:null]), dá a mesma resposta, sem colisão possível. O hashdiff troca isso por uma expressão curta, igual em todos os satélites, e é esse o motivo declarado na documentação [@autodvhash]. É uma escolha de padronização, e não uma exigência lógica.

## O tamanho da chave se paga em cada tabela
Um MD5 ocupa 16 bytes em formato binário e 32 caracteres em hexadecimal. Um inteiro grande ocupa 8 bytes. Parece pouco, até contar quantas vezes a chave se repete.

Considere um link de três hubs com 100 milhões de linhas. Ele guarda a própria chave e a dos três hubs: quatro chaves por linha.

| Formato | Bytes por chave | Quatro chaves, 100 milhões de linhas |
|---|---|---|
| inteiro de 64 bits | 8 | 3,2 GB |
| MD5 binário | 16 | 6,4 GB |
| MD5 em hexadecimal | 32 | 12,8 GB |
| SHA-256 binário | 32 | 12,8 GB |
| SHA-256 em hexadecimal | 64 | 25,6 GB |

São tamanhos antes da compressão, em gigabytes decimais. E a compressão ajuda pouco: códigos de hash parecem sorteados, sem repetição nem ordem para aproveitar. Um inteiro em sequência é o caso oposto. Por isso, em um banco por colunas ([aula:colunar]), a diferença no disco tende a ser maior que a da tabela, e não menor. Esta última frase é inferência da aula: meça nos seus dados.

A conclusão prática é direta: use o tipo binário. Passar de hexadecimal para binário corta a chave pela metade sem perder um bit. Trocar MD5 por SHA-256 a dobra, e pela conta do aniversário só se justifica por exigência de política ou por um adversário, e não por volume.

E a velocidade de junção? Procuramos um estudo revisado por pares que comparasse chave por hash e por sequência no mesmo vault, e **não encontramos nesta busca**. Há testes publicados por fornecedores, que não usamos como evidência. A dissertação de Schiller, voltada a comparar o vault com a estrela, sugere que o tamanho fixo do hash pode acelerar comparações em volumes grandes, mas atribui a afirmação ao livro do método e não a testa [@schiller2016, p. 62].

## Um operador do banco pode substituir a PIT
A consulta que a PIT responde ("a última versão até a data") tem nome em alguns bancos: junção **as of**. O DuckDB tem `ASOF JOIN`, que devolve, para cada linha da esquerda, no máximo uma da direita, a mais próxima no tempo [@duckasof]. A equipe do DuckDB explica o ganho: com `lead()` e uma desigualdade, o otimizador não sabe que os períodos não se sobrepõem; com o operador próprio, ele ordena um lado e para no primeiro par encontrado [@duckasofblog].

```sql rodar
CREATE TABLE cadastro
  (hk VARCHAR, carregado DATE, segmento VARCHAR);
INSERT INTO cadastro VALUES
  ('h2', '2026-03-01', 'básico'), ('h2', '2026-03-15', 'pleno');
CREATE TABLE notas (hk VARCHAR, carregado DATE, nota INTEGER);
INSERT INTO notas VALUES
  ('h2', '2026-09-01', 7), ('h2', '2026-10-02', 9);
CREATE TABLE pedido (hk VARCHAR, dia DATE);
INSERT INTO pedido VALUES
  ('h2', '2026-03-10'), ('h2', '2026-09-30'), ('h2', '2026-10-31');

SELECT p.dia, c.segmento, n.nota
FROM pedido AS p
ASOF LEFT JOIN cadastro AS c
  ON c.hk = p.hk AND p.dia >= c.carregado
ASOF LEFT JOIN notas AS n
  ON n.hk = p.hk AND p.dia >= n.carregado
ORDER BY p.dia;
```

O resultado é o mesmo da PIT da parte curta, sem tabela auxiliar. Quando, então, a PIT ainda se paga?

| Situação | PIT | `ASOF JOIN` |
|---|---|---|
| Muitas consultas na mesma data de fechamento | calcula uma vez | recalcula a cada consulta |
| Datas arbitrárias, escolhidas na hora | não cobre | cobre |
| Banco sem o operador | funciona em qualquer um | indisponível |
| Prova do que foi usado em um relatório | guarda os endereços | só se o satélite não mudou |
| Manutenção | mais uma carga para vigiar | nenhuma |

A quarta linha costuma ser esquecida. A PIT de um fechamento registra **quais versões** entraram no número. É uma pequena prova, útil mesmo quando a velocidade não importa.

## Uma PIT só envelhece mal quando o passado muda
Para uma data $d$ já passada, a linha da PIT é $\max\{t \le d\}$. Se nenhum satélite recebe versões com data de carga menor ou igual a $d$, o máximo não muda, e a PIT daquela data está certa para sempre. É a propriedade de tempo de transação descrita por Snodgrass: uma consulta sobre um estado passado devolve o mesmo resultado em qualquer momento do futuro [@snodgrass2000, p. 249].

O contrário também vale. Se a equipe grava lotes atrasados com a data antiga, a PIT antiga fica errada em silêncio. As duas regras precisam ser decididas juntas: **ou** a data de carga é sempre a do relógio, e as PITs passadas nunca mudam, **ou** lotes atrasados entram com data antiga, e toda PIT a partir dela precisa ser refeita.

Falta o tamanho. Uma PIT diária para um milhão de clientes cria um milhão de linhas por dia: 365 milhões no primeiro ano, e 1,825 bilhão em cinco. Uma política de retenção muda a escala. Guardando 90 dias diários, 24 fins de mês e 10 fins de ano, são 124 datas, ou 124 milhões de linhas, e param de crescer. Quem precisar de uma data fora da lista paga a consulta lenta naquele dia.

## A bridge multiplica linhas, e a conta precisa saber disso
A bridge guarda caminhos já percorridos. Se um caminho passa por duas relações de muitos para muitos, o mesmo cartão aparece várias vezes.

```sql rodar
CREATE TABLE cliente_conta (cliente VARCHAR, conta VARCHAR);
INSERT INTO cliente_conta VALUES
  ('Ana', 'K1'), ('Rui', 'K1'), ('Rui', 'K2');
CREATE TABLE conta_cartao
  (conta VARCHAR, cartao VARCHAR, limite INTEGER);
INSERT INTO conta_cartao VALUES
  ('K1', 'T1', 500), ('K1', 'T2', 300), ('K2', 'T3', 200);

CREATE TABLE ponte AS
SELECT DATE '2026-09-30' AS dia,
       a.cliente, a.conta, b.cartao, b.limite
FROM cliente_conta AS a
JOIN conta_cartao AS b USING (conta);

SELECT cliente, sum(limite) AS limite FROM ponte
GROUP BY cliente ORDER BY cliente;
SELECT sum(limite) AS somando_a_ponte,
       (SELECT sum(limite) FROM conta_cartao) AS limite_real
FROM ponte;
```

Ana e Rui dividem a conta K1. O limite de cada pessoa está certo: 800 para ela e 1.000 para ele. A soma da ponte dá 1.800, e o limite que o banco concedeu é 1.000. Os cartões T1 e T2 foram contados uma vez por titular. É o defeito da aula [aula:joindup], agora dentro de uma tabela pronta, que parece mais confiável do que uma consulta.

A saída é declarar o grão da bridge em uma frase ("uma linha por pessoa, conta e cartão") e guardar nela só medidas que valem nesse grão ([aula:grao]). Se for preciso somar por conta, faça outra bridge ou uma coluna de rateio com regra escrita.

E ela acelera? Há uma medição. Schiller ampliou um vault pequeno com país e região, o que aumentou as junções, e depois criou uma bridge entre região, país e fornecedor. Nas oito consultas afetadas, a soma dos tempos caiu 18%. O ganho por consulta foi de 2% a 36% [@schiller2016, p. 90].

| Consulta | Vault ampliado | Com bridge | Redução |
|---|---|---|---|
| Q3.1 | 84,3 s | 53,7 s | 36% |
| Q4.2 | 174,0 s | 134,5 s | 23% |
| Q4.1 | 141,0 s | 121,3 s | 14% |
| Q3.2 | 55,7 s | 54,7 s | 2% |

As reduções são contas desta aula sobre os tempos publicados. Os limites são grandes: um computador portátil com 4 GB de memória, um só volume de dados, SQL Server de 2014 e uma execução por consulta, sem medida de variação. A PIT não foi testada, porque nenhum hub daquele modelo tinha mais de um satélite [@schiller2016, p. 67]. O autor recomenda usar bridges só quando o problema de desempenho for grave, já que elas ocupam espaço e complicam o modelo [@schiller2016, p. 70].

# quebre
## Um nulo no hub congela a carga para sempre
A consulta da parte curta usa `NOT IN`. Ela tem um defeito que não aparece com os dados do exemplo. Suponha que, no primeiro dia, uma linha chegue sem código.

```sql rodar
CREATE TABLE hub (hk VARCHAR);
CREATE TABLE dia1 (codigo VARCHAR);
INSERT INTO dia1 VALUES ('CL2'), (NULL);
CREATE TABLE dia2 (codigo VARCHAR);
INSERT INTO dia2 VALUES ('CL7'), ('CL8');

INSERT INTO hub SELECT md5(codigo) FROM dia1
WHERE md5(codigo) NOT IN (SELECT hk FROM hub);
INSERT INTO hub SELECT md5(codigo) FROM dia2
WHERE md5(codigo) NOT IN (SELECT hk FROM hub);
SELECT 'NOT IN' AS modo, count(*) AS linhas, count(hk) AS chaves
FROM hub;

DELETE FROM hub;
INSERT INTO hub SELECT md5(d.codigo) FROM dia1 AS d
WHERE d.codigo IS NOT NULL
  AND NOT EXISTS (SELECT 1 FROM hub AS h
                  WHERE h.hk = md5(d.codigo));
INSERT INTO hub SELECT md5(d.codigo) FROM dia2 AS d
WHERE d.codigo IS NOT NULL
  AND NOT EXISTS (SELECT 1 FROM hub AS h
                  WHERE h.hk = md5(d.codigo));
SELECT 'NOT EXISTS' AS modo, count(*) AS linhas,
       count(hk) AS chaves
FROM hub;
```

Com `NOT IN`, o hub termina com 2 linhas e 1 chave: entraram CL2 e um nulo. No segundo dia, CL7 e CL8 não entraram. Nenhum erro, nenhum aviso, e o mesmo acontecerá em todos os dias seguintes.

A causa está na aula [aula:null]. Com o hub vazio, `NOT IN` de uma lista vazia é verdadeiro até para o nulo, e ele entra. A partir daí, comparar qualquer chave nova com uma lista que contém nulo dá "desconhecido", e o `WHERE` descarta a linha. `NOT EXISTS`, com o filtro de nulos antes, resolve. Uma restrição `NOT NULL` na coluna da chave teria mostrado o problema no primeiro dia.

Este é o motivo para testar a segunda carga com **dados novos**, e não só com a repetição. A repetição passaria no teste.

## O hash não conserta uma chave de negócio ruim
O estudo de campo de Giebler e colegas acompanhou o uso do Data Vault em uma grande indústria, cuja área de manufatura tinha mais de 600 sistemas de origem. O primeiro problema sério foi este: o **mesmo código** designava objetos diferentes em sistemas diferentes [@giebler2019, p. 6]. O hash, fiel ao texto, uniu peças que não tinham relação.

A referência do método sugere pôr o sistema de origem dentro da chave ou criar um hub por sistema. Os autores apontam o custo de cada uma: a primeira deixa de integrar as fontes; a segunda multiplica tabelas. A equipe acabou mantendo um hub com um satélite por fonte e exigindo que a consulta informe código **e** sistema [@giebler2019, p. 6-7]. Repare no que isso significa: naquele hub, uma linha não é um objeto. É um código, que pode ser de vários.

| Defeito da chave de negócio | O que o hash faz | O que resolve |
|---|---|---|
| Mesmo código, objetos diferentes | junta os dois | origem na chave, ou hub por domínio de códigos |
| Mesmo objeto, códigos diferentes | separa em dois | link de equivalência entre as duas chaves |
| Código reaproveitado depois de anos | junta o velho e o novo | incluir o período ou a emissão na chave |
| Código corrigido na origem | cria outro objeto | link de equivalência, com data |

Nenhuma dessas soluções é técnica no fundo. Todas pedem que alguém do negócio diga o que identifica o quê. Entre os oito profissionais entrevistados por Vines e Tanasescu, a dificuldade de achar a chave de negócio aparece entre os desafios relatados, e foi levada às áreas de negócio para ser resolvida [@vines2024, p. 3602].

## Hash de documento pessoal se desfaz em segundos
A parte curta avisou que o hash de um CPF não é anônimo. Quanto custa desfazê-lo? Marx e colegas mediram, com uma placa de vídeo comum, 6,021 bilhões de MD5 por segundo e 0,844 bilhão de SHA-256 [@marx2018, p. 59]. Um CPF tem onze dígitos, mas os dois últimos são calculados a partir dos nove primeiros. Restam um bilhão de possibilidades.

```python rodar
from hashlib import md5
from hmac import new as hmac


def procurar(alvo, resumir):
    for n in range(1_000_000):
        codigo = f"{n:06d}"
        if resumir(codigo) == alvo:
            return codigo
    return None


def comum(codigo):
    return md5(codigo.encode()).hexdigest()


def com_segredo(codigo, segredo=b"guardado fora do banco"):
    return hmac(segredo, codigo.encode(), "sha256").hexdigest()


print("md5 da matrícula:", procurar(comum("480217"), comum))
print("hmac, sem o segredo:", procurar(com_segredo("480217"), comum))
print("cpfs por segundo na placa do estudo:", 6_021_000_000)
print("segundos para todos os cpfs:", round(10**9 / 6.021e9, 2))
```

Um bilhão dividido por 6,021 bilhões por segundo dá 0,17 segundo para todos os CPFs possíveis. Com SHA-256, 1,2 segundo. O tamanho do código não protege, porque o ataque não quebra a função: ele percorre as **entradas**, que são poucas. No estudo, um milhão de telefones alemães foi recuperado por completo em menos de três horas, com qualquer das duas funções [@marx2018, p. 62].

O programa usa uma matrícula de seis dígitos para caber em um segundo. Com o hash comum, a busca acha o número. Com **HMAC**, que mistura um segredo ao cálculo, quem não tem o segredo não acha nada. O Comitê Europeu para a Proteção de Dados descreve o mesmo princípio: o segredo precisa ter imprevisibilidade suficiente para resistir à tentativa por força bruta [@edpb2025, p. 21]. O texto citado é a versão de consulta pública, de janeiro de 2025.

Na lei brasileira, a distinção tem efeito. O dado anonimizado sai do alcance da LGPD só enquanto o processo não puder ser revertido com esforços razoáveis (art. 12), e a pseudonimização supõe que a informação adicional fique guardada à parte, em ambiente controlado (art. 13, § 4º) [@lgpd]. Um MD5 de CPF sem segredo não atende à primeira definição, e é difícil sustentar a segunda, já que a "informação adicional" é a lista de todos os CPFs, que qualquer um gera. Esta leitura é da aula; o seu jurídico decide.

O segredo cobra um preço no vault. Ele precisa ser **o mesmo** em todas as cargas, para sempre, senão as chaves deixam de coincidir. A documentação do AutomateDV aconselha guardá-lo fora do banco [@autodvhash]. Perdê-lo equivale a perder a capacidade de carregar. Trocá-lo equivale a recalcular tudo.

## Trocar de função é uma migração
Uma equipe resolve passar de MD5 para SHA-256. Todas as chaves mudam: as dos hubs, as que os links repetem, as de cada satélite, PIT e bridge. A documentação do AutomateDV avisa que a troca pede recarga completa, e só a recomenda a quem ainda tem os dados de origem [@autodvhash].

Há um caminho intermediário, desde que o hub guarde o código original. Ele permite calcular a chave nova ao lado da antiga e trocar as demais tabelas por junção, uma por vez. É mais um motivo para nunca apagar a chave de negócio do hub.

## Na troca da chave, some a regra que só uma pessoa conhecia
Existe outra migração com o mesmo desenho: sair da sequência da primeira versão do método e passar para o hash. Ela mexe também com quem cuidou das cargas até aqui. A cena é composta e fictícia, e os números são inventados.

Um terminal de contêineres carrega o vault por sequência há nove anos. Dalva montou essas cargas e atende quando elas param. São três etapas em fila: hubs em 1h20, links em 1h50 e satélites em 2h. A fila leva 5h10, e a operação do porto precisa dos dados às 6h. Caíque chegou em março e propõe o hash. Sem consultar o hub, as três etapas correm juntas, e a noite cai para cerca de 2h.

Na reunião, Dalva diz: "isso vai dar errado". Ruth, a gerente, pergunta por quê. Dalva responde que conhece aquelas cargas. Caíque anota "resistência".

Os dois estão certos, cada um em uma parte. A conta de Caíque é boa. E Dalva sabe de algo que não disse, porque para ela é óbvio demais: antes de procurar o número no hub, a carga dela consulta uma lista de 312 pares de códigos que são **o mesmo contêiner**. Com o hash, cada sistema calcula a chave sozinho, e a lista fica sem lugar. Na primeira noite, 312 contêineres virariam 624.

Também há o que ninguém pôs na mesa. Caíque foi contratado para encurtar a noite e tem três meses para mostrar serviço. Dalva levou anos para dominar aquilo, e a proposta parece dizer que não valeu nada. Ela também está cansada de ser a única que o telefone acorda. Ruth prometeu uma data.

### O que se sabe sobre quem domina um método
Bilalić, McLeod e Gobet deram a enxadristas uma posição com duas saídas: uma muito conhecida e outra mais curta, menos familiar. A tarefa era achar a mais curta. Os seis grandes mestres acharam. Entre os 11 mestres, dois. Entre os 11 candidatos a mestre, nenhum. Quando a saída conhecida foi retirada do tabuleiro, todos eles acharam a curta [@bilalic2008, p. 16 a 18 do manuscrito].

Dois detalhes corrigem a leitura apressada. Quem não achou procurou por tanto tempo quanto quem achou, e os autores concluem que a causa **não é falta de vontade** [@bilalic2008, p. 18, 32 do manuscrito]. E quem sabia mais ficou menos preso, e não mais. "Especialista resiste ao novo" sai mal desse estudo. Ele tem limites claros: é xadrez, em segundos, sem emprego em jogo. Levar isso a uma equipe de dados é inferência desta aula.

Daí sai uma pergunta melhor do que "por que você é contra?". Tire do tabuleiro a solução conhecida: "se a busca no hub deixasse de existir amanhã, o que ela faz hoje que ficaria sem ninguém fazendo?". Dalva responde em um minuto: a lista. A mesma pergunta serve para Caíque, que também tem a sua saída conhecida, o hash.

### Três caminhos, e o preço de cada um
| Caminho | Ganha | Perde |
|---|---|---|
| Trocar tudo em um fim de semana | a data de Ruth | os 312 pares, e a confiança de quem achar o erro |
| Deixar como está | nenhuma surpresa | a noite continua no limite, e o segredo continua em uma pessoa |
| Rodar as duas cargas por seis semanas e comparar todo dia | as diferenças aparecem antes da troca | seis semanas de máquina em dobro, e a data |

Eles escolhem o terceiro, e a lista de Dalva vira parte do desenho. Em 222 pares, alguém digitou a letra O no lugar do zero. Isso se resolve ao padronizar, só nos sete últimos caracteres, porque o começo do código é feito de letras. Nos outros 90, o contêiner foi recadastrado com outro código. Nenhuma função descobre isso: eles viram link de equivalência, com data.

O preço maior é de Dalva, e convém dizê-lo a ela com clareza. Escrever a regra tira dela a exclusividade. O que ela recebe em troca precisa estar no mesmo papel: a autoria da regra, o plantão dividido por três e tempo pago para aprender o método novo. Se a troca for só "obrigada pela colaboração", o silêncio dela na próxima reunião terá sido ensinado.

::: exercicio Escreva antes da reunião
Você vai propor a troca de um processo que uma colega mantém há anos. Escreva a mensagem que manda a ela **antes** de apresentar a ideia ao grupo, em até seis frases.
:::
::: solucao
Uma versão: "Oi, Dalva. Quero propor que a carga use chave por hash, porque a noite está terminando às 5h40 e o porto abre às 6h. Antes de levar ao grupo, preciso saber o que a sua carga resolve e eu não estou vendo. Se a busca no hub deixasse de existir, o que ficaria sem ninguém fazendo? Posso sentar com você na quinta, e o que sair dali entra no desenho com o seu nome. Se aparecer um motivo para não trocar, eu levo o motivo à Ruth."

**Correção, de 0 a 5.** Diz o problema com um número, sem culpar o processo atual (1). Faz uma pergunta que só ela pode responder (2). Diz o que acontece com a resposta, inclusive se ela derrubar a ideia (1). Não elogia por estratégia nem esconde que a proposta já existe (1). Se a troca já foi decidida acima de você, "levo o motivo" precisa ser verdade; senão, diga o que ainda está aberto.
:::

**Um degrau acima.** Uma principal lê "vai dar errado" como um requisito sem redação, e pergunta até ele virar uma linha testável. Uma diretora vê outra coisa: por nove anos, a empresa aceitou que 312 decisões de negócio morassem na cabeça de uma pessoa. A proposta de Caíque só tornou isso visível.

## Quando alguém quer que haja colisão
A conta do aniversário supõe acaso. Para MD5, há métodos que constroem colisões de propósito: a RFC 6151 cita um ataque de cerca de um minuto em um computador portátil da época e conclui que a função não serve onde resistência a colisão é exigida [@rfc6151]. A tese de Stevens desenvolve a versão mais forte, em que os dois textos começam como o atacante quiser [@stevens2012, p. 43-50]. Ela cita até o caso dos sistemas que usam o hash do conteúdo como endereço, parente próximo da chave de um vault [@stevens2012, p. 47].

Isso importa para um vault? Só se alguém de fora puder escolher uma chave de negócio longa e livre, e se lucrar com a fusão de duas entidades. Os blocos que esses ataques precisam inserir são dados binários de aparência aleatória, que não passam por um código de nove dígitos validado. Já um campo de texto aberto, usado como chave em um processo antifraude, merece SHA-256. A mesma RFC aceita o MD5 para detectar erros sem intenção [@rfc6151], e é esse o uso comum no vault.

# agora
## Exercícios do básico ao de qualificação
::: exercicio Qual das três peças falhou?
Para cada caso, diga se o defeito está em padronizar, juntar ou resumir. (a) `CL2` e `cl2` viraram dois clientes. (b) O contrato `1` do cliente `12` e o contrato `11` do cliente `2` têm a mesma chave. (c) A equipe guardou só os 8 primeiros caracteres do MD5 e, com 100 mil clientes, achou duas chaves iguais.
:::
::: solucao
(a) Padronizar: faltou `upper`. (b) Juntar: a colagem sem separador deu `112` nos dois. (c) Resumir: 8 caracteres hexadecimais são 32 bits, e a tabela da parte "Preveja" dá 69% de chance de alguma colisão com 100 mil chaves.
:::

::: exercicio A conta da sua tabela
Um hub terá 200 milhões de chaves. Calcule o limite da chance de colisão com o MD5 inteiro e com 64 bits. Você aceitaria a versão de 64 bits?
:::
::: solucao
O limite é $n^2 / 2^{b+1}$, com $n^2 = 4 \cdot 10^{16}$. Com 128 bits: $4 \cdot 10^{16} / 6{,}8 \cdot 10^{38}$, cerca de $6 \cdot 10^{-23}$. Com 64 bits: $4 \cdot 10^{16} / 3{,}7 \cdot 10^{19}$, cerca de $0{,}001$, ou uma chance em mil. Uma em mil, para fundir dois clientes sem aviso, em uma tabela que ainda vai crescer, é muito. Se a chave de 64 bits for obrigatória, a carga precisa verificar: toda vez que uma chave já existe no hub, compare o código original, e pare se for diferente. Com a verificação, a colisão deixa de ser silenciosa.
:::

::: exercicio Uma PIT que não perde cliente
O cliente `h1` não tem nota, e em 10 de março o cliente `h2` ainda não tinha plano. Monte uma PIT para 10 de março e 30 de setembro que permita usar `JOIN` comum e devolva quatro linhas.
:::
::: solucao
Insira em cada satélite uma linha artificial, com data muito antiga e atributos nulos, para cada chave do hub. Assim todo `max` acha alguma coisa.

```sql rodar
CREATE TABLE hub (hk VARCHAR);
INSERT INTO hub VALUES ('h1'), ('h2');
CREATE TABLE sat_plano (hk VARCHAR, carga DATE, plano VARCHAR);
INSERT INTO sat_plano VALUES
  ('h1', '2026-03-01', 'básico'), ('h2', '2026-03-15', 'pleno');
CREATE TABLE sat_nota (hk VARCHAR, carga DATE, nota INTEGER);
INSERT INTO sat_nota VALUES ('h2', '2026-09-01', 7);

INSERT INTO sat_plano SELECT hk, DATE '1900-01-01', NULL FROM hub;
INSERT INTO sat_nota SELECT hk, DATE '1900-01-01', NULL FROM hub;

CREATE TABLE pit AS
SELECT h.hk, d.dia,
  (SELECT max(carga) FROM sat_plano AS s
   WHERE s.hk = h.hk AND s.carga <= d.dia) AS plano_em,
  (SELECT max(carga) FROM sat_nota AS s
   WHERE s.hk = h.hk AND s.carga <= d.dia) AS nota_em
FROM hub AS h
CROSS JOIN (VALUES (DATE '2026-03-10'), (DATE '2026-09-30')) AS d(dia);

SELECT p.dia, p.hk, x.plano, y.nota
FROM pit AS p
JOIN sat_plano AS x ON x.hk = p.hk AND x.carga = p.plano_em
JOIN sat_nota AS y ON y.hk = p.hk AND y.carga = p.nota_em
ORDER BY p.dia, p.hk;
```

São quatro linhas, com nulo onde não havia informação. A linha de 1900 é uma convenção: documente-a e exclua-a de qualquer contagem de versões.
:::

::: exercicio Quanto ocupa a PIT
Um hub tem 4 milhões de clientes e três satélites. A PIT guarda a chave em 16 bytes e as datas em 4 bytes cada, uma do retrato e uma por satélite. Com a retenção de 124 datas da parte "Linha a linha", quantas linhas e quantos gigabytes ela tem, sem compressão?
:::
::: solucao
São $4 \cdot 10^6 \cdot 124 = 496$ milhões de linhas. Cada uma tem $16 + 4 + 3 \cdot 4 = 32$ bytes. O total é 15,9 GB. Sem retenção, cinco anos diários dariam 7,3 bilhões de linhas e 234 GB, quinze vezes mais, para datas que quase ninguém consulta.
:::

::: exercicio Comparar com todas as versões
Um colega propõe inserir no satélite só quando o hashdiff não aparece em **nenhuma** versão do cliente. Ele diz que assim a repetição de lote antigo deixa de criar versão falsa. Ele tem razão? O que se perde?
:::
::: solucao
Ele tem razão sobre a repetição: o valor do lote antigo já está guardado, e nada entra. Mas a sequência básico, pleno, básico também é uma mudança real. Pela regra dele, a volta ao básico nunca é gravada, e o satélite responde "pleno" para sempre. A regra troca um erro que depende de uma repetição por outro que acontece toda vez que um atributo volta ao valor antigo, o que é comum em situação de contrato, endereço e preço.
:::

::: exercicio O lote que chegou atrasado
O lote de 2 de março nunca foi lido e aparece no dia 5, depois dos lotes de 3 e 4. O satélite tem data de carga e data de efeito. Que linha você insere? O que respondem as perguntas "o que sabíamos em 3 de março?" e "o que valia em 2 de março?" E as PITs de 3 e 4 de março?
:::
::: solucao
Insira uma linha com data de carga 5 de março e data de efeito 2 de março. Para "o que sabíamos em 3 de março", filtre a data de carga até 3: a linha nova não aparece, e está certo, porque naquele dia ninguém sabia. Para "o que valia em 2 de março, segundo o que se sabe hoje", ordene pela data de efeito: a linha aparece. As PITs de 3 e 4 de março, feitas pela data de carga, continuam corretas e não devem ser refeitas. Se houver uma PIT por data de efeito, essa sim precisa ser refeita a partir de 2 de março.
:::

::: exercicio Uma carga de satélite que não depende da ordem
Prove que a regra "insira se o valor difere da última versão guardada" não pode dar sempre o mesmo resultado em qualquer ordem de entrega. Depois proponha uma forma de guardar os dados em que a ordem e a repetição não importem, prove que funciona e diga o que ela custa.
:::
::: solucao
**Não pode.** Tome os lotes $(1, A)$ e $(2, B)$, com $A \ne B$. Na ordem 1, 2, o satélite termina com $A$ e depois $B$. Na ordem 2, 1, termina com $B$ e depois $A$: a última linha guardada é outra. Dois resultados para o mesmo conjunto de lotes.

**Uma forma que funciona.** Guarde cada **observação**, isto é, o trio (chave, data do lote, valor), em um conjunto, sem comparar com nada. A carga é uma união e, pelo teorema do hub, não depende de ordem nem de repetição. As versões passam a ser uma consulta: ordene as observações pela data e fique com as que diferem da anterior. Como a consulta é uma função do conjunto, e o conjunto é o mesmo, o resultado é o mesmo.

```python rodar
from itertools import permutations


def pela_ultima(lotes):
    satelite = []
    for dia, valor in lotes:
        if not satelite or satelite[-1][1] != valor:
            satelite.append((dia, valor))
    return tuple(satelite)


def por_observacoes(lotes):
    vistas = set(lotes)
    versoes, anterior = [], None
    for dia, valor in sorted(vistas):
        if valor != anterior:
            versoes.append((dia, valor))
        anterior = valor
    return tuple(versoes)


lotes = [(1, "básico"), (2, "pleno"), (3, "pleno"), (4, "básico")]
entregas = [p + (p[0],) for p in permutations(lotes)]
print("entregas testadas:", len(entregas))
print("resultados pela última:", len({pela_ultima(e) for e in entregas}))
print("resultados por observações:", len({por_observacoes(e) for e in entregas}))
print(por_observacoes(entregas[0]))
```

As 24 ordens dos quatro lotes, cada uma com o primeiro repetido no fim, dão 24 satélites diferentes pela regra da última e um só pelas observações.

**O custo.** O conjunto guarda uma linha por chave e por lote, mesmo sem mudança. Com um milhão de clientes e um lote por dia, são 365 milhões de linhas por ano, contra talvez poucos milhões de versões. É o preço de tornar o reprocesso trivial. Um meio-termo usado na prática é guardar os arquivos recebidos sem alteração e refazer o satélite a partir deles quando houver dúvida, o que é a mesma ideia com as observações em outro lugar. Note uma hipótese: há um só valor por chave e data. Com dois valores no mesmo lote, a ordenação precisa de um desempate declarado.
:::

## Um experimento que falta, e cabe em um mês
A pergunta: **em um banco por colunas, quanto custa a chave por hash em relação à sequência, na carga e na consulta?** Não encontramos estudo revisado que a responda, e a dissertação de Schiller deixou como trabalho futuro repetir as medições em volumes maiores e testar a PIT [@schiller2016, p. 73].

1. Gere os dados do TPC-H em três escalas, por exemplo 1, 10 e 30, com semente fixa.
2. Monte o mesmo vault com quatro chaves: sequência de 64 bits, MD5 binário, MD5 hexadecimal e SHA-256 binário.
3. Meça bytes por tabela depois da compressão, tempo de carga do hub, do link e do satélite, e tempo de cinco consultas com e sem PIT.
4. Repita cada medida pelo menos dez vezes, em ordem sorteada, com o cache limpo, e publique todos os tempos, e não só a média.
5. Escreva antes de medir o que você espera e que diferença consideraria importante.

Ameaças à validade: um só banco não representa os outros; dados sintéticos têm chaves limpas demais; carga em paralelo, que é a vantagem alegada do hash, só aparece com várias tarefas ao mesmo tempo. O resultado interessante não é "qual é mais rápido", e sim a partir de que volume e de que número de junções a diferença passa a importar.

# lembrar
## O que é prova, o que é medida e o que é escolha
| Afirmação | Que tipo de apoio tem |
|---|---|
| As chaves do hub não dependem da ordem dos lotes | prova, para uma carga por vez |
| Repetir um lote já lido, com a data do lote, não altera o satélite | prova, se a primeira leitura foi em ordem |
| Tamanho antes do texto não confunde listas | prova |
| Colisão ao acaso em 128 bits é desprezível | conta, sob a hipótese de códigos uniformes |
| Hash de CPF sem segredo se desfaz em segundos | medida de velocidade em um estudo, mais uma conta desta aula |
| Bridge reduziu tempos entre 2% e 36% | uma dissertação, um computador, uma execução |
| Hash é melhor que sequência | opinião fundamentada: sem estudo revisado que tenhamos encontrado |

A revisão de literatura de Gribova ajuda a calibrar. Ela reuniu 14 artigos e não encontrou contradições entre eles na avaliação do modelo [@gribova2022, p. 11]. Isso pode ser lido como consenso. Pode ser lido também como sinal de que poucos tentaram refutar: a própria autora anota que o modelo nasceu na indústria e que há poucos artigos e poucas perspectivas [@gribova2022, p. 12].

## Perguntas em aberto e como atacá-las
::: aberto Quanto custa levar o vault até a estrela
Gribova aponta que faltam estudos sobre a entrega dos dados à camada de apresentação e sobre o efeito dessa entrega no desempenho do conjunto [@gribova2022, p. 12]. **Método:** medir, em um projeto real, o tempo e a quantidade de código entre o satélite e a dimensão, com PIT, com `ASOF JOIN` e com janelas. **Dado:** registros de execução de três meses. **Ameaça:** a equipe que domina uma técnica a executa melhor. **O que mudaria a conclusão:** se o operador do banco igualar a PIT nas consultas repetidas, a PIT vira só registro de fechamento.
:::

::: aberto Descobrir a chave de negócio nos dados
Escolher a chave ainda depende de conversa. Dá para sugerir candidatas a partir dos dados? **Método:** procurar combinações de colunas sem repetição e comparar com a escolha de especialistas. **Dado:** cadastros de fontes com chave conhecida. **Ameaça:** uma coluna sem repetição hoje pode repetir amanhã, e uma amostra não prova unicidade. **O que mudaria a conclusão:** uma taxa baixa de falsas candidatas em fontes que o método nunca viu.
:::

::: aberto Apagar uma pessoa de um modelo que só insere
O vault promete nunca apagar, e a lei dá à pessoa o direito de pedir a eliminação em certos casos [@lgpd]. Separar os dados pessoais em um satélite próprio reduz o problema. Sobram a chave no hub, que é um hash do documento, e as cópias em PIT, bridge e backup. **Método:** listar todos os lugares em que uma pessoa aparece, apagar, e tentar reconstruí-la. **O que mudaria a conclusão:** mostrar que, sem o segredo e sem o satélite, as chaves restantes não voltam à pessoa. A aula [aula:anonimo] trata do teste.
:::

## Como continuar
Comece por duas leituras curtas: a página de hash do AutomateDV [@autodvhash], para ver uma receita completa em uso, e o capítulo 2 de Snodgrass [@snodgrass2000], para separar os dois tempos. Depois leia Giebler e colegas por inteiro [@giebler2019]: são cerca de quinze páginas de problemas que só aparecem em campo. Para saber se tudo isso vale o trabalho no seu caso, siga para [aula:quandovault].
