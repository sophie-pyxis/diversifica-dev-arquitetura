# ideia
## Cada proteção é uma função que embrulha outra
A parte curta diz que a ordem muda o resultado. Dá para dizer isso com precisão e tirar consequências.

::: definicao Camada de proteção
Uma operação $f$ é algo que se chama e que, depois de um tempo, devolve um resultado: sucesso, falha passageira, falha definitiva ou recusa. Uma camada $L$ recebe uma operação e devolve outra, $L(f)$, com a mesma forma. Uma pilha é a composição $L_1(L_2(\dots L_k(f)))$, em que $L_1$ é a mais externa.
:::

Como toda camada devolve algo com a mesma forma, qualquer ordem **compila e roda**. Nenhuma ferramenta reclama de uma pilha mal montada. E a composição não é comutativa: em geral $L_1(L_2(f))$ e $L_2(L_1(f))$ são operações diferentes. O erro de ordem é silencioso por construção.

Para prever o efeito de uma troca, pergunte três coisas a cada camada. O que ela conta? Por quanto tempo ela lembra? Que resultado ela transforma em outro?

| Camada | O que conta | Quanto dura a memória | O que transforma |
|---|---|---|---|
| Limite de chamadas simultâneas | quem está dentro agora | enquanto a operação dura | excesso em recusa |
| Prazo total | tempo desde o começo | um pedido | demora em falha |
| Nova tentativa | falhas deste pedido | um pedido | falha em outra chance |
| Disjuntor | falhas recentes | muitos pedidos | chamada em recusa |
| Prazo por chamada | tempo desta chamada | uma chamada | demora em falha |

A segunda coluna guarda o segredo desta aula. O que uma camada conta é o que passa por ela, e **o que passa por ela depende de quem está dentro**. O número 4 de um disjuntor não tem significado sozinho. Significa quatro chamadas se ele está dentro das tentativas, e quatro pedidos se está fora.

## As bibliotecas discordam entre si, e cada uma tem um motivo
Seria de esperar que a ordem certa estivesse decidida. Compare o que quatro projetos trazem de fábrica, de fora para dentro:

| Projeto | Ordem | Consequência |
|---|---|---|
| .NET, manipulador padrão | limite, prazo total, tentativas, disjuntor, prazo por chamada [@net2026] | a vaga fica ocupada durante as pausas |
| Resilience4j, por anotações | tentativas, disjuntor, limite de taxa, prazo, limite de simultâneas [@resilience4j2026] | sem prazo total na pilha; a vaga só é ocupada na chamada |
| gRPC | prazo da chamada, tentativas, com um freio por servidor [@grpc2026] | o freio limita repetições, e não chamadas |
| Envoy | prazo da rota, tentativas, prazo por tentativa [@envoytempo2026] | acabado o prazo da rota, não há nova tentativa |

Três dos quatro trazem um tempo que cobre todas as tentativas. Na pilha por anotações do Resilience4j, você precisa acrescentá-lo. O .NET e o Resilience4j também discordam sobre onde fica o limite de simultâneas. A documentação do Polly, a biblioteca que o .NET usa por baixo, trata as duas ordens de prazo e tentativa como desenhos legítimos com efeitos diferentes, e publica um diagrama para cada uma [@polly2026]. É a postura desta aula: a ordem é uma decisão, com um padrão razoável para começar.

## Um nome, duas coisas
"Circuit breaker" não quer dizer o mesmo em toda parte. No padrão descrito pela Microsoft, ele é uma máquina de três estados que conta falhas e, quando passa do limite, recusa por um tempo [@azure2026]. No Envoy, o recurso com esse nome são **limites**: máximo de conexões, de pedidos pendentes, de pedidos ativos e de novas tentativas ao mesmo tempo [@envoylimite2026]. Isso se parece com o anteparo da aula de disjuntor. Não há contagem de falhas nem estado aberto por tempo.

A confusão tem efeito prático na leitura de pesquisas. Quando Saleh Sedghpour e colegas medem o "circuit breaker" em uma malha de serviço, variam o tamanho máximo da fila, 1, 20 ou 1.024 [@saleh2022, seção 4.1.3]. O resultado vale para limites de fila. Não diz nada sobre o disjuntor que conta falhas. Antes de combinar padrões, escreva o que cada nome faz no produto que você usa.

# imagine
## Onde a roupa explica e onde ela atrapalha
A cena acerta em que as mesmas três peças, em outra ordem, deixam você com frio. Acerta também na pergunta: o que esta camada cobre?

Ela engana em dois pontos. Roupas não se lembram de ontem, e o disjuntor lembra: ele protege o próximo pedido com o que aprendeu nos anteriores. E um casaco a mais só pesa. Uma camada a mais de tentativas multiplica a chamada que chega ao outro lado, e pode ser ela o motivo da tempestade.

# preveja
## Quantas tentativas cabem no prazo
O programa mostrou duas tentativas onde a configuração dizia três. A conta geral ajuda a não ser surpreendido.

::: teorema Tentativas que cabem
Com prazo total $D$, prazo por chamada $T$ e pausa fixa $P$ entre tentativas, se só se começa uma tentativa que cabe inteira, o número delas contra uma dependência travada é no máximo

$$ k = \left\lfloor \frac{D + P}{T + P} \right\rfloor $$
:::

::: demonstracao
Com $k$ tentativas há $k$ esperas de duração $T$ e $k - 1$ pausas. Elas cabem quando $kT + (k-1)P \le D$. Somando $P$ dos dois lados, $k(T + P) \le D + P$. O maior inteiro que satisfaz é o do enunciado.
:::

Na aula, $(1000 + 100)/(300 + 100) = \text{2,75}$, e portanto 2. O "3" da configuração nunca é alcançado quando a dependência trava. Ele só vale quando as falhas são rápidas.

O mesmo acontece com um padrão de mercado. O manipulador do .NET vem com 30 segundos no total, 10 por tentativa, três repetições e pausa exponencial a partir de 2 segundos [@net2026]. São quatro chamadas possíveis no papel. Sem o sorteio da pausa, que o produto liga por padrão, a agenda contra um serviço travado é esta:

```python rodar
def caber(prazo, chamada, pausas):
    agora, linhas = 0, []
    for n, pausa in enumerate([0, *pausas], 1):
        inicio = agora + pausa
        if inicio >= prazo:
            linhas.append((n, inicio, None))
            break
        agora = min(inicio + chamada, prazo)
        linhas.append((n, inicio, agora - inicio))
    return linhas


for n, inicio, duracao in caber(30, 10, [2, 4, 8]):
    if duracao is None:
        print(f"tentativa {n}: começaria em {inicio} s, depois do prazo")
    else:
        print(f"tentativa {n}: começa em {inicio} s e tem {duracao} s")
```

```svg alt="Linha de 0 a 30 segundos com três tentativas: de 0 a 10, de 12 a 22 e de 26 a 30, esta cortada; a quarta começaria aos 38" legenda="Agenda dos valores de fábrica do .NET contra um serviço travado, sem o sorteio das pausas. A terceira tentativa tem 4 dos 10 segundos. A quarta fica fora."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><text x="20" y="26" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">prazo total: 30 s</text><path d="M20 40H380" fill="none" stroke="#34d399" stroke-width="4"/><rect x="20" y="66" width="120" height="46" rx="5" fill="#6aaeff"/><text x="80" y="95" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">1ª</text><rect x="164" y="66" width="120" height="46" rx="5" fill="#6aaeff"/><text x="224" y="95" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">2ª</text><rect x="332" y="66" width="48" height="46" rx="5" fill="#facc15"/><text x="356" y="95" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">3ª</text><path d="M140 89H164" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><text x="152" y="60" font-size="15" fill="#a9b7c6" text-anchor="middle">2 s</text><path d="M284 89H332" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><text x="308" y="60" font-size="15" fill="#a9b7c6" text-anchor="middle">4 s</text><path d="M380 32V130" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 4"/><path d="M20 136H392" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" begin="-0s" repeatCount="indefinite" path="M20 136H380"/></circle><text x="20" y="158" font-size="15" fill="#a9b7c6" text-anchor="middle">0 s</text><text x="140" y="158" font-size="15" fill="#a9b7c6" text-anchor="middle">10 s</text><text x="260" y="158" font-size="15" fill="#a9b7c6" text-anchor="middle">20 s</text><text x="380" y="158" font-size="15" fill="#a9b7c6" text-anchor="middle">30 s</text><text x="200" y="188" font-size="15" fill="#facc15" text-anchor="middle">a 3ª perde 6 dos 10 segundos</text><text x="200" y="212" font-size="15" fill="#fb8b8b" text-anchor="middle">a 4ª começaria aos 38 s: não existe</text></svg>
```

A quarta tentativa não existe nesse cenário, e a terceira tem menos da metade do tempo. Não é defeito do produto: o prazo total está fazendo o trabalho dele. É defeito de quem lê "3 repetições" e promete isso à área de negócio.

## O erro de multiplicar probabilidades
Outra previsão comum: "cada chamada falha 1% das vezes, então três tentativas falham uma em um milhão". A conta $\text{0,01}^3$ supõe que as falhas são independentes.

Imagine duas causas para o mesmo 1%. Na primeira, cada chamada falha por sorteio. Três tentativas levam a falha a 0,0001%. Na segunda, o serviço fica fora do ar 1% do tempo. As três tentativas caem na mesma janela, e a falha continua em 1%. O painel mostra o mesmo número nos dois casos. Tentativas curam o primeiro e, no segundo, triplicam a carga de quem está caído.

A documentação da Amazon usa a mesma distinção com outras palavras: repetir é um gesto egoísta do cliente, que gasta mais do servidor para aumentar a própria chance. Funciona quando as falhas são raras ou passageiras, e piora tudo quando a causa é sobrecarga [@aws2019]. Meça a dependência entre falhas antes de escolher o número: das chamadas que falharam, que fração das repetições imediatas também falhou? Se for perto de 1%, repita. Se for perto de 100%, o disjuntor é quem trabalha.

# rodar
## As 24 ordens, uma por uma
Quatro camadas podem ser empilhadas de 24 modos. Em vez de discutir, dá para testar todos. O programa abaixo usa um relógio de mentira, em que esperar é somar. Ele submete cada ordem a duas dependências: uma **travada**, que nunca responde a tempo, e uma **piscando**, que responde em 50 milissegundos e falha 30% das vezes. São 60 pedidos em cada caso, um por segundo. Diferente do exemplo curto, aqui a tentativa que não cabe começa e é cortada, e o disjuntor deixa passar um teste a cada 5 segundos.

```python rodar
from itertools import permutations
from random import Random


class Cortado(Exception):
    pass


class Mundo:
    def __init__(self, dependencia):
        self.agora, self.limites, self.chamadas = 0, [], 0
        self.dependencia, self.sorteio = dependencia, Random(14)

    def passar(self, tempo):
        fim = self.agora + tempo
        corte = min(self.limites, default=fim)
        self.agora = min(fim, corte)
        if corte < fim:
            raise Cortado(corte)

    def chamar(self):
        self.chamadas += 1
        demora, resultado = self.dependencia(self.sorteio)
        self.passar(demora)
        return resultado


def prazo(mundo, dentro, tempo):
    def camada():
        limite = mundo.agora + tempo
        mundo.limites.append(limite)
        try:
            return dentro()
        except Cortado as corte:
            if corte.args[0] != limite:
                raise
            return "falha"
        finally:
            mundo.limites.remove(limite)

    return camada


def tentativas(mundo, dentro):
    def camada():
        for n in range(3):
            if n:
                mundo.passar(100)
            resultado = dentro()
            if resultado != "falha":
                break
        return resultado

    return camada


def disjuntor(mundo, dentro):
    estado = {"seguidas": 0, "abre_ate": -1}

    def camada():
        if mundo.agora < estado["abre_ate"]:
            return "recusa"
        try:
            resultado = dentro()
        except Cortado:
            resultado = None
            raise
        finally:
            if resultado == "ok":
                estado["seguidas"] = 0
            else:
                estado["seguidas"] += 1
                if estado["seguidas"] >= 4:
                    estado["abre_ate"] = mundo.agora + 5000
        return resultado

    return camada


CAMADAS = {
    "total": lambda m, d: prazo(m, d, 1000),
    "tentativas": tentativas,
    "disjuntor": disjuntor,
    "chamada": lambda m, d: prazo(m, d, 300),
}


def medir(ordem, dependencia):
    mundo = Mundo(dependencia)
    pilha = mundo.chamar
    for nome in reversed(ordem):
        pilha = CAMADAS[nome](mundo, pilha)
    boas = espera = 0
    for pedido in range(60):
        mundo.agora = inicio = max(mundo.agora, pedido * 1000)
        boas += pilha() == "ok"
        espera = max(espera, mundo.agora - inicio)
    return mundo.chamadas, boas, espera


def travada(sorteio):
    return 30_000, "ok"


def piscando(sorteio):
    return 50, "falha" if sorteio.random() < 0.3 else "ok"


def comparar():
    grupos = {}
    for ordem in permutations(CAMADAS):
        grupos.setdefault((medir(ordem, travada), medir(ordem, piscando)), []).append(ordem)
    print(len(grupos), "comportamentos em 24 ordens")
    for (fora, pisca), ordens in sorted(
        grupos.items(), key=lambda g: (g[0][0][2], -g[0][1][1], g[0])
    ):
        print(
            f"travada: {fora[0]:>3} chamadas, espera {fora[2]:>5} | piscando: {pisca[1]:>2} boas de 60 | {len(ordens)} ordens"
        )
        print("   ", " > ".join(ordens[0]))


comparar()
```

Vinte e quatro ordens dão cinco comportamentos. O que separa um do outro são três perguntas de "quem está fora de quem":

1. **O prazo por chamada está dentro das tentativas?** Se não está, vira um prazo de 300 milissegundos para o conjunto todo. A espera cai, e os pedidos bons também, de 59 para 54 em 60: não sobra tempo para repetir. São 12 ordens, metade do total.
2. **O prazo total está fora das tentativas?** Se não está, a pessoa espera 1.100 e não 1.000. A diferença é pequena com estes números e cresce com mais tentativas.
3. **O disjuntor está dentro das tentativas?** Se não está, a dependência travada recebe 39 chamadas em vez de 13, o triplo.

Só duas ordens respondem "sim" às três. Uma delas é a da aula. A outra troca de lugar o disjuntor e o prazo por chamada, com o mesmo resultado neste ensaio. Adiante há um motivo para preferir o prazo por dentro.

O ensaio tem limites claros. Não há pedidos simultâneos, a dependência não piora com a carga, e o sorteio é um só. Ele serve para comparar ordens, e não para prever o seu sistema.

## Quem limita o quê: duas contas de espera
::: teorema Espera máxima
Seja uma operação que pode travar, com $n$ tentativas, prazo por chamada $T$ dentro delas e pausas que somam $B$. Sem prazo total, a espera chega a $nT + B$. Com prazo total $D$ por fora das tentativas, a espera é no máximo $D$. Com o mesmo $D$ por dentro das tentativas e por fora da chamada, a espera pode chegar a $n \min(D, T) + B$.
:::

::: demonstracao
Contra uma dependência travada, cada tentativa dura exatamente o menor prazo que a cobre. Com só $T$ por dentro, são $n$ parcelas de $T$ e mais as pausas. Um prazo por fora corta a soma em $D$, seja qual for a parcela em curso. Um prazo por dentro recomeça a cada tentativa: corta cada parcela em $\min(D, T)$, não vê as pausas e não vê as outras parcelas.
:::

O teorema explica por que os dois prazos não são redundantes. O de fora é uma promessa a quem espera. O de dentro libera a chamada presa e dá matéria às outras camadas: sem ele, a nova tentativa não tem o que repetir e o disjuntor não tem o que contar.

## Quando cortar e repetir ajuda de verdade
O prazo por chamada também é uma aposta: a próxima tentativa será mais rápida do que o resto desta. Quando a aposta vale a pena?

::: teorema Cortar não ajuda quando não há memória
Se o tempo de resposta segue a distribuição exponencial de média $m$ e as tentativas são independentes, cortar em $T$ e recomeçar tem a mesma média $m$, para qualquer $T$.
:::

::: demonstracao
Seja $\lambda = 1/m$ e $q = 1 - e^{-\lambda T}$ a chance de responder antes de $T$. Cada tentativa consome em média $E[\min(X, T)] = q/\lambda$, e o número médio de tentativas é $1/q$. O tempo médio total é o produto, $1/\lambda = m$.
:::

Agora troque a distribuição. Digamos que 95% das respostas levam 50 milissegundos e 5% ficam presas por 5 segundos, com números inventados. A média sem corte é 297,5. Cortando em 100, cada tentativa consome em média $\text{0,95} \times 50 + \text{0,05} \times 100 = \text{52,5}$, e são precisas $1/\text{0,95}$ delas: 55,3 milissegundos. O corte rende porque quem já demorou tende a demorar muito mais.

Van Moorsel e Wolter estudam esse problema de modo geral, justamente para tarefas em que o tempo que falta nem sempre diminui com o tempo já gasto, e derivam métodos para achar o melhor momento de recomeçar, supondo tentativas independentes [@moorsel2006]. A suposição é o ponto fraco no nosso caso. Se a lentidão vem de fila, a tentativa nova entra no fim da mesma fila.

Na prática, a Amazon parte da latência medida do serviço chamado: escolhe uma taxa aceitável de cortes injustos, como 0,1%, e usa o percentil correspondente, no caso o 99,9. O texto avisa onde isso falha: clientes longe na internet, e serviços em que o percentil alto fica quase colado na mediana e qualquer piora pequena vira uma onda de cortes [@aws2019].

## Quanto a carga cresce
Com probabilidade $p$ de falha por chamada, independente, e até $n$ tentativas, o número médio de chamadas por pedido é

$$ A = 1 + p + p^2 + \dots + p^{n-1} = \frac{1 - p^n}{1 - p} $$

Com $p$ pequeno, $A$ mal passa de 1. Quando tudo falha, $A = n$. A amplificação aparece **no pior momento**, e some no painel dos dias bons.

Em camadas, os fatores se multiplicam. O livro de confiabilidade do Google faz a conta de três camadas com quatro tentativas, 64 chamadas por ação de uma pessoa [@srecascata2016]; a Amazon faz a de cinco camadas com três, 243 [@aws2019]. A aula de cascata mostra o que isso causa. Aqui interessa o remédio que se compõe bem.

::: teorema Orçamento de repetição
Se cada camada garante que suas repetições não passam de uma fração $r$ dos pedidos que recebe, a amplificação em $k$ camadas é no máximo $(1 + r)^k$, por pior que seja a falha.
:::

::: demonstracao
Uma camada que recebe $x$ pedidos emite no máximo $x + rx = (1 + r)x$ chamadas. A seguinte recebe isso como entrada. Por indução, depois de $k$ camadas são no máximo $(1 + r)^k x$.
:::

Com $r = 10\%$, três camadas dão no máximo 1,33, contra 27 com três tentativas fixas em cada uma. O Google usa os dois limites juntos: até três tentativas por pedido, e repetições abaixo de 10% por cliente. O primeiro protege contra o pedido teimoso; o segundo, contra a falha geral, e reduz o crescimento de quase 3 vezes para 1,1 [@srecarga2016].

# linhas
## O disjuntor por fora enxerga outra dependência
A linha 6 pergunta ao disjuntor dentro do laço. Vale calcular o que mudaria se ela subisse para fora, com um disjuntor que abre por **taxa** de falha, como os de biblioteca.

::: teorema Limiar aparente
Suponha falhas independentes com probabilidade $p$ por chamada e até $n$ tentativas. Um disjuntor dentro das tentativas observa a taxa $p$. Um disjuntor fora observa $p^n$. Com limiar $\theta$, o de dentro tende a abrir quando $p \ge \theta$, e o de fora só quando $p \ge \theta^{1/n}$.
:::

::: demonstracao
Por dentro, cada chamada é uma observação, e a taxa é $p$. Por fora, a observação é o resultado do pedido, que falha só se as $n$ tentativas falharem, com probabilidade $p^n$. A condição $p^n \ge \theta$ equivale a $p \ge \theta^{1/n}$.
:::

```python rodar
def dentro(p, tentativas):
    return p


def fora(p, tentativas):
    return p**tentativas


print("falha por chamada  visto dentro  visto fora")
for p in (0.05, 0.2, 0.5, 0.8, 0.95):
    print(f"{p:>17.0%}  {dentro(p, 3):>12.1%}  {fora(p, 3):>10.1%}")
for limiar in (0.1, 0.5):
    print(f"limiar {limiar:.0%}: dentro abre em {limiar:.0%}, fora abre em {limiar ** (1 / 3):.1%}")
```

```svg alt="Gráfico da taxa de falha vista pelo disjuntor: por dentro é uma reta; por fora é uma curva que fica perto de zero até a metade. A linha de 50% cruza a reta em 50% e a curva em 79%" legenda="Eixo de baixo: falha real por chamada. Eixo de lado: falha que o disjuntor vê. O limiar de 50% é o mesmo; o ponto em que ele é atingido muda de 50% para 79%."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M60 20V215H380" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><path d="M60 120.0H375" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><path d="M60 215L370 25" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M60 215.0 L70 215.0 L81 214.9 L91 214.8 L101 214.5 L112 214.1 L122 213.5 L132 212.6 L143 211.4 L153 209.9 L163 208.0 L174 205.6 L184 202.8 L194 199.5 L205 195.7 L215 191.2 L225 186.2 L236 180.4 L246 174.0 L256 166.7 L267 158.7 L277 149.8 L287 140.1 L298 129.4 L308 117.7 L318 105.0 L329 91.3 L339 76.5 L349 60.5 L360 43.4 L370 25.0" fill="none" stroke="#f472b6" stroke-width="3"/><path d="M215.0 120.0V215" fill="none" stroke="#6aaeff" stroke-width="1.5" stroke-dasharray="4 4"/><path d="M306 120.0V215" fill="none" stroke="#f472b6" stroke-width="1.5" stroke-dasharray="4 4"/><circle cx="215.0" cy="120.0" r="6" fill="#6aaeff"/><circle cx="306" cy="120.0" r="6" fill="#f472b6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" begin="-0s" repeatCount="indefinite" path="M60 215.0 L70 215.0 L81 214.9 L91 214.8 L101 214.5 L112 214.1 L122 213.5 L132 212.6 L143 211.4 L153 209.9 L163 208.0 L174 205.6 L184 202.8 L194 199.5 L205 195.7 L215 191.2 L225 186.2 L236 180.4 L246 174.0 L256 166.7 L267 158.7 L277 149.8 L287 140.1 L298 129.4 L308 117.7 L318 105.0 L329 91.3 L339 76.5 L349 60.5 L360 43.4 L370 25.0"/></circle><text x="66" y="112" font-size="15" fill="#facc15" text-anchor="start">limiar 50%</text><text x="238" y="62" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">por dentro</text><text x="346" y="190" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">por fora</text><text x="215" y="235" font-size="15" fill="#6aaeff" text-anchor="middle">50%</text><text x="306.047" y="235" font-size="15" fill="#f472b6" text-anchor="middle">79%</text><text x="60" y="235" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="370" y="235" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="215" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">falha real por chamada</text><text x="66" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">falha vista</text></svg>
```

Com 20% de falhas, o disjuntor de fora vê menos de 1% e fica tranquilo. É verdade que as pessoas também estão tranquilas: as tentativas escondem o problema delas. Mas a dependência está recebendo 24% a mais de chamadas, e ninguém percebe.

## O debate sobre a ordem dos dois
::: debate Disjuntor dentro ou fora das tentativas
**Dentro.** A Microsoft descreve a combinação como a nova tentativa que chama *através* do disjuntor, com uma condição: a repetição precisa entender a recusa do circuito e parar [@azure2026]. O padrão do .NET e o do Resilience4j seguem essa ordem [@net2026; @resilience4j2026].

**Fora.** Gabriel Leite, em trabalho de conclusão de curso na Universidade Federal de Uberlândia, em 2026, escolhe o contrário e explica: se o disjuntor contasse cada tentativa, abriria cedo demais diante de instabilidades que uma repetição resolveria [@leite2026, p. 33]. Só a falha que sobrevive a todas as tentativas deve contar.

**Onde cada um tem razão.** O argumento de Leite é o teorema acima lido como virtude. Se as falhas são passageiras e independentes, o disjuntor de fora ignora o que as tentativas resolvem. Se a dependência está em sobrecarga, essa mesma paciência entrega o triplo de chamadas a quem precisa de descanso. A pergunta que decide é: *o disjuntor existe para proteger quem?* Para proteger a dependência, dentro. Para informar quem espera, fora.
:::

Há um efeito colateral da posição externa que o próprio trabalho registra: o tempo medido pelo disjuntor passa a incluir as pausas entre tentativas. Com um critério de lentidão de 2 segundos, pausas crescentes poderiam sozinhas abrir o circuito, e por isso o autor usou pausa fixa [@leite2026, p. 36]. Quem põe o disjuntor por fora precisa recalcular o limiar de falhas **e** o de lentidão.

## Por que o prazo da chamada é a camada mais interna
O ensaio das 24 ordens deu o mesmo resultado com o prazo por chamada logo dentro ou logo fora do disjuntor. Em produção, prefira-o dentro, por dois motivos.

O primeiro é o que o disjuntor registra. Com o prazo dentro, uma chamada lenta chega a ele como uma falha comum, já classificada. Com o prazo fora, a chamada é interrompida de fora para dentro, e o disjuntor recebe um cancelamento. O programa da aula conta cancelamento como falha porque foi escrito assim. Uma biblioteca pode não contar, porque cancelamento também acontece quando a pessoa desiste, e desistência não é defeito da dependência. Verifique na sua.

O segundo é o caso sem prazo nenhum. Um serviço que responde certo depois de 3 segundos não falha: só demora. No experimento de Leite, a configuração com apenas novas tentativas teve o mesmo desempenho do sistema sem proteção, porque nenhuma chamada deu erro e a repetição nunca foi acionada [@leite2026, p. 43]. **Tentativa e disjuntor são cegos para lentidão até que alguém a transforme em falha.** O Resilience4j oferece uma alternativa, contar chamadas lentas acima de um tempo; ainda assim, é um limite de tempo.

Marco Silva, no mestrado na Universidade do Minho, levantou os padrões citados em 14 fontes sobre resiliência em microsserviços. O disjuntor aparece em todas; o prazo, em metade [@silva2021, tabela 1]. É uma contagem pequena, sobre o que se escreve e não sobre o que se usa. Mesmo assim, sugere que a peça da qual as outras dependem é a menos lembrada.

## O limite de simultâneas: quem paga pela pausa
As duas ordens de fábrica divergem no limite de chamadas ao mesmo tempo. O .NET o põe por fora de tudo; o Resilience4j, colado na chamada. A lei de Little diz quanto cada escolha custa: vagas ocupadas são a taxa de chegada vezes o tempo com a vaga na mão. Por fora, o tempo inclui as pausas; por dentro, só as chamadas.

```python rodar
CHEGADAS, TENTATIVAS, CHAMADA, PAUSA = 50, 3, 0.3, 0.1
por_fora = CHEGADAS * (TENTATIVAS * CHAMADA + (TENTATIVAS - 1) * PAUSA)
por_dentro = CHEGADAS * TENTATIVAS * CHAMADA
print("vagas ocupadas, limite por fora:", round(por_fora))
print("vagas ocupadas, limite por dentro:", round(por_dentro))
print("em dia normal, chamada de 50 ms:", round(CHEGADAS * 0.05, 1))
```

Com a dependência travada, a diferença é de 45 para 55 vagas, e cresce com pausas longas. O número que assusta é o terceiro: em um dia normal, 2 ou 3 vagas dariam conta. O limite que nunca é atingido em tempos bons precisa ser dimensionado para o dia ruim, com o tempo do dia ruim.

A escolha segue a pergunta de sempre. Por fora, o limite protege **você**: nem as pausas podem prender seus recursos além do combinado. Por dentro, protege a **dependência**: ela nunca vê mais do que tantas chamadas juntas, venham de primeiras tentativas ou de repetições. Quem tem medo dos dois lados pode usar os dois, com números diferentes.

## O que acontece com a pilha quando você tem muitas cópias
O disjuntor vive na memória de cada processo. O padrão do .NET abre com 10% de falhas em uma janela de 30 segundos, desde que haja ao menos 100 chamadas nela [@net2026]. Suponha um serviço com 20 cópias e 40 pedidos por segundo no total. Cada cópia faz 2 por segundo, 60 na janela. O mínimo nunca é atingido, e **o disjuntor não abre jamais**, mesmo com a dependência morta. A conta para o seu caso: a taxa por cópia precisa passar de $100/30 \approx \text{3,3}$ por segundo.

Marc Brooker, engenheiro da AWS, comparou em simulação o disjuntor e o balde de fichas, variando o número de clientes para a mesma carga. Com muitos clientes pequenos, cada um conhece mal a taxa real de falha. O disjuntor dele passou a desarmar cedo demais, e o balde, que começa cheio, demorou a esvaziar e se aproximou de repetir sempre [@brooker2022]. O programa refaz a comparação com regras próprias: até 4 chamadas por pedido; o balde tem 10 fichas, gasta 1 por repetição e recupera 0,1 por sucesso; o disjuntor só impede as **repetições**, quando 10% das últimas 50 chamadas falharam, com ao menos 10 observadas.

```python rodar
from random import Random


def cliente(politica, falha, pedidos, sorteio):
    fichas, janela, chamadas, boas = 10.0, [], 0, 0
    for _ in range(pedidos):
        for tentativa in range(4):
            if tentativa and politica == "ficha":
                if fichas < 1:
                    break
                fichas -= 1
            if tentativa and politica == "disjuntor":
                if len(janela) >= 10 and sum(janela) / len(janela) >= 0.1:
                    break
            chamadas += 1
            ruim = sorteio.random() < falha
            janela = (janela + [ruim])[-50:]
            if not ruim:
                boas += 1
                fichas = min(10.0, fichas + 0.1)
                break
            if politica == "nenhuma":
                break
    return chamadas, boas


def comparar(total=20_000):
    print("clientes  falha  política   chamadas por pedido  sucesso")
    for clientes in (10, 1000):
        for falha in (0.05, 0.5, 1.0):
            for politica in ("nenhuma", "sempre", "ficha", "disjuntor"):
                sorteio = Random(14)
                partes = [
                    cliente(politica, falha, total // clientes, sorteio) for _ in range(clientes)
                ]
                chamadas, boas = map(sum, zip(*partes))
                print(
                    f"{clientes:>8}  {falha:>5.0%}  {politica:<9}  {chamadas / total:>19.2f}  {boas / total:>7.1%}"
                )


comparar()
```

O balde repete o resultado de Brooker: com mil clientes, a carga extra na falha total sobe de quase nada para 50%, porque são mil baldes cheios. O disjuntor aqui errou para o outro lado: também repetiu demais, porque cada cliente precisa juntar 10 observações antes de decidir, e em uma vida de 20 pedidos esse aprendizado pesa. A lição comum é que **o mesmo número configurado significa coisas diferentes conforme quantas cópias o usam**. Funções sob demanda e contêineres de vida curta são o caso extremo.

## A recusa também é uma resposta, e o protocolo tem regras
Três detalhes ligam as camadas, e cada um falta com frequência.

**A repetição precisa distinguir recusa de falha.** Se o circuito aberto for tratado como falha comum, cada pedido gasta as pausas inteiras para receber três recusas imediatas. Na aula, isso daria 200 milissegundos de espera inútil por pessoa.

**O servidor pode mandar parar.** No gRPC, a resposta pode trazer uma ordem de esperar um tempo exato ou de não repetir, e o cliente mantém um contador por servidor: cada falha tira 1, cada sucesso devolve uma fração, e abaixo da metade as repetições param [@grpc2026]. É um orçamento e um disjuntor de repetições na mesma peça. No HTTP, o papel é do cabeçalho `Retry-After` [@fielding2022, seção 10.2.3].

**Quem está no meio tem menos direitos.** A norma do HTTP proíbe que um intermediário repita sozinho um pedido não idempotente, desaconselha que o cliente o faça sem ter como saber se é seguro e desaconselha repetir automaticamente uma repetição automática que falhou [@fielding2022, seção 9.2.2]. A malha de serviço é um intermediário. O manipulador do .NET repete todos os métodos, inclusive `POST`, até que você desligue isso [@net2026]. Na consulta à agência de crédito, não há problema. Copiada para o débito, a mesma configuração cobra duas vezes.

## Passe adiante o que sobrou do prazo
O prazo total só cumpre a promessa se chegar às camadas de baixo. O livro do Google recomenda um horário final único, definido no topo e propagado: se o primeiro serviço tem 30 segundos e gasta 7, o segundo recebe 23 [@srecascata2016]. Sem isso, um serviço no fundo continua trabalhando para alguém que já desistiu.

Repare no que muda na pilha. O prazo por chamada deixa de ser um número fixo e vira o menor entre dois: o valor calibrado e o tempo que resta. Com 300 calibrados e 120 restantes, há duas escolhas honestas. Tentar com 120, sabendo que a chance é menor, ou não tentar e responder já com a alternativa. A aula faz a segunda, na condição do laço. O que não se deve fazer é tentar com 300.

## Onde entra a resposta alternativa
A alternativa, um valor antigo com a data ou uma recusa clara, também é uma camada: transforma falha em sucesso. Essa transformação é perigosa para quem está do lado de fora dela, porque **apaga a informação de que houve falha**.

Suponha a alternativa dentro do disjuntor. A dependência cai, a alternativa responde "ok" e o disjuntor vê 100% de sucesso. Ele nunca abre, e cada pedido continua gastando o prazo inteiro antes de mostrar o valor antigo. Se a alternativa estiver dentro das tentativas, a primeira falha já vira sucesso, e não há segunda chance. Nos dois casos, tudo parece saudável no painel.

```svg alt="Duas pilhas. À esquerda, a alternativa cobre o disjuntor, que vê a falha e abre. À direita, o disjuntor cobre a alternativa, vê sucesso e não abre" legenda="As mesmas duas camadas em ordens trocadas. À direita, a alternativa transforma a falha em sucesso antes que o disjuntor possa contar."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><text x="102" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Alternativa por fora</text><rect x="10" y="38" width="184" height="150" rx="10" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="102" y="60" font-size="15" fill="#e6edf3" text-anchor="middle">alternativa</text><rect x="26" y="72" width="152" height="104" rx="10" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="102" y="94" font-size="15" fill="#e6edf3" text-anchor="middle">disjuntor</text><rect x="44" y="108" width="116" height="54" rx="8" fill="#3a2020" stroke="#fb8b8b" stroke-width="2"/><text x="102" y="140" font-size="15" fill="#e6edf3" text-anchor="middle">chamada falha</text><text x="102" y="212" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">vê a falha e abre</text><text x="298" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Alternativa por dentro</text><rect x="206" y="38" width="184" height="150" rx="10" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="298" y="60" font-size="15" fill="#e6edf3" text-anchor="middle">disjuntor</text><rect x="222" y="72" width="152" height="104" rx="10" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="298" y="94" font-size="15" fill="#e6edf3" text-anchor="middle">alternativa</text><rect x="240" y="108" width="116" height="54" rx="8" fill="#3a2020" stroke="#fb8b8b" stroke-width="2"/><text x="298" y="140" font-size="15" fill="#e6edf3" text-anchor="middle">chamada falha</text><text x="298" y="212" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">vê "ok" e não abre</text></svg>
```

A regra sai direto da definição de camada: quem precisa enxergar a falha fica **por dentro** de quem a esconde. A alternativa vai por fora de tudo. E ela não pode depender do que caiu. Uma alternativa que consulta o mesmo banco por outro caminho é uma quarta tentativa disfarçada.

Resta um caso, o da recusa pelo limite de simultâneas. Com a alternativa por fora, quem foi recusado também a recebe. Decida se é isso que você quer: para uma oferta, sim; para uma aprovação de crédito, talvez seja melhor dizer que o serviço está ocupado.

## O que cada camada deve contar em voz alta
Uma pilha silenciosa não pode ser ajustada. Cada camada precisa de um contador próprio, porque só ela sabe por que interveio:

| Camada | Conte | Sinal de número errado |
|---|---|---|
| Limite de simultâneas | recusas e ocupação máxima | recusa em dia normal: pequeno demais |
| Prazo total | pedidos cortados, e em qual tentativa | corte sempre na mesma tentativa: ela não cabe |
| Tentativas | repetições por pedido, e sucessos **na** repetição | muitas repetições e poucos sucessos: só carga extra |
| Disjuntor | aberturas, e resultado do primeiro teste | abre e fecha sem parar: tempo aberto curto demais |
| Prazo por chamada | cortes, e quantas teriam terminado logo depois | muitas quase prontas: prazo apertado |

O terceiro contador decide a discussão mais comum. Se em uma semana as repetições salvaram poucos pedidos e cresceram dez vezes durante um incidente, elas são custo. Sem esse número, a conversa sobre "quantas tentativas" é de gosto. A pergunta do último contador exige deixar algumas chamadas seguirem depois do corte, em uma amostra pequena, só para medir.

# quebre
## Vazão alta com quase nenhum resultado
O erro mais caro desta área não está na pilha. Está no gráfico que a avalia. Volte ao experimento de Leite, no cenário mais duro: 300 usuários simultâneos contra um serviço que demora 3 segundos. Os números são da tabela 6 do trabalho [@leite2026, p. 43]; a última linha é conta desta aula, com a taxa arredondada que ele publica.

| Medida | Sem proteção | Só tentativas | Só disjuntor | Os dois |
|---|---|---|---|---|
| Pedidos por segundo | 38,80 | 38,82 | 1.707,07 | 1.820,10 |
| 95% terminam em até | 4,42 s | 4,43 s | 224 ms | 242 ms |
| Pedidos no total | 4.765 | 4.769 | 205.176 | 219.075 |
| Taxa de sucesso | 100% | 100% | 0,01% | 0,01% |
| Pedidos atendidos, aproximados | 4.765 | 4.769 | 21 | 22 |

```svg alt="Duas barras em escala logarítmica para cada configuração: sem proteção, 4.765 pedidos e 4.765 atendidos; com os dois padrões, 219.075 pedidos e cerca de 22 atendidos" legenda="Barra clara: pedidos processados. Barra verde: pedidos atendidos. A escala é em potências de dez. A proteção multiplicou os pedidos e quase zerou os atendidos."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><text x="20" y="32" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Sem proteção</text><rect x="20" y="40" width="184" height="26" rx="4" fill="#94a3b8"/><text x="211.903" y="58" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">4.765</text><rect x="20" y="70" width="184" height="26" rx="4" fill="#34d399"/><text x="211.903" y="88" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">4.765</text><text x="20" y="132" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Tentativas e disjuntor</text><rect x="20" y="140" width="267" height="26" rx="4" fill="#94a3b8"/><text x="295.03" y="158" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">219.075</text><rect x="20" y="170" width="67" height="26" rx="4" fill="#34d399"/><text x="95.1211" y="188" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">~22</text><rect x="20" y="216" width="14" height="14" fill="#94a3b8"/><text x="40" y="228" font-size="15" fill="#a9b7c6" text-anchor="start">processados</text><rect x="160" y="216" width="14" height="14" fill="#34d399"/><text x="180" y="228" font-size="15" fill="#a9b7c6" text-anchor="start">atendidos</text></svg>
```

Lido pela vazão e pela latência, o resultado é uma vitória de quase 50 vezes. Lido pelos pedidos **atendidos**, a pilha trocou respostas lentas e certas por recusas instantâneas. As duas leituras são verdadeiras, e o autor informa a taxa de sucesso com transparência. O que não se pode é citar só a primeira.

Quando a troca vale a pena? Quando as linhas de execução liberadas servem a **outros** pedidos, que não dependem do serviço lento, ou quando há uma alternativa útil para mostrar. O experimento tinha um só caminho e media só ele, então esse ganho não aparece nos dados. Também não havia prazo por chamada, e o critério de lentidão do disjuntor era de 2 segundos para um serviço que respondia certo em 3. Quem aceita esperar 4 segundos estava melhor sem a pilha.

A regra que fica: ao avaliar proteção, informe sempre três números juntos. Quantos foram **atendidos**, quantos receberam a **alternativa**, quantos foram **recusados**. Vazão e latência sem essa divisão medem a velocidade com que o sistema diz não.

## A camada que ninguém lembrou
A decisão da aula diz que só uma camada repete. O difícil é saber que isso é verdade. A repetição pode estar no código, na biblioteca do fornecedor, no cliente HTTP, no intermediário da malha, no balanceador e no dedo da pessoa que aperta "atualizar". A Amazon informa que o freio de repetições está embutido no kit dela desde 2016 [@aws2019], o que é bom, e significa que há repetição embutida também.

Um inventário confiável não vem da leitura de configuração. Vem de um ensaio: faça a dependência falhar de propósito, envie **um** pedido e conte as chamadas que chegam. Se chegarem 9, há duas camadas de três. O número é a verdade, e a documentação é a hipótese.

## O que a pesquisa mediu, e o que ela não consegue dizer
Há menos evidência do que a popularidade do assunto sugere, e parte dela se contradiz.

::: debate Qual padrão ajuda mais
**Mendonça e colegas**, da Universidade de Fortaleza e parceiros, modelaram tentativa e disjuntor como processos aleatórios em um verificador de modelos. Bem configurados, os dois reduziram o tempo com recursos presos de forma parecida, e o pior ajuste do disjuntor, com tempo aberto longo, foi o que mais atrasou o trabalho [@mendonca2020, seção IV.C].

**Costa e colegas**, do mesmo grupo, foram ao laboratório com Polly e Resilience4j. O resumo relata que a nova tentativa **pode ser mais efetiva** que o disjuntor para reduzir a disputa por recursos, com impacto de leve a moderado no tempo [@costa2022].

**Saleh Sedghpour e colegas** mediram limites de fila e novas tentativas em uma malha, com uma aplicação de várias camadas. Limitar na primeira camada poupou trabalho às seguintes. Acrescentar tentativas aumentou o tempo de resposta, e variar o intervalo entre elas mudou pouco [@saleh2022, seções 4.1 e 4.2].
:::

Os três não testaram a mesma coisa. Mendonça e colegas comparam os padrões **separados**, com um cliente e um servidor, e escrevem que o modelo ignora falhas de rede e não foi validado em experimento. Saleh Sedghpour e colegas testam combinados, mas o que chamam de disjuntor é um limite de fila, e a dependência estava no máximo da capacidade, e não quebrada. A conclusão sobre o intervalo entre tentativas não deve ser levada a uma queda total, em que o intervalo decide quantos clientes voltam juntos.

Uma revisão sistemática de 2025 selecionou 26 estudos entre 412 e resume que o contexto, e não o mecanismo, determina o ganho [@mohammad2025, seção 4]. O mesmo artigo traz uma simulação própria em que tentativas limitadas com disjuntor deram o melhor resultado, com 3% de erro contra 17% sem sorteio de pausa. São 60 segundos de carga, sem informar repetições nem a ordem da pilha. Vale como ilustração, e não como prova.

A tese de Carlos Aderaldo, na mesma universidade de Fortaleza, enfrenta a raiz do problema. Os parâmetros interagem, e o número de configurações cresce de forma exponencial. O resumo descreve ferramentas para gerar e executar grandes conjuntos de cenários, e relata trocas não triviais entre desempenho e confiabilidade [@aderaldo2025]. Para quem projeta, a tradução é: não existe tabela pronta de valores para copiar.

## A repetição é onde moram os defeitos
Stoica e colegas estudaram 70 defeitos de repetição em sistemas abertos como Kafka, HBase e Elasticsearch. As causas se dividem quase por igual: repetir ou não (36%), quando e quantas vezes (33%) e como repetir sem corromper o estado (31%) [@stoica2024, seção 1]. Dois casos conversam com esta aula:

- um limite de tentativas configurado com valor negativo virou repetição infinita, porque o código só parava quando o contador fosse **igual** ao limite;
- um contador era somado em dois lugares, e o sistema desistia na metade das tentativas configuradas [@stoica2024, seção 2.3].

Os autores observam ainda que quase metade das repetições não é um laço. São filas e máquinas de estado, que nenhuma biblioteca de pilha embrulha. E avisam que os testes existentes quase nunca exercitam a repetição: o erro passageiro não acontece no teste [@stoica2024, seções 1 e 2.5]. A amostra é de projetos em Java com defeitos já corrigidos, e eles dizem que pode não representar outros sistemas.

## Quando a proteção sustenta a queda
Bronson e colegas descrevem falhas que continuam depois que a causa passou. No exemplo deles, um banco aguenta 300 consultas por segundo e recebe 280. Uma interrupção de 10 segundos faz as consultas perdidas voltarem com repetições, a demanda vai a 560, e o banco não sai mais do buraco, mesmo com a rede normal [@bronson2021, seção 2.1]. A repetição, posta ali para aumentar a confiabilidade, é o que mantém a falha.

Huang e colegas procuraram esse padrão em relatos públicos e analisaram 22 incidentes em 11 organizações. Em pelo menos 4 dos 15 maiores incidentes de uma década na AWS, esse foi o mecanismo [@huang2022, resumo]. Os próprios autores contam que classificar os relatos exigiu julgamento, porque muitos trazem pouco detalhe.

Para a pilha, a consequência é uma pergunta de projeto: *depois que a causa passa, a carga volta sozinha ao normal?* Tentativas sem orçamento respondem não. O disjuntor responde "depende": ele alivia, e a reabertura simultânea de muitos processos pode derrubar de novo. A aula de cascata trata do ciclo inteiro.

# agora
## Exercícios
::: exercicio Quantas cabem
O prazo total é de 2.000 milissegundos, a chamada tem 400 e a pausa fixa é de 200. A configuração pede 5 tentativas. Quantas acontecem contra um serviço travado? E contra um que falha em 20 milissegundos?
:::
::: solucao
Travado: $(2000 + 200)/(400 + 200) = \text{3,67}$, portanto 3. Falhando rápido, cada volta gasta 220 milissegundos. A quinta tentativa começa em $4 \times 220 = 880$ e cabe com folga: acontecem as 5. O mesmo número configurado vale 3 ou 5 conforme o tipo de falha. Escreva os dois na documentação do serviço.
:::

::: exercicio Traduzir o limiar
Dentro das tentativas, o time abria o disjuntor com 40% de falhas. A plataforma nova só permite pôr o disjuntor por fora, com 3 tentativas. Que limiar mantém o mesmo comportamento, se as falhas forem independentes? O que dá errado se não forem?
:::
::: solucao
Por fora, a taxa vista é $p^3$. Com $p = \text{0,4}$, isso é $\text{0,064}$: limiar de 6,4%. Se as falhas vierem juntas, como em uma queda, a taxa vista por fora se aproxima da própria $p$, e 6,4% abre muito antes do pretendido. O limiar traduzido só vale para o tipo de falha que justificava a tradução. Meça antes a chance de a repetição falhar quando a primeira chamada falhou, e use esse número no lugar da independência: se ela for $c$ em cada repetição, a taxa por fora é $p c^2$.
:::

::: exercicio Dimensionar o limite de simultâneas
Chegam 80 consultas por segundo. A resposta normal leva 60 milissegundos. O prazo por chamada é de 250, com 2 tentativas e pausa de 100. Quantas vagas ocupam o limite por fora e por dentro, no dia normal e com o serviço travado?
:::
::: solucao
No dia normal, $80 \times \text{0,06} = \text{4,8}$ vagas nas duas posições. Travado, por fora: $80 \times (2 \times \text{0,25} + \text{0,1}) = 48$. Por dentro: $80 \times \text{0,5} = 40$. São médias. A chegada varia, e um limite igual à média recusa parte dos pedidos mesmo em situação normal. E há uma escolha de negócio aqui: com limite 20, a dependência travada ocupa no máximo 20 vagas e o excesso recebe a alternativa na hora, o que pode ser exatamente o que você quer.
:::

::: exercicio Somar as camadas
O código tem orçamento de repetição de 10%. O kit do fornecedor faz até 3 tentativas. A malha faz até 2. Qual é a pior amplificação? Qual camada você desliga primeiro?
:::
::: solucao
O pior caso é $\text{1,1} \times 3 \times 2 = \text{6,6}$ chamadas por pedido. O orçamento do código protege só da repetição do próprio código. Desligue as duas de baixo e fique com a que tem orçamento e sabe se a operação pode ser repetida: volta a 1,1. Se a malha for a única que consegue repetir em *outra* cópia do serviço, a troca pode ser a inversa, com o orçamento configurado nela. O que não serve é manter as três.
:::

::: exercicio O limite do balde de fichas (nível de qualificação)
Há $M$ clientes. Cada um tem um balde que começa com $B$ fichas, gasta 1 por repetição, ganha $\rho$ por pedido bem-sucedido e nunca passa de $B$. Ao todo chegam $N$ pedidos. Prove um limite para a amplificação e compare com a simulação da parte anterior. O que ele diz sobre funções sob demanda?
:::
::: solucao
Em um cliente, cada repetição gasta uma ficha. As fichas disponíveis ao longo da vida são as $B$ iniciais mais $\rho$ por sucesso, e sucessos não passam dos pedidos $N_i$ daquele cliente. O teto do balde só descarta fichas. Então as repetições são no máximo $B + \rho N_i$. Somando os $M$ clientes, são no máximo $MB + \rho N$. As chamadas são os pedidos mais as repetições:

$$ A \le 1 + \rho + \frac{MB}{N} $$

Quando tudo falha não há sucesso, a parcela $\rho$ some, e a cota vira $1 + MB/N$. Na simulação, $B = 10$ e $N = 20.000$. Com 10 clientes, $1 + 100/20.000 = \text{1,005}$. Com 1.000, $1 + 10.000/20.000 = \text{1,5}$. São os valores medidos, 1,00 e 1,50: a cota é atingida.

O termo $MB/N$ é o inverso de quantos pedidos cada cliente faz, vezes $B$. Uma função que nasce, faz um pedido e morre tem $N/M = 1$, e a cota deixa de proteger. As saídas são começar com o balde quase vazio, que castiga a primeira falha passageira, ou guardar o balde fora do processo, que cria outra dependência.
:::

::: exercicio Testar a pilha por esgotamento
Escolher casos à mão deixa buracos. Há poucos resultados possíveis por chamada e poucas chamadas por pedido. Escreva um teste que percorra **todos** os roteiros de três chamadas, com quatro resultados cada, e verifique três regras: a espera nunca passa de 1.000; nada é repetido depois de uma falha definitiva; só se responde "ok" se a última chamada foi "ok".
:::
::: solucao
```python rodar
from itertools import product

DEMORA = {"ok": 50, "rápida": 20, "travada": 9_999, "definitiva": 30}


def consultar(roteiro, total=1000, chamada=300, pausa=100):
    agora, feitas = 0, []
    for resposta in roteiro:
        if agora + chamada > total:
            break
        feitas.append(resposta)
        agora += min(DEMORA[resposta], chamada)
        if resposta in ("ok", "definitiva"):
            return resposta, feitas, agora
        agora += pausa
    return "alternativa", feitas, min(agora, total)


def verificar():
    casos = pior = 0
    for roteiro in product(DEMORA, repeat=3):
        resposta, feitas, espera = consultar(roteiro)
        assert espera <= 1000
        assert "definitiva" not in feitas[:-1]
        assert resposta != "ok" or feitas[-1] == "ok"
        casos, pior = casos + 1, max(pior, espera)
    print(casos, "roteiros, pior espera", pior)
    print(consultar(("travada", "rápida", "ok")))
    print(consultar(("travada", "travada", "ok")))


verificar()
```
São 64 roteiros, todos verificados em um instante. As duas últimas linhas mostram a regra do prazo trabalhando: no segundo roteiro a terceira chamada daria certo, e ela não é feita porque não caberia. Repare que o teste não diz se isso é bom. Diz que é o que acontece, e a conversa com o negócio parte daí.

Meiklejohn e colegas levam a ideia a serviços inteiros: a ferramenta deles parte dos testes que já existem, injeta falhas em cada chamada entre serviços e corta combinações repetidas para o número não explodir [@meiklejohn2021]. Na tese, ele observa que não encontrou estudos que injetassem falhas para ver o que a aplicação faz com o disjuntor **aberto**, embora abrir seja provocar uma falha de propósito [@meiklejohn2024, capítulo 2]. Inclua esse estado no seu teste.
:::

## Um roteiro de pesquisa para um mês
**Pergunta.** No seu sistema, as falhas de uma dependência são independentes ou vêm juntas?

**Por que importa.** Dela dependem o número de tentativas, a posição do disjuntor e o limiar. É a suposição mais usada e menos conferida desta aula.

**Dado.** Registros de chamadas com repetição: identificador do pedido, número da tentativa, resultado, horário. Sem repetição ligada, use chamadas consecutivas da mesma cópia.

**Método.** Estime $p$, a chance de falha da primeira chamada, e $c$, a chance de a segunda falhar dado que a primeira falhou. Independência prevê $c \approx p$. Calcule os dois por hora e por tipo de erro.

**Análise.** Decida antes o que mudaria o projeto. Sugestão: com $c$ abaixo de 10%, mantenha as tentativas; acima de 50%, reduza a uma e confie no disjuntor. Os números são da aula, para começar a conversa.

**Ameaças.** Só há segunda chamada quando a primeira falhou e o prazo permitiu, o que exclui os piores momentos. Uma queda longa domina a média; por isso, calcule também sem os incidentes. E as repetições mudam a carga que você está medindo.

# lembrar
## O disjuntor é mesmo necessário?
::: debate Disjuntor contra balde de fichas
**A favor do disjuntor.** Ele para de chamar. Quando a dependência está caída, nem a primeira tentativa sai, e a pessoa recebe a alternativa sem esperar. A documentação da Microsoft o recomenda para falhas que demoram a passar, justamente em combinação com tentativas para as que passam logo [@azure2026].

**Contra.** O texto da Amazon diz que ele introduz um comportamento em dois modos, difícil de testar, e pode alongar bastante a recuperação. A preferência deles é limitar as **repetições** com um balde de fichas e deixar a primeira tentativa sempre passar [@aws2019].

**A diferença real.** O balde protege a dependência da amplificação, e a primeira chamada continua funcionando como sonda. O disjuntor protege também **quem chama**, que não fica preso esperando. Se a sua espera já é limitada por prazos curtos e por um limite de simultâneas, o disjuntor acrescenta pouco. Se cada chamada presa custa caro e há uma boa alternativa, ele acrescenta muito. A decisão da aula tem alternativa pronta, e por isso o mantém. Sem ela, a segunda opção da tabela, prazo e resposta alternativa, seria a primeira escolha.
:::

## Cinco camadas, uma palestra e uma frase que não se devia dizer
O debate anterior fala de técnica. Este começa quando alguém desconfia do motivo de quem propõe. A empresa, as pessoas e os números desta cena são fictícios.

Uma empresa de manutenção de elevadores consulta o catálogo de peças de um fornecedor 3 mil vezes por dia. A consulta falha 15 vezes. Em cada uma, há alguém parado em uma casa de máquinas. Jandir propõe a pilha completa, com malha de serviço, em todas as 14 dependências da empresa. O documento é bom. Na última página, ele conta que uma palestra dele sobre o assunto foi aceita em um congresso, em outubro.

Rosângela, que lidera a área técnica, diz na reunião: "isso resolve o problema do seu currículo, e não o nosso". Faz-se um silêncio. Ninguém discute mais o catálogo de peças.

### O que a frase estragou
Ela pode até ser verdadeira. E não ajuda, por três razões.

**Não dá para conferir.** Jandir só pode negar, e negar parece confirmar. **Não avalia a proposta.** Um projeto ruim de alguém desinteressado continua ruim, e o contrário também vale. **E serve para os dois lados.** Há três anos, Rosângela trouxe a fila de mensagens que só ela sabe operar. A promoção veio seis meses depois. Ninguém comentou, e todos na sala lembraram.

Jandir tem interesses, como todo mundo ali. Quer aprender algo que o mercado pede. E quem pede é a própria empresa: o anúncio de vaga aberto naquela semana exigia "experiência com malha de serviço", que ela não tem.

Fritzsch e colegas ouviram 591 pessoas da área e deram nome ao fenômeno. Entre quem se candidata, cerca de 82% acreditavam que usar tecnologia em alta as torna mais atraentes. Entre quem contrata, perto de 60% admitiram que a moda influencia as vagas [@fritzsch2021, p. 5]. O mesmo estudo contraria a pressa de Rosângela. Ao dizer o que pesa na escolha, as pessoas deram a maior nota aos requisitos do sistema, 3,54 de 4. A tecnologia em alta ficou em terceiro lugar entre quatro fatores, com 1,72. Cerca de 20% disseram já ter usado algo da moda sabendo que não servia [@fritzsch2021, p. 5]. São respostas de quem quis responder, perto de 90% da Alemanha, e os autores não falam em causa [@fritzsch2021, p. 8]. Um em cinco justifica **perguntar**. Não justifica afirmar.

### A pergunta que trouxe a reunião de volta
Fabíola, que atende os técnicos de campo, não entende de malha. Ela pergunta: "dessas 15 falhas, quantas cada camada resolve?".

Jandir tinha o dado e não o tinha mostrado. Doze das 15 são passageiras: a segunda chamada responde. As outras três vêm juntas, quando o fornecedor sai do ar.

| | O que resolve | O que passa a existir |
|---|---|---|
| Prazo, uma repetição e o catálogo de ontem com a data | as 12, e as três ganham uma resposta útil na maioria dos casos | três números para calibrar, em um lugar |
| A pilha completa em 14 dependências | as mesmas 15 | seis números por dependência, 84 ao todo, e uma malha que duas pessoas levam três meses para pôr no ar |

A pilha completa tem um argumento que a tabela esconde. Se uma das outras 13 dependências travar em um dia cheio, o limite de simultâneas segura a queda, e a versão pequena não. Jandir disse isso, e estava certo. Só que ninguém tinha medido nenhuma das 13.

### O que ficou combinado
A versão pequena entra no catálogo em duas semanas. Jandir ganha um mês para medir as 13 dependências, com uma regra escrita antes: a que mostrar falhas em sequência ou chamadas presas recebe disjuntor e limite. A malha fica recusada, com o gatilho anotado: cinco dependências nessa situação.

A escolha tem preço. Ele perde o projeto que queria. A palestra muda de título para "o que medimos antes de dizer não", e talvez renda menos convites. A empresa corre o risco de perdê-lo, e sabe disso. Rosângela falou com ele a sós no mesmo dia: "eu julguei o seu motivo em público, e devia ter perguntado pelos números. Vou dizer isso na próxima reunião". Disse. E pediu que a segunda pessoa a aprender a fila dela fosse ele.

::: exercicio Responda à proposta, e não ao motivo
Uma colega propõe trocar um sistema que funciona por outro que está na moda. Você desconfia do interesse dela. Escreva o comentário que deixaria no documento, em até seis frases.
:::
::: solucao
Uma versão: "O problema da página 1 é real: 15 consultas por dia falham. Faltou, para eu decidir, saber quantas delas cada peça resolve. Prefiro começar pela versão com prazo, repetição e catálogo de ontem, que você descreve na página 4. O que nós perderíamos com ela? Se a medida mostrar falhas em sequência em outras dependências, eu apoio o passo seguinte. E quero entender o que você gostaria de aprender neste projeto, porque talvez caiba de outro jeito."

**Correção, de 0 a 5.** Reconhece o problema que a proposta resolve (1). Pede um dado que mudaria a sua opinião (1). Oferece uma alternativa e pergunta o que ela perde (1). Diz em que condição apoiaria a proposta inteira (1). Trata a vontade de aprender como assunto legítimo e à parte, sem insinuar (1). Zero para quem escreve "currículo" no documento.
:::

**Um degrau acima.** Uma principal põe uma pergunta fixa no modelo de proposta: "quem aprende com isto, e quem vai cuidar disto daqui a dois anos?". Feita a todos, inclusive a ela, a pergunta deixa de acusar. Uma diretora lê o anúncio de vaga e a proposta lado a lado. Foi a empresa que disse ao mercado, e aos seus, que malha de serviço vale promoção. Ela também se pergunta quando alguém foi promovido ali por ter deixado de construir algo.

## O que ainda está em aberto
::: aberto Proteção contra falhas que ninguém previu
**De onde vem.** Bronson e colegas afirmam que as técnicas conhecidas nasceram depois de cada incidente, e que um modo sistemático de construir sistemas resistentes a falhas persistentes **desconhecidas** continua em aberto [@bronson2021, resumo].
**Como investigar.** Para uma pilha completa em simulação, procure automaticamente o menor choque que leva a um estado que não se recupera, variando ordem e parâmetros.
**Ameaça.** O simulador só encontra laços que alguém modelou.
:::

::: aberto Ajustar parâmetros que interferem uns nos outros
**De onde vem.** A tese de Saleh Sedghpour descreve um círculo vicioso, em que repetições abrem o limite e a recusa provoca mais repetições, e propõe controladores que ajustam os dois juntos, com ganhos medidos em aplicações de teste [@saleh2023, p. 8 e 41]. A tese de Aderaldo mostra o tamanho do espaço de configurações [@aderaldo2025].
**Como investigar.** Compare um controlador com uma configuração fixa **bem escolhida**, e não com os valores de fábrica, em cargas que o controlador não viu.
**Ameaça.** Um ajuste automático é mais um laço de realimentação, e pode oscilar com os outros.
:::

::: aberto Repetir conforme a importância do pedido
**De onde vem.** Lavi e colegas propõem, em 2026, dar limites de tentativa diferentes por classe de pedido, sem medir sobrecarga nem coordenar serviços. Provam propriedades para redes de serviços e deixam em aberto, no caso geral, se a solução das equações é única [@lavi2026, seção 1].
**Como investigar.** Aplique a ideia à consulta de crédito, com pagamento em uma classe e simulação de oferta em outra, e meça os atendidos por classe durante uma sobrecarga provocada.
**Ameaça.** Mais tentativas para a classe alta são mais carga. Se quase tudo for "importante", volta o problema de origem.
:::

## O que faria esta aula mudar de resposta
A ordem recomendada, limite, prazo total, tentativas, disjuntor, prazo por chamada, depende de condições que podem não valer no seu caso:

- **as falhas são quase todas passageiras e independentes, e a dependência tem folga**. O disjuntor por fora passa a ser defensável, com o limiar recalculado;
- **há milhares de clientes de vida curta**. Nenhum estado por processo aprende a tempo. Leve o limite para um intermediário ou para o próprio servidor;
- **a operação não pode ser repetida**. A camada de tentativas sai, e o que sobra é prazo, limite e consulta do estado, como na aula sobre a resposta que nunca chegou;
- **não existe alternativa que preste**. O disjuntor aberto vira um erro mais rápido. Pode ainda valer, para proteger a dependência, e deve ser apresentado assim.

Se for para levar uma frase, leve esta: antes de discutir números, escreva o que cada camada conta, por quanto tempo lembra e o que devolve. Metade das discussões sobre valores acaba aí.
