# ideia
## Um pipeline é uma fila de escolhas que alguém vai contestar
A primeira passada levou um arquivo até um painel. Cada etapa pareceu técnica: ler, limpar, somar. Só que "limpar" quer dizer decidir o que não conta, e "somar" quer dizer decidir o que é a mesma coisa. Quem é atingido por essas decisões vai aparecer, e vai perguntar.

::: definicao Pipeline que presta contas
Um pipeline **presta contas** quando responde a quatro perguntas sobre qualquer número que publica: para onde foi cada linha que entrou; o que acontece se ele rodar de novo; o que exatamente o nome da métrica quer dizer; e quem decide quando alguém discorda.
:::

As duas primeiras se respondem com código, e vamos prová-las. A terceira se responde com uma conversa que depois vira código. A quarta só se responde com uma pessoa que **aceitou** responder. Este projeto trata as quatro com o mesmo peso, porque a falta de uma só já tira a confiança do painel.

## Seis pessoas em volta de um arquivo
O banco de alimentos Boa Colheita é fictício, e as pessoas também. Você trabalha ao lado de Tainá.

| Quem | O que faz | O que quer desta semana | O que teme |
|---|---|---|---|
| **Tainá** | monta o pipeline, em meio período | um número que não mude de sala em sala | ser juíza de uma briga que não é dela |
| **Caio** | cuida dos caminhões e da balança | mostrar o peso que a equipe carrega | verba de transporte cortada |
| **Dulce** | dirige a triagem e a cozinha | que "doado" queira dizer comida no prato | prometer refeição com alimento vencido |
| **Evandro** | chefia o depósito Norte | ficar fora do assunto | ser exposto de novo |
| **Rita** | coordena voluntários | tocar a escala do mês | responder por algo que não entende |
| **Helena** | dirige o banco | um número para a patrocinadora, na sexta-feira, 10 de abril | parecer desorganizada |

Na segunda-feira, a reunião parou em uma pergunta: **quantos quilos recebemos em março?** Caio disse 1.260. Dulce disse 880. Helena olhou para Tainá: "qual é o certo?".

Olhe com generosidade. Caio não inflou nada: foi o que passou na balança dele. Dulce não escondeu nada: foi o que virou comida. Nenhum dos dois sabia que respondia a uma pergunta diferente da do outro. Até ali, ninguém tinha precisado saber.

## Uma métrica é uma frase inteira, e o painel mostra uma palavra
::: definicao Métrica
Uma **métrica** é a resposta a cinco escolhas: **o que** se mede, em que unidade; **quais linhas** entram; **qual data** decide o período; **como** se junta; e **para que decisão** ela existe. O nome é só o apelido dessa frase.
:::

"Quilos recebidos" deixa quatro escolhas em aberto: com ou sem embalagem, pela data da chegada ou da triagem, com ou sem o vencido, com ou sem o que foi comprado. Cada uma tem duas respostas, e todas são razoáveis. Em "Veja rodar", o programa calcula as dezesseis combinações.

A quinta escolha arruma as outras. Se a decisão é o tamanho do caminhão, pesa a embalagem e pesa o vencido, porque o caminhão carregou os dois. Se a decisão é quantas refeições prometer, nenhum dos dois conta. **Antes de perguntar qual número está certo, pergunte certo para quê.** Como guardar uma definição em um lugar só é assunto de [aula:semantica], e a investigação completa de dois números está em [aula:conflitonumero].

## Quem controla o dado controla um pedaço da conversa
Há um motivo para essa briga não ser só de palavras. Lynne Markus estudou a implantação de um sistema de informação em uma grande empresa e propôs olhar para a distribuição de poder que ele traz por dentro. O acesso à informação, escreveu ela, provavelmente importa menos do que a capacidade de **controlar** o acesso e de **definir** o que será guardado [@markus1980, p. 9]. E um sistema que torna visível o desempenho de uma área tende a encontrar resistência nessa área, e apoio em quem gostaria de influenciá-la [@markus1980, p. 10].

Leia o quadro de personagens outra vez com essa frase. Um painel novo não tira só trabalho de planilha. Ele muda quem pode dizer "foi assim que aconteceu".

Marshall Van Alstyne, Erik Brynjolfsson e Stuart Madnick trataram do mesmo ponto pela economia. Muitos esforços de centralizar e padronizar dados falharam, dizem eles, em geral porque as áreas não tinham **incentivo** ou precisavam de mais autonomia [@vanalstyne1993]. Lemos o resumo. A pergunta de projeto que sai daí cabe em qualquer contrato de dados: **o que a área que entrega o dado ganha com isso?** Se a resposta for "nada, e ainda pode perder", nenhum teste automático vai salvar a carga de quinta-feira.

# imagine
## A prateleira do vencido tem alguém olhando para ela
O banco de alimentos da primeira passada acerta em separar três gestos: anotar tudo, pôr de lado com motivo e só então somar. Ele esconde três coisas.

- A prateleira do vencido enche na frente de todo mundo. Uma tabela de quarentena enche em silêncio. Sem uma pessoa e um dia da semana para olhá-la, ela vira o lugar onde os problemas são esquecidos com organização.
- O quadro da entrada foi escrito por alguém que está ali e pode ser perguntado. O painel chega ao celular sem rosto.
- Uma caixa que não chegou deixa um espaço vazio no chão. Um dado que não chegou não deixa nada. **O programa não sente falta.** Ele soma o que há e mostra um número com a mesma cara de sempre.

A terceira é a origem da parte mais difícil desta aula: o depósito que não mandou as perdas.

# preveja
## "Um dos dois está errado"
É o primeiro palpite de quase todo mundo diante de 1.260 e 880. Ele leva a uma busca pelo culpado, e a busca acha um: sempre há algum erro em qualquer planilha. O programa da próxima parte mostra que os dois totais saem das **mesmas seis linhas**, sem nenhum erro de digitação.

O palpite melhor é outro: "eles respondem a perguntas diferentes, até prova em contrário". Custa meia hora de conversa e, quando falha, já deixou as definições escritas.

## "Quem não mandou o dado está escondendo"
O depósito Norte não enviou as perdas de março. Na reunião, alguém disse "aí tem". Antes de concordar, veja o que aconteceu com cientistas, que assinam o compromisso de compartilhar.

Leho Tedersoo e colegas procuraram os dados de 875 artigos de duas revistas de muito prestígio. Quando não achavam, escreviam pedindo. De 310 pedidos, 39,4% foram atendidos, 19,4% recusados e **41,3% ficaram sem resposta** [@tedersoo2021]. Entre as 65 pessoas que explicaram a recusa, os motivos mais citados foram falta de tempo para procurar, 29,2%, dado perdido, 27,7%, e privacidade ou questão legal, 23,1% [@tedersoo2021].

Outro grupo foi mais direto. Mirko Gabelica e colegas escreveram a autores de 1.792 artigos que declaravam "dados disponíveis a pedido". Só 6,8% entregaram [@gabelica2022, resumo].

Dois ensinamentos. "Mando se pedirem" quase não é promessa. E, entre os motivos que as pessoas **dizem**, os sem graça vêm antes: tempo, perda, dúvida sobre poder mandar. São motivos declarados por quem respondeu; quem calou pode ter outros. A aula vai a esse outro lado em "Quebre de propósito".

## "Todo mundo usa, então alguém vai cuidar"
O painel de quilos é lido por dez pessoas. Dez pessoas interessadas parecem uma garantia de cuidado. A teoria dos jogos diz o contrário, com um modelo pequeno, conhecido como dilema do voluntário, proposto por Andreas Diekmann em 1985 e retomado por Joachim Krueger e colegas [@krueger2016].

Cada uma das $n$ pessoas decide sozinha se assume. Assumir custa $c$. Se ninguém assumir, cada uma perde $L$, com $L > c$. Uma só já resolve.

::: teorema Mais interessadas, mais chance de ninguém
No equilíbrio em que todas agem do mesmo jeito, a chance de **ninguém** assumir é $(c/L)^{n/(n-1)}$, e ela cresce com $n$.
:::

::: demonstracao
Seja $q$ a chance de cada pessoa não assumir. Quem assume perde $c$ com certeza. Quem não assume perde $L$ quando as outras $n-1$ também não assumem, o que tem chance $q^{n-1}$. Se uma das opções fosse melhor, todas a escolheriam. Todas assumirem não se sustenta, porque uma delas ganharia ao sair. Ninguém assumir também não, porque uma ganharia ao entrar. Então as duas empatam: $c = L\,q^{n-1}$, e $q = (c/L)^{1/(n-1)}$. A chance de ninguém assumir é $q^n = (c/L)^{n/(n-1)}$. Quando $n$ cresce, o expoente $n/(n-1)$ diminui em direção a 1. Como $c/L < 1$, a potência aumenta.
:::

Com o custo valendo um quinto da perda:

| pessoas interessadas | chance de uma pessoa assumir | chance de ninguém assumir |
|---|---|---|
| 2 | 80% | 4% |
| 5 | 33% | 13% |
| 10 | 16% | 17% |

Gente de verdade é um pouco melhor do que isso. Em um dos estudos de Krueger, 250 estudantes imaginaram o dilema com outra pessoa. Com a mais próxima, 87% disseram que assumiriam, contra 75% da conta. Com uma pessoa distante, 68%, contra 50% [@krueger2016, estudo 1]. Eram cenas imaginadas, com duas pessoas. A direção serve: **a proximidade ajuda, e o tamanho do grupo atrapalha**.

A conclusão prática é curta. Não anuncie no grupo "alguém pode ser dona da métrica?". Pergunte a **uma** pessoa, em particular, e deixe que ela possa dizer não.

# rodar
## As mesmas seis linhas dão quinze respostas
Aqui estão as seis entregas que tocam março. Uma foi compra, uma venceu, uma chegou em fevereiro e foi triada em março, e outra chegou em março e foi triada em abril.

```python rodar
from itertools import product

# chegada, triagem (mês.dia), bruto, líquido, tipo, estado
linhas = [
    (3.02, 3.02, 420, 400, "doação", "bom"),
    (3.10, 3.11, 310, 290, "doação", "bom"),
    (3.18, 3.18, 150, 140, "compra", "bom"),
    (3.30, 4.01, 260, 245, "doação", "bom"),
    (2.27, 3.02, 200, 190, "doação", "bom"),
    (3.20, 3.21, 120, 110, "doação", "vencido"),
]


def quilos(liquido, triagem, so_bom, so_doacao):
    return sum(
        [
            r[3] if liquido else r[2]
            for r in linhas
            if int(r[1] if triagem else r[0]) == 3
            and (r[5] == "bom" or not so_bom)
            and (r[4] == "doação" or not so_doacao)
        ]
    )


def todas():
    return [quilos(*e) for e in product([False, True], repeat=4)]


print(len(set(todas())), "respostas diferentes,", "de", min(todas()), "a", max(todas()), "kg")
passos = [
    "Caio: tudo o que passou na balança",
    "sem embalagem",
    "pela data da triagem",
    "sem os vencidos",
    "sem as compras: é o número da Dulce",
]
antes = None
for n, passo in enumerate(passos):
    valor = quilos(*[i < n for i in range(4)])
    diferenca = "" if antes is None else f"{valor - antes:+}"
    print(f"{valor:5} kg {diferenca:>5}  {passo}")
    antes = valor
```

Quatro escolhas de sim ou não dão dezesseis combinações, e quinze totais diferentes. Nenhum contém erro de conta. A diferença entre Caio e Dulce, 380 kg, se reparte em quatro degraus, e cada degrau tem o nome de uma escolha.

```svg alt="Escada de 1.260 a 880 quilos: menos 75 de embalagem, menos 55 pela data da triagem, menos 110 de vencidos e menos 140 de compras" legenda="Cada degrau é uma escolha, e não um erro. As barras começam em 700 kg para os degraus aparecerem. O vermelho é a parte que ninguém queria mostrar."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="20" y="27" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Caio: na balança</text><rect x="20" y="33" width="358" height="18" rx="3" fill="#6aaeff" fill-opacity=".35" stroke="#6aaeff" stroke-width="2"/><text x="388" y="27" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">1.260 kg</text><path d="M378 51V81" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 4"/><text x="20" y="75" font-size="15" text-anchor="start" fill="#e6edf3">embalagem</text><rect x="330" y="81" width="48" height="18" rx="3" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><text x="322.40000000000003" y="96" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">−75</text><path d="M330 99V129" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 4"/><text x="20" y="123" font-size="15" text-anchor="start" fill="#e6edf3">data da triagem</text><rect x="295" y="129" width="35" height="18" rx="3" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><text x="287.2" y="144" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">−55</text><path d="M295 147V177" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 4"/><text x="20" y="171" font-size="15" text-anchor="start" fill="#e6edf3">vencidos</text><rect x="225" y="177" width="70" height="18" rx="3" fill="#fb8b8b" fill-opacity=".35" stroke="#fb8b8b" stroke-width="2"/><text x="216.8" y="192" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">−110</text><path d="M225 195V225" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 4"/><text x="20" y="219" font-size="15" text-anchor="start" fill="#e6edf3">compras</text><rect x="135" y="225" width="90" height="18" rx="3" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><text x="127.19999999999999" y="240" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">−140</text><path d="M135 243V256" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 4"/><text x="20" y="267" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Dulce: aproveitados</text><rect x="20" y="273" width="115" height="18" rx="3" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2"/><text x="388" y="267" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">880 kg</text></svg>
```

O tamanho de cada degrau depende da ordem em que você desce, porque há linhas atingidas por duas regras. A soma dos quatro não depende. O cuidado de escolher a ordem e dizê-la está em [aula:conflitonumero].

## O que Tainá respondeu a Helena
"Qual é o certo?" pede uma juíza. Tainá não aceitou o cargo. Desenhou a escada, chamou Caio e Dulce para conferir os degraus e só então escreveu três caminhos.

| Caminho | O que protege | O que custa |
|---|---|---|
| **Ficar com 1.260** | a comparação com o ano passado, que usou esse critério sem dizer | com a embalagem, 120 kg vencidos e 150 kg comprados aparecem como doação |
| **Ficar com 880** | a verdade sobre o que virou comida | parece uma queda de 30%, e o trabalho de Caio some do relatório |
| **Publicar os dois**, com nomes diferentes | cada decisão com o número que lhe serve | Helena gasta os primeiros cinco minutos da sexta explicando, e alguém vai perguntar dos vencidos |

A terceira foi a escolhida, e nela o nome fez o trabalho. Saiu "quilos recebidos", que os dois usavam. Entraram **`kg_na_balanca`**, de Caio, e **`kg_aproveitados`**, de Dulce. Os degraus viraram uma tabela do pipeline, que é recalculada a cada carga.

O custo veio. A patrocinadora perguntou pelos 110 kg vencidos. Helena tinha a resposta, porque a escada a obrigara a procurar: era um lote de iogurte que passou três dias esperando caminhão. A conversa terminou em verba para um caminhão refrigerado aos sábados. Poderia ter terminado mal. Mostrar a parte feia é uma aposta em que a outra pessoa prefere saber.

## Sete linhas entram, sete destinos saem
A primeira passada tinha um teste chamado "nada sumiu". Ele comparava as linhas aceitas e a quarentena com uma tabela **já sem repetições**. As cópias idênticas sumiam antes da conta. Era pouco, e era um buraco: ninguém saberia dizer se foram uma ou mil.

O remédio é mudar a pergunta. Em vez de filtrar, dê a **cada linha da bronze um destino**, com nome.

```python rodar
import duckdb

con = duckdb.connect()
con.execute("""
CREATE TABLE bronze AS SELECT * FROM (VALUES
  (1, '1', '2026-03-01', '40'), (2, '2', '2026-03-01', '-5'),
  (3, '2', '2026-03-01', '-5'), (4, '3', '2026-03-02', '25'),
  (5, '3', '2026-03-02', '28'), (6, '4', '?', '30'),
  (7, '5', '2026-03-03', '12')) AS t(linha, id, dia, kg)
""")
con.execute("""
CREATE TABLE destino AS
WITH v AS (
  SELECT *, row_number() OVER (PARTITION BY id, dia, kg
                               ORDER BY linha) AS copia,
         min(dia || kg) OVER (PARTITION BY id)
      <> max(dia || kg) OVER (PARTITION BY id) AS diverge
  FROM bronze)
SELECT linha, id, kg, CASE
  WHEN copia > 1 THEN 'repetida'
  WHEN diverge THEN 'mesmo id, conteúdo diferente'
  WHEN TRY_CAST(dia AS DATE) IS NULL THEN 'dia ilegível'
  WHEN coalesce(TRY_CAST(kg AS INT), 0) <= 0 THEN 'peso inválido'
  ELSE 'aceita' END AS destino
FROM v
""")
for nome, n, quais in con.execute("""
    SELECT destino, count(*), list(linha ORDER BY linha)
    FROM destino GROUP BY destino ORDER BY min(linha)
""").fetchall():
    print(f"{n}  {nome:29} linhas {quais}")
a, b = [con.execute(f"SELECT count(*) FROM {t}").fetchone()[0] for t in ("bronze", "destino")]
print("chegaram", a, "e têm destino", b)
```

Duas linhas merecem atenção. As linhas 4 e 5 têm o mesmo número de doação, no mesmo dia, com 25 e 28 kg. Um `DISTINCT` não as junta, porque elas são diferentes, e a soma ficaria com 53. Qual vale? O programa **não sabe**, e a versão honesta é não escolher. As duas vão para um destino próprio, com um nome que diz o que perguntar.

::: teorema Conservação
Se o destino é calculado por um `CASE` com `ELSE`, sobre todas as linhas da bronze e sem junção que as multiplique, então a soma das contagens por destino é igual à contagem da bronze. O mesmo vale para qualquer coluna somada.
:::

::: demonstracao
Um `CASE` devolve o primeiro ramo verdadeiro, ou o `ELSE`. Então cada linha recebe um destino, e só um. Os grupos por destino não se sobrepõem e cobrem tudo. Somar por grupo e depois somar os grupos percorre cada linha exatamente uma vez.
:::

A ordem dos ramos é uma decisão disfarçada. Uma cópia de linha com peso negativo é "repetida" ou "peso inválido"? Aqui a repetição vem primeiro, porque a pergunta que ela gera é para o sistema do caminhão, e não para quem pesou. Escreva a ordem no contrato. Ela diz **quem vai ser incomodado**.

## Quem lê a quarentena?
Com os destinos prontos, Tainá perguntou na reunião quem olharia aquilo. Silêncio de dez pessoas: o teorema de há pouco, ao vivo. Ela trocou de pergunta e foi falar com uma por vez.

| Destino | Quem resolve | Prazo | Por que essa pessoa |
|---|---|---|---|
| mesmo id, conteúdo diferente | Caio | no dia | só ele pode olhar o papel da balança |
| peso inválido, dia ilegível | quem digitou, no mesmo depósito | dois dias | a caixa ainda está lá |
| repetida | Tainá | na semana | é defeito de envio |

Caio discordou do "no dia": "às sextas eu estou na estrada". Ficou no dia seguinte útil. O limite de quarentena do contrato mudou por causa disso: às sextas, ele aceita o dobro. **Um limiar que ignora a agenda de quem conserta só produz alarme.**

# linhas
## Rodar de novo é uma função; corrigir o passado são duas
Refazer a gold inteira, como na primeira passada, tem uma qualidade que se enuncia em uma linha. Se a gold é calculada só a partir da bronze, por uma conta sem sorteio nem relógio, rodar duas vezes escreve a mesma coisa duas vezes. Martin Kleppmann chama atenção para o ganho humano disso: com a entrada intocada e a saída trocada por inteiro, um código com defeito se conserta voltando a versão e rodando outra vez [@kleppmann2017, p. 413-414]. Errar deixa de ser irreversível, e as pessoas perdem um pouco do medo de mexer.

Quando o volume cresce, refaz-se só o que mudou. É aí que mora o defeito seguinte. Caio avisa que a doação 3, lançada no dia 2, foi no dia 1.

```python rodar
import duckdb


def cenario(dias_a_refazer):
    con = duckdb.connect()
    con.execute("CREATE TABLE silver (id INT, dia INT, kg INT)")
    con.execute("INSERT INTO silver VALUES (1,1,40), (3,2,25)")
    con.execute("CREATE TABLE gold AS SELECT dia, sum(kg) AS kg FROM silver GROUP BY dia")
    # a correção: a doação 3 foi no dia 1, e não no dia 2
    con.execute("BEGIN")
    con.execute("UPDATE silver SET dia = 1 WHERE id = 3")
    for dia in dias_a_refazer:
        con.execute("DELETE FROM gold WHERE dia = ?", [dia])
        con.execute(
            "INSERT INTO gold SELECT dia, sum(kg) FROM silver WHERE dia = ? GROUP BY dia", [dia]
        )
    con.execute("COMMIT")
    return con.execute("FROM gold ORDER BY dia").fetchall()


for nome, dias in [("só o dia que chegou", [1]), ("o dia velho e o novo", [1, 2])]:
    gold = cenario(dias)
    print(f"{nome:21} {gold} total {sum([kg for _, kg in gold])}")
```

Refazer "o dia que chegou" deixa a doação contada em dois dias, e o total sobe para 90. O dia velho ficou sem ninguém para avisá-lo.

::: teorema Quais dias refazer
Seja $g(d)$ a soma das linhas do dia $d$. Refazer os dias do conjunto $A$ dá o mesmo resultado que refazer tudo se $A$ contém todo dia que **ganhou, perdeu ou teve** uma linha alterada.
:::

::: demonstracao
Tome um dia fora de $A$. Nenhuma linha dele mudou, então $g(d)$ de agora é igual ao de antes, que é o valor guardado. Para um dia em $A$, o valor é recalculado com as linhas atuais. Todos os dias ficam certos. O contrário mostra por que a condição importa: se um dia que perdeu uma linha fica fora de $A$, o valor guardado ainda conta essa linha.
:::

A lista de dias a refazer sai da comparação entre a versão velha e a nova da linha. Uma origem que só manda a versão nova não permite montá-la. Isso entra no contrato, como mostram [aula:backfill] e [aula:incremental].

Falta a parte de gente. O número de segunda-feira mudou na terça. Quem usou o de segunda precisa saber. A regra que o Boa Colheita adotou: correção que muda um total já publicado em **1% ou mais** gera uma linha no rodapé, "corrigido em 7 de abril, doação 3 mudou de dia", e uma mensagem a quem baixou o relatório. Abaixo disso, só o rodapé. Dulce queria aviso para tudo. Helena, para nada. O 1% é um acordo, e não uma descoberta.

## O limite da quarentena acusa os pequenos
O contrato da primeira passada barra a carga acima de 40% de quarentena, um número alto porque o arquivo tinha três linhas. Com dados de verdade, a primeira ideia de Helena foi 10% para todos os depósitos: "é justo, é igual". O programa pergunta quantas vezes um depósito **sem problema nenhum**, com os 5% de defeitos de costume, passaria desse teto por acaso.

```python rodar
from math import comb


def chance_de_mais_que(k, n, p):
    return 1 - sum([comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k + 1)])


def limite(n, p, alarme_falso):
    k = 0
    while chance_de_mais_que(k, n, p) > alarme_falso:
        k += 1
    return k


costume = 0.05  # defeitos em um mês comum
for n in [7, 40, 400]:
    k = limite(n, costume, 0.01)
    fixo = chance_de_mais_que(int(0.10 * n), n, costume)
    print(
        f"{n:3} linhas: teto fixo de 10% dá alarme falso",
        f"em {fixo:.1%}; teto calculado: {k} ({k / n:.0%})",
    )
```

Em uma remessa de 7 linhas, um único defeito já dá 14%. O teto igual acusa o depósito pequeno em quase um terço das vezes, e quase nunca acusa por acaso o de 400. Pior: no grande, ele só toca quando os defeitos passam do dobro do costume. A mesma regra é dura com um e frouxa com o outro.

O teto calculado pergunta outra coisa a cada tamanho: "quantos defeitos seriam raros aqui, com 1% de alarme falso?". Dá 2 em 7, 6 em 40 e 31 em 400. A conta supõe defeitos independentes, e um lote inteiro digitado errado quebra isso. Sebastian Schelter e colegas, na ferramenta que citamos na primeira passada, comparam cada carga com a **história** da própria métrica, por um teto fixo ou por algoritmos de detecção de anomalia [@schelter2018, p. 1787].

Escolher 1% também é uma decisão sobre pessoas. Alarme falso gasta a manhã de Caio, e alarme que não toca deixa Dulce com comida contada errado. Os dois sentaram e escolheram. Tainá só fez a conta de quanto cada opção custava a cada um.

## A linha do contrato que o computador não cumpre
O `CONTRATO` da primeira passada tinha `"dona": "Rita"`. Foi Tainá quem escreveu. Rita descobriu na quarta-feira, quando uma voluntária fotografou o quadro e perguntou: "Rita, por que março caiu?".

Ela foi direto a Tainá. Não estava brava. Estava preocupada: "Eu cuido da escala. Se perguntarem por que o vencido não conta, eu não sei responder. Tira o meu nome?"

A reação fácil seria convencê-la. Tainá pediu desculpas por não ter perguntado e tirou o nome na hora. Só depois explicou o que procurava, com três frases que ela mesma nunca tinha escrito:

- **o que a dona decide:** o que conta como "aproveitado", quando aparece um caso novo;
- **o que ela não faz:** não conserta o pipeline, não digita, não cobra os depósitos;
- **quanto custa:** umas duas horas por mês, até 30 de setembro.

Rita pensou um dia. Respondeu que aceitava, com duas condições: Caio como substituto nas férias, e Helena passando a outra pessoa o relatório mensal de camisetas, que tomava três horas dela. Helena aceitou. **Responsabilidade nova sem tirar nada é um presente que a pessoa paga.**

O contrato passou a guardar o aceite, com prazo.

```python rodar
from datetime import date


def estado(contrato, hoje):
    dona = contrato.get("dona")
    if dona and dona["aceitou"] and hoje <= dona["vale_ate"]:
        return True, f"{dona['nome']} decide {dona['decide']}"
    if hoje <= contrato["sem_dona_ate"]:
        limite = f"{contrato['sem_dona_ate']:%d/%m}"
        return True, f"SEM DONA até {limite}, em conferência"
    return False, "ninguém responde por este número"


rita = {
    "nome": "Rita",
    "aceitou": False,
    "decide": "o que conta como aproveitado",
    "vale_ate": date(2026, 9, 30),
}
prazo = {"sem_dona_ate": date(2026, 4, 17)}
aceita = prazo | {"dona": rita | {"aceitou": True}}
pedida = prazo | {"dona": rita}
casos = [
    ("Rita não foi perguntada", pedida, 10, 4),
    ("o prazo passou", prazo, 20, 4),
    ("Rita aceitou", aceita, 20, 4),
    ("o mandato venceu", aceita, 1, 10),
]
for nome, contrato, dia, mes in casos:
    publica, texto = estado(contrato, date(2026, mes, dia))
    acao = "publica" if publica else "segura"
    print(f"{nome}: {acao}. {texto}")
```

Repare no primeiro caso. Sem dona, o painel **ainda publica** por uma semana, com a verdade escrita: "SEM DONA até 17/04". Tainá preferia segurar tudo até haver um nome. Caio discordou: "se o quadro sumir, volta a planilha". A escolha tem preço dos dois lados.

| Escolha | Ganha | Perde |
|---|---|---|
| segurar sem dona | ninguém usa um número sem resposta | as pessoas voltam às planilhas, e o pipeline perde o público |
| publicar com o aviso e um prazo | o número continua em uso, e a falta fica visível | por alguns dias, alguém pode decidir com ele |

O prazo é a peça que faz a segunda funcionar. Aviso sem data vira papel de parede.

E por que não Dulce, que entende do assunto melhor do que ninguém? Porque a triagem dela é avaliada por esse número. Quem é medida por uma definição não deveria decidi-la sozinha. Dulce é **ouvida** em toda mudança, e a decisão é de Rita. As cinco decisões que um dado pede estão em [aula:donos].

## O convite, peça por peça

| Peça | No convite a Rita | Se faltar |
|---|---|---|
| por que ela | "você vê os quatro depósitos e não é medida pelo número" | parece que sobrou para ela |
| o que decide | "o que conta como aproveitado" | ela imagina que decide tudo, ou nada |
| o que não faz | "não conserta, não cobra" | cada defeito vira problema dela |
| o custo e o fim | "duas horas por mês, até setembro" | o sim de hoje vira para sempre |
| o que sai da mesa | "o relatório de camisetas" | ela aceita e não faz |
| um não possível | "se não der, eu procuro outra pessoa" | você colhe um sim que não vale |

A última é a que mais custa dizer, e a que dá valor ao resto. Se Rita tivesse recusado, o recado seria útil: talvez ninguém queira responder por essa definição porque ela não serve a ninguém. Nesse caso, o certo é desligar o painel.

**Um degrau acima.** Quem é **principal** vê que o nome de Rita entrou no contrato sem passar por ela porque o modelo de contrato **tinha um campo e não tinha um aceite**. Ela mudaria o modelo, para todas as equipes. Quem é **diretora** vê outra coisa: dois números circularam por um ano, e a organização funcionou, até a patrocinadora perguntar. Ela não pede "uma única verdade". Pergunta quais três números a diretoria usa para decidir, dá dona a esses, com tempo pago, e deixa os outros em paz.

# quebre
## Zero no lugar do silêncio premia quem se calou
Helena pediu mais uma coisa: a perda de cada depósito. Três mandaram. O Norte, não. Quem monta o painel depressa escreve `coalesce(perdeu, 0)`, para a soma não falhar.

```python rodar
import duckdb

con = duckdb.connect()
con.execute("""
CREATE TABLE recebido AS SELECT * FROM (VALUES
  ('Norte', 340), ('Sul', 300), ('Leste', 280), ('Oeste', 260)
) AS t(deposito, kg);
CREATE TABLE perda AS SELECT * FROM (VALUES
  ('Sul', 12), ('Leste', 9), ('Oeste', 15)) AS t(deposito, kg);
CREATE VIEW junto AS SELECT r.deposito, r.kg AS entrou,
  p.kg AS perdeu
  FROM recebido r LEFT JOIN perda p USING (deposito);
""")
print("com zero no lugar do silêncio:")
for nome, taxa in con.execute("""
    SELECT deposito, 100 * coalesce(perdeu, 0) / entrou AS taxa
    FROM junto ORDER BY taxa""").fetchall():
    print(f"  {nome:6} {taxa:.1f}%")
baixo, alto, faltam = con.execute("""
    SELECT 100 * sum(coalesce(perdeu, 0)) / sum(entrou),
           100 * sum(coalesce(perdeu, entrou)) / sum(entrou),
           list(deposito) FILTER (perdeu IS NULL)
    FROM junto""").fetchone()
print(f"dizendo o que se sabe: de {baixo:.1f}% a {alto:.1f}%,", "sem informar:", *faltam)
```

Com o zero, o Norte vira o **melhor** depósito do banco. Ele não fez nada para isso, e os outros três veem no quadro que contar a verdade os pôs no fim da lista. No mês que vem, quem mais vai mandar?

`NULL` não é zero, como diz [aula:null]. Aqui a confusão vai além da conta: ela muda o que compensa fazer.

A última linha do programa mostra a alternativa. Sem saber nada do Norte, a perda dele está entre 0 e tudo o que entrou lá. O total do banco fica entre 3,1% e 31,9%. A faixa é larga e incomoda, e é a verdade. **Ela mostra quanto vale a informação que falta.** Um painel que diz "3,1%" esconde justamente isso.

```svg alt="Três leituras da perda do banco: um ponto em 3,1%; uma faixa de 3,1% a 31,9%; uma faixa estreita de 5,2% a 6,4%" legenda="O ponto vermelho parece mais preciso e fica fora da faixa verde: ele está errado com segurança. A faixa amarela mostra quanto valia perguntar."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="24" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">perda do banco inteiro, em %</text><text x="24" y="56" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">zero no lugar do silêncio</text><path d="M24 80H376" stroke="#33465a" stroke-width="2"/><circle cx="57" cy="80" r="7" fill="#fb8b8b"/><text x="376" y="56" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">3,1%</text><text x="24" y="118" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">o que se sabe sem o Norte</text><path d="M24 142H376" stroke="#33465a" stroke-width="2"/><rect x="57" y="132" width="311" height="20" rx="4" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2"/><text x="376" y="118" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">3,1% a 31,9%</text><text x="24" y="180" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">com as 14 caixas do Norte</text><path d="M24 204H376" stroke="#33465a" stroke-width="2"/><rect x="80" y="194" width="14" height="20" rx="4" fill="#34d399" fill-opacity=".35" stroke="#34d399" stroke-width="2"/><text x="376" y="180" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">5,2% a 6,4%</text><text x="24.0" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="132.0" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="240.0" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="348.0" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text></svg>
```

## Por que Evandro se calou
Tainá não mandou uma cobrança com cópia para Helena. Pegou carona no caminhão de quinta-feira.

A balança de descarte do Norte estava quebrada desde janeiro. Evandro tinha pedido o conserto duas vezes. Era essa a explicação mais simples, e era verdadeira. Não era a única.

No ano passado, a lista de perdas foi lida em voz alta em uma reunião, com o Norte em primeiro lugar. Duas semanas depois, ele perdeu dois ajudantes. "Cada número que eu mando volta como corte", disse. E havia uma terceira coisa: ninguém tinha **pedido** com todas as letras. A mensagem dizia "manda as perdas quando puder".

São três situações, e a pesquisa ajuda a separá-las. Catherine Connelly e colegas definiram **ocultar conhecimento** como algo que acontece diante de um pedido, e viram três formas: responder de lado, explicar por que não pode, e fazer-se de desentendido. As três eram mais comuns onde faltava **confiança** [@connelly2011, resumo]. Já guardar para si o que ninguém pediu é outra coisa. Plínio de Garcia, em uma tese com times brasileiros de desenvolvimento de software, usa o pedido prévio como a linha que separa as duas [@garcia2021, p. 49-50]. Nas entrevistas e no questionário dele, sentir-se parte do grupo, confiar e esperar reciprocidade andaram junto com menos retenção [@garcia2021, p. 141 e 146].

Uma metanálise de 2025 junta os números. Quanto mais justo o ambiente parecia, menos se ocultava, com correlação de −0,36, em 6 estudos com 1.316 pessoas. Chefia abusiva andou junto com mais ocultação, 0,45, em 8 estudos [@zhang2025, tabela 2]. São correlações entre respostas de questionário, e a maioria dos estudos veio da Ásia. Não dá para dizer o que causa o quê.

Junte com a frase de Markus sobre desempenho exposto. Evandro não é um caso de caráter. É uma pessoa que aprendeu, com um exemplo, o que acontece com quem mostra.

## Quando o silêncio fala
"Se ele não mandou, é porque é ruim." Existe uma teoria inteira sobre essa frase, e ela diz **em que condições** a frase é verdadeira. No modelo de Paul Milgrom, um vendedor pode omitir parte do que sabe, e o comprador supõe que a parte omitida é desfavorável [@milgrom1981, resumo]. A versão para depósitos, com a prova, é da aula.

::: teorema O silêncio se desfaz
Cada depósito conhece a sua perda e pode mostrá-la. Quem lê sabe disso, e atribui a quem se cala a **média** das perdas de quem se cala. Então, enquanto houver calados com perdas diferentes, algum deles ganha ao mostrar.
:::

::: demonstracao
Entre os calados, tome o de menor perda. Se nem todos são iguais, a perda dele é menor do que a média do grupo. Mostrando, ele passa a ser visto com a perda verdadeira, que é melhor do que a média. Logo, ele sai do silêncio. A média dos que ficam piora, e o argumento se repete, até sobrarem só os piores.
:::

O programa faz as rodadas. Na segunda parte, muda uma condição: metade dos depósitos **não tem balança**, e quem lê sabe.

```python rodar
perdas = [1, 2, 3, 4, 5, 6]  # % de cada depósito, em segredo


def suposto(calados, sem_balanca):
    com = [(1 - sem_balanca, p) for p in calados]
    sem = [(sem_balanca, p) for p in perdas]
    peso = sum([w for w, _ in com + sem])
    return sum([w * p for w, p in com + sem]) / peso


def rodadas(sem_balanca):
    calados = perdas
    while True:
        media = suposto(calados, sem_balanca)
        print(f"  calados {calados}, supõe-se {media:.1f}%")
        novos = [p for p in calados if p >= media]
        if novos == calados:
            return
        calados = novos


print("todos têm balança, e quem lê sabe disso:")
rodadas(0)
print("metade não tem balança:")
rodadas(0.5)
```

Com balança em todos, só o pior fica calado, e o silêncio dele já diz tudo. Com metade sem balança, a corrente para cedo. Os depósitos com perda de 4, 5 e 6% continuam quietos, misturados a quem não tem como medir. O depósito honesto e sem balança paga a suspeita que é dos outros. Esta segunda conta é da aula.

E as pessoas de verdade? Ginger Jin, Michael Luca e Daniel Martin puseram o jogo no laboratório. Quem tinha notícia boa mostrou. Quem tinha notícia ruim calou. E quem lia **não desconfiou o suficiente**, enquanto não recebeu retorno repetido sobre os próprios erros [@jin2021]. Lemos o resumo. Ou seja, o silêncio funciona, e funciona porque o leitor preenche o vazio com otimismo. Foi o que o `coalesce` fez.

A consequência de projeto cabe em uma frase: **a ausência precisa aparecer com nome, e o motivo dela também**. "Não informou" e "não tem como medir" são duas coisas. Se o painel não as separa, quem está sem balança parece quem esconde.

## O que mudou no pipeline e na regra
Evandro contava caixas descartadas: 14 em março, de 25 a 40 kg no total. Tainá perguntou se ele mandaria **isso**. Ele mandaria, com uma condição: "não me põe em ranking".

| Mudança | Onde | O que ela custa |
|---|---|---|
| perda aceita como faixa, com a origem: `pesado`, `estimado`, `sem meio de medir` | tabela e contrato | consultas mais longas; o total vira faixa |
| Norte aparece como "de 7% a 12%, por caixas" | painel | é feio, e exige explicação |
| pedido por escrito, com para quê, até quando e quem vai ver | mensagem do dia 25 | dez minutos por mês de Tainá |
| por três meses, sem comparar depósitos pelo nome fora da operação | regra de Helena | se houver desvio de verdade, ele demora mais a aparecer |
| conserto da balança antes da próxima cobrança | compra | dinheiro que não estava no plano |

Com a faixa do Norte, a perda do banco fica entre 5,2% e 6,4%. A incerteza caiu de quase 29 pontos para pouco mais de 1, por causa de uma carona e de catorze caixas.

A quarta linha foi a mais discutida. Dulce foi contra: "se a perda é de comida, eu quero saber de quem". Ela tem um ponto. Esconder o nome protege quem errou sem querer e também quem fez de propósito. Helena ficou com a regra por três meses, com uma exceção escrita: suspeita de desvio não espera, e vai para a apuração, longe do painel. Se em julho as perdas continuarem sem explicação, a regra cai.

E Evandro? Mandou em abril. Não virou outro homem. Mandou no último dia, com uma linha a menos do que o pedido. Tainá agradeceu o que veio, perguntou da linha, e a balança chegou em maio.

## O outro lado: às vezes esconde mesmo
A generosidade é um ponto de partida, e tem de aceitar prova em contrário. Jelte Wicherts e colegas pediram os dados de 49 artigos de psicologia a quem tinha assinado que os mostraria. Só 21 autores mandaram algo. Doze prometeram para depois, e seis anos mais tarde não tinham mandado. Entre os que não compartilharam, havia **mais erros** nos números publicados e evidência mais fraca [@wicherts2011]. É associação, em 49 artigos. Os autores não sabem se alguém percebeu os próprios erros. Pode ser que a mesma desordem produza as duas coisas.

Três sinais pedem que você pare de conversar sozinha: a resposta muda a cada vez que se pergunta; o dado some depois de pedido por escrito; quem pergunta recebe ameaça. Guarde os registros, com data, e leve ao canal de integridade ou à auditoria. Não investigue uma pessoa por conta própria, e não publique suspeita em painel. Quem monta o pipeline mostra o que falta. Dizer por que falta, quando a resposta é grave, é trabalho de quem tem mandato para apurar.

## Onde este projeto para
- **Dado pessoal.** Se a origem tiver o nome de quem doa ou de quem recebe, "guardar tudo como veio" deixa de ser um bom conselho sem prazo e sem base legal. Veja [aula:papeldado].
- **Dono com nome e sem poder.** Rita só consegue decidir porque Helena disse, na frente de todos, que a palavra é dela. Sem isso, o aceite é enfeite.
- **Teste que vira meta.** Se os depósitos forem cobrados pela porcentagem em quarentena, alguém vai aprender a digitar um peso plausível. O teste mede o arquivo, e não a pessoa. A aula [aula:goodhart] mostra o que acontece quando se esquece disso.
- **O custo cai em quem está na ponta.** Nithya Sambasivan e colegas entrevistaram 53 profissionais de inteligência artificial em três regiões do mundo. Em 32,1% dos casos havia incentivos em conflito: coletar dado era trabalho a mais, mal pago, para enfermeiras, guardas e agricultores que já tinham outra função [@sambasivan2021, p. 8-9]. Antes de pedir mais um campo a Evandro, pergunte o que ele deixa de fazer para preenchê-lo.

# agora
## Exercícios
::: exercicio 1. Complete a frase
O painel de uma biblioteca mostra "empréstimos em maio: 412". Escreva as cinco escolhas que o nome esconde e diga uma decisão para a qual a sua versão serve.
:::

::: solucao
Um exemplo: conta-se **cada livro que sai**, e não cada pessoa; entram renovações? **não**; vale a **data da retirada**, no horário local; juntam-se as três unidades **somando**; serve para decidir **quantas pessoas põem livros de volta na estante**. Para decidir a compra de livros novos, renovação passaria a contar, porque mostra procura. Se a decisão não muda nada na sua frase, ela ainda está vaga.
:::

::: exercicio 2. Por que o total não depende da ordem
Na escada de Caio a Dulce, o degrau "sem embalagem" vale 75 kg quando vem primeiro. Calcule quanto ele vale quando vem por último. Depois explique por que a soma dos quatro degraus é sempre 380.
:::

::: solucao
Por último, as outras três escolhas já foram feitas: sobram as doações boas triadas em março, linhas 1, 2 e 5. A embalagem delas pesa $20 + 20 + 10 = 50$ kg. O degrau muda de 75 para 50 porque compra, vencido e abril levaram a embalagem deles embora. A soma não muda porque os degraus se cancelam em cadeia: cada valor intermediário aparece uma vez somando e outra subtraindo, e sobram o primeiro e o último, $1260 - 880$.
:::

::: exercicio 3. Ache o furo na conservação
Uma colega junta a tabela de destinos com a de depósitos por `JOIN`, para mostrar o nome do depósito, e o total passa de 7 para 9. Outra usa `LEFT JOIN` com um `WHERE` no nome do depósito, e o total cai para 6. O que houve em cada caso, e que hipótese do teorema falhou?
:::

::: solucao
No primeiro, algum depósito aparece mais de uma vez na tabela de nomes, e as linhas dele foram multiplicadas: falhou "sem junção que as multiplique". No segundo, uma linha ficou sem depósito, o nome veio `NULL`, e o `WHERE` a descartou: a conta deixou de ser sobre **todas** as linhas. O conserto é garantir uma linha por depósito, com restrição, e pôr a condição no `ON`. Mais em [aula:joindup].
:::

::: exercicio 4. O teorema do silêncio, com um empate
No programa das rodadas, com metade sem balança, o depósito de 4% fica exatamente na média suposta, 4,0%. O que muda se só **um quarto** não tiver balança? Rode com `0.25` antes de responder e explique em duas frases.
:::

::: solucao
Os calados passam a ser 5 e 6%, e a média suposta fica em 4,5%. Com menos gente legitimamente sem dado, o silêncio pesa mais contra quem se cala, e o depósito de 4% prefere mostrar. Comprar balanças, portanto, melhora também a informação de quem **já** tinha balança.
:::

::: exercicio 5. Resposta escrita: o pedido do dado
Escreva a Evandro pedindo as perdas de abril, em até 100 palavras. Você sabe da reunião do ano passado e da balança quebrada.
:::

::: solucao
Uma resposta possível: "Evandro, preciso das perdas de abril do Norte até o dia 5. Pode ser por caixas, como em março; marco como estimado. Vai para dois lugares: o total do banco, sem nome de depósito, e a lista de compras, para defender a balança. Quem vê o número do Norte: você, Helena e eu. Se alguém pedir comparação entre depósitos antes de julho, te aviso antes de responder. O que você deixou de conseguir medir este mês?"

**Correção, de 0 a 5.** O pedido é inequívoco, com data e formato possível (1). Diz para quê e quem vai ver (1). Trata do medo sem fazer discurso sobre ele (1). Só promete o que quem escreve pode cumprir (1). Termina com uma pergunta que traz informação nova (1). Zero no quarto critério para quem prometeu "ninguém vai usar isso contra você": isso não está nas suas mãos.
:::

::: exercicio 6. Resposta falada: a reunião dos dois números
Você tem 60 segundos para abrir a reunião com Caio, Dulce e Helena. Grave.
:::

::: solucao
"Os dois números de março estão certos, e respondem a perguntas diferentes. O do Caio, 1.260, é o que passou na balança. O da Dulce, 880, é o que virou comida. A diferença, 380, tem quatro partes, e as duas pessoas já conferiram: embalagem, data, vencido e compra. Preciso de uma decisão de hoje: proponho publicar os dois, com nomes diferentes. Isso obriga a explicar 110 quilos vencidos à patrocinadora. Helena, publicamos assim, ou você prefere um só na sexta e o outro depois?"

**Correção, de 0 a 5.** A primeira frase desarma a busca pelo culpado (1). Cada número vem com o seu sentido, em palavras de quem ouve (1). A diferença é explicada em partes (1). O custo da proposta é dito sem que perguntem (1). Termina com uma decisão, dirigida a quem decide (1). Perde um ponto quem revela em público um erro de Caio ou de Dulce que não contou antes à pessoa.
:::

::: exercicio 7. Resposta escrita: dizer não a ser dona
Agora você é Rita, e o convite veio sem nada sair da sua mesa. Responda em até 70 palavras, sem fechar a porta.
:::

::: solucao
"Tainá, obrigada por perguntar desta vez. Do jeito que está, eu digo não: já saio às sete três dias por semana, e um número com dona que não responde é pior do que sem dona. Eu aceitaria se o relatório de camisetas saísse de mim e se fosse até setembro. Se não der, sugiro o Caio, que entende do assunto. Me diga até sexta?"

**Correção, de 0 a 5.** O não é claro (1). O motivo fala da consequência para o número, e não só do cansaço (1). Diz em que condição seria sim (1). Aponta outro caminho sem empurrar, avisando quem foi citado ou pedindo que se pergunte a ele (1). Tem data (1).
:::

::: exercicio 8. Qualificação: a escola que não faltou
Caso fictício. Uma rede de 40 escolas paga merenda por presença. O painel mostra a frequência média: 91%. Você monta o pipeline e encontra o seguinte.

| Fato | Valor |
|---|---|
| escolas que enviaram todos os dias | 31, com média de 88% |
| escolas com dias sem envio, que o painel conta como 100% | 9 |
| repasse da merenda | proporcional à frequência |
| pessoa citada como "dona" do dado | saiu em 2024 |
| escolas sem internet estável, entre as 9 | 5 |

**Jandira**, da secretaria, precisa publicar hoje. **Otto**, do financeiro, diz que corrigir agora corta a merenda de quem menos pode perder. **Uma diretora** de escola já ligou perguntando "o que vão fazer com isso". O que você publica hoje, o que propõe para o mês, e quem fica responsável?
:::

::: solucao
**Os números.** Com 31 escolas em 88% e 9 em cerca de 100%, a média de todas dá $(31 \times 88 + 9 \times 100)/40 = 90{,}7$, os 91% do painel, supondo escolas do mesmo tamanho. O zero de antes virou aqui um cem, e o defeito é o mesmo: o silêncio foi preenchido com o valor **mais favorável** a quem se calou.

**Hoje.** Publicar "88% nas 31 escolas com envio completo; 9 escolas com envio parcial, em conferência". Não publicar a lista das nove. Não mudar o repasse hoje: dado em conferência não corta comida.

**No mês.** Separar os motivos: 5 podem não ter conseguido enviar. Oferecer outro meio, como papel fotografado ou envio no dia seguinte. Marcar cada dia como enviado, sem meio de enviar ou sem resposta. Perguntar a quem cuida da regra do repasse o que fazer com dia sem dado; uma saída é usar a média da própria escola por prazo curto, com data de fim. Quem decide isso não é o time de dados.

**Quem responde.** Não ponha Jandira no campo porque ela está na sala. Convide uma pessoa que não receba pelo número, com aceite, prazo e tempo. Até lá, o painel diz "sem dona até" uma data.

**Respostas defensáveis que diferem.** Avisar as nove escolas antes de publicar, mesmo atrasando um dia, ou publicar hoje sem nomes e avisar em seguida. A primeira protege a relação. A segunda cumpre o prazo. Diga qual das duas perdas você aceita.

**Correção, de 0 a 5.** Mostra de onde saem os 91% (1). Publica sem inventar e sem expor (1). Separa quem não pôde de quem não quis (1). Protege a merenda e diz quem decide a regra (1). Trata a posse do dado como convite, e não como preenchimento (1). Quem acusa as nove escolas de fraude fica com 2, no máximo.
:::

## Um estudo pequeno que cabe em dois meses
**Pergunta.** Mostrar "não informou" no painel, em vez de zero, aumenta o envio no período seguinte? **Método.** Em um sistema de verdade com 20 ou mais unidades que enviam dados, sorteie metade para um painel que mostra a ausência com o motivo e metade para o painel de sempre, por dois meses. **Medida.** Dias com envio completo, e a parte de motivos informados. **Ameaças.** As unidades conversam entre si; vinte são poucas, e só um efeito grande aparece; e a novidade do quadro pode passar. **Ética.** Avise todas antes, não use o resultado para punir e combine como parar se alguém for exposto.

# lembrar
## O que ainda está em aberto
::: aberto Dono de dado melhora o dado?
Quase todo guia manda nomear um dono. Não encontramos, nesta busca, um experimento que sorteasse conjuntos de dados com e sem dono e medisse a qualidade depois. **Como investigar:** em uma organização que vai nomear donos aos poucos, sorteie a ordem e compare os defeitos dos que já têm com os dos que ainda não têm. **Ameaça:** nomear costuma vir junto com atenção da chefia. **O que mudaria esta aula:** ver que o ganho some quando o nome entra sem tempo reservado.
:::

::: aberto O que as pessoas dizem e o que fazem
Os motivos da recusa em Tedersoo são declarados. A ocultação medida na metanálise de Zhang também é, por questionário [@tedersoo2021; @zhang2025]. Registros de pedidos e respostas em equipes, lidos com consentimento, diriam mais. Ninguém gosta de responder que esconde.
:::

::: aberto Quanta incerteza um painel aguenta mostrar?
A faixa de 3,1% a 31,9% é honesta e quase inútil para decidir. A de 5,2% a 6,4% serve. Entre as duas há um ponto em que a pessoa deixa de ler a faixa e volta a pedir "o número". Onde ele fica, e se a forma do desenho o desloca, é uma pergunta aberta para quem trabalha com [aula:painel].
:::

## Para a segunda-feira
- Diante de dois números, desenhe a escada entre eles antes de procurar o erro.
- Dê a cada linha um destino com nome, e a cada destino uma pessoa e um dia.
- Procure `coalesce(…, 0)` nas suas consultas. Em cada um, pergunte quem ganha com aquele zero.
- Abra o contrato e veja os nomes no campo "dona". Pergunte a uma dessas pessoas se ela sabe.
- Antes de cobrar um dado, vá ver como ele é medido. Leve a pergunta, e não a cobrança.
