# ideia
## Três perguntas moram na palavra "quando"
"Quando isso aconteceu?" pode querer dizer três coisas. **Que horas eram?** É uma pergunta sobre o mundo, e quem responde é um relógio de verdade, com erro. **O que veio primeiro?** É uma pergunta sobre ordem, e pode não ter resposta. **O que pode ter influenciado o quê?** É uma pergunta sobre informação, e quem responde são as mensagens.

Sistemas de um computador só confundem as três sem castigo, porque um relógio responde a todas. Com várias máquinas, elas se separam. Quase todo defeito desta aula nasce de responder à segunda ou à terceira pergunta com a ferramenta da primeira.

## "Aconteceu antes" foi definido sem usar relógio nenhum
Em 1978, Leslie Lamport propôs definir a ordem dos fatos pelo que se consegue observar dentro do sistema [@lamport1978, p. 558-559]. A definição tem três regras.

::: definicao Aconteceu antes
A relação $\to$ é a menor relação entre fatos em que:

1. se $a$ e $b$ são da mesma máquina e $a$ vem antes de $b$, então $a \to b$;
2. se $a$ é o envio de uma mensagem e $b$ é o recebimento dela, então $a \to b$;
3. se $a \to b$ e $b \to c$, então $a \to c$.

Quando nem $a \to b$ nem $b \to a$, os fatos são **simultâneos** e escrevemos $a \parallel b$.
:::

"Simultâneos", aqui, não quer dizer "no mesmo instante". Quer dizer que nenhum dos dois pode ter influenciado o outro. Dois fatos simultâneos podem estar separados por uma hora no relógio da parede, se as máquinas não se falaram nessa hora.

A relação é uma ordem *parcial*: alguns pares ficam sem comparação. Lamport insiste que os problemas aparecem justamente porque as pessoas esquecem isso [@lamport1978, p. 558]. Ele também aponta o parentesco com a relatividade restrita, em que a ordem de dois fatos distantes pode depender de quem observa. Há uma diferença: na física contam os sinais que *poderiam* ter sido enviados, e aqui só os que foram [@lamport1978, p. 559].

```svg alt="Três máquinas em linhas horizontais. Um fato escolhido no meio tem à esquerda uma região azul com tudo que pode tê-lo influenciado, ligada por mensagens, e à direita uma região verde com tudo que ele pode influenciar. Dois fatos cinza, fora das duas regiões, são simultâneos a ele, embora um esteja mais à esquerda e outro mais à direita." legenda="Escolha o fato amarelo. Azul é o passado dele, verde é o futuro, seguindo as setas. Os cinza são simultâneos ao amarelo, mesmo aparecendo antes ou depois no desenho."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M76 50H388M76 124H388M76 198H388" stroke="#475569" stroke-width="2"/><text x="10" y="55" font-size="15" fill="#e6edf3">loja</text><text x="10" y="129" font-size="15" fill="#e6edf3">caixa</text><text x="10" y="203" font-size="15" fill="#e6edf3">estoque</text><path d="M100 50L180 114M130 198L206 134M226 124L300 60M226 124L330 188" stroke="#94a3b8" stroke-width="2.5" fill="none"/><path d="M183 117L171 114L178 105zM209 131L205 143L197 135zM303 57L299 69L291 61zM334 191L321 190L327 181z" fill="#94a3b8"/><circle cx="100" cy="50" r="13" fill="#6aaeff"/><circle cx="130" cy="198" r="13" fill="#6aaeff"/><circle cx="188" cy="124" r="11" fill="#6aaeff"/><circle cx="222" cy="124" r="15" fill="#facc15"/><circle cx="306" cy="50" r="13" fill="#34d399"/><circle cx="340" cy="198" r="13" fill="#34d399"/><circle cx="196" cy="50" r="13" fill="#64748b" stroke="#e6edf3" stroke-width="2" stroke-dasharray="4 3"/><circle cx="256" cy="198" r="13" fill="#64748b" stroke="#e6edf3" stroke-width="2" stroke-dasharray="4 3"/><text x="100" y="28" font-size="15" fill="#6aaeff" text-anchor="middle">passado</text><text x="306" y="28" font-size="15" fill="#34d399" text-anchor="middle">futuro</text><text x="202" y="28" font-size="15" fill="#cbd5e1" text-anchor="middle">simultâneo</text><text x="256" y="234" font-size="15" fill="#cbd5e1" text-anchor="middle">simultâneo</text></svg>
```

## Cada relógio responde a uma pergunta, e o preço muda
Cinco famílias resolvem partes do problema. A tabela mostra o que cada marca *garante*. A seta $\Rightarrow$ se lê "então", e $\Leftrightarrow$ se lê "nos dois sentidos".

| Relógio | Garantia | O que ele não diz | Tamanho |
|---|---|---|---|
| físico (NTP) | hora aproximada | nada certo sobre ordem | um número |
| lógico de Lamport | $a \to b \Rightarrow L(a) < L(b)$ | se dois fatos eram simultâneos | um número |
| vetor | $a \to b \Leftrightarrow V(a) < V(b)$ | que horas eram | um número por máquina |
| híbrido (HLC) | a de Lamport, e perto da hora | se dois fatos eram simultâneos | dois números |
| com intervalo (TrueTime) | a hora real está entre dois limites | nada, se o limite estiver errado | dois números |

As duas primeiras garantias estão em [@lamport1978, p. 560]. A do vetor foi provada para o tempo vetorial [@schwarz1994, teorema 3.3]. A do relógio híbrido vem de [@kulkarni2014, teoremas 1 e 2], e a do intervalo é a promessa da interface do Spanner [@corbett2012, seção 3].

## Uma ideia com várias mães e pais
O artigo de 1978 agradece a Paul Johnson e Robert Thomas pela ideia de ordenar operações com carimbos e pela noção de comportamento anômalo [@lamport1978, p. 565]. A RFC 677, dos dois, já dizia em 1975 que não há como determinar a sequência dos fatos em um sistema distribuído sem uma fonte universal de números, e que "o mais recente" só pode ser aproximado [@johnson1975]. O que Lamport acrescentou foi separar a ordem do tempo, com uma definição que dispensa o relógio.

O vetor também apareceu mais de uma vez. Em 1983, um grupo da UCLA usou vetores de versão para detectar cópias de arquivo que haviam divergido em uma rede dividida [@parker1983]. Em 1988, Mattern argumentou que o tempo de um sistema distribuído não deveria ser uma linha, e sim uma estrutura parcialmente ordenada de vetores, porque o número de Lamport *perde informação* ao pôr em fila fatos que não tinham ordem [@mattern1989, introdução]. Fidge chegou a uma construção equivalente no mesmo período [@kulkarni2014, seção 1].

Vale distinguir os dois parentes, porque a confusão gera defeito. O *relógio* vetorial marca fatos, e cada fato novo avança um contador. O *vetor de versão* marca o estado de um dado, e serve para dizer se uma cópia inclui a outra. Os números se parecem. As perguntas, não.

## Os vizinhos com que esta ideia é confundida
**Causa possível e causa.** $a \to b$ diz que a informação de $a$ *poderia* ter chegado a $b$. Se a máquina leu uma mensagem e a ignorou, a relação vale do mesmo jeito.

**Ordem total e a ordem.** Desempatar números iguais pelo nome da máquina dá uma fila única, igual para todos. Ela é *uma* fila compatível com os fatos, e não a fila em que eles aconteceram. O próprio Lamport a chama de um tanto arbitrária [@lamport1978, p. 564].

**Resolução e exatidão.** Um carimbo com nove casas decimais pode estar errado na segunda. As casas dizem quão fino é o mostrador, e não quão certo está o ponteiro.

**Hora e duração.** Medir quanto algo demorou exige um relógio que nunca anda para trás, chamado monotônico. A hora do dia pode ser corrigida no meio da medida, e a parte da falha mostra o que acontece.

# imagine
## O que as cartas mostram e o que escondem
A regra das cartas é a de Lamport, sem tirar nem pôr: um número maior que o de qualquer carta lida ou escrita. A analogia acerta também em um detalhe fino: a data continua errada, e isso deixou de importar para a conversa.

Ela esconde três coisas. A primeira é a carta que *não* foi trocada. Se Nina escreve o número 7 e Otto escreve o número 4 para outra pessoa, o 4 não veio antes do 7. Os números de duas conversas separadas podem ser comparados, e a comparação não quer dizer nada.

A segunda é o telefone. Se Nina liga para Otto e conta o que escreveu, a influência passou por fora das cartas, e nenhum número a registrou. Lamport usou quase esse exemplo: uma pessoa faz um pedido em um computador, telefona para um amigo em outra cidade, e o pedido do amigo sai com número menor [@lamport1978, p. 562].

A terceira é a pessoa que se esconde no correio. Quem numera confia que todos seguem a regra. Uma máquina que envie o número um bilhão empurra o contador de todo mundo para cima, para sempre.

# preveja
## Cinco intuições que a produção desmente
**"O tempo não anda para trás."** À meia-noite UTC de 1º de janeiro de 2017, um segundo extra foi acrescentado à hora oficial. No serviço de DNS da Cloudflare, uma diferença entre dois horários saiu negativa, e um programa que nunca previra isso parou em algumas máquinas. No pico, cerca de 0,2% das consultas foram afetadas [@grahamcumming2017]. O autor do relato resume a causa como a crença de que o tempo não pode retroceder.

**"O erro é pequeno, então não importa."** O erro importa em relação à distância entre os fatos. Um erro de 10 ms é irrelevante entre dois pedidos separados por um minuto e decisivo entre dois separados por 2 ms. A próxima parte põe números nisso.

**"Sincronizar uma vez resolve."** Um cristal comum adianta ou atrasa sem parar. Uma equipe que mediu servidores encontrou diferenças típicas de 5 a 10 microssegundos por segundo entre pares, com casos de 30 [@geng2018]. A 30 microssegundos por segundo, dois relógios acertados ao meio-dia estão 1 ms separados 33 segundos depois, e 2,6 segundos no dia seguinte.

**"Número menor quer dizer antes."** A marca de Lamport só vale em um sentido. O par $(2,0)$ e $(0,1)$ do desafio mostra dois fatos que nunca se conheceram e que ganham os números 2 e 1.

**"Se o banco usa NTP, a ordem está garantida."** A RFC do NTP descreve um protocolo que estima o deslocamento e acompanha uma medida do erro máximo [@mills2010, seção 4]. Ele nunca promete erro zero. Quem recebe só a hora, sem o limite do erro, perdeu a informação de que precisava.

::: exemplo Um palpite antes da conta
Dois servidores têm relógios com erro de até 10 ms para mais ou para menos, e qualquer erro nessa faixa é igualmente provável. Um fato acontece no primeiro e, 5 ms depois, outro acontece no segundo. Em quantos casos, de cada cem, os carimbos saem trocados? Muita gente responde "poucos". Anote o seu número.
:::
# rodar
## A chance de trocar a ordem depende da distância entre os fatos
Sejam $\Delta$ o intervalo real entre dois fatos e $\varepsilon$ o erro máximo de cada relógio. Suponha erros independentes e uniformes entre $-\varepsilon$ e $\varepsilon$. Os carimbos saem trocados quando o erro do primeiro supera o do segundo em mais de $\Delta$. No quadrado de lado $2\varepsilon$ dos pares de erros, essa região é um triângulo de lado $2\varepsilon - \Delta$. A chance é a razão entre as áreas:

$$ \Pr[\text{trocados}] = \frac{(2\varepsilon - \Delta)^2 / 2}{(2\varepsilon)^2} = \frac{1}{2}\left(1 - \frac{\Delta}{2\varepsilon}\right)^2, \qquad 0 \le \Delta \le 2\varepsilon $$

A partir de $\Delta = 2\varepsilon$ a chance é zero. Esse número, *duas vezes o erro*, volta no resto da aula.

```python rodar
import random


def trocados(distancia, erro, sorteio, vezes=200_000):
    """Fração das vezes em que o segundo fato recebe hora menor que o primeiro."""
    ruins = 0
    for _ in range(vezes):
        primeiro = sorteio.uniform(-erro, erro)
        segundo = distancia + sorteio.uniform(-erro, erro)
        ruins += segundo < primeiro
    return ruins / vezes


sorteio = random.Random(14)
for distancia in (0, 2, 5, 10, 15, 20):
    formula = max(0, 1 - distancia / 20) ** 2 / 2
    print(
        f"{distancia:2} ms de distância: fórmula {formula:.3f}, simulação {trocados(distancia, 10, sorteio):.3f}"
    )
```

A 5 ms de distância, 28 em cada cem pares saem trocados. É a resposta do palpite. Com fatos colados, metade: o relógio vira cara ou coroa.

O modelo é otimista em um ponto e pessimista em outro. É pessimista porque os erros reais se concentram perto de zero. É otimista porque o erro de um relógio não é sorteado a cada fato: ele *persiste*. Se a máquina A está 8 ms adiantada, ela estará adiantada em todos os fatos do próximo minuto, e as trocas virão em sequência, sempre a favor da mesma máquina.

## Como um computador acerta o relógio pela rede, e onde a conta falha
O NTP estima a diferença entre dois relógios com quatro horários. O cliente envia em $T_1$; o servidor recebe em $T_2$ e responde em $T_3$, pelo relógio dele; o cliente recebe em $T_4$. As contas são:

$$ \theta = \frac{(T_2 - T_1) + (T_3 - T_4)}{2} \qquad\qquad \delta = (T_4 - T_1) - (T_3 - T_2) $$

$\theta$ é o deslocamento estimado, e $\delta$ é o tempo de viagem, ida e volta. A estimativa supõe que a ida e a volta demoram o mesmo.

::: teorema O erro cabe em meia viagem
Se os relógios andam no mesmo ritmo durante a troca, o deslocamento verdadeiro está entre $\theta - \delta/2$ e $\theta + \delta/2$. O resultado está em [@mills1991]; a demonstração a seguir é da aula.
:::

::: demonstracao
Sejam $x \ge 0$ o tempo de ida, $y \ge 0$ o de volta e $\theta^*$ o deslocamento verdadeiro. Então $T_2 - T_1 = x + \theta^*$ e $T_4 - T_3 = y - \theta^*$. Substituindo, $\theta = \theta^* + (x - y)/2$ e $\delta = x + y$. Como $x$ e $y$ não são negativos, $\lvert x - y \rvert \le x + y = \delta$. Logo $\lvert \theta - \theta^* \rvert \le \delta/2$. $\blacksquare$
:::

```svg alt="Dois relógios em linhas verticais. A mensagem de ida do cliente ao servidor é longa e inclinada; a de volta é curta. Os quatro horários estão marcados. Uma barra embaixo mostra que a estimativa supõe o meio da viagem e que o valor verdadeiro está em algum ponto da faixa de meia viagem para cada lado." legenda="A ida demorou mais que a volta, e o cliente não tem como saber. Ele supõe o meio e erra por metade da diferença. A faixa verde é o que ele pode garantir."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="70" y="28" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">cliente</text><text x="300" y="28" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">servidor</text><path d="M70 40V214" stroke="#6aaeff" stroke-width="3"/><path d="M300 40V214" stroke="#facc15" stroke-width="3"/><path d="M70 54L292 146" stroke="#f472b6" stroke-width="3"/><path d="M299 149L286 149L290 139z" fill="#f472b6"/><path d="M300 168L78 194" stroke="#34d399" stroke-width="3"/><path d="M71 195L82 188L83 199z" fill="#34d399"/><circle cx="70" cy="54" r="6" fill="#e6edf3"/><circle cx="300" cy="150" r="6" fill="#e6edf3"/><circle cx="300" cy="168" r="6" fill="#e6edf3"/><circle cx="70" cy="195" r="6" fill="#e6edf3"/><text x="40" y="59" font-size="16" fill="#e6edf3" text-anchor="middle">T1</text><text x="330" y="150" font-size="16" fill="#e6edf3" text-anchor="middle">T2</text><text x="330" y="176" font-size="16" fill="#e6edf3" text-anchor="middle">T3</text><text x="40" y="200" font-size="16" fill="#e6edf3" text-anchor="middle">T4</text><text x="200" y="86" font-size="15" fill="#f472b6">ida lenta</text><text x="130" y="176" font-size="15" fill="#34d399">volta rápida</text><rect x="70" y="238" width="230" height="16" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><circle cx="185" cy="246" r="8" fill="#e6edf3"/><circle cx="116" cy="246" r="8" fill="#fb8b8b"/><text x="196" y="282" font-size="15" fill="#e6edf3" text-anchor="middle">estimado</text><text x="104" y="282" font-size="15" fill="#fb8b8b" text-anchor="middle">verdade</text></svg>
```

No programa, o servidor está sempre 25 ms à frente e a viagem total é sempre de 40 ms ou menos. Só muda a divisão entre ida e volta.

```python rodar
def trocar(desvio, ida, volta, trabalho=1):
    """Tempos em ms. O relógio de quem pergunta marca a hora real; o outro está `desvio` à frente."""
    t1 = 0
    t2 = ida + desvio
    t3 = t2 + trabalho
    t4 = ida + trabalho + volta
    estimado = ((t2 - t1) + (t3 - t4)) / 2
    viagem = (t4 - t1) - (t3 - t2)
    return estimado, viagem


for ida, volta in ((10, 10), (30, 10), (4, 36), (0, 40)):
    estimado, viagem = trocar(25, ida, volta)
    print(
        f"ida {ida:2}, volta {volta:2}: estimou {estimado:4.0f}, errou {estimado - 25:4.0f},",
        f"garantia: entre {estimado - viagem / 2:.0f} e {estimado + viagem / 2:.0f}",
    )
```

Nas três últimas linhas a viagem total é a mesma, e o erro vai de $+10$ a $-20$. *Nada nos quatro números permite distinguir os casos.* O valor verdadeiro, 25, está dentro da garantia em todos, e na última linha está bem na borda.

Isso tem uma consequência de segurança. A norma que autentica o NTP avisa que um atacante no caminho pode atrasar só um dos lados sem tocar no conteúdo, e que criptografia não resolve. O estrago fica limitado à metade da viagem [@franke2020, seção 8.6]. O teorema acima é a razão desse limite.

## Os erros medidos variam mais de mil vezes
| Cenário | Erro ou incerteza | Fonte |
|---|---|---|
| NTP pela internet | dezenas de ms; 100 ms ou mais com rotas assimétricas | [@kulkarni2014, seção 1] |
| servidores web do Facebook, 12 dias de agosto | 35 ms no percentil 99,9 | [@lu2015] |
| TrueTime no Spanner, 2012 | de 1 a 7 ms, 4 ms na maior parte do tempo | [@corbett2012, seção 3] |
| Huygens, em bancada | dezenas de ns | [@geng2018] |
| Sundial, com falhas injetadas | cerca de 100 ns de limite | [@li2020] |

As linhas não medem a mesma coisa. A do Facebook é um desvio observado. A do TrueTime é um *limite* que o sistema promete não ultrapassar. As duas últimas vêm de ambientes controlados, relatadas por quem construiu os sistemas. Comparar o desvio típico de um com o limite de outro é um erro comum em apresentações de produto.

# linhas
## Por que a regra do maior mais um funciona
A regra da linha 6 do programa cabe em uma expressão: o número novo é o maior entre o próprio e o recebido, mais um. Provar que ela funciona leva poucas linhas, e o que ela *não* prova importa mais.

::: teorema Condição do relógio (Lamport, 1978)
Se cada máquina soma 1 a cada fato e, ao receber uma mensagem, parte do maior número entre o seu e o recebido, então $a \to b$ implica $L(a) < L(b)$ [@lamport1978, p. 560].
:::

::: demonstracao
Siga as três regras da definição. (1) Na mesma máquina, cada fato recebe um número maior que o anterior. (2) O recebimento parte de um número maior ou igual ao que veio na mensagem e soma 1, então supera o do envio. (3) Se $L(a) < L(b)$ e $L(b) < L(c)$, então $L(a) < L(c)$. Como toda relação $a \to b$ se monta com passos (1) e (2) encadeados por (3), a desigualdade vale sempre. $\blacksquare$
:::

A volta é falsa, e não por descuido. Se $L(a) < L(b)$ garantisse $a \to b$, dois fatos simultâneos teriam de receber sempre o mesmo número. Com três fatos isso já falha: se $a \to b$ e $c$ é simultâneo aos dois, $c$ teria o número de $a$ e o número de $b$, que são diferentes. Um número só não guarda uma ordem com buracos.

## Da marca à fila única: saber quando é seguro agir
Lamport não parou na marca. Ele mostrou como várias cópias podem executar os mesmos comandos na mesma ordem, sem chefe [@lamport1978, p. 561-562]. Cada comando leva a marca e o nome da máquina, que desempata. A dificuldade é outra: ao ver o comando de marca 5, como saber que não há um de marca 4 a caminho?

::: teorema A regra de espera
Suponha que as mensagens entre cada par de máquinas chegam na ordem em que saíram e que toda máquina envia seus comandos a todas. Se uma cópia já recebeu, de cada uma das outras máquinas, alguma mensagem com marca maior ou igual a $T$, então nenhum comando alheio com marca menor que $T$ ainda está por chegar.
:::

::: demonstracao
Suponha que um comando de marca $t < T$, vindo da máquina $j$, ainda não tenha chegado. A cópia já recebeu de $j$ uma mensagem de marca $u \ge T > t$. Na máquina $j$ as marcas só crescem, então o comando saiu antes da mensagem de marca $u$. Como as mensagens de $j$ chegam na ordem de saída, ele teria chegado antes. Contradição. $\blacksquare$
:::

O programa entrega as mesmas mensagens a três cópias em ordens diferentes. As mensagens sem comando só avisam até onde cada máquina já contou.

```python rodar
class Copia:
    def __init__(self, nome, todas):
        self.nome, self.fila, self.ouvido, self.feitos = nome, [], {n: 0 for n in todas}, []

    def receber(self, marca, de, comando=None):
        self.ouvido[de] = marca
        if comando:
            self.fila.append((marca, de, comando))

    def agir(self):
        while self.fila:
            marca, de, comando = min(self.fila)
            if any(ouvida < marca for outra, ouvida in self.ouvido.items() if outra != de):
                return
            self.fila.remove((marca, de, comando))
            self.feitos.append(comando)


todas = ["A", "B", "C"]
mensagens = {
    "A": [(1, "reservar 5"), (4, None)],
    "B": [(2, "cancelar"), (5, None)],
    "C": [(3, "reservar 2"), (6, None)],
}
chegadas = {"A": "ABCABC", "B": "CBACBA", "C": "BBAACC"}
for nome, ordem in chegadas.items():
    copia, proxima = Copia(nome, todas), {n: 0 for n in todas}
    for de in ordem:
        marca, comando = mensagens[de][proxima[de]]
        proxima[de] += 1
        copia.receber(marca, de, comando)
        copia.agir()
    print(
        "cópia",
        nome,
        "| chegou:",
        " ".join(ordem),
        "| executou:",
        copia.feitos,
        "| esperando:",
        len(copia.fila),
    )

muda = Copia("A", todas)
for de, marca, comando in (("A", 1, "reservar 5"), ("B", 2, "cancelar"), ("B", 5, None)):
    muda.receber(marca, de, comando)
    muda.agir()
print("C em silêncio | executou:", muda.feitos, "| esperando:", len(muda.fila))
```

As três executaram a mesma lista. É a semente do que hoje se chama replicação por máquina de estados.

A última linha mostra o preço. Com uma máquina calada, ninguém executa nada, nem o que já chegou. O artigo reconhece isso com todas as letras: a falha de uma máquina para o sistema, e sem tempo físico não há como distinguir uma máquina parada de uma lenta [@lamport1978, p. 562]. Trocar "ouvi de todas" por "ouvi da maioria" é a passagem para os protocolos da aula de quórum e consenso.

## O vetor guarda tudo, e a prova mostra por quê
Cada máquina $i$ mantém um vetor $V$ com um contador por máquina. A cada fato próprio, soma 1 em $V[i]$. Ao receber uma mensagem com vetor $W$, primeiro troca cada posição pelo maior entre $V$ e $W$ e depois soma 1 em $V[i]$. Escrevemos $V \le W$ quando nenhuma posição de $V$ supera a de $W$, e $V < W$ quando, além disso, os vetores são diferentes.

::: teorema O vetor caracteriza a relação
$a \to b$ se, e somente se, $V(a) < V(b)$. O resultado está em [@mattern1989] e em [@schwarz1994, teorema 3.3]; a demonstração a seguir é da aula.
:::

::: demonstracao
O ponto central é o significado de cada posição: $V(b)[i]$ é a *quantidade de fatos da máquina $i$ que chegaram ao conhecimento de $b$*, contando o próprio $b$ se ele é da máquina $i$. Isso vale no início e é mantido pelas duas regras, porque quem conhece o quinto fato de uma máquina conhece os quatro anteriores.

**Ida.** Se $a \to b$, tudo que $a$ conhece chegou a $b$. Nenhuma posição diminui, então $V(a) \le V(b)$. E $b$ conhece ao menos um fato a mais, ele próprio, então os vetores são diferentes.

**Volta.** Suponha $V(a) < V(b)$, com $a$ sendo o $k$-ésimo fato da máquina $i$. Então $V(a)[i] = k$, e $V(b)[i] \ge k$. Logo $b$ conhece ao menos $k$ fatos da máquina $i$, entre eles o $k$-ésimo, que é $a$. Conhecer $a$ significa $a = b$ ou $a \to b$. Os vetores são diferentes, então $a \to b$. $\blacksquare$
:::

A volta da prova traz um atalho: sabendo de que máquina veio $a$, uma única posição responde à pergunta. É o lema 3.4 de [@schwarz1994].

## Não existe vetor mais curto que sirva sempre
Um contador por máquina incomoda quando há milhares delas. Dá para comprimir? Charron-Bost tratou do tamanho dos relógios lógicos em 1991 [@charronbost1991]. O resultado, como Schwarz e Mattern o apresentam, é que para todo $N$ existe uma execução com $N$ máquinas em que nenhum vetor com menos de $N$ números reais caracteriza a relação [@schwarz1994, seção 4.3].

A prova é bonita e cabe em um exercício, na parte "agora é com você". Aqui fica a consequência. Quem anuncia causalidade completa com marca de tamanho fixo está abrindo mão de alguma coisa: ou aceita erros, ou supõe algo sobre o sistema, como relógios sincronizados ou poucas máquinas ativas. Vale perguntar qual.

## O relógio híbrido: a hora e a causa em 64 bits
O número de Lamport não conversa com o calendário. "Como estava o estoque às 10h?" não tem resposta nele. Kulkarni e colegas juntaram os dois mundos em 2014 [@kulkarni2014]. Cada marca tem duas partes. $l$ é a maior hora física de que se tem notícia. $c$ é um contador que só entra em cena quando $l$ não consegue avançar.

::: experimento O caso da cooperativa com relógio híbrido
O estoque continua 5 segundos atrasado. Compare a marca com a hora real, que só nós conhecemos.

```python rodar
class Hibrido:
    def __init__(self, desvio):
        self.desvio, self.l, self.c = desvio, 0, 0

    def marcar(self, real, recebida=(0, -1)):
        fisico, antes = real + self.desvio, self.l
        lm, cm = recebida
        self.l = max(antes, lm, fisico)
        if self.l == antes == lm:
            self.c = max(self.c, cm) + 1
        elif self.l == antes:
            self.c += 1
        elif self.l == lm:
            self.c = cm + 1
        else:
            self.c = 0
        return self.l, self.c


loja, estoque = Hibrido(0), Hibrido(-5)
pedido = loja.marcar(100)
separacao = estoque.marcar(102, pedido)
envio = estoque.marcar(104)
conferido = estoque.marcar(109)
for fato, real, marca in (
    ("pedido", 100, pedido),
    ("separação", 102, separacao),
    ("envio", 104, envio),
    ("conferido", 109, conferido),
):
    print(f"{fato:10} hora real {real}, marca {marca}, distância da hora real {marca[0] - real:+}")
print("em ordem:", pedido < separacao < envio < conferido)
```
:::

O relógio do estoque marcava 97 na separação. A marca saiu $(100, 1)$, porque o pedido trouxe a notícia de que 100 já tinha chegado. Quando o relógio local passou de 100, a marca voltou a segui-lo, e o contador zerou.

::: teorema A marca híbrida fica perto da hora
Se os relógios físicos diferem entre si em no máximo $\varepsilon$, então, para todo fato $f$, $0 \le l(f) - \mathrm{pt}(f) \le \varepsilon$, em que $\mathrm{pt}(f)$ é a hora física local [@kulkarni2014, teorema 2 e corolário 1].
:::

::: demonstracao
O algoritmo sempre toma um máximo que inclui $\mathrm{pt}(f)$, então $l(f) \ge \mathrm{pt}(f)$. Para o outro lado, $l(f)$ é a hora física de algum fato $g$ com $g = f$ ou $g \to f$, porque o máximo só copia horas que chegaram por mensagens. No instante real em que $g$ ocorreu, o relógio de $f$ marcava pelo menos $\mathrm{pt}(g) - \varepsilon$, e de lá para cá só avançou. Logo $\mathrm{pt}(f) \ge l(f) - \varepsilon$. $\blacksquare$
:::

A prova usa que o relógio local não anda para trás. O artigo trata o caso contrário com um limite: mensagens com hora muito à frente são ignoradas e registradas para inspeção [@kulkarni2014, seção 4]. É a defesa contra a máquina que manda o número um bilhão.

Nos testes dos autores em uma nuvem, com até 16 máquinas trocando mensagens sem pausa, o contador não passou de 9 [@kulkarni2014, seção 5.1]. Por isso as duas partes cabem em 64 bits.

O híbrido herda os dois limites de Lamport: não revela simultaneidade nem enxerga o telefonema.

## Esperar a dúvida passar
O telefonema só se resolve com relógios físicos bons e com o tamanho da dúvida à mostra. É a ideia do TrueTime: a função que informa a hora devolve um intervalo que contém a hora real [@corbett2012, seção 3]. Para gravar, o banco escolhe como carimbo o limite *superior* do intervalo e só mostra o resultado quando o limite *inferior* tiver passado do carimbo.

::: teorema A espera garante a ordem do mundo
Se os intervalos sempre contêm a hora real, e a transação 2 começa depois de a transação 1 ficar visível, então o carimbo da 1 é menor que o da 2 [@corbett2012, seção 4.1.2].
:::

::: demonstracao
Seja $t_1$ o instante real em que a 1 fica visível e $s_1$ o carimbo dela. A regra de espera exige que o limite inferior tenha passado de $s_1$, e a hora real nunca está abaixo do limite inferior. Logo $s_1 < t_1$. A transação 2 começa em $t_2 \ge t_1$ e escolhe o limite superior, que nunca está abaixo da hora real. Logo $s_2 \ge t_2$. Juntando: $s_1 < t_1 \le t_2 \le s_2$. $\blacksquare$
:::

```svg alt="Linha do tempo real. A transação 1 pega como carimbo o limite superior do intervalo de dúvida e fica escondida enquanto o intervalo inteiro não passa do carimbo. Quando aparece, a transação 2 começa e recebe um carimbo à direita." legenda="A faixa amarela é a dúvida do relógio. O carimbo s1 é a borda direita. A transação só aparece quando a borda esquerda passa de s1; por isso tudo que vem depois ganha carimbo maior."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M14 206H388" stroke="#94a3b8" stroke-width="2"/><path d="M390 206L379 200L379 212z" fill="#94a3b8"/><text x="386" y="234" font-size="15" fill="#a9b7c6" text-anchor="end">hora real</text><rect x="30" y="46" width="110" height="26" rx="6" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="85" y="64" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">dúvida</text><rect x="146" y="92" width="110" height="26" rx="6" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="201" y="110" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">dúvida</text><path d="M140 34V206" stroke="#6aaeff" stroke-width="3" stroke-dasharray="6 5"/><text x="140" y="26" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">carimbo s1</text><rect x="85" y="146" width="116" height="26" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="143" y="164" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">espera</text><rect x="203" y="146" width="96" height="26" rx="6" fill="#34d399"/><text x="251" y="164" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">1 aparece</text><circle cx="330" cy="206" r="9" fill="#c084fc"/><text x="330" y="190" font-size="16" fill="#c084fc" text-anchor="middle" font-weight="700">s2</text><circle cx="140" cy="206" r="9" fill="#6aaeff"/></svg>
```

O programa testa todos os pares de erros possíveis, com e sem a espera. Empate conta como fora de ordem.

```python rodar
from itertools import product


def invertidas(erro, espera):
    """Todos os pares de erros possíveis, em ms inteiros. A segunda começa logo após a primeira aparecer."""
    ruins, total = 0, 0
    for e1, e2 in product(range(-erro, erro + 1), repeat=2):
        inicio = 1000
        s1 = inicio + e1 + erro
        aparece = inicio
        if espera:
            while aparece + e1 - erro <= s1:
                aparece += 1
        s2 = aparece + e2 + erro
        total += 1
        ruins += s2 <= s1
    return ruins, total, aparece - inicio


for erro in (1, 4, 7):
    for espera in (False, True):
        ruins, total, atraso = invertidas(erro, espera)
        print(
            f"erro de até {erro} ms, espera {espera}: {ruins} de {total} pares fora de ordem, atraso {atraso} ms"
        )
```

O atraso é o dobro do erro, mais o milissegundo que falta para passar. É o mesmo $2\varepsilon$ da chance de troca. A espera compra ordem com latência, a troca da aula anterior, e o preço é proporcional à qualidade do relógio. No Spanner, ela costuma correr ao mesmo tempo que a conversa entre as cópias, e por isso pesa menos do que parece [@corbett2012, seção 4.2.1].

Toda a prova se apoia em cinco palavras: "sempre contêm a hora real". Se um relógio fugir do limite, nada falha com barulho. A ordem apenas deixa de ser garantida.

## Existe um piso para a sincronização
Dá para reduzir a dúvida até zero com um algoritmo melhor? Não, se o atraso da rede varia. O problema foi estudado por Lundelius e Lynch em 1984 [@lundelius1984]. O caso de duas máquinas mostra o motivo, e a técnica de "deslocar" execuções reaparece nas provas sobre o custo da consistência [@attiyawelch1994].

::: teorema Duas máquinas não se acertam melhor que metade da incerteza
Suponha relógios perfeitos no ritmo, com deslocamento desconhecido, e mensagens que demoram entre $d-u$ e $d$. Nenhum algoritmo garante que, ao final, os dois relógios ajustados difiram menos que $u/2$.
:::

::: demonstracao
Considere a execução A: as mensagens de 1 para 2 demoram $d$, e as de 2 para 1 demoram $d-u$. Agora adiante todos os fatos da máquina 2 em $u$ no tempo real, e faça o relógio dela marcar as mesmas horas de antes nesses fatos. Na execução B resultante, as mensagens de 1 para 2 demoram $d-u$ e as de 2 para 1 demoram $d$, dentro do permitido.

Cada máquina vê, em seu relógio, exatamente a mesma sequência nas duas execuções. Portanto faz o mesmo ajuste. Mas, em B, o relógio da máquina 2 está $u$ à frente do que estava em A no mesmo instante real. A diferença entre os relógios ajustados, que era $D$ em A, é $D + u$ em B. Se as duas fossem menores que $u/2$ em tamanho, a distância entre elas seria menor que $u$, e ela é igual a $u$. $\blacksquare$
:::

É de novo o argumento dos dois mundos da aula anterior. O que limita a sincronização é a *incerteza* do atraso, e não o atraso. Uma fibra longa e estável sincroniza melhor que uma rede curta e congestionada. Por isso os sistemas mais precisos marcam a hora na placa de rede e jogam fora as medidas que pegaram fila [@geng2018].
# quebre
## "Última escrita vence" perde dados em silêncio
O defeito da aula é uma regra de muitos bancos, e não um erro de iniciante. A documentação do Cassandra conta que o Dynamo original usava vetores para reconciliar gravações e que o Cassandra adotou um modelo mais direto: cada mudança leva um carimbo de tempo, e a mais recente ganha [@cassandra2026].

A regra tem uma virtude real: as cópias sempre convergem, porque todas escolhem a mesma vencedora. O que ela não promete é que a vencedora seja a última. A fórmula da chance de troca diz quando isso pesa. Se duas correções do mesmo dado chegam a máquinas diferentes com menos de $2\varepsilon$ entre elas, uma parte se perde. Se chegam com minutos de distância e os relógios estão sincronizados, o risco some, até o dia em que uma máquina perde a sincronização.

Três perguntas ajudam a decidir se dá para conviver com ela. O dado é substituído inteiro, como um endereço, ou acumula, como um saldo? Quem perde a gravação fica sabendo? O carimbo vem do servidor ou do aparelho da pessoa, cujo relógio ninguém vigia?

## Um identificador com hora dentro ordena quase tudo
Muitos sistemas trocaram identificadores aleatórios por outros que começam com a hora, como o UUID versão 7, de 2024: os primeiros 48 bits são os milissegundos desde 1970, e o resto é acaso ou contador [@davis2024, seção 5.7]. A vantagem é concreta. Registros criados em sequência ficam juntos no índice do banco.

O engano é usar esse identificador para decidir ordem. Entre máquinas, ele carrega o erro dos relógios, com a mesma chance de troca calculada antes. Dentro de uma máquina, a norma precisa pedir cuidado: quem gera deve conferir se o novo é maior que o anterior, porque o relógio pode recuar, e o contador pode dar a volta [@davis2024, seção 6.2].

Uma regra prática desta aula: *identificador com hora serve para guardar perto o que nasceu perto*. Para dizer o que veio antes, use a versão do dado ou a sequência de quem grava.

## Um segundo a mais derrubou uma conta de subtrair
No caso da Cloudflare, o serviço media quanto cada servidor de nomes demorava, para preferir os mais rápidos. A linguagem usada na época não oferecia um relógio monotônico, e a medida era a diferença entre duas horas do dia. Com o segundo extra, a diferença ficou negativa. O valor foi guardado, entrou no sorteio com pesos e chegou a uma função que não aceita número negativo [@grahamcumming2017].

O programa abaixo imita o mecanismo, com valores inventados. O segundo servidor respondeu em 30 ms, mas o relógio recuou um segundo no meio.

```python rodar
leituras = [("servidor 1", 1000.000, 1000.030), ("servidor 2", 1000.990, 1000.020)]


def nota(inicio, fim):
    return 1 / (fim - inicio)


for nome, inicio, fim in leituras:
    print(nome, "demorou", round(fim - inicio, 3), "s, nota", round(nota(inicio, fim), 1))
notas = {nome: nota(inicio, fim) for nome, inicio, fim in leituras}
print("soma dos pesos:", round(sum(notas.values()), 1))
print("algum peso negativo:", min(notas.values()) < 0)
```

Repare onde o defeito aparece. A conta com o tempo não falhou: devolveu $-0{,}97$ e seguiu. O erro estourou longe dali, em um sorteio que não tem nada a ver com relógio. O primeiro conserto da empresa foi descartar medidas negativas. O conserto de raiz é medir duração com relógio monotônico, como `time.monotonic()` em Python.

## Quem suaviza o segundo extra também pode errar
Uma saída para o segundo extra é espalhá-lo. O Google recomenda 24 horas, de meio-dia a meio-dia UTC, em que cada segundo dura um pouco mais, uma mudança de cerca de 11,6 partes por milhão [@googlesmear]. Nenhum relógio recua.

O problema é misturar. Em junho de 2015, parte dos servidores públicos de hora suavizou e parte não. Máquinas com quatro fontes, duas de cada tipo, ficaram sem maioria e não conseguiam decidir que horas eram [@reilly2019, seção 3.2]. Cada fonte, sozinha, fazia sentido. A recomendação da mesma norma é usar ao menos quatro fontes independentes e *vigiar* se elas concordam.

O futuro do segundo extra está decidido em linhas gerais. Em 2022, a Conferência Geral de Pesos e Medidas resolveu que a diferença tolerada entre a hora atômica e a rotação da Terra vai aumentar até 2035, com um novo limite que garanta a continuidade do UTC por pelo menos um século [@cgpm2022]. Sistemas escritos hoje ainda precisam conviver com a regra atual.

## A hora também é alvo de ataque
Malhotra e colegas mostraram em 2016 que um atacante na rede podia mudar a hora de clientes NTP sem autenticação, e que um atacante fora do caminho podia, em certas condições, impedir a sincronização com pouquíssimos pacotes [@malhotra2016]. O motivo de alguém querer isso está no mesmo artigo: um computador levado ao passado volta a aceitar certificados que já foram revogados.

A resposta de 2020 foi o NTS, que autentica as mensagens de hora [@franke2020]. Como vimos, ele não impede o atraso proposital. Para o arquiteto, a lição é pôr a hora na lista de dependências de segurança. Expiração de sessão, validade de certificado, prazo de trava e carimbo de auditoria confiam nela.

## Quando a diferença entre dois relógios vira acusação
A hora também serve para apontar o dedo. A empresa de trens, as pessoas e os números desta cena são fictícios.

Jurema conduz trens há onze anos. Recebeu uma carta: "partida sem autorização, conforme registros". O anexo tem duas linhas, em ordem de horário.

| Hora | Origem | Fato |
|---|---|---|
| 07:42:10,3 | computador do trem | partida |
| 07:42:12,1 | centro de controle | autorização 8817 emitida |

Partiu 1,8 segundo antes de poder. Ela diz que esperou, como sempre.

Percival, da segurança, assinou a carta e não é um perseguidor. No ano anterior houve três partidas sem autorização de verdade. Se ele fechar um caso desses sem agir e acontecer um acidente, é o nome dele que estará na pasta. Ilka montou o relatório. Pediram "os eventos em ordem", e ela ordenou pela coluna de hora, que era a que havia.

### O registro também depõe a favor dela
Ilka voltou aos dados quando soube para que o relatório tinha sido usado. O relógio do trem é acertado no pátio, de madrugada, e pode errar 3 segundos. O do centro erra 0,2. Com 3,2 segundos de dúvida somada, uma diferença de 1,8 **não diz** quem veio antes.

Dava para saber mais. O centro manda mensagens, e o trem anota quando cada uma chega. Nenhuma chega antes de sair. Se os registros dizem o contrário, o relógio do trem está atrasado em pelo menos aquele tanto. O programa usa cinco mensagens daquela manhã, em segundos depois das 7h42.

```python rodar
mensagens = [(3.0, 1.2), (12.1, 9.8), (21.4, 18.8), (30.9, 28.7), (44.0, 41.5)]

atraso = max(saiu - chegou for saiu, chegou in mensagens)
partida, autorizacao = 10.3, 12.1
print(f"relógio do trem atrasado em pelo menos {atraso:.1f} s")
print(f"partida, no mínimo: {partida + atraso:.1f} s")
print(f"autorização: {autorizacao:.1f} s")
print(f"folga: {partida + atraso - autorizacao:.1f} s")
```

A partida aconteceu, no mínimo, 0,8 segundo **depois** da autorização. A conta supõe que o atraso do relógio não mudou dentro daquele minuto, o que é razoável para um cristal e precisa estar escrito. A segunda mensagem da lista é a própria 8817. O computador do trem anotou a chegada dela às 07:42:09,8 e a partida às 07:42:10,3. No relógio que registrou as duas coisas, a ordem sempre esteve certa. Só a mistura com o outro relógio a inverteu.

### Uma presunção que já custou caro
Peter Ladkin, Bev Littlewood, Harold Thimbleby e Martyn Thomas examinaram uma regra dos tribunais ingleses: na falta de prova contrária, presume-se que o computador funcionava. Eles a consideram incompatível com o que se sabe sobre programas. Um dos casos que contam é o de duas enfermeiras acusadas de falsificar anotações, porque estas não batiam com o sistema. O julgamento desabou três anos depois, quando um técnico do fabricante admitiu a causa da diferença [@ladkin2020, p. 4].

O texto é um argumento de especialistas em programas, sobre a lei inglesa, e não um levantamento de quantos registros erram. Também seria um engano concluir o oposto, que registro não vale nada: foi com registros que Ilka defendeu Jurema. O que muda é a pergunta. Em vez de "o que diz o sistema?", pergunte "qual relógio, com que erro, comparado com qual?".

### Corrigir um caso ou abrir os quatorze
Percival poderia retirar a carta em silêncio. Ilka trouxe o resto: em dois anos, 14 advertências usaram o mesmo relatório. Em cinco, a diferença era menor que 3,2 segundos. Em duas, passava de 40, e nenhuma dúvida de relógio as explica.

Rever as cinco tinha preço. A empresa admitiria por escrito que puniu sem prova. As duas partidas perigosas seriam contestadas junto, com a frase "o relógio de vocês não presta". O setor jurídico entrou antes da primeira carta, porque punição no trabalho tem regra e canal próprios, e esta aula não os ensina.

Reabriram as cinco. O relatório ganhou uma coluna de incerteza e um terceiro resultado possível, "ordem não determinada". Percival perdeu algo real: haverá casos em que ele vai desconfiar e não poderá agir. Em troca, quando a diferença for de 40 segundos, a palavra dele vai pesar mais.

::: exercicio Escreva a linha do relatório
O crachá de Tomé abriu a sala às 22:04:31. O alarme registrou "porta forçada" às 22:04:29. São dois sistemas, cada um com erro de até 2 segundos. Alguém escreveu: "Tomé forçou a porta e depois passou o crachá". Reescreva em até quatro frases.
:::
::: solucao
Uma versão: "Há dois registros com 2 segundos de diferença: alarme às 22:04:29 e crachá às 22:04:31. Os relógios podem discordar em até 4 segundos, então a ordem não pode ser determinada por eles. Os registros também não dizem quem forçou a porta. Para saber, faltam a câmera do corredor e a conversa com Tomé, que ainda não foi ouvido."

**Correção, de 0 a 5.** Soma os dois erros e compara com a diferença (2). Escreve "não determinada", sem trocar por "provavelmente" (1). Separa o que o registro mostra de quem fez (1). Diz que prova resolveria, e inclui ouvir a pessoa (1).
:::

**Um degrau acima.** Uma principal nota que o relatório foi feito para acompanhar a operação e virou prova sem que ninguém mudasse a precisão dele. Ela escreve no cabeçalho para que ele **não** serve. Uma diretora olha o pedido que fez em janeiro, "tolerância zero, resposta em 48 horas". Com esse prazo, ninguém tinha tempo de perguntar pelo relógio. A pressa era dela, e quem recebeu a carta foi Jurema.

## O vetor errado também perde gravação
Trocar a hora por contadores não encerra o assunto. Preguiça e colegas mostraram um defeito em bancos que guardam um contador por *servidor* [@preguica2010, seção 3.2]. Duas pessoas leem o mesmo dado e gravam pelo mesmo servidor, sem se ver. O servidor numera as gravações 1 e 2. Pela regra do vetor, a 2 inclui a 1, e a primeira pessoa perde o que escreveu.

O conserto separa duas informações que estavam misturadas: *quem eu sou*, um ponto isolado, e *o que eu já tinha visto*, o contexto.

```python rodar
def por_servidor(gravacoes):
    """Cada gravação leva só o contador do servidor B."""
    guardadas = []
    for valor, contexto, numero in gravacoes:
        guardadas = [g for g in guardadas if g[1] > numero]
        guardadas.append((valor, numero))
    return [valor for valor, _ in guardadas]


def com_ponto(gravacoes):
    """Cada gravação leva o próprio número e, separado, o que o cliente já tinha visto."""
    guardadas = []
    for valor, contexto, numero in gravacoes:
        guardadas = [g for g in guardadas if g[1] not in contexto]
        guardadas.append((valor, numero))
    return [valor for valor, _ in guardadas]


simultaneas = [("Rua A", set(), 1), ("Rua B", set(), 2)]
correcao = simultaneas + [("Rua C", {1, 2}, 3)]
for nome, gravacoes in (
    ("duas pessoas sem se ver", simultaneas),
    ("e alguém corrige as duas", correcao),
):
    print(nome, "| só contador:", por_servidor(gravacoes), "| com ponto:", com_ponto(gravacoes))
```

Com o ponto, as duas gravações sobrevivem até que alguém as veja e corrija. O tamanho da marca cresce com o número de cópias do dado, e não com o de clientes [@preguica2010]. A solução anterior, um contador por cliente, funcionava e ficava grande demais. É a mesma troca da seção sobre o tamanho do vetor, resolvida com uma escolha cuidadosa de *quem* conta como participante.

## Bancos sem relógio especial pagam de outro jeito
O CockroachDB guarda a mesma garantia de isolamento sem o equipamento do Google. Quando uma leitura encontra um valor cujo carimbo cai na faixa de dúvida, ele não sabe se o valor é do passado ou do futuro. Então recomeça a transação com um carimbo um pouco maior. Os autores resumem a diferença: um espera sempre depois de escrever, e o outro às vezes repete a leitura [@kimball2022].

O preço que sobra tem nome no próprio texto da empresa, o *causal reverse*: duas transações sem dados em comum, uma causada pela outra por fora do banco, podem receber carimbos invertidos. É o telefonema de Lamport, 40 anos depois.

E há um limite declarado. O desvio máximo tolerado é, por padrão, de 500 ms, e um servidor que perceba estar a mais de 80% desse limite em relação a pelo menos metade dos outros se desliga sozinho [@cockroachfaq2026]. A mesma página descreve o caso em que nem isso protege: uma máquina virtual suspensa e movida acorda com a hora antiga e pode, por um instante, servir dado velho. Um limite de erro é uma hipótese, e hipóteses precisam de alarme.

## Relógio ruim é mais raro que processador ruim, e isso não encerra a conversa
O argumento do Google para confiar no TrueTime é estatístico: em suas máquinas, processadores defeituosos foram seis vezes mais comuns que relógios fora do limite [@corbett2012, seção 5.3]. É uma boa razão para não perder o sono, e uma razão que não se transfere. Vale para aquelas máquinas, com aquela vigilância, em que um computador com frequência estranha é retirado do serviço.

O mesmo artigo mostra a incerteza subindo por uma hora quando dois servidores de hora foram desligados para manutenção. Nada ficou errado. O banco ficou mais *lento*, porque esperou mais. Esse é o comportamento desejável: quando o relógio piora, o sistema perde velocidade, e não a correção.

Do outro lado, vale lembrar o tamanho do problema que se está evitando. Em um sistema eventual do Facebook, cerca de 0,0004% das leituras de vértices teriam resposta diferente se o sistema fosse linearizável [@lu2015]. Quatro em um milhão. Para uma curtida, é nada. Para um sistema com um bilhão de leituras por dia, são quatro mil por dia, e a pergunta volta a ser do negócio.

::: debate A ordem causal deve morar na rede ou na aplicação?
Nos anos 1980 e 1990, uma linha de pesquisa propôs que a própria camada de mensagens entregasse tudo em ordem causal ou total, para que as aplicações não pensassem nisso.

**Cheriton e Skeen** discordaram em 1993, com quatro limitações [@cheriton1993, seção 3]. A camada não reconhece causas que passam por fora dela, como um banco compartilhado. Não expressa que várias mensagens formam um grupo. Não conhece as outras restrições de ordem que a aplicação tem. E cobra um custo que uma solução no nível dos dados não cobraria. O remédio deles são versões e carimbos no próprio *estado*.

**Leitura desta aula, e não dos autores:** os trinta anos seguintes deram razão aos dois lados em lugares diferentes. Números de versão na linha do banco, como no conserto da aula, são a proposta de Cheriton e Skeen. E toda fila com partição ordenada é uma versão modesta da outra. A decisão "sequência por conta" combina os dois: ordem garantida pela camada, dentro de uma fronteira escolhida pela aplicação.
:::
# agora
## Exercícios, do desenho à prova
::: exercicio Quem pode ter causado quem?
A loja anota $a_1$, envia uma mensagem em $a_2$ e anota $a_3$. O estoque anota $b_1$, recebe a mensagem em $b_2$ e anota $b_3$. (a) Dê a marca de Lamport e o vetor (loja, estoque) de cada fato. (b) Liste os pares simultâneos. (c) Ache um par simultâneo com marcas de Lamport diferentes.
:::
::: solucao
(a) Loja: $a_1 = 1$, $a_2 = 2$, $a_3 = 3$; vetores $(1,0)$, $(2,0)$, $(3,0)$. Estoque: $b_1 = 1$; $b_2 = \max(1, 2) + 1 = 3$; $b_3 = 4$; vetores $(0,1)$, $(2,2)$, $(2,3)$. (b) $a_1 \parallel b_1$, $a_2 \parallel b_1$, $a_3 \parallel b_1$, $a_3 \parallel b_2$ e $a_3 \parallel b_3$. (c) $a_3$ tem 3 e $b_3$ tem 4, e nenhum influenciou o outro. O par $a_3$ e $b_2$ tem o mesmo número, 3. Marcas iguais em máquinas diferentes garantem simultaneidade; marcas diferentes não garantem ordem.
:::

::: exercicio De quanto em quanto tempo sincronizar?
Um relógio se afasta da hora certa em até 30 partes por milhão. Cada sincronização deixa um erro de até 2 ms. O sistema precisa que o erro nunca passe de 5 ms. (a) Qual o maior intervalo entre sincronizações? (b) E se for preciso sobreviver a três falhas seguidas? (c) Com que distância mínima entre dois fatos em máquinas diferentes a ordem dos carimbos é confiável?
:::
::: solucao
(a) Sobram 3 ms para a deriva. A 30 microssegundos por segundo, $3\,000 / 30 = 100$ s. (b) Com três falhas seguidas, passam quatro intervalos sem acerto: $100 / 4 = 25$ s. (c) Cada relógio erra até 5 ms, então a distância precisa ser de pelo menos $2 \times 5 = 10$ ms. O item (b) é o que separa um projeto de uma conta: o Spanner usa a mesma forma de raciocínio, com deriva suposta de 200 microssegundos por segundo e consulta a cada 30 s, o que soma 6 ms e explica a incerteza que sobe de 1 a 7 ms [@corbett2012, seção 3].
:::

::: exercicio Uma foto que não mente
Duas contas ficam em servidores diferentes, com 100 e 50. P envia 30 a Q, e Q envia 10 a P. Um relatório lê o saldo de P em um momento e o de Q em outro. Usando vetores, diga quais combinações de leituras formam uma foto *consistente*, em que nenhuma mensagem foi recebida sem ter sido enviada, e mostre o que acontece com o total.
:::
::: solucao
Uma foto é consistente quando nenhuma máquina sabe mais sobre a outra do que a própria outra já fez na foto. Com vetores: $V_Q[P] \le V_P[P]$ e $V_P[Q] \le V_Q[Q]$.

```python rodar
def montar():
    """Duas contas em dois servidores. P envia 30 a Q; Q envia 10 a P."""
    p = [("início", (0, 0), 100), ("P envia 30", (1, 0), 70), ("P recebe 10", (2, 2), 80)]
    q = [("início", (0, 0), 50), ("Q recebe 30", (1, 1), 80), ("Q envia 10", (1, 2), 70)]
    return p, q


def analisar(p, q):
    for np, vp, saldo_p in p:
        for nq, vq, saldo_q in q:
            consistente = vq[0] <= vp[0] and vp[1] <= vq[1]
            a_caminho = (30 if vp[0] >= 1 and vq[1] < 1 else 0) + (
                10 if vq[1] >= 2 and vp[0] < 2 else 0
            )
            print(
                f"{np:12} + {nq:12} consistente: {consistente!s:5} contas {saldo_p + saldo_q}, a caminho {a_caminho}"
            )


analisar(*montar())
```

Nas cinco fotos consistentes, contas mais dinheiro a caminho somam sempre 150. Nas quatro inconsistentes, a soma dá 160 ou 180: dinheiro que nunca existiu. A foto consistente pode não ter acontecido em nenhum instante do relógio, e mesmo assim serve, porque *poderia* ter acontecido. Chandy e Lamport mostraram em 1985 como tirar uma foto assim sem parar o sistema, para detectar propriedades que, uma vez verdadeiras, continuam verdadeiras [@chandy1985].
:::

```svg alt="Duas linhas do tempo, P e Q, com duas mensagens. Uma linha de corte verde cruza as duas sem que nenhuma mensagem volte do futuro para o passado. Uma linha de corte vermelha passa antes do envio em P e depois do recebimento em Q, e a mensagem de 30 aparece recebida sem ter sido enviada." legenda="À esquerda de cada linha está o que a foto viu. A verde é possível: os 30 estão a caminho. A vermelha viu os 30 chegarem sem terem saído, e o total cresce."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M40 70H388M40 170H388" stroke="#475569" stroke-width="3"/><text x="16" y="76" font-size="18" fill="#6aaeff" font-weight="700">P</text><text x="16" y="176" font-size="18" fill="#facc15" font-weight="700">Q</text><path d="M150 70L216 160" stroke="#94a3b8" stroke-width="3"/><path d="M220 166L209 159L218 152z" fill="#94a3b8"/><path d="M290 170L342 80" stroke="#94a3b8" stroke-width="3"/><path d="M346 74L345 87L335 81z" fill="#94a3b8"/><circle cx="150" cy="70" r="9" fill="#6aaeff"/><circle cx="350" cy="70" r="9" fill="#6aaeff"/><circle cx="222" cy="170" r="9" fill="#facc15"/><circle cx="290" cy="170" r="9" fill="#facc15"/><text x="196" y="112" font-size="16" fill="#e6edf3" font-weight="700">30</text><text x="326" y="134" font-size="16" fill="#e6edf3" font-weight="700">10</text><path d="M188 40V84L176 150V200" stroke="#34d399" stroke-width="4" fill="none"/><path d="M106 40V84L256 150V200" stroke="#fb8b8b" stroke-width="4" fill="none" stroke-dasharray="9 5"/><text x="222" y="32" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">possível: 150</text><text x="82" y="32" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">impossível</text><text x="150" y="226" font-size="15" fill="#34d399" text-anchor="middle">30 a caminho</text><text x="290" y="226" font-size="15" fill="#fb8b8b" text-anchor="middle">30 em dobro: 180</text></svg>
```

::: exercicio O vetor não encolhe
Prove que, para todo $N \ge 2$, existe uma execução com $N$ máquinas em que nenhum esquema de vetores com $k < N$ números reais, comparados posição a posição, caracteriza a relação $\to$. Dica: cada máquina $i$ faz um envio $a_i$ e depois um recebimento $b_i$, e $b_i$ recebe de todas as máquinas menos uma.
:::
::: solucao
**Execução.** Numere as máquinas de 0 a $N-1$, com a conta dando a volta. A máquina $i$ envia $a_i$ a todas as outras, menos à máquina $i-1$. O fato $b_i$ é o último recebimento dela, depois de chegar tudo que lhe foi enviado. Então $a_i \to b_j$ para todo $i \ne j+1$, e $a_{j+1} \parallel b_j$.

**Cada ordem em fila inverte um par só.** Seja $\prec$ uma fila de todos os fatos que respeita $\to$. Suponha que ela ponha $b_j \prec a_{j+1}$ e também $b_k \prec a_{k+1}$, com $j \ne k$. Como $k+1 \ne j+1$, vale $a_{k+1} \to b_j$; do mesmo modo, $a_{j+1} \to b_k$. Então $a_{k+1} \prec b_j \prec a_{j+1} \prec b_k \prec a_{k+1}$, um ciclo. Contradição.

**De vetores para filas.** Suponha vetores de $k$ posições com $x \to y$ se, e somente se, $V(x) < V(y)$. Para cada posição $c$, ordene os fatos pelo valor de $V[c]$, desempatando por uma fila fixa que respeite $\to$. Se $x \to y$, então $V(x)[c] \le V(y)[c]$, e $x$ fica antes de $y$. Portanto cada posição dá uma fila que respeita $\to$.

**Cada par precisa de uma posição.** Tome $a_{j+1} \parallel b_j$. Se $V(b_j)[c] < V(a_{j+1})[c]$ para algum $c$, a fila de $c$ inverte esse par. Se isso não ocorresse para nenhum $c$, teríamos $V(a_{j+1}) \le V(b_j)$ e, como os fatos são simultâneos, $V(a_{j+1}) = V(b_j)$. Tome $m \ne j$: $a_{j+1} \to b_m$, logo $V(b_j) = V(a_{j+1}) < V(b_m)$, o que obrigaria $b_j \to b_m$. Isso é falso, porque nada é enviado depois de $b_j$. Então a posição $c$ existe.

São $N$ pares, cada um precisa de uma posição, e cada posição atende no máximo um par. Logo $k \ge N$. $\blacksquare$

O resultado é de Charron-Bost, como apresentado em [@schwarz1994, seção 4.3]. A contagem do segundo passo pode ser conferida por força bruta:

```python rodar
from itertools import permutations


def estudar(n):
    """a[i] acontece em i; b[j] recebe de todos, menos de j+1."""
    antes = {(("a", i), ("b", j)) for i in range(n) for j in range(n) if i != (j + 1) % n}
    soltos = [(("b", j), ("a", (j + 1) % n)) for j in range(n)]
    fatos = [(letra, i) for letra in "ab" for i in range(n)]
    ordens, maior = 0, 0
    for ordem in permutations(fatos):
        lugar = {f: i for i, f in enumerate(ordem)}
        if all(lugar[x] < lugar[y] for x, y in antes):
            ordens += 1
            maior = max(maior, sum(lugar[x] < lugar[y] for x, y in soltos))
    return ordens, maior


for n in (2, 3, 4):
    ordens, maior = estudar(n)
    print(
        f"{n} máquinas: {ordens} ordens possíveis; cada uma inverte no máximo {maior} dos {n} pares simultâneos"
    )
```
:::

::: exercicio Escolher o relógio certo
Para cada necessidade, escolha a ferramenta e diga o que acontece quando ela falha. (a) Mostrar à cliente a hora do pagamento. (b) Decidir se uma chamada passou de 2 segundos. (c) Ordenar os lançamentos de uma conta. (d) Detectar que duas pessoas editaram o mesmo cadastro sem se ver. (e) Juntar registros de dez serviços para investigar um incidente. (f) Ordenar vendas de lojas diferentes para um sorteio "os cem primeiros".
:::
::: solucao
(a) Hora do dia, em UTC, com sincronização vigiada; se falhar, a tela mostra hora errada, e a ordem continua certa. (b) Relógio monotônico; a hora do dia pode dar duração negativa. (c) Sequência dada por quem grava a conta; se houver dois gravadores, é preciso consenso. (d) Versão ou vetor com ponto; só a hora perde uma das edições em silêncio. (e) Identificador que viaja com as mensagens, mais marca híbrida; só pela hora, efeitos aparecem antes das causas quando os serviços respondem mais depressa do que o erro dos relógios. (f) Nenhuma ferramenta local resolve. Ou um único serviço numera as vendas, com uma viagem por venda, ou o regulamento define o critério, por exemplo a ordem de registro na central. A segunda saída é jurídica, e costuma ser a melhor: a pergunta "quem foi o primeiro?" só tem resposta depois que alguém define primeiro *onde*.
:::

## Um roteiro de pesquisa que cabe em um semestre
**Pergunta.** Nos registros de um sistema real, com que frequência a ordem dos carimbos contradiz a ordem das mensagens?

**Método.** Use registros que tenham identificador de chamada, com envio e recebimento anotados. Para cada mensagem, calcule recebimento menos envio. Todo valor negativo é uma contradição certa, porque nada chega antes de sair. Separe por par de máquinas e por hora do dia.

**O que dá para concluir.** O valor negativo prova um erro de relógio de pelo menos aquele tamanho. O valor positivo não prova nada: um atraso de 5 ms pode esconder um erro de 4. A medida é um *piso* do problema.

**Ameaças.** Registros gravados em lote perdem a hora do fato. Máquinas que nunca se falam não aparecem. E quem anota a hora pode fazê-lo antes ou depois do envio de verdade.

**Ética.** Registros contêm dados pessoais. Trabalhe com identificadores trocados, só com os campos necessários e com autorização.

**Antecedente.** A dissertação de Pedro Torres Júnior, na UFPR, percorreu a rede mundial de servidores NTP com um robô e encontrou, com dados de 2005, milhares de nós em mais de 150 países e regiões, com sinais de que algumas hipóteses do protocolo nem sempre se cumprem na prática [@torres2007]. Vinte anos depois, repetir parte desse retrato com servidores brasileiros é uma pergunta aberta e barata.

# lembrar
## O que está em debate hoje
**Relógios melhores aposentam os relógios lógicos?** A precisão caiu de milissegundos para dezenas ou centenas de nanossegundos em ambientes controlados [@geng2018; @li2020]. Os autores do Sundial observam que o ganho aparece como espera menor em bancos como o Spanner. Se a dúvida fica menor que o tempo da mensagem mais rápida, a hora passa a respeitar a causa. Lamport já tinha essa condição em 1978: o erro entre relógios precisa ser menor que o menor tempo de viagem, com uma folga para a deriva [@lamport1978, p. 563].

Falta o que acontece no dia ruim. O próprio Sundial parte da constatação de que falhas de temperatura, enlace e equipamento são comuns em grandes centros de dados e fazem a incerteza de outras soluções crescer para dezenas ou centenas de microssegundos [@li2020, seção 1]. O Graham ataca por outro lado: conhecer tão bem o cristal local que perder a sincronização por um tempo deixe de ser grave [@najafi2022]. A questão mudou de "quão preciso?" para "quão honesto é o limite quando algo quebra?".

**Dá para trocar certeza por tamanho?** O relógio de Bloom guarda uma marca pequena e aceita errar às vezes, dizendo que um fato veio antes quando eram simultâneos. Misra e Kshemkalyani mediram precisão acima de 98% em cenários cliente-servidor, ou seja, quase todo "veio antes" estava certo. Mediram também um cenário com poucas relações de causa em que ela caiu a 1,4%, e propuseram uma hipótese sobre que aplicações se dão bem com ele [@misra2020]. Uma alternativa de 2024 mistura vetor e relógio híbrido: a dissertação de Ishaan Lagwankar propõe marcas para *repetir* uma execução preservando a dúvida entre fatos simultâneos, em menos de quatro inteiros para 64 processos, se os relógios estiverem a menos de 1 ms [@lagwankar2024].

**Observar de fora tem limite.** Um artigo de 2026 trata de memória compartilhada, onde a ordem do relógio e o fluxo de informação também divergem. Os autores provam que um monitor que só vê o começo e o fim das operações não consegue relatar todas as precedências verdadeiras e nenhuma falsa: precisa escolher um dos lados, conforme o lugar onde coloca a medição [@rodriguez2026]. Vale como alerta para quem monta rastreamento distribuído: a posição do carimbo no código decide que tipo de erro o painel vai ter.

## Problemas em aberto e como atacá-los
::: aberto Um limite de erro em que se possa confiar
**Por que está aberto.** Spanner, Sundial e Graham dependem de um limite declarado e tratam de modos diferentes o que o faz crescer [@corbett2012; @li2020; @najafi2022]. A garantia toda cai se o limite mentir.

**Pergunta.** Como um serviço pode detectar, sem equipamento especial, que o limite informado pela máquina está errado?

**Método.** Usar as mensagens que já circulam: cada par envio e recebimento impõe uma desigualdade entre os relógios. Procurar conjuntos de desigualdades sem solução, com falhas injetadas para medir quantas são percebidas e em quanto tempo.

**Ameaça.** Só se detecta o erro maior que o tempo de viagem. Em redes rápidas isso é ótimo, e entre continentes é pouco.
:::

::: aberto Causalidade compacta com erro conhecido
**Por que está aberto.** O piso de Charron-Bost proíbe a versão exata e pequena. As versões aproximadas têm bom resultado em alguns padrões de comunicação e ruim em outros, e os autores sugerem estudá-las em aplicações práticas [@misra2020].

**Pergunta.** Em um sistema de microsserviços real, que erro a marca compacta comete, e que erro *importa* para quem investiga um incidente?

**Método.** Tomar rastros reais, calcular a relação exata fora do ar com vetores e comparar com as marcas compactas.

**Ameaça.** Rastros costumam ser amostrados. A mensagem que falta na amostra parece uma simultaneidade.
:::

::: aberto Provar a ordem para quem não confia em você
**Por que está aberto.** A dissertação de Arthur Callado, de 2003, já apontava que registros de hora obtidos por NTP eram considerados sem valor legal em vários países, inclusive no Brasil daquela época, por falta de garantia [@callado2003]. A autenticação das mensagens melhorou desde então [@franke2020], e o atraso proposital continua possível.

**Pergunta.** Que combinação de sequência encadeada, hora autenticada e testemunhas independentes convence uma auditoria, e a que custo por registro?

**Método.** Definir o que o atacante pode fazer, inclusive quem administra o servidor, e avaliar projetos contra essa lista.

**Ameaça.** A regra jurídica muda por país e por setor. Confirme a exigência atual com a área jurídica antes de desenhar; esta aula não a verificou.
:::

## O que faria esta aula mudar de conclusão
A decisão "sequência por conta, hora só informativa" depende de um único lugar gravar cada conta. Se dois lugares precisarem gravar, ela cai, e a escolha passa a ser entre consenso, vetores com regra de união e relógios com limite.

A preferência por não desempatar pela hora depende do tamanho de $2\varepsilon$ perto do ritmo dos fatos. Com um limite confiável de microssegundos e fatos separados por segundos, desempatar pela hora é defensável, desde que exista alarme para quando o limite estourar.

O que não muda é a distinção do começo. *Que horas eram*, *o que veio primeiro* e *o que influenciou o quê* são três perguntas. Um projeto fica mais claro no momento em que alguém escreve, ao lado de cada carimbo, qual delas ele responde.
