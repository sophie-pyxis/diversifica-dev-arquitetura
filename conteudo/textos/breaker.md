# ideia
## Um disjuntor é um detector de falhas com poder de veto
A definição em uma frase esconde decisões que mudam o comportamento. Vale escrevê-la inteira.

::: definicao Disjuntor de chamadas
Um disjuntor é um programa que fica entre quem chama e quem é chamado e mantém, para cada valor de uma **chave**, um estado em {fechado, aberto, meio-aberto}. Ele é fixado por cinco escolhas: a função que calcula a chave de cada chamada (serviço, máquina, método, cliente); quais resultados contam como falha; a regra que olha os resultados recentes e manda abrir; o tempo $W$ em que fica aberto; e quantas chamadas de teste passam, e quantas precisam dar certo, para fechar.
:::

A descrição de Montesi e Weber tem as mesmas peças: contadores de falha e de prazo esgotado, um limite, uma volta ao meio-aberto depois de um tempo ou por consulta periódica, e um número limitado de testes [@montesi2016, p. 2]. A chave quase nunca aparece nas definições curtas, e é dela que vêm os incidentes mais bem documentados do assunto, como a parte sobre as falhas vai mostrar.

Do ponto de vista da teoria, a regra de abrir é um **detector de falhas**. Chandra e Toueg descreveram esses detectores por duas propriedades: completude, que trata de suspeitar de quem realmente parou, e precisão, que trata de não suspeitar de quem está bem. Eles admitem detectores que erram um número infinito de vezes, e perguntam quais erros ainda deixam o consenso ser resolvido [@chandra1996, p. 1]. O disjuntor herda o mesmo dilema: sem limite conhecido para a demora, um silêncio de 300 ms pode ser queda ou lentidão. A ligação com o disjuntor é leitura desta aula, não do artigo, e tem uma diferença importante. Um detector de falhas informa. Um disjuntor **age**: a suspeita dele corta o tráfego. Por isso um alarme falso aqui já é uma falha para quem foi recusado.

## Dois benefícios diferentes, para pessoas diferentes
Quando o circuito abre, acontecem duas coisas que convém separar.

- **Quem chama é poupado.** Threads, conexões e memória deixam de ficar presas em uma resposta que não virá.
- **Quem é chamado é aliviado.** O serviço doente recebe menos trabalho enquanto tenta se recuperar.

Montesi e Weber citam os dois [@montesi2016, p. 2]. Mas eles pedem projetos diferentes. O primeiro existe mesmo com um único cliente. O segundo depende de quantos clientes têm disjuntor: se um em cada dez tem, o serviço doente ainda recebe 90% da carga. Quem justifica o disjuntor pelo alívio do outro lado precisa mostrar que controla os clientes. No caso da aula, o Banco Alameda controla o pagamento, então a justificativa forte é a primeira.

## Onde ele mora muda o que ele sabe
O mesmo artigo compara três lugares [@montesi2016, p. 2-3].

| Lugar | O que ganha | O que perde |
|---|---|---|
| No cliente | Com o circuito aberto, nenhuma mensagem chega ao serviço | Cada cliente só conhece as próprias chamadas, e é preciso confiar no código dele |
| No serviço | Vê o conjunto de todos os clientes e não depende da boa vontade deles | Gasta recursos para receber e recusar, justo quando está mal |
| Em um intermediário | Não exige mudar o código de nenhum lado | É mais um ponto por onde tudo passa e que pode virar gargalo |

A versão no serviço é, na prática, descarte de carga, o assunto da próxima aula. Meiklejohn separa os dois pelo lugar: o disjuntor fica no ponto da chamada, o descarte fica em quem é chamado, e os dois se completam porque o disjuntor pode demorar a disparar, ou porque a soma de vários clientes bem comportados ainda passa da capacidade [@meiklejohn2024, p. 30 do PDF].

## A mesma palavra nomeia duas máquinas
Aqui mora uma confusão que custa caro em reunião. No Envoy, um intermediário de rede muito usado, "circuit breaking" é um conjunto de **limites de concorrência**: máximo de conexões, de pedidos na espera, de pedidos ativos e de novas tentativas ativas para um grupo de máquinas [@envoycb]. Não há contagem de falhas nem estado meio-aberto. Pela definição desta aula, isso é um anteparo.

O que se parece com o disjuntor de três estados aparece no Envoy com outro nome, detecção de anomalia: uma máquina com muitos erros 5xx seguidos, ou com taxa de sucesso distante das vizinhas, é retirada do balanceamento por um tempo e depois volta [@envoyod]. E a chave ali é a **máquina**, não o serviço.

Consequência prática: "já temos circuit breaker na malha de serviços" pode significar que existe um teto de conexões e nada mais. Pergunte o que é contado, por qual chave, e o que acontece depois do limite.

## O anteparo é um limite de concorrência com endereço
::: definicao Anteparo
Um anteparo reserva ou limita a quantidade de um recurso (threads, conexões, memória, máquinas) que um grupo de trabalho pode ocupar ao mesmo tempo, para que o esgotamento em um grupo não alcance os outros.
:::

O disjuntor reage a **resultados passados**. O anteparo reage à **ocupação presente**. Essa diferença explica por que um não substitui o outro: o anteparo atua antes de existir a primeira falha, e o disjuntor atua quando já não faz sentido nem tentar.

A documentação da biblioteca Hystrix, da Netflix, mostra os dois encaixados. Cada dependência tem o próprio conjunto de threads, e a chamada passa por duas perguntas em ordem: o circuito está aberto? Há thread livre? Se qualquer resposta for ruim, ela segue para a alternativa [@hystrix]. O mesmo texto separa duas formas de anteparo. Com threads próprias, quem chamou pode desistir de esperar. Com um contador (semáforo), o custo é menor, mas a chamada presa continua presa até o prazo da rede [@hystrix].

| Mecanismo | Pergunta que responde | Sinal | Não resolve |
|---|---|---|---|
| Prazo | Até quando espero esta chamada? | Relógio | A repetição da mesma espera |
| Disjuntor | Vale a pena tentar agora? | Falhas recentes | O período antes de abrir |
| Anteparo | Quanto do meu recurso isto pode ocupar? | Ocupação atual | A espera de quem entrou |
| Descarte | Aceito mais trabalho? | Minha própria carga | A doença do outro serviço |

# imagine
## Onde o quadro de luz ajuda e onde engana
O disjuntor da parede acerta em três pontos: age sozinho, corta rápido e separa a casa em circuitos. Ele engana em outros três, e cada um corresponde a um erro real de projeto.

**O da parede protege o fio; o do programa protege quem espera.** A corrente alta é a causa do dano. Uma falha de rede é um sintoma, e o disjuntor do programa a interpreta por estatística. Ele pode errar para os dois lados.

**O da parede espera uma pessoa; o do programa se religa sozinho.** Isso é cômodo e perigoso. O teste automático usa o pedido de alguém real como cobaia. Se o teste for um pagamento, a cobaia é um cliente.

**No quadro, cada circuito tem um fio próprio.** No programa, a separação é uma escolha de chave que ninguém vê. Um disjuntor chamado "pontos" pode estar desligando três operações diferentes, das quais só uma tem defeito.

# preveja
## Três palpites que costumam falhar
Não encontramos estudo que meça os erros de previsão de quem projeta disjuntores. O que segue são três contas que contrariam o palpite comum, e que você pode refazer.

**"Três falhas seguidas é coisa rara."** Depende do volume. Se cada chamada falha com probabilidade $p$, sem relação com as outras, o número médio de chamadas até aparecerem $k$ falhas seguidas é

$$ E_k = \frac{1-p^k}{p^k(1-p)} $$

A demonstração está na parte das linhas. Com 1% de falhas e $k=3$, dá 1.010.100 chamadas. A cem por segundo, são menos de três horas. Um serviço saudável, com 1% de erro, abre esse disjuntor umas oito vezes por dia. Com 5% de falhas, abre a cada 84 segundos.

**"Três falhas custam três chamadas."** No programa da aula, a falha é contada no segundo em que a chamada sai. É uma simplificação. Na vida real, a falha por prazo só é conhecida quando o prazo acaba, e até lá as outras chamadas continuam entrando. A cem chamadas por segundo, com prazo de 300 ms e $k=3$, entram cerca de 32 chamadas antes de o circuito abrir, não três.

**"Quando o serviço volta, tudo volta."** O circuito só descobre a volta no próximo teste. Na simulação da aula, o serviço voltou no segundo 9 e o cliente só soube no 12. Com pausa fixa $W$ e a volta caindo em um instante qualquer da pausa, a espera extra média é $W/2$, e a pior é $W$.

# rodar
## Quantas chamadas entram antes de o circuito abrir
O programa curto mostra a máquina de estados. Este mostra o que ela não consegue evitar. As chamadas chegam em ritmo constante a um serviço que parou de responder, e cada uma ocupa uma conexão até o prazo.

```python rodar
def antes_de_abrir(por_segundo, prazo_ms, seguidas):
    intervalo = 1000 / por_segundo
    abre_em = (seguidas - 1) * intervalo + prazo_ms
    entradas = [n * intervalo for n in range(100_000) if n * intervalo < abre_em]
    pico = max(sum(1 for e in entradas if e <= t < e + prazo_ms) for t in entradas)
    return len(entradas), pico


for por_segundo in (1, 10, 100, 400):
    for prazo in (300, 3000):
        entram, pico = antes_de_abrir(por_segundo, prazo, 3)
        print(
            f"{por_segundo:>3}/s, prazo {prazo} ms: entram {entram}, pico de {pico} conexões presas"
        )
```

O pico é a lei de Little: chegada vezes tempo de permanência. Com $\lambda$ chamadas por segundo e prazo $T$, até $\lambda T$ ficam presas, e nenhuma escolha de $k$ muda isso, porque a primeira falha só é vista depois de $T$.

::: teorema O disjuntor chega depois do primeiro prazo
Se um serviço para de responder no instante zero, as chamadas chegam à taxa constante $\lambda$ e o único sinal de falha é o prazo $T$, então qualquer disjuntor baseado nesses resultados deixa a ocupação chegar a cerca de $\lambda T$ antes de abrir.
:::

::: demonstracao
Antes de $T$, nenhuma chamada feita após a parada terminou. O disjuntor não recebeu nenhum resultado novo e, como só depende de resultados, continua no estado em que estava, fechado. Nesse intervalo entram $\lambda T$ chamadas e nenhuma sai. Logo a ocupação em $T$ é $\lambda T$, a menos do arredondamento.
:::

O resultado diz como as peças se dividem. O tamanho do estrago inicial é decidido pelo prazo e pelo anteparo. O disjuntor decide o que acontece depois. Com 100 chamadas por segundo e 3 conexões reservadas, o anteparo enche em 30 ms. O primeiro prazo só vence em 300.

## Na sobrecarga parcial, um disjuntor joga capacidade fora
Agora o serviço não caiu. Ele aguenta 100 por segundo e recebe 150. Uma em cada três chamadas falha. O disjuntor abre com 30% de falhas em um segundo e espera 5.

```python rodar
import random


def atendidas(clientes, segundos=600, chegam=150, cabem=100, pausa=5):
    sorteio = random.Random(7)
    volta = [0] * clientes
    total = 0
    for agora in range(segundos):
        ativos = [c for c in range(clientes) if agora >= volta[c]]
        enviadas = chegam / clientes * len(ativos)
        sucesso = min(1, cabem / enviadas) if enviadas else 1
        total += enviadas * sucesso
        for c in ativos:
            cada = round(chegam / clientes)
            falhas = sum(sorteio.random() > sucesso for _ in range(cada))
            if falhas / cada >= 0.3:
                volta[c] = agora + 1 + pausa
    return total / segundos


for clientes in (1, 10, 50):
    print(
        f"{clientes:>2} disjuntores independentes: {atendidas(clientes):.0f} por segundo de 100 possíveis"
    )
print("limite de 100 por segundo na entrada: 100")
```

Com um disjuntor só, o serviço trabalha em um segundo e descansa em cinco. A média ideal seria 100 dividido por 6, uns 17; o sorteio às vezes segura a abertura, e o resultado sobe para 19. Vários disjuntores independentes saem de compasso e desperdiçam menos, mas nenhum chega perto do limite de vazão.

O modelo é generoso com o serviço: supõe que ele atende 100 mesmo recebendo 150. Se a sobrecarga derrubasse a vazão dele, como mostra a aula de falha em cascata, o alívio do disjuntor valeria mais. A lição que resta é de encaixe: **o disjuntor é um interruptor, e a sobrecarga parcial pede um regulador.** Ele serve para "não adianta tentar". Para "mande menos", use limite de concorrência ou de vazão.

Essa leitura combina com um experimento de verdade. Sedghpour, Klein e Tordsson trabalharam com o "circuit breaking" do Istio, que limita pedidos, em uma variedade de cenários de sobrecarga. A configuração estática teve 63% de disponibilidade e mais de 5% de pedidos com prazo estourado. Um controlador que ajustava o limite o tempo todo teve 70% de disponibilidade e manteve a latência de cauda abaixo da meta em 98% do tempo [@sedghpour2021]. Lemos o resumo desse trabalho, não os detalhes do ambiente.

## Três formas de repartir as mesmas 40 conexões
O serviço de pagamento tem 40 conexões. O pagamento ocupa em média 20 delas. Os pontos ocupam 3 em dia normal e tentam ocupar 60 quando a resposta passa de 30 para 600 ms. O programa calcula a chance de uma chamada chegar e não achar lugar, com a fórmula que a próxima parte demonstra.

```python rodar
from math import factorial


def sem_lugar(conexoes, teto_pontos, pagamento, pontos):
    peso = lambda a, b: pagamento**a / factorial(a) * pontos**b / factorial(b)
    estados = [(a, b) for b in range(teto_pontos + 1) for a in range(conexoes - b + 1)]
    total = sum(peso(a, b) for a, b in estados)
    cheio = sum(peso(a, b) for a, b in estados if a + b == conexoes)
    no_teto = sum(peso(a, b) for a, b in estados if a + b == conexoes or b == teto_pontos)
    return cheio / total, no_teto / total


for dia, pontos in (("normal", 3), ("lento", 60)):
    comum = sem_lugar(40, 40, 20, pontos)[0]
    parede = sem_lugar(30, 0, 20, pontos)[0]
    teto = sem_lugar(40, 10, 20, pontos)[0]
    print(
        f"{dia}: pagamento sem lugar: tudo em comum {comum:.2%}, parede 30/10 {parede:.2%}, teto de 10 {teto:.2%}"
    )
```

Com tudo em comum, a lentidão dos pontos tira o lugar de metade dos pagamentos. A parede fixa resolve, e cobra um preço nos dias bons: 0,85% contra 0,04%. O **teto** é melhor que a parede para o pagamento nos dois dias. Os pontos nunca passam de 10, e o pagamento pode usar o que sobrar das 40.

```svg alt="Três fileiras de quarenta conexões em um dia lento. Em comum, os pontos ocupam a maior parte. Com parede, trinta são só do pagamento e dez só dos pontos. Com teto, os pontos param em dez e o pagamento pode usar todas as que estiverem livres." legenda="Cada faixa são as mesmas 40 conexões em um dia lento. Compare o que o pagamento pode alcançar: a seta verde mostra até onde ele chega."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="20" y="30" font-size="16" fill="#e6edf3" font-weight="700">tudo em comum</text><text x="380" y="30" font-size="16" fill="#fb8b8b" text-anchor="end">51% sem lugar</text><rect x="20" y="40" width="270" height="30" fill="#fb8b8b"/><rect x="290" y="40" width="90" height="30" fill="#34d399"/><text x="155" y="61" font-size="15" fill="#14181d" text-anchor="middle">pontos tomam quase tudo</text><text x="20" y="116" font-size="16" fill="#e6edf3" font-weight="700">parede 30/10</text><text x="380" y="116" font-size="16" fill="#facc15" text-anchor="end">0,85% sempre</text><rect x="20" y="126" width="90" height="30" fill="#fb8b8b"/><rect x="114" y="126" width="266" height="30" fill="#34d399"/><path d="M112 120V162" stroke="#e6edf3" stroke-width="4"/><text x="65" y="147" font-size="15" fill="#14181d" text-anchor="middle">pontos</text><text x="247" y="147" font-size="15" fill="#14181d" text-anchor="middle">pagamento</text><text x="20" y="202" font-size="16" fill="#e6edf3" font-weight="700">teto de 10</text><text x="380" y="202" font-size="16" fill="#34d399" text-anchor="end">0,04% ou 0,79%</text><rect x="20" y="212" width="90" height="30" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 5"/><rect x="112" y="212" width="268" height="30" fill="#34d399"/><text x="65" y="233" font-size="15" fill="#fb8b8b" text-anchor="middle">até 10</text><text x="247" y="233" font-size="15" fill="#14181d" text-anchor="middle">pagamento</text><path d="M380 260H34" stroke="#34d399" stroke-width="3"/><path d="M24 260l12-6v12z" fill="#34d399"/><text x="200" y="281" font-size="15" fill="#a9b7c6" text-anchor="middle">o pagamento alcança as 40 se houver vaga</text></svg>
```

# linhas
## Por dentro da contagem de falhas seguidas
::: teorema Espera até k falhas seguidas
Se as chamadas falham de forma independente com probabilidade $p$, com $0<p<1$, o número médio de chamadas até a primeira sequência de $k$ falhas é $E_k = (1-p^k)/(p^k(1-p))$.
:::

::: demonstracao
Seja $E_j$ a média até a primeira sequência de $j$ falhas, com $E_0=0$. Para chegar a $j$, é preciso antes chegar a $j-1$, o que custa $E_{j-1}$ em média. Faz-se então mais uma chamada. Com probabilidade $p$ ela falha e a sequência se completa. Com probabilidade $1-p$ ela dá certo, a contagem zera e tudo recomeça, com custo médio $E_j$. Logo

$$ E_j = E_{j-1} + 1 + (1-p)E_j \quad\Longrightarrow\quad E_j = \frac{E_{j-1}+1}{p} $$

Desenrolando a partir de $E_0=0$, vem $E_k = p^{-1}+p^{-2}+\dots+p^{-k}$. É a soma de uma progressão geométrica, igual a $(1-p^k)/(p^k(1-p))$.
:::

| Taxa de falha | $k=3$ | $k=5$ | $k=10$ |
|---|---|---|---|
| 1% | 1.010.100 | 10,1 bilhões | praticamente nunca |
| 5% | 8.420 | 3,37 milhões | 10,8 trilhões |
| 10% | 1.110 | 111.110 | 11,1 bilhões |
| 30% | 51,5 | 586,5 | 241.928 |
| 50% | 14 | 62 | 2.046 |

A tabela mostra os dois defeitos do critério. Com $k$ pequeno e volume alto, ele abre por acaso. Com $k$ grande, ele é cego para falha parcial: um serviço que erra 30% das vezes, péssimo para o cliente, leva em média 241.928 chamadas para acumular dez falhas seguidas.

A hipótese de independência é a fraqueza da conta. Falhas reais vêm em grupos, e grupos encurtam a espera. Use a tabela como o cenário mais favorável ao serviço saudável, não como previsão.

## A janela com proporção, e por que ela precisa de um mínimo
A alternativa é olhar as últimas $n$ chamadas e abrir quando a proporção de falhas alcança $\theta$. O Resilience4j guarda as $n$ últimas em um vetor circular, ou soma por segundo quando a janela é de tempo. Nos dois casos, só calcula a proporção depois de um número mínimo de chamadas [@resilience4j]. A Hystrix faz igual: primeiro o volume mínimo, depois a porcentagem [@hystrix].

O mínimo existe por causa da estatística de amostras pequenas. Para uma janela cheia, com falhas independentes, a chance de abrir é a cauda da distribuição binomial:

$$ \Pr[X \ge \lceil \theta n\rceil] = \sum_{i=\lceil \theta n\rceil}^{n} \binom{n}{i} p^i (1-p)^{n-i} $$

```python rodar
from math import comb, ceil


def abre(n, p, proporcao=0.5):
    minimo = ceil(n * proporcao)
    return sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(minimo, n + 1))


print("janela   5% falham   20% falham   40% falham   60% falham")
for n in (5, 10, 20, 50, 100):
    print(f"{n:>6}" + "".join(f"{abre(n, p):>13.6f}" for p in (0.05, 0.2, 0.4, 0.6)))
```

Leia por coluna. Com 20% de falhas, uma janela de 5 abre em 5,8% das avaliações, e uma de 50 praticamente não abre. Com 60%, a janela de 100 abre em 98% dos casos e a de 5 em 68%. Janela maior separa melhor os dois mundos. O preço é o tempo para enchê-la.

Duas ressalvas. A conta vale para **uma** janela; como a janela desliza, ela é avaliada a cada chamada, e as avaliações vizinhas são quase iguais. A chance de um alarme falso ao longo de um dia é maior que a da tabela, e menor que a tabela multiplicada pelo número de chamadas. E um limite de 50% ignora de propósito um serviço que falha 40% das vezes. Se 40% é inaceitável para o negócio, o limite está errado, seja qual for a janela.

## Cem instâncias são cem disjuntores
O contador costuma viver na memória de cada instância. Com $N$ instâncias dividindo $\lambda$ chamadas por segundo e um mínimo de $m$ chamadas, cada uma precisa de $mN/\lambda$ segundos para ter opinião. Com 100 instâncias, 50 chamadas por segundo e mínimo de 20, são **40 segundos**. O disjuntor existe na configuração e, na prática, não existe na queda curta.

A conta de chamadas perdidas também multiplica. Com falhas seguidas, cada instância precisa ver as suas $k$ falhas, e o total que entra antes de todas abrirem fica perto de $Nk + \lambda T$.

Compartilhar o estado entre instâncias encurta a detecção. Meiklejohn cita uma proposta que espalha o estado do disjuntor pelo grupo com um protocolo de boatos [@meiklejohn2024, p. 34 do PDF]. O preço é outro sistema distribuído, com atraso e falha próprios, e uma chance maior de um engano local desligar todo mundo. Bronson e coautores fazem um alerta geral que cabe aqui: decisões de cada cliente são piores que as globais, mas a comunicação necessária para a informação global pode ser um novo caminho para a falha se sustentar [@bronson2021, p. 4 do PDF].

## Quanto dura a pausa: a dobra tem garantia
Pausa curta testa demais. Pausa longa recusa depois da volta. Um meio-termo comum é dobrar a pausa a cada teste que falha: $W_0, 2W_0, 4W_0$ e assim por diante.

::: teorema Custo da pausa que dobra
Suponha que o serviço volte $D$ segundos depois da primeira abertura e que os testes sejam instantâneos. Com pausas $W_0, 2W_0, 4W_0,\dots$, a recusa desnecessária depois da volta é menor que $D+W_0$, e o número de testes é menor que $2+\log_2(1+D/W_0)$.
:::

::: demonstracao
O $n$-ésimo teste acontece no instante $S_n = W_0(2^n-1)$. Seja $n$ o primeiro com $S_n\ge D$. Se $n=1$, a recusa extra é $W_0-D\le W_0$, e houve um teste. Se $n>1$, então $S_{n-1}<D$. Como $S_n = 2S_{n-1}+W_0$, vem $S_n < 2D+W_0$, e a recusa extra $S_n-D$ é menor que $D+W_0$. De $S_{n-1}<D$ sai $2^{n-1}<1+D/W_0$, ou seja, $n<1+\log_2(1+D/W_0)$, que está dentro do limite.
:::

Em palavras: a dobra nunca faz a queda parecer mais que o dobro do que foi, fora uma pausa inicial, e testa poucas vezes. Com $W_0=5$ s e queda de 5 minutos, os testes caem em 5, 15, 35, 75, 155 e 315 s: seis testes e 15 s de recusa extra. Uma pausa fixa de 5 s faria sessenta. O pior caso aparece quando a volta acontece logo depois de um teste. Para uma queda de 156 s, o teste seguinte é no 315, com 159 s de recusa sem motivo. Por isso se põe um teto na pausa: com teto $M$, a recusa extra não passa de $M$.

Mendonça, Aderaldo, Cámara e Garlan compararam a pausa estática e a que cresce por outro caminho. Eles modelaram um cliente e um serviço como cadeias de Markov e usaram um verificador de modelos probabilístico. A pausa mais longa (40 unidades de tempo, contra um tempo médio de resposta de 5) teve de longe o pior efeito no tempo total e só um ganho pequeno no tempo em que o cliente segura recursos. As melhores configurações foram as de pausa menor [@mendonca2020, p. 9-10 do PDF].

## O anteparo tem uma fórmula que nasceu na telefonia
O modelo é o de uma central telefônica: chamadas chegam ao acaso, em média $\lambda$ por segundo, cada uma ocupa uma de $c$ conexões por um tempo médio $1/\mu$, e quem chega com tudo ocupado é recusado. Isto é o anteparo sem fila. A carga é $a=\lambda/\mu$, a ocupação média que haveria sem limite.

::: teorema Fórmula B de Erlang
Com chegadas de Poisson e durações exponenciais independentes, a fração de chamadas recusadas é

$$ B(c,a) = \frac{a^c/c!}{\sum_{n=0}^{c} a^n/n!} $$
:::

::: demonstracao
Seja $\pi_n$ a fração do tempo com $n$ conexões ocupadas. Em equilíbrio, as passagens de $n$ para $n+1$ se igualam às de volta: $\lambda\pi_n=(n+1)\mu\pi_{n+1}$. Logo $\pi_{n+1}=\pi_n\,a/(n+1)$ e $\pi_n=\pi_0\,a^n/n!$. A soma dos $\pi_n$ é 1, o que fixa $\pi_0$. Como as chegadas de Poisson não dependem do estado, a fração que encontra o sistema cheio é a fração do tempo em que ele está cheio, $\pi_c$.
:::

Três consequências para projeto.

**A soma dos tempos lentos entra na conta, não a sua natureza.** Se dois tipos de chamada, com cargas $a_1$ e $a_2$ e tempos médios diferentes, dividem as mesmas conexões, o peso do estado $(n_1,n_2)$ é $a_1^{n_1}a_2^{n_2}/(n_1!\,n_2!)$. Confira pelo mesmo equilíbrio, uma classe por vez. Somando os estados com o mesmo total, o binômio de Newton devolve $B(c,a_1+a_2)$. Os dois tipos têm a **mesma** chance de recusa. É por isso que, no reservatório comum, o pagamento sofre exatamente o que os pontos sofrem: 51%.

**Juntar é eficiente.** Com 80% de carga por conexão, $B(10,8)$ é 12,2%, $B(20,16)$ é 6,4%, $B(40,32)$ é 2,7% e $B(100,80)$ é 0,4%. Cada parede que você levanta anda nessa tabela para trás. O isolamento tem esse custo mesmo quando nada falha.

**Prazo é tamanho de anteparo.** Na queda, a duração de cada chamada vira o prazo $T$, e a carga vira $\lambda T$. Reduzir o prazo dos pontos de 600 para 300 ms leva a carga de 60 para 30. No reservatório comum de 40 conexões, a recusa cai de 51% para 25%. Ajuda, e não resolve.

## O teto protege tanto quanto a parede
A parte anterior mostrou isso em um exemplo. Vale sempre.

::: teorema Teto contra parede
Sejam $c$ conexões, uma classe crítica com carga $a_1$ e uma classe arriscada com carga $a_2$ limitada a no máximo $k<c$ conexões. Se a crítica pode usar qualquer conexão livre, a recusa dela é no máximo $B(c-k,a_1)$, a recusa que teria com $c-k$ conexões exclusivas. Isso vale para qualquer $a_2$, por maior que seja.
:::

::: demonstracao
Primeiro, $B(c,a)$ diminui quando $c$ aumenta. Da fórmula sai $B(c,a)=aB(c-1,a)/(c+aB(c-1,a))$. Isso é menor que $B(c-1,a)$ quando $a(1-B(c-1,a))<c$. O lado esquerdo é a ocupação média com $c-1$ conexões, que não passa de $c-1$.

Agora escreva $S_m=\sum_{i=0}^{m}a_1^i/i!$. Os estados com $j$ conexões na classe arriscada têm peso total $w_j=(a_2^j/j!)\,S_{c-j}$, para $j$ de 0 a $k$. A crítica é recusada quando $n_1=c-j$, e essa fração dentro de cada grupo é $B(c-j,a_1)$. A recusa dela é, portanto,

$$ \frac{\sum_{j=0}^{k} w_j\,B(c-j,a_1)}{\sum_{j=0}^{k} w_j} $$

uma média ponderada de valores que não passam de $B(c-k,a_1)$, porque $c-j\ge c-k$.
:::

O mesmo raciocínio, visto do outro lado, mostra quem paga. A classe arriscada, com $n_1$ conexões tomadas pela crítica, dispõe de $\min(k,c-n_1)$, que nunca é mais que $k$. Então a recusa dela é maior ou igual à que teria com a parede. No exemplo, em dia normal, sobe de 0,08% para 0,12%. É um bom negócio quando as classes têm importância diferente, e um mau negócio quando as duas são críticas.

A demonstração cobre recusa, não tempo. Se o recurso comum for processador, a chamada aceita da classe arriscada ainda deixa as outras mais lentas. E ela supõe que o teto é respeitado, o que a biblioteca cliente pode não fazer.

## Embaralhar as partes: quando há muitos clientes
Quando a ameaça é um cliente e não uma dependência, dá para dividir máquinas. Com 8 máquinas em 4 pares fixos, um cliente ruim derruba o par dele e um quarto dos clientes. O texto da AWS sobre *shuffle sharding* propõe dar a cada cliente uma combinação de 2 entre 8. São 28 combinações, e só quem tiver exatamente a mesma sofre a perda total [@aws2019b]. Sorteando ao acaso, outro cliente tem as mesmas duas com chance 1/28 (3,6%), uma em comum com 12/28 (42,9%) e nenhuma com 15/28 (53,6%).

O número do meio é o que costuma ficar fora da conversa: quatro em cada dez vizinhos perdem **uma** das duas máquinas. O esquema só funciona se o cliente tentar de novo na outra e se a que restou aguentar a carga dobrada. No Route 53, segundo o mesmo texto, são 2.048 servidores virtuais e 4 por domínio, o que dá cerca de 730 bilhões de combinações [@aws2019b]. Refizemos a conta: 730.862.190.080.

# quebre
## O disjuntor que derrubou o que funcionava
O estudo mais instrutivo sobre o assunto trata de quando ele piora as coisas. Meiklejohn e quatro coautores, em trabalho feito com a DoorDash, classificaram implementações de código aberto e contaram o que viram em uma plataforma de mais de 500 serviços [@meiklejohn2022, p. 1-5].

O caso central é de **chave grossa demais**. O serviço de pedidos chama o de pagamentos para criar, alterar e cancelar. Um defeito quebra o cancelamento de um único tipo de pedido. As falhas entram no contador comum, o circuito abre, e com ele param o cancelamento de todos os tipos, ou até a criação de pedidos, que estava perfeita. Os autores dizem que o exemplo se inspira em um defeito real, no qual um tipo de pedido derrubou o cancelamento de todos [@meiklejohn2022, p. 10].

Eles chamam de **sensibilidade** o modo como o estado do disjuntor é repartido: por serviço, por método, pelo caminho da chamada ou pelos argumentos. E mostram uma armadilha de engenharia de software. A boa prática de juntar chamadas repetidas em uma função auxiliar, com o disjuntor anotado nela, mistura todos os usos em um contador só. Um programador limpa o código e piora a tolerância a falhas sem ver nada na revisão [@meiklejohn2022, p. 6-10].

```svg alt="À esquerda, criar, alterar e cancelar passam por um único disjuntor aberto por causa do cancelar, e os três param. À direita, cada operação tem o seu disjuntor e só cancelar fica aberto." legenda="O defeito está só em cancelar. Compare quantas operações param em cada lado."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="100" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">uma chave só</text><text x="300" y="28" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">uma por operação</text><path d="M200 14V236" stroke="#32404f" stroke-width="2"/><g font-size="15" text-anchor="middle"><rect x="12" y="50" width="72" height="34" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="48" y="72" fill="#e6edf3">criar</text><rect x="12" y="108" width="72" height="34" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="48" y="130" fill="#e6edf3">alterar</text><rect x="12" y="166" width="72" height="34" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="48" y="188" fill="#e6edf3">cancelar</text><path d="M86 67L128 117M86 125H128M86 183L128 133" stroke="#fb8b8b" stroke-width="2.5"/><rect x="130" y="104" width="60" height="42" rx="8" fill="#fb8b8b"/><text x="160" y="130" fill="#14181d" font-weight="700">aberto</text><text x="100" y="230" fill="#fb8b8b">3 operações paradas</text><rect x="212" y="50" width="72" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="248" y="72" fill="#e6edf3">criar</text><rect x="212" y="108" width="72" height="34" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="248" y="130" fill="#e6edf3">alterar</text><rect x="212" y="166" width="72" height="34" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="248" y="188" fill="#e6edf3">cancelar</text><path d="M286 67H310M286 125H310" stroke="#34d399" stroke-width="2.5"/><path d="M286 183H310" stroke="#fb8b8b" stroke-width="2.5"/><rect x="312" y="50" width="76" height="34" rx="8" fill="#34d399"/><text x="350" y="72" fill="#14181d">fechado</text><rect x="312" y="108" width="76" height="34" rx="8" fill="#34d399"/><text x="350" y="130" fill="#14181d">fechado</text><rect x="312" y="166" width="76" height="34" rx="8" fill="#fb8b8b"/><text x="350" y="188" fill="#14181d" font-weight="700">aberto</text><text x="300" y="230" fill="#34d399">1 operação parada</text></g></svg>
```

Dois outros relatos do mesmo artigo merecem lugar em uma lista de testes [@meiklejohn2022, p. 13-14].

- **Alguém de fora abriu um circuito de dentro.** Pedidos vindos de fora da plataforma geravam erros que contavam contra uma chamada interna. O circuito abriu e parou os demais usuários. É a mesma família do "saldo insuficiente" do desafio curto, só que agora pode ser um ataque.
- **O circuito abriu contra um serviço que não recebeu nada.** Várias chamadas saíam em paralelo. Uma falhou, a linguagem cancelou as irmãs lançando uma exceção, e o disjuntor de cada irmã contou o cancelamento como falha do serviço dela.

O desfecho está na tese de Meiklejohn, que chama a empresa de Foodly: depois de incidentes com exatamente essa forma, ela decidiu que disjuntores não seriam mais aplicados de modo universal entre os serviços [@meiklejohn2024, p. 172 do PDF]. É o relato de uma organização, contado por quem propôs a solução. Não mede quantas quedas os disjuntores evitaram antes.

## Quem instalou o disjuntor cortou o serviço de outra área
A chave grossa é um defeito de desenho. Ela também é uma decisão sobre o trabalho dos outros, tomada em um arquivo que os outros nunca viram. A cena é composta e fictícia, com números inventados.

Uma rede de hotéis tem um sistema de reservas, da equipe de Nivaldo, e um serviço de pedidos do hóspede, da equipe de Cléber: vaga na garagem, chegada tarde, quarto adaptado. O primeiro chama o segundo, com um disjuntor cuja chave é "pedidos do hóspede", tudo junto.

Em uma sexta-feira, a leitura de placas da garagem falha. São 12 chamadas por minuto de um total de 30, ou 40% de erro, e o circuito abre com 30%. Ele fica aberto das 19h10 às 19h52. Nesse tempo, 1.260 chamadas são recusadas. Dessas, 504 iam para a garagem quebrada. As outras **756 iam para algo que funcionava**, e entre elas estavam nove pedidos de quarto adaptado.

Abigail usa cadeira de rodas e fez um dos nove. A tela disse "pedido enviado", porque a equipe de Nivaldo achou melhor não assustar o hóspede. Ela chegou às 23h, e o quarto tinha um degrau no banheiro.

### Duas reclamações justas
**Cléber** soube pelo balcão. "O meu serviço estava no ar. Vocês me desligaram, ninguém me avisou, e quem pediu desculpas à hóspede fui eu." Ele quer que o disjuntor saia hoje.

**Nivaldo** lembra o verão passado. O serviço de Cléber ficou lento, prendeu as conexões de reservas e parou a venda de quartos por três horas. "Quem respondeu por aquilo fui eu. Sem o disjuntor, a sua próxima lentidão é minha de novo."

Nenhum dos dois inventou nada. Um defende quem já reservou, e o outro, quem ainda quer reservar. O erro comum aos dois está em uma linha que ninguém discutiu: a chave.

### O que um corte à toa ensina
Stephen Dixon, Christopher Wickens e Jason McCarley puseram 32 estudantes para vigiar um sistema com a ajuda de um alarme imperfeito, enquanto faziam outra tarefa. O alarme que disparava à toa prejudicou o desempenho mais do que o que deixava passar falhas. Também mexeu com as duas formas de confiança: agir quando ele toca e ficar tranquilo quando ele se cala [@dixon2007].

Lemos o resumo. São estudantes em um simulador, e a pessoa ali decidia se obedecia. O disjuntor não pergunta. A leitura desta aula é que ele tem um custo a mais: o corte falso cai sobre uma equipe que não escolheu o alarme. Cléber pede a retirada depois de **um** caso, e ele não está exagerando. Só que atender ao pedido devolve o verão passado.

### Dividir a chave também tem preço
| Caminho | Ganha | Perde |
|---|---|---|
| Tirar o disjuntor | nenhum corte falso | a proteção das reservas na próxima lentidão |
| Deixar como está e avisar Cléber quando abrir | ele fica sabendo na hora | 756 recusas à toa, agora com aviso |
| Uma chave por operação, com teto de conexões para o conjunto | a garagem cai sozinha | reação lenta onde há pouco volume |

A terceira parece a melhor até a hora da conta. O disjuntor precisa de 20 chamadas para ter opinião. A garagem junta 20 em 1 minuto e 40 segundos. O quarto adaptado, com nove pedidos em 42 minutos, levaria **uma hora e meia**. Para ele, o disjuntor não existe.

Então os dois mudam a pergunta. Quarto adaptado não pode ter disjuntor nem "pedido enviado" de mentira. Se a chamada falha, o pedido vai para uma lista que a recepção liga para confirmar em até 15 minutos. A garagem ganha a própria chave. O teto de conexões, comum a todas, protege as reservas enquanto cada circuito decide.

O custo fica assim. A recepção ganha uma tarefa que nunca pediu, e o gerente dela precisa aceitar. Nivaldo perde a liberdade de mudar limites sozinho: a chave e o limite de cada operação passam a ter o nome de Cléber ao lado do dele. Cléber perde o argumento de que o problema é sempre dos outros, porque terá de dizer, operação por operação, o que pode ser recusado. E a mensagem na tela passa a ser "ainda não confirmado", que gera telefonemas.

::: exercicio Avise antes de cortar
A sua equipe vai pôr um disjuntor na frente do serviço de outra área. Escreva a mensagem a quem cuida dele, em até seis frases, antes de ligar.
:::
::: solucao
Uma versão: "Cléber, quero proteger as reservas quando o seu serviço ficar lento, e isso significa recusar chamadas para você. Pensei em um circuito para cada operação, e nunca um só para tudo. Preciso que você me diga quais pedidos não podem ser recusados e o que fazer com eles se o serviço cair. Quando um circuito abrir, a sua equipe recebe o aviso no mesmo minuto, com a operação e o motivo. Vamos abrir cada um de propósito na terça às 10h, para você ver o que o hóspede vê. Se algo ali não servir, não ligamos."

**Correção, de 0 a 5.** Diz com clareza que vai recusar trabalho da outra equipe (1). Pergunta o que não pode ser recusado (1). Nomeia a chave em palavras do negócio (1). Combina o aviso e o teste, com data (1). Deixa a outra parte capaz de mudar ou adiar a decisão (1).
:::

**Um degrau acima.** Uma principal lê cada disjuntor como um acordo entre duas equipes e procura a segunda assinatura. Uma diretora pergunta por que a tela mentiu para Abigail. Ela cobra taxa de conclusão das reservas, e "pedido enviado" sobe essa taxa. Ninguém mostrou a ela quantos pedidos foram enviados para lugar nenhum, e ela também não tinha perguntado.

## A dependência que está doente só para você
Huang e coautores, com incidentes do Azure, deram nome a um tipo de falha que derruba a lógica do disjuntor: a **falha cinzenta**. Eles a definem por observação diferente: ao menos um aplicativo vê o sistema doente, enquanto o observador do próprio sistema o vê saudável [@huang2017, p. 3].

O disjuntor ajuda aqui, porque observa do lugar de quem usa. Mas a mesma definição mostra dois limites.

**O teste pode olhar para o lugar errado.** Se a volta é decidida por uma rota de saúde que responde sem tocar no banco de dados, o circuito fecha com o serviço ainda doente, abre de novo, e fica nesse vaivém. O Envoy documenta o caso: quando a verificação ativa passa e o tráfego real falha, a máquina volta cedo demais ao balanceamento, e há uma opção para desligar esse comportamento [@envoyod].

**Retirar o doente pode adoecer os outros.** O artigo conta um caso em que um servidor degradado era reiniciado, voltava, recebia escrita e caía de novo, até ser retirado. A capacidade perdida apertou os servidores saudáveis e terminou em falha em cascata [@huang2017, p. 2]. É por isso que o Envoy tem um percentual máximo de máquinas retiradas: passado o limite, a máquina ruim **fica** [@envoyod]. Parece errado e está certo. Se a maioria parece doente, o mais provável é que a carga ou o observador seja o problema.

## Um sistema com dois modos é mais difícil de testar
A objeção mais forte vem da biblioteca de engenharia da Amazon. O texto da empresa sobre prazos e novas tentativas reconhece o uso de disjuntores e aponta o custo: eles introduzem comportamento modal, difícil de testar, e podem aumentar bastante o tempo de recuperação. A escolha relatada é limitar as novas tentativas com um balde de fichas local [@aws2019a].

A divergência com quem recomenda o disjuntor por padrão tem uma explicação concreta. O balde de fichas limita a **carga extra** das repetições e deixa passar a primeira tentativa de cada pedido. Nunca recusa um pedido que daria certo. O disjuntor recusa também a primeira tentativa, o que só compensa quando ela tem custo alto para quem chama. Então:

| Situação | Quem tem razão |
|---|---|
| Chamada assíncrona, conexão barata, problema é a tempestade de repetição | O texto da Amazon: limite as repetições |
| Thread presa por chamada, prazo longo que você não controla, alternativa pronta | Quem defende o disjuntor |
| Dependência obrigatória, sem alternativa | Nenhum dos dois traz a resposta de volta; o disjuntor só torna o erro rápido |

Esta tabela é interpretação da aula, não resultado medido.

Bronson e coautores somam um motivo a favor. Nas falhas metaestáveis, o sistema continua derrubado depois que a causa inicial some, porque um laço o mantém assim; bloquear todos os pedidos com um disjuntor está na lista de saídas que eles citam, ao lado de descartar carga e limitar repetições [@bronson2021, p. 4 do PDF]. Em um levantamento posterior de incidentes públicos, a política de novas tentativas foi o mecanismo mais comum de sustentação, em mais da metade dos casos estudados [@huanglx2022, p. 4 do PDF]. A aula de falha em cascata cuida desse laço.

## O que os experimentos mostram, e quanto pesam
| Estudo | Método | Resultado | Por que ter cautela |
|---|---|---|---|
| Mendonça e outros (2020) | Verificação de modelo, 1 cliente e 1 serviço | Retry e disjuntor bem ajustados reduzem muito a retenção de recursos, com aumento moderado do tempo | Os autores avisam: sem falhas de rede e sem validação empírica |
| Costa e outros (2022) | Experimento com as bibliotecas Polly (C#) e Resilience4j (Java) | O Retry pode ser mais eficaz que o disjuntor para reduzir a disputa por recursos externos | Lemos só o resumo |
| Sedghpour e outros (2021) | Istio em Kubernetes, sobrecarga | Limite adaptável supera o estático | "Disjuntor" ali é limite de pedidos; lemos só o resumo |
| Meiklejohn e outros (2022) | Mapeamento de bibliotecas e estudos de caso | Chave grossa reduz a confiabilidade | Uma empresa, casos simplificados pelos autores |

As fontes são [@mendonca2020, p. 10 do PDF; @costa2022; @sedghpour2021; @meiklejohn2022]. O resultado de Costa e colegas surpreende quem só leu catálogos de padrões. Uma razão possível, que é nossa: com um cliente só e espera crescente entre tentativas, o próprio Retry já para de bater na porta. O disjuntor ganha quando **muitos pedidos independentes** compartilham o aprendizado de que a porta está fechada.

Uma revisão sistemática recente partiu de 412 registros, ficou com 26 estudos e concluiu que limites apertados demais no disjuntor reduzem a vazão, e que o isolamento limita o alcance da falha, mas reduz o aproveitamento dos recursos [@mohammad2025, p. 3]. É um texto de um único autor no arXiv, e vinte e seis estudos com métodos e métricas diferentes são pouco para recomendar números. Nenhum dos trabalhos que lemos sustenta "50% em 10 segundos" como valor universal. Esses números são ponto de partida de biblioteca.

## Quando o próprio anteparo falha
- **A thread que não morre.** A Hystrix avisa que, no Java, o prazo devolve o controle a quem chamou, mas a thread pode continuar presa se a biblioteca de rede ignorar a interrupção. O anteparo enche de trabalho já abandonado [@hystrix]. O prazo tem de existir também dentro do cliente de rede.
- **O recurso comum esquecido.** Conexões separadas sobre o mesmo processador, a mesma memória ou o mesmo banco de dados. A parede existe em um andar e falta no outro.
- **O abraço entre reservatórios.** O livro de SRE do Google descreve dois serviços que se chamam usando o mesmo conjunto de threads que atende pedidos: cada um espera uma vaga no outro, e o entupimento se espalha [@ulrich2016]. Separe quem recebe de quem espera.
- **A recusa contada como falha.** A Hystrix informa ao disjuntor sucessos, falhas, prazos e também **recusas** por falta de thread [@hystrix]. Assim um pico local, com a dependência saudável, pode abrir o circuito. Decida de propósito se a recusa do anteparo conta.

# agora
## Exercícios
::: exercicio Alarme falso por dia
Um serviço saudável falha em 10% das chamadas, de forma independente. O disjuntor abre com 3 falhas seguidas. Chegam 20 chamadas por segundo. De quanto em quanto tempo ele abre por acaso? O que muda com 5 falhas seguidas?
:::
::: solucao
Para $p=0{,}1$ e $k=3$, $E_3=1.110$ chamadas, ou 55,5 segundos. Com $k=5$, são 111.110 chamadas, ou 5.555 segundos: cerca de uma hora e meia. Nenhum dos dois é aceitável para um serviço que está em seu estado normal. O defeito é o critério: com 10% de falhas esperadas, use proporção em uma janela.
:::

::: exercicio Tamanho do anteparo
Uma dependência recebe 50 chamadas por segundo e responde em 80 ms. O prazo é de 400 ms. Qual o menor número de conexões que recusa no máximo 1% em dia normal? Quanto ele recusa se a dependência travar?
:::
::: solucao
A carga normal é $50\times0{,}08=4$. Calculando a fórmula: $B(8,4)=3{,}04\%$, $B(9,4)=1{,}33\%$ e $B(10,4)=0{,}53\%$. São **10** conexões, e não 4: a média ignora as rajadas. Travada, a carga vira $50\times0{,}4=20$, e $B(10,20)$ é 53,8%. Essa recusa é o anteparo fazendo o seu trabalho: o estrago parou em 10 conexões, quando a dependência queria 20.
:::

::: exercicio Disponibilidade com alternativa
Os pontos funcionam 99,5% do tempo. Quando falham, o pagamento segue e grava os pontos em uma fila que funciona 99% do tempo. Qual a disponibilidade do conjunto se as falhas forem independentes? E se, nos momentos em que os pontos caem, a fila só funcionar em 60% das vezes, porque divide a mesma rede?
:::
::: solucao
Independentes: $1-0{,}005\times0{,}01=99{,}995\%$. Com a dependência: $1-0{,}005\times0{,}40=99{,}8\%$. O que importa é a chance de a alternativa funcionar **dado que** o principal falhou. O tempo indisponível é quarenta vezes maior, com o mesmo desenho no quadro. Por isso a documentação da Hystrix pede alternativa sem dependência de rede sempre que possível [@hystrix].
:::

::: exercicio A chave certa
Um serviço de documentos guarda os arquivos em 16 partes. A parte 7 fica fora do ar. As chamadas se dividem por igual, e o disjuntor abre com 50% de falhas. Compare uma chave por serviço com uma chave por parte. Depois troque o limite para 5%.
:::
::: solucao
Por serviço, a parte 7 responde por 1/16 das chamadas, 6,25% de falhas. Com limite de 50%, o disjuntor **nunca abre**, e cada chamada à parte 7 espera o prazo inteiro. Com limite de 5%, ele abre, e derruba as 15 partes saudáveis. Nenhum limite funciona com a chave errada. Com chave por parte, a parte 7 tem 100% de falhas e abre sozinha. O preço: cada contador recebe 1/16 do tráfego e demora 16 vezes mais para encher a amostra mínima. A documentação do Azure traz o mesmo alerta sobre dados repartidos [@azurecb].
:::

::: exercicio Nível de qualificação: o limite do teto
No teorema do teto contra a parede, mostre que, quando a carga arriscada $a_2$ cresce sem limite, a recusa da classe crítica tende exatamente a $B(c-k,a_1)$. Conclua o que o teto garante e o que ele não garante.
:::
::: solucao
A recusa é $\sum_j w_jB(c-j,a_1)/\sum_j w_j$, com $w_j=(a_2^j/j!)S_{c-j}$ e $j$ de 0 a $k$. Divida numerador e denominador por $a_2^k$. Cada termo com $j<k$ fica multiplicado por $a_2^{j-k}$, que tende a zero. Sobram os termos $j=k$, e o quociente tende a $B(c-k,a_1)$.

O limite nunca é ultrapassado e é alcançado no pior caso. O teto equivale, na pior hora, à parede. Em qualquer hora melhor, ele devolve a sobra à classe crítica. O que ele não garante: a tolerância a **duas** classes ruins ao mesmo tempo. Com tetos $k_1$ e $k_2$ em duas classes arriscadas, a mesma demonstração dá $B(c-k_1-k_2,a_1)$. Dez dependências com teto de 10 em 40 conexões não protegem ninguém.
:::

## Um roteiro de pesquisa que cabe em um mês
**Pergunta.** Em uma dependência que falha em parte, qual critério perde menos pedidos bons: falhas seguidas, proporção em janela ou limite de repetições sem disjuntor?

**Método.** Dois serviços na sua máquina, um gerador de carga com chegadas ao acaso e um injetor que controla a taxa de falha (0, 5, 20, 40 e 100%) e a sua concentração no tempo (falhas isoladas ou em rajadas de mesma média). Para cada combinação, trinta execuções com sementes registradas.

**Medidas.** Pedidos bons recusados, segundos de conexão presa, tempo até reagir e tempo até voltar. Registre as quatro: um critério pode ganhar em uma e perder em outra.

**Ameaças.** Um cliente só esconde o efeito de muitas instâncias. O gerador que espera a resposta antes de mandar a próxima chamada reduz a carga justamente na queda, e isso favorece quem não tem proteção. Parâmetros escolhidos depois de ver o resultado também: fixe-os antes.

**Extensão.** Os modelos de Mendonça e colegas estão publicados para o verificador PRISM [@mendonca2020, p. 10 do PDF]. Comparar a previsão deles com a sua medição atacaria a limitação que os próprios autores declaram.

# lembrar
## O que continua em debate
::: debate O disjuntor deve ser padrão em toda chamada?
**Sim, dizem os defensores da malha de serviços.** O argumento é o esquecimento. Quem depende de cada equipe lembrar de instalar terá uma chamada sem proteção. O Envoy apresenta como vantagem impor limites na rede, sem mudar cada aplicação [@envoycb].

**Não, respondem Meiklejohn e colegas.** O que é transparente também é invisível. A proteção automática não sabe qual parte da chamada define a falha, e a equipe nem percebe que uma mudança de código trocou a chave [@meiklejohn2022, p. 6-7].

**Uma síntese possível.** Limites de concorrência e prazos podem ser padrão, porque raramente recusam um pedido que daria certo em dia normal. O disjuntor por contagem de falhas pede uma chave pensada e uma alternativa testada, e por isso deve ser escolha consciente. Esta síntese é da aula.
:::

## Problemas em aberto
::: aberto Quanto a chave fina atrasa a reação
**Pergunta.** Repartir o estado por método, máquina ou cliente evita desligar o que funciona, mas cada contador recebe menos dados. Qual o ponto de equilíbrio? Meiklejohn e coautores listam essa questão entre os desafios sem resposta [@meiklejohn2022, p. 14].

**Como investigar.** Modelo com chave em níveis: o contador fino usa a informação do grosso enquanto tem poucos dados, como em uma média ponderada. Compare com chaves fixas em registros de incidentes ou em falhas injetadas.

**Ameaça.** Registros públicos quase nunca trazem as chamadas uma a uma. **O que mudaria a conclusão:** se as falhas reais forem quase sempre do serviço inteiro, a chave fina só traz atraso.
:::

::: aberto Ajustar sozinho sem oscilar
**Pergunta.** Aderaldo mostra em sua tese que o espaço de configurações cresce de forma exponencial com serviços, cargas e falhas, e que há parâmetros muito mais sensíveis que outros [@aderaldo2025]. Dá para o sistema achar os números e continuar estável quando vários ajustam ao mesmo tempo?

**Como investigar.** Um controlador por serviço, em uma cadeia de três ou mais, com carga que varia. Meça se as decisões de um viram perturbação para o outro.

**Ameaça.** O controlador é ajustado na mesma carga em que é avaliado. Separe as duas.
:::

::: aberto Segurar só as repetições
**Pergunta.** O RetryGuard, proposto em 2025, suprime as repetições e deixa passar os pedidos novos, e os autores contrastam isso com o disjuntor, que corta os dois [@tavori2025, p. 2]. Em que condições isso é suficiente?

**Como investigar.** Separe duas causas de queda: excesso de carga e defeito. No excesso, segurar repetições devolve capacidade. No defeito, a primeira tentativa também é perdida, e quem segura thread continua sofrendo.

**O que mudaria a conclusão.** Se quase todas as quedas longas forem sustentadas por repetição, o disjuntor perde boa parte da justificativa.
:::

## Para decidir na segunda-feira
1. Escreva a chave de cada disjuntor em uma frase: "desliga tal operação, de tal serviço, para tais clientes". Se a frase assustar, a chave está grossa.
2. Compare $mN/\lambda$ com a duração das quedas que preocupam. Se for maior, o disjuntor é decoração; fique com prazo e anteparo.
3. Dimensione o anteparo com a carga normal e a fórmula B, e confira quanto ele prende na queda, $\lambda T$.
4. Prefira teto a parede quando só um dos lados é crítico.
5. Force cada circuito a abrir em um teste, com hora marcada, e veja o que a pessoa recebe. Um circuito que nunca abriu é uma promessa que ninguém conferiu.
