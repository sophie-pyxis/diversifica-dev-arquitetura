# ideia
## Uma cascata se espalha no espaço; uma falha metaestável persiste no tempo
O nome "falha em cascata" cobre dois fenômenos que costumam vir juntos e pedem remédios diferentes. No primeiro, a queda de uma parte joga carga nas outras, que caem em seguida. No segundo, o sistema fica preso em um estado ruim mesmo depois que a causa foi embora.

::: definicao Cascata e metaestabilidade
**Falha em cascata:** a falha de um componente aumenta a probabilidade de falha dos demais, por redistribuição de carga ou por dependência.

**Falha metaestável:** um gatilho temporário leva o sistema a um estado de pouco trabalho útil, e um **efeito sustentador** o mantém ali depois que o gatilho some [@bronson2021].
:::

| | O gatilho some e o sistema volta | O gatilho some e o sistema não volta |
|---|---|---|
| **Uma parte afetada** | Lentidão passageira | Um serviço preso em repetições |
| **Várias partes afetadas** | Queda em série, com volta natural | A pior combinação: espalhada e persistente |

A aula curta mostrou a multiplicação de chamadas, que é um motor comum aos dois. Aqui vamos perguntar algo mais exigente: **em que condições** a multiplicação prende o sistema, e em quais ela é só um susto.

## O laço pode aumentar a carga ou encolher a capacidade
Repetição é o caso mais comum, não o único. Huang e outros separam dois modos de amplificar: mais trabalho chegando ou menos capacidade para fazê-lo [@huang2022, p. 78]. Os exemplos são de Bronson e outros e de Huang e outros.

| Laço | O que ele muda | Por que se sustenta |
|---|---|---|
| Repetição de pedidos | Aumenta a carga | O prazo vence, o cliente repete, a fila cresce |
| Cache vazio | Aumenta a carga no banco | O banco lento estoura o prazo, e o cache nunca é preenchido |
| Tratamento de erro caro | Aumenta o custo de cada pedido | Registrar a falha gasta o recurso que falta |
| Coleta de lixo | Reduz a capacidade | A fila ocupa memória, a limpeza toma processador, a fila cresce |

O cache merece uma conta, porque nele a armadilha é invisível no dia bom. Se uma fração $h$ das leituras é atendida pelo cache e o banco aguenta $M$ por segundo, o conjunto anuncia $M/(1-h)$. Sem o cache, sobra $M$. Com $h=0{,}9$ e $M=300$, são 3.000 anunciados e 300 garantidos. Bronson e outros chamam o segundo número de **capacidade escondida**: a carga até a qual o sistema se recupera sozinho [@bronson2021, p. 223, 226]. Melhorar o cache de 90% para 95% dobra a capacidade anunciada e não move a escondida.

## A mesma doença foi descoberta várias vezes
A rede telefônica encontrou primeiro. Uma chamada bloqueada na rota direta tentava uma rota alternativa, que gasta dois enlaces em vez de um. Gibbens, Hunt e Kelly atribuem a Nakagome e Mori, em 1973, a primeira observação de que isso cria dois regimes estáveis para a mesma demanda. No exemplo simulado por eles, permitir a alternativa **aumenta** a perda de chamadas de 5% para 12% [@gibbens1990, p. 113-120]. O remédio também é conhecido desde então: reservar parte da capacidade para as primeiras tentativas.

A internet encontrou em seguida. Em 1984, John Nagle descreveu o colapso por congestionamento: a demora passa do intervalo de retransmissão, os computadores reenviam pacotes que não se perderam, e a rede se enche de cópias [@nagle1984]. Dois anos depois aconteceu. Entre dois locais de Berkeley separados por cerca de 370 metros, a vazão caiu de 32 mil para 40 bits por segundo, segundo Jacobson e Karels [@jacobson1988, p. 1].

Os serviços em nuvem encontraram outra vez. Em 2021, Bronson e outros juntaram casos vividos em operação sob um só nome e uma só estrutura. A contribuição foi deslocar a culpa: a causa raiz é o laço que sustenta o estado ruim, não o gatilho, porque muitos gatilhos diferentes levam ao mesmo lugar [@bronson2021, p. 224].

::: debate O que exatamente é uma falha metaestável
- **Bronson e outros (2021)** definem pelo ciclo: estável, vulnerável, preso. O estado vulnerável é saudável e eficiente, e muitos sistemas vivem nele de propósito [@bronson2021].
- **Huang e outros (2022)** acrescentam que o gatilho pode aumentar a carga ou reduzir a capacidade, que a amplificação também pode agir em qualquer dos dois lados, e que a vulnerabilidade tem graus [@huang2022].
- **Alvaro e outros (2025)** procuram uma definição matemática. Há metaestabilidade quando o sistema tem conjuntos de estados dos quais demora muito a sair, em comparação com o tempo que leva para entrar. Eles observam que isso não é o mesmo que instabilidade: uma fila estável no sentido clássico pode ser metaestável [@alvaro2025].
- **Farahbakhsh e outros (2026)** consideram as versões anteriores descrições de sintomas. Para eles, a causa é uma composição: componentes que, sozinhos, se estabilizam, e que juntos se desestabilizam em ciclo, com um escalonador que favorece as interações ruins. Eles relatam um caso em que o sintoma nem é sobrecarga, e sim um número de servidores ativos que oscila sem parar [@farahbakhsh2026].

Para operar um serviço hoje, a primeira definição orienta a ação. Para prever, a terceira permite calcular. Para projetar, a quarta diz onde olhar: na interface entre duas partes bem-comportadas.
:::

# imagine
## O que a avenida esconde
O congestionamento mostra bem o principal: a reação sensata de cada pessoa piora o conjunto. Três diferenças importam.

- Motoristas veem o trânsito e desistem de sair. Um programa que repete não vê a fila do outro lado.
- Um carro preso ocupa um lugar. Um pedido repetido ocupa **vários**: as cópias antigas continuam na fila quando a nova entra.
- Na avenida, quem espera acaba passando. Em um serviço com prazo, quem espera demais é atendido à toa, porque já foi embora.

A terceira diferença é a que torna possível um sistema 100% ocupado e 0% útil.

# preveja
## A multiplicação fica invisível até quase tudo falhar
Com 3 tentativas em 3 camadas, o pior caso são 27 chamadas. A pergunta que decide se alguém percebe o risco é outra: quantas são em um dia comum?

::: teorema Várias camadas valem por uma
Suponha que cada chamada ao banco falhe com probabilidade $f<1$, de modo independente, e que cada uma de $L$ camadas faça até $n$ tentativas. O número esperado de chamadas ao banco por toque é
$$ A = \frac{1 - f^{\,n^L}}{1 - f} $$
exatamente o de uma única camada com $n^L$ tentativas.
:::

::: demonstracao
Seja $f_0=f$ e $f_j$ a probabilidade de a camada $j$ esgotar suas tentativas. Como elas são independentes, $f_j = f_{j-1}^{\,n}$. A camada $j$ faz a tentativa $k+1$ se as $k$ anteriores falharam, então chama a camada de baixo em média $1 + f_{j-1} + \dots + f_{j-1}^{\,n-1} = (1-f_{j-1}^{\,n})/(1-f_{j-1}) = (1-f_j)/(1-f_{j-1})$ vezes. O total é o produto das $L$ camadas:
$$ A = \frac{1-f_1}{1-f_0}\cdot\frac{1-f_2}{1-f_1}\cdots\frac{1-f_L}{1-f_{L-1}} = \frac{1-f_L}{1-f_0} $$
Os termos do meio se cancelam, e $f_L = f^{\,n^L}$. ∎
:::

```python rodar
def chamadas_por_toque(f, tentativas, camadas):
    total, falha = 1.0, f
    for _ in range(camadas):
        total *= sum(falha**k for k in range(tentativas))
        falha = falha**tentativas
    return total


for f in (0.01, 0.10, 0.50, 0.90, 0.99, 1.00):
    print(f"falha {f:.2f}: {chamadas_por_toque(f, 3, 3):5.2f} chamadas por toque")
```

Com 10% de falhas, um dia já ruim, o banco recebe 11% a mais, tenha o sistema uma camada ou três. Nenhum painel mostra a diferença entre uma configuração segura e uma que chega a 27. Quando $f$ passa de 0,5 para 1, o número salta de 2 para 27. A independência também é uma hipótese gentil: em uma queda, as falhas vêm juntas, e o caso real fica perto da última linha.

## Pessoas experientes também não preveem
Bronson e outros contam que nenhum dos casos do artigo foi identificado antes de acontecer, embora todos pareçam claros depois, e que alguns voltaram muitas vezes, ao longo de meses ou anos, antes da correção definitiva [@bronson2021, p. 222]. Um deles resistiu a explicações por mais de dois anos, e a correção foi uma única linha.

Três erros de previsão aparecem nas fontes:

1. **Procurar o culpado no gatilho.** Desfazer a mudança que começou tudo parece o conserto. Se o laço já se sustenta, desfazer é necessário e insuficiente.
2. **Esperar proporção.** Se o serviço caiu com 11.000 pedidos por segundo, parece natural que volte com 9.000. O livro de confiabilidade do Google explica por que não volta: com só 10% dos servidores saudáveis, seria preciso baixar para cerca de 1.000 [@ulrich2016].
3. **Confundir repetição com sintoma.** No meio do incidente, o gráfico de repetições sobe, e a equipe o lê como consequência da queda. Ele também pode ser o que a mantém [@ulrich2016].

# rodar
## Um modelo pequeno mostra quando o sistema tem dois destinos
Vamos juntar tentativas, desperdício e capacidade em uma equação. O modelo é da aula, mas os resultados batem com os números publicados, como se vê adiante.

- Chegam $\lambda$ pedidos novos por segundo. O serviço consegue fazer $\mu$ atendimentos completos por segundo.
- Cada pedido tenta até $n$ vezes. Uma tentativa falha com probabilidade $f$, que depende de quão cheio está o serviço.
- Uma tentativa que falha ainda gasta uma fração $c$ de um atendimento. Se o serviço trabalha até o fim para quem já desistiu, $c=1$. Se recusa cedo e barato, $c$ fica perto de zero.

Os sucessos por segundo são $\lambda(1-f^n)$. As tentativas são $\lambda(1-f^n)/(1-f)$, das quais uma fração $f$ falha. O trabalho pedido ao serviço é:

$$ T(f) = \lambda\, g(f), \qquad g(f) = (1-f^n)\left(1 + \frac{c\,f}{1-f}\right) $$

Com $f=0$, $g=1$: só o trabalho útil. Quando $f$ se aproxima de 1, $g$ tende a $nc$: todas as tentativas, nenhuma útil. Quando o trabalho pedido passa da capacidade, mais prazos vencem e $f$ sobe. Quando sobra capacidade, $f$ desce.

::: teorema Dois destinos para a mesma carga
No modelo acima, com $\lambda < \mu$: (1) o regime saudável, $f=0$, é estável; (2) se $n c \lambda > \mu$, o regime de colapso, $f=1$, **também** é estável, e entre os dois existe um ponto de virada; (3) se $\lambda \max_f g(f) < \mu$, o único destino é o saudável, qualquer que seja o gatilho.
:::

::: demonstracao
A função $T$ é contínua, com $T(0)=\lambda$ e limite $nc\lambda$ em $f=1$. (1) Como $T(0)=\lambda<\mu$, perto de zero sobra capacidade e $f$ desce até 0. (2) Se $nc\lambda>\mu$, perto de 1 falta capacidade e $f$ sobe até 1. Pelo teorema do valor intermediário há algum $f_v$ entre 0 e 1 com $T(f_v)=\mu$. (3) Nesse caso $T(f)<\mu$ para todo $f$, então $f$ desce a partir de qualquer ponto. ∎
:::

```svg alt="Gráfico do trabalho pedido em função da fração de tentativas que falham, com três tentativas e sessenta por cento de carga: a curva começa em 0,6, cruza a linha da capacidade quando 46 por cento falham e chega a 1,8; à esquerda do cruzamento uma seta aponta para a volta, à direita uma seta aponta para o colapso" legenda="Trabalho pedido, com 60% de carga, 3 tentativas e desperdício total. À esquerda do ponto amarelo o sistema se cura sozinho. À direita, a mesma carga o leva ao colapso."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M60 24V220H384" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M60 130H380" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M60 166L92 160L124 153L156 144.9L188 135.8L220 125.5L252 114.2L284 101.7L316 88.2L348 73.7L380 58" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="206" cy="130" r="8" fill="#facc15"/><text x="70" y="120" font-size="15" fill="#34d399">capacidade</text><text x="290" y="54" font-size="15" fill="#6aaeff" text-anchor="middle">trabalho pedido</text><path d="M180 190H100" stroke="#34d399" stroke-width="3"/><path d="M96 190L108 183V197Z" fill="#34d399"/><text x="138" y="212" font-size="15" fill="#34d399" text-anchor="middle">volta sozinho</text><path d="M232 190H336" stroke="#fb8b8b" stroke-width="3"/><path d="M342 190L330 183V197Z" fill="#fb8b8b"/><text x="288" y="212" font-size="15" fill="#fb8b8b" text-anchor="middle">vai ao colapso</text><path d="M206 138V220" stroke="#facc15" stroke-width="1.5" stroke-dasharray="4 4"/><text x="60" y="242" font-size="15" fill="#e6edf3" text-anchor="middle">0%</text><text x="206" y="242" font-size="15" fill="#facc15" text-anchor="middle">46%</text><text x="368" y="242" font-size="15" fill="#e6edf3" text-anchor="middle">100%</text><text x="220" y="266" font-size="15" fill="#a9b7c6" text-anchor="middle">tentativas que falham</text></svg>
```

O teorema dá nome a três faixas de carga. Com desperdício total ($c=1$), $g$ cresce de 1 até $n$, e a faixa perigosa começa em $\mu/n$. Com uma repetição ($n=2$), começa em metade da capacidade. É o exemplo de Bronson e outros: um banco que aguenta 300 consultas por segundo só está a salvo abaixo de 150 [@bronson2021, p. 222]. O resultado também coincide com o limite de Huang e outros, que dividem a capacidade normal pela amplificação máxima [@huang2022, p. 79].

A tabela mostra o que o modelo acrescenta a esses resultados: o peso do **desperdício**. Ela dá a carga a partir da qual um gatilho pode prender o sistema.

| Custo de uma falha ($c$) | 2 tentativas | 3 tentativas | 4 tentativas |
|---|---|---|---|
| 1 (trabalha até o fim) | 50% | 33% | 25% |
| 0,5 | 89% | 67% | 50% |
| 0,3 | 97% | 88% | 77% |
| 0,1 (recusa cedo) | 99,7% | 98% | 96% |

Com três tentativas, recusar barato leva o limite de 33% para 98% da capacidade, sem tirar nenhuma repetição. Tentativas e desperdício se multiplicam, e atacar qualquer um dos dois serve. Como descartar com critério é o assunto da aula Descartar e degradar.

## A simulação encontra os mesmos limites
A equação ignora filas e prazos. A simulação a seguir os inclui: atendimento por ordem de chegada, 100 por segundo, prazo de 2 segundos e um gatilho de 30 segundos com o quádruplo da carga. Cada número é a parte dos pedidos novos atendida a tempo no último dos 15 minutos, muito depois do gatilho.

::: experimento Procurar o ponto de virada
Antes de rodar, use o teorema: com 2 tentativas o risco começa em 50% da capacidade; com 3, em 33%.

```python rodar
from collections import deque

PRAZO, CAPACIDADE = 20, 10


def simular(
    carga, tentativas, politica="fila", orcamento=None, recuo=0, passos=9000, pico=4, duracao=300
):
    fila, eventos, feitos = deque(), {}, set()
    saldo, resto, proximo, bons = 0.0, 0.0, 0, 0
    for t in range(passos):
        resto += carga * CAPACIDADE * (pico if 100 <= t < 100 + duracao else 1)
        novos, resto = int(resto + 1e-9), resto - int(resto + 1e-9)
        envios = [(proximo + i, 1) for i in range(novos)]
        proximo += novos
        if orcamento is not None:
            saldo = min(saldo + novos * orcamento, 10)
        for tipo, pedido, k in eventos.pop(t, []):
            if tipo == "envia":
                envios.append((pedido, k))
            elif pedido not in feitos and k < tentativas:
                if orcamento is not None:
                    if saldo < 1:
                        continue
                    saldo -= 1
                espera = recuo * 2 ** (k - 1)
                if espera:
                    eventos.setdefault(t + espera, []).append(("envia", pedido, k + 1))
                else:
                    envios.append((pedido, k + 1))
        for pedido, k in envios:
            fila.append((t, pedido))
            eventos.setdefault(t + PRAZO, []).append(("prazo", pedido, k))
        livre = CAPACIDADE
        while livre and fila:
            chegada, pedido = fila.pop() if politica == "pilha" else fila.popleft()
            no_prazo = t - chegada < PRAZO
            if politica == "descarta" and not no_prazo:
                continue
            livre -= 1
            if no_prazo and pedido not in feitos:
                feitos.add(pedido)
                bons += t >= passos - 600
    return bons / 60 / (carga * 100)


print("carga  1 tent.  2 tent.  3 tent.")
for carga in (0.30, 0.35, 0.45, 0.50, 0.60, 0.80):
    print(f" {carga:.0%} ", *(f"{simular(carga, n):7.0%}" for n in (1, 2, 3)))
print("com 3 tentativas e 80% de carga:")
print(f"  descartar o vencido  {simular(0.8, 3, politica='descarta'):.0%}")
print(f"  atender o mais novo  {simular(0.8, 3, politica='pilha'):.0%}")
print(f"  orçamento de 10%     {simular(0.8, 3, orcamento=0.1):.0%}")
print(f"  recuo de 1 e 2 s     {simular(0.8, 3, recuo=10):.0%}")
print(f"  recuo de 1 e 2 min   {simular(0.8, 3, recuo=600):.0%}")
print("menor pico que prende o sistema, com 3 tentativas e 80% de carga:")
for pico in (2, 3, 4):
    d = next(d for d in range(1, 60) if simular(0.8, 3, passos=4000, pico=pico, duracao=d) < 0.5)
    print(f"  {pico} vezes a carga por {d / 10:.1f} s; previsto {2 / (pico * 0.8 - 1):.1f} s")
```
:::

A virada aparece onde a conta previu: entre 30% e 35% com três tentativas, e em 50% com duas. Sem repetição, o sistema volta em todas as cargas testadas. Repare também na forma da tabela: não há 60% nem 80% de sucesso. Ou o sistema volta inteiro, ou fica em zero.

As três primeiras políticas salvam o mesmo sistema com 80% de carga. As duas últimas não, e isso contraria um conselho muito repetido. A explicação está na próxima parte. Os números valem para este modelo, com clientes que não param de chegar e serviço que custa sempre o mesmo. Um sistema real tem variação, e a fronteira fica borrada.

## Quanto tempo de pico é suficiente para virar
Estar na faixa vulnerável não condena ninguém. É preciso um gatilho forte o bastante. Quanto?

O sistema vira quando a espera na fila passa do prazo, porque a partir daí tudo o que se atende já venceu. Com atendimento por ordem de chegada, isso ocorre quando a fila tem $\mu\tau$ pedidos. Durante um pico que multiplica a carga por $a$, a fila cresce $a\lambda-\mu$ por segundo. O tempo crítico é:

$$ t_c = \frac{\mu\,\tau}{a\lambda - \mu} $$

A estimativa ignora as repetições feitas durante o próprio pico, que só começam depois do primeiro prazo vencido. As últimas linhas da saída comparam a conta com a simulação: com 80% de carga, um pico de quatro vezes precisa durar cerca de **um segundo**. Um de duas vezes, pouco mais de três.

Três consequências práticas saem da fórmula. O prazo maior dá mais tempo, porque $\tau$ está em cima, embora segure recursos. A folga conta em dobro, porque reduz $a\lambda-\mu$ e afasta a faixa vulnerável. E um escalador automático que leva dois minutos para criar máquinas chega tarde: a virada acontece em segundos.

# linhas
## Esperar mais entre tentativas não reduz a quantidade delas
O recuo exponencial é o primeiro conselho de quase todo guia. Vale entender o que ele faz e o que não faz.

::: teorema O recuo não muda a carga média em uma falha longa
Suponha que pedidos novos cheguem a uma taxa $\lambda$, que todas as tentativas falhem e que cada pedido faça $n$ tentativas, separadas por esperas quaisquer, com soma no máximo $S$. Depois de $S$ segundos do início da falha, a taxa média de tentativas é $n\lambda$, quaisquer que sejam as esperas.
:::

::: demonstracao
Conte as tentativas em um intervalo de duração $W$, posterior a $S$. Cada pedido que chegou entre $S$ segundos antes do início e $S$ segundos antes do fim do intervalo contribui com no máximo $n$ tentativas. Os pedidos que chegam dentro do intervalo, até $S$ segundos antes do fim, contribuem com exatamente $n$ cada um. O total fica entre $n\lambda(W-S)$ e $n\lambda(W+S)$. Dividindo por $W$ e fazendo $W$ crescer, os dois limites tendem a $n\lambda$. ∎
:::

O recuo **adia** as tentativas. Durante o adiamento a carga fica menor, e esse alívio pode bastar para a fila esvaziar. Depois as tentativas adiadas chegam. Com o programa da aula, 3 tentativas, 50% de carga e esperas de 5 e 10 minutos, o sistema já voltou ao fim de 33 minutos simulados. Com 80% de carga, nem isso resolve.

::: debate O recuo exponencial cura a tempestade de repetições?
**Sim,** dizem Farahbakhsh e outros: no modelo deles, trocar a repetição a intervalo fixo por recuo exponencial elimina a falha [@farahbakhsh2026, p. 3-4]. **Não,** dizem Habibi e outros: em experimentos com um banco de dados replicado, o recuo sozinho não foi suficiente [@habibi2023]. Tavori e outros também o consideram inadequado quando a sobrecarga dura, porque apenas espalha as repetições no tempo [@tavori2025].

As duas conclusões cabem juntas quando se comparam os modelos. Esta comparação é da aula. No primeiro, cada pedido repete indefinidamente com esperas crescentes, e uma confirmação atrasada ainda resolve o pedido. A taxa de repetição por pedido cai para perto de zero, e o trabalho atrasado não é perdido. No segundo, há poucas tentativas e um prazo curto: o total por pedido é fixo, e uma resposta atrasada não serve. É o caso do nosso teorema. Antes de confiar no recuo, pergunte se a resposta tardia ainda tem valor para quem pediu.
:::

O sorteio na espera resolve outro problema: impede que todos repitam no mesmo instante. Ele também não reduz o total. Há ainda um resultado teórico que recomenda modéstia. Desde 1987, Aldous conjectura que nenhum protocolo de recuo é estável para um canal compartilhado em que cada mensagem chega em um emissor novo, por menor que seja a taxa de chegada. Goldberg e Lapinskas provaram a conjectura para quase todos esses protocolos, e o caso geral continua aberto [@goldberg2022]. Um servidor não é um canal: ele atende um pedido quando chegam dois, enquanto no canal os dois se perdem. O resultado não se transfere direto. Mas mostra que "todo mundo usa recuo" não é uma prova de estabilidade.

## Um orçamento limita o pior caso por construção
O limite de tentativas por pedido controla $n$. O orçamento controla a soma, e por isso resiste à falha longa.

::: teorema Limite do orçamento
Um cliente tem um saldo que começa com no máximo $B$ fichas, ganha $r$ fichas por pedido novo, nunca passa de $B$ e gasta uma ficha por repetição. Em qualquer intervalo com $N$ pedidos novos, o cliente faz no máximo $(1+r)N + B$ tentativas. Se $L$ camadas em sequência usam a mesma regra, a amplificação de longo prazo é no máximo $(1+r)^L$.
:::

::: demonstracao
No intervalo, o saldo começa com até $B$ e recebe até $rN$. Cada repetição gasta uma ficha e o saldo não fica negativo, então há no máximo $B + rN$ repetições, mais $N$ primeiras tentativas. Para $L$ camadas, aplique o limite de cima para baixo: os pedidos novos de uma camada são as tentativas da anterior. Os termos com $B$ são constantes e somem na média quando $N$ cresce. ∎
:::

Com $r=10\%$ e três camadas, o pior caso cai de 27 para $1{,}1^3 \approx 1{,}33$. O livro do Google traz os mesmos 10% por cliente, com crescimento de 1,1 em uma camada, e combina isso com um máximo de três tentativas por pedido e com a regra de repetir só na camada imediatamente acima da que recusou [@cuervo2016].

A demonstração expõe dois cuidados que o número 10% esconde:

- **O saldo inicial se multiplica por cliente.** Com 10.000 processos e $B=10$, há 100 mil repetições grátis no começo da queda. Se os processos reiniciam juntos, ganham saldo novo juntos.
- **O orçamento é local.** Cada cliente vê a própria taxa de falha. Ninguém vê a soma.

Brooker defende essa solução na Amazon e prefere o saldo de fichas ao disjuntor, porque o disjuntor introduz um segundo modo de funcionamento, difícil de testar e que pode atrasar a volta [@brooker2019]. A aula seguinte examina o disjuntor com a atenção que ele merece.

## Três equipes prudentes produzem vinte e sete chamadas
O orçamento e a regra de repetir em uma camada só resolvem a conta. Falta decidir **qual** camada, e aí a conta vira conversa: quem abre mão das próprias tentativas fica exposto primeiro. A cena é composta e fictícia, com números inventados.

Em um aeroporto, a etiqueta da mala passa por três sistemas em fila. O aplicativo da companhia aérea é de Januário. O serviço de etiquetas do terminal é de Florinda. O portão que fala com a triagem das malas é de Edmundo. Cada um faz até 3 tentativas. Em uma quinta-feira, a triagem parou por 4 minutos e ficou no chão por 50. No pior momento, cada toque de um passageiro virava 27 chamadas.

Na reunião de segunda, os três mostram a própria configuração. As três estão certas, vistas de perto.

### Por que ninguém quer ser o primeiro
**Januário** responde pela nota do aplicativo. São 40 mil etiquetas por dia, e a rede entre o celular e o terminal falha em 0,5% delas. Sem repetição, 200 pessoas por dia veriam um erro e teriam de tocar de novo, algumas com criança no colo e fila atrás.

**Florinda** foi cobrada no ano passado porque o serviço dela "derrubou o embarque". As tentativas entraram na semana seguinte. Tirá-las parece desfazer a lição, e com a assinatura dela.

**Edmundo** fica no fim da linha e recebe tudo. Ele pede aos outros que parem, e os outros ouvem alguém pedindo que o problema dele seja resolvido com o erro deles.

Pela conta, há muita sobra. Se uma tentativa falha em 2% das vezes em um dia comum, 3 tentativas em **um** lugar só deixam passar 8 em cada milhão. As outras 24 não servem para nada no dia bom, e no dia ruim são o estrago. Mesmo assim, para cada equipe sozinha, tirar as suas é um risco com nome, e manter é um risco sem dono.

### Conversar muda a conta?
Esse formato, em que a escolha prudente de cada um piora a de todos, é estudado há décadas com o nome de dilema social. Daniel Balliet juntou 45 medidas de experimentos em que as pessoas podiam ou não conversar antes de decidir. Conversar aumentou bastante a cooperação. O efeito foi grande cara a cara (1,21) e bem menor por mensagens escritas (0,46) [@balliet2009].

Lemos o resumo. São dilemas montados para estudo, e não equipes que respondem a um chefe depois. Falar também não obriga ninguém a cumprir. O que se aproveita é a ordem: **primeiro a conversa, com os três na mesma sala, e depois o documento.** Edmundo vinha fazendo o contrário. Mandou três mensagens longas, com gráficos corretos.

### O acordo, e quem fica com o prejuízo
| Quem repete | Pior caso por toque | Quem fica exposto |
|---|---|---|
| Os três, 3 vezes (hoje) | 27 | os passageiros de todas as companhias, por quase uma hora |
| Só o aplicativo, 3 vezes | 3 | a triagem, se muitos celulares repetirem juntos |
| Só o serviço de etiquetas, 3 vezes, com orçamento de 10% | 3, e 1,1 em uma falha longa | Januário: 200 pessoas por dia tocam de novo |

Os três escolhem a última linha, porque Florinda está logo acima de quem recusa e enxerga todas as companhias. O prejuízo cai em Januário, e a reunião diz isso em voz alta. Por isso o acordo tem contrapartida. A tela dele passa a dizer "a etiqueta não saiu, toque de novo", em vez de "erro inesperado". O número de 200 vai para o painel **dos três**. E, se passar de 400 por dia durante uma semana, a regra é revista, sem que ele precise pedir.

Florinda quer uma garantia: que o próximo incidente não seja atribuído a quem tirou tentativas porque o grupo combinou. A ata leva três assinaturas. Edmundo aceita um custo que não esperava: recusar cedo e responder com clareza, em vez de deixar o pedido vencer na fila. É trabalho de três semanas para a equipe que tinha chegado como vítima.

O acordo é frágil em um ponto. Se uma quarta companhia chegar com as próprias tentativas, ninguém ali vai perceber. Eles acrescentam um teste, todo mês, que derruba a triagem de mentira e conta as chamadas.

::: exercicio Peça que alguém abra mão da própria defesa
Você precisa que outra equipe remova as novas tentativas dela. Para ela, o dia comum piora um pouco, e o ganho aparece em um dia ruim que talvez não venha. Escreva a abertura da conversa, em até seis frases.
:::
::: solucao
Uma versão: "Januário, as suas três tentativas fazem sentido sozinhas, e as minhas também. Juntas com as da Florinda, viram 27 no dia em que a triagem para. Proponho que só uma camada repita, e que não seja a sua. Isso custa a você umas 200 pessoas por dia tocando de novo, e quero esse número no meu painel também. Do meu lado, passo a recusar cedo, com uma resposta que o seu aplicativo consiga explicar. O que mais quebraria para você, que eu não estou vendo?"

**Correção, de 0 a 5.** Reconhece que a defesa do outro é razoável (1). Mostra o efeito conjunto, com número (1). Diz o preço que cai sobre ele, sem que ele precise descobrir (1). Traz o que você também vai mudar (1). Pergunta algo que pode alterar a proposta (1).
:::

**Um degrau acima.** Uma principal multiplica as tentativas de todas as camadas e leva as pessoas, não o gráfico, para a mesma sala. Uma diretora repara no que cada área colhe: ela cobra de cada chefe o erro da **sua** etapa, e por isso cada um se defendeu com o que tinha à mão. As 27 chamadas são o produto exato do que ela pediu. O número que falta na avaliação dos três é o mesmo: quantas malas saíram com etiqueta.

## Uma fila que cabe no prazo nunca trabalha para quem foi embora
A simulação mostrou que descartar o vencido salva o sistema. Há um modo de conseguir quase o mesmo efeito sem olhar o relógio de cada pedido.

::: lema Fila limitada pelo prazo
Um serviço atende por ordem de chegada, termina $\mu$ pedidos por segundo, em ritmo constante, e recusa quem chega quando já há $Q$ pedidos no sistema. Se $Q \le \mu\tau$, todo pedido aceito termina em até $\tau$ segundos.
:::

::: demonstracao
Quem é aceito encontra no máximo $Q-1$ pedidos à frente. Contando com ele, são no máximo $Q$ atendimentos, que levam no máximo $Q/\mu \le \tau$. ∎
:::

Aplique ao exemplo de Isaacs e outros: capacidade de 10 por segundo e prazo de 5 segundos, logo $\mu\tau=50$. Com fila de até 150, o sistema simulado por eles fica preso depois de um pico. Com fila de até 35, volta [@isaacs2025, p. 174-176]. Uma fila maior parece mais generosa e é o que permite o colapso: ela aceita pedidos que só serão atendidos depois que ninguém mais os quer.

O lema supõe ritmo constante. Se o serviço fica mais lento sob carga, $\mu$ cai justamente quando importa, e o limite precisa ser calculado com a capacidade ruim. Fazer quem produz diminuir o ritmo é o assunto da aula Contrapressão.

## O prazo precisa viajar com o pedido
Cada camada que inventa o próprio prazo pode trabalhar para um pedido já abandonado. O livro do Google dá um caso com números: A chama B com 10 segundos; B demora 8 para começar e chama C com 20 segundos fixos; C retira o pedido da fila depois de 5 e acredita ter 15 pela frente, quando o cliente original já desistiu há 3 [@ulrich2016]. Com o prazo propagado, C saberia que restavam 2 e descartaria.

No vocabulário do modelo, propagar o prazo reduz $c$. A camada do fundo, que costuma ser a mais cara, é a que mais ganha.

## Quando um servidor cai, a conta é de divisão
O outro mecanismo, a propagação, também cabe em uma linha.

::: teorema Queda em série de servidores iguais
Um serviço tem $N$ servidores iguais, carga total dividida por igual e uso $\rho$ em cada um. Um servidor cai quando recebe mais que sua capacidade. Se $m$ caem de início, os demais aguentam quando $m \le N(1-\rho)$. Se $m > N(1-\rho)$, todos caem.
:::

::: demonstracao
A carga total, em unidades de servidor, é $\rho N$. Com $k$ vivos, cada um recebe $\rho N/k$. Se $N-m \ge \rho N$, cada um recebe no máximo 1 e nada muda. Caso contrário, algum cai, $k$ diminui, e a carga por servidor aumenta. A condição para parar, $k \ge \rho N$, já era falsa e fica mais distante a cada queda. O processo termina em zero. ∎
:::

```python rodar
def cascata(servidores, uso, perdidos):
    carga = servidores * uso
    vivos = servidores - perdidos
    while vivos and carga / vivos > 1:
        vivos -= 1
    return vivos


for uso in (0.70, 0.80, 0.90, 0.95):
    print(f"uso {uso:.0%}:", *(f"perde {m} -> {cascata(10, uso, m)} vivos;" for m in (1, 2, 3)))
```

O teorema também explica por que a volta é difícil. Para religar, é preciso ter $\rho N$ servidores prontos **ao mesmo tempo**. Se eles voltam um a um, o primeiro recebe a carga de todos e cai. Daí a receita de admitir uma fração pequena do tráfego, esperar a maioria ficar saudável e subir aos poucos [@ulrich2016].

Uma verificação de saúde rigorosa demais acelera esse processo. Se um servidor lento por excesso de carga é retirado do balanceador, $k$ diminui por decisão do próprio sistema. O livro do Google recomenda separar duas perguntas: "o processo responde?", que interessa a quem reinicia máquinas, e "ele consegue atender este tipo de pedido agora?", que interessa a quem distribui tráfego. Em um incidente, desligar temporariamente a primeira pode ser o que permite estabilizar [@ulrich2016].

## A volta também é um pico
Quando o serviço religa, todos os clientes se reconectam. Se são $K$ clientes, cada um com um pedido de reconexão, e a folga é $\mu-\lambda$ por segundo, espalhar as reconexões por igual em uma janela $W$ só evita nova fila se:

$$ \frac{K}{W} \le \mu - \lambda \quad\Longrightarrow\quad W \ge \frac{K}{\mu-\lambda} $$

Com 50 mil clientes e folga de 200 por segundo (números inventados), a janela mínima é de 250 segundos. Um sorteio entre 0 e 30 segundos parece prudente no código do cliente e concentra oito vezes mais do que cabe. O tamanho da janela depende de quantos clientes existem, número que o cliente não conhece. Quem conhece é o serviço, que pode informá-lo na recusa. O relato do Google Cloud de junho de 2025 descreve essa segunda onda: o defeito original já estava contornado, e a volta simultânea das tarefas sobrecarregou o banco [@gcp2025].

## Redes desiguais caem de modo diferente

A física estudou a mesma pergunta em redes desiguais. No modelo de Motter e Lai, cada nó tem capacidade proporcional à carga inicial, e quando um nó cai os caminhos se redistribuem. A cascata global ocorre quando a carga é muito desigual e o nó perdido é um dos mais carregados [@motter2002]. Buldyrev e outros mostram que duas redes que dependem uma da outra são mais frágeis que cada uma sozinha: duas redes aleatórias interligadas se fragmentam por completo com um número médio de ligações por nó abaixo de 2,445, contra 1 em uma rede isolada [@buldyrev2010]. São modelos de conectividade e de menor caminho, não de serviços com prazo e repetição. O que se aproveita é a pergunta: quais dos seus serviços dependem, em círculo, uns dos outros para voltar?

# quebre
## O exemplo curto se cura sozinho, e isso é informação
No código da aula curta ninguém repete. Pelo teorema, com $n=1$ não há segundo regime, e o sistema tem de voltar. Rodando por mais tempo, ele volta: o excesso deixou 1.000 pedidos na fila, a folga é de 10 por segundo, e as respostas úteis só reaparecem no segundo 78, quando a espera cai para dois segundos.

```svg alt="Gráfico das respostas úteis por segundo ao longo de cem segundos: 100 por segundo até o segundo 4, zero do segundo 4 ao 77 e subida de volta entre os segundos 78 e 87" legenda="Respostas úteis por segundo no exemplo curto, sem repetições. A faixa vermelha é o excesso, que dura 5 segundos. O zero dura mais de um minuto, e depois o serviço volta sem ajuda."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><rect x="50" y="30" width="16" height="150" fill="#fb8b8b" opacity=".45"/><path d="M50 26V180H384" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M50 60H62.8V178H296L329 60H336L342 72H380" fill="none" stroke="#34d399" stroke-width="4"/><text x="44" y="65" font-size="15" fill="#e6edf3" text-anchor="end">100</text><text x="44" y="184" font-size="15" fill="#e6edf3" text-anchor="end">0</text><text x="72" y="44" font-size="15" fill="#fb8b8b">excesso</text><text x="180" y="166" font-size="16" fill="#facc15" text-anchor="middle">nenhuma resposta útil</text><text x="50" y="202" font-size="15" fill="#e6edf3" text-anchor="middle">0 s</text><text x="296" y="202" font-size="15" fill="#e6edf3" text-anchor="middle">78 s</text><text x="370" y="202" font-size="15" fill="#e6edf3" text-anchor="middle">100 s</text><text x="210" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">tempo desde o início do excesso</text></svg>
```

A distinção muda a decisão durante o incidente. Uma fila que drena pede paciência ou uma limpeza. Um laço que se sustenta pede corte de carga ou mudança de política, porque esperar não resolve. Para diferenciar, calcule a folga: se o trabalho total que chega, **contando as repetições**, está abaixo da capacidade, a fila drena no tempo dado por fila dividida por folga. Se está acima, não drena nunca.

## Quatro incidentes, o mesmo desenho
Os relatos a seguir foram publicados pelas próprias empresas. A leitura em gatilho, sustentação e saída é da aula.

| Incidente | Gatilho | O que sustentou | O que tirou do estado |
|---|---|---|---|
| DynamoDB, setembro de 2015 [@aws2015] | Interrupção breve da rede | Servidores pediam listas de partições que tinham crescido; a resposta passava do prazo, e eles pediam de novo | Pausar os pedidos ao serviço de metadados para conseguir aumentar a capacidade |
| Rede interna da AWS, dezembro de 2021 [@aws2021] | Um aumento automático de capacidade provocou um surto de conexões | Atrasos geraram mais conexões e repetições | Desviar o tráfego de DNS, isolar as maiores fontes, desligar serviços pesados e acrescentar rede |
| Google Cloud, junho de 2025 [@gcp2025] | Um campo vazio derrubou o serviço de controle em todas as regiões | Na volta, as tarefas reiniciaram juntas e sobrecarregaram o banco de que dependiam; faltava recuo com sorteio | Limitar a criação de tarefas; até 2 h 40 min na maior região |
| EC2, outubro de 2025 [@aws2025] | Falha do DynamoDB, da qual um gerente de servidores dependia | Eram tantas concessões a renovar que venciam antes de terminar, e voltavam para a fila | Limitar a entrada e reiniciar máquinas de modo seletivo, o que esvaziou as filas |

Três detalhes valem mais que o resumo. Em 2015, a equipe não conseguia **acrescentar capacidade** porque o pedido para isso passava pelo serviço sobrecarregado. Em 2021, o congestionamento afetou também o monitoramento, e os operadores trabalharam com registros. Em 2025, a empresa relata que não havia procedimento de recuperação estabelecido para aquela situação. O caminho de saída depende de partes que a cascata também atinge, e precisa ser projetado antes.

## O que o maior levantamento permite afirmar
Huang e outros leram centenas de relatos públicos. Entre os casos que identificaram como metaestáveis, a repetição sustentava mais da metade, cerca de 45% dos gatilhos vinham de erros de engenharia (configuração, código novo, defeito latente), e o corte direto de carga foi usado em mais de 55% das recuperações. Na AWS, ao menos 4 de 15 grandes interrupções em uma década teriam essa causa [@huang2022, p. 73-76].

::: limite Como ler esses números
- A fonte são relatos voluntários. Empresas que não publicam ficam de fora, e incidentes pequenos também.
- A classificação usa o julgamento dos autores, que marcam os casos em que faltou informação. A contagem varia no próprio artigo: o resumo fala em 22 falhas, e a seção 2, em 21.
- Porcentagens sobre cerca de 20 casos mudam muito com um caso a mais. Dizem que a repetição é comum como sustentação, não que ela responde por metade das quedas do mundo.
:::

## Cortar pela metade pode custar mais que cortar tudo
Diante de uma fila presa, a reação humana é cortar pouco, para prejudicar menos gente. O modelo mostra quando isso sai mais caro.

::: teorema Quando o corte precisa ser fundo
Há $Q$ pedidos na fila, chegam $\Lambda$ tentativas por segundo, já com as repetições, e a capacidade é $\mu$. Recusa-se a fração $s$ das chegadas até a fila esvaziar. Se $\Lambda>\mu$, a fila só esvazia com $s\Lambda > \Lambda-\mu$, e o total de recusas até lá **diminui** quando $s$ aumenta.
:::

::: demonstracao
Seja $x=s\Lambda$ a taxa de recusa e $e=\Lambda-\mu>0$ o excesso. A fila diminui $x-e$ por segundo, o que exige $x>e$, e o tempo até esvaziar é $Q/(x-e)$. As recusas somam $R(x) = Qx/(x-e)$. A derivada é $R'(x) = -Qe/(x-e)^2 < 0$. Logo recusar mais por segundo resulta em menos recusas no total. ∎
:::

Um exemplo: $Q=60000$, $\Lambda=550$, $\mu=500$. Recusando 100 por segundo, a fila leva 20 minutos e são 120 mil recusas. Recusando 550, leva 2 minutos e são 66 mil. O corte parcial recusa quase o dobro.

O teorema deixa de fora três coisas que favorecem o corte menor: aquecer cache e conexões depois de um corte total, o fato de que as pessoas recusadas voltam, e a diferença de importância entre pedidos. Também supõe que atender a fila antiga valha a pena. Se ela já venceu, é melhor apagá-la, e o tempo de drenagem desaparece. Quando $\Lambda<\mu$, o resultado se inverte: sem cortar nada a fila drena, e todo corte é recusa a mais.

## O que medir para enxergar o laço
Os painéis habituais mostram pedidos por segundo e erros. Nenhum dos dois separa trabalho novo de trabalho repetido. Quatro medidas fazem isso, e a lista é da aula, apoiada nas fontes indicadas.

| Medida | O que revela | Sinal de perigo |
|---|---|---|
| Tentativas divididas por pedidos novos | A amplificação atual | Sobe e não desce depois do gatilho |
| Respostas dentro do prazo divididas por atendimentos | O desperdício | Cai com o processador ocupado |
| **Menor** espera na fila em uma janela | Se a fila chegou a esvaziar | O mínimo fica alto por toda a janela |
| Carga atual dividida pela carga segura $\mu/(nc)$ | A distância da faixa vulnerável | Maior que 1 em dia comum |

A terceira vem de Bronson e outros, que a consideram eficaz para separar um pico de uma sobrecarga persistente: uma fila grande que em algum momento zerou é só um pico [@bronson2021, p. 224]. A quarta é a única que avisa **antes** do incidente.

## Testes de carga comuns escondem o problema
Schroeder, Wierman e Harchol-Balter separam dois tipos de gerador de carga. No **fechado**, um número fixo de usuários só envia o próximo pedido depois de receber o anterior. No **aberto**, os pedidos chegam sem esperar por ninguém. Para a mesma carga, o tempo médio de resposta do aberto pode ser dez vezes maior ou mais [@schroeder2006, p. 2].

A consequência para esta aula é direta. Com 200 usuários fechados, nunca há mais de 200 pedidos em andamento, então a fila não cresce sem limite e a tempestade não aparece. O teste passa, e a produção, onde pessoas novas continuam chegando, cai. Para procurar metaestabilidade, use carga aberta, aplique um gatilho, **retire-o** e continue medindo. O que se observa é a volta, não o pico.

Nem assim o teste em escala menor garante algo. A força do laço depende de constantes que mudam com o tamanho, e Bronson e outros avisam que um teste pequeno dá pouca confiança [@bronson2021, p. 224].

## Cada remédio tem uma dose e um efeito colateral
- **Atender o mais novo primeiro** salvou a simulação. O preço é a injustiça: quem chegou no pior momento pode nunca ser atendido. Serve para telas, não para uma fila de pagamentos.
- **Dar prioridade à primeira tentativa** é o que a telefonia já fazia e o que Bronson e Farahbakhsh recomendam. Exige que o pedido diga honestamente que é repetição, e que todos os recursos respeitem a prioridade. Bronson e outros contam o caso de um sistema com prioridades sofisticadas que caiu mesmo assim, com amplificação de mais de 100 vezes [@bronson2021, p. 224].
- **Suprimir repetições quando a sobrecarga dura** é a proposta do RetryGuard. Em seus testes com capacidade insuficiente, as políticas da AWS faziam de 0,52 a 2,09 repetições por pedido e a rejeição ficava em torno de 19% em todas, com ou sem repetição [@tavori2025, p. 2]. Nessa condição, as repetições não compraram nada. O trabalho ainda é uma versão preliminar, avaliada pelos próprios autores.
- **Configurar uma vez e esquecer** é o hábito que a tese de Sedghpour, na Universidade de Umeå, desaconselha: configurações fixas de repetição e disjuntor não acompanham a mudança de carga, e ele propõe controladores que as ajustam sozinhos [@sedghpour2023]. A solução cria outra pergunta, porque um controlador também é um laço de realimentação.

A pesquisa brasileira mostra por que é arriscado generalizar. Costa e outros, na Universidade de Fortaleza, concluem que a repetição pode reduzir a disputa por recursos externos mais que o disjuntor [@costa2022]. Aderaldo e Mendonça testaram mais de 100 configurações e viram que aumentar as esperas ou o número de tentativas reduz o tempo de resposta e aumenta o tempo de execução, com efeito mais forte quanto maior a taxa de falhas [@aderaldo2023]. São experimentos controlados com falhas em taxa definida. Os resumos não falam em colapso por saturação, então não contradizem o que vimos: tratam de outra região do mapa, aquela em que repetir ajuda.

# agora
## Exercícios
::: exercicio Contar o que aparece no painel
Um serviço tem 2 camadas com até 4 tentativas cada. Calcule as chamadas por toque com 5% de falhas e com 100%.
:::
::: solucao
Pelo teorema das camadas, $n^L = 16$. Com $f=0{,}05$, $A=(1-0{,}05^{16})/0{,}95 \approx 1{,}053$. Com $f=1$ são 16. No dia comum o excesso é de 5%, igual ao de uma camada só.
:::

::: exercicio Achar a carga segura
O serviço aguenta 1.200 pedidos por segundo. Cada pedido faz até 3 tentativas, e o serviço trabalha até o fim mesmo para quem desistiu. Hoje chegam 700. Ele está na faixa vulnerável? E se o desperdício cair para 0,3?
:::
::: solucao
Com $c=1$ e $n=3$, a faixa segura vai até $1200/3 = 400$. Com 700, está vulnerável: um gatilho forte o bastante pode prendê-lo. Com $c=0{,}3$, o limite sobe para cerca de 88%, ou uns 1.050 por segundo, e 700 fica do lado seguro. O limite é do modelo. Use-o para saber de que lado procurar, e confirme com um teste que retira o gatilho.
:::

::: exercicio Drenar ou ficar preso
Há 60.000 pedidos na fila. A capacidade é de 500 por segundo. Chegam 300 novos por segundo, e as repetições somam mais 150. Quanto tempo leva para esvaziar? E se as repetições forem 250?
:::
::: solucao
No primeiro caso a folga é $500-450=50$, e a fila leva $60000/50 = 1200$ segundos, 20 minutos. No segundo, chegam 550 para uma capacidade de 500, e a fila cresce. Neste caso é preciso cortar carga, impedir repetições ou limpar a fila. Nos dois, se o prazo dos clientes é de poucos segundos, limpar a fila ajuda, porque quase tudo nela já venceu.
:::

::: exercicio Orçamento com muitos clientes
São 5.000 processos clientes, cada um com saldo máximo de 20 repetições e ganho de 10%. O serviço recebe 2.000 pedidos novos por segundo. Quantas repetições podem ocorrer no primeiro minuto de uma queda total? E em cada minuto depois?
:::
::: solucao
No primeiro minuto, até $5000\times 20 = 100000$ do saldo, mais 10% de $2000\times 60 = 120000$, que dá 12.000. O total é de até 112 mil, quase o mesmo que os pedidos novos. A carga quase dobra. Depois, no máximo 12 mil por minuto, 10%. O orçamento limita a falha longa, mas o começo depende do saldo. Com saldo máximo 2, o primeiro minuto teria até 22 mil.
:::

::: exercicio Testar o recuo onde ele funciona
Com o programa da aula, compare `simular(0.5, 3, recuo=3000, passos=20000)` e `simular(0.8, 3, recuo=3000, passos=20000)`. Explique a diferença pelo teorema do recuo.
:::
::: solucao
Com 50% de carga o resultado é 100%, e com 80% é 0%. Esperas de 5 e 10 minutos adiam as tentativas. Durante o adiamento, só chegam os pedidos novos, mais uma parte das repetições. Com 50% de carga a folga é grande, e a fila esvazia antes que as repetições adiadas se acumulem. Sem fila, os pedidos novos passam na primeira tentativa, e o laço se desfaz. Com 80% a folga é pequena demais, e a taxa chega a $3\times 0{,}8 = 2{,}4$ vezes a capacidade.
:::

::: exercicio Nível de qualificação: prioridade à primeira tentativa
No modelo da aula, suponha que o serviço atenda sempre as primeiras tentativas antes das repetições e as conclua dentro do prazo quando há capacidade para elas. Mostre que, com $\lambda<\mu$, não existe regime de colapso, qualquer que seja $n$. Depois diga qual hipótese prática sustenta a prova e como ela falha.
:::
::: solucao
As primeiras tentativas chegam à taxa $\lambda<\mu$ e nunca esperam por repetições. Do ponto de vista delas, o serviço é uma fila sem repetição, com folga $\mu-\lambda>0$. Qualquer acúmulo de primeiras tentativas deixado pelo gatilho é finito e drena. A partir daí, toda primeira tentativa termina no prazo, então nenhum pedido novo gera repetição. As repetições pendentes são em número finito, no máximo $n-1$ por pedido antigo, e a folga as consome ou elas vencem. O estado com $f=1$ exigiria primeiras tentativas falhando para sempre, o que acabamos de excluir. Logo ele não é um regime.

A hipótese é que a prioridade valha em **todos** os recursos que o pedido usa e que nenhuma primeira tentativa espere por trabalho antigo em andamento. Falha quando a leitura da rede, a memória ou as conexões são gastas antes de a prioridade ser consultada, quando o cliente não marca a repetição, ou quando as primeiras tentativas sozinhas passam de $\mu$, como na perda de um cache.
:::

## Um roteiro de pesquisa para poucas semanas
**Pergunta.** A fronteira prevista por $\mu/(n c)$ aparece em um serviço de verdade, e quanto ela se desloca quando o tempo de atendimento varia?

**Método.** Monte um serviço local com número fixo de trabalhadores e tempo de atendimento sorteado, com semente. Use um gerador de carga aberto, prazo e repetição configuráveis. Para cada combinação de carga e tentativas, aqueça, aplique um gatilho de duração fixa, retire e observe por pelo menos dez vezes a duração do gatilho. Repita cada ponto com várias sementes. Meça $c$ à parte, pelo tempo gasto com pedidos vencidos.

**Dado.** Um mapa de carga por tentativas, com a fração de execuções que voltaram e o tempo de volta.

**Ameaças à validade.** Gerador e serviço na mesma máquina disputam processador. "Não voltou" depende de quanto tempo você esperou. Um tempo de atendimento fixo produz uma fronteira nítida demais. O que mudaria a conclusão: colapso persistente em cargas bem abaixo de $\mu/(nc)$, sinal de um laço que o modelo não inclui, como memória ou coleta de lixo.

# lembrar
## O que ainda não se sabe fazer bem
::: aberto Prever antes, e não explicar depois
**Situação.** Bronson e outros deixaram a prevenção sistemática como problema em aberto em 2021 [@bronson2021]. Em 2025, Isaacs e outros escrevem que os ganhos em reconhecer e reproduzir essas falhas ainda não chegaram à previsão. Eles propõem uma cadeia de ferramentas, da matemática ao teste real, e dizem que ajustar o modelo abstrato aos dados é trabalho em andamento [@isaacs2025, p. 172, 177].

**Como investigar.** *Pergunta:* um modelo ajustado com dados de dias normais acerta de que lado da fronteira o serviço está? *Método:* ajustar com metade dos dados, prever, e testar com gatilhos em ambiente isolado. *Dado:* acertos e erros por configuração. *Ameaça:* os dias normais não mostram o custo de uma falha, que é justamente $c$. *O que mudaria a conclusão:* errar com frequência para o lado otimista.
:::

::: aberto Laços que não parecem sobrecarga
**Situação.** Farahbakhsh e outros descrevem oscilação sem os sintomas usuais e propõem provar que o sistema se estabiliza a partir de qualquer estado deixado por um choque. Eles próprios deixam em aberto se todo sistema que se autoestabiliza pode ser descrito pelas funções que usam, e tratam o método como um primeiro passo [@farahbakhsh2026, p. 2, 5]. O trabalho é uma versão preliminar.

**Como investigar.** *Pergunta:* quantos pares de componentes comuns (balanceador e verificação de saúde, escalador automático e repetição) têm ações que desestabilizam um ao outro? *Método:* listar, para cada par, o que cada um escreve e o outro lê, e simular um choque. *Dado:* pares com ciclo, e quais deles produzem falha persistente. *Ameaça:* a lista depende de quem lê o código. *O que mudaria a conclusão:* ciclos frequentes que quase nunca causam falha, o que tornaria o critério pouco útil na prática.
:::

::: aberto Quanto cortar, e por quanto tempo
**Situação.** Cortar carga é a saída mais usada, e Huang e outros observam que, sem entender o laço, é difícil saber quanto cortar, o que alonga a recuperação [@huang2022, p. 80]. Alvaro e outros calculam tempos de volta em modelos de um servidor com fila e repetições, inclusive com limitação de entrada [@alvaro2025].

**Como investigar.** *Pergunta:* qual sequência de cortes minimiza os pedidos perdidos até a volta completa? *Método:* comparar corte total e curto, corte parcial e longo, e subida gradual, no simulador da aula e depois em um serviço local. *Dado:* pedidos perdidos e tempo de volta. *Ameaça:* o simulador não tem cache frio nem conexões a refazer, que penalizam o corte total. *O que mudaria a conclusão:* o custo de reaquecimento superar o ganho de esvaziar a fila de uma vez.
:::

## Vulnerável não quer dizer mal projetado
A conclusão mais incômoda desta aula é econômica. Com três tentativas e desperdício total, a operação segura usa um terço da capacidade, e os outros dois terços parecem dinheiro parado. Bronson e outros reconhecem que muitos sistemas rodam na faixa vulnerável por eficiência, e apontam um incentivo perverso: otimizações que só valem no caso comum, como um cache melhor, liberam máquinas e **aumentam** a distância entre a carga normal e a que o sistema suporta sem elas [@bronson2021, p. 222-225].

Controle de entrada em cada etapa já era a tese de Matt Welsh em 2002: um serviço bem condicionado mantém o desempenho e recusa o excesso, em vez de aceitar tudo e piorar para todos [@welsh2002]. A escolha madura não é "nunca ser vulnerável". É saber que se está, ter medido o limite, ter reduzido $n$ e $c$ onde custa pouco, e ter ensaiado a saída. A tese de Carlos Aderaldo, de 2025, trata da medição: segundo o resumo, o espaço de configurações cresce de modo exponencial com serviços, cargas e falhas, e por isso precisa de avaliação automatizada [@aderaldo2025].

## O que levar para a próxima decisão
1. Multiplique as tentativas de todas as camadas e divida a capacidade pelo resultado. Compare com a carga do dia.
2. Reduza o desperdício antes de comprar máquinas: recuse cedo, propague o prazo, limite a fila a capacidade vezes prazo.
3. Prefira orçamento a recuo quando o risco é a falha longa. Use os dois quando puder.
4. No incidente, separe "a fila está drenando" de "o laço se sustenta" fazendo a conta da folga.
5. Ensaie a volta: como cortar a entrada, como subir aos poucos, e se essas ferramentas funcionam com o sistema caído.
