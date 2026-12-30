# ideia
## Quatro promessas, e só quatro
O nome *outbox* vem da bandeja de saída das mesas de escritório. O padrão pode ser descrito pelo que ele promete, e a lista é mais curta do que costumam dizer.

::: definicao Outbox transacional
Um serviço grava, na mesma transação do fato, uma linha que descreve o aviso. Um **publicador** separado lê essas linhas e as entrega a um canal. O desenho está correto quando valem quatro propriedades:

1. **Sem invenção.** Se um aviso chega ao canal, o fato correspondente foi confirmado.
2. **Sem esquecimento.** Se o fato foi confirmado e o publicador volta a funcionar, o aviso acaba chegando ao canal.
3. **Identidade.** Toda cópia do mesmo aviso leva o mesmo número.
4. **Ordem declarada.** O desenho diz para quais avisos a ordem é preservada, e em que condição.
:::

**O que ficou de fora** importa tanto quanto o que está dentro. Não há promessa de prazo, de entrega única nem de que o consumidor fez algo útil. As duas primeiras propriedades são de tipos diferentes. "Sem invenção" é uma propriedade de *segurança*: se for violada, dá para apontar o instante. "Sem esquecimento" é de *progresso*: em qualquer instante, um aviso que falta ainda pode chegar. Por isso a primeira se testa com exemplos, e a segunda precisa de um relógio. Um outbox com linhas pendentes há três horas não violou nada no papel. Na prática, está quebrado, e só quem mede a idade da linha mais velha descobre.

## Uma ideia de banco de dados que mudou de endereço
O padrão ficou conhecido com microsserviços, mas a ideia é mais antiga. Em dezembro de 1995, Jim Gray escreveu uma nota chamada "filas são bancos de dados". O argumento: uma fila precisa de durabilidade, recuperação, segurança e consulta, e um banco já tem tudo isso, então a fila deve ser construída sobre ele. Ele também listou o que os bancos precisariam melhorar. Retirar da fila com isolamento total obriga a haver uma retirada por vez, e a saída é uma trava que *pule* os registros ocupados e pegue o primeiro livre [@gray1995, p. 6]. Guarde essa frase, porque ela reaparece como um comando do PostgreSQL mais adiante.

Em 2007, Pat Helland chegou por outro lado. Se cada parte do sistema tem sua transação, as mensagens entre partes serão repetidas, e quem recebe precisa lembrar o que já processou. Ele sugere guardar essa memória por parceiro, em algo que chama de *atividade* [@helland2007, p. 135]. É o lado do consumidor, que o nome outbox deixa escondido.

Chris Richardson deu ao conjunto a forma que hoje se ensina, com nome, forças, benefícios e problemas [@richardson]. E Kleppmann, Beresford e Svingen propuseram a versão mais radical: em vez de gravar no banco e derivar o aviso, grave *primeiro* em um log e derive o banco dele [@kleppmann2019, p. 45].

| Autor | Onde o fato nasce | Quem deriva de quem |
|---|---|---|
| Gray, 1995 | no banco, que também é a fila | ninguém: é um sistema só |
| Helland, 2007 | na entidade que decide | cada parceiro guarda o que já recebeu |
| Richardson | no banco do serviço | a fila deriva do banco |
| Kleppmann e outros, 2019 | no log | o banco e os demais derivam do log |

A escolha tem consequência prática. Na versão de Richardson, o serviço lê o que acabou de gravar, porque o banco é dele. Na versão do log, o próprio banco do serviço pode estar atrasado. O outbox é popular porque muda pouco do que a equipe já sabe fazer.

## Vizinhos que parecem iguais
**Captura de mudanças (CDC)** lê o log do banco e publica toda alteração de uma tabela. É uma forma de *transportar*. O outbox é uma forma de *escrever*. Os dois combinam, e a parte "Linha a linha" mostra como.

**Event sourcing** guarda os eventos como estado principal. No outbox, a linha é um aviso sobre o estado e pode ser apagada depois de entregue.

**Tabela de auditoria** também recebe uma linha por fato, na mesma transação. Ela serve para ser lida por pessoas, anos depois. Usar uma no papel da outra traz conflito: a auditoria não pode ser limpa, e o outbox precisa ser.

**Gatilho que anota mudanças.** O banco pode copiar cada alteração para uma tabela de mudanças, sem que a aplicação participe. Kleppmann o descreve como um modo de fazer captura de mudanças, frágil e pesado, e prefere a leitura do log, que também sofre quando o formato das tabelas muda [@kleppmann2017, p. 455]. A tabela resultante se parece com um outbox, e a diferença, na leitura da aula, é o que cada um sabe. O gatilho não esquece nenhum caminho do código, e só enxerga colunas. A aplicação sabe que foi um estorno, e pode esquecer de dizer.

# imagine
A bandeja de saída acerta no gesto único: registrar e deixar a carta ali é um movimento só. Acerta também na mensageira que não sabe se já entregou e, na dúvida, entrega de novo.

Ela esconde a ordem. Em uma bandeja de verdade, a carta de baixo chegou antes. Em um banco com várias escritas ao mesmo tempo, uma carta com número menor pode *aparecer* na bandeja depois de outra com número maior, porque a pessoa que a escreveu demorou a largá-la. A mensageira que anota "já levei até a número 2" nunca voltará para buscar a 1.

E ela esconde o tamanho. Uma bandeja cheia se vê de longe. Uma tabela com dois milhões de linhas pendentes tem a mesma aparência que uma vazia, para quem não pergunta.

# preveja
## Por que tanta gente responde "uma"
A resposta "uma mensagem" é natural, porque o publicador *funcionou*: rodou duas vezes e, na segunda, terminou. O que o palpite ignora é que o publicador também faz uma escrita dupla. Ele publica em um sistema e marca em outro. O problema da aula anterior não sumiu; mudou de lugar e, no lugar novo, um dos seus dois defeitos é tolerável.

O programa examina toda combinação de quedas para as duas ordens possíveis. Cada tentativa pode cair antes do primeiro passo ou entre os dois, e a última termina.

```python rodar
from itertools import product


def entregas(ordem, quedas):
    publicadas, marcada = 0, False
    for queda in quedas:
        if marcada:
            break
        for feitos, passo in enumerate(ordem):
            if queda == feitos:
                break
            if passo == "publica":
                publicadas += 1
            else:
                marcada = True
    return publicadas


for ordem in [("publica", "marca"), ("marca", "publica")]:
    print(" e depois ".join(ordem))
    for maximo in range(4):
        vistos = set()
        for quedas in product([0, 1], repeat=maximo):
            vistos.add(entregas(ordem, [*quedas, None]))
        print(f"  até {maximo} quedas: entregas possíveis {sorted(vistos)}")
```

Leia as duas metades como dois contratos. Publicar antes de marcar nunca dá zero e não tem teto: cada queda pode acrescentar uma cópia. Marcar antes de publicar nunca passa de uma e pode dar zero. Não aparece nenhuma linha em que o único resultado possível seja 1, a não ser quando não há queda.

Repare no "não tem teto". Quem projeta o consumidor para aguentar *uma* repetição construiu algo que falha na terceira entrega. Reconhecer a repetição precisa ser uma propriedade do consumidor, e não uma contagem.

## O palpite de quem já conhece o padrão
Há um segundo erro, mais sutil: "se marco um lote inteiro de uma vez, as repetições são raras". Raras, sim; pequenas, não. A marcação em lote economiza transações, e o preço de uma queda é repetir tudo o que saiu desde a última marca. O exemplo leva seis pagamentos em lotes de quatro e cai depois de publicar três.

```python rodar
import sqlite3

banco = sqlite3.connect(":memory:")
banco.executescript("""
create table pagamentos (id text primary key, valor integer);
create table outbox (n integer primary key, conta text, fato text, enviado integer default 0);
create index pendentes on outbox (n) where enviado = 0;
""")


def pagar(id, conta, valor):
    with banco:
        banco.execute("insert into pagamentos values (?, ?)", (id, valor))
        banco.execute("insert into outbox (conta, fato) values (?, ?)", (conta, f"{id} pago"))


def levar(lote, cai_apos=None):
    linhas = banco.execute(
        "select n, conta, fato from outbox where enviado = 0 order by n limit ?", (lote,)
    ).fetchall()
    for feitas, linha in enumerate(linhas):
        if feitas == cai_apos:
            return
        fila.append(linha)
    with banco:
        banco.executemany("update outbox set enviado = 1 where n = ?", [(n,) for n, _, _ in linhas])


fila = []
for i in range(1, 7):
    pagar(f"p{i}", f"c{i % 2}", 100)
levar(4, cai_apos=3)
levar(4)
levar(4)
numeros = [n for n, _, _ in fila]
print("Números na fila:", numeros)
print("Repetidos:", len(numeros) - len(set(numeros)), "Faltando:", 6 - len(set(numeros)))
```

Três repetidos, nenhum perdido. Com lote de 500, uma queda no pior ponto repete 500. O Wormhole, sistema do Facebook que publicava mudanças lidas do log dos bancos, fez a mesma escolha em grande escala: a posição de cada consumidor era gravada a cada 30 segundos, o que custava uma fração mínima do tráfego, e na recuperação as mensagens posteriores à última posição gravada podiam chegar de novo [@sharma2015, p. 356]. Repetir muito, de vez em quando, foi considerado melhor do que anotar sempre.

# rodar
## Quanto tempo o aviso espera
O atraso é o preço mais visível do padrão. Com leitura periódica a cada $T$ segundos, um fato confirmado em um instante qualquer espera até a próxima leitura. Se o instante não tem relação com o relógio do publicador, a espera é uniforme entre 0 e $T$. A média é $T/2$ e o pior caso é $T$, mais o tempo de publicar.

Reduzir $T$ custa leituras, e muitas delas não acham nada. Com chegadas independentes a uma taxa $\lambda$, a chance de um ciclo vazio é $e^{-\lambda T}$. O programa compara ciclos com uma carga baixa, de 2 fatos por segundo.

```python rodar
import random


def simular():
    sorteio = random.Random(5)
    print("ciclo  média  p99   leituras/dia  vazias")
    for ciclo in [0.1, 0.5, 1.0, 5.0]:
        t, esperas, cheios = 0.0, [], set()
        while t < 20_000:
            t += sorteio.expovariate(2)
            volta = int(t / ciclo) + 1
            esperas.append(volta * ciclo - t)
            cheios.add(volta)
        esperas.sort()
        voltas = int(20_000 / ciclo)
        print(
            f"{ciclo:4.1f}  {sum(esperas) / len(esperas):5.2f}  {esperas[int(len(esperas) * 0.99)]:4.2f}"
            f"  {86_400 / ciclo:12,.0f}  {1 - len(cheios) / voltas:6.1%}"
        )


simular()
```

Com ciclo de 0,1 segundo, mais de oito em cada dez leituras são inúteis. Com ciclo de 5 segundos, nenhuma é, e o aviso espera 2,5 segundos em média. Os autores do Wormhole descreveram esse dilema para justificar a leitura do log: intervalo longo entrega dado velho, intervalo curto atrapalha a carga principal do banco [@sharma2015, p. 351].

Um meio-termo aproveita uma assimetria. O ciclo curto só é inútil quando não há o que levar. Então o publicador pode dormir pouco depois de achar linhas e dormir mais a cada leitura vazia, até um teto. Muitos bancos também oferecem um sinal de "há novidade", que acorda o publicador. O sinal pode se perder, e por isso a leitura periódica continua existindo por baixo, mais espaçada. O sinal melhora o atraso; a tabela garante a entrega.

## Quando a fila volta
O outbox desacopla o serviço da fila: ela cai, e os pagamentos continuam. Isso transfere o problema para o momento da volta. Se a fila ficou fora por $D$ segundos, com chegada $\lambda$, acumulam-se $\lambda D$ linhas. Se o publicador leva até $\mu$ linhas por segundo, e as novas continuam chegando, a sobra que consome o acúmulo é $\mu - \lambda$:

$$ t_{\text{zerar}} = \frac{\lambda D}{\mu - \lambda} $$

```python rodar
CHEGA = 40
for capacidade in [50, 100, 200, 400]:
    parada = 30 * 60
    atraso = CHEGA * parada
    volta = atraso / (capacidade - CHEGA)
    print(f"{capacidade:3}/s: {atraso:,} linhas paradas, {volta / 60:5.1f} min para zerar")
```

A parada durou 30 minutos em todos os casos. Um publicador dimensionado com 25% de folga leva duas horas para voltar ao normal. Com cinco vezes a carga, 7,5 minutos. A folga não aparece em nenhum gráfico de dia comum, e é por isso que ela costuma ser cortada.

```svg alt="Gráfico de linhas pendentes no tempo. O acúmulo sobe até 72 mil durante os 30 minutos de parada. Depois cai: com 200 por segundo, zera em 7,5 minutos; com 100 por segundo, em 20 minutos; com 50 por segundo, ainda está alto ao fim do gráfico" legenda="A subida é igual para todos. A descida depende só da folga do publicador. A linha tracejada, com 50 por segundo, leva duas horas e sai do gráfico."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M40 30V200H385" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="40" y="200" width="150" height="8" fill="#fb8b8b"/><text x="115" y="226" font-size="15" fill="#fb8b8b" text-anchor="middle">fila fora: 30 min</text><path d="M40 200L190 60" fill="none" stroke="#e6edf3" stroke-width="3"/><path d="M190 60L227.5 200" fill="none" stroke="#34d399" stroke-width="3"/><path d="M190 60L290 200" fill="none" stroke="#facc15" stroke-width="3"/><path d="M190 60L380 104.300" fill="none" stroke="#f472b6" stroke-width="3" stroke-dasharray="7 5"/><circle cx="190" cy="60" r="5" fill="#e6edf3"/><text x="182" y="50" font-size="15" fill="#e6edf3" text-anchor="end">72.000 linhas</text><text x="383" y="62" font-size="15" fill="#f472b6" text-anchor="end">50/s: 120 min</text><text x="268" y="150" font-size="15" fill="#facc15">100/s: 20 min</text><text x="216" y="246" font-size="15" fill="#34d399">200/s: 7,5 min</text><path d="M227 206V230" stroke="#34d399" stroke-width="1.5"/></svg>
```

Há um segundo efeito na volta. Os consumidores recebem em minutos o que receberiam em meia hora. Se eles forem mais lentos que o publicador, o acúmulo só muda de tabela. E, se demorarem tanto que a fila desista de esperar e entregue de novo, o trabalho *cresce* justamente quando falta capacidade. Bronson e colegas chamam de falha metaestável o caso em que a causa inicial some e o sistema continua preso, alimentado por um efeito como esse; a saída costuma exigir reduzir a carga ou mudar a política de repetição [@bronson2021]. Um limite de velocidade no publicador, ajustável em operação, é barato de construir antes e difícil de improvisar no meio do problema.

## O que medir
Duas medidas dizem quase tudo, e nenhuma delas é "o publicador está de pé". A **quantidade pendente** mostra o tamanho do problema. A **idade da linha mais velha** mostra se ele existe. A tabela abaixo é um retrato às 9h10.

```sql rodar
create table outbox (n integer, conta varchar, fato varchar, criado timestamp, enviado timestamp);
insert into outbox values
  (1, 'c1', 'pago',     '2026-12-26 09:00:00', '2026-12-26 09:00:01'),
  (2, 'c2', 'pago',     '2026-12-26 09:00:03', '2026-12-26 09:00:04'),
  (3, 'c1', 'estorno',  '2026-12-26 09:00:05', null),
  (4, 'c3', 'pago',     '2026-12-26 09:07:00', null),
  (5, 'c2', 'pago',     '2026-12-26 09:09:58', null);
select count(*) as pendentes,
       date_diff('second', min(criado), timestamp '2026-12-26 09:10:00') as idade_da_mais_velha_s,
       count(distinct conta) as contas_paradas
from outbox where enviado is null;
```

Três pendentes parece pouco. A mais velha tem quase dez minutos, em um desenho que promete um segundo. E são três contas diferentes, o que afasta a hipótese de uma conta só com defeito. O processo podia estar ligado, sem erro no log, preso em uma linha que não consegue publicar.

## O que aconteceu em produção
Medições públicas deste padrão são raras. Uma delas está em um trabalho de conclusão de graduação da Universidade de Tecnologia de Tallinn, de 2023, feito em uma plataforma de cassino on-line. Stanislav Matšel escolheu o outbox lido do log do PostgreSQL, com Debezium e Kafka, e acompanhou nove dias de operação. A contagem final na tabela, 12.088.969 linhas, coincidiu com a contagem de registros publicados. A média foi de 14,52 registros por segundo, com picos de 45 [@matsel2023, p. 34-36].

O valor do trabalho está também nos problemas que ele relata. O conector só avançava sua posição quando havia mudança na tabela que ele acompanhava. Com movimento em outras tabelas do mesmo servidor, o banco retinha log sem limite. O remédio foi uma tabela de batimento, atualizada a cada minuto. E a tabela de saída crescia para sempre, até ganhar uma rotina que guarda uma semana [@matsel2023, p. 29-30].

::: limite O que esse número prova
Contagens iguais mostram que não houve perda *líquida* no período. Não mostram ausência de repetição compensada, não medem o atraso de ponta a ponta e não incluem, no relato, uma queda provocada. É um caso, em uma empresa, contado por quem construiu a solução. Serve como prova de viabilidade e como lista de cuidados. Não serve para afirmar que o padrão "não perde mensagens" em geral; isso quem sustenta é o argumento da transação.
:::

# linhas
## Por que "exatamente uma" não cabe no publicador
A simulação sugeriu que nenhuma das duas ordens dá sempre 1. Falta mostrar que nenhum outro truque dentro do publicador dá.

::: teorema Limite do publicador
Um publicador lê o banco, publica em um canal e grava no banco. Publicar e gravar são passos separados. Ele pode cair em qualquer ponto e, ao voltar, só conhece o conteúdo do banco. Então nenhum publicador determinístico garante exatamente uma publicação de cada aviso em todas as execuções.
:::

::: demonstracao
Suponha que exista um. Considere a execução sem quedas para um único aviso. Nela há exatamente uma publicação. Compare duas histórias:

- Em $H_1$, o publicador cai imediatamente antes de publicar.
- Em $H_2$, ele cai imediatamente depois de publicar.

O único passo que separa as duas é a publicação, que não altera o banco. Logo o banco tem o mesmo conteúdo em $H_1$ e em $H_2$. Ao voltar, sem novas quedas, o publicador faz a mesma coisa nas duas, porque é determinístico e só conhece o banco. Seja $k$ o número de publicações que ele faz depois de voltar. O total é $k$ em $H_1$ e $k + 1$ em $H_2$. Os dois não podem valer 1 ao mesmo tempo.
:::

```svg alt="Duas linhas do tempo. Na história 1 a queda vem antes de publicar. Na história 2 a queda vem depois de publicar. No fim das duas, o banco mostra a mesma linha pendente, e o publicador que volta não consegue saber em qual história está" legenda="Leia cada linha da esquerda para a direita. O canal terminou diferente, mas o publicador só enxerga o quadro da direita, que é igual nas duas histórias."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="14" y="30" font-size="16" fill="#e6edf3" font-weight="700">História 1</text><path d="M14 74H236" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="30" cy="74" r="7" fill="#6aaeff"/><text x="30" y="102" font-size="15" fill="#a9b7c6" text-anchor="middle">lê</text><path d="M91 63L113 85M113 63L91 85" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><text x="102" y="52" font-size="15" fill="#fb8b8b" text-anchor="middle">queda</text><circle cx="180" cy="74" r="7" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="3 3"/><text x="180" y="102" font-size="15" fill="#a9b7c6" text-anchor="middle">não publicou</text><text x="14" y="148" font-size="16" fill="#e6edf3" font-weight="700">História 2</text><path d="M14 192H236" stroke="#a9b7c6" stroke-width="2.5"/><circle cx="30" cy="192" r="7" fill="#6aaeff"/><text x="30" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">lê</text><circle cx="110" cy="192" r="7" fill="#34d399"/><text x="110" y="220" font-size="15" fill="#34d399" text-anchor="middle">publicou</text><path d="M174 181L196 203M196 181L174 203" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><text x="185" y="170" font-size="15" fill="#fb8b8b" text-anchor="middle">queda</text><rect x="252" y="42" width="134" height="64" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="319" y="69" font-size="15" fill="#e6edf3" text-anchor="middle">banco: linha 1</text><text x="319" y="91" font-size="15" fill="#e6edf3" text-anchor="middle">pendente</text><rect x="252" y="160" width="134" height="64" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="319" y="187" font-size="15" fill="#e6edf3" text-anchor="middle">banco: linha 1</text><text x="319" y="209" font-size="15" fill="#e6edf3" text-anchor="middle">pendente</text><text x="319" y="140" font-size="20" fill="#facc15" text-anchor="middle" font-weight="700">iguais</text></svg>
```

**Onde a prova deixa portas abertas.** Ela usa três hipóteses, e cada uma aponta um caminho. Se o canal *responde* se já tem o aviso número 1, o publicador que volta conhece mais do que o banco. Se o canal *descarta* cópias com o mesmo número, a segunda publicação não tem efeito. Se quem recebe descarta, também não. Os três caminhos usam a mesma peça: a identidade do aviso. O teorema não diz que o efeito único é impossível. Diz que ele não pode ser obtido *só* no publicador.

## O consumidor, visto por todos os caminhos
O conserto da aula grava o número e os pontos na mesma transação. Será que a "mesma transação" é mesmo necessária? Em vez de confiar em exemplos, dá para enumerar todos os estados do sistema inteiro: fato, marca, mensagens em trânsito, memória do consumidor e efeito, com até duas quedas, no publicador ou entre as gravações do consumidor.

```python rodar
from collections import deque


def vizinhos(e, consumidor):
    fato, marca, canal, visto, efeito, quedas = e
    if not fato:
        yield (1, marca, canal, visto, efeito, quedas)
    if fato and not marca and canal < 2:
        yield (fato, 1, canal + 1, visto, efeito, quedas)
        if quedas:
            yield (fato, 0, canal + 1, visto, efeito, quedas - 1)
    if canal and consumidor == "sem memória":
        yield (fato, marca, canal - 1, visto, efeito + 1, quedas)
    if canal and consumidor != "sem memória":
        if visto:
            yield (fato, marca, canal - 1, visto, efeito, quedas)
        else:
            yield (fato, marca, canal - 1, 1, efeito + 1, quedas)
    if canal and consumidor == "memória à parte" and not visto and quedas:
        yield (fato, marca, canal, 1, efeito, quedas - 1)


def percorrer():
    for consumidor in ["sem memória", "memória à parte", "memória junto"]:
        inicio = (0, 0, 0, 0, 0, 2)
        vistos, fila = {inicio}, deque([inicio])
        finais = set()
        while fila:
            e = fila.popleft()
            proximos = list(vizinhos(e, consumidor))
            if e[1] and not e[2]:
                finais.add(e[4])
            for v in proximos:
                if v not in vistos:
                    vistos.add(v)
                    fila.append(v)
        print(f"{consumidor:16} {len(vistos):3} estados, efeitos no fim: {sorted(finais)}")


percorrer()
```

O consumidor sem memória aplica o efeito até três vezes. O que grava o número em uma transação e o efeito em outra pode terminar com *zero*: caiu depois de anotar "já vi" e, quando a mensagem voltou, a descartou. Só a memória gravada junto com o efeito termina sempre em 1.

O caso do meio merece um nome próprio na sua equipe, porque passa em quase todo teste. Ele troca a repetição, que é visível, por uma perda silenciosa. É a escrita dupla da aula anterior, agora do lado de quem recebe. Costuma-se chamar a tabela de números vistos de **inbox**, por simetria.

Esse tipo de exame, em que o programa visita todos os estados alcançáveis, chama-se **verificação de modelo**. Ele prova a propriedade *para o modelo*, com duas quedas e um aviso. Não prova para o seu código. A diferença entre os dois é onde moram os defeitos que restam: um `commit` esquecido, uma biblioteca que confirma o recebimento antes da hora.

## A ordem que o número promete e não cumpre
O desafio da aula mostra o cursor perdendo o aviso 1. Agora dá para medir. A simulação sorteia 20 mil transações, a 40 por segundo. Quase todas são curtas, com média de 20 ms; uma em cem demora 2 segundos. O publicador lê a cada segundo.

```python rodar
import random

sorteio = random.Random(3)


def sortear():
    relogio, lista = 0.0, []
    for numero in range(1, 20_001):
        relogio += sorteio.expovariate(40)
        dura = sorteio.expovariate(50) if sorteio.random() < 0.99 else 2.0
        lista.append((numero, relogio, relogio + dura))
    return lista


transacoes = sortear()


def ler(limite_seguro):
    cursor, saiu, soma = 0, set(), 0.0
    leitura = 1.0
    abertas = list(transacoes)
    while abertas:
        teto = float("inf")
        if limite_seguro:
            for n, comeca, fecha in abertas:
                if comeca > leitura:
                    break
                if fecha > leitura:
                    teto = n
                    break
        prontos = [t for t in abertas if t[2] <= leitura and t[0] < teto]
        for n, comeca, fecha in prontos:
            if n > cursor:
                saiu.add(n)
                soma += leitura - fecha
        if prontos:
            cursor = max(cursor, max(n for n, _, _ in prontos))
        abertas = [t for t in abertas if t[2] > leitura or t[0] >= teto]
        leitura += 1.0
    return len(transacoes) - len(saiu), soma / len(saiu)


for nome, seguro in [("cursor pelo maior número", False), ("cursor com limite seguro", True)]:
    perdidos, espera = ler(seguro)
    print(f"{nome}: {perdidos} perdidos, espera média {espera:.2f} s")
```

O cursor ingênuo perdeu 291 avisos em 20 mil, cerca de 1,5%. São sobretudo as transações longas: ganharam o número cedo e só apareceram quando o cursor já tinha passado. Nenhum erro, nenhuma linha no log. O manual do PostgreSQL avisa por que o número não serve de relógio: ele é entregue fora do controle da transação, não volta se ela for desfeita e pode deixar buracos [@pgsequence]. Então o publicador que vê 1, 3 e 4 não sabe se o 2 foi cancelado ou se ainda vem.

A segunda linha mostra um conserto. Antes de ler, o publicador descobre qual é a transação aberta mais antiga e só lê o que é anterior a ela. Tudo abaixo desse limite já terminou, confirmado ou desfeito, e nada mais pode aparecer ali. A perda some. A espera média mais que dobra, porque uma transação longa segura *todos* os avisos que vieram depois dela. Um relatório de vinte minutos rodando no mesmo banco, se abrir uma transação de escrita, segura vinte minutos de avisos.

No PostgreSQL, o limite existe pronto. O trecho abaixo é para leitura e não foi executado aqui; a coluna `xid` guarda o número da transação que inseriu a linha.

```sql
create table outbox (
  n     bigint generated always as identity primary key,
  xid   xid8 not null default pg_current_xact_id(),
  conta text not null,
  fato  jsonb not null
);

select n, conta, fato
from outbox
where xid < pg_snapshot_xmin(pg_current_snapshot())
  and (xid, n) > (:ultimo_xid, :ultimo_n)
order by xid, n
limit 500;
```

As funções são documentadas: uma devolve o número da transação atual, e a outra, a transação mais antiga ainda ativa no retrato [@pginfo].

## Uma armadilha dentro do conserto
Esse cursor não perde avisos. Será que respeita a ordem dos fatos de uma mesma conta? A intuição diz que sim: a conta fica travada por quem a altera, então os avisos dela saem em fila. O modelo a seguir segue duas transações que mexem na conta 7. A transação 5 começou antes, fez outra coisa e depois *esperou* a conta, que estava com a transação 7. A 7 confirmou primeiro. A transação 6 não tem relação com o caso e demora.

```python rodar
eventos = {"a": {"conta": 7, "numero": 1, "xid": 7}, "b": {"conta": 7, "numero": 2, "xid": 5}}
momentos = [
    ("a confirmada, b e 6 abertas", ["a"], {5, 6}),
    ("b confirmada, 6 aberta", ["a", "b"], {6}),
    ("tudo confirmado", ["a", "b"], set()),
]
por_xid, por_marca = [], []
for nome, visiveis, abertas in momentos:
    piso = min(abertas, default=8)
    novos = [e for e in visiveis if eventos[e]["xid"] < piso and e not in por_xid]
    por_xid += sorted(novos, key=lambda e: eventos[e]["numero"])
    novos = [e for e in visiveis if e not in por_marca]
    por_marca += sorted(novos, key=lambda e: eventos[e]["numero"])
    print(f"{nome:28} por xid {por_xid}  por marca {por_marca}")
```

O fato `a` aconteceu antes de `b`, porque `b` só pôde escrever depois que `a` liberou a conta. Ainda assim, lendo por número de transação, `b` sai antes. A transação 5 é mais *antiga* que a 7, mas confirmou depois. Enquanto a 6 estiver aberta, o limite libera a 5 e segura a 7.

A coluna da direita, com marca de envio e ordem por `n`, acerta. Quando `b` está visível, `a` também está, porque `a` confirmou antes de `b` sequer inserir. E `a` recebeu um `n` menor, desde que o número seja pedido *depois* de travar a conta. Esta análise é da aula, feita sobre o modelo acima, e não de uma das obras citadas. Ela leva a três regras:

- Se a ordem por conta importa, trave a conta antes de inserir no outbox.
- Com marca de envio e um único publicador, ordene por `n`.
- Com cursor por transação, leve no aviso a versão da conta e deixe o consumidor ordenar.

## Dois publicadores ao mesmo tempo
Um publicador só é um ponto único de parada. Dois, lendo a mesma tabela, publicam tudo em dobro, a não ser que dividam as linhas. O PostgreSQL oferece a trava que Gray pediu em 1995: ao ler para alterar, o comando pode pular as linhas que outro já travou. O manual é claro sobre a natureza do recurso: ele dá uma visão *incoerente* dos dados, inadequada para uso geral, e serve para várias pessoas consumirem uma tabela que funciona como fila [@pgselect].

```sql
begin;
select n, conta, fato from outbox
where enviado = 0
order by n
limit 100
for update skip locked;
-- publica, espera a confirmação do canal e marca
commit;
```

O trecho também é só para leitura. O preço da incoerência aparece na ordem. O publicador A trava o aviso 1 da conta 7. O publicador B pula o 1, pega o 2 da mesma conta e publica primeiro. A saída usual é dividir por *conta*, e não por linha: cada publicador cuida de um conjunto fixo de contas, por exemplo pelo resto da divisão de um número calculado a partir da conta. A ordem passa a valer dentro da conta, que é onde o negócio precisa dela. O roteador do Debezium segue a mesma lógica no destino: usa o identificador do agregado como chave da mensagem, para manter a ordem dentro da partição [@debezium].

Dois livros põem o peso em lugares diferentes. Ao descrever o padrão, Khononov trata de não perder o aviso, e não fala de ordem [@khononov2021, p. 145-147]. Kleppmann trata as duas exigências juntas: quem mantém um dado derivado costuma depender da ordem das mudanças, e muitas filas a perdem ao reentregar o que não foi confirmado [@kleppmann2017, p. 507]. Se o seu consumidor mantém uma cópia, siga o segundo.

## Ler o log em vez da tabela
O banco já mantém uma lista de tudo o que foi confirmado: o log de transações. Ler dele resolve de uma vez a consulta repetida e o problema do cursor, porque as transações aparecem na ordem em que confirmaram. A aula de CDC explica o mecanismo. Aqui interessam duas consequências para o outbox.

A primeira é que a entrega continua sendo ao menos uma vez. A posição de leitura é gravada de tempos em tempos, e depois de uma queda o PostgreSQL pode voltar a uma posição anterior e reenviar mudanças recentes. O manual deixa com o cliente a tarefa de lidar com a repetição [@pgdecoding]. O teorema do publicador continua valendo; mudou o lugar onde a marca é gravada.

A segunda é que o log fica preso ao leitor. Enquanto o leitor não avança, o banco guarda tudo o que ele ainda não leu, mesmo que ele esteja desligado há dias, e isso ocupa disco [@pgdecoding]. Com leitura por consulta, um publicador parado faz a tabela de saída crescer. Com leitura do log, um publicador parado pode encher o disco do banco *de pagamentos*. O alarme sobre o leitor deixa de ser um detalhe de integração e passa a proteger o sistema principal.

Existe até um outbox sem tabela. O PostgreSQL permite gravar uma mensagem diretamente no log, como parte da transação atual, para ser lida por quem acompanha o log [@pgadmin]:

```sql
begin;
insert into pagamentos values ('p1', 250);
select pg_logical_emit_message(true, 'outbox', '{"id": "p1", "fato": "pago"}');
commit;
```

O primeiro argumento pede que a mensagem pertença à transação; com `false`, ela sairia mesmo se a transação fosse desfeita, e o aviso falso estaria de volta. O ganho é não ter tabela para limpar. O preço é não ter tabela para *consultar*: a pergunta "o que está pendente?" deixa de ter resposta em SQL.

## Quando a transação só cobre um documento
Há bancos em que a atomicidade alcança um documento e para ali. Khononov guarda os avisos pendentes dentro do próprio registro do agregado, gravados junto com o estado [@khononov2021, p. 146]. A propriedade "sem invenção" fica de pé. Os custos seguintes são da aula. O documento cresce até a limpeza. Marcar como enviado disputa o registro com quem está fazendo negócio. E achar os pendentes exige um índice que atravesse todos os documentos. Em troca, a ordem dentro do agregado já vem pronta: é a posição na lista.

# quebre
## O que cada autor quer dizer com "exatamente uma vez"
O programa de pontos errou por confiar em uma entrega única. Muita documentação promete algo com esse nome, e a pesquisa também. Quem está certo?

::: debate Entrega, processamento ou efeito
**Em geral, não dá.** Burckhardt e colegas, que descreveram o motor de fluxos Netherite, dizem que a garantia de processar cada mensagem exatamente uma vez não pode ser implementada em geral. Ao se recuperar de uma queda, parte do progresso se perde, algum código roda de novo, e ele pode repetir um efeito irrevogável em um serviço externo [@burckhardt2021, p. 5]. Eles propõem uma garantia com outro nome, em que a reexecução descarta os efeitos *internos* que dependiam da tentativa perdida.

**Dá, dentro de um limite.** Zhang e colegas anunciam semântica de exatamente uma vez no Beldi, para funções sem servidor. Fazem isso registrando cada operação em um log no banco, com um número de passo. O custo medido foi de 2,4 a 3,3 vezes a mediana do tempo de resposta no ponto de saturação, e menos de 2 vezes com carga baixa [@zhang2020, p. 1188]. Kraft e colegas anunciam o mesmo no Apiary, gravando a saída da função na mesma transação dos dados. E declaram a condição: funções determinísticas, e toda chamada externa idempotente [@kraft2022, p. 3].

**Depende de onde o resultado mora.** O manual do Kafka recomenda ler as letras miúdas de quem promete exatamente uma vez. Ele sustenta a garantia quando se lê e se escreve em tópicos do próprio Kafka. Para outros destinos, sugere guardar a posição de leitura no mesmo lugar que o resultado [@kafkadesign].
:::

**Os três dizem a mesma coisa** com ênfases diferentes. O efeito único existe *dentro* do alcance de uma transação que cubra a memória e o efeito. Fora dela, a cooperação do destino é obrigatória. A regra do Apiary para chamadas externas é a letra miúda que o manual do Kafka manda procurar. Quando alguém disser "exatamente uma vez", pergunte: *uma vez o quê, e até onde?*

## A memória do consumidor também acaba
Guardar todos os números para sempre não cabe no orçamento de ninguém. Então as equipes guardam por um prazo. Veja quanto ocupa, com 40 avisos por segundo e números de 16 bytes, sem contar índice nem cabeçalho de linha.

```python rodar
CHEGA = 40
print("guardar por   números na tabela   só os números (16 bytes)")
for nome, segundos in [
    ("1 hora", 3_600),
    ("1 dia", 86_400),
    ("7 dias", 604_800),
    ("30 dias", 2_592_000),
]:
    linhas = CHEGA * segundos
    print(f"{nome:12}  {linhas:17,}   {linhas * 16 / 1e6:12,.0f} MB")
```

O prazo cria uma hipótese nova: nenhuma cópia chega depois dele. Ela é falsa em pelo menos três situações comuns. O publicador fica parado por dias e volta. Alguém reprocessa um período antigo de propósito. Um banco é restaurado de uma cópia, e as marcas de envio voltam no tempo. O prazo precisa ser *maior que a cópia mais atrasada possível*, incluindo as que são obra de pessoas, e quem opera precisa saber qual é.

## Versão em vez de lista: menor, e diferente
Uma alternativa guarda uma linha por conta: a maior versão já aplicada. Ela não cresce com o tempo. Mas não é equivalente. Compare as duas com avisos de limite que chegam fora de ordem e com uma repetição.

```python rodar
fila = [(1, 100), (3, 80), (2, 90), (3, 80)]
vistos, saldo_ids = set(), []
maior, saldo_versao = 0, []
for versao, limite in fila:
    if versao not in vistos:
        vistos.add(versao)
        saldo_ids.append(limite)
    if versao > maior:
        maior = versao
        saldo_versao.append(limite)
print("Por conjunto de números:", saldo_ids, "termina em", saldo_ids[-1])
print("Por maior versão:       ", saldo_versao, "termina em", saldo_versao[-1])
```

A lista de números aplicou os três avisos distintos e terminou no limite *antigo*, porque o 2 chegou depois do 3. A versão descartou o 2 e terminou certa. Para avisos que carregam o **estado inteiro** ("o limite agora é 80"), a versão é melhor: menor e indiferente à ordem. Para avisos que carregam uma **mudança** ("some 10 pontos"), ela é errada, porque descarta para sempre uma soma que só chegou atrasada. A forma do aviso decide a forma da memória. Saltzer, Reed e Clark deram um exemplo da mesma família em 1984: um repositório em que cada escrita leva o identificador do objeto e sua versão não precisa que a rede elimine cópias, porque o próprio dado já as revela [@saltzer1984].

## Repetir não é refazer igual
Um consumidor pode ser cuidadoso e errar mesmo assim, se a segunda execução *decidir diferente* da primeira. Imagine um consumidor que lê o aviso, consulta a tabela de bônus do dia e chama o serviço de brindes com o prêmio calculado. Ele cai depois da chamada. No dia seguinte, a repetição consulta outra tabela, calcula outro prêmio e o envia com outro número. O serviço de brindes vê dois pedidos legítimos. Burckhardt e colegas apontam esse limite: idempotência não esconde a falha quando o reprocessamento produz efeitos diferentes, porque os dois ficam [@burckhardt2021, p. 5].

O remédio é decidir uma vez. O consumidor grava a decisão, com o número que usará na chamada, e só então chama. Ou seja: o consumidor também tem um outbox.

## A cópia que nasce antes do outbox
As quatro promessas começam quando o fato é gravado. Imagine que Lia toca em "pagar", o sinal cai, e a tela mostra erro. O servidor gravou o pagamento. Lia toca de novo, e nasce um segundo, com outro número. O outbox entrega os dois, e o consumidor cuidadoso aceita ambos, porque são avisos diferentes. Nenhuma peça falhou.

É o argumento das pontas aplicado a dados: rede, transação e processador de fluxo só eliminam repetições no próprio trecho. Kleppmann conclui que o identificador precisa nascer em quem pede e atravessar o caminho inteiro, até uma regra de unicidade no banco recusar o segundo [@kleppmann2017, p. 517-519]. A consequência para o outbox é da aula: derive o número do aviso do número do *pedido*, e não de um contador do servidor. Como receber esse número está em [aula:idem].

## A tabela que nunca para de mudar
Um outbox saudável tem poucas linhas pendentes e muita rotatividade. Isso é um uso estranho para um banco relacional. No PostgreSQL, alterar ou apagar uma linha deixa para trás uma versão morta, que uma limpeza recolhe depois. O manual avisa que a limpeza comum pode não ser satisfatória quando há muitas versões mortas por causa de alteração ou exclusão em massa, e que reduzir o arquivo exige reescrever a tabela [@pgvacuum]. Cada aviso marcado como enviado e depois apagado produz duas dessas versões.

Três escolhas reduzem o atrito. Um índice parcial, que cobre só as linhas pendentes, mantém pequena a estrutura que o publicador consulta. O exemplo de lotes da parte "Preveja" usa um. Dividir a tabela por dia permite descartar um dia inteiro sem apagar linha a linha. E a leitura pelo log dispensa a marca, então a tabela só recebe inserções. Em qualquer caso, apagar logo depois de publicar destrói a melhor prova que você teria em um incidente, e o trabalho de Tallinn preferiu guardar uma semana por esse motivo [@matsel2023, p. 30].

## O banco volta no tempo, e o número se repete
Este defeito aparece só depois de um desastre, quando ninguém tem calma para investigá-lo. O banco do serviço é restaurado de uma cópia feita minutos antes. A tabela de saída volta também, com o contador dos números. O próximo fato recebe um número que *já foi usado* e que os consumidores já viram.

Algo parecido já aconteceu sem restauração nenhuma. Em um incidente do GitHub, uma cópia atrasada do MySQL foi promovida a líder, e o contador dela entregou de novo chaves que a líder antiga já tinha usado. As mesmas chaves serviam de referência em um Redis, e dados privados apareceram para as pessoas erradas [@kleppmann2017, p. 157-158]. A troca de líder também pode voltar o tempo.

```python rodar
import sqlite3


def abrir(copia=None):
    banco = sqlite3.connect(":memory:")
    if copia:
        copia.backup(banco)
    else:
        banco.execute("create table outbox (n integer primary key, epoca text, fato text)")
    return banco


def gravar(banco, epoca, fato):
    with banco:
        banco.execute("insert into outbox (epoca, fato) values (?, ?)", (epoca, fato))


def consumir(linhas, chave):
    vistos, aplicados = set(), []
    for linha in linhas:
        if chave(linha) not in vistos:
            vistos.add(chave(linha))
            aplicados.append(linha[2])
    return aplicados


banco = abrir()
gravar(banco, "e1", "p1 pago")
copia = abrir(banco)
gravar(banco, "e1", "p2 pago")
canal = banco.execute("select * from outbox").fetchall()

voltou = abrir(copia)
gravar(voltou, "e2", "p3 pago")
canal += voltou.execute("select * from outbox").fetchall()

print("Canal:", canal)
print("Só o número:   ", consumir(canal, lambda x: x[0]))
print("Época e número:", consumir(canal, lambda x: (x[1], x[0])))
```

O pagamento `p3` é verdadeiro, foi publicado, e o consumidor cuidadoso o jogou fora como repetição do `p2`. A memória que protegia contra cópias virou a causa da perda. A propriedade de identidade foi violada no sentido contrário ao habitual: dois avisos *diferentes* com o mesmo número.

Há duas saídas. Uma é usar um identificador aleatório grande, que não depende do contador. Outra é a do exemplo: uma **época**, trocada por quem restaura, faz parte da identidade. A primeira dispensa lembrar de algo no pior dia; a segunda mantém o número curto e em ordem. Nos dois casos resta um problema que nenhum identificador resolve. O aviso do `p2` já saiu, e o banco restaurado não conhece esse pagamento. O canal agora sabe mais do que a fonte da verdade, e só a comparação por chave, nos dois sentidos, mostra isso. A análise e o exemplo são da aula.

## Quatro defeitos de projeto que o padrão não evita
**O aviso que mostra a tabela por dentro.** Se o conteúdo do aviso é a linha do banco convertida em texto, os outros times passam a depender das suas colunas. O aviso é um contrato, com nome, versão e campos escolhidos.

**O aviso que só aponta.** "Algo mudou na conta 7, venha ver" parece econômico. Quando o consumidor consulta, a conta já mudou de novo, e o estado intermediário se perdeu. Às vezes é o que se quer; precisa ser uma decisão.

**Uma linha que trava todas.** Um aviso grande demais para a fila falha sempre. Se o publicador insiste nele para manter a ordem, tudo para. Se o pula, a ordem se quebra. Não há resposta geral: ou a ordem daquela conta vale a parada, ou o aviso vai para a fila do que falhou, que tem aula própria.

**A equipe que esquece de escrever a linha.** O padrão garante que o aviso *gravado* sai. Se um caminho do código altera o pagamento e não insere no outbox, ninguém percebe. Richardson registra esse risco entre as desvantagens [@richardson]. Reunir a mudança e o aviso em uma única função, e conferir por chave as duas tabelas, é mais eficaz do que lembrar as pessoas.

# agora
## Exercícios com solução

::: exercicio Ler o contrato
Diga qual das quatro propriedades da definição cada situação viola. (a) O publicador gera um número novo a cada tentativa. (b) O aviso é inserido em uma transação aberta logo depois do `commit` do pagamento. (c) O publicador apaga a linha antes de o canal confirmar. (d) Uma rotina reprocessa avisos de um pagamento que foi estornado.

::: solucao
(a) Identidade. As cópias deixam de ser reconhecíveis, e o cuidado do consumidor perde o efeito.

(b) Sem esquecimento. São duas confirmações, e a queda entre elas perde o aviso. É a escrita dupla da aula anterior com tabelas no lugar da fila.

(c) Sem esquecimento. É marcar antes de publicar, com outro nome.

(d) Nenhuma. O pagamento aconteceu, e o aviso é verdadeiro. O estorno é outro fato, com outro aviso. Se o consumidor se confunde, o problema está na ordem ou no significado, e não no padrão.
:::
:::

::: exercicio Dimensionar
Um serviço confirma 120 fatos por segundo no pico. A equipe aceita que uma parada de 10 minutos da fila seja absorvida em no máximo 15 minutos depois da volta. Quantas linhas por segundo o publicador precisa levar? Com ciclo de 1 segundo, qual o tamanho mínimo do lote?

::: solucao
O acúmulo é $120 \times 600 = 72.000$ linhas. Para zerar em 900 segundos, $\mu - 120 = 72.000 / 900 = 80$, logo $\mu = 200$ linhas por segundo. Com um ciclo por segundo, o lote precisa ter ao menos 200 linhas, *e* a publicação do lote precisa caber no segundo. Se publicar 200 mensagens leva 1,5 segundo, o ciclo real é de 1,5 segundo e a capacidade cai para cerca de 133 por segundo. A volta passaria a levar $72.000 / 13{,}3$, cerca de 90 minutos. Meça a publicação com o canal real antes de confiar na conta.
:::
:::

::: exercicio Escolher a memória
Para cada aviso, escolha entre lista de números e maior versão por conta, e justifique. (a) "Endereço do cliente 9 agora é X". (b) "Creditar 30 reais na conta 7". (c) "Pedido 5 mudou de pago para enviado".

::: solucao
(a) Maior versão. O aviso leva o estado inteiro, e um atrasado pode ser descartado.

(b) Lista de números. Cada crédito conta, em qualquer ordem. Descartar um atrasado seria perder dinheiro.

(c) Depende. Se o consumidor só mostra a situação atual, maior versão. Se ele reage a *cada* mudança, por exemplo mandando uma mensagem ao cliente no envio, precisa de todas: lista de números, e talvez espera pela versão que falta. A mesma mensagem pede memórias diferentes em consumidores diferentes. Por isso a memória pertence a quem consome.
:::
:::

::: exercicio Duas quedas e um lote
Um publicador lê lotes de $B$ avisos, publica um por um e marca o lote inteiro no fim. Ele sofre $k$ quedas antes de conseguir marcar o primeiro lote. Qual o número máximo de mensagens que o canal recebe por esse lote? O que muda se ele marca cada aviso logo depois de publicá-lo?

::: solucao
No pior caso, cada tentativa que cai publicou os $B$ avisos e caiu antes de marcar. São $kB$ mensagens, mais as $B$ da tentativa que terminou: $(k + 1)B$ no total, das quais $kB$ são repetidas.

Marcando um a um, uma queda só pode repetir o aviso que estava entre publicar e marcar. O máximo passa a ser $B + k$. O preço é uma transação por aviso em vez de uma por lote. Um meio-termo é marcar a cada $m$ avisos: até $km$ repetidas, com $B/m$ transações. A escolha de $m$ troca trabalho constante por repetição rara, como o Wormhole fez com o tempo.
:::
:::

::: exercicio Qualificação: ordem por conta com marca de envio
Considere um único publicador, que executa em sequência: lê as linhas confirmadas com `enviado = 0`, em ordem de `n`, até um limite $B$; publica nessa ordem; marca. Toda transação que altera uma conta trava a conta antes de pedir o número `n` e só a solta ao terminar. Prove que, sem quedas, os avisos de uma mesma conta são publicados na ordem em que as transações confirmaram. Depois diga o que acontece com a prova quando há quedas, e quando há dois publicadores.

::: solucao
Sejam $a$ e $b$ dois avisos da mesma conta, com a transação de $a$ confirmada antes da de $b$. As duas travam a conta, então a de $b$ só obteve a trava depois que a de $a$ terminou. Como `n` é pedido com a trava na mão, $n_a < n_b$. E, no instante em que $b$ fica visível, $a$ já está visível.

Considere a leitura em que $b$ aparece pela primeira vez em um lote. Nessa leitura, $a$ está visível. Há dois casos. Se $a$ já foi marcado, foi publicado antes. Se não foi, $a$ satisfaz o mesmo filtro e tem $n$ menor. Um lote com os menores $n$ que contém $b$ contém também todo pendente com $n$ menor, logo contém $a$, e o publica antes de $b$.

Com quedas, o canal pode receber $a, b, a, b$: a repetição do lote recomeça do $a$. A *primeira* aparição de cada aviso continua em ordem, e é isso que a prova garante. O consumidor precisa descartar o segundo $a$, e com memória por número ou por versão ele o faz.

Com dois publicadores, a frase "se $a$ não foi marcado, está no meu lote" deixa de valer: $a$ pode estar no lote do outro, travado e ainda não publicado. A prova volta a valer se todos os avisos de uma conta pertencem ao mesmo publicador. Repare no que a prova *usou*: a trava da conta. Se um caminho do código insere no outbox sem travar a conta, ela cai no primeiro parágrafo.
:::
:::

## Um roteiro de pesquisa que cabe em um semestre
**Pergunta.** Quanto a leitura periódica e a leitura do log diferem em atraso e em custo para o banco, em operação normal e na volta de uma parada?

**Método.** Um banco e uma fila em contêineres, na sua máquina. A mesma carga, com chegadas sorteadas e semente fixa. Três publicadores: ciclo fixo, ciclo que se adapta, leitura do log. Três cenários: carga estável, transação longa em paralelo, e fila fora por 10 minutos. Cada combinação repetida ao menos dez vezes, em ordem sorteada.

**Medida.** Atraso do `commit` até o canal, com mediana e percentil 99; leituras e escritas do banco por aviso; tempo até zerar; tamanho máximo do log retido; repetidos por queda provocada.

**Ameaças.** Uma máquina só esconde a rede e faz os processos disputarem o mesmo disco. As configurações de fábrica favorecem quem foi ajustado para elas. O resultado vale para a carga testada, e a comparação de *formas* das curvas é mais transportável que os números.

# lembrar
## O que ainda se discute
**O padrão deveria existir?** O outbox é código que cada equipe reescreve. Em 2021, Laigner e colegas concluíram que faltam abstrações viáveis e eficientes para enfileirar com garantia transacional em microsserviços, e apontaram uma causa: os bancos que oferecem fila embutida obrigam os clientes a usar a mesma instância [@laigner2021, p. 3356]. É o velho dilema de Gray com outra roupa. Ou a fila mora no banco, e todos dependem dele, ou mora fora, e alguém escreve o publicador.

Uma linha de pesquisa quer mover a fronteira da transação para dentro da plataforma. No MIT, Ophelia Zhu avaliou em 2024 o DARQ, em que consumir mensagens, mudar o estado e enviar novas mensagens formam um passo atômico só. Nessa abstração, perda, repetição e descarte de cópias deixam de ser assunto da aplicação [@zhu2024, p. 17]. Seria o outbox e o inbox embutidos. A própria autora lista o que falta: a versão de comparação não foi concluída e a recuperação de falhas não estava implementada, então o desempenho durante uma queda não foi medido [@zhu2024, p. 43-44]. Para uma técnica cuja razão de ser é a falha, essa é a medição que decide.

::: aberto Provar a ordem com publicadores que mudam de número
Dividir contas entre publicadores preserva a ordem enquanto a divisão não muda. Quando um publicador entra ou sai, uma conta troca de dono, e por um instante os dois podem ter avisos dela em mãos. O manual do Debezium trata a chave do agregado como a peça que mantém a ordem no destino [@debezium], mas a troca de dono na *origem* fica por conta de quem escreve o publicador. A pergunta: qual é o menor protocolo de troca que preserva a ordem por conta sem parar as outras? O método natural é modelar a troca e verificar todos os estados, como fizemos com o consumidor, e depois injetar trocas em uma implementação. A ameaça é o tamanho do modelo: poucos publicadores e poucos avisos podem esconder um defeito que só aparece com três donos em sequência.
:::

::: aberto Medir a repetição que chega de verdade
O prazo de memória do consumidor depende da cópia mais atrasada, e não encontrei medição pública dessa distribuição em sistemas reais. A pergunta: em um ano de operação, quantas cópias chegam, com que atraso, e quantas vêm de quedas, de reprocessamento humano ou de restauração? O dado existe em qualquer consumidor que registre as cópias descartadas com a hora. A ameaça é a raridade: os atrasos que importam são os extremos, e um ano pode conter um só. Se a cauda for curta, prazos pequenos se justificam; se ela for dominada por ação humana, o prazo é uma questão de processo, e não de engenharia.
:::

## Adotar em um sistema que já está no ar
Raramente se começa do zero. O caso comum é um serviço que já faz escrita dupla e precisa sair dela sem parar. A ordem dos passos importa, e ela vai do consumidor para o produtor.

1. **Primeiro, os consumidores aprendem a reconhecer repetição.** Durante a troca haverá cópias. Fazer isso antes é seguro, porque um consumidor idempotente funciona também com entrega única.
2. **O aviso ganha um número estável**, ainda no caminho antigo. Se o caminho antigo e o novo derem números diferentes ao mesmo fato, o consumidor não reconhece a cópia. O número precisa sair do fato, por exemplo do identificador do pagamento somado ao tipo do aviso.
3. **O serviço passa a gravar a linha de saída**, na transação, sem que ninguém a publique. Compara-se por alguns dias a tabela com o que saiu pelo caminho antigo. As diferenças encontradas são a medida, enfim real, do que a escrita dupla perdia.
4. **O publicador é ligado, com os dois caminhos ativos.** Tudo chega duas vezes, de propósito, e o passo 1 absorve.
5. **O caminho antigo é desligado.** A volta atrás é religá-lo.

O terceiro passo é o que as equipes pulam, e é o único que produz evidência. Ele responde com dados do próprio sistema à pergunta que a aula anterior deixou sem número público: quantos avisos se perdem. A sequência é uma proposta da aula, montada a partir das propriedades da definição.

### O terceiro passo produz um número que ninguém pediu
Há um motivo humano para pular o terceiro passo: ele conta quanto o sistema falhava **antes**. A cena é composta e fictícia, com números inventados.

Uma empresa de ônibus vende recarga de cartão pelo celular. A equipe de Benedito roda a comparação por dez dias. São 52.400 recargas, e 47 ficaram sem aviso: o dinheiro saiu, e o validador do ônibus nunca soube. O serviço está no ar há 425 dias. Se a proporção foi sempre essa, perto de 2.000 recargas se perderam, algo entre 1.500 e 2.700 pela incerteza da contagem. A R$ 40 cada, são uns R$ 80 mil pagos por passagens que não existiram.

Benedito mostra o número a Samira, que chefia o atendimento. Ela fica quieta e abre outra planilha. Nesses 425 dias houve 212 reclamações de "recarreguei e não caiu". A equipe dela encerrou 188 com o texto padrão: "verifique se o número do cartão foi digitado corretamente". Samira fez o que o painel permitia. O painel mostrava o pagamento, e não mostrava a falta do aviso.

### Três respostas razoáveis
Otávio, o gerente, prometeu a novidade para a segunda-feira. As opções estão na mesa, e nenhuma é de má-fé.

- **Ligar e seguir.** "Consertamos. Para que assustar?" A data fica de pé. As pessoas que perderam a recarga continuam sem saber, e Samira continua com 188 respostas erradas assinadas pela equipe dela.
- **Investigar tudo primeiro.** Seis semanas para achar caso por caso. O número sai exato. Até lá, quem sabe do defeito vê a equipe de atendimento repetir o texto padrão todo dia.
- **Contar agora, com o que se sabe.** O texto padrão cai hoje. A devolução começa pelas 47, que têm nome. As antigas são procuradas em seguida. A data atrasa duas semanas.

Benedito escolhe a terceira, e o preço é dele. A primeira manchete interna sobre o trabalho que ele fez bem será o defeito que o trabalho revelou. Haverá quem diga "então era culpa de vocês", e em parte era: a escrita dupla saiu daquela equipe, dois anos antes, com a pressa daquele momento.

### O que se sabe sobre admitir
Peter Kim e colegas pediram a estudantes de administração que avaliassem uma pessoa candidata a um cargo de contabilidade, acusada de ter preenchido mal uma declaração de imposto. A falta era a mesma para todos. Mudava a explicação: para uns, falta de conhecimento; para outros, intenção. Quando parecia falta de competência, **pedir desculpa** recuperou mais confiança do que negar. Quando parecia falta de integridade, ocorreu o contrário [@kim2004; @duggan2004].

Isso não recomenda negar. No mesmo trabalho, a confiança só se recuperou quando o que veio à tona depois combinava com a resposta dada antes [@duggan2004]. São cenas gravadas, com estudantes, e uma decisão de contratação. Lemos o resumo e o relato da universidade de um dos autores. A inferência seguinte é da aula: uma janela esquecida entre dois sistemas é falha de competência, e se admite. O silêncio de quem **já sabe** muda a falta de lugar. No dia em que o número vazar, a pergunta deixará de ser "como isso falhou?" e passará a ser "desde quando vocês sabiam?".

**Um degrau acima.** Uma principal inclui no plano, antes de ligar a comparação, a linha "quem recebe este número, e em quantas horas". Depois que ele existe, a conversa já nasce torta. Uma diretora olha para as 188 respostas. O atendimento era medido pelo tempo de encerrar a reclamação, e o painel de sistemas, por estar no ar. As duas metas estavam verdes. Juntas, elas premiaram quem respondia depressa que o erro era do passageiro, e foi a direção que as escolheu.

::: exercicio Conte antes que descubram
Escreva a mensagem de Benedito a Otávio e a Samira, em até sete frases, no dia em que o número aparece.
:::
::: solucao
Uma versão: "Comparamos dez dias de recargas: em 47 de 52.400, o passageiro pagou e o crédito não chegou ao ônibus. O defeito é do nosso programa e existe desde o início do serviço. Se a proporção foi a mesma, são cerca de 2.000 casos em 425 dias; esse total é estimativa, e os 47 são certos. Samira, peço que o texto padrão pare hoje, porque ele diz que o erro foi da pessoa. Amanhã às 10h entrego os 47 cartões para devolução, e na sexta digo como vamos achar os antigos. Otávio, recomendo adiar a troca em duas semanas para fazer isso. A mudança que começou essa comparação também impede que o caso se repita."

**Correção, de 0 a 5.** Diz de quem é o defeito na primeira metade da mensagem (1). Separa o que foi contado do que foi estimado (1). Pede a única ação que não pode esperar, com o motivo (1). Dá data para as pessoas prejudicadas, e não só para o sistema (1). Deixa a boa notícia por último e curta (1). Avisar passageiros em público, e o que a lei manda devolver, passa pela direção e pelo jurídico: a mensagem pede essa decisão, e não a toma.
:::

## O que levar para uma revisão de arquitetura
O outbox troca um defeito que ninguém vê por três custos que se veem: atraso, repetição e uma tabela para cuidar. A troca é boa quando o fato tem valor e o destino tolera espera. Antes de aprovar, peça cinco respostas por escrito. Quem insere a linha, e como se garante que nenhum caminho a esquece? Qual a idade máxima aceita para a linha mais velha, e quem é avisado? Qual a folga do publicador na volta de uma parada? Para quais avisos a ordem importa, e que trava a sustenta? Quanto tempo o consumidor lembra, e qual é a cópia mais atrasada que ele pode receber?

E uma sexta, que decide se o padrão é necessário: o aviso pode ser *calculado* a partir do estado? Se um consumidor consegue perguntar "o que mudou desde ontem?" e isso atende ao negócio, uma leitura diária é mais simples de operar do que qualquer publicador.
