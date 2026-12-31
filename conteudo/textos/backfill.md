# ideia
## Três motivos para refazer, e cada um pede outra coisa
"Roda de novo" é uma frase curta para três pedidos diferentes. Refazer um período passado, o **backfill**, pode querer dizer:

| Motivo | O que estava errado | O que muda na nova rodada |
|---|---|---|
| Nunca rodou | faltava a tarefa, ou ela caiu | nada: mesma regra, mesma entrada |
| Rodou errado | a entrada chegou torta, ou a carga repetiu | a entrada |
| A regra mudou | nada estava errado na época | a regra |

O primeiro caso preenche um buraco. Os outros dois **trocam uma resposta que alguém já leu**. A primeira passada ensinou a parte mecânica, que serve aos três: trocar o período inteiro, na mesma transação. Esta aula pergunta quando essa mecânica falha, até onde a troca precisa ir, como provar que ficou certo, e o que se deve a quem usou o número antigo.

## Idempotente, determinista e comutativa não são sinônimos
::: definicao Quatro propriedades de uma tarefa
Seja $T$ a tarefa e $R$ o estado do destino.
**Idempotente:** $T(T(R)) = T(R)$. Rodar duas vezes deixa o destino como rodar uma.
**Determinista:** mesma entrada, mesma saída.
**Comutativa com $U$:** $T(U(R)) = U(T(R))$. A ordem entre as duas não importa.
**Reproduzível:** daqui a dois anos, dá para montar a mesma entrada e a mesma regra.
:::

Elas se separam com facilidade. Somar 75 ao total é determinista e não é idempotente. Gravar "a cotação de agora" no dia 3 pode ser idempotente dentro do mesmo minuto e não é reproduzível amanhã. Trocar o dia 3 e trocar o dia 4 comutam. Calcular o estoque do dia 3 e o do dia 4, em que um parte do outro, não.

G. Ramalingam e Kapil Vaswani, da Microsoft Research, deram uma definição formal para sistemas em que o processo cai e a mensagem se repete. O programa é idempotente se tudo o que se vê de fora em uma execução com quedas e repetições poderia ter sido visto em uma sem elas [@ramalingam2013, p. 252]. A definição olha para o que **sai**, e é por isso que o e-mail da primeira passada quebra a propriedade mesmo com a tabela perfeita. Eles mostram também o que se ganha: idempotência com nova tentativa equivale a um fluxo tolerante a falhas, sem um coordenador central [@ramalingam2013, p. 249].

## O que fica nas aulas vizinhas
- Buscar todo dia o que mudou, com sobreposição: [aula:incremental].
- Dividir uma transformação em janelas, com a ferramenta: [aula:microbatch].
- Desenhar a sequência de tarefas e as novas tentativas: [aula:dag] e [aula:antidag].
- Copiar um banco inteiro e retomar de onde parou: [aula:migrarbanco].
- Repetir comandos em sistemas distribuídos: [aula:entrega].

# imagine
## O quadro branco acerta no gesto e esconde três coisas
A comparação acerta no essencial: apaga-se a faixa inteira e escreve-se a faixa inteira. Quem é interrompida recomeça sem medo.

**O quadro tem uma caneta só.** Duas pessoas que decidem consertar a terça ao mesmo tempo se esbarram e conversam. Dois programas não se esbarram. A próxima parte mostra os dois terminando com sucesso e a terça em dobro.

**A faixa de terça não depende da de segunda.** Se o quadro mostrasse "arroz que sobrou", mudar a terça obrigaria a refazer quarta, quinta e sexta.

**Ninguém fotografou o quadro.** Alguém pode ter visto a terça errada, anotado e comprado pão com base nela. Apagar a faixa conserta o quadro e não avisa essa pessoa. É a cena desta aula.

# preveja
## Duas pessoas consertam o mesmo dia
A tarefa da primeira passada é idempotente: rodar duas vezes, uma depois da outra, dá 75. Agora imagine duas pessoas de plantão, cada uma na sua casa, que veem o mesmo alarme e rodam a correção **ao mesmo tempo**. Cada uma usa `BEGIN`, `DELETE`, `INSERT` e `COMMIT`. Quanto dá o dia 3?

Fizemos o teste com o dia já preenchido e com o dia vazio, em três sistemas na nossa máquina:

| Sistema e configuração | O dia já tinha linhas | O dia estava vazio |
|---|---|---|
| PostgreSQL 18.7, de fábrica (`read committed`) | **150, em dobro** | **150, em dobro** |
| PostgreSQL, `repeatable read` | a segunda recebe erro; 75 | **150, em dobro** |
| PostgreSQL, `serializable` | a segunda recebe erro; 75 | a segunda recebe erro; 75 |
| DuckDB 2.0.1 | a segunda recebe erro; 75 | **em dobro** |
| tabela Delta, com delta-rs 1.7.0 | a segunda recebe erro; 75 | a segunda recebe erro; 75 |

A primeira linha surpreende muita gente. As duas transações confirmaram, sem aviso, e o dia dobrou. Acompanhe a segunda pessoa. O `DELETE` dela espera a primeira terminar. Quando acorda, as linhas velhas que ele tinha encontrado já não existem, e as novas ele não vê, porque nesse nível um comando só encontra o que estava confirmado **quando ele começou** [@pgiso]. Apaga zero linhas. Em seguida, insere as suas.

O dia vazio é o caso mais traiçoeiro. Não há linha a disputar, então ninguém esbarra em ninguém. E dia vazio é o caso típico do backfill: o período que nunca rodou.

```svg alt="Duas colunas no tempo. A pessoa 1 apaga 2 linhas, grava 2 e confirma. O DELETE da pessoa 2 espera, acorda, apaga zero e grava mais 2. O dia fica com 4 linhas e 150 refeições" legenda="Leia de cima para baixo. A segunda pessoa esperou, como deveria, e mesmo assim não viu as linhas novas."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="105" y="28" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">pessoa 1</text><text x="295" y="28" fill="#f472b6" font-size="17" text-anchor="middle" font-weight="700">pessoa 2</text><path d="M105 38V262M295 38V262" stroke="#4b5b6e" stroke-width="2"/><rect x="23" y="48" width="164" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="105" y="70" fill="#e6edf3" font-size="15" text-anchor="middle">apaga 2 linhas</text><rect x="213" y="72" width="164" height="34" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" stroke-dasharray="6 4"/><text x="295" y="94" fill="#e6edf3" font-size="15" text-anchor="middle">DELETE espera…</text><rect x="23" y="100" width="164" height="34" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="105" y="122" fill="#e6edf3" font-size="15" text-anchor="middle">grava 2 linhas</text><rect x="23" y="148" width="164" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="105" y="170" fill="#e6edf3" font-size="15" text-anchor="middle">COMMIT</text><rect x="213" y="166" width="164" height="34" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="295" y="188" fill="#e6edf3" font-size="15" text-anchor="middle">acorda, apaga 0</text><rect x="213" y="212" width="164" height="34" rx="6" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="295" y="234" fill="#e6edf3" font-size="15" text-anchor="middle">grava mais 2</text><text x="200" y="292" fill="#fb8b8b" font-size="17" text-anchor="middle" font-weight="700">dia 3: 4 linhas, 150 refeições</text><text x="200" y="316" fill="#a9b7c6" font-size="15" text-anchor="middle">nenhum erro na tela</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="4s" repeatCount="indefinite" path="M105 38V262"/></circle><circle class="pulso" r="5" fill="#f472b6"><animateMotion dur="4s" repeatCount="indefinite" path="M295 38V262"/></circle></svg>
```

Idempotência é uma promessa sobre rodadas **em sequência**. Para rodadas ao mesmo tempo, é preciso mais uma peça. Qualquer uma destas resolve:

- **Uma chave única** no destino, por dia e identificador. No nosso teste, a segunda pessoa recebeu `duplicate key value` e o dia ficou em 75. Funciona se a linha tiver uma chave de verdade.
- **Uma trava com o nome do período**, pedida antes do `DELETE`. Com `pg_advisory_xact_lock(20260303)`, a segunda esperou, apagou as duas linhas novas e gravou as mesmas: 75. O manual avisa que o banco não obriga ninguém a pedir a trava [@pglock]; quem esquecer passa por fora. E ela depende do nível: em `repeatable read`, com o dia vazio, a segunda esperou pela trava e mesmo assim dobrou o dia, porque a foto dela foi tirada antes da espera.
- **Um nível que recuse**, com nova tentativa no programa.

## "Se a tarefa ficou verde, o dia foi refeito"
O orquestrador do Airflow oferece três comportamentos para um backfill: criar somente as execuções que faltam, refazer também as que falharam, ou refazer todas [@airflowbackfill]. Se o dia 3 rodou "com sucesso" e gravou 7 no lugar de 75, os dois primeiros **pulam** o dia 3. O pedido termina verde, e o erro continua lá.

Sucesso, para o orquestrador, quer dizer que o programa terminou. Quando o motivo é "rodou errado" ou "a regra mudou", é o terceiro que você precisa. O ensaio, que lista as datas sem rodar nada, custa um minuto [@airflowbackfill]. Leia a lista antes de apertar o botão.

# rodar
## A troca só é segura se tudo o que entra cabe no que saiu
A primeira passada avisou que o filtro do `DELETE` e o do `INSERT` precisam ser iguais. Isso ainda não é suficiente. Falta uma condição sobre a **saída**.

::: teorema Quando trocar um período é idempotente
A tarefa apaga do destino $R$ as linhas que cumprem a condição $p$ e acrescenta a saída $O$, que não depende de $R$. Se toda linha de $O$ cumpre $p$, rodar de novo não muda nada. Se $k$ linhas de $O$ não cumprem $p$, cada rodada extra acrescenta outra cópia dessas $k$ linhas.
:::
::: demonstracao
Escreva $R \setminus p$ para o que sobra depois de apagar. Uma rodada dá $R_1 = (R \setminus p) + O$, contando repetições.

*Todas cumprem.* A segunda rodada apaga de $R_1$ as linhas que cumprem $p$. São exatamente as de $O$, porque em $R \setminus p$ não sobrou nenhuma. Restam $R \setminus p$, e somar $O$ devolve $R_1$.

*Algumas não cumprem.* Chame de $F$ as $k$ linhas de fora. A segunda rodada apaga só as de dentro. Resta $(R \setminus p) + F$, e somar $O$ dá $R_1 + F$. Cada rodada repete o passo.
:::

Como uma linha de fora aparece? Quase sempre por uma mudança de regra que mexe na **data**. O programa refaz o dia 3 depois que a casa decidiu contar no dia seguinte as refeições servidas a partir das 22h.

```python rodar
from collections import Counter

# (id, dia gravado na bronze, hora, refeições)
bronze = [(3, 3, 10, 50), (4, 3, 23, 25)]


def regra(linha):
    numero, dia, hora, refeicoes = linha
    vira = hora >= 22  # a regra nova: depois das 22h conta no dia seguinte
    return (numero, dia + 1 if vira else dia, refeicoes)


def refazer(silver, dia, vigia):
    saida = [regra(b) for b in bronze if b[1] == dia]
    fora = [s for s in saida if s[1] != dia]
    if vigia and fora:
        raise ValueError(f"fora do dia {dia}: {fora}")
    return [s for s in silver if s[1] != dia] + saida


silver = []
for rodada in (1, 2, 3):
    silver = refazer(silver, 3, vigia=False)
    print("rodada", rodada, dict(Counter(silver)))
try:
    refazer([], 3, vigia=True)
except ValueError as erro:
    print("com vigia:", erro)
```

A tarefa lê o dia 3, apaga o dia 3 e grava uma linha no dia 4. A cada rodada, o dia 4 ganha outra cópia, e quem confere o dia 3 vê tudo certo. Troca de fuso horário produz o mesmo defeito.

O vigia de duas linhas no fim do programa é o conserto mais barato desta aula. Algumas ferramentas já o trazem: ao trocar parte de uma tabela Delta com um predicado, a gravação **falha** se alguma linha nova não o cumpre [@deltars]. Testamos, e ela recusou. Se a sua ferramenta não faz isso, escreva o vigia. Depois decida a regra: alargar o período trocado para os dias 3 e 4, ou escolher a data que não muda para dividir o trabalho.

## Atualizar linha a linha não é trocar o período
Há quem refaça com `MERGE`: atualiza quem existe, insere quem falta. Parece a mesma coisa. A diferença aparece quando a correção **retira** uma linha. O registro 9 foi lançado por engano no dia 3 e não existe mais na bronze:

```sql rodar
CREATE TABLE silver (dia INT, id INT, refeicoes INT);
INSERT INTO silver VALUES (3, 3, 5), (3, 4, 2), (3, 9, 8);
CREATE TABLE refeito AS SELECT * FROM (VALUES
  (3, 3, 50), (3, 4, 25)) AS t(dia, id, refeicoes);

CREATE TABLE por_merge AS FROM silver;
MERGE INTO por_merge AS t USING refeito AS s
  ON t.dia = s.dia AND t.id = s.id
WHEN MATCHED THEN UPDATE SET refeicoes = s.refeicoes
WHEN NOT MATCHED THEN INSERT;

CREATE TABLE por_troca AS FROM silver;
DELETE FROM por_troca WHERE dia = 3;
INSERT INTO por_troca FROM refeito;

SELECT 'merge' AS jeito, count(*) AS linhas,
       sum(refeicoes) AS refeicoes FROM por_merge
UNION ALL
SELECT 'troca', count(*), sum(refeicoes) FROM por_troca
ORDER BY jeito;
```

O `MERGE` não encontra a linha 9 entre as novas e a deixa em paz. Sobra um fantasma de 8 refeições. Ele é idempotente: rode dez vezes, e o fantasma continua, sempre igual. **Idempotência não garante que o resultado está certo.** Garante que insistir não piora.

Confira o que a sua ferramenta faz por baixo. A documentação do dbt, lida em 30/12/2026, descreve o processamento em janelas como troca do lote inteiro e lista o mecanismo de cada banco: para o Redshift e o Snowflake, apagar e inserir; para o PostgreSQL, `merge`, que atualiza ou insere [@dbtmicro]. A mesma página afirma que reprocessar dá sempre a mesma tabela para a mesma entrada. Quando a entrada **perdeu** uma linha, a pergunta que falta é o que acontece com ela. Não testamos o dbt. Teste você, com uma linha retirada, antes de confiar.

## Dias que se ignoram podem ser refeitos em qualquer ordem
::: teorema Períodos separados comutam
Sejam $T_a$ e $T_b$ duas trocas de períodos sem linha em comum. Se a saída de cada uma cabe no seu período e nenhuma lê o destino, então $T_a(T_b(R)) = T_b(T_a(R))$.
:::
::: demonstracao
$T_b$ não apaga nem grava nada no período $a$, e vice-versa. Nas duas ordens, o período $a$ termina com $O_a$, o período $b$ com $O_b$, e o resto fica como estava.
:::

Disso saem três liberdades. Rodar vários dias ao mesmo tempo. Parar na sexta e continuar na segunda. E começar pelos dias mais recentes, que o Airflow aceita como opção [@airflowbackfill]: quem usa o painel costuma olhar a semana passada antes de maio.

A hipótese "nenhuma lê o destino" é a que mais se quebra. O saldo de hoje é o saldo de **ontem** mais o que entrou. Refazer maio com o saldo de abril ainda errado grava maio errado, com cara de novo. Uma cadeia assim anda em fila, do mais antigo para o mais novo, um dia por vez. Se isso custa caro, guarde os acontecimentos e recalcule o saldo a partir deles. O preço de cada forma está em [aula:fato].

# linhas
## Linha 2: a data é só uma das entradas
A primeira passada tirou o `current_date` da consulta, porque a data precisa vir de fora. O mesmo cuidado vale para tudo o que a tarefa consulta e que muda com o tempo: a tabela de preços, a lista de unidades, o modelo que classifica, a própria versão do programa.

Março teve mil refeições, e a prefeitura pagava 8 reais por refeição. Hoje paga 10. Descobriu-se que 60 foram lançadas em dobro. Quanto vale março?

```python rodar
vendas = {"março": 1000}  # refeições servidas
preco = {"em março": 8, "hoje": 10}
regra = {
    "de março": lambda n: n,
    "corrigida": lambda n: n - 60,  # tira 60 lançadas em dobro
}

print(f"{'conta':<12}{'preço em março':>15}{'preço de hoje':>15}")
for nome, conta in regra.items():
    linha = [conta(vendas["março"]) * p for p in preco.values()]
    print(f"{nome:<12}{linha[0]:>15}{linha[1]:>15}")
```

São quatro números, e três deles aparecem em reuniões de verdade. **8.000** é o que foi publicado. **7.520** é março corrigido, com o preço de março. **9.400** é o que sai de quem conserta a regra e junta com a tabela de preços de hoje, sem perceber. Ele tem a regra certa e a entrada errada. O número publicado **sobe** 1.400 reais, quando o conserto verdadeiro era descer 480.

O defeito tem endereço. A consulta filtra as vendas por data e **não** filtra a tabela de preços. A documentação do dbt mostra o mesmo desenho em um exemplo: a tabela de acessos é cortada pelo período, e a de clientes, que não tem coluna de tempo declarada, entra inteira, como está hoje [@dbtmicro]. Muitas vezes é o que se quer. Precisa ser escolha.

::: definicao Receita de um reprocesso
Quatro itens escritos **antes** de rodar: o período; a versão do programa; a data em que cada tabela auxiliar deve ser lida; e o motivo, entre os três da primeira seção. Com os quatro, outra pessoa refaz a sua rodada e chega ao mesmo número. Sem o terceiro, talvez nem você.
:::

Guardar a história de preços e unidades é assunto de [aula:scd]. Guardar a versão antiga de uma tabela inteira, de [aula:viagem].

## Linha 10: até onde o conserto de um dia se espalha
A primeira passada mostrou os dias vizinhos parados, e ali eles não mudavam mesmo. Uma **média de sete dias** é outra história. O dia 3 entra na média dos dias 3 a 9. E um alerta que olha três médias seguidas alcança o dia 11.

::: teorema O alcance soma as janelas
Uma cadeia de tabelas $t_1, t_2, \dots, t_m$ parte de uma tabela corrigida no dia $d$. O dia $x$ de $t_i$ usa a tabela anterior nos dias $x - a_i$ até $x$. Então, em $t_m$, só podem mudar os dias de $d$ a $d + a_1 + a_2 + \dots + a_m$.
:::
::: demonstracao
Por indução. Antes da primeira tabela, só o dia $d$ mudou. Suponha que em $t_{i-1}$ só mudaram dias entre $d$ e $d + s$, com $s = a_1 + \dots + a_{i-1}$. O dia $x$ de $t_i$ só pode mudar se algum dia entre $x - a_i$ e $x$ mudou. Isso exige $x \ge d$ e $x - a_i \le d + s$, ou seja, $x \le d + s + a_i$.
:::

```python rodar
# de onde lê, quantos dias antes usa (None = todos os anteriores)
le = {
    "silver": [],
    "por dia": [("silver", 0)],
    "média de 7 dias": [("por dia", 6)],
    "alerta de 3 dias": [("média de 7 dias", 2)],
    "saldo de estoque": [("por dia", None)],
}
HOJE = 30


def alcance(corrigidos):
    refazer = {"silver": set(corrigidos)}
    for tabela, fontes in le.items():
        if tabela == "silver":
            continue
        dias = set()
        for fonte, atras in fontes:
            for d in refazer[fonte]:
                fim = HOJE if atras is None else min(HOJE, d + atras)
                dias |= set(range(d, fim + 1))
        refazer[tabela] = dias
    return refazer


for tabela, dias in alcance({3}).items():
    print(f"{tabela:<17} dias {min(dias)} a {max(dias)}: {len(dias)}")
```

A última linha é a que decide o tamanho do trabalho. Um acumulado usa **todos** os dias anteriores, e o conserto do dia 3 atinge tudo até hoje. Se a sua cadeia tem um acumulado no meio, corrigir um dia de março em dezembro refaz nove meses do que vem depois dele.

```svg alt="Quatro fileiras de 30 dias. Com o dia 3 corrigido, a tabela por dia muda em 1 dia, a média de 7 dias em 7, o alerta em 9 e o saldo de estoque em 28" legenda="Cada quadrado é um dia, e os coloridos precisam ser refeitos. As janelas somam alguns dias; o acumulado leva tudo até hoje."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="24" y="32" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">por dia: 1 dia</text><rect x="24.0" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="35.8" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="47.6" y="42" width="10" height="20" rx="2" fill="#34d399"/><rect x="59.4" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="71.2" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="83.0" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="94.8" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="106.6" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="118.4" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="130.2" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="142.0" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="153.8" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="165.6" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="177.4" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="189.2" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="201.0" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="212.8" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="224.6" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="236.4" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="248.2" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="260.0" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="271.8" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="283.6" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="295.4" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="307.2" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="319.0" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="330.8" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="342.6" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="354.4" y="42" width="10" height="20" rx="2" fill="#26313f"/><rect x="366.2" y="42" width="10" height="20" rx="2" fill="#26313f"/><circle class="pulso" r="4" fill="#e6edf3"><animateMotion dur="3.6s" repeatCount="indefinite" path="M53 52H53"/></circle><text x="24" y="92" fill="#6aaeff" font-size="15" text-anchor="start" font-weight="700">média de 7 dias: 7 dias</text><rect x="24.0" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="35.8" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="47.6" y="102" width="10" height="20" rx="2" fill="#6aaeff"/><rect x="59.4" y="102" width="10" height="20" rx="2" fill="#6aaeff"/><rect x="71.2" y="102" width="10" height="20" rx="2" fill="#6aaeff"/><rect x="83.0" y="102" width="10" height="20" rx="2" fill="#6aaeff"/><rect x="94.8" y="102" width="10" height="20" rx="2" fill="#6aaeff"/><rect x="106.6" y="102" width="10" height="20" rx="2" fill="#6aaeff"/><rect x="118.4" y="102" width="10" height="20" rx="2" fill="#6aaeff"/><rect x="130.2" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="142.0" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="153.8" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="165.6" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="177.4" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="189.2" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="201.0" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="212.8" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="224.6" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="236.4" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="248.2" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="260.0" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="271.8" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="283.6" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="295.4" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="307.2" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="319.0" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="330.8" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="342.6" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="354.4" y="102" width="10" height="20" rx="2" fill="#26313f"/><rect x="366.2" y="102" width="10" height="20" rx="2" fill="#26313f"/><circle class="pulso" r="4" fill="#e6edf3"><animateMotion dur="3.6s" repeatCount="indefinite" path="M53 112H123"/></circle><text x="24" y="152" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">alerta de 3 dias: 9 dias</text><rect x="24.0" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="35.8" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="47.6" y="162" width="10" height="20" rx="2" fill="#facc15"/><rect x="59.4" y="162" width="10" height="20" rx="2" fill="#facc15"/><rect x="71.2" y="162" width="10" height="20" rx="2" fill="#facc15"/><rect x="83.0" y="162" width="10" height="20" rx="2" fill="#facc15"/><rect x="94.8" y="162" width="10" height="20" rx="2" fill="#facc15"/><rect x="106.6" y="162" width="10" height="20" rx="2" fill="#facc15"/><rect x="118.4" y="162" width="10" height="20" rx="2" fill="#facc15"/><rect x="130.2" y="162" width="10" height="20" rx="2" fill="#facc15"/><rect x="142.0" y="162" width="10" height="20" rx="2" fill="#facc15"/><rect x="153.8" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="165.6" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="177.4" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="189.2" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="201.0" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="212.8" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="224.6" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="236.4" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="248.2" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="260.0" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="271.8" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="283.6" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="295.4" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="307.2" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="319.0" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="330.8" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="342.6" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="354.4" y="162" width="10" height="20" rx="2" fill="#26313f"/><rect x="366.2" y="162" width="10" height="20" rx="2" fill="#26313f"/><circle class="pulso" r="4" fill="#e6edf3"><animateMotion dur="3.6s" repeatCount="indefinite" path="M53 172H147"/></circle><text x="24" y="212" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">saldo de estoque: 28 dias</text><rect x="24.0" y="222" width="10" height="20" rx="2" fill="#26313f"/><rect x="35.8" y="222" width="10" height="20" rx="2" fill="#26313f"/><rect x="47.6" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="59.4" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="71.2" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="83.0" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="94.8" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="106.6" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="118.4" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="130.2" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="142.0" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="153.8" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="165.6" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="177.4" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="189.2" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="201.0" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="212.8" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="224.6" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="236.4" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="248.2" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="260.0" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="271.8" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="283.6" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="295.4" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="307.2" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="319.0" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="330.8" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="342.6" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="354.4" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><rect x="366.2" y="222" width="10" height="20" rx="2" fill="#fb8b8b"/><circle class="pulso" r="4" fill="#e6edf3"><animateMotion dur="3.6s" repeatCount="indefinite" path="M53 232H371"/></circle><text x="24" y="276" fill="#a9b7c6" font-size="15" text-anchor="start">dia 1</text><text x="376" y="276" fill="#a9b7c6" font-size="15" text-anchor="end">dia 30</text><text x="200" y="276" fill="#e6edf3" font-size="15" text-anchor="middle">corrigido: dia 3</text></svg>
```

O conjunto certo de dias é este ou maior. Menor deixa a média de quinta discordando da tabela de que ela saiu. Quando a correção **muda uma linha de dia**, há dois dias de partida, o velho e o novo; a prova está em [aula:projeto8].

## Quantas noites, e à custa de quem
Refazer 90 dias disputa máquina com a carga de hoje. Se a noite comporta $c$ dias de trabalho e um deles é o de sempre, sobram $c - 1$ para o atraso, e a conta é $90/(c-1)$. Com 4 por noite, 30 noites. Com 8, 13. A mesma fórmula aparece quando uma cópia tenta alcançar a origem, em [aula:migrarbanco].

O detalhe que estraga o plano está na documentação do Airflow: depois que as execuções do backfill começam, o agendador **não** lhes dá prioridade menor que às outras. O limite de execuções ao mesmo tempo é o principal controle que você tem [@airflowbackfill]. Quem dispara 90 dias sem limite descobre às 7h que o relatório de hoje ficou na fila atrás de fevereiro.

E se cair no meio? Wilburt Labio e colegas mostraram em 2000 que retomar de onde parou, em vez de refazer a carga inteira, chegou a reduzir em dez vezes o tempo de recuperação, usando só propriedades gerais das transformações [@labio2000]. Lemos o resumo. No backfill em pedaços, essa retomada vem quase de graça: a lista de dias prontos é o ponto de parada, porque cada dia é uma troca completa.

Comece por um dia. Depois sete. Só então o resto. E pergunte à dona da origem em que horário ela aceita ser lida, com o volume na mão.

# quebre
## Quatro provas, e o que cada uma deixa passar
O dia foi refeito. Como mostrar que está certo? Francisco Matias descreveu, em sua dissertação na Universidade de Évora, um **teste de reprocessamento** usado antes de levar cargas à produção: carregar o mês, guardar uma cópia, carregar o mesmo mês outra vez e comparar [@matias2008, p. 69-70]. É raro ver esse teste escrito, e vale adotá-lo hoje.

O texto define o acerto como "o mesmo número de registos". A execução dele faz mais do que a definição: subtrai uma tabela da outra nos dois sentidos, conta as linhas dos dois lados e ainda procura duplicadas [@matias2008, p. 69-70, 89]. A cautela tem motivo. O programa compara três linhas certas com duas versões estragadas. Zero quer dizer "não viu diferença".

```sql rodar
CREATE TABLE certa AS SELECT * FROM (VALUES
  ('Ana', 1), ('Beto', 2), ('Beto', 2)) AS t(quem, pratos);
CREATE TABLE em_dobro AS FROM certa UNION ALL FROM certa;
CREATE TABLE trocada AS SELECT * FROM (VALUES
  ('Ana', 1), ('Ana', 1), ('Beto', 2)) AS t(quem, pratos);

SELECT caso,
  linhas - (SELECT count(*) FROM certa) AS contagem,
  conjunto AS com_except, lista AS com_except_all
FROM (
  SELECT 'em dobro' AS caso,
    (SELECT count(*) FROM em_dobro) AS linhas,
    (SELECT count(*) FROM (FROM em_dobro EXCEPT FROM certa))
      + (SELECT count(*) FROM (FROM certa EXCEPT FROM em_dobro))
      AS conjunto,
    (SELECT count(*) FROM (FROM em_dobro EXCEPT ALL FROM certa))
      AS lista
  UNION ALL
  SELECT 'trocada', (SELECT count(*) FROM trocada),
    (SELECT count(*) FROM (FROM trocada EXCEPT FROM certa))
      + (SELECT count(*) FROM (FROM certa EXCEPT FROM trocada)),
    (SELECT count(*) FROM (FROM trocada EXCEPT ALL FROM certa))
      + (SELECT count(*) FROM (FROM certa EXCEPT ALL FROM trocada))
) ORDER BY caso;
```

Na versão em dobro, o `EXCEPT` comum não viu nada: ele compara **conjuntos**, e em um conjunto a repetição não existe. Na trocada, Ana aparece duas vezes e Beto uma, quando era o contrário. A contagem bate, o `EXCEPT` se cala, e o prato foi para a pessoa errada. Só o `EXCEPT ALL`, que conta repetições, percebeu os dois. A subtração do Oracle que a dissertação usa é a de conjuntos, e por isso a contagem ao lado dela não era exagero.

Falta a quarta prova. Todas as três comparam o destino com **outra tabela sua**. Se a regra está errada, as duas concordam no erro. A quarta compara com algo de fora: a nota assinada pela cozinha, o extrato, a contagem de pratos.

## Mostrar antes de publicar
Há duas maneiras de trocar um período. Na primeira passada, tudo acontece em uma transação, e quem consulta vê o antes ou o depois. O livro de operações do Google descreve outra, em dois tempos: gravar as mudanças em um lugar temporário, deixar uma verificação separada examiná-las, e só depois aplicá-las [@googledados].

O segundo jeito custa espaço e uma etapa a mais. Compra uma coisa que a transação não dá: **uma pessoa pode olhar a diferença antes de ela existir para os outros**. Para um dia que nunca rodou, a transação é suficiente. Para um mês que a diretoria já leu, a diferença é o assunto da reunião, e precisa estar pronta antes.

## O que a transação não desfaz
A tabela volta atrás. O e-mail, o pagamento e o pedido ao fornecedor, não. Ramalingam e Vaswani descrevem uma receita geral: dar um identificador único a cada execução pedida, numerar os passos, e gravar, **junto com o efeito**, que o passo já aconteceu, com o valor que ele devolveu. Antes de cada passo, o programa olha se já foi feito [@ramalingam2013, p. 253].

Para um backfill, a pergunta difícil é qual identificador usar. Se for "relatório de 3 de março", o e-mail sai uma vez na vida, e ninguém recebe o número corrigido. Se for "rodada 5821", sai um e-mail para cada um dos 90 dias refeitos. O que costuma servir é **período e versão**: "3 de março, revisão 2". E, no reprocesso de muitos dias, os avisos automáticos ficam desligados, e uma pessoa manda um só.

## Março já estava assinado
A Rede Panela Aberta, as pessoas e os números são inventados.

A rede tem nove cozinhas comunitárias, e a prefeitura paga 8 reais por refeição servida. Em 6 de abril, Quitéria, que cuida das contas, assinou março: 1.000 refeições na cozinha da Vila Nova, 8.000 reais. Em maio, Samuel, que cuida dos dados, acha um erro. Em 12 de março a carga caiu, ele a rodou de novo, e 60 refeições entraram em dobro. Faltam também 45 da cozinha do Morro Alto, cuja planilha chegou depois do fechamento.

Samuel sabe refazer março em quatro minutos, e quer fazer isso na sexta à noite, "quando ninguém está olhando". Não é má-fé. Na última vez em que um número mudou de dia, ele passou a manhã respondendo mensagens. Quitéria descobre antes, porque ele pergunta de passagem se ela ainda usa a tabela de março. "Março está fechado. Ninguém mexe em março."

### Os dois têm um instituto inteiro do seu lado
O IBGE publica a sua política de revisão, e ela dá razão a cada um deles, em casos diferentes.

A **favor de Samuel**: números de várias pesquisas saem como preliminares e são revistos quando chega informação nova, como um dado tardio. O número revisto substitui o anterior, que perde a validade [@ibge2018, p. 10, 12]. É o caso das 45 refeições do Morro Alto.

A **favor de Quitéria**: os índices de preços usados para corrigir contratos, como o IPCA, **não são revisados**, para dar segurança jurídica a quem assinou com base neles [@ibge2018, p. 17]. A prestação de contas de março é usada assim: a prefeitura pagou por ela.

A política ainda separa duas coisas que Samuel ia juntar em um comando. **Revisão** é informação que não existia na primeira divulgação. **Erro de divulgação** é um defeito de tratamento que, se visto antes, teria sido corrigido, e segue outro procedimento [@ibge2018, p. 10-11]. As 45 são revisão. As 60 são erro, e o erro foi dele.

```svg alt="Dois cartões. Março assinado, de 6 de abril, com cadeado. Março revisto, com menos 480 de erro da carga e mais 360 de dado tardio, diferença de menos 120, que segue por uma seta para o acerto na conta de maio" legenda="À esquerda, o que foi prometido. À direita, o que se sabe hoje. A diferença anda para a frente, com os dois motivos escritos."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="16" y="20" width="172" height="150" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><rect x="212" y="20" width="172" height="150" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="102" y="48" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">março assinado</text><text x="102" y="76" fill="#e6edf3" font-size="15" text-anchor="middle">6 de abril</text><rect x="84" y="108" width="36" height="28" rx="4" fill="#facc15"/><path d="M91 108v-8a11 11 0 0 1 22 0v8" fill="none" stroke="#facc15" stroke-width="4"/><text x="102" y="158" fill="#a9b7c6" font-size="15" text-anchor="middle">ninguém altera</text><text x="298" y="48" fill="#34d399" font-size="17" text-anchor="middle" font-weight="700">março revisto</text><text x="224" y="80" fill="#e6edf3" font-size="15" text-anchor="start">erro da carga</text><text x="374" y="80" fill="#fb8b8b" font-size="16" text-anchor="end" font-weight="700">−480</text><text x="224" y="108" fill="#e6edf3" font-size="15" text-anchor="start">dado tardio</text><text x="374" y="108" fill="#34d399" font-size="16" text-anchor="end" font-weight="700">+360</text><path d="M224 120H374" stroke="#4b5b6e" stroke-width="2"/><text x="224" y="144" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">diferença</text><text x="374" y="144" fill="#facc15" font-size="17" text-anchor="end" font-weight="700">−120</text><path d="M298 172V206H200" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M208 199l-10 7l10 7" fill="none" stroke="#facc15" stroke-width="2.5"/><rect x="16" y="188" width="180" height="38" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="106" y="212" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">acerto em maio</text><text x="200" y="254" fill="#a9b7c6" font-size="15" text-anchor="middle">valores em reais, inventados</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M298 172V206H200"/></circle></svg>
```

### Três caminhos, e quem paga cada um
**Refazer em silêncio.** O dado fica certo na sexta. Na segunda, Quitéria tem um documento assinado que a própria rede não consegue reproduzir. Se a prefeitura pedir a conferência, ela descobre na frente deles.

**Deixar março como está.** A conta assinada fica de pé. A rede guarda 480 reais que sabe não serem seus, e o Morro Alto fica sem 360 que são. Daqui a um ano, quem somar os dias não chegará ao total, e ninguém lembrará o motivo.

**Guardar os dois, com nome.** *Março assinado* vira uma versão que ninguém altera, com a data de 6 de abril. *Março revisto* é o que os painéis mostram, com duas linhas de explicação, uma para cada causa. A diferença, 480 para menos e 360 para mais, entra na prestação de maio como acerto de março, e a prefeitura recebe o aviso antes.

Quitéria e Samuel levaram o terceiro a Rosane, que dirige a rede. O preço apareceu depressa. Jandira, que coordena a Vila Nova, já tinha gastado os 480, e a cozinha dela aparece no aviso como a do erro, sem ter errado nada. Samuel teve de escrever "a carga foi rodada duas vezes por mim". E todo relatório de março passa a ter de dizer **qual** março.

Jandira pediu uma mudança na frase: em vez de "a Vila Nova informou 60 refeições a mais", "o sistema contou 60 refeições da Vila Nova duas vezes". São fatos diferentes, e só a segunda versão é verdadeira.

### Anunciar uma correção custa confiança?
Era o medo de Samuel, e também o de Quitéria. Ana Galvão, James Mitchell e Johnny Runge estudaram algo próximo, com cerca de 3 mil pessoas no Reino Unido, sorteadas em seis grupos. Cada grupo leu a notícia do crescimento da economia de um jeito: como de costume ou com um aviso de que o número é incerto. Mostrar a incerteza melhorou a compreensão de por que os números são revistos, e **não diminuiu** a confiança no instituto [@galvao2019, p. 5, 23-24].

O mesmo estudo traz a parte incômoda. No grupo que leu a notícia de costume, só metade atribuiu as revisões a informação nova. Para 31%, havia interesses por trás, e 10% apontaram erros do instituto [@galvao2019, p. 23]. Quem não explica a mudança deixa o motivo para a imaginação de quem lê.

Há um limite sério nessa ponte. O experimento trata de revisão esperada em estatística oficial, e não de alguém dizendo "eu errei". Sobre admitir o próprio erro há outra pesquisa, em [aula:corrigirfonte]. O que levamos daqui é mais modesto: avisar que o número pode mudar, **antes** de ele mudar, não parece custar confiança.

::: exercicio Escreva o aviso
Você é Samuel. Escreva o aviso de março para a prefeitura e as nove cozinhas, em até sete frases. As duas causas precisam estar lá. Jandira vai ler.
:::
::: solucao
Uma versão: "As contas de março da Rede Panela Aberta têm duas correções. O sistema contou duas vezes 60 refeições da Vila Nova, porque a carga de 12 de março foi repetida por mim; a cozinha informou o número certo. Além disso, 45 refeições do Morro Alto chegaram depois do fechamento e não tinham sido contadas. O total devido cai 120 reais: 480 para menos e 360 para mais. O documento assinado em 6 de abril não será alterado, e o acerto entra na prestação de maio. Os painéis passam a mostrar 'março revisto', com a data. A carga agora recusa um dia repetido; dúvidas, comigo, até sexta."

**Correção, de 0 a 5.** Separa o erro do dado que chegou tarde (1). Diz de quem foi o erro, sem deixar a cozinha como suspeita (1). Fecha a conta: $-480 + 360 = -120$ (1). Diz o que acontece com o documento assinado (1). Diz o que muda para não se repetir (1). Perde um ponto quem escreve só "ajustes técnicos".
:::

**Um degrau acima.** Uma principal nota que a palavra "fechado" queria dizer "assinado" para Quitéria e "carregado" para Samuel. Ela escreve uma página que separa os dois e fixa três regras: até quando um mês é preliminar, o que nunca se altera, e a partir de que valor uma correção pede aviso. Quem dirige vê outra coisa. Rosane cobrava o fechamento no quinto dia útil, e o Morro Alto sempre entregou no oitavo. Ela tinha escolhido, sem dizer, que todo mês nasceria incompleto. O prazo é dela para mudar, e a frase "março, preliminar até o dia 20" teria poupado quase toda a conversa.

# agora
## O roteiro de um reprocesso, em uma página
Preencha antes de rodar. O exemplo é o de março.

| Item | Resposta |
|---|---|
| Motivo | rodou errado (60) e entrada tardia (45) |
| Período pedido | 12 de março, Vila Nova; 1 a 31, Morro Alto |
| Alcance | totais por dia, médias até 6 de abril, acumulado do ano |
| Receita | regra de março; preços de março; planilhas recebidas até 14 de maio |
| Quem mais pode estar rodando | a carga da noite; pedir a trava do período |
| Efeitos fora da tabela | aviso semanal às cozinhas: desligado nesta rodada |
| Prova | `EXCEPT ALL` contra o cálculo separado; notas assinadas das duas cozinhas |
| Quem já usou o número | prefeitura, em 6 de abril; painel da direção |
| Quem autoriza publicar | Quitéria |
| Como voltar | versão de março guardada antes da troca |

Se a linha "quem já usou" ficar vazia, pergunte a mais uma pessoa. É a que menos vezes está vazia de verdade.

## Exercícios, da conta à banca
::: exercicio 1. Classifique
Para cada tarefa, diga se é idempotente, se é determinista e se dois dias podem trocar de ordem: (a) apagar o dia $d$ e gravar as vendas de $d$; (b) `UPDATE` que soma 1 a um contador; (c) gravar no dia $d$ o câmbio lido de um serviço no momento da rodada; (d) saldo de $d$ igual ao saldo de $d - 1$ mais as entradas de $d$, gravado por troca.
:::
::: solucao
(a) As três, se a entrada não muda e a saída cabe no dia. (b) Determinista, dado o valor atual; não idempotente; a ordem não importa, porque somas comutam. (c) Idempotente no gesto de gravar, e não no conteúdo: outra hora traz outro câmbio. Não é determinista nas entradas declaradas. Dias diferentes comutam. (d) Rodar o mesmo dia duas vezes dá o mesmo resultado se o dia anterior não mudou. Dias vizinhos **não** comutam: fazer $d$ antes de $d-1$ usa o saldo velho.
:::

::: exercicio 2. O alcance da sua cadeia
Uma tabela diária alimenta uma média de 28 dias, que alimenta uma comparação com 7 dias antes, que alimenta um alerta de 5 dias seguidos. O dia 10 de junho foi corrigido. Quais dias do alerta podem mudar? E se, no meio, houver um acumulado do ano?
:::
::: solucao
Os alcances são 27, 7 e 4. A soma é 38: de 10 de junho a 18 de julho. Para a comparação, o dia $x$ usa $x$ e $x - 7$, e o teorema usa a janela inteira; o resultado é um limite, e alguns dias do meio podem não mudar. Com um acumulado do ano, tudo até a data de hoje, ou até 31 de dezembro se o acumulado zera. A partir de janeiro, só o que passar pelas janelas seguintes.
:::

::: exercicio 3. Ache o furo
Uma colega escreveu: "apago onde `dia_carga = 3`, gravo onde `dia_evento = 3`. Testei duas vezes, e o total ficou igual." Que dado de teste mostraria o problema? O que acontece na terceira rodada?
:::
::: solucao
Um evento do dia 3 carregado no dia 4, com atraso. Ele é gravado com `dia_carga = 4`, se a coluna guarda a carga original, e não é apagado na rodada seguinte. Pelo teorema da troca, cada rodada extra acrescenta uma cópia. Se o teste dela só tinha eventos carregados no próprio dia, as duas condições escolhiam as mesmas linhas. O conserto é usar a mesma coluna nos dois lados e um vigia que recuse linha de fora.
:::

::: exercicio 4. Quantas noites
A máquina comporta 6 dias de trabalho por noite. A carga normal usa 1, e às segundas usa 3. Há 150 dias a refazer, começando em uma segunda. Quantas noites? Vale a pena reservar 1 dia de folga?
:::
::: solucao
Por semana sobram $3 + 6 \cdot 5 = 33$ dias. Em quatro semanas, 132. Restam 18: segunda faz 3, terça a quinta fazem 15. São $28 + 4 = 32$ noites. Com folga de 1, sobram $2 + 6 \cdot 4 = 26$ por semana; em cinco semanas, 130, e restam 20: 2 na segunda e 18 nas cinco noites seguintes. São $35 + 6 = 41$ noites. Nove noites a mais compram uma carga da manhã que não atrasa quando algo falha. Se ninguém espera pelos dias antigos, é um bom negócio.
:::

::: exercicio 5. Prove que a trava é necessária em algum lugar
Mostre que nenhum programa que só **lê o destino, apaga e grava**, em duas execuções sem chave única, trava nem recusa do banco, consegue garantir o dia certo quando o dia está vazio.
:::
::: solucao
Tome duas execuções. Faça as duas lerem antes de qualquer uma gravar. As duas veem o dia vazio, que é exatamente o que cada uma veria se estivesse sozinha. Sozinha, cada uma **tem** de gravar o dia, senão falharia no caso comum. Então as duas gravam. Sem chave única, sem trava e sem recusa, nada impede as duas confirmações, e o dia fica em dobro. O argumento não depende de como o programa decide, só de ele não distinguir "estou sozinha" de "a outra ainda não gravou".
:::

::: exercicio 6. Nível de qualificação: a nota que já virou bolsa
Uma universidade fictícia descobre em agosto que a média de 2.300 estudantes, usada em janeiro para distribuir 400 bolsas, foi calculada sem as disciplinas de verão. O cálculo certo mudaria 37 bolsas: 37 pessoas entrariam, e 37 sairiam. As bolsas de sete meses já foram pagas. A secretaria quer "corrigir o sistema". O setor jurídico pede que nada mude até o parecer. A representação estudantil ouviu falar.

Escreva uma página: o que é refeito, o que não é, em que ordem se fala com quem, e que número faria você mudar de ideia.
:::
::: solucao
**Uma resposta defensável.** Guardar a versão de janeiro sem alteração, com a regra e a entrada da época, porque ela é a prova do que foi decidido. Calcular a versão correta em lugar separado, com conferência por outra pessoa e uma amostra refeita à mão. Não publicar a lista dos 37 pares antes da decisão, e não esconder que o erro existe. A decisão sobre as pessoas é da universidade, com o jurídico, e não de quem conserta a tabela. Uma proposta para a mesa: conceder as 37 bolsas novas e não retirar as antigas de quem recebeu de boa-fé, com o custo ao lado.

**Outra resposta defensável.** Aplicar a lista correta daqui para a frente, com aviso e prazo, e nada para trás. Custa menos e tira a renda de 37 pessoas no meio do ano por um erro que não foi delas.

**Correção, de 0 a 10.** Separa o dado da decisão tomada com ele (2). Preserva a versão antiga (2). Descreve uma prova independente (1). Diz quem decide sobre as bolsas, e que há uma pergunta jurídica (2). Pensa nas 74 pessoas, e não só nas 37 prejudicadas (1). Avisa cedo, sem lista de nomes (1). Diz o número que mudaria a escolha, por exemplo o custo das 37 bolsas ou o total cair de 37 para 2 depois da conferência (1).
:::

## Um roteiro de pesquisa que cabe em um mês
**Pergunta.** Quantos números já lidos por alguém mudaram depois, na sua organização, e quantas vezes houve aviso?

**Dado.** Uma cópia diária dos dez indicadores mais vistos, por quatro semanas. Para cada um, os valores de todos os dias passados, e não só o de hoje.

**Método.** Compare a mesma data em cópias diferentes. Conte mudanças, tamanho e idade do dia que mudou. Procure o aviso correspondente. Classifique cada mudança em dado tardio, erro ou regra nova, com duas pessoas classificando em separado.

**Ameaças.** Quatro semanas podem não incluir um fechamento. Quem sabe do estudo pode passar a avisar mais. E uma lista de mudanças sem aviso vira acusação se sair com nomes: publique por indicador, e não por pessoa.

**O que mudaria sua opinião.** Se quase todas as mudanças caem nos três primeiros dias, uma etiqueta de "preliminar" por três dias resolve quase tudo, e um processo de revisão seria peso à toa.

# lembrar
## O que está firme, o que foi medido e o que é escolha
- **Provado, com as hipóteses à vista.** A troca de um período é idempotente quando a saída cabe nele. Períodos separados comutam se ninguém lê o destino. O alcance de um conserto é, no máximo, a soma das janelas. Sem chave, trava nem recusa, duas execuções podem dobrar um dia vazio.
- **Medido por nós.** O PostgreSQL 18.7 de fábrica dobrou o dia nas duas situações. DuckDB 2.0.1 dobrou só o dia vazio. O delta-rs 1.7.0 recusou a segunda gravação nas duas, e recusou também a linha fora do predicado. São versões e testes nossos, com dois participantes; a sua configuração pode responder de outro jeito.
- **Escolha.** Até quando um número é preliminar, o que nunca se altera, e a partir de quanto se avisa.

Até onde lemos: das 11 obras desta aula, só a de 2000, sobre retomar cargas, ficou no resumo. Do estudo britânico, da dissertação de Évora e do artigo sobre idempotência lemos partes, e a nota de cada um diz quais. O artigo de Helland, citado nas fontes da primeira passada, recusou a leitura automática, e por isso não sustenta nada neste texto longo.

## O debate: o passado pode mudar?
::: debate Um número só, ou um número por data?
**Um só, sempre o melhor que se sabe.** Quem lê quer a verdade de hoje. Duas versões confundem, e a errada continua circulando. É a lógica da revisão de rotina: o número novo substitui o velho, que perde a validade [@ibge2018, p. 10].

**Um por data de publicação.** Quem decidiu em abril decidiu com o número de abril. Sem ele, não dá para julgar a decisão nem defender a assinatura. Em contratos, a segurança de quem assinou pesa mais que a exatidão, e o índice não é revisado [@ibge2018, p. 17].

As duas convivem no mesmo instituto, para números com usos diferentes. A pergunta útil deixa de ser "qual é o certo?" e passa a ser: **alguém assinou, pagou ou foi avaliado com base nele?** Se sim, guarde a versão. O que fazer com contas já publicadas em uma empresa tem norma própria, e pede contadora; o começo está em [aula:scd].
:::

## Problemas em aberto
::: aberto Provar que o alcance está completo
O teorema das janelas supõe que você conhece as janelas. Em uma empresa, elas estão espalhadas em consultas de várias equipes, e alguém pode ter lido a tabela para uma planilha. **Pergunta:** que parte dos consumidores de uma tabela aparece na linhagem automática? **Método:** compare o grafo da ferramenta com o registro de consultas de um mês. **Ameaça:** o relatório anual não aparece em um mês. **Mudaria a conclusão:** cobertura alta e estável, conferida por alguém que tentou achar um caso de fora. O assunto continua em [aula:catalogo].
:::
::: aberto Explicar a mudança muda a confiança de quem foi prejudicado?
O experimento britânico pergunta a leitores de uma notícia, para quem o número não muda o bolso [@galvao2019]. Jandira perdeu 480 reais. **Pergunta:** o mesmo aviso funciona para quem perde com a correção? **Método:** duas redações do mesmo aviso, sorteadas entre unidades, com uma pergunta de confiança depois. **Ameaça:** unidades conversam entre si. **Mudaria a conclusão:** se a confiança cair igual nas duas, o texto importa menos do que o acerto do dinheiro.
:::

## Para a segunda-feira
1. O que acontece se duas pessoas rodarem a mesma correção agora?
2. A nossa troca recusa uma linha que cai fora do período?
3. Que tabelas auxiliares lemos "como estão hoje" quando refazemos o passado?
4. Que indicador nosso tem um acumulado no meio do caminho?
5. Qual foi o último número que mudou depois de lido, e quem avisou?

Para continuar, leia a política de revisão do IBGE, que tem poucas páginas e serve de molde para a sua. Depois faça o teste das duas pessoas no seu banco, em um dia vazio. Os 5 minutos que ele leva valem a aula.
