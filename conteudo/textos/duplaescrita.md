# ideia
## Uma definição que permite provar alguma coisa
A frase "existe um instante entre os dois passos" já contém o problema. Falta dizer com precisão o que é um passo e o que é um sistema separado, porque é daí que sai a prova.

::: definicao Escrita dupla
Um programa faz uma **escrita dupla** quando precisa que dois recursos, A e B, passem a registrar o mesmo fato, cada recurso confirma a sua escrita sozinho, e nenhum mecanismo cobre as duas confirmações. O estado conjunto é um par $(a, b)$, com $a, b \in \{0, 1\}$, em que 1 significa "este recurso já registrou o fato". Os estados $(0, 0)$ e $(1, 1)$ são **concordantes**. Os estados $(1, 0)$ e $(0, 1)$ são **divergentes**.
:::

**O alcance da confirmação decide.** O que torna dois recursos separados não é a máquina em que rodam nem o fabricante. Duas tabelas do mesmo banco, gravadas na mesma transação, são um recurso só. Duas tabelas do mesmo banco, gravadas em duas transações, são dois recursos, e o problema volta inteiro. A pergunta útil em uma revisão de código é: *qual é a instrução que confirma, e o que ela alcança?*

Repare também que a definição não fala em fila. O segundo recurso pode ser um cache, um índice de busca, outro banco, um arquivo, o serviço de e-mail ou a API de outro time. Kleppmann, Beresford e Svingen partem justamente dessa lista: índices de busca, armazéns de dados, processamento de fluxo e caches guardam cópias ou visões de um dado que mora em outro lugar, e por isso uma mudança em um precisa chegar ao outro [@kleppmann2019, p. 44].

## O nome é recente, o problema tem quase cinquenta anos
Em 1978, Jim Gray descreveu um caso que qualquer pessoa que trabalhe com pagamentos reconhece. Um computador em Tóquio precisa debitar uma conta, e um terminal em Füssen, na Alemanha, precisa abrir a gaveta com o dinheiro. Se só uma das coisas acontece, alguém sai no prejuízo [@gray1978, p. 466]. Ele apresenta o caso logo depois da história de dois generais que só vencem se atacarem juntos e só conversam por mensageiros que podem ser capturados. A história serve para mostrar que o protocolo de confirmação em duas fases resolve um problema que não é trivial.

A mesma situação recebeu nomes diferentes conforme quem olhava:

| Quem | Como chama | O que destaca |
|---|---|---|
| Gray, 1978 | confirmação entre participantes | todos confirmam ou todos desfazem |
| Halpern e Moses, 1990 | ataque coordenado | o que cada lado pode *saber* sobre o outro |
| Helland, 2007 | escopos disjuntos de transação | a aplicação que cresce não pode supor transação entre partes |
| Kleppmann e outros, 2019 | transação heterogênea | sistemas de fabricantes diferentes, sem protocolo comum |
| Laigner e outros, 2021 | enfileiramento sem garantia transacional | código real que grava e depois publica |

A diferença entre eles não é de vocabulário. Gray supõe que os participantes aceitam cooperar em um protocolo [@gray1978, p. 466]. Helland parte da suposição oposta: em um sistema que precisa crescer, dois dados que podem ir parar em máquinas diferentes vivem em escopos de transação disjuntos, e a lógica de negócio tem de ser escrita sabendo disso [@helland2007]. Ele avisa que suas premissas são afirmadas a partir da experiência, sem justificativa formal. Quem lê os dois como rivais perde o ponto: eles respondem a perguntas diferentes. Gray diz como obter atomicidade quando todos cooperam. Helland diz como viver quando não há cooperação. A escrita dupla é o que sobra quando a equipe se comporta como se estivesse no mundo de Gray e está no de Helland.

## Quatro vizinhos com que ela é confundida
**Atualização perdida.** Duas pessoas leem o mesmo saldo e a segunda gravação apaga a primeira. O problema está em *um* recurso, com duas escritas concorrentes. Na escrita dupla há *um* escritor e dois recursos. As duas falhas podem aparecer juntas, e a segunda parte do desafio da aula mostra como.

**Replicação.** Também há várias cópias, mas a cópia não é responsabilidade do programa. O banco escreve em um lugar, registra a ordem e a transmite. O atraso existe, a divergência permanente não faz parte do desenho.

**Saga.** Uma saga coordena vários passos de negócio, cada um com sua transação, e define como voltar. Ela *precisa* que cada passo grave e avise sem escrita dupla. É cliente da solução, não a solução.

**Consistência eventual.** Este é o equívoco mais caro. Consistência eventual promete que as cópias convergem quando as escritas param. A escrita dupla não promete nada: depois de uma queda na janela, nenhum processo sabe que há algo a corrigir, e a diferença dura para sempre. Dizer "aqui é eventual" só é verdade se você aponta *o mecanismo* que faz convergir. Sem o mecanismo, a palavra certa é divergente.

**Atraso e corrupção.** Kleppmann desfaz a confusão com dois nomes. *Atualidade* é ver o estado recente: quando falta, esperar e ler de novo resolve. *Integridade* é não haver dado perdido nem contraditório: quando falta, esperar não muda nada, e alguém precisa conferir e reparar. Para ele, na maioria das aplicações, a segunda importa muito mais [@kleppmann2017, p. 524-525]. A encomenda que a cozinha ainda vai ler está atrasada. A que ninguém vai ler está perdida, e no caderno as duas têm a mesma cara. Só um prazo as separa, e escolhê-lo faz parte do projeto. A ordem de importância tem exceção, e esta é da aula: o aviso de bloqueio de um cartão roubado que chega inteiro, uma hora depois, não serviu para nada.

# imagine
A padaria acerta em três pontos. O caderno e a cozinha são dois lugares com vida própria. A interrupção pode cair exatamente entre os dois gestos. E ninguém percebe na hora, porque cada lado, olhado sozinho, está coerente.

Ela engana em um. Na padaria, a pessoa volta do telefone e *pode lembrar*. A memória dela sobreviveu à interrupção. Um processo que caiu perde a memória inteira, inclusive a lembrança de que devia algo a alguém. Se quiser uma imagem mais fiel, troque a pessoa: quem volta do telefone é outra, no primeiro dia de trabalho, que só sabe o que está escrito no caderno. Agora a solução aparece sozinha. O caderno precisa ter uma coluna "já avisei a cozinha", e a encomenda precisa nascer com essa coluna em branco, na mesma linha, no mesmo gesto.

A analogia também esconde a escala. Uma padaria esquece um bolo por mês. Um serviço que confirma quarenta transferências por segundo repete o gesto mais de um bilhão de vezes por ano, e nesse volume o improvável vira rotina. A parte "Veja rodando" faz essa conta.

# preveja
## Três palpites errados, e por que são razoáveis
Não encontrei um estudo que tenha medido como pessoas desenvolvedoras preveem o resultado deste caso exato. O que existe é evidência indireta, e ela aponta para três palpites.

**"Se desse errado, apareceria um erro."** É o palpite de quem escolhe "banco 0 e fila 0". A pessoa imagina que uma falha desfaz o que veio antes. Isso é verdade dentro de uma transação, e só dentro dela. Em 2021, Laigner e colegas mostraram um trecho de código aberto que grava uma cotação de seguro no banco, publica na fila logo em seguida e, se a publicação falha, escreve uma linha no log e segue em frente. Eles identificaram o padrão em quatro das nove aplicações de microsserviços que analisaram [@laigner2021, p. 3356]. Ali o erro *aparece*. Ele só não muda nada.

**"A queda é rara demais para importar."** O palpite confunde a chance de uma queda em um pedido com a quantidade de pedidos. E esquece que a queda do processo não é a única forma de ficar no meio: a fila fora do ar produz o mesmo estado, com muito mais frequência.

**"Eu testei e funcionou."** O teste comum passa pelo caminho feliz. Yuan e colegas estudaram 198 falhas relatadas por usuários em cinco sistemas distribuídos (Cassandra, HBase, HDFS, MapReduce e Redis). Entre as 48 catastróficas, 92% vieram do tratamento incorreto de erros que o próprio programa já tinha sinalizado, e em 25% o tratamento ignorava o erro [@yuan2014, p. 256]. São sistemas de infraestrutura, em sua maioria escritos em Java, e não serviços de negócio, então o número não pode ser transportado para o seu. O mecanismo pode: o código que cuida do erro é o menos exercitado, e é nele que a escrita dupla mora.

## Como prever certo
Há um método que dispensa intuição. Escreva os passos que confirmam alguma coisa, em ordem. Corte a lista depois de cada um. Para cada corte, anote o que cada recurso sabe. O programa abaixo faz isso para três roteiros.

```python rodar
from itertools import product

roteiros = {
    "banco, depois fila": ["banco", "fila"],
    "fila, depois banco": ["fila", "banco"],
    "uma transação só": ["banco+fila"],
}
for nome, passos in roteiros.items():
    finais = set()
    for quantos in range(len(passos) + 1):
        feito = "+".join(passos[:quantos])
        finais.add((int("banco" in feito), int("fila" in feito)))
    ruins = sorted(f for f in finais if f[0] != f[1])
    print(f"{nome}: pode parar em {sorted(finais)}")
    print(f"    divergentes: {ruins}")
```

Os dois primeiros roteiros têm o mesmo defeito com sinais trocados. O terceiro não tem corte possível no meio, porque só tem um passo. É a única linha sem estado divergente, e nenhuma ordem de passos separados chega lá. A parte "Linha a linha" prova que isso não é azar destes três exemplos.

# rodar
## Quantos avisos se perdem: a conta da janela
A simulação da aula põe a queda em um lugar marcado. Em produção ela cai em qualquer instante. Quantos pedidos ela pega no meio?

Chame de $\lambda$ a taxa de fatos por segundo e de $w$ o tempo entre as duas confirmações. Em média, há $\lambda w$ pedidos dentro da janela em um instante qualquer. É a lei de Little, que tem aula própria neste nível, aplicada a um trecho de código. Uma queda que chega em um instante sem relação com os pedidos perde, em média, esse número de avisos. Com $q$ quedas por ano:

$$ \text{perdidos por queda do serviço} = \lambda \cdot w \cdot q $$

Queda aqui inclui tudo o que mata o processo sem deixá-lo terminar: falta de memória, máquina retirada, e também uma implantação que não espera os pedidos em andamento. Por isso $q$ costuma ser maior do que a equipe imagina.

Existe uma segunda fonte. Se a fila fica fora do ar por uma fração $u$ do tempo e o código segue em frente quando a publicação falha, perde-se todo fato confirmado nesse período:

$$ \text{perdidos por fila fora do ar} = \lambda \cdot u \cdot T $$

em que $T$ é o número de segundos do ano. Compare as duas com números inventados para a aula: 40 fatos por segundo, janela de 5 ms, 20 quedas por dia somando todas as cópias do serviço, e uma fila disponível em 99,95% do tempo.

```python rodar
POR_SEGUNDO = 40
JANELA = 0.005
QUEDAS_POR_DIA = 20
FILA_FORA = 0.0005
SEGUNDOS_NO_ANO = 365 * 86_400

fatos = POR_SEGUNDO * SEGUNDOS_NO_ANO
no_meio = POR_SEGUNDO * JANELA
por_queda = no_meio * QUEDAS_POR_DIA * 365
por_fila = fatos * FILA_FORA
print(f"Fatos no ano: {fatos:,}")
print(f"Pedidos dentro da janela, em média: {no_meio:.2f}")
print(f"Avisos perdidos por queda do serviço: {por_queda:,.0f}")
print(f"Avisos perdidos por fila fora do ar: {por_fila:,.0f}")
print(f"Razão: {por_fila / por_queda:.0f}")
```

A segunda fonte é centenas de vezes maior que a primeira. Isso muda a prioridade. Equipes que discutem a janela de milissegundos costumam ter, no mesmo arquivo, um `except` que registra o erro e continua. O primeiro conserto é esse. Só que ele tem preço: se o serviço passa a recusar o pedido quando a fila não responde, a disponibilidade do serviço vira o produto das duas. Com banco em 99,99% e fila em 99,95%, e supondo falhas independentes, o par fica em cerca de 99,94%, o que dá perto de 5,3 horas por ano em vez de 0,9 hora. A escrita dupla cobra dos dois lados: ou perde avisos, ou empresta ao serviço a indisponibilidade da fila.

```svg alt="Duas barras. A barra das perdas por queda do serviço é um risco fino com 1.460 avisos por ano. A barra das perdas por fila fora do ar ocupa toda a largura, com 630.720." legenda="Barras na mesma escala, com os números inventados da conta acima. A janela famosa é a barra fina. O erro engolido é a barra larga."
<svg viewBox="0 0 400 220" font-family="system-ui"><rect width="400" height="220" fill="#0f1419"/><text x="20" y="34" font-size="16" fill="#e6edf3" font-weight="700">Avisos perdidos em um ano</text><text x="20" y="68" font-size="15" fill="#a9b7c6">Queda do serviço na janela</text><rect x="20" y="78" width="2" height="34" fill="#facc15"/><text x="32" y="101" font-size="17" fill="#facc15" font-weight="700">1.460</text><text x="20" y="146" font-size="15" fill="#a9b7c6">Fila fora do ar e erro ignorado</text><rect x="20" y="156" width="360" height="34" fill="#3f2226" stroke="#fb8b8b" stroke-width="2"/><text x="32" y="179" font-size="17" fill="#fb8b8b" font-weight="700">630.720</text></svg>
```

## A conta confere com a simulação
Fórmula curta merece desconfiança. O programa seguinte sorteia chegadas a uma taxa de 40 por segundo e 20 mil quedas em instantes independentes, e conta quantos pedidos estavam entre a primeira e a segunda escrita quando a queda veio.

```python rodar
import random


def simular():
    sorteio = random.Random(7)
    TAXA, JANELA, HORAS = 40, 0.005, 10
    fim = HORAS * 3600
    quedas = sorted(sorteio.uniform(0, fim) for _ in range(20_000))
    perdidos, i, t = 0, 0, 0.0
    while t < fim:
        t += sorteio.expovariate(TAXA)
        while i < len(quedas) and quedas[i] < t:
            i += 1
        if i < len(quedas) and quedas[i] < t + JANELA:
            perdidos += 1
    print(f"Medido: {perdidos / len(quedas):.3f} avisos perdidos por queda")
    print(f"Conta:  {TAXA * JANELA:.3f}")


simular()
```

A diferença é ruído do sorteio. Leia também o que o resultado *não* diz. Uma média de 0,2 por queda não significa que toda queda perde um quinto de aviso: a maioria não perde nada e algumas perdem um ou mais. Esse é o pior perfil para quem investiga, porque cerca de quatro em cada cinco quedas não deixam rastro, e a quinta parece um caso isolado.

::: limite O que o modelo supõe
As chegadas são independentes entre si e as quedas são independentes das chegadas. Na prática as duas coisas se juntam: o pico de carga aumenta $\lambda$, aumenta $w$ (a fila responde mais devagar) e aumenta a chance de queda. Quando os três sobem ao mesmo tempo, a conta com médias fica abaixo do que acontece. Use-a como piso, não como previsão.
:::

## Sem queda nenhuma: a corrida das duas ordens
O desafio da aula mostra duas cópias que terminam diferentes. Dá para calcular com que frequência isso acontece.

Duas escritas no mesmo registro saem com um intervalo $g$ entre elas. Cada uma vai para as duas cópias, e o tempo de viagem até cada cópia é aleatório. Suponha viagens independentes, com distribuição exponencial de média $1/\mu$. Em uma cópia, a ordem se inverte quando a primeira escrita demora mais do que $g$ além da segunda. Como a exponencial não tem memória, dado que a primeira ainda está viajando no instante $g$, o tempo que lhe resta tem a mesma distribuição do tempo da segunda, e cada uma tem metade da chance de chegar por último:

$$ p = \Pr[X_1 > g + X_2] = \Pr[X_1 > g] \cdot \tfrac{1}{2} = \tfrac{1}{2} e^{-\mu g} $$

As cópias divergem quando exatamente uma das duas inverte a ordem:

$$ \Pr[\text{divergir}] = 2p(1 - p) $$

```python rodar
import math
import random


def simular():
    sorteio = random.Random(11)
    RODADAS = 60_000
    print("intervalo  troca(conta)  diverge(conta)  diverge(medido)")
    for intervalo in [0.0, 0.5, 1.0, 2.0, 4.0]:
        troca = math.exp(-intervalo) / 2
        conta = 2 * troca * (1 - troca)
        diverge = 0
        for _ in range(RODADAS):
            ultima = []
            for copia in range(2):
                primeira = sorteio.expovariate(1)
                segunda = intervalo + sorteio.expovariate(1)
                ultima.append(primeira > segunda)
            diverge += ultima[0] != ultima[1]
        print(f"{intervalo:9.1f}  {troca:12.3f}  {conta:14.3f}  {diverge / RODADAS:15.3f}")


simular()
```

O intervalo está medido em viagens médias. Escritas simultâneas divergem metade das vezes. Com um intervalo igual a uma viagem média, ainda são 30%. Só depois de umas quatro viagens médias a chance cai para menos de 2%. Dois cliques seguidos no mesmo botão, ou uma nova tentativa automática que parte antes de a primeira terminar, caem na parte alta da curva.

```svg alt="Curva que começa em 50 por cento com intervalo zero, passa por 30 por cento em uma viagem média, 13 por cento em duas e chega perto de 2 por cento em quatro" legenda="Eixo horizontal: tempo entre as duas escritas, em viagens médias. Eixo vertical: chance de as cópias terminarem diferentes. Nenhuma queda é necessária para estar nesta curva."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M60 30V200H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="52" y="56" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><text x="52" y="205" font-size="15" fill="#a9b7c6" text-anchor="end">0%</text><polyline points="60,50 99,73 138,110 176,141 215,162 293,185 370,195" fill="none" stroke="#f472b6" stroke-width="3"/><circle cx="60" cy="50" r="5" fill="#facc15"/><circle cx="138" cy="110" r="5" fill="#facc15"/><circle cx="215" cy="162" r="5" fill="#facc15"/><circle cx="370" cy="195" r="5" fill="#facc15"/><text x="72" y="44" font-size="15" fill="#e6edf3">juntas: 50%</text><text x="150" y="106" font-size="15" fill="#e6edf3">uma viagem: 30%</text><text x="224" y="152" font-size="15" fill="#e6edf3">duas: 13%</text><text x="375" y="180" font-size="15" fill="#e6edf3" text-anchor="end">quatro: 2%</text><text x="60" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="138" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="215" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="293" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="370" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="215" y="243" font-size="15" fill="#a9b7c6" text-anchor="middle">intervalo, em viagens médias</text></svg>
```

Compare as duas fontes de divergência. A queda depende de quantas vezes o serviço cai. A corrida depende de quantas vezes dois clientes mexem no mesmo registro. Um serviço que nunca cai continua exposto à segunda, e novas tentativas a *pioram*, porque acrescentam escritas atrasadas.

Consertar uma não conserta a outra. Suponha que a equipe garanta que nenhuma escrita se perde, insistindo até conseguir. Os dois clientes continuam sem ninguém que diga qual veio primeiro, e cada cópia decide sozinha. Kleppmann trata os casos em separado: a corrida é um problema de concorrência, e a falha parcial, de tolerância a falhas [@kleppmann2017, p. 453]. O remédio da corrida é haver **um só lugar que decide a ordem**, seguido pelos outros. Se ele é o log do banco ou um log de eventos importa menos do que ser um só [@kleppmann2017, p. 491]. Ao avaliar uma solução, faça duas perguntas: ela deixa de perder? E ela ordena?

## O caso mais comum tem cache no meio
Banco e cache são a escrita dupla que mais gente mantém sem perceber. O protocolo usual tem duas partes. Quem lê e não acha no cache busca no banco e guarda o valor. Quem escreve grava no banco e *apaga* a entrada do cache. Parece seguro, porque apagar duas vezes não faz mal. O programa testa todas as ordens possíveis de uma leitura e uma escrita. Um **vale**, no segundo protocolo, é um número que o cache entrega a quem vai buscar o valor e que deixa de valer se a entrada for apagada no meio do caminho.

```python rodar
from itertools import combinations


def ordens(a, b):
    total = len(a) + len(b)
    for lugares in combinations(range(total), len(a)):
        ia, ib = iter(a), iter(b)
        yield [next(ia) if i in lugares else next(ib) for i in range(total)]


def rodar(passos):
    banco, cache, lido = 1, None, None
    vale, meu_vale = 0, None
    for p in passos:
        if p == "lê banco":
            lido, meu_vale = banco, vale
        elif p == "grava banco":
            banco = 2
        elif p == "apaga cache":
            cache, vale = None, vale + 1
        elif p == "põe no cache":
            cache = lido
        elif p == "põe se o vale vale" and vale == meu_vale:
            cache = lido
    return cache in (None, banco)


escrita = ["grava banco", "apaga cache"]
for ultimo in ["põe no cache", "põe se o vale vale"]:
    casos = list(ordens(["lê banco", ultimo], escrita))
    ruins = [c for c in casos if not rodar(c)]
    print(f"{ultimo}: {len(ruins)} de {len(casos)} ordens deixam valor velho")
    for c in ruins:
        print("   ", " > ".join(c))
```

Uma ordem em seis deixa o valor velho no cache, e ele fica lá até vencer ou até a próxima escrita. Repare que ela exige que a leitura demore mais do que a escrita inteira. É raro em um teste e comum sob carga. A equipe do Facebook descreveu esse caso em 2013 e lhe deu o nome de *stale set*, gravação de valor vencido; a solução deles é o vale, que chamam de *lease* [@nishtala2013, p. 388]. O vale transforma o cache no lugar que decide a ordem, a mesma ideia da versão no desafio da aula.

O artigo conta outra decisão, menos lembrada e mais próxima desta aula. As invalidações entre grupos de servidores não saem do servidor web. A lista de chaves a apagar vai dentro do próprio comando SQL, e um processo separado lê o log do banco e envia as invalidações. Os autores explicam o motivo: quando o servidor web manda as invalidações por conta própria, há pouco a fazer se um erro de configuração as desvia. Com as chaves gravadas no log, o processo as reenvia [@nishtala2013, p. 390]. Trocaram uma escrita dupla por uma escrita e uma derivação.

# linhas
## Todo caminho passa pelo meio
O argumento de que nenhuma ordem resolve cabe em um parágrafo, e vale para qualquer programa, em qualquer linguagem.

::: teorema Do estado intermediário
Sejam dois recursos separados, em que cada passo atômico altera no máximo um deles. Todo programa que leva o par de $(0, 0)$ a $(1, 1)$ tem ao menos um ponto em que uma queda deixa o par em estado divergente.
:::

::: demonstracao
Seja $s = a + b$. No começo, $s = 0$. No fim, $s = 2$. Como cada passo altera no máximo um dos recursos, cada passo muda $s$ em no máximo 1. Uma sequência de inteiros que vai de 0 a 2 com saltos de no máximo 1 passa pelo valor 1. No instante em que $s = 1$, o par é $(1, 0)$ ou $(0, 1)$, que são divergentes. Uma queda logo depois desse passo deixa esse par gravado. Novas tentativas, esperas e verificações acrescentam passos à sequência, mas não mudam o tamanho do salto. Se o programa dispara as duas escritas em paralelo, uma execução ruim já serve: nada impede que uma confirme antes da outra, e nessa execução o argumento é o mesmo.
:::

**Teorema modesto, prova da aula.** O valor dele está em mostrar *onde* mexer. A hipótese que faz tudo acontecer é "cada passo altera no máximo um recurso". Só há três saídas:

1. Negar a hipótese, criando um passo que altera os dois. É pôr os dois registros no mesmo banco, na mesma transação.
2. Negar a hipótese com ajuda, fazendo os dois recursos aceitarem um protocolo que os confirma juntos. É a confirmação em duas fases.
3. Aceitar o estado do meio, e garantir que alguém *saiba* dele e o complete. É escrever a intenção em um lugar durável.

```svg alt="Quadrado com quatro estados. Embaixo à esquerda nenhum sabe, em cima à direita os dois sabem. Os caminhos pelas bordas passam pelos cantos vermelhos, só banco ou só fila. A diagonal tracejada é a transação que altera os dois de uma vez" legenda="Cada passo comum anda em uma borda do quadrado. Pelas bordas, todo caminho até o canto verde passa por um canto vermelho. Só a diagonal evita, e ela exige um passo que alcance os dois."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M110 210V96M150 240H246M150 60H246M290 210V96" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M110 88l-6 11h12zM254 240l-11-6v12zM254 60l-11-6v12zM290 88l-6 11h12z" fill="#a9b7c6"/><path d="M152 214L248 88" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="7 5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M152 214L248 88"/></circle><rect x="40" y="212" width="110" height="56" rx="9" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="95" y="236" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">nenhum</text><text x="95" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">(0, 0)</text><rect x="40" y="32" width="110" height="56" rx="9" fill="#3f2226" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="95" y="56" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">só fila</text><text x="95" y="76" font-size="15" fill="#fb8b8b" text-anchor="middle">(0, 1) falso</text><rect x="256" y="212" width="124" height="56" rx="9" fill="#3f2226" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 4"/><text x="318" y="236" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">só banco</text><text x="318" y="256" font-size="15" fill="#fb8b8b" text-anchor="middle">(1, 0) calado</text><rect x="256" y="32" width="124" height="56" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="318" y="56" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">os dois</text><text x="318" y="76" font-size="15" fill="#34d399" text-anchor="middle">(1, 1)</text></svg>
```

## O que o processo que volta consegue saber
O teorema diz que a queda deixa o meio. Falta entender por que o recomeço não conserta sozinho. Um processo que volta decide com base no que está gravado, e só nisso. No programa da aula, o banco guarda a transferência e nada mais. Então o banco tem exatamente o mesmo conteúdo em duas histórias:

- A queda veio depois do `commit` e antes da publicação. O par é $(1, 0)$.
- A queda veio depois da publicação. O par é $(1, 1)$.

Quem volta lê o banco e vê a mesma coisa nas duas. Qualquer regra que ele siga dará a mesma resposta nas duas: publicar sempre, e então repete na segunda história, ou não publicar nunca, e então perde na primeira. Perguntar à fila ajudaria, se ela permitisse consultar se uma mensagem já entrou. Em geral ela não oferece essa consulta, e mesmo quando oferece, a resposta pode envelhecer entre a pergunta e a ação.

Esse argumento, em que duas histórias parecem iguais para quem decide, chama-se **indistinguibilidade**. É a ferramenta central das provas de impossibilidade em sistemas distribuídos. Aqui ele produz uma receita: para que as histórias deixem de ser iguais, a *intenção de avisar* precisa estar gravada, e gravada junto com o fato. Se ela ficar em outra transação, a queda entre as duas recria o problema um andar acima. A próxima aula parte daí.

## Os dois generais: por que mais mensagens não ajudam
Uma objeção natural é que os sistemas poderiam conversar mais: um confirma que recebeu, o outro confirma a confirmação. Em 1978, Gray usou a história dos generais para mostrar que não funciona quando o protocolo tem um número máximo de mensagens [@gray1978, p. 465-466].

::: teorema Dois generais
Dois processos só trocam mensagens que podem se perder. Se nenhum dos dois age sem receber mensagem alguma, então não existe protocolo, com número máximo fixo de mensagens, em que ambos agem em alguma execução e em que nunca acontece de só um agir.
:::

::: demonstracao
Suponha que exista. Entre todas as execuções em que os dois agem, escolha uma com o menor número $n$ de mensagens entregues. Se $n = 0$, os dois agiram sem receber nada, o que contraria a hipótese. Então $n \ge 1$, e há uma última mensagem entregue, de um processo P para um processo Q. Considere a execução igual a essa, exceto que a última mensagem se perde. P não percebe a diferença, porque nada mais chegou a ele depois do envio. Logo P age. Como nunca acontece de só um agir, Q também age. Temos uma execução em que ambos agem com $n - 1$ mensagens entregues, o que contraria a escolha de $n$.
:::

**A forma geral.** Halpern e Moses levaram o argumento mais longe. Para agir junto não é suficiente que cada um saiba o plano. É preciso que cada um saiba que o outro sabe, que saiba que o outro sabe que ele sabe, e assim sem fim. Eles chamam isso de **conhecimento comum** e provam que, em um sistema em que a comunicação não é garantida, nenhuma troca de mensagens o cria: só é conhecimento comum depois da conversa o que já seria sem ela [@halpern1990, Teorema 5]. O resultado continua valendo se as mensagens sempre chegam, mas sem prazo máximo [@halpern1990, Teorema 7].

::: limite O que esses teoremas não proíbem
Eles proíbem ação *simultânea e garantida*. Não proíbem concordar mais tarde. O próprio Gray observa que, retirada a exigência de um tamanho máximo fixo, há solução, e ela é a confirmação em duas fases, que às vezes precisa de um número arbitrário de mensagens [@gray1978, p. 466]. Traduzindo para o banco e a fila: não existe um desenho em que os dois saibam do fato no mesmo instante, com certeza. Existe desenho em que o segundo acaba sabendo. Quem recusa a escrita dupla está escolhendo o segundo.
:::

## A confirmação em duas fases, vista por dentro
Se os dois lados cooperam, a saída clássica é votar antes de confirmar. Uma peça chamada **coordenador** pede a cada participante que se prepare. Quem responde "sim" promete que conseguirá confirmar e não pode mais desistir sozinho. Se todos dizem sim, o coordenador grava a decisão e a comunica.

O preço está na palavra "promete". Entre o sim e a decisão, o participante não pode confirmar nem desfazer. Dale Skeen transformou essa observação em um teorema. Para cada estado local, ele define o **conjunto concorrente**: os estados em que os outros podem estar enquanto eu estou neste. E chama um estado de *comprometível* quando ocupá-lo implica que todos votaram sim. O resultado: um protocolo não bloqueia se, e somente se, nenhum estado tem no seu conjunto concorrente uma confirmação e um cancelamento ao mesmo tempo, e nenhum estado não comprometível tem uma confirmação no seu [@skeen1981, Teorema 1].

Dá para calcular isso. O programa percorre todos os estados globais de um coordenador e dois participantes. As letras são: `q` início, `w` votou sim e espera, `p` preparado para confirmar, `c` confirmou, `a` cancelou.

```python rodar
from collections import deque


def vizinhos(estado, tres_fases):
    coord, *partes = estado
    meio = "p" if tres_fases else "c"
    if coord == "q":
        yield ("w", *partes)
    if coord == "w" and all(p == "w" for p in partes):
        yield (meio, *partes)
    if coord == "w":
        yield ("a", *partes)
    if coord == "p" and all(p == "p" for p in partes):
        yield ("c", *partes)
    for i, p in enumerate(partes):
        novo = []
        if p == "q" and coord == "w":
            novo = ["w", "a"]
        elif p == "w" and coord in ("a", "p", "c"):
            novo = [coord]
        elif p == "p" and coord == "c":
            novo = ["c"]
        for n in novo:
            yield (coord, *partes[:i], n, *partes[i + 1 :])


def percorrer():
    for nome, tres in [("duas fases", False), ("três fases", True)]:
        inicio = ("q", "q", "q")
        vistos, fila = {inicio}, deque([inicio])
        while fila:
            for v in vizinhos(fila.popleft(), tres):
                if v not in vistos:
                    vistos.add(v)
                    fila.append(v)
        print(f"{nome}: {len(vistos)} estados globais")
        for meu in ["w", "p"]:
            outros = {o for e in vistos if e[1] == meu for o in (e[0], e[2])}
            if outros:
                print(f"  eu em {meu}, os outros podem estar em {sorted(outros)}")


percorrer()
```

Em duas fases, quem está em `w` pode ter vizinhos em `a` e em `c`. Se todos os outros sumirem, essa pessoa não tem como decidir: confirmar pode contradizer um cancelamento, cancelar pode contradizer uma confirmação. Ela espera, segurando as travas. Com a fase extra, o conjunto de `w` perde o `c`, e o de `p` perde o `a`. A ambiguidade some, e quem restou pode terminar.

A correção tem limites. O modelo de Skeen supõe que se sabe quando um participante caiu. Em uma rede que atrasa mensagens sem limite, lento e morto parecem iguais, e Fischer, Lynch e Paterson provaram que nenhum protocolo determinístico garante decisão nesse cenário com uma única falha possível; eles citam a confirmação de transações como uma das formas do problema [@fischer1985]. Gray e Lamport mostraram depois que a confirmação em duas fases é o caso particular, sem tolerância a falha do coordenador, de um protocolo baseado em Paxos, com vários aceitadores no lugar do coordenador único [@gray2006]. O bloqueio, portanto, não é defeito de quem implementou. É o que se paga por ter um só lugar que conhece a decisão. A aula de quórum e consenso trata do restante.

O tema chegou cedo à pesquisa brasileira. Uma dissertação de 1992 da Universidade de São Paulo comparou os protocolos de duas e três fases com autômatos e especificou um protocolo para rede local; o resumo relata que a versão de três fases se mostrou mais robusta diante de certos tipos de falha [@santos1992].

## Por que quase ninguém faz isso entre banco e fila
Existe um padrão para que produtos diferentes participem da mesma confirmação: a especificação XA, publicada pelo consórcio X/Open em 1991. Ela descreve como um gerente de transações pede a cada recurso que se prepare e confirme. E já prevê o incômodo: um recurso preparado pode tomar uma **decisão heurística**, ou seja, confirmar ou desfazer por conta própria para liberar o que está travado, e isso pode deixar os dados incoerentes [@xopenxa, seção 2.3.3]. A norma admite, por escrito, que a promessa pode ser quebrada em nome da operação.

O manual do PostgreSQL dá a versão atual do mesmo aviso. O comando que prepara uma transação existe para gerentes externos, e não para aplicações. Uma transação preparada e esquecida segura travas, atrapalha a limpeza do banco e, em casos extremos, pode levá-lo a parar para se proteger [@pgprepare]. Reiniciar o servidor não ajuda: um banco correto preserva essas travas depois da volta, e alguém precisa decidir o desfecho à mão [@kleppmann2017, p. 363].

Na prática, o que os estudos encontram?

::: debate A transação distribuída morreu?
**Não a encontramos.** Laigner e colegas examinaram nove aplicações abertas de microsserviços e dez artigos escolhidos entre trezentos, e não acharam evidência de confirmação em duas fases em nenhum. No questionário com profissionais, só 11 respostas a marcaram, 6,79% do total. A explicação deles é a falta de abstrações utilizáveis e o fato de bancos e filas não falarem o mesmo protocolo [@laigner2021, p. 3352 e 3356].

**Ela tem defeitos de nascença entre produtos diferentes.** Kleppmann, Beresford e Svingen separam dois casos. Entre nós do *mesmo* banco distribuído, há implementações que deram certo. Entre produtos diferentes, as transações só podem usar o que todos têm em comum, e o conjunto fica pobre: bloqueio quando a aplicação falha na fase de preparo, falta de detecção de impasse, e muitos sistemas que nem participam [@kleppmann2019, p. 45 e 47].

No livro de 2017, Kleppmann já dizia qual caminho prefere entre produtos diferentes: um log de eventos com consumidores que toleram repetição. Apresenta isso como opinião. Admite que um protocolo melhor talvez seja possível, duvida que ele fosse adotado logo e reconhece o que o log não dá sozinho, como ler o que você acabou de gravar [@kleppmann2017, p. 492 e 502]. A proposta a seguir, seis anos mais nova, pode ser lida como resposta a essa dúvida. A ligação é da aula.

**Dá para ter transação sem preparar.** Kraft e colegas propuseram em 2023 o Epoxy, que põe um banco transacional como coordenador e guarda versões dos registros nos outros. Assim, os demais só precisam gravar de forma durável, sem saber preparar. O custo medido foi menor que 10% em cargas de microsserviços com muita leitura e de 72% em cargas com muita escrita, e há uma condição forte: todo acesso às tabelas envolvidas tem de passar pelo Epoxy [@kraft2023, p. 2742-2743].
:::

**As três posições são compatíveis**, e a condição de cada uma ajuda a decidir. Dentro de um mesmo produto distribuído, use a transação dele. Entre produtos que você controla por inteiro, uma camada como o Epoxy é uma opção de pesquisa que merece atenção. Entre um banco e uma fila que outros times também usam, a condição de exclusividade falha, e resta escrever em um lugar só.

## O detalhe que torna a saída possível
Há uma razão para o par banco e fila ser mais tratável do que duas contas bancárias, e ela raramente é dita. A confirmação em duas fases existe porque qualquer participante pode votar *não*: a conta de destino pode estar encerrada, o estoque pode ter acabado. James Cowling, em sua tese no MIT, isolou o caso em que isso não ocorre. Ele chama de **transação independente** aquela em que todos os participantes chegam sozinhos à mesma decisão, e observa que, se todos vão confirmar com certeza, nem a votação nem as travas são necessárias; resta garantir que todos executem a sua parte na mesma ordem [@cowling2012, p. 25].

Uma fila não tem opinião sobre a transferência. Ela pode estar fora do ar, cheia ou lenta, mas não tem uma *regra de negócio* para recusar "t1 foi paga". Falhas passageiras se vencem com insistência. Então, uma vez decidido o fato no banco, a publicação não precisa de votação, só de alguém que insista e de uma ordem. Esta leitura é da aula, e não da tese, que trata de repositórios de dados. Ela também marca a fronteira: se o segundo recurso *pode* recusar por regra (o cartão pode negar a cobrança), avisar depois não é suficiente, e você precisa de uma saga, com passo de volta.

# quebre
## Publicar dentro da transação parece resolver, e não resolve
Além de inverter a ordem, há uma terceira tentativa muito comum: chamar a fila *antes* do `commit`, com a transação ainda aberta. O raciocínio é sedutor. Se a publicação falhar, a exceção desfaz o banco. Teste os quatro casos.

```python rodar
from itertools import product

for publica_ok, confirma_ok in product([True, False], repeat=2):
    fila, banco = [], []
    try:
        rascunho = ["t1"]
        if not publica_ok:
            raise ConnectionError("fila fora do ar")
        fila.append("t1")
        if not confirma_ok:
            raise RuntimeError("o commit falhou")
        banco += rascunho
    except (ConnectionError, RuntimeError) as erro:
        motivo = str(erro)
    else:
        motivo = "sem erro"
    print(f"banco {len(banco)}, fila {len(fila)}: {motivo}")
```

Três casos ficam bem. O segundo, não: a fila aceitou o aviso e a confirmação do banco falhou depois. O aviso é falso e já saiu. Um `commit` pode falhar por uma restrição verificada só no fim, por um conflito entre transações, por falta de espaço ou porque a conexão caiu. A abertura da transação cobre o banco. Ela não alcança a fila, mesmo que a chamada esteja escrita *dentro* do bloco. O recuo do código engana o olho.

Essa versão traz mais dois prejuízos. Um consumidor rápido pode receber o aviso e consultar o banco *antes* da confirmação, sem encontrar a transferência. E a transação fica aberta enquanto a rede responde, segurando travas por um tempo que depende de outro sistema.

## Outras saídas que só mudam o problema de lugar
**O gancho "depois do commit".** Muitos frameworks oferecem uma função que roda quando a transação confirma. Ela elimina o aviso falso, e isso é bom. O aviso perdido continua: a função mora na memória do processo que pode cair.

**Desfazer quando a publicação falha.** Apagar a transferência se a fila recusar é uma terceira escrita. Pelo teorema do estado intermediário, a queda pode cair entre a segunda e a terceira. Pior: alguém pode já ter lido a transferência que você vai apagar.

**Tentar dez vezes.** Cobre a fila lenta. Não cobre a queda do serviço, porque a contagem de tentativas também está na memória. E, quando a resposta se perde, cada tentativa pode criar uma cópia do aviso.

**Uma rotina noturna que corrige.** É uma boa rede de proteção, tratada logo abaixo. Como *único* mecanismo, ela transforma um atraso de milissegundos em um de até um dia, e precisa saber distinguir quem falta de quem ainda está a caminho.

## Conferir totais esconde o que você procura
A forma usual de detectar divergência é comparar somas. Neste exemplo há cinco identificadores, e só `t3` confere sem ressalva. Veja o que cada consulta diz.

```sql rodar
create table transferencias (id varchar, valor integer, quando timestamp);
create table avisos (id varchar, valor integer);
insert into transferencias values
  ('t1', 250, '2026-12-26 09:00:00'), ('t2', 300, '2026-12-26 09:01:00'),
  ('t3', 120, '2026-12-26 09:02:00'), ('t4', 500, '2026-12-26 09:09:58');
insert into avisos values ('t1', 250), ('t3', 120), ('t9', 300), ('t1', 250);
select sum(valor) as total_banco, (select sum(valor) from (select distinct * from avisos)) as total_avisos
from transferencias where quando < timestamp '2026-12-26 09:09:00';
select coalesce(t.id, a.id) as id,
       case when t.id is null then 'aviso sem fato'
            when a.id is null and t.quando < timestamp '2026-12-26 09:09:00' then 'fato sem aviso'
            when a.id is null then 'ainda no prazo'
            when a.vezes > 1 then 'aviso repetido'
            else 'confere' end as situacao
from transferencias t
full join (select id, count(*) as vezes from avisos group by id) a on a.id = t.id
order by id;
```

Os totais batem: 670 e 670. Um fato sem aviso de 300 foi compensado por um aviso sem fato de 300. A segunda consulta, feita por chave, encontra os dois erros e ainda separa outras duas situações que não são erro. O aviso repetido é esperado em quase todo sistema de mensagens. O registro recente ainda está no prazo.

Esse prazo merece atenção. Sem ele, todo registro em trânsito vira alarme falso, e a equipe aprende a ignorar o alarme. Com um prazo longo demais, o erro demora a aparecer. Um ponto de partida defensável é o atraso máximo observado em operação normal, com folga, revisto quando o volume mudar. O nível seguinte tem uma aula inteira sobre reconciliação diária; aqui interessa a lição de projeto: *compare por chave, nos dois sentidos, com prazo*.

## Cada área tinha uma prova de que o erro era da outra
Uma escrita dupla costuma ligar duas áreas, e cada uma enxerga um lado só. Quando os lados discordam, a diferença técnica vira uma discussão sobre quem trabalha mal. A cena é composta e fictícia, com números inventados.

Um parque natural vende vagas para uma trilha pelo site. O programa grava a venda no banco da central de reservas e depois avisa a lista da portaria. No sábado há 812 vendas válidas e 806 nomes no portão. Onze pessoas chegam sem nome na lista, a fila para, e a primeira caminhada sai 14 minutos atrasada.

Na segunda-feira, a diretora do parque, Ofélia, pede explicações. Nestor, da portaria, diz: "a central esquece de mandar". Quitéria, da central, responde: "todas as vendas estão aqui, com pagamento. O portão é que não atualiza a lista". Os dois mostram a tela. As duas telas estão certas sobre o próprio lado.

Tarsila, que cuida do programa, compara por chave, nos dois sentidos:

| O que apareceu | Quantos | O que tinha acontecido |
|---|---|---|
| Venda paga, sem nome na lista | 9 | o aviso da venda se perdeu |
| Nome na lista, sem venda válida | 3 | o aviso do **cancelamento** se perdeu |
| Pessoa sem nome e sem venda | 2 | vaga de outra data |

A diferença que todos discutiam era 6. Os erros eram 12. Três pessoas receberam o dinheiro de volta e entraram assim mesmo, e disso ninguém tinha reclamado.

### Dois cadernos na gaveta
Tarsila pergunta desde quando. Nestor abre um caderno com 37 nomes que ele deixou entrar nos últimos cinco meses, contra a regra do parque, porque a pessoa mostrou o comprovante. Quitéria tem uma planilha com 31 vendas que precisou reconferir. Nenhum dos dois sabia do registro do outro. Juntos, eram a conferência que faltava ao sistema, feita à mão e escondida.

Esconder fazia sentido. O caderno provava que Nestor descumpria a regra. A planilha provava que Quitéria gastava horas em algo que "não acontecia". Ele é cobrado pelo tamanho da fila. Ela, pelos pedidos de devolução. Cada um protegeu os visitantes do seu jeito e, sem querer, protegeu também o defeito.

### Por que a culpa vai para quem está perto
Nelson Repenning e John Sterman estudaram por que melhorias de processo fracassam nas empresas. Uma parte da explicação serve aqui. As pessoas tendem a procurar a causa perto do efeito, no tempo e no espaço. Quem vê o defeito sair da mão de alguém conclui que a falha é dessa pessoa, enquanto a causa verdadeira pode estar longe e demorar a aparecer [@repenning2001, p. 76]. Eles descrevem também como a conclusão errada se confirma: a chefia aperta, o resultado melhora por um tempo, e a melhora parece provar que faltava esforço [@repenning2001, p. 77].

O artigo trata de fábricas e de desenvolvimento de produtos, com casos e modelos, e não de programas que gravam em dois lugares. A ponte é desta aula. E há um limite na direção contrária: às vezes alguém esquece mesmo. A comparação por chave serve para isso também, porque distingue o esquecimento, que tem nome e hora, da janela, que não tem ninguém dentro.

### O conserto certo não encerra a conversa
| Caminho | Ganha | Custa |
|---|---|---|
| Consertar o programa e não comentar | duas semanas de trabalho e nenhum constrangimento | os dois seguem convencidos de que a culpa era do outro, e os cadernos continuam |
| Conferir por chave 30 minutos antes de abrir, nos três dias cheios | os casos aparecem antes de o portão abrir | três horas por semana, somando duas pessoas, e cada área vê o erro da outra |
| Dar à portaria o poder de aceitar o comprovante | ninguém volta para casa | alguém entra com vaga cancelada, e o parque assume essa perda |

Tarsila recomenda o segundo caminho já no sábado seguinte, e o terceiro como regra escrita para o que escapar. O programa muda depois, com o que a próxima aula ensina. O preço cai mais sobre Nestor. A decisão que ele tomava sozinho, com gentileza, vira um procedimento, e ele deixa de ser quem resolve. Convém dizer isso a ele, e perguntar o que o caderno sabe que a regra nova ainda não sabe.

::: exercicio Abra a segunda reunião
Você tem a tabela por chave. As duas áreas chegam prontas para se defender. Escreva a sua fala de abertura, em até seis frases.
:::
::: solucao
Uma versão: "No sábado houve 12 desencontros: 9 vendas que não chegaram ao portão e 3 cancelamentos que também não. Os dois têm a mesma causa, que está no programa: ele grava em um lugar, avisa o outro, e às vezes para no meio. As duas telas estavam certas. O que eu ainda não sei é quantas vezes isso ocorreu antes, e acho que vocês têm anotações que ajudam. O que estiver nelas serve para achar o defeito. Ofélia, você confirma que ninguém será cobrado por ter deixado entrar quem pagou?"

**Correção, de 0 a 5.** Mostra os erros nos dois sentidos, com número (1). Diz a causa sem trocar um culpado por outro, inclusive por "a TI" (1). Reconhece que cada área tinha razão no que via (1). Pede as anotações e diz para que servem (1). Só promete proteção que alguém com poder para isso confirmou (1). Perde um ponto quem revela o caderno de Nestor diante da diretora sem ter falado com ele antes.
:::

**Um degrau acima.** Uma principal, ao ouvir duas áreas com provas contrárias, desconfia de que as duas provas são boas e procura o instante entre elas. A diretora tem algo menos confortável para ver. Por cinco meses ela pediu a cada área que explicasse o próprio lado, em separado. Recebeu duas defesas, e ensinou as duas a esconder o caderno.

## Amostrar também esconde
Outra prática é conferir uma amostra. Suponha que você confira 10 mil registros ao acaso, sem achar diferença. O que pode afirmar? Se uma fração $p$ está errada, a chance de não ver nenhum erro em $n$ sorteios independentes é $(1 - p)^n$. O maior $p$ compatível com esse silêncio, com 95% de confiança, é o que faz essa chance valer 5%.

```python rodar
FATOS = 1_261_440_000
AMOSTRA = 10_000

teto = 1 - 0.05 ** (1 / AMOSTRA)
print(f"Amostra sem diferença: até {teto:.4%} pode estar errado")
print(f"Em um ano, isso ainda permite {teto * FATOS:,.0f} avisos perdidos")
for nome, perdidos in [("queda na janela", 1_460), ("fila fora do ar", 630_720)]:
    achar = 1 - (1 - perdidos / FATOS) ** AMOSTRA
    print(f"Chance de a amostra ver ao menos um caso de {nome}: {achar:.1%}")
```

Dez mil registros limpos ainda deixam espaço para centenas de milhares de avisos perdidos por ano. E a amostra quase nunca enxerga a perda por queda, que é da ordem de uma em um milhão. Ela serve para achar o erro frequente, como o `except` que engole a falha. Para o erro raro, a comparação tem de ser completa.

## O próprio commit pode não ser o que parece
Toda a aula trata o `commit` do banco como um fato: confirmou, está gravado. Rebello e colegas testaram essa suposição em 2020. Eles provocaram falhas na chamada que manda o sistema operacional levar os dados ao disco, em três sistemas de arquivos do Linux e cinco programas, entre eles o PostgreSQL e o SQLite. Nenhuma das estratégias de tratamento encontradas foi suficiente, e em alguns casos houve perda ou corrupção de dados [@rebello2020]. São falhas injetadas em laboratório, em versões da época, então o estudo mostra que *pode* acontecer e não com que frequência.

A consequência para a escrita dupla é um tipo de divergência que nenhum código da aplicação evita: a fila sabe de um fato que o banco esqueceu. Isso reforça a conferência nos dois sentidos. E mostra que "o banco é a fonte da verdade" é uma decisão de arquitetura, sustentada por cópias e conferência, e não uma propriedade física.

## Testar a janela em vez de esperar por ela
A queda no meio raramente aparece por sorte, mas aparece sempre com método. A ideia é numerar os pontos entre os passos e rodar a operação uma vez para cada ponto, caindo ali. Quando uma execução termina sem cair, todos os pontos foram visitados. A queda é uma exceção que o código da operação não captura, porque um processo morto não executa tratamento de erro.

```python rodar
import sqlite3


class Queda(BaseException):
    pass


class Mundo:
    def __init__(self, cair_em):
        self.banco = sqlite3.connect(":memory:")
        self.banco.execute("create table fatos (id text)")
        self.banco.execute("create table avisos (id text)")
        self.fila, self.passos, self.cair_em = [], 0, cair_em

    def ponto(self):
        if self.passos == self.cair_em:
            raise Queda
        self.passos += 1


def dupla(m):
    m.ponto()
    with m.banco:
        m.banco.execute("insert into fatos values ('t1')")
    m.ponto()
    m.fila.append("t1")
    m.ponto()


def uma_so(m):
    m.ponto()
    with m.banco:
        m.banco.execute("insert into fatos values ('t1')")
        m.ponto()
        m.banco.execute("insert into avisos values ('t1')")
    m.ponto()


def concorda(m):
    fatos = m.banco.execute("select count(*) from fatos").fetchone()[0]
    avisos = m.banco.execute("select count(*) from avisos").fetchone()[0]
    return fatos == avisos + len(m.fila)


def testar(operacao):
    ruins, ponto = [], 0
    while True:
        m = Mundo(ponto)
        try:
            operacao(m)
        except Queda:
            ruins += [] if concorda(m) else [ponto]
            ponto += 1
        else:
            return ponto, ruins


for operacao in (dupla, uma_so):
    pontos, ruins = testar(operacao)
    print(f"{operacao.__name__}: {pontos} pontos de queda, falha em {ruins}")
```

O teste acha a janela na primeira rodada e diz onde ela está. Ele também mostra que a versão com uma transação só passa em todos os pontos, inclusive no que fica *entre* as duas inserções, onde o banco desfaz a primeira.

Vale notar o que torna isso barato. Yuan e colegas viram que 98% das falhas que estudaram aparecem com no máximo três nós [@yuan2014, p. 253]. Quem quer reproduzir um defeito desse tipo raramente precisa de um grande ambiente; precisa escolher o ponto. O teste tem duas cegueiras. Ele só cai onde alguém pôs um ponto, então uma escrita nova sem ponto escapa. E ele simula a queda do processo, e não a da máquina, em que o disco também pode mentir.

## Uma escrita dupla de propósito
Há um uso legítimo e temporário: trocar de banco sem parar o serviço. Durante a troca, o sistema grava no antigo e no novo. O que torna aceitável é um conjunto de condições que a escrita dupla acidental nunca tem. Um dos lados é declarado o verdadeiro, e é dele que se lê. Uma falha no outro lado não perde nada, porque a diferença é procurada por chave e corrigida a partir do verdadeiro. Existe uma data para acabar. Se faltar uma das três, a migração virou o estado permanente do sistema. O nível seguinte trata do método.

## O que a evidência não permite dizer
Vale separar o que está provado do que foi observado.

- **Provado:** com escritas separadas existe um ponto de queda que diverge. Isso não depende de estudo.
- **Observado em código:** o padrão aparece em aplicações abertas. A amostra de Laigner e colegas tem nove projetos, escolhidos entre pouco mais de vinte populares. Ela mostra que o padrão existe em código que muita gente lê. Não mede a frequência em sistemas de empresas.
- **Relatado por profissionais:** no mesmo estudo, 14,70% das respostas sobre dificuldades pediam garantias mais fortes entre bancos diferentes, e uma pessoa descreveu a prática como tentativa e erro [@laigner2021, p. 3357]. É a opinião de quem respondeu a um questionário on-line.
- **Não encontrado:** uma medição pública de quantos avisos se perdem por escrita dupla em produção. As contas desta aula usam números inventados, e a proporção entre as duas fontes de perda muda com eles.

Há um paralelo que ajuda a calibrar. Bailis e colegas analisaram 67 aplicações em Ruby on Rails e viram que regras de integridade checadas na aplicação eram mais de 37 vezes mais usadas do que transações. Até 86,9% dos usos eram seguros mesmo com concorrência; o restante podia corromper dados [@bailis2015]. A lição serve aqui. Garantir consistência na aplicação não é sempre errado. O difícil é saber de que lado da linha está cada caso, e isso exige escrever a invariante, não só o código.

# agora
## Exercícios com solução

::: exercicio Reconhecer
Diga se há escrita dupla e qual estado divergente é possível em cada caso. (a) Um serviço insere um pedido e uma linha de auditoria na mesma transação do mesmo banco. (b) Um serviço grava uma foto no armazenamento de arquivos e depois o endereço dela no banco. (c) Um serviço insere o pedido, confirma, e abre outra transação no mesmo banco para dar baixa no estoque. (d) Um serviço lê do banco e grava no cache.

::: solucao
(a) Não. Uma confirmação alcança as duas linhas.

(b) Sim. Pode sobrar uma foto sem registro ou, na ordem inversa, um registro que aponta para nada. Aqui a ordem *importa*, porque os dois estados têm custos diferentes: uma foto órfã ocupa espaço e pode ser recolhida depois, enquanto um endereço quebrado aparece para o cliente. Gravar a foto primeiro e varrer as órfãs é uma escolha legítima, porque a varredura é o mecanismo que completa o meio.

(c) Sim. É o mesmo banco com duas confirmações. O estado possível é pedido sem baixa.

(d) Sim, no sentido da corrida: o cache pode guardar um valor já substituído. Uma queda no meio não prejudica, porque o cache vazio é um estado correto. A assimetria entre "vazio" e "errado" é o que torna o cache mais tolerante.
:::
:::

::: exercicio Calcular
Um serviço confirma 12 fatos por segundo, tem janela de 20 ms e sofre 8 quedas por dia. A fila falha em 0,1% do tempo e o erro é ignorado. Estime as perdas em 30 dias pelas duas fontes. A equipe só tem tempo para um conserto neste mês. Qual?

::: solucao
Na janela há $12 \times 0{,}02 = 0{,}24$ pedido em média. Em 30 dias são $8 \times 30 = 240$ quedas, logo cerca de $57{,}6$ avisos perdidos. Pela fila, são $12 \times 86.400 \times 30 = 31.104.000$ fatos, e 0,1% disso dá $31.104$.

O primeiro conserto é parar de ignorar o erro. Mas há uma escolha embutida: recusar o pedido quando a fila falha derruba a disponibilidade do serviço. Gravar a intenção no banco resolve as duas fontes de uma vez, e por isso costuma ser melhor gastar o mês nela do que em um tratamento de erro que será jogado fora.
:::
:::

::: exercicio Três cópias
Duas escritas saem com 3 ms de intervalo. As viagens são exponenciais, com média de 2 ms, independentes. Qual a chance de duas cópias divergirem? E de três cópias não ficarem todas iguais?

::: solucao
O intervalo vale 1,5 viagem média. Cada cópia troca a ordem com probabilidade $p = \tfrac{1}{2} e^{-1{,}5}$. Três cópias concordam se todas trocam ou nenhuma troca: $p^3 + (1-p)^3$.

```python rodar
import math

intervalo, media = 3.0, 2.0
p = math.exp(-intervalo / media) / 2
print(f"Uma cópia troca a ordem: {p:.3f}")
print(f"Duas cópias divergem:    {2 * p * (1 - p):.3f}")
print(f"Três cópias não batem:   {1 - p**3 - (1 - p) ** 3:.3f}")
```

Acrescentar cópias aumenta a chance de alguma discordar. A ordem precisa ser decidida uma vez, antes de se espalhar.
:::
:::

::: exercicio Generalizar o teorema
Um programa precisa registrar o mesmo fato em $n$ recursos separados. Cada passo altera no máximo um. Prove que há ao menos $n - 1$ pontos em que uma queda deixa os recursos em desacordo. O que isso diz sobre "só vamos acrescentar mais um destino"?

::: solucao
Seja $s$ o número de recursos que já sabem do fato. Começa em 0, termina em $n$ e muda no máximo 1 por passo. Logo $s$ passa por todos os valores intermediários $1, 2, \dots, n-1$, em instantes diferentes. Em cada um deles, ao menos um recurso sabe e ao menos um não sabe. São pelo menos $n - 1$ pontos.

Cada destino novo acrescenta ao menos um ponto ruim. E os *estados* divergentes possíveis crescem mais depressa: qualquer combinação que não seja "todos" nem "nenhum" conta, o que dá $2^n - 2$. Com três destinos são 6; com cinco, 30. Publicar uma vez em um lugar de onde os outros leem mantém o número de escritas do serviço em uma.
:::
:::

::: exercicio Qualificação: toda decisão conjunta tem um momento de dúvida
Dois participantes, P e Q, executam um protocolo de confirmação. Cada um pode desistir sozinho antes de votar. No fim de uma execução sem falhas, ambos confirmam. Suponha que alguém queira um protocolo **sem estado de dúvida**: em qualquer ponto, se os dois caírem ao mesmo tempo, cada um consegue decidir ao voltar olhando só o próprio disco, e as decisões coincidem. Prove que esse protocolo não existe. Explique a relação com o teorema do estado intermediário.

::: solucao
Para cada estado local gravado, chame de $d$ a decisão que o participante tomaria ao voltar sozinho: 0 para cancelar, 1 para confirmar. Por hipótese, $d$ está definida em todo estado.

Considere a execução sem falhas como uma sequência de estados globais $G_0, G_1, \dots, G_m$, em que cada passo altera o disco de um só participante. Em $G_0$ nada aconteceu, e cada um deve cancelar: se P confirmasse sozinho a partir do estado inicial, contradiria a execução em que Q desiste antes de votar. Então $d_P + d_Q = 0$ em $G_0$. Em $G_m$ os dois confirmaram, e a soma vale 2.

Cada passo altera o disco de um participante, logo muda a soma em no máximo 1. Então a soma vale 1 em algum $G_k$. Se os dois caem ali e voltam isolados, um confirma e o outro cancela. Contradição.

É a mesma prova do teorema do estado intermediário, com "decisão que eu tomaria" no lugar de "o que está gravado". A saída também é a mesma: abrir mão de uma hipótese. A confirmação em duas fases abre mão de "$d$ está definida em todo estado". Ela aceita um terceiro valor, *não sei, preciso perguntar*, e é isso que se vê como bloqueio.
:::
:::

## Um roteiro de pesquisa que cabe em um semestre
**Pergunta.** Com que frequência projetos abertos que usam banco e fila confirmam no banco e publicam depois, sem registrar a intenção?

**Método.** Escolha uma linguagem e duas bibliotecas de mensageria. Monte a lista de projetos por critério escrito antes de olhar o código, por exemplo atividade recente e mais de um serviço. Use análise estática para achar funções em que uma confirmação de transação é seguida de uma publicação. Classifique à mão uma amostra, com duas pessoas independentes, e relate a concordância entre elas.

**Medida.** Proporção de projetos com ao menos um caso; proporção em que a falha da publicação é ignorada; proporção com tabela de saída ou captura de log.

**Ameaças.** Projetos abertos não representam sistemas de empresas. O analisador perde casos em que o framework publica de modo implícito. E um caso achado pode ser aceitável: limpar um cache curto não é o mesmo que avisar um pagamento. Por isso a classificação manual precisa registrar *o que se perde* se o aviso não sair.

# lembrar
## O que ainda se discute
**Vale a pena esconder o problema do programador?** Uma corrente quer que a plataforma ofereça a garantia pronta. O Epoxy é um exemplo do lado dos bancos. A tese de Rodrigo Laigner, defendida em Copenhague em 2025, segue o mesmo caminho para aplicações orientadas a eventos, e descreve o ponto de partida: plataformas populares repetem a entrega até conseguir, sem garantir processamento único, e deixam a coerência do estado por conta de quem desenvolve [@laigner2025, p. 20]. A outra corrente, a de Helland, sustenta que a lógica de negócio deve tratar a mensagem repetida e a incerteza às claras, porque só ela conhece o significado [@helland2007]. Meu entendimento, e esta é uma leitura da aula, é que as duas convivem: a plataforma cuida de *entregar*, e o negócio cuida do que *significa* chegar duas vezes ou tarde.

::: aberto Medir o custo da correção com as falhas ligadas
Laigner e colegas observam que dois testes de desempenho conhecidos para microsserviços, DeathStarBench e TrainTicket, não exigem atomicidade nem consideram ordem e garantia de entrega dos eventos, e propõem um que as inclui [@laigner2025om]. A pergunta que continua útil: quanto custa cada nível de garantia *durante e depois de uma falha*, e não só em operação normal? Um experimento viável é rodar a mesma carga com escrita dupla, com tabela de saída e com uma camada transacional, derrubar processos em instantes sorteados e medir divergência por chave, atraso e vazão. A ameaça principal é a escolha dos instantes de queda: se eles não cobrirem a janela, a escrita dupla parecerá correta. O que mudaria a conclusão é um custo de garantia tão baixo que a escrita dupla deixasse de ter defesa mesmo para dados descartáveis.
:::

::: aberto Transação entre produtos sem exclusividade
O Epoxy exige que todo acesso às tabelas passe por ele [@kraft2023, p. 2748]. Em empresas, vários times acessam a mesma fila. É possível dar garantia parcial, útil, quando só alguns participam? Investigar pede primeiro uma definição: que anomalias um participante de fora pode ver, e quais ele pode causar. O dado seria a contagem dessas anomalias em função da parcela de acessos externos. Uma prova de que qualquer parcela, por menor que seja, destrói a garantia encerraria a pergunta.
:::

## O que levar para uma revisão de arquitetura
Quatro perguntas dão conta da maior parte dos casos. Qual instrução confirma cada escrita, e o que ela alcança? Se o processo morrer entre as duas, *quem* vai saber, e lendo o quê? Se a segunda escrita falhar, o código para, tenta ou segue? Duas escritas no mesmo registro podem chegar em ordens diferentes, e quem decide qual vale?

Se a resposta à segunda pergunta for "ninguém", há escrita dupla sem mecanismo de convergência. Às vezes isso é aceitável, e então a aceitação deve estar escrita, com o nome de quem aceitou e o que se perde. Saltzer, Reed e Clark deram o critério geral em 1984: certas funções só podem ser completas com o conhecimento de quem está nas pontas, e uma camada de baixo pode ajudar no desempenho, mas não substituí-lo [@saltzer1984]. A fila confiável é uma ajuda. Saber se o fato e o aviso concordam é trabalho das pontas.
