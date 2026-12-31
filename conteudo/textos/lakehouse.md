# ideia
## O nome junta duas casas, e os autores discordam sobre as paredes
A palavra une *lake*, o lago de arquivos, e *warehouse*, o armazém de dados. Saber de onde ela veio não diz o que precisa haver dentro. Três definições mostram o tamanho da discordância.

| Quem define | O que exige | O que deixa em aberto |
|---|---|---|
| Armbrust e colegas [@armbrust2021, p. 3] | armazenamento barato, acessível diretamente, mais as funções de um banco analítico: transação, versão, auditoria, índice, otimização | quais dessas funções são obrigatórias |
| Schneider e colegas [@schneider2023, p. 49] | **uma** plataforma, com o mesmo tipo de armazenamento e o mesmo formato, para relatório, aprendizado de máquina e fluxo | desempenho e custo, de propósito |
| Autores que Schneider e colegas reúnem [@schneider2023, p. 47] | para uns, lago e armazém ligados por uma camada comum; para outros, armazéns de nuvem que leem arquivos já são lakehouses | quase tudo |

Schneider e colegas criticam a primeira por ser larga demais: conforme a leitura, até um banco comum que lê arquivos externos caberia nela [@schneider2023, p. 48]. Pela definição deles, o arranjo mais usado, um lago que alimenta um armazém, **não** é um lakehouse. Já o artigo de Armbrust foi escrito por gente da empresa que vende o conceito, e diz que o armazém como o conhecemos vai minguar [@armbrust2021, p. 1]. É uma tese, defendida com bons argumentos e com interesse declarado na assinatura.

Discutir o rótulo rende pouco em uma decisão. Esta aula troca o nome por três perguntas.

::: definicao Três promessas dentro de "uma cópia"
1. **Um lugar.** Todos os programas leem os mesmos arquivos?
2. **Um momento.** Quem lê várias tabelas recebe todas no mesmo instante?
3. **Um sentido.** A mesma pergunta, feita por dois programas, tem a mesma resposta?
:::

A primeira passada cuidou da primeira promessa e avisou, no desafio, que a terceira podia falhar. O lakehouse entrega um lugar. O momento e o sentido precisam ser construídos. Quase toda decepção com o conceito vem de comprar a primeira e supor as outras.

```svg alt="Três desenhos: armazém que serve relatórios; lago que alimenta um armazém e modelos; tabelas abertas que servem relatórios e modelos" legenda="Conte quantas caixas guardam o mesmo dado. No desenho do meio, relatórios e modelos leem lugares diferentes. No de baixo, leem o mesmo."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="12" y="24" fill="#a9b7c6" font-size="15" text-anchor="start">1. Uma máquina cara</text><text x="12" y="102" fill="#a9b7c6" font-size="15" text-anchor="start">2. Dois andares</text><text x="12" y="196" fill="#a9b7c6" font-size="15" text-anchor="start">3. Um andar, dois usos</text><rect x="12" y="32" width="104" height="32" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="64.0" y="53" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">armazém</text><path d="M116 48L284 48" stroke="#a9b7c6" stroke-width="2"/><circle class="pulso" r="4" fill="#facc15"><animateMotion dur="2.0s" repeatCount="indefinite" path="M116 48L284 48"/></circle><rect x="284" y="32" width="104" height="32" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="336.0" y="53" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">relatórios</text><rect x="12" y="110" width="104" height="32" rx="5" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="64.0" y="131" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">lago</text><path d="M116 126L148 126" stroke="#a9b7c6" stroke-width="2"/><circle class="pulso" r="4" fill="#facc15"><animateMotion dur="2.0s" repeatCount="indefinite" path="M116 126L148 126"/></circle><rect x="148" y="110" width="104" height="32" rx="5" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200.0" y="131" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">armazém</text><path d="M252 126L284 126" stroke="#a9b7c6" stroke-width="2"/><circle class="pulso" r="4" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M252 126L284 126"/></circle><rect x="284" y="110" width="104" height="32" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="336.0" y="131" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">relatórios</text><path d="M64 142L284 162" stroke="#a9b7c6" stroke-width="2"/><circle class="pulso" r="4" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M64 142L284 162"/></circle><rect x="284" y="146" width="104" height="32" rx="5" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="336.0" y="167" fill="#f472b6" font-size="15" text-anchor="middle" font-weight="700">modelos</text><rect x="12" y="204" width="180" height="40" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="102" y="229" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">tabelas abertas</text><path d="M192 216L284 212" stroke="#a9b7c6" stroke-width="2"/><circle class="pulso" r="4" fill="#facc15"><animateMotion dur="2.0s" repeatCount="indefinite" path="M192 216L284 212"/></circle><rect x="284" y="196" width="104" height="32" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="336.0" y="217" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">relatórios</text><path d="M192 232L284 248" stroke="#a9b7c6" stroke-width="2"/><circle class="pulso" r="4" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M192 232L284 248"/></circle><rect x="284" y="234" width="104" height="32" rx="5" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="336.0" y="255" fill="#f472b6" font-size="15" text-anchor="middle" font-weight="700">modelos</text></svg>
```

## Uma ideia que passou por três gerações
Armbrust e colegas contam a história em etapas. Primeiro, os dados saíam dos sistemas de operação direto para o armazém, que juntava disco e processamento em uma máquina cara. Depois veio o lago: arquivos em formato aberto, baratos, com imagem e som, e sem gerência. Uma parte pequena era copiada para um armazém, e o desenho de dois andares virou o mais comum [@armbrust2021, p. 1-2]. A terceira etapa seria tirar o segundo andar.

O argumento contra os dois andares tem quatro queixas: manter os dois iguais custa trabalho, o armazém fica velho, os programas de aprendizado leem mal de um armazém e paga-se o disco duas vezes [@armbrust2021, p. 1-2]. Repare que três das quatro são sobre a **cópia**, e uma, sobre o formato.

O outro lado da história também está escrito. Youssef Gahi leu 64 fontes sobre lagos de dados e juntou quase quinhentas anotações de quinze anos de projetos, em grande parte no Marrocos e na África Ocidental. Concluiu que as causas de fracasso são muito mais de organização do que de técnica, e que a tecnologia nova avançou enquanto o resto quase não se moveu [@gahi2026, p. 1]. É um texto preliminar, de um autor só, que usa a própria experiência como fonte. Serve de aviso: **trocar o lugar dos arquivos não nomeia dono, não define palavra e não ensina ninguém.**

## O que fica com as aulas vizinhas
- Como um log dá transação a uma tabela: [aula:tabelaaberta]. Por quanto tempo a versão antiga dura: [aula:viagem].
- Se vale separar a análise da operação, e por qual caminho: [aula:oltp] e [aula:htap].
- A conta em dinheiro de um lakehouse: [aula:numlake]. A governança com muitas áreas: [aula:sdlake].
- Quem define cada métrica: [aula:semantica]. As camadas de limpeza: [aula:medallion].

# imagine
## O museu ganhou uma peça e perdeu três folgas
A analogia acerta no principal: a restauração feita na peça aparece para todos, e a etiqueta vem junto. Ela esconde três coisas.

**Cada visitante traz os próprios óculos.** A peça é uma, e a exposição e a pesquisa a olham com luzes diferentes. Dois motores que leem o mesmo arquivo também têm regras próprias. A próxima parte mostra o que isso faz com um número.

**A peça só fica em uma posição.** Com duas, a réplica podia ser cortada ao meio para mostrar o interior. Com uma, a pesquisa quer vê-la de lado, e a exposição, de frente. Em uma tabela, a posição é a ordem dos arquivos, e [aula:particao] prova que duas perguntas independentes não ficam baratas juntas.

**A réplica tinha um guarda.** Quem cuidava da sala decidia o que mostrar, quando, e com que explicação. Juntar os acervos aposenta esse papel. O museu costuma anunciar a economia de espaço e se esquecer de falar com o guarda.

# preveja
## A mesma tabela responde de dois jeitos
Dois programas leem **a mesma tabela Delta**, na mesma versão. Um é o DuckDB. O outro é o DataFusion, que vem dentro do pacote `deltalake`. A tabela tem três vendas, e uma está sem valor. O texto da pergunta é idêntico. Aposte: quantas das quatro respostas coincidem?

```python rodar
import duckdb
import pyarrow as pa
from deltalake import DeltaTable, QueryBuilder, write_deltalake

dados = pa.table({"id": [1, 2, 3], "valor": [10, 5, None]})
write_deltalake("lago/vendas", dados)
tabela = DeltaTable("lago/vendas")
vendas = tabela.to_pyarrow_table(engine="datafusion")
outro = QueryBuilder().register("vendas", tabela)

perguntas = {
    "metade de 7": "SELECT 7 / 2 AS r",
    "2.5 como inteiro": "SELECT CAST(2.5 AS INT) AS r",
    "a maior venda": "SELECT id AS r FROM vendas ORDER BY valor DESC LIMIT 1",
    "valor médio": "SELECT avg(valor) AS r FROM vendas",
}
print("pergunta            DuckDB  DataFusion")
for nome, sql in perguntas.items():
    a = duckdb.sql(sql).fetchall()[0][0]
    b = pa.table(outro.execute(sql).read_all())["r"][0].as_py()
    print(f"{nome:<18}{str(a):>8}{str(b):>12}")
```

Uma. Nenhum dos dois errou. Metade de 7 é 3,5 para quem divide inteiros com casas decimais, e 3 para quem não as cria. O número 2,5 vira 3 ou 2, conforme se arredonde ou se corte. E a "maior venda" muda de dona, porque em ordem decrescente um põe o valor ausente no fim, e o outro, no começo.

O terceiro caso é o que machuca. Ele não parece um detalhe de arredondamento. É um nome no topo de uma lista.

Armbrust e colegas apontam as diferenças sutis entre motores como defeito do desenho de dois andares [@armbrust2021, p. 1]. O argumento vale também **dentro** do lakehouse. Abrir a tabela a vários motores é a sua grande vantagem, e é o que traz de volta a diferença de regras. A primeira promessa, um lugar, está cumprida. A terceira, um sentido, não.

O conserto cabe em poucas regras: escreva `CAST` e `NULLS LAST` por extenso, faça a conta oficial em um motor só e publique o **resultado** como tabela. Onde mora a definição é assunto de [aula:semantica]. E ponha estas quatro perguntas em um teste, para rodar em cada motor que alguém quiser ligar.

## Com que frequência a cópia de ontem está certa?
A primeira passada mostrou uma cópia que parou no tempo. Quem defende a cópia responde: "quase sempre dá no mesmo". Quase sempre quanto?

::: teorema Chance de a cópia estar em dia
A origem muda ao acaso, $\lambda$ vezes por dia em média. A cópia é refeita a cada $T$ dias, em um instante. Quem olha a cópia em um momento qualquer a encontra igual à origem com probabilidade
$$ \frac{1 - e^{-\lambda T}}{\lambda T} $$
:::
::: demonstracao
A idade $a$ da cópia, em um momento qualquer, é uniforme entre 0 e $T$. Ela está em dia se nada mudou durante essa idade, o que tem probabilidade $e^{-\lambda a}$. A média é $\frac{1}{T}\int_0^T e^{-\lambda a}\,da$, que dá o resultado.
:::

```python rodar
import math
import random


def concorda(mudancas_dia, espera_dias):
    x = mudancas_dia * espera_dias
    return (1 - math.exp(-x)) / x


def simular(mudancas_dia, espera_dias, sorte, vezes=20_000):
    iguais = 0
    for _ in range(vezes):
        idade = sorte.random() * espera_dias
        iguais += sorte.expovariate(mudancas_dia) > idade
    return iguais / vezes


print("mudanças/dia  carga     cópia em dia  simulado")
for mudancas, espera, nome in (
    (0.1, 1, "diária"),
    (1, 1, "diária"),
    (10, 1, "diária"),
    (10, 1 / 24, "por hora"),
):
    s = simular(mudancas, espera, random.Random(5))
    print(f"{mudancas:>12}  {nome:<9}{concorda(mudancas, espera):>13.0%}{s:>10.0%}")
```

Se a tabela muda uma vez a cada dez dias, a carga diária serve quase sempre. Se muda uma vez por dia, mais de um terço das leituras encontra algo velho. Com dez mudanças por dia, nove em cada dez leituras.

Duas leituras práticas. Um relatório que junta dez tabelas soma os $\lambda$ de todas, e fica velho dez vezes mais depressa do que cada uma sugere. E a fórmula conta **qualquer** mudança: um centavo e um milhão valem igual. Antes de condenar a cópia, pergunte quantas mudanças alterariam a decisão de alguém.

# rodar
## A segunda cópia ainda se paga quando o motor aberto é mais lento e muito usado
"Uma cópia só" parece sempre mais barato. A conta tem dois lados. A cópia custa disco e carga. A cópia única custa cuidado com os arquivos e, talvez, consultas mais caras, se o motor sobre arquivos abertos gastar mais do que um armazém ajustado para o próprio formato.

::: teorema O fator que empata
Seja $Q$ o gasto mensal com consultas no armazém, $D$ o disco da cópia, $L$ o custo de carregá-la e $C$ o cuidado com os arquivos abertos. No formato aberto, as mesmas consultas custam $f$ vezes mais. A cópia única sai mais barata se, e somente se,
$$ f < f^* = 1 + \frac{D + L - C}{Q} $$
:::
::: demonstracao
Com a cópia, paga-se $Q + D + L$. Com a única, $fQ + C$. A segunda é menor quando $fQ < Q + D + L - C$. Divida por $Q$, que é positivo.
:::

Os valores são inventados, em milhares de reais por mês.

```python rodar
DISCO, CARGA, CUIDADO = 2, 9, 4


def empate(consultas):
    return 1 + (DISCO + CARGA - CUIDADO) / consultas


print("consultas  empate  fator  com cópia  uma só")
for consultas in (5, 20, 60):
    for fator in (1.1, 1.7):
        copia = consultas + DISCO + CARGA
        unica = consultas * fator + CUIDADO
        print(f"{consultas:>9}{empate(consultas):>8.2f}{fator:>7}{copia:>11}{unica:>8.1f}")
```

```svg alt="Curva que desce: com pouco gasto em consultas a cópia única ganha mesmo com um motor bem mais caro; com muito gasto, a tolerância quase some" legenda="Abaixo da curva, desligar a cópia sai mais barato. Os dois pontos são casos da tabela acima. Quanto mais consultada a tabela, menor a folga."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><path d="M73 39L75 55L77 69L79 80L81 90L83 98L85 105L87 111L89 117L91 121L93 126L95 130L97 133L99 136L101 139L104 142L106 144L108 147L110 149L112 151L114 153L116 154L118 156L120 158L122 159L124 160L126 162L128 163L130 164L132 165L134 166L136 167L139 168L141 169L143 169L145 170L147 171L149 172L151 172L153 173L155 174L157 174L159 175L161 175L163 176L165 176L167 177L170 177L172 178L174 178L176 179L178 179L180 180L182 180L184 180L186 181L188 181L190 181L192 182L194 182L196 182L198 183L200 183L202 183L205 184L207 184L209 184L211 184L213 185L215 185L217 185L219 185L221 186L223 186L225 186L227 186L229 186L231 187L233 187L236 187L238 187L240 187L242 188L244 188L246 188L248 188L250 188L252 189L254 189L256 189L258 189L260 189L262 189L264 189L266 190L268 190L271 190L273 190L275 190L277 190L279 190L281 190L283 191L285 191L287 191L289 191L291 191L293 191L295 191L297 191L299 192L302 192L304 192L306 192L308 192L310 192L312 192L314 192L316 192L318 192L320 192L322 193L324 193L326 193L328 193L330 193L332 193L334 193L337 193L339 193L341 193L343 193L345 193L347 194L349 194L351 194L353 194L355 194L357 194L359 194L361 194L363 194L365 194L368 194L370 194L372 194L374 194L376 194L378 195L380 195L382 195L384 195L384 204L54 204L54 39Z" fill="#34d399" opacity=".18"/><path d="M54 20V204H388" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M73 39L75 55L77 69L79 80L81 90L83 98L85 105L87 111L89 117L91 121L93 126L95 130L97 133L99 136L101 139L104 142L106 144L108 147L110 149L112 151L114 153L116 154L118 156L120 158L122 159L124 160L126 162L128 163L130 164L132 165L134 166L136 167L139 168L141 169L143 169L145 170L147 171L149 172L151 172L153 173L155 174L157 174L159 175L161 175L163 176L165 176L167 177L170 177L172 178L174 178L176 179L178 179L180 180L182 180L184 180L186 181L188 181L190 181L192 182L194 182L196 182L198 183L200 183L202 183L205 184L207 184L209 184L211 184L213 185L215 185L217 185L219 185L221 186L223 186L225 186L227 186L229 186L231 187L233 187L236 187L238 187L240 187L242 188L244 188L246 188L248 188L250 188L252 189L254 189L256 189L258 189L260 189L262 189L264 189L266 190L268 190L271 190L273 190L275 190L277 190L279 190L281 190L283 191L285 191L287 191L289 191L291 191L293 191L295 191L297 191L299 192L302 192L304 192L306 192L308 192L310 192L312 192L314 192L316 192L318 192L320 192L322 193L324 193L326 193L328 193L330 193L332 193L334 193L337 193L339 193L341 193L343 193L345 193L347 194L349 194L351 194L353 194L355 194L357 194L359 194L361 194L363 194L365 194L368 194L370 194L372 194L374 194L376 194L378 195L380 195L382 195L384 195" stroke="#facc15" stroke-width="4" fill="none"/><text x="230" y="90" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">manter a cópia</text><text x="54" y="226" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">desligar a cópia</text><circle cx="75" cy="130" r="7" fill="#34d399"/><circle cx="302" cy="130" r="7" fill="#6aaeff"/><text x="388" y="226" fill="#a9b7c6" font-size="15" text-anchor="end">gasto com consultas</text><text x="62" y="18" fill="#a9b7c6" font-size="15" text-anchor="start">quanto o motor aberto custa a mais</text><text x="48" y="209" fill="#a9b7c6" font-size="15" text-anchor="end">1</text><text x="48" y="102.75" fill="#a9b7c6" font-size="15" text-anchor="end">2</text><circle class="pulso" r="6" fill="#e6edf3"><animateMotion dur="6s" repeatCount="indefinite" path="M73 39L75 55L77 69L79 80L81 90L83 98L85 105L87 111L89 117L91 121L93 126L95 130L97 133L99 136L101 139L104 142L106 144L108 147L110 149L112 151L114 153L116 154L118 156L120 158L122 159L124 160L126 162L128 163L130 164L132 165L134 166L136 167L139 168L141 169L143 169L145 170L147 171L149 172L151 172L153 173L155 174L157 174L159 175L161 175L163 176L165 176L167 177L170 177L172 178L174 178L176 179L178 179L180 180L182 180L184 180L186 181L188 181L190 181L192 182L194 182L196 182L198 183L200 183L202 183L205 184L207 184L209 184L211 184L213 185L215 185L217 185L219 185L221 186L223 186L225 186L227 186L229 186L231 187L233 187L236 187L238 187L240 187L242 188L244 188L246 188L248 188L250 188L252 189L254 189L256 189L258 189L260 189L262 189L264 189L266 190L268 190L271 190L273 190L275 190L277 190L279 190L281 190L283 191L285 191L287 191L289 191L291 191L293 191L295 191L297 191L299 192L302 192L304 192L306 192L308 192L310 192L312 192L314 192L316 192L318 192L320 192L322 193L324 193L326 193L328 193L330 193L332 193L334 193L337 193L339 193L341 193L343 193L345 193L347 194L349 194L351 194L353 194L355 194L357 194L359 194L361 194L363 194L365 194L368 194L370 194L372 194L374 194L376 194L378 195L380 195L382 195L384 195"/></circle></svg>
```

Com poucas consultas, a cópia única ganha mesmo com um motor 1,7 vez mais caro: não há uso que pague a carga. Com muitas, uma diferença acima de 12% já justifica a cópia. O resultado contraria a intuição de reunião. **Quem mais ganha com a cópia única é a tabela pouco consultada**, e é por ela que uma migração deveria começar. Quase todas começam pela mais famosa.

A fórmula deixa de fora o custo de dois números que discordam, porque ninguém sabe pô-lo em reais. Ela também supõe que a cópia sirva ao uso. Se um programa precisa de imagens, ou de um dado de cinco minutos atrás, a conta não importa: a cópia não atende.

## Uma cópia, muitas máquinas: a disputa muda de lugar
A aula [aula:oltp] deixou uma ponta: com armazenamento e processamento separados, uma cópia serve a vários grupos de máquinas. O relatório de um porto já não rouba processador do modelo de previsão. Essa é uma vantagem real do desenho, e vale para armazéns de nuvem que separam as duas coisas, com formato aberto ou não.

O que continua dividido é o que todos tocam: a ordem dos arquivos, a banda do armazenamento e, para quem grava, **o fim da fila do log**.

::: teorema Uma tabela confirma uma mudança por vez
Confirmar leva $c$ segundos, e só um programa ganha cada versão. Então a tabela recebe no máximo $1/c$ commits por segundo, com qualquer número de máquinas. Se $n$ programas tentam juntos e os perdedores tentam outra vez, são $\frac{n(n+1)}{2}$ tentativas até todos passarem.
:::
::: demonstracao
Cada versão nasce de um commit, e o seguinte só pode partir dela depois que ela existe. Entre duas versões passam ao menos $c$ segundos. Na primeira rodada tentam $n$ e um passa, na segunda, $n - 1$, e assim até 1. A soma é $n + (n-1) + \dots + 1$.
:::

Com $c = 0{,}2$ segundo, um valor inventado:

```python rodar
def rodadas(programas):
    tentativas = 0
    esperando = programas
    while esperando:
        tentativas += esperando  # todos tentam, um consegue
        esperando -= 1
    return tentativas


print("programas  tentativas  último espera")
for n in (1, 5, 20, 100):
    print(f"{n:>9}{rodadas(n):>12}{n * 0.2:>13.1f} s")
```

Cem programas que gravam ao mesmo tempo fazem 5.050 tentativas, e comprar máquinas não ajuda. Armbrust e colegas reconhecem o limite: o log no armazenamento de objetos herda a demora dele, e isso segura o número de transações por segundo [@armbrust2021, p. 4]. Para quem só acrescenta linhas, tentar de novo custa pouco, porque os dados já foram escritos. Para quem altera, pode custar o trabalho inteiro. O conserto é de desenho: menos programas gravando em cada tabela, com lotes maiores.

## Quem mediu o fator, e com que interesse
O $f$ da sua empresa não está em artigo nenhum. O que existe ajuda a saber a faixa e a desconfiar.

| Estudo | O que comparou | O que achou | Cuidado |
|---|---|---|---|
| Armbrust e colegas, 2021 [@armbrust2021, p. 5] | o motor da própria empresa sobre Parquet contra quatro armazéns de nuvem, no TPC-DS | cerca de 3.300 s, contra 2.996 a 37.283 s; o custo foi o menor | os autores vendem o motor, e os armazéns aparecem sem nome |
| Tan e colegas, 2019 [@tan2019, p. 2181] | seis sistemas na nuvem, com o TPC-H | guardar em objetos custa dez vezes menos, com desvantagem mínima de tempo, conforme o sistema | versões de 2018; a nuvem doou os créditos |
| Jain e colegas, 2023 [@jain2023, p. 2] | os três formatos abertos, no mesmo motor | 1,7 vez de diferença, em média, e até 10 vezes em consultas isoladas | parte da equipe é da empresa de um dos formatos |

A terceira linha merece atenção: **dentro** do mundo aberto, a escolha do formato já mexe no fator tanto quanto a troca de lado. A segunda traz um detalhe de Tan e colegas que os testes comuns escondem. Em uma junção pesada, um dos armazéns era dez vezes mais rápido com uma pessoa, e ficava 300% mais lento com três ao mesmo tempo, enquanto o rival perdia 20% [@tan2019, p. 2176]. Testes com uma consulta por vez não dizem o que acontece às nove da manhã.

Para medir o seu $f$, escolha as vinte consultas que somam mais gasto, rode-as nos dois lados com a quantidade real de pessoas e compare a **fatura**, além do relógio.

# linhas
## Linha 8: o armazém tinha uma garantia que a cópia única perde
A linha 8 copiou uma tabela para dentro de um banco. Um banco faz mais do que guardar tabelas: ele muda **várias** em uma transação só, e quem lê vê todas as mudanças ou nenhuma. Um log por tabela promete isso para uma. Jain e colegas compararam os três formatos abertos e encontraram em todos o mesmo limite: transação dentro de uma tabela, e não entre tabelas [@jain2023, p. 2].

O exemplo é um fechamento. A comissão é 10% da venda, e as duas moram em tabelas diferentes. Uma correção precisa mudar as duas.

::: teorema Dois commits separados sempre deixam uma fresta
As tabelas A e B têm logs independentes, e uma mudança que envolve as duas é gravada com um commit em cada um. Quem lê abre a versão mais nova de cada tabela e não tem outra informação. Então há momentos em que uma leitura mostra a mudança em uma e não na outra, qualquer que seja a ordem dos commits.
:::
::: demonstracao
Os dois commits são ações distintas em lugares distintos, e uma acontece antes: diga que A muda no instante $a$ e B em $b$, com $a < b$. Uma leitura feita inteira entre $a$ e $b$ abre a A nova e a B antiga. Trocar a ordem troca os papéis. Se o programa que grava cair no meio, o intervalo não acaba.
:::

Sair disso exige negar uma hipótese. A mais barata é dar a quem lê uma informação a mais: uma **ficha**, isto é, uma terceira tabela que diz quais versões combinam.

```python rodar
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake


def gravar(nome, valor):
    dados = pa.table({"valor": [valor]})
    write_deltalake(f"lago/{nome}", dados, mode="overwrite")


def ler(nome, versao=None):
    tabela = DeltaTable(f"lago/{nome}", version=versao)
    return tabela.to_pyarrow_table(engine="datafusion")


def total(nome, versao=None):
    return ler(nome, versao)["valor"][0].as_py()


def publicar():
    versoes = {nome: [DeltaTable(f"lago/{nome}").version()] for nome in ("vendas", "comissoes")}
    write_deltalake("lago/fechamento", pa.table(versoes), mode="overwrite")


def mostrar(momento):
    ficha = ler("fechamento").to_pylist()[0]
    direto = [total(nome) for nome in ficha]
    pela_ficha = [total(nome, v) for nome, v in ficha.items()]
    print(f"{momento:<10} direto {direto}  pela ficha {pela_ficha}")


gravar("vendas", 1000)
gravar("comissoes", 100)
publicar()
mostrar("antes")
gravar("vendas", 1200)
mostrar("no meio")
gravar("comissoes", 120)
mostrar("quase")
publicar()
mostrar("depois")
```

```svg alt="Linha do tempo: vendas muda primeiro, comissões depois e a ficha por último; a faixa vermelha entre as duas mudanças é a fresta" legenda="Uma leitura é um corte vertical. Dentro da faixa vermelha, ela mistura o novo e o antigo. A ficha só muda depois que as duas mudaram."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="150" y="34" width="110" height="126" fill="#fb8b8b" opacity=".18"/><text x="205" y="26" fill="#fb8b8b" font-size="15" text-anchor="middle">a fresta</text><text x="12" y="63" fill="#6aaeff" font-size="15" text-anchor="start" font-weight="700">vendas</text><rect x="104" y="44" width="44" height="26" rx="5" fill="none" stroke="#6aaeff" stroke-width="2"/><rect x="150" y="44" width="238" height="26" rx="5" fill="#6aaeff" opacity=".85"/><text x="12" y="105" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">comissões</text><rect x="104" y="86" width="154" height="26" rx="5" fill="none" stroke="#34d399" stroke-width="2"/><rect x="260" y="86" width="128" height="26" rx="5" fill="#34d399" opacity=".85"/><text x="12" y="147" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">ficha</text><rect x="104" y="128" width="214" height="26" rx="5" fill="none" stroke="#facc15" stroke-width="2"/><rect x="320" y="128" width="68" height="26" rx="5" fill="#facc15" opacity=".85"/><rect x="12" y="176" width="16" height="14" rx="3" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="34" y="189" fill="#a9b7c6" font-size="15" text-anchor="start">antigo</text><rect x="120" y="176" width="16" height="14" rx="3" fill="#a9b7c6"/><text x="142" y="189" fill="#a9b7c6" font-size="15" text-anchor="start">novo</text><text x="12" y="216" fill="#fb8b8b" font-size="15" text-anchor="start">Direto: nova de um, antiga do outro.</text><text x="12" y="238" fill="#facc15" font-size="15" text-anchor="start">Pela ficha: o par antigo, até publicar.</text><g><path class="move" d="M0 34V160" stroke="#e6edf3" stroke-width="3"><animateTransform attributeName="transform" type="translate" values="205 0;110 0;380 0;205 0" dur="9s" repeatCount="indefinite"/></path></g></svg>
```

Na coluna da esquerda, a linha "no meio" traz 1.200 de vendas com 100 de comissão, um par que nunca foi verdade. Pela ficha, isso não aparece em momento nenhum. A linha "quase" mostra o preço: tudo já está gravado, e quem usa a ficha ainda vê o fechamento anterior até alguém publicar.

::: teorema A ficha fecha a fresta
Quem grava só escreve a ficha depois de gravar todas as tabelas que ela cita, com as versões que foram gravadas. Quem lê abre a ficha uma vez e lê cada tabela na versão indicada. Se essas versões ainda existem, toda leitura mostra um fechamento publicado por inteiro.
:::
::: demonstracao
A ficha é uma tabela só, então a sua troca é um commit só: a leitura recebe a antiga ou a nova, e nunca uma mistura. As versões citadas já existiam quando ela foi escrita, e uma versão gravada não muda. Logo a leitura vê exatamente o conjunto que foi publicado.
:::

As duas condições têm dono. "Se essas versões ainda existem" é o prazo de limpeza, e [aula:viagem] mostra quem o encurta sem saber. "Quem lê abre a ficha" é uma combinação entre pessoas: quem consulta a tabela direto volta à fresta. E falta um cuidado: se dois programas publicam ao mesmo tempo, cada um pode citar a versão velha da tabela do outro. O commit da ficha precisa recusar quem partiu de uma ficha desatualizada, como o log faz em uma tabela.

## Quatro lugares onde a garantia pode morar
| Onde | Como fecha a fresta | O que custa |
|---|---|---|
| Uma tabela só | junta o que muda junto | tabela larga, com grãos misturados; veja [aula:grao] |
| Uma ficha de versões | um commit que aponta para os outros | disciplina de quem lê |
| O catálogo | todos os commits passam por ele | quem não passa pelo catálogo fica de fora |
| Um banco para os metadados | as listas de arquivos viram linhas de um banco com transação | o banco cresce com colunas vezes arquivos |

A terceira já existe em produto. A documentação da Databricks, lida em 30 de dezembro de 2026, descreve transações com várias instruções e várias tabelas. Só se pode gravar em tabelas gerenciadas com os commits pelo catálogo ligados, e o acesso direto pelo caminho do arquivo falha dentro da transação [@databrickstx]. É a lógica do teorema: a garantia vale para quem passa pela porta.

Um detalhe do texto pede uma pergunta ao suporte. Ele diz que a fotografia de cada tabela é tirada no **primeiro acesso** àquela tabela [@databrickstx]. Se for ao pé da letra, duas tabelas lidas com dez minutos de distância podem vir de dois momentos. Não achamos na página a promessa de um instante único para todas, e não testamos o produto.

A quarta opção tem números. Oh e colegas mediram um desses sistemas, o DuckLake, com cem mil arquivos em uma tabela: 0,15 GB de metadados com dez colunas, e 109 GB com dez mil, quase tudo em estatísticas [@oh2026, p. 2]. A proposta deles divide: o banco guarda o que precisa de transação, e os arquivos guardam as estatísticas. Götz e colegas vão pelo lado oposto e põem a coordenação nos próprios arquivos, sem serviço externo, com custo medido de 2,5% nas leituras do TPC-DS e 2% em gravações de outro teste [@gotz2025, p. 2]. Eles argumentam que depender de um serviço único pode trazer de volta o aprisionamento que o formato aberto prometia evitar [@gotz2025, p. 2]. São dois protótipos, medidos por seus autores.

## Abrir o formato é publicar o desenho por dentro
No armazém, ninguém vê os arquivos. O fornecedor pode trocar a compressão ou a ordem das colunas na madrugada, e as consultas não percebem. Essa separação entre o que se pede e como se guarda chama-se **independência de dados**, e é uma das ideias que fundaram os bancos relacionais.

O lakehouse abre mão de parte dela, e quem o propôs diz isso com todas as letras: o formato no disco vira parte da interface pública do sistema [@armbrust2021, p. 3, 5]. A consequência aparece no dia de ligar um recurso novo. Se a tabela passa a usar um tipo de arquivo que um dos leitores não entende, ele quebra ou, pior, lê errado. O dono da tabela precisa saber **quais motores a leem, e em que versão**. No armazém, essa lista não precisava existir.

Ganha-se outra coisa. O mesmo arquivo serve a um motor que ainda não foi inventado, e trocar de fornecedor deixa de começar por uma exportação. Quanto isso vale é conta de [aula:lockin]. O preço é que uma melhoria interna virou uma mudança com aviso prévio.

## Quem lê o arquivo não passa pela regra
Uma folha de pagamento tem três pessoas. O banco oferece uma visão: só a área do convés, sem salário. O arquivo da tabela aberta está ao lado.

```python rodar
import duckdb
import pyarrow as pa
from deltalake import DeltaTable, write_deltalake

folha = pa.table(
    {
        "pessoa": ["Ari", "Bia", "Cora"],
        "area": ["convés", "convés", "máquinas"],
        "salario": [3100, 3400, 4200],
    }
)
write_deltalake("lago/folha", folha)
todos = DeltaTable("lago/folha").to_pyarrow_table(engine="datafusion")

banco = duckdb.connect()
banco.sql("""
    CREATE TABLE folha AS SELECT * FROM todos;
    CREATE VIEW folha_conves AS
        SELECT pessoa, area FROM folha WHERE area = 'convés'""")
print("pela visão: ", banco.sql("FROM folha_conves").fetchall())

caminho = DeltaTable("lago/folha").file_uris()[0]
linhas = duckdb.sql(f"SELECT pessoa, salario FROM '{caminho}'")
print("pelo arquivo:", sorted(linhas.fetchall()))
```

A visão protege quem entra por ela. O arquivo não conhece visões. Quem tem permissão de ler a pasta lê os três salários.

Isso não é defeito do formato. É consequência de a regra morar em um motor, e o dado, fora dele. A saída é ninguém receber acesso à pasta: o catálogo confere o pedido e empresta uma chave curta, como descreve [aula:sdlake]. Sobra um limite honesto. Regra por linha ou por coluna precisa que **alguém** filtre antes da entrega. Se um motor lê o arquivo inteiro para filtrar depois, você está confiando nele. Faça a lista de motores em que se confia, e guarde o que é mais delicado em uma tabela já filtrada.

# quebre
## A cópia única que mudou quem olhava primeiro
O caso é dos anos 1970 e parece de ontem. Lynne Markus reconstruiu, com entrevistas e documentos, a chegada de um sistema financeiro a uma grande indústria química, que ela chama de GTC [@markus1980, p. 11-12].

Antes, os contadores de cada divisão guardavam os lançamentos como queriam e mandavam **resumos** à contabilidade central. Isso lhes dava tempo de explicar um número estranho antes que alguém de fora o visse. Com o sistema novo, todos os lançamentos foram para uma base só, sob o controle da central. As divisões continuavam a digitar, e a central podia olhar o detalhe quando quisesse [@markus1980, p. 13-14].

A central ficou satisfeita e se espantou com os "encrenqueiros". Uma das divisões manteve os livros antigos por dois anos, com o dobro do trabalho. Quando os dois não batiam, dizia que o certo era o dela. A dupla escrituração só acabou quando alguém levou os livros embora [@markus1980, p. 15-16]. Consertos técnicos vieram, e a resistência continuou [@markus1980, p. 30]. E um detalhe que explica muito: a equipe que desenhou o sistema tinha só gente da central e de processamento de dados [@markus1980, p. 39].

A leitura de Markus é que não se tratava de medo de tecnologia nem de um programa ruim. O desenho **transferia** poder de um grupo a outro, e a reação de cada um podia ser prevista por isso. É um caso, contado por quem propõe a teoria. A ponte para o lakehouse é desta aula: *uma cópia* não é uma frase neutra. Ela responde a "quem pode ver antes que eu explique?", e quase nunca alguém diz isso em voz alta.

Vale o contrapeso. Do ponto de vista da empresa inteira, a central talvez precisasse mesmo daquele detalhe. Perder uma folga não é o mesmo que ser injustiçado. O que faltou foi dizer à divisão o que ela perderia, e o que receberia em troca.

## "Uma cópia só até dezembro"
A empresa de balsas, as pessoas e os números desta cena são fictícios.

A Travessia Ilha Grande do Norte leva carros e gente entre seis portos. Dirce cuida do armazém há onze anos. Todo mês ela fecha receita, comissões e repasse aos portos, três tabelas que precisam bater no centavo, e assina o fechamento para a auditoria. Caetano chegou há um ano para prever filas. Ele usa as vendas, os sensores dos motores e as imagens das câmeras do pátio, e recebe as vendas em um arquivo exportado, com um dia de atraso.

Iracema, a diretora de operações, voltou de um evento e anunciou aos seis portos: "Até dezembro teremos uma cópia só dos dados".

Caetano comemorou: "Finalmente a gente se livra da exportação". Dirce respondeu na reunião seguinte com três perguntas. Quem garante que as três tabelas do fechamento mudam juntas? Quem esconde o salário da tripulação de quem lê os arquivos? E quem atende às seis da manhã do dia 1º?

Caetano ouviu uma pessoa defendendo o próprio território. Dirce ouviu alguém que nunca fechou um mês. **Os dois tinham um pouco de razão e muita pressa.** As três perguntas eram técnicas e estavam corretas; você acabou de ver duas delas quebrarem. E havia mais uma coisa, que Dirce só disse a uma colega, no corredor: "Se todo porto olhar a venda na hora, vão me ligar pedindo explicação antes de eu saber a resposta". É a folga dos contadores da GTC, com outro nome. É também um pedido razoável.

### O que cada caminho cobra
| Caminho | Quem ganha | O que se perde |
|---|---|---|
| Migrar tudo até dezembro | Iracema cumpre o anúncio | Dirce refaz em quatro meses o que levou onze anos; o primeiro fechamento errado cai no colo dela |
| Deixar como está, com a cópia | Dirce, e a auditoria | Caetano prevê a fila de hoje com a venda de ontem; as imagens continuam fora |
| Vendas e sensores em tabelas abertas agora, lidas pelos dois; o fechamento fica no armazém até passar em três provas | Caetano, já; Dirce mantém o que assina | dois sistemas por nove meses, a R\$ 18 mil por mês, e uma diretora que precisa voltar atrás em público |

Ficou o terceiro. As vendas passaram a morar em uma tabela aberta, que o armazém também lê. A cópia noturna acabou. As três provas foram escritas por Dirce, e não por Caetano: três fechamentos seguidos com a ficha de versões batendo com o armazém no centavo; uma tentativa de ler salário por fora, feita por outra equipe e recusada; e uma escala de plantão assinada.

Dirce ganhou ainda uma regra que ninguém tinha pensado em oferecer. A venda do dia aparece para os portos com a etiqueta **"em conferência"** até as dez horas. Quem quiser ligar antes disso já sabe a resposta. Caetano aceitou a contrapartida: a tabela de vendas tem formato combinado, e ele não cria coluna nela sem avisar.

O preço apareceu em abril. O segundo fechamento de prova diferiu em R\$ 0,37, e descobriu-se que os dois motores arredondavam a comissão de jeitos diferentes. O prazo de nove meses virou onze: mais R\$ 36 mil. Iracema perguntou se não dava para "deixar passar 37 centavos". Dirce mostrou a assinatura dela na folha da auditoria. Não deu.

### O que a pesquisa diz sobre chegar a uma cópia
Queiroz, Tallon e Coltman ouviram 400 organizações da Europa e dos Estados Unidos sobre a busca de uma fonte única da verdade. As que mais tiravam valor dela costumavam ter, junto, uma infraestrutura que se adapta e uma cultura de dividir dados, e relatavam menos obstáculos, como padrões em conflito. As mais atrasadas relatavam **também** poucos obstáculos, o que os autores chamam de paradoxo [@queiroz2024]. Lemos o resumo.

É um questionário, em um momento só: não mostra se a cultura trouxe a cópia única ou o contrário. O paradoxo permite uma leitura, que é nossa: quem ainda não começou não encontrou as brigas. Uma lista de obstáculos vazia, em agosto, dizia a Iracema que ninguém tinha olhado.

::: exercicio As provas de saída
Você é a pessoa do meio: não é dona do armazém nem do modelo. A diretora pede que você escreva, em até dez linhas, as condições para desligar a segunda cópia do estoque de uma rede de livrarias. O dono do armazém teme ficar sem função; a equipe do site quer o dado na hora.
:::
::: solucao
Uma versão: "Desligamos a cópia do estoque quando as quatro condições valerem. **Número:** por 30 dias seguidos, a contagem por loja é igual nos dois lados às 7h; quem confere é Ulisses, do armazém. **Porta:** uma tentativa de ler preço de custo sem permissão é recusada, testada por alguém de fora dos dois times. **Plantão:** há nome e telefone para as noites de sábado. **Volta:** a cópia fica parada, e não apagada, por 60 dias. Até lá, pagamos os dois. O site lê a tabela nova desde o dia 1º, com o aviso de que o número é provisório. Ulisses passa a responder pelas regras da tabela, com horas reservadas para isso; confirmo com ele e com a diretoria antes de publicar. Se em quatro meses a primeira condição não for cumprida, trago a decisão de volta, com a opção de manter a cópia."

**Correção, de 0 a 5.** Condições que alguém de fora consegue conferir (2). Quem conhece o sistema antigo define ou confere ao menos uma (1). Diz o que acontece com a função dele, sem prometer pelo outro (1). Tem volta e prazo para rever, inclusive a hipótese de não desligar (1). "Quando estiver estável" não é condição e não pontua.
:::

**Um degrau acima.** Quem é especialista leva as três perguntas de Dirce para a primeira reunião, antes que alguém precise fazê-las na defensiva. Uma principal percebe que a frase "uma cópia" juntava três promessas e pede uma data para cada uma. Uma diretora repara no próprio anúncio. Iracema deu aos portos um prazo antes de perguntar a quem fecha o mês, e assim fez da pergunta certa um obstáculo ao que ela já tinha prometido. A retratação que ela fez, em duas frases, foi o que permitiu a Dirce ajudar sem perder.

## Quando ficar com o armazém
A parte curta avisa que migrar sem um uso novo é custo. Dá para ser mais exato. Fique com o armazém se todos os usos são SQL, se o seu $f$ está acima do empate e se ninguém pediu, com nome e data, para ler por outro motor. Fique com ele também se a equipe não tem quem cuide de arquivos: compactar, limpar e vigiar prazos passa a ser trabalho da casa.

Vá para a tabela aberta quando há dado que o armazém não guarda bem. Em sua dissertação na Universidade Federal do Maranhão, Juan Ibanez montou um lakehouse para juntar medições de vento e de maré vindas de equipamentos diferentes. Ele registra o que continuou manual: mapear os atributos de cada origem e definir as regras do negócio [@ibanez2026, p. 134]. O formato aberto recebeu os arquivos. O sentido, a terceira promessa, continuou a ser trabalho de gente.

## O que estes números não garantem
**Os teoremas supõem um mundo arrumado.** Mudanças ao acaso, carga instantânea, consultas que custam todas o mesmo fator. A sua tabela muda mais às segundas.

**Quem escreve sobre lakehouse costuma vender um.** Dos estudos de desempenho citados, só o de Tan e colegas não tem autor de fornecedor dos sistemas abertos. Ele recebeu créditos da nuvem em que mediu e agradece a equipes de três dos sistemas testados.

**Produto muda depressa.** A garantia entre tabelas era ausente em 2023 [@jain2023, p. 2] e já aparece, com condições, na documentação de 2026. Releia a página antes de repetir a frase.

# agora
## Exercícios, do balcão à banca
::: exercicio Que promessa falhou?
Diga qual das três promessas, lugar, momento ou sentido, falhou em cada caso: (a) o painel e o caderno de análise leem a mesma tabela, e a média difere porque um conta os vazios; (b) o relatório mostra uma entrega cujo pedido ainda não aparece; (c) o time de preços trabalha em um arquivo exportado na sexta.
:::
::: solucao
(a) Sentido. O lugar é um só, e a regra não. Conserto: publicar a média pronta, ou escrever a regra e testá-la nos dois motores.
(b) Momento. São duas tabelas em versões que não combinam. Conserto: ficha de versões ou transação pelo catálogo.
(c) Lugar. Há uma segunda cópia. Antes de proibir a exportação, descubra o que a tabela não oferece a eles. Quase sempre existe um motivo.
:::

::: exercicio Quanto a cópia mente
Uma tabela de preços muda em média 4 vezes por dia. (a) Com carga diária, em que parte das leituras a cópia está em dia? (b) De quanto em quanto tempo é preciso carregar para chegar a 90%? (c) Só 5% das mudanças passam de um centavo. O que muda na conta se só elas importam?
:::
::: solucao
(a) $\lambda T = 4$: $(1 - e^{-4})/4 \approx 0{,}245$. Uma leitura em quatro.

(b) É preciso $(1 - e^{-x})/x = 0{,}9$. Para $x$ pequeno, a expressão vale cerca de $1 - x/2 + x^2/6$. Com $x = 0{,}2$ dá 0,906, e com $x = 0{,}215$, 0,900. Então $T = 0{,}215/4 \approx 0{,}054$ dia, ou 77 minutos.

(c) A taxa que importa cai para $0{,}2$ por dia. A carga diária passa a servir em $(1 - e^{-0{,}2})/0{,}2 \approx 90{,}6\%$ das leituras. A mesma cópia foi de péssima a boa, e nada mudou nela: mudou a pergunta.
:::

::: exercicio Migrar ou não esta tabela?
Três tabelas estão nos dois lugares. O disco e a carga da cópia custam, por mês, R\$ 3 mil para cada uma. Cuidar da tabela aberta custa R\$ 1 mil. O gasto com consultas é de R\$ 2 mil em *manutenção*, R\$ 10 mil em *vendas* e R\$ 50 mil em *preços*. O seu teste mediu $f = 1{,}25$. Qual cópia desligar primeiro? Que valor de $f$ faria valer a pena desligar as três?
:::
::: solucao
O empate é $f^* = 1 + 2/Q$. *Manutenção*: 2,00. *Vendas*: 1,20. *Preços*: 1,04. Com $f = 1{,}25$, só *manutenção* ganha com a cópia única. *Vendas* perde por pouco: $12{,}5 + 1 = 13{,}5$ contra 13. Uma melhoria pequena no arranjo dos arquivos inverteria o sinal, e os R\$ 500 de diferença podem valer o fim de uma divergência.

Para as três, $f$ precisa ficar abaixo de 1,04. É pedir que o motor aberto empate com o armazém na carga mais pesada. Há um meio-termo comum: manter a tabela aberta como origem e deixar *preços* no armazém como **cópia declarada**, com dono, hora e conferência.
:::

::: exercicio Conserte a ficha
Um programa publica o fechamento nesta ordem: grava a ficha nova, citando as versões que as tabelas **vão** ter, e depois grava as tabelas. (a) O que quebra? (b) A ordem certa resolve se a limpeza das tabelas roda com prazo de uma hora e um relatório leva duas? (c) Dois fechamentos rodam ao mesmo tempo, um corrige vendas e o outro, comissões. Mostre como um apaga o trabalho do outro sem nenhum erro.
:::
::: solucao
(a) Entre a ficha e as tabelas, quem lê procura versões que não existem. Se o programa cair, fica assim para sempre. E a previsão pode errar: outro commit pode ocupar aquele número.

(b) Não. O relatório abre a ficha, e as versões citadas podem ser substituídas e apagadas antes do fim. O prazo precisa superar o relatório mais longo **somado** à demora entre trocar uma tabela e publicar a ficha nova, porque a versão citada já pode ter saído de vigor quando o relatório começa.

(c) Os dois leem a ficha com vendas na versão 5 e comissões na 5. O primeiro grava vendas 6 e publica (6, 5). O segundo grava comissões 6 e publica (5, 6), porque partiu da ficha antiga. A correção das vendas some da ficha. O conserto: publicar só se a ficha ainda for a que se leu; se não for, reler e refazer o par.
:::

::: exercicio Teste de porta
Escreva o roteiro de um teste que mostre se a regra "ninguém do porto vê salário" vale para uma tabela aberta lida por três motores. Diga quem executa e o que conta como falha.
:::
::: solucao
Com a conta de uma pessoa do porto, criada para o teste: (1) consultar a visão, que deve responder sem salário; (2) consultar a tabela por cada um dos três motores, e a recusa deve vir nos três; (3) pedir o arquivo pelo endereço, e a recusa deve vir do armazenamento, e não do motor; (4) abrir uma versão antiga da tabela; (5) procurar salário em tabelas derivadas e exportações do último mês.

Executa alguém de fora do time que escreveu a regra. Falha é qualquer salário visto, e também qualquer passo que ninguém conseguiu executar: "não testado" fica escrito como tal. O passo 4 costuma surpreender, porque a coluna pode ter sido retirada da versão atual e continuar na de ontem.
:::

::: exercicio Nível de qualificação: sem ficha, dá para saber?
Um leitor não tem ficha nem catálogo. Ele pode ler os logs das tabelas A e B, inclusive o histórico, quantas vezes quiser.
1. Ele lê a versão de A, depois a de B, depois a de A outra vez, e a de A não mudou. Prove que o par (A, B) esteve em vigor junto em algum momento.
2. Isso garante que ele não vê um fechamento pela metade?
3. Acrescente uma informação a cada commit para que o leitor descubra sozinho se o par é um fechamento completo.
4. Compare a sua solução com a ficha: quem trabalha mais, e o que acontece quando o fechamento passa a envolver quarenta tabelas?
:::
::: solucao
**1.** Sejam $t_1 < t_2 < t_3$ os instantes das três leituras. As versões só avançam, então, se a de A é igual em $t_1$ e $t_3$, ela não mudou no intervalo. No instante $t_2$, a versão lida de B estava em vigor, e a de A também.

**2.** Não. O par esteve em vigor de verdade, e pode ser exatamente a fresta entre os dois commits. Ler um estado que existiu é diferente de ler um estado que alguém quis publicar.

**3.** Cada commit de um fechamento leva o mesmo identificador e a lista das tabelas envolvidas. O leitor aceita o par se as versões em vigor de A e de B carregam o mesmo identificador, ou se a diferença é explicada por commits sem identificador. Se só uma traz o novo, ele volta à versão anterior dela.

**4.** O trabalho passou para quem lê, que precisa abrir um log por tabela e talvez recuar. Com quarenta tabelas são quarenta logs em cada leitura, e a chance de encontrar algum fechamento em andamento cresce com o número. A ficha custa uma leitura a mais, seja qual for o número. Em troca, ela exige um ponto comum que todos os que gravam respeitem. É a mesma divisão que separa os dois protótipos citados na aula.

**Correção, de 0 a 10.** Item 1: 3 pontos, um deles por usar que versões só avançam. Item 2: 2. Item 3: 3. Item 4: 2.
:::

## Um roteiro de pesquisa que cabe em quatro semanas
**Pergunta.** Dois motores que leem as mesmas tabelas da sua organização dão as mesmas respostas?

**Dado.** As cinquenta consultas mais usadas, sem dados pessoais, rodadas nos dois motores sobre a **mesma versão** de cada tabela. Guarde o texto, a versão, os dois resultados e o tipo de cada coluna.

**Método.** Classifique cada diferença: divisão, arredondamento, vazio, ordem, data e fuso, texto. Mostre dez diferenças a quem usa os números e pergunte se mudariam uma decisão. Depois corrija a classe mais comum e meça de novo.

**Ameaças à validade.** As consultas mais usadas são as mais bem cuidadas: sorteie também entre as raras. Quem recebe a lista pode achar que é avaliação de pessoas; diga desde o início que se avaliam os motores.

**O que mudaria sua opinião.** Se nenhuma diferença mudar uma decisão, a promessa do sentido está cumprida na prática, e o esforço deve ir para o momento.

# lembrar
## O que está provado, o que foi medido e o que é escolha
- **Provado, dentro do modelo.** Dois commits separados sempre deixam uma fresta. Uma ficha de versões a fecha, se as versões durarem e quem lê passar por ela. Há um fator de custo a partir do qual a segunda cópia se paga, e ele cai quando a tabela é muito consultada.
- **Visto no nosso programa.** DuckDB 2.0.1 e o DataFusion do pacote `deltalake` 1.7.0 deram respostas diferentes a três de quatro perguntas iguais sobre a mesma tabela. Quem lê o arquivo não passa pela visão.
- **Medido por outros, em geral por quem constrói.** Motores sobre formato aberto podem disputar com armazéns em testes de uma consulta por vez. A escolha do formato mexe no tempo quase tanto quanto a troca de arquitetura.
- **Escolha.** Qual promessa comprar primeiro, que cópias declarar, quem define a prova de saída, e quem vê o número antes da explicação.

Até onde lemos: das 11 obras desta aula, uma foi lida só no resumo, e a nota dela diz isso.

::: debate O armazém vai desaparecer?
**Vai minguar**, escreveram Armbrust e colegas em 2021: quase todos os dados já estão nos lagos, e a arquitetura ficaria menos complicada com um andar só [@armbrust2021, p. 1, 7].

**Vai convergir**, sugere a leitura de Schneider e colegas: os dois lados cedem. O armazém que se abre perde independência, e o lago que ganha transação perde acesso livre, porque leitura e escrita passam a seguir um protocolo [@schneider2023, p. 48]. O resultado traz também riscos próprios, como o aprisionamento a um fornecedor [@schneider2023, p. 49].

**A pergunta está no lugar errado**, diria Gahi: a dívida é de governança, e ela atravessa as gerações de tecnologia [@gahi2026, p. 1].

As três posições podem estar certas ao mesmo tempo. A primeira fala do disco, a segunda, do contrato, e a terceira, das pessoas. Quando alguém citar uma delas em uma reunião, pergunte de qual das três está falando.
:::

## Problemas em aberto
::: aberto Um momento comum sem um dono comum
Götz e colegas põem a coordenação entre tabelas dentro dos arquivos, e Oh e colegas, em um banco à parte [@gotz2025, p. 2; @oh2026, p. 3]. **Pergunta:** qual dos dois aguenta melhor muitos fechamentos ao mesmo tempo, em tabelas que se cruzam? **Método:** a mesma carga nos dois protótipos, variando quantas tabelas cada mudança toca. **Ameaça:** cada grupo mediu o seu, em máquinas diferentes. **Mudaria a conclusão:** se as mudanças reais quase nunca tocarem mais de três tabelas, a ficha feita à mão resolve a maior parte.
:::
::: aberto Medir o sentido
Não encontramos, nesta busca, um estudo que conte com que frequência dois motores discordam sobre as **mesmas** tabelas abertas em uso real. O nosso teste tem quatro perguntas escolhidas para discordar. **Pergunta:** qual é a taxa em consultas de verdade? **Dado:** o roteiro acima, repetido em várias organizações. **Ameaça:** quem aceita participar já desconfia do problema. **Mudaria a conclusão:** uma taxa perto de zero tiraria força da terceira promessa.
:::
::: aberto O que acontece com quem cuidava da cópia
Os estudos que lemos medem tempo, custo e valor para a organização. Nenhum acompanha, depois de uma migração, as pessoas que mantinham o sistema antigo. **Método:** entrevistas antes, seis meses e dezoito meses depois, com quem ficou e com quem saiu. **Ameaça:** quem saiu é difícil de achar e é quem mais tem a dizer.
:::

## O que levar para segunda-feira
Quando alguém disser "uma cópia só", responda com três perguntas: **em um lugar, em um momento ou em um sentido?** Peça uma data e um nome para cada uma. Depois procure a tabela menos consultada que ainda tem duas cópias, e comece por ela.

Para continuar, leia o artigo de Armbrust e colegas com um lápis, marcando o que é medida e o que é aposta, e em seguida a seção 3 de Schneider e colegas, que mostra como a mesma palavra virou cinco coisas. A aula [aula:catalogo] segue com a pergunta que aparece no dia seguinte: de onde veio este número?
