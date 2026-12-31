# ideia
## A carga incremental troca trabalho por uma promessa da origem
Copiar tudo não pede nada a ninguém. Buscar só o que mudou pede que a origem **conte** o que mudou, e que conte tudo. Thomas Jörg e Stefan Deßloch, da Universidade de Kaiserslautern, descrevem o preço em esforço de quem programa: o ganho de máquina vem com programas separados e mais complexos, um para a primeira carga e outro para as seguintes [@jorg2009, p. 328].

::: definicao Três peças de uma carga por marca
- A **coluna de mudança** $s$ é um valor que a origem escreve em cada linha e que cresce com o tempo: uma hora, um número de versão.
- A **marca** $w$ é um valor guardado pelo destino. A próxima carga pede as linhas com $s \ge w - h$.
- A **folga** $h$ é quanto a carga volta atrás de propósito.
:::

Os mesmos autores dizem o que uma coluna de mudança **não** consegue contar, por melhor que seja: exclusões, o valor que a linha tinha antes e, quando há uma coluna só, se a linha é nova ou alterada. Chamam o resultado de dado de mudança **parcial** [@jorg2009, p. 332 e 335]. Boa parte dos defeitos desta aula nasce de tratar um dado parcial como completo.

## Duas coisas diferentes se chamam marca d'água
Na carga em lote, a marca diz **até onde eu li**. É uma lembrança do destino. Em sistemas de fluxo, a mesma expressão quer dizer algo mais forte: uma indicação de que nada mais antigo ainda vai chegar. Akidau e colegas a definem como uma função que nunca anda para trás e que fica sempre abaixo do tempo de todo evento por vir [@akidau2021, p. 3136].

A marca da aula só vira a segunda coisa se alguém descontar o atraso máximo. Alguns motores fazem justamente isso: guardam o maior tempo visto e subtraem um período de tolerância. Os autores chamam essa versão de não conforme, porque um atraso maior que a tolerância a desmente [@akidau2021, p. 3136]. É a folga, com outro nome. O caso do fluxo está em [aula:marca].

## O assunto tem trinta anos de pesquisa, com outro nome
Quem estuda bancos de dados chama o problema de manutenção incremental de visões: há uma tabela calculada a partir de outras, e quer-se atualizá-la sem recalcular. Em 1995, Zhuge e colegas avisaram que separar a origem do armazém quebra os métodos conhecidos, porque a origem continua mudando enquanto o armazém calcula; lemos o resumo [@zhuge1995]. Jörg e Deßloch acrescentam que esses métodos supõem conhecer todas as mudanças, inclusive os valores antigos, o que a captura por coluna não dá [@jorg2009, p. 329 e 330]. Em 2000, Luciane Agner, na Universidade Federal do Paraná, propôs um algoritmo para várias fontes cuja vantagem, segundo ela, era deixar a pessoa escolher de quanto em quanto tempo atualizar [@agner2000, p. 62].

## Vizinhos que ficam em outras aulas
- **De quanto em quanto tempo rodar**: [aula:lote].
- **Ler o registro do banco em vez da coluna**: [aula:cdc]. Traz exclusões e valores antigos.
- **Refazer um período inteiro**: [aula:backfill].
- **Achar o que falta comparando os dois lados**: [aula:reconciliar], com o ponto cego de cada conferência.
- **Guardar as versões em vez de sobrescrever**: [aula:scd].

# imagine
## O aplicativo de mensagens conhece todas; a sua carga, não
A imagem acerta o gesto: continuar da marca e rolar um pouco para cima. Ela esconde três diferenças.

**No grupo, a mensagem atrasada aparece na tela.** Você a vê ao passar. Na carga, ela entra em uma posição que ninguém mais vai consultar, e nada pisca.

**Mensagem apagada deixa rastro.** Muitos aplicativos escrevem "esta mensagem foi apagada". Uma linha apagada em uma tabela não deixa nada, e a ausência não tem hora.

**Quem escreve a hora é o aplicativo, igual para todos.** Em um sistema de empresa, a hora da mudança pode ser escrita pela tela, por um programa da madrugada ou por ninguém. A marca confia em uma coluna que outra equipe preenche. A cena desta aula é sobre isso.

# preveja
## "Se eu carregar mais vezes, perco menos"
Uma equipe carregava uma vez por dia e raramente notava falta. Passou a carregar a cada 5 minutos, para ter dado mais novo, e os buracos apareceram. O defeito é novo?

::: teorema Quando um registro se perde
As cargas começam a cada $I$ minutos. Cada uma lê o que tem $s \ge w - h$, em que $w$ é a hora de início da carga anterior. Um registro recebe a hora $s$ e só fica visível $L$ minutos depois. Se a hora da mudança cai em qualquer ponto do intervalo com a mesma chance, ele se perde com probabilidade
$$ \min\left(1, \max\left(0, \frac{L - h}{I}\right)\right) $$
:::
::: demonstracao
Seja $r$ o início da primeira carga em que o registro está visível, e $V$ o tempo entre ficar visível e $r$. Então $r = s + L + V$, com $V$ uniforme entre $0$ e $I$. Essa carga lê a partir de $r - I - h$. O registro fica de fora quando $s < r - I - h$, isto é, quando $L + V > I + h$, ou $V > I - (L - h)$. A chance disso é $(L - h)/I$, limitada entre 0 e 1.

As cargas seguintes começam a ler de pontos ainda mais novos. Quem ficou de fora da primeira fica de fora de todas.
:::

::: experimento O mesmo atraso, três ritmos
A maior parte dos registros fica visível em segundos; 1,9% leva 3 minutos; um em mil leva 40. Aposte: a carga de 5 minutos, sem folga, perde quantas vezes o que perde a diária?
```python rodar
import random

# (atraso em minutos, parte dos registros)
ATRASOS = [(0.1, 0.980), (3, 0.019), (40, 0.001)]


def perda(intervalo, folga):
    total = 0
    for atraso, parte in ATRASOS:
        chance = (atraso - folga) / intervalo
        total += parte * max(0, min(1, chance))
    return total


def simular(intervalo, folga, n=100_000):
    sorteio = random.Random(6)
    valores, pesos = zip(*ATRASOS)
    perdidos = 0
    for atraso in sorteio.choices(valores, pesos, k=n):
        ate_a_carga = sorteio.uniform(0, intervalo)
        perdidos += atraso + ate_a_carga > intervalo + folga
    return perdidos / n


print("intervalo | folga | perde em 1 milhão | sorteio")
for intervalo in (1440, 60, 5):
    for folga in (0, 15, 40):
        p, s = perda(intervalo, folga), simular(intervalo, folga)
        print(f"{intervalo:9} | {folga:5} | {p * 1e6:17.0f} |", f"{s * 1e6:7.0f}")
```
:::

Sem folga, a diária perde 135 em um milhão, e a de 5 minutos, 32 mil: mais de 200 vezes. O defeito existia desde o começo. Carregar uma vez por dia o escondia, porque só se arrisca quem estava em trânsito no instante do corte, e a carga frequente tem 288 cortes por dia. A última linha de cada ritmo mostra a outra metade: com folga igual ao maior atraso, a perda é zero em todos.

**Ao aumentar a frequência de uma carga, reveja a folga no mesmo dia.**

## "Nunca vi um atraso maior que uma hora"
Viu onde? Se a medida foi feita no destino, ela não podia mostrar outra coisa. Um registro que chegou ao destino cumpriu $L + V \le I + h$, portanto o atraso dele é no máximo $I + h$. Os maiores não estão lá para serem medidos.

::: experimento Medir o atraso onde ele não aparece
Aqui os atrasos variam muito, com média de 20 minutos. A carga roda a cada hora.
```python rodar
import random


def cargas(folga, intervalo=60, n=20_000):
    sorteio = random.Random(2)
    chegou, perdido = [], []
    for _ in range(n):
        atraso = sorteio.expovariate(1 / 20)
        ate_a_carga = sorteio.uniform(0, intervalo)
        if atraso + ate_a_carga <= intervalo + folga:
            chegou.append(atraso)
        else:
            perdido.append(atraso)
    return chegou, perdido


for folga in (0, 30):
    chegou, perdido = cargas(folga)
    todos = chegou + perdido
    print(
        f"folga {folga}: maior atraso no destino",
        f"{max(chegou):.0f}, na origem {max(todos):.0f},",
        f"perdidos {len(perdido)} de {len(todos)}",
    )
```
:::

```svg alt="Barras de atraso que diminuem; as de até 60 minutos são verdes, as maiores são vermelhas e ficam atrás de uma linha" legenda="Alturas ilustrativas. Quem mede no destino só tem as barras verdes, e conclui que as vermelhas não existem."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><rect x="127" y="30" width="247" height="130" fill="#3b1d22"/><path d="M34 160H380" stroke="#64748b" stroke-width="2"/><rect x="35" y="40" width="13" height="120" fill="#34d399"/><rect x="50" y="78" width="13" height="82" fill="#34d399"/><rect x="66" y="104" width="13" height="56" fill="#34d399"/><rect x="81" y="122" width="13" height="38" fill="#34d399"/><rect x="97" y="134" width="13" height="26" fill="#34d399"/><rect x="112" y="142" width="13" height="18" fill="#34d399"/><rect x="128" y="148" width="13" height="12" fill="#fb8b8b"/><rect x="143" y="152" width="13" height="8" fill="#fb8b8b"/><rect x="159" y="154" width="13" height="6" fill="#fb8b8b"/><rect x="174" y="156" width="13" height="4" fill="#fb8b8b"/><rect x="190" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="205" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="220" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="236" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="251" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="267" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="282" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="298" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="313" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="329" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="344" y="157" width="13" height="3" fill="#fb8b8b"/><rect x="360" y="157" width="13" height="3" fill="#fb8b8b"/><path d="M127 24V166" stroke="#facc15" stroke-width="3"/><text x="135" y="50" font-size="15" fill="#facc15">o destino só vê até aqui</text><text x="135" y="84" font-size="15" fill="#fb8b8b">estes nunca chegam</text><text x="34" y="182" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="127" y="182" font-size="15" fill="#a9b7c6" text-anchor="middle">60</text><text x="219" y="182" font-size="15" fill="#a9b7c6" text-anchor="middle">120</text><text x="312" y="182" font-size="15" fill="#a9b7c6" text-anchor="middle">180</text><text x="207" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">atraso, em minutos</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="3s" repeatCount="indefinite" path="M359 140H136"/></circle></svg>
```

Quem mede no destino vê 59 minutos e conclui que uma hora é o limite. Aumenta a folga, e o "maior atraso" aumenta junto. O sinal de que a folga é curta é este: o maior valor observado encosta no máximo que a carga consegue ver. Meça na origem, comparando a hora da mudança com a hora em que a transação foi confirmada, ou faça uma carga completa e olhe os que faltavam.

# rodar
## O empate que se perde na virada da página
A aula mostrou por que usar `>=`. Falta o caso em que o empate é grande. Alguém corrige 5 mil linhas em um comando só, e todas recebem a mesma hora. A carga lê em páginas, para não pedir tudo de uma vez.

::: experimento Cinco linhas com a mesma hora, páginas de três
A primeira regra continua da maior hora lida. A segunda continua do par (hora, número). Olhe quais números cada uma busca na segunda página.
```sql rodar
create table origem (id int, mudou time);
insert into origem values
  (1, '09:40'), (2, '10:00'), (3, '10:00'),
  (4, '10:00'), (5, '10:00'), (6, '10:20');

with pagina1 as (
  select * from origem order by mudou, id limit 3),
fim as (
  select mudou, id from pagina1
  order by mudou desc, id desc limit 1),
so_hora as (
  select o.id from origem o, fim
  where o.mudou > fim.mudou order by o.mudou, o.id limit 3),
par as (
  select o.id from origem o, fim
  where (o.mudou, o.id) > (fim.mudou, fim.id)
  order by o.mudou, o.id limit 3)
select 'página 1' as leitura, string_agg(id::text, ' ') as numeros
from pagina1
union all
select 'página 2 só pela hora', string_agg(id::text, ' ')
from so_hora
union all select 'página 2 pelo par', string_agg(id::text, ' ')
from par;
```
:::

Pela hora, a segunda página pula o 4 e o 5. Trocar `>` por `>=` não salva: a página voltaria ao começo do empate e, se ele for maior que a página, a leitura nunca sairia dali. O par resolve porque **não empata**: dois registros diferentes nunca têm o mesmo par. A regra geral é essa. A posição de leitura precisa ser um valor único, e uma hora quase nunca é.

## Uma marca que o banco garante
A folga por tempo depende de um número que ninguém promete. Existe outra marca, que troca a hora pelo número da transação. Os bancos que guardam versões, como o PostgreSQL, sabem responder: **qual é a transação mais antiga que ainda não terminou?** A documentação chama esse valor de `xmin` da foto [@pgsnapshot, seção 9.27].

::: teorema Abaixo do horizonte, nada novo aparece
Cada linha guarda o número $x$ da transação que a gravou por último, e os números são dados em ordem crescente quando as transações começam a gravar. Seja $H$ o número da mais antiga ainda aberta no instante de uma foto. A carga lê, nessa foto, as linhas com $H_0 \le x < H$, em que $H_0$ é o horizonte da carga anterior. Então toda gravação confirmada é lida por alguma carga, ou uma versão mais nova da mesma linha é.
:::
::: demonstracao
Toda transação com número menor que $H$ já terminou, porque $H$ é a mais antiga aberta. As confirmadas estão visíveis na foto, e nenhuma nova surgirá com número menor que $H$, já que os próximos números são maiores.

Tome uma gravação confirmada de número $x$. Os horizontes crescem de uma carga para outra e passam de $x$ quando $x$ e as anteriores terminam. Na primeira carga com $H > x$, vale $H_0 \le x < H$, e a linha está visível com $x$, ou foi regravada por uma transação posterior $x' > x$. No segundo caso, o mesmo argumento vale para $x'$.
:::

Rodamos isso em um PostgreSQL 18.7. A transação do pedido 3 começou, gravou e ficou aberta por três segundos. Nesse meio-tempo, os pedidos 1 e 2 entraram e a primeira carga passou. O roteiro não roda na página, porque precisa de um servidor e de duas conexões ao mesmo tempo:

```sql
create table pedido (
  id int primary key, valor int,
  mudou timestamptz default clock_timestamp(),
  tx xid8 default pg_current_xact_id());

-- em cada carga: guarde o horizonte junto com o dado
select pg_snapshot_xmin(pg_current_snapshot());
select * from pedido where tx >= :anterior and tx < :horizonte;
```

| | Marca pela hora | Marca pela transação |
|---|---|---|
| Carga 1, com o pedido 3 aberto | leu 1 e 2; marca na hora do 2 | horizonte 753, a transação do 3; não leu nada |
| Carga 2, depois da confirmação | leu 2 | leu 1, 2 e 3 |
| Pedido 3 | perdido para sempre | chegou |

```svg alt="Linha do tempo: a transação do pedido 3 começa antes e termina depois da carga 1; os pedidos 1 e 2 cabem dentro dela" legenda="A barra amarela atravessa a primeira carga. Uma marca prefere não esperar e perde o 3; a outra espera por ele."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><path d="M238 24V170M350 24V170" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><text x="238" y="18" font-size="15" fill="#a9b7c6" text-anchor="middle">carga 1</text><text x="350" y="18" font-size="15" fill="#a9b7c6" text-anchor="middle">carga 2</text><text x="92" y="55" font-size="16" fill="#facc15" text-anchor="end">pedido 3</text><rect x="110" y="36" width="190" height="26" rx="4" fill="#facc15"/><text x="92" y="99" font-size="16" fill="#6aaeff" text-anchor="end">pedido 1</text><rect x="160" y="80" width="14" height="26" rx="4" fill="#6aaeff"/><text x="92" y="143" font-size="16" fill="#6aaeff" text-anchor="end">pedido 2</text><rect x="205" y="124" width="14" height="26" rx="4" fill="#6aaeff"/><text x="115" y="55" font-size="15" fill="#14181d" font-weight="700">transação aberta</text><text x="200" y="196" font-size="15" fill="#fb8b8b" text-anchor="middle">pela hora: 1 e 2 agora, 3 nunca</text><text x="200" y="222" font-size="15" fill="#34d399" text-anchor="middle">pela transação: nada agora, 1, 2 e 3 depois</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3.4s" repeatCount="indefinite" path="M110 170H350"/></circle></svg>
```

Repare no preço, na primeira linha. Os pedidos 1 e 2 estavam prontos e **esperaram**, porque uma transação mais antiga seguia aberta. A marca pela hora prefere ser rápida e pode perder. A marca pela transação prefere não perder e pode parar: uma sessão esquecida aberta, em qualquer tabela do banco, congela o horizonte. É o mesmo culpado que impede a limpeza em [aula:mvcc].

Três cuidados. O valor padrão só vale na inserção: para as atualizações, um gatilho precisa regravar `tx`. Um banco restaurado em outra máquina pode recomeçar a numeração, e aí a marca guardada não vale. E é uma coluna a mais em uma tabela que tem dono.

# linhas
## Linha 7: gravar pela chave conserta a cópia, e não o que se calcula dela
A gravação pelo `id` torna a releitura inofensiva, desde que a versão mais nova vença. A prova dessa propriedade está em [aula:sfcdc]. O problema começa um passo adiante, quando a carga não grava linhas, e sim **acumula** um total.

Suponha que o destino guarde a venda por dia. A carga lê os registros novos, soma e acrescenta ao total. Com folga, alguns registros são lidos de novo. Agora a releitura não é inofensiva: ela soma duas vezes. E, se um pedido de 100 virou 80, acrescentar 80 dá 180.

::: teorema Refazer os grupos tocados
Um resumo guarda, para cada grupo $g$, um valor calculado das linhas do grupo. Depois de uma carga, seja $T$ o conjunto dos grupos que contêm alguma linha lida, na versão nova **ou** na antiga. Se os grupos de $T$ forem recalculados a partir da cópia completa e os outros ficarem como estavam, o resumo fica igual ao que se obteria recalculando tudo.
:::
::: demonstracao
Um grupo fora de $T$ não ganhou, não perdeu e não teve linha alterada: suas linhas são as mesmas, e o valor também. Um grupo em $T$ foi recalculado a partir das linhas atuais. Os dois casos cobrem todos os grupos.
:::

O detalhe "na versão antiga" é o que mais se esquece. Se uma venda mudou do dia 3 para o dia 4, os dois dias precisam ser refeitos. A coluna de mudança só mostra o valor novo, o dia 4. Para saber do dia 3, compare com a cópia que você já tem **antes** de gravar por cima.

## Quando o resultado junta duas tabelas, há duas marcas
Outro caso comum: a tabela final junta atendimentos e tutores. A carga olha a marca dos atendimentos. O tutor mudou de bairro, e nenhum atendimento mudou.

::: experimento A mudança que veio pela outra tabela
O tutor 1 muda para o Sul, e entra um atendimento novo do tutor 2. Compare as três regras com o recálculo completo.
```sql rodar
create table atendimento (
  id int, tutor int, valor int, mudou int);
create table tutor (id int, bairro text, mudou int);
insert into tutor values (1, 'Centro', 1), (2, 'Norte', 1);
insert into atendimento
  values (10, 1, 50, 1), (11, 2, 70, 1), (12, 1, 30, 1);
create view certo as
  select a.id, t.bairro, a.valor, a.mudou as ma, t.mudou as mt
  from atendimento a join tutor t on t.id = a.tutor;
create table guardado as select * from certo;

update tutor set bairro = 'Sul', mudou = 5 where id = 1;
insert into atendimento values (13, 2, 20, 5);

create table so_um as select * from certo where ma > 1;
create table os_dois as
  select * from certo where ma > 1 or mt > 1;
with regra as (
  select 'marca do atendimento' as nome, * from so_um
  union all select 'marca do atendimento', * from guardado
    where id not in (select id from so_um)
  union all select 'marca das duas', * from os_dois
  union all select 'marca das duas', * from guardado
    where id not in (select id from os_dois)
  union all select 'recalcular tudo', * from certo)
select nome, bairro, sum(valor) as total
from regra group by nome, bairro order by nome, bairro;
```
:::

A primeira regra deixa 80 no Centro, onde não mora mais ninguém. O total geral bate nas três, 170, e por isso nenhuma conferência de total acusa.

Por trás há uma identidade antiga, que Budiu e colegas deduzem como caso particular de uma teoria geral [@budiu2023, p. 4 da versão de 2022]. Se $A$ e $B$ são as tabelas **antes** da mudança, e $\Delta A$ e $\Delta B$ são as linhas acrescentadas, a junção muda em
$$ \Delta(A \bowtie B) = (\Delta A \bowtie B) \cup (A \bowtie \Delta B) \cup (\Delta A \bowtie \Delta B) $$
São três pedaços. Quem olha a marca de uma tabela só calcula o primeiro e o terceiro. Para o do meio, é preciso procurar, na tabela **grande**, todas as linhas ligadas às poucas mudanças da pequena. Os autores resumem o preço: o trabalho é proporcional à mudança, e o que se guarda é proporcional às tabelas inteiras [@budiu2023, p. 2 da versão de 2022].

Uma escolha honesta é não atualizar: "o bairro é o do dia do atendimento". Então a primeira regra está certa, e o que falta é escrevê-la. Essa decisão é a de [aula:scd].

## Mudar uma linha em mil pode regravar tudo
Incremental parece sinônimo de barato. Ler pouco é barato. Gravar depende de onde as mudanças caem. Em tabelas feitas de arquivos, alterar uma linha regrava, por padrão, o arquivo inteiro em que ela está [@deltavetores].

Se cada linha muda com chance $f$, de modo independente, e cada arquivo tem $n$ linhas, a parte dos arquivos com ao menos uma mudança é $1 - (1 - f)^n$.

::: experimento Quanto da tabela é regravado
Cada arquivo tem 100 mil linhas. Em que proporção de mudanças você acha que metade dos arquivos já foi tocada?
```python rodar
def arquivos_tocados(parte, linhas_por_arquivo):
    return 1 - (1 - parte) ** linhas_por_arquivo


print("mudou por dia | arquivos regravados")
for parte in (0.000001, 0.00001, 0.0001, 0.001):
    tocados = arquivos_tocados(parte, 100_000)
    print(f"{parte:13.4%} | {tocados:18.1%}")
```
:::

```svg alt="Doze arquivos com doze mudanças espalhadas, todos marcados; ao lado, as mesmas doze mudanças em dois arquivos" legenda="São doze mudanças dos dois lados. O que decide o custo de gravar é em quantos arquivos elas caem."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="104" y="24" font-size="16" fill="#e6edf3" text-anchor="middle">espalhadas</text><rect x="24" y="38" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="32" cy="56" r="3.500" fill="#facc15"/><rect x="66" y="38" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="74" cy="59" r="3.500" fill="#facc15"/><rect x="108" y="38" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="116" cy="64" r="3.500" fill="#facc15"/><rect x="150" y="38" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="158" cy="48" r="3.500" fill="#facc15"/><rect x="24" y="84" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="32" cy="108" r="3.500" fill="#facc15"/><rect x="66" y="84" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="74" cy="101" r="3.500" fill="#facc15"/><rect x="108" y="84" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="116" cy="95" r="3.500" fill="#facc15"/><rect x="150" y="84" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="158" cy="99" r="3.500" fill="#facc15"/><rect x="24" y="130" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="32" cy="143" r="3.500" fill="#facc15"/><rect x="66" y="130" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="74" cy="151" r="3.500" fill="#facc15"/><rect x="108" y="130" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="116" cy="155" r="3.500" fill="#facc15"/><rect x="150" y="130" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="158" cy="147" r="3.500" fill="#facc15"/><text x="104" y="198" font-size="15" fill="#fb8b8b" text-anchor="middle">12 de 12 regravados</text><text x="296" y="24" font-size="16" fill="#e6edf3" text-anchor="middle">nos dias recentes</text><rect x="216" y="38" width="34" height="38" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="258" y="38" width="34" height="38" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="300" y="38" width="34" height="38" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="342" y="38" width="34" height="38" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="216" y="84" width="34" height="38" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="258" y="84" width="34" height="38" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="300" y="84" width="34" height="38" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="342" y="84" width="34" height="38" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="216" y="130" width="34" height="38" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="258" y="130" width="34" height="38" rx="3" fill="#17202c" stroke="#64748b" stroke-width="2"/><rect x="300" y="130" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="308" cy="142" r="3.500" fill="#facc15"/><circle cx="317" cy="142" r="3.500" fill="#facc15"/><circle cx="326" cy="142" r="3.500" fill="#facc15"/><circle cx="308" cy="155" r="3.500" fill="#facc15"/><circle cx="317" cy="155" r="3.500" fill="#facc15"/><circle cx="326" cy="155" r="3.500" fill="#facc15"/><rect x="342" y="130" width="34" height="38" rx="3" fill="#4a2227" stroke="#fb8b8b" stroke-width="2"/><circle cx="350" cy="142" r="3.500" fill="#facc15"/><circle cx="359" cy="142" r="3.500" fill="#facc15"/><circle cx="368" cy="142" r="3.500" fill="#facc15"/><circle cx="350" cy="155" r="3.500" fill="#facc15"/><circle cx="359" cy="155" r="3.500" fill="#facc15"/><circle cx="368" cy="155" r="3.500" fill="#facc15"/><text x="296" y="198" font-size="15" fill="#34d399" text-anchor="middle">2 de 12 regravados</text></svg>
```

Com 1 mudança em 10 mil linhas, praticamente todos os arquivos são regravados. A carga "incremental" leu 0,01% e escreveu 100%, e ainda pagou a procura. Nesse caso, recalcular tudo sai pelo mesmo preço e não acumula defeito.

A conta supõe mudanças espalhadas. Na vida real, elas costumam se concentrar nos dias recentes. Se a tabela está organizada por data, a maior parte dos arquivos antigos nunca é tocada, e o incremental volta a compensar. Há também um recurso que marca as linhas velhas em um arquivo à parte e adia a regravação; quem lê depois faz a junção das duas coisas [@deltavetores]. O custo muda de lugar e de hora.

O manual do dbt lista três coisas das quais depende a escolha de estratégia: o volume, a confiança que se tem na chave única e o que a plataforma aceita [@dbtestrategia]. Acrescente uma quarta: **onde** as mudanças caem.

# quebre
## Trezentos e doze telefonemas para bichos já vacinados
A rede de clínicas veterinárias Bicho Solto, as pessoas e os números são fictícios.

Zuleica, da recepção de uma das clínicas, atendeu a quinta ligação irritada da manhã. "A senhora me mandou trazer o cachorro para a vacina. Ele tomou em maio, aí mesmo, com a doutora Inês." Ela abriu o sistema. Estava lá: 14 de maio. A lista que tinha recebido da central dizia que não.

A lista vinha de Tainá, que cuida dos dados para análise. A carga dela é a desta aula, com marca, folga de duas horas e gravação por chave. Rodava havia oito meses sem uma falha. Tainá comparou as duas bases naquela tarde e achou 1.940 animais com a data da vacina diferente. Todos tinham mudado na mesma noite, 22 de maio. Em nenhum a coluna `alterado_em` registrava isso.

O sistema das clínicas é de Gaspar. Em maio, um lote de vacina tinha sido digitado com o código errado, e ele corrigiu 1.940 fichas com um comando, às duas da manhã. Não mexeu em `alterado_em`, e fez de propósito.

```svg alt="Uma coluna no alto e duas leituras: para Gaspar, avise o tutor; para Tainá, leia a linha de novo" legenda="O mesmo nome, duas promessas. Nenhuma das duas estava escrita, e a correção de maio respeitou só a primeira."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><rect x="120" y="12" width="160" height="42" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="39" font-size="17" font-weight="700" fill="#facc15" text-anchor="middle">alterado_em</text><path d="M150 54L96 86M250 54L304 86" stroke="#a9b7c6" stroke-width="2"/><rect x="12" y="86" width="180" height="78" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="102" y="108" font-size="16" font-weight="700" fill="#6aaeff" text-anchor="middle">Gaspar</text><text x="102" y="131" font-size="15" fill="#e6edf3" text-anchor="middle">a clínica mudou,</text><text x="102" y="152" font-size="15" fill="#e6edf3" text-anchor="middle">avise o tutor</text><rect x="208" y="86" width="180" height="78" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="298" y="108" font-size="16" font-weight="700" fill="#34d399" text-anchor="middle">Tainá</text><text x="298" y="131" font-size="15" fill="#e6edf3" text-anchor="middle">a linha mudou,</text><text x="298" y="152" font-size="15" fill="#e6edf3" text-anchor="middle">leia de novo</text><text x="200" y="192" font-size="15" fill="#fb8b8b" text-anchor="middle">correção técnica: 1.940 fichas, hora parada</text><text x="200" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">certa para um, invisível para a outra</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M250 54L304 86"/></circle></svg>
```

### Por que ele não mexeu na coluna
Quando `alterado_em` muda, o sistema manda uma mensagem ao tutor: "a ficha do seu animal foi atualizada". No ano anterior, uma correção parecida tinha acordado seis mil pessoas às três da manhã. Gaspar passou uma semana respondendo a reclamações, uma a uma. Desde então, correção técnica não toca naquela data. Para ele, `alterado_em` queria dizer **alterado pela clínica, e o tutor precisa saber**.

Para Tainá, queria dizer **a linha mudou**. Ela nunca tinha perguntado. Leu o nome da coluna, olhou alguns exemplos e construiu oito meses de relatórios sobre a sua leitura. Também nunca tinha contado a Gaspar que alguém dependia daquilo.

O defeito não estava na folga, e nenhuma folga o pegaria. Uma mudança que não escreve a hora tem atraso infinito.

### Quem devia ter avisado quem
A primeira reunião foi por esse caminho. Lúcio, o diretor, perguntou por que Gaspar não avisava antes de mexer no banco. Gaspar perguntou a quem.

A pesquisa conhece a pergunta. Lercher e colegas entrevistaram 17 profissionais de 11 empresas sobre mudanças em serviços que outras equipes consomem. Nove contaram problemas de comunicação: não saber a quem avisar, esquecer, avisar errado. Sete não tinham registro de quem consumia o que faziam. Oito contavam com a memória de alguém [@lercher2023, p. 11 e 12 da versão do arXiv]. É um estudo de interfaces entre serviços, com gente que publica essas interfaces de propósito. Gaspar nem sabia que a coluna era uma.

O mesmo artigo cita um limite para a solução óbvia de Lúcio: em outro estudo, pessoas se diziam soterradas por avisos de mudança [@lercher2023, p. 11 da versão do arXiv]. Se Gaspar avisar tudo a todos, em um mês ninguém lê. Cleidson de Souza, pesquisador brasileiro, e David Redmiles acompanharam duas equipes de software por dentro e descreveram as estratégias com que as pessoas lidam com o efeito das mudanças alheias, a que chamaram de gestão de impacto; lemos o resumo [@desouza2008]. A ideia que tiramos daí para a cena é que esse cuidado é trabalho, e alguém precisa ter tempo para ele.

### Três consertos com três donos
Tainá escreveu as opções, com quem paga cada uma:

- **Gaspar passa a mexer na coluna sempre.** Resolve a carga em um dia. As mensagens de madrugada voltam, e quem paga são os tutores e ele.
- **Uma coluna nova, `gravado_em`, preenchida pelo próprio banco.** É a solução certa: cada pergunta ganha a sua coluna. Custa duas semanas de Gaspar, em plena campanha de vacinação, e um gatilho em uma tabela de que as onze clínicas dependem o dia todo.
- **Uma comparação completa por semana.** Não pede nada a Gaspar. Custa máquina, que é dela, e deixa um erro viver até sete dias.

Combinaram a terceira já, a segunda para depois da campanha, com data, e uma regra de uma linha para o meio-tempo: antes de um comando em massa, Gaspar escreve em um canal quais tabelas e quantas fichas. Só isso. Tainá roda a comparação no dia seguinte.

Ninguém saiu inteiro. Gaspar ganhou uma tarefa por causa de uma dependência que nunca aceitou. Tainá passou a publicar, ao lado de cada relatório, a data da última comparação completa, o que lembra a todos que as outras seis noites são uma aposta. E havia os 312.

Lúcio queria corrigir a lista e seguir. Tainá pediu para contar às clínicas. Disse que a falha tinha começado em maio, que era da carga dela, e que outros dois relatórios usavam a mesma base. As recepções ligaram para os 312 tutores para se desculpar. Zuleica fez 41 dessas ligações, e perguntou, com razão, por que a parte chata tinha ficado com ela. Lúcio não tinha uma resposta boa. Mandou dividir com a central.

::: exercicio Antes de confiar na coluna
Você vai montar uma carga sobre a tabela `inscricoes`, do sistema de uma escola de natação. Ela tem a coluna `atualizado_em`. Quem cuida do sistema é Noêmia, que você não conhece e que tem pouco tempo. Escreva a mensagem a ela, em até sete linhas.
:::
::: solucao
Uma versão: "Noêmia, sou da equipe de relatórios e vou passar a ler a tabela `inscricoes` uma vez por hora, de uma cópia, sem pesar no sistema. Dependo de a coluna `atualizado_em` mudar sempre que a linha muda. Três perguntas de sim ou não: (1) correções feitas direto no banco atualizam essa coluna? (2) existe rotina noturna que altera inscrições? (3) inscrição cancelada é apagada da tabela? Se alguma resposta for 'não sei', tudo bem: eu testo no ambiente de ensaio e conto o que achar. E anote, por favor, que minha equipe depende dela. Se um dia precisar mudar, me avise com a antecedência que der."

**Correção, de 0 a 5.** Diz o que vai ler e com que peso para o sistema (1). Diz de que comportamento depende (1). Pergunta pelo comando direto e pela exclusão, e não só "a coluna é confiável?" (2). Deixa registrado que há uma dependência, com nome (1). Perde um ponto quem pede que ela mude algo antes de saber se há problema.
:::

**Um degrau acima.** Quem é especialista testa a coluna antes de confiar: muda uma linha de cada jeito possível no ensaio e olha o que acontece com a hora. Uma principal vê que o sistema das clínicas ganhou um cliente sem ganhar um contrato, e procura quantos outros existem. O combinado que faltava é o de [aula:confirmarorigem] e [aula:contrato]. Lúcio, que dirige, tinha pedido o relatório de vacinas "para ontem", oito meses antes. A pergunta a Gaspar levaria dois dias, e Tainá, com o prazo na mão, não a fez. Ele só soube disso porque ela escreveu na linha do tempo.

## Outras formas de a marca mentir
| O que se vê | O que aconteceu | Como descobrir |
|---|---|---|
| zero linhas, sem erro | nada mudou, ou o filtro ficou no futuro | compare a marca com a hora da origem; marca adiantada é defeito |
| a carga relê muito, sempre | a marca perdeu a hora e ficou só com a data | olhe o valor gravado, e não o do programa |
| buraco de uma hora por ano | a coluna guarda hora local, e o relógio voltou | guarde em UTC; veja se a origem já teve horário de verão |
| um dia inteiro de repetição | alguém recuou a marca à mão para corrigir | registre quem mudou a marca e por quê |
| linhas de amanhã | um aparelho com relógio adiantado escreve a hora | nunca avance a marca além da hora do banco |

O último caso merece atenção. Uma única linha com data de 2099 faz a marca saltar até lá, e as cargas seguintes terminam em silêncio, com zero linhas, para sempre. Limite a marca à hora do banco no início da carga, e ponha a linha estranha de lado, como em [aula:gate].

# agora
## Exercícios, da marca à prova de qualificação
::: exercicio Quem fica de fora
As cargas rodam às 10h00 e às 11h00, com folga de 10 minutos sobre a hora de início da anterior. Diga em que carga cada registro entra, se entrar: (a) mudou 10h20, visível 10h21; (b) mudou 9h55, visível 10h02; (c) mudou 9h48, visível 10h03; (d) mudou 9h30, visível 9h58.
:::
::: solucao
A carga das 11h lê a partir de 9h50. (a) Às 11h. (b) Às 11h: 9h55 está dentro da folga. (c) Nunca: às 10h não estava visível, e às 11h já é antigo demais. O atraso foi de 15 minutos. (d) Às 10h, porque estava visível e a das 10h leu a partir de 8h50.
:::

::: exercicio Quanto de folga?
Uma carga roda a cada 10 minutos. Medidos na origem, 99% dos registros ficam visíveis em até 1 minuto, e o resto, em 25. São 200 mil registros por dia. (a) Quantos se perdem por dia sem folga e com folga de 5? (b) Quanto se relê por dia com folga de 25, se as mudanças chegam por igual? (c) O que você escolhe?
:::
::: solucao
(a) Sem folga: $0{,}99 \cdot 1/10 + 0{,}01 \cdot 1 = 0{,}109$, no pior caso em que todos os 99% levam 1 minuto inteiro: até 21.800 por dia. Com folga de 5, os 99% ficam a salvo, e os outros têm $(25-5)/10 > 1$: perdem-se todos, 2.000 por dia.
(b) Cada carga relê 25 minutos além dos 10 novos. São 2,5 vezes o volume do dia, ou 500 mil leituras a mais.
(c) Folga de 25 ou mais, porque a releitura é barata e a perda não aparece. Se 500 mil leituras pesarem na origem, uma folga de 5 nas cargas comuns e uma de 2 horas em uma carga por dia relê bem menos e ainda recolhe os atrasados. O preço é um registro lento aparecer só no dia seguinte.
:::

::: exercicio O total que cresce sozinho
Uma tabela guarda vendas por loja. A carga incremental faz `total = total + soma dos registros lidos`. Com folga de 1 hora, os totais sobem um pouco a cada noite. Explique, e dê dois consertos.
:::
::: solucao
Os registros da última hora são lidos duas vezes e somados duas vezes. **Conserto 1:** guardar as vendas uma a uma, gravadas pela chave, e refazer o total das lojas tocadas. **Conserto 2:** guardar o total por loja **e dia**, e trocar os dias relidos em vez de somar. O segundo ocupa menos e só funciona se a folga cobrir dias inteiros e se uma venda não mudar de dia.
Tirar a folga também faz o total parar de crescer, e troca um defeito visível por um invisível.
:::

::: exercicio Duas marcas, um relatório
Pedidos carregam às 6h e clientes às 6h30. A tabela final roda às 7h e usa como marca a maior hora de mudança **dos pedidos**. Às 6h10, um cliente novo fez o primeiro pedido. Descreva o que aparece no relatório de hoje e no de amanhã, para uma junção que descarta quem não acha par.
:::
::: solucao
Hoje: o pedido das 6h10 não foi carregado, porque a carga de pedidos já tinha passado. O cliente foi, às 6h30. Nada aparece errado. Amanhã, o pedido chega e acha o cliente. Até aqui, tudo bem.

O caso ruim é o inverso: clientes às 6h e pedidos às 6h30. Hoje o pedido chega sem cliente, e a junção o descarta. Amanhã o cliente chega, mas o pedido não é novo, e a marca dos pedidos já passou por ele. Ele nunca entra. Consertos: carregar primeiro quem é apontado e depois quem aponta, manter o pedido com cliente "desconhecido", ou olhar as duas marcas. A ordem de leitura em geral está em [aula:reconciliar].
:::

::: exercicio Nível de qualificação: uma prova com um buraco
Alguém propõe trocar a folga por um contador: um gatilho dá a cada linha gravada o próximo valor de uma sequência, `seq`, e a carga lê `seq > maior seq já lida`. "Número de sequência não empata e não depende de relógio."
1. Mostre, com duas transações, que registros ainda se perdem.
2. A sequência tem buracos, porque transações desfeitas não devolvem números. Como distinguir um buraco definitivo de um registro que vai aparecer?
3. Prove que ler só até o menor número que ainda pode aparecer elimina a perda.
4. Compare o custo disso com a folga por tempo.
:::
::: solucao
**1.** A transação $P$ pega o 101 e fica aberta. $Q$ pega o 102 e confirma. A carga vê 102 e guarda a marca 102. $P$ confirma. O 101 é menor que a marca e nunca será lido.

**2.** Olhando só a tabela, não dá: o buraco 101 é igual nos dois casos. É preciso perguntar ao banco quais transações estão abertas. Sem isso, resta esperar um tempo e apostar, que é a folga outra vez.

**3.** Seja $M$ o menor número reservado por uma transação ainda aberta, ou o próximo a ser dado, se nenhuma está aberta. A carga lê $\text{seq} < M$. Toda linha com número menor que $M$ pertence a uma transação que já terminou, então está visível ou foi desfeita. Números novos são maiores ou iguais a $M$. Portanto nada abaixo de $M$ aparece depois, e a marca $M$ não deixa ninguém para trás. É o teorema do horizonte, com a sequência no lugar do número da transação.

**4.** A folga custa releitura todo dia e falha quando o atraso passa dela. O horizonte não relê nada e nunca falha por atraso, e custa espera: uma transação de 3 horas segura todos os registros por 3 horas. Exige também que a origem conte quais números estão reservados, coisa que a sequência sozinha não faz. Por isso se usa o número da transação, que o banco já acompanha.

**Correção, de 0 a 10.** Constrói a intercalação do item 1 (2). Percebe que o buraco não se decide pela tabela (2). Define $M$ com o caso em que nada está aberto (1) e prova as duas metades: o que já terminou e o que ainda virá (3). Compara os dois custos e nota a espera (2).
:::

## Um roteiro de pesquisa que cabe em um mês
**Pergunta.** Que parte das divergências entre uma origem e a sua cópia incremental vem de atraso, de exclusão e de mudança que não escreveu a hora?

**Método.** Escolha três tabelas. Compare a cópia com a origem inteira, com a origem parada ou com a hora anotada dos dois lados. Classifique cada linha diferente: falta com hora antiga (atraso), sobra (exclusão), existe com valor diferente e hora igual (mudança muda). Repita por quatro semanas.

**Dado e autorização.** Só chaves, horas e um resumo dos campos. Combine o horário com quem cuida da origem.

**Ameaças à validade.** Três tabelas não representam um sistema. A comparação leva tempo, e linhas mudam durante ela: releia as diferentes no fim. A primeira comparação acha defeitos acumulados de meses; conte-a à parte.

**O que mudaria a conclusão.** Se quase nada vier da terceira causa, a coluna da sua origem é mais confiável do que esta aula sugere, e a comparação semanal pode virar mensal.

# lembrar
## O que é prova, o que é medida e o que é escolha
- **Provado, dentro do modelo.** A chance de perder um registro é $(L - h)/I$, limitada entre 0 e 1. Quem carrega mais vezes com a mesma folga perde mais. Abaixo do horizonte de transações, nada novo aparece. Refazer os grupos tocados equivale a refazer tudo.
- **Observado por nós, em PostgreSQL 18.7.** A marca pela hora perdeu um pedido que a marca pela transação trouxe, com espera.
- **Relatado por outros.** Em 17 entrevistas, sete pessoas não tinham registro de quem consome o que publicam.
- **Escolha.** O tamanho da folga, de quanto em quanto tempo comparar tudo, e quem avisa antes de um comando em massa.

**Até onde lemos.** Das 10 obras desta aula, duas foram lidas só no resumo: a de Zhuge e colegas e a de Cleidson de Souza e David Redmiles. Três são documentação de produto, que muda; foram lidas em 30 de dezembro de 2026.

::: debate Incremental por padrão ou completa por padrão?
**Incremental**, diz a maior parte da literatura. Jörg e Deßloch chamam a recarga completa de claramente ineficiente quando pouca coisa muda. Os mesmos autores reconhecem o preço em programas mais complexos [@jorg2009, p. 327 e 328].

**Completa**, defende quem já procurou um defeito de maio em dezembro. A carga completa esquece os erros da véspera. A incremental os guarda.

As duas respostas dependem de tamanho e de lugar. Uma tabela de 50 mil linhas se copia em segundos: copie tudo. Uma de um bilhão, que muda em 3% dos dias recentes, pede incremental. E, no meio, vale a combinação que a cena mostrou: **incremental todo dia, completa de tempos em tempos**, com a data da última completa à vista.
:::

## Problemas em aberto
::: aberto Escolher sozinho entre refazer e atualizar
A teoria recente sabe derivar a versão incremental de consultas ricas, com junções, somas e recursão [@budiu2023, p. 1 e 2 da versão de 2022]. Falta saber, para cada noite, qual das duas é mais barata. **Pergunta:** o número de arquivos tocados na véspera prevê o custo de hoje? **Dado:** o histórico de cargas, com linhas lidas e arquivos escritos. **Ameaça:** fim de mês não se parece com a véspera.
:::
::: aberto Descobrir a mudança que não escreveu a hora
Uma comparação completa acha todas e custa caro. **Pergunta:** quanto se acha comparando uma parte sorteada por noite, com mais peso para os grupos em que já houve diferença? **Método:** plantar mudanças sem hora em uma cópia e medir em quantas noites cada regra as encontra. **Ameaça:** comandos em massa mudam milhares de linhas vizinhas de uma vez, o que torna qualquer sorteio otimista. **Mudaria a conclusão:** se os comandos forem quase sempre em massa, uma amostra pequena resolve.
:::
::: limite O que não encontramos
Não encontramos nesta busca uma medida, em várias empresas, de com que frequência a coluna de mudança deixa de ser atualizada. A cena é inventada, e o tamanho do problema na sua casa só a comparação diz.
:::

## Para a segunda-feira
Escolha uma carga incremental sua e responda a três perguntas. Qual foi o maior atraso já medido **na origem**, e qual é a folga? Quando foi a última comparação completa? Quem cuida da origem sabe que você lê aquela coluna? Se a terceira resposta for não, escreva hoje. É a mais barata das três.

O passo seguinte é trocar a coluna pelo registro do próprio banco, em [aula:cdc], que conta também o que foi apagado.
