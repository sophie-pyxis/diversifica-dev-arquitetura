# ideia
## O dado não é lote nem fluxo; quem é lote ou fluxo é o programa
Vendas de uma feira que já acabou têm fim. Vendas de uma loja aberta não têm. Akidau e colegas propõem palavras diferentes para isso: conjunto **limitado** e **ilimitado**. E reservam *lote* e *fluxo* para o jeito de executar. O motivo é prático: dados sem fim são processados por rodadas de lote desde que existem, e um bom motor de fluxo processa dados com fim [@akidau2015, p. 1794].

::: definicao Três maneiras de cortar o tempo
- **Lote:** o programa acorda, lê um conjunto fechado, escreve e termina. A próxima rodada é outra execução.
- **Lotes curtos:** o programa fica ligado e repete o ciclo em intervalos de segundos ou minutos. Cada ciclo ainda é um conjunto fechado.
- **Fluxo contínuo:** o programa fica ligado e trata cada registro ao chegar, sem esperar o fim de um conjunto.
:::

Akidau e colegas vão além: motores bem feitos dos três tipos podem dar o mesmo grau de correção. O que sobra para escolher é atraso e custo [@akidau2015, p. 1793]. Guarde essa frase para a reunião em que alguém defender o fluxo "porque é mais certo".

## A pergunta desta aula tem mais de cem anos
Em fevereiro de 1913, uma revista de fábrica publicou um artigo curto com um título direto: quantas peças fazer de uma vez. Ford Harris via duas forças opostas. Preparar a máquina custa o mesmo para dez peças ou para mil, e isso pede lotes grandes. Peça parada é dinheiro parado, e isso pede lotes pequenos. Ele mostrou como achar o tamanho do meio; lemos o resumo da reimpressão [@harris1990].

Troque "preparar a máquina" por "ligar o cluster, abrir conexões e publicar a tabela". Troque "peça parada" por "venda que ninguém vê ainda". É a mesma conta, e "Veja rodar" a faz.

## A parede entre lote curto e fluxo está mais fina
Em 2013, Zaharia e colegas propuseram tratar um fluxo como uma série de lotes pequenos e determinísticos. O argumento não era só velocidade. Se cada pedaço é um cálculo repetível, uma máquina que cai se recupera refazendo pedaços em paralelo nas outras. O preço era um atraso de meio segundo a dois segundos, e eles deixavam de fora, de propósito, usos que precisam de menos do que algumas centenas de milissegundos [@zaharia2013, p. 2 do PDF].

Em dezembro de 2026, a documentação do Spark 4.3 traz as duas coisas no mesmo programa. O modo padrão continua sendo o de lotes curtos. Um segundo modo, criado na versão 4.1, processa registro a registro sob a mesma escrita, e na 4.3 passou a aceitar as primeiras operações com estado, como somas por grupo [@sparktempo]. A escolha está virando um parâmetro. A conta que a decide continua sendo sua.

## Vizinhos que ficam em outras aulas
- **Quanto vale cada degrau de rapidez**, comparado com o anterior: [aula:quasereal].
- **Quando fechar um período se ainda pode chegar dado**: [aula:marca] e [aula:tempo].
- **Um programa ou dois, para o presente e o passado**: [aula:kappa].
- **Começar pelo relógio ou pela chegada do dado**: [aula:agendadado].
- **Buscar só o que mudou**: a próxima aula, [aula:incremental]. Um lote pode ler tudo ou só o novo, e isso é outra decisão.

# imagine
## A pia acerta a troca e esconde três contas
A louça mostra bem o essencial: juntar poupa viagens, e quem paga é o copo que espera. Três coisas ficam de fora.

**A água quente.** Esquentar a água custa o mesmo para um copo ou para trinta. É esse custo fixo que faz juntar compensar. Se a água já sai quente, juntar perde quase toda a graça.

**A pilha tem limite.** Uma noite sem lavar cabe no dia seguinte. Três noites sem lavar não cabem em uma. Um lote que falha empurra trabalho para o próximo, e pode chegar um ponto em que a pia nunca mais se esvazia.

**Alguém precisa do copo?** Se a casa está dormindo, lavar na hora não ajuda ninguém. O valor da pressa está em quem usa, e não em quem lava.

# preveja
## "O atraso médio é de três minutos e meio, então ninguém espera muito"
Um lote a cada 5 minutos, que leva 1 minuto para rodar, tem atraso médio de 3,5. Um a cada 15 tem 8,5. Parece que os dois cumprem um limite de 10 minutos.

::: experimento A média cabe no prazo, e as pessoas não
Os eventos chegam em qualquer ponto do intervalo com a mesma chance. Aposte: com lote de 15 minutos, que parte passa de 10?
```python rodar
def fora_do_prazo(intervalo, prazo, processa=1):
    parte = 1 - (prazo - processa) / intervalo
    return max(0.0, min(1.0, parte))


print("intervalo | atraso médio | passa de 10 min")
for i in (5, 9, 15, 60):
    media, fora = i / 2 + 1, fora_do_prazo(i, 10)
    print(f"{i:9} | {media:12.1f} | {fora:15.0%}")
```
:::

Quarenta por cento. O evento que chega logo depois do corte espera o intervalo inteiro mais o processamento. Quem promete "em até 10 minutos" precisa olhar o pior caso, $I + p$, e não a média, $I/2 + p$.

## "Quanto mais eu atualizo, mais fresco fica"
Falsa quando as atualizações disputam uma fila. Um sensor manda leituras; um programa trata uma de cada vez. Se o sensor manda demais, a tela mostra leituras corretas e velhas, porque cada uma esperou as anteriores.

Kaul, Yates e Gruteser deram nome ao que interessa aqui: a **idade da informação**, o tempo desde que nasceu o dado mais novo que você tem. Mostraram que existe um ritmo de envio que a minimiza, e que ele não é o que usa a máquina ao máximo nem o que dá a menor espera na fila; lemos o resumo [@kaul2012]. Para a fila mais estudada, com chegadas e tratamentos ao acaso, o melhor é ocupar a máquina 53% do tempo [@yates2020, p. 7].

::: experimento A tela fica mais velha quando se manda mais
Uma leitura leva em média 1 segundo para ser tratada. A coluna da direita é a fórmula publicada. Em que linha a idade é menor?
```python rodar
import random


def idade_media(ritmo, avisos=20_000):
    sorteio = random.Random(11)
    chegou = livre = area = 0.0
    anterior = visto = comeco = None
    for _ in range(avisos):
        chegou += sorteio.expovariate(ritmo)
        livre = max(livre, chegou) + sorteio.expovariate(1)
        if anterior is None:
            comeco = livre
        else:
            a, b = visto - anterior, livre - anterior
            area += (b * b - a * a) / 2
        anterior, visto = chegou, livre
    return area / (visto - comeco)


print("ocupação | idade medida | fórmula")
for r in (0.2, 0.4, 0.53, 0.7, 0.9):
    formula = 1 + 1 / r + r * r / (1 - r)
    print(f"{r:8} | {idade_media(r):12.1f} | {formula:7.1f}")
```
:::

Com a máquina 90% ocupada, a tela é quase três vezes mais velha do que com 53%. A saída nem sempre é uma máquina maior. Se só o último valor importa, como em um termômetro, descarte os que ficaram para trás. Se cada um importa, como em um pagamento, não dá para descartar, e a fila é o preço.

## "Fluxo não tem atraso"
Tem, e varia com a carga. Karimov e colegas mediram três motores com o mesmo cuidado e definiram uma vazão **sustentável**, aquela em que a fila não cresce. Perto dela, o motor de lotes curtos teve atraso médio maior e muito mais constante. Os outros dois oscilaram mais [@karimov2018, p. 6 da versão do arXiv]. São versões de 2018, e a posição de cada um mudou. O modo de perguntar continua bom: qual é o atraso no pior minuto, com a carga do dia de pico?

# rodar
## A idade do dado tem a forma de uma serra
Olhe uma tela alimentada por lotes. Logo depois de um lote, ela mostra dados com $p$ minutos, o tempo do processamento. Dali em diante, envelhece um minuto por minuto, até o próximo lote chegar.

::: teorema Idade média e idade máxima de um lote
Lotes começam a cada $I$ minutos, cada um lê tudo o que existe naquele instante e publica $p$ minutos depois, com $p \le I$. A idade do que a tela mostra vai de $p$ a $I + p$, e a média no tempo é $I/2 + p$. O atraso médio dos eventos, se eles chegam de modo uniforme, é o mesmo número.
:::
::: demonstracao
O lote que começou em $t$ é publicado em $t + p$, quando seus dados mais novos têm idade $p$. O seguinte é publicado em $t + I + p$. Nesse trecho de tamanho $I$, a idade cresce em linha reta de $p$ a $I + p$, e a média de uma reta é a do começo com a do fim: $(p + I + p)/2 = I/2 + p$.

Um evento que chega $u$ minutos depois de um corte espera $I - u$ até o próximo e mais $p$. Com $u$ uniforme entre 0 e $I$, a média de $I - u$ é $I/2$.
:::

```svg alt="Gráfico em serra: a idade sobe em linha reta e cai a cada lote publicado; a média fica no meio" legenda="Siga o ponto. A idade nunca cai abaixo do tempo da rodada. A promessa a alguém deve olhar o pico, e não a linha tracejada."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><path d="M44 30V186H384" stroke="#64748b" stroke-width="2" fill="none"/><path d="M44 164L124 76L124 164L204 76L204 164L284 76L284 164L364 76" stroke="#6aaeff" stroke-width="3" fill="none"/><path d="M44 120H376" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><rect x="144" y="110" width="62" height="20" fill="#0f1419"/><text x="175" y="125" font-size="15" fill="#facc15" text-anchor="middle">média</text><text x="376" y="66" font-size="15" fill="#fb8b8b" text-anchor="end">pior: intervalo + rodada</text><text x="130" y="182" font-size="15" fill="#34d399">lote publicado</text><text x="214" y="212" font-size="15" fill="#a9b7c6" text-anchor="middle">hora do dia</text><text x="10" y="20" font-size="15" fill="#a9b7c6">idade do que a tela mostra</text><text x="214" y="234" font-size="15" fill="#e6edf3" text-anchor="middle">cada lote derruba a idade; o tempo a sobe</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M44 164L124 76L124 164L204 76L204 164L284 76L284 164L364 76"/></circle></svg>
```

Os números da aula saem daí. O lote por hora, com 5 minutos de processamento, dá $30 + 5 = 35$. O de 5 minutos, com 1,5, dá $2{,}5 + 1{,}5 = 4$.

## O melhor intervalo sai de uma raiz quadrada
A aula comparou três opções prontas. Dá para perguntar de outro jeito: se o intervalo puder ser qualquer um, qual é o melhor?

::: teorema O intervalo que custa menos
Em um período de $M$ minutos, cada rodada custa $K$, e cada minuto de atraso médio custa $V$ no período inteiro. O custo que depende do intervalo é
$$ C(I) = K\,\frac{M}{I} + V\,\frac{I}{2} $$
Ele é mínimo em $I^* = \sqrt{2KM/V}$, e ali as duas parcelas são iguais. Usar um intervalo $k$ vezes maior ou menor do que o melhor multiplica esse custo por $\frac{1}{2}\left(k + \frac{1}{k}\right)$.
:::
::: demonstracao
Chame de $a$ e $b$ as duas parcelas. O produto delas, $a \cdot b = KMV/2$, não depende de $I$. Como $(\sqrt a - \sqrt b)^2 \ge 0$, temos $a + b \ge 2\sqrt{ab}$, com igualdade só quando $a = b$. Resolver $KM/I = VI/2$ dá $I^*$.

Com $I = kI^*$, a primeira parcela é dividida por $k$ e a segunda, multiplicada por $k$. As duas valiam $C^*/2$, e a soma é $\frac{C^*}{2}\left(\frac1k + k\right)$.
:::

::: experimento Entre o lote de uma hora e o de cinco minutos havia outro
As duas opções de lote da aula custam 2.400 e 5.000 de máquina por mês, com 720 e 8.640 rodadas. Duas equações dão um custo fixo de 2.163,60 e cerca de 33 centavos por rodada. O programa usa isso e supõe 1,5 minuto de processamento em todas.
```python rodar
from math import sqrt

MES = 30 * 24 * 60  # minutos em 30 dias
FIXO, RODADA = 2163.6, 0.3283  # tirados dos dois lotes da aula


def total(intervalo, minuto, processa=1.5):
    maquina = FIXO + RODADA * MES / intervalo
    perda = 30 * minuto * (intervalo / 2 + processa)
    return maquina + perda


def melhor(minuto):
    return sqrt(2 * RODADA * MES / (30 * minuto))


print("uso     | intervalo | custo | dobro | metade")
for uso, minuto in (("estoque", 10), ("fraude", 300)):
    i = melhor(minuto)
    a, b, c = (total(k * i, minuto) for k in (1, 2, 0.5))
    print(f"{uso:7} | {i:5.1f} min |", f"{a:5.0f} | {b:5.0f} | {c:6.0f}")
```
:::

```svg alt="Três curvas de custo contra o intervalo: a das rodadas desce, a da espera sobe, e a soma tem fundo largo perto de 10 minutos" legenda="Estoque, com os números inventados da aula, sem o custo fixo. O fundo da curva é largo: de 5 a 20 minutos, o custo muda pouco."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M44 24V200H384" stroke="#64748b" stroke-width="2" fill="none"/><path d="M44 73L55 87L66 99L78 110L89 119L100 128L111 136L122 143L134 149L145 154L156 159L167 164L178 167L190 171L201 174L212 177L223 179L234 182L246 183L257 185L268 187L279 188L290 190L301 191L313 192L324 193L335 193L346 194L357 195L369 195L380 196" stroke="#6aaeff" stroke-width="2" fill="none" stroke-dasharray="6 5"/><path d="M44 195L55 194L66 193L78 192L89 192L100 191L111 189L122 188L134 187L145 185L156 183L167 181L178 179L190 177L201 174L212 171L223 167L234 163L246 159L257 154L268 148L279 142L290 135L301 127L313 119L324 109L335 98L346 86L357 72L369 56L380 39" stroke="#f472b6" stroke-width="2" fill="none" stroke-dasharray="2 5"/><path d="M44 68L55 81L66 92L78 102L89 111L100 119L111 125L122 131L134 135L145 139L156 142L167 145L178 147L190 147L201 148L212 147L223 146L234 145L246 142L257 139L268 135L279 130L290 125L301 118L313 110L324 101L335 91L346 80L357 66L369 52L380 35" stroke="#facc15" stroke-width="4" fill="none" /><circle cx="200" cy="148" r="7" fill="#34d399"/><text x="200" y="132" font-size="15" fill="#34d399" text-anchor="middle">10 min</text><text x="60" y="176" font-size="15" fill="#f472b6">espera</text><text x="380" y="178" font-size="15" fill="#6aaeff" text-anchor="end">rodadas</text><text x="92" y="44" font-size="15" fill="#facc15">soma</text><path d="M135 200v6" stroke="#64748b" stroke-width="2"/><text x="135" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><path d="M271 200v6" stroke="#64748b" stroke-width="2"/><text x="271" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><path d="M380 200v6" stroke="#64748b" stroke-width="2"/><text x="380" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">60</text><text x="214" y="243" font-size="15" fill="#a9b7c6" text-anchor="middle">intervalo, em minutos</text></svg>
```

No estoque, um lote a cada 10 minutos custaria cerca de 5.530, menos do que os 6.200 do lote de 5. A aula não errou: escolheu bem entre as opções que estavam na mesa. A conta mostra que faltava uma na mesa. Na fraude, o melhor lote custaria uns 31.600, e o fluxo continua ganhando, com 27.000.

A última frase do teorema é a mais útil no trabalho. **Errar o intervalo pelo dobro aumenta em 25% a parte do custo que depende dele.** E, como há uma raiz, errar o valor do minuto por quatro vezes só desloca o intervalo em duas. Não é preciso saber se o minuto vale 8 ou 12 reais. É preciso saber se vale 10 ou 300.

::: limite O que a raiz não sabe
Ela supõe que o minuto vale sempre o mesmo, que cada rodada custa o mesmo e que a rodada cabe no intervalo. Se a parte proporcional às mudanças for grande, há um intervalo mínimo que nenhum dinheiro atravessa sem mais máquina; a fórmula dele está em [aula:htap]. Intervalo muito curto também cria arquivos pequenos, que cobram depois: [aula:arquivosfluxo].
:::

# linhas
## Linha 5: o minuto raramente vale sempre o mesmo
A linha 5 multiplica o atraso médio pelo valor do minuto. Isso só funciona se dez minutos de atraso custam dez vezes um. Em muitos usos, a perda tem outro formato:

| Formato | Exemplo | O que medir |
|---|---|---|
| Reta | produto parado que perde venda aos poucos | atraso médio |
| Degrau | van que sai às 12h10, com ou sem a informação | parte que chega depois do prazo |
| Cai e zera | golpe em que o dinheiro sai em 8 minutos | parte que chega antes do prazo |
| Nada | relatório lido amanhã às 9h | se chegou até as 9h |

Com degrau, dois sistemas de mesma média podem valer coisas muito diferentes, como o experimento do prazo mostrou. E há uma consequência que economiza dinheiro: depois do prazo, melhorar o atraso não vale nada. Baixar de 40 para 20 minutos um aviso que precisava chegar em 8 é gastar para continuar perdendo.

Para achar o formato, não pergunte "de quanto em quanto tempo você quer?". Todo mundo responde "na hora". Pergunte três coisas: **o que você faz quando o número muda? Até que horas ainda dá para fazer? O que acontece se não fizer?** Se a primeira não tiver resposta, o minuto vale zero, por mais que a pessoa goste da tela.

## Linha 1: de onde vem a diferença de preço
Na aula, o fluxo custa 18.000 e o lote por hora, 2.400. Os números são inventados; as causas são reais. O fluxo paga máquina ociosa, porque precisa ter espaço para o pico a qualquer minuto. Paga por guardar o estado e salvar o ponto em que está. E paga gente: algo que nunca para também falha às três da manhã. O lote paga o preparo a cada rodada e nada entre elas.

Daí uma regra de bolso desta aula, que se confere com a fatura: se o lote ocupa a máquina por mais da metade do intervalo, o preparo já não pesa tanto, e vale comparar com ficar ligado. O ponto exato depende do preço de cada modo.

## Há um lote escondido dentro do fluxo
Um programa que nunca para também precisa salvar o ponto em que está. Se cair, refaz tudo o que veio depois do último ponto salvo. De quanto em quanto tempo salvar? Salvar demais rouba tempo de trabalho. Salvar de menos aumenta o que se refaz. É a troca da pia, de novo.

John Young tratou esse caso em 1974, para programas longos que podiam falhar no meio; lemos o resumo [@young1974]. A forma é a mesma do teorema anterior. Se salvar custa $g$ segundos e as quedas ocorrem ao acaso, em média a cada $Q$ segundos, a parte do tempo perdida é perto de $g/T + T/(2Q)$, e o melhor intervalo fica em $T^* = \sqrt{2gQ}$. A conta é aproximada, e vale quando $g$ é muito menor que $T$, e $T$, muito menor que $Q$.

::: experimento Salvar a cada quantos minutos?
Salvar leva 2 segundos, e o programa cai em média a cada 6 horas. Compare a simulação com a fórmula.
```python rodar
import random


def tempo_perdido(intervalo, grava=2, entre_quedas=6 * 3600):
    sorteio = random.Random(4)
    util = perdido = 0.0
    queda = sorteio.expovariate(1 / entre_quedas)
    for _ in range(60_000):
        if queda > intervalo + grava:
            queda -= intervalo + grava
            util += intervalo
            perdido += grava
        else:
            perdido += queda
            queda = sorteio.expovariate(1 / entre_quedas)
    return perdido / (util + perdido)


print("salva a cada | perdido | fórmula")
for minutos in (1, 5, 30):
    t = minutos * 60
    formula = 2 / t + t / 2 / (6 * 3600)
    print(f"{minutos:8} min | {tempo_perdido(t):7.1%} |", f"{formula:7.1%}")
print("melhor:", round((2 * 2 * 6 * 3600) ** 0.5 / 60, 1), "min")
```
:::

A documentação do Spark descreve a mesma troca para o modo que trata registro a registro: o número que se dá ao gatilho, 5 minutos se ninguém mudar, diz de quanto em quanto tempo ele salva, e não quanto a resposta demora [@sparktempo]. Uma linha de pesquisa ataca o custo de salvar, em vez do intervalo. Carbone e colegas propuseram tirar a fotografia do estado sem parar o cálculo, e mediram pouco efeito no tempo total até com fotografias a cada poucos segundos [@carbone2015, p. 1 e 7]. Com $g$ menor, a raiz encolhe, e salvar mais vezes passa a valer.

## Cortar o tempo pode mudar a resposta
Há uma pergunta que vem antes do custo. Se o dia for cortado em pedaços e os resultados forem juntados, sai o mesmo número?

Para somas, sai. Para a mediana, não. Para "o maior tempo que a cozinha ficou sem servir ninguém", depende de o programa guardar as pontas.

::: experimento A espera que atravessa o corte
Cada número é um minuto: 1 se alguém foi servido, 0 se não. A maior seca do dia tem 6 minutos. O que mostra quem calcula por lote de 4 e fica com o maior?
```python rodar
def maior_seca(minutos):
    maior = atual = 0
    for serviu in minutos:
        atual = 0 if serviu else atual + 1
        maior = max(maior, atual)
    return maior


def resumo(minutos):
    n = len(minutos)
    marcas = [i for i, serviu in enumerate(minutos) if serviu]
    if not marcas:
        return n, n, n, n
    return n, marcas[0], n - 1 - marcas[-1], maior_seca(minutos)


def juntar(a, b):
    n = a[0] + b[0]
    inicio = a[1] if a[1] < a[0] else a[0] + b[1]
    fim = b[2] if b[2] < b[0] else b[0] + a[2]
    return n, inicio, fim, max(a[3], b[3], a[2] + b[1])


dia = [1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 1, 0, 1, 0, 0]
lotes = [dia[i : i + 4] for i in range(0, 16, 4)]
print("dia inteiro:", maior_seca(dia))
print("maior entre os lotes:", max(map(maior_seca, lotes)))
total = resumo(lotes[0])
for lote in lotes[1:]:
    total = juntar(total, resumo(lote))
print("com as pontas guardadas:", total[3])
```
:::

O cálculo apressado diz 4. A versão certa guarda, de cada lote, o tamanho, a seca do começo, a do fim e a maior de dentro. Com esses quatro números, juntar dois lotes dá exatamente o resumo do lote grande. Conferimos com 20 mil dias sorteados, cortados em pontos sorteados.

::: teorema Quando dá para juntar pedaços
Seja $f$ um cálculo sobre listas de eventos. Existe uma regra $\oplus$ com $f(x \mathbin{+\!\!+} y) = f(x) \oplus f(y)$ para todas as listas $x$ e $y$ se, e só se, trocar um pedaço por outro de mesmo resultado nunca muda o resultado do todo: $f(x) = f(x')$ e $f(y) = f(y')$ implicam $f(x \mathbin{+\!\!+} y) = f(x' \mathbin{+\!\!+} y')$.
:::
::: demonstracao
**Ida.** Se a regra existe, $f(x \mathbin{+\!\!+} y) = f(x) \oplus f(y) = f(x') \oplus f(y') = f(x' \mathbin{+\!\!+} y')$.

**Volta.** Defina $u \oplus v$ assim: escolha quaisquer listas $x$ e $y$ com $f(x) = u$ e $f(y) = v$, e ponha $u \oplus v = f(x \mathbin{+\!\!+} y)$. A condição garante que a escolha das listas não importa, e a igualdade pedida vale por construção.
:::

O sinal $\mathbin{+\!\!+}$ é "uma lista depois da outra". O teorema dá um teste que cabe em um guardanapo. Os lotes $[1, 2, 3]$ e $[0, 2, 9]$ têm mediana 2. Acrescente $[5, 6]$ aos dois: as medianas do todo são 3 e 5. Logo nenhuma regra monta a mediana do dia a partir das medianas dos lotes.

O teste também mostra a cura, que é **guardar mais por lote**: a soma e a contagem para a média, as pontas para a seca, um resumo aproximado para a mediana. Gibbons prova um resultado mais surpreendente, conhecido como terceiro teorema: se um cálculo pode ser feito andando da esquerda para a direita e também da direita para a esquerda, então existe uma regra para juntar pedaços quaisquer [@gibbons1996, p. 660]. Ele dá também um exemplo sem conserto barato: o tamanho do maior trecho inicial em ordem não se obtém dos resultados dos dois pedaços [@gibbons1996, p. 657].

A consequência para a escolha da aula: se o cálculo se junta, mudar de lote diário para lote de 10 minutos é mudar um número na agenda. Se não se junta, é reescrever o programa. Descubra isso antes de prometer data.

# quebre
## O lote que não terminou antes do próximo começar
A aula mostra o erro de olhar só a máquina. O lote tem um modo próprio de quebrar, e ele demora a aparecer: trabalho atrasado que se soma ao trabalho de hoje.

Em junho de 2012, um grupo bancário britânico atualizou o programa que ordena os lotes da noite, os que lançam nas contas as transações do dia. A primeira noite completa trouxe lentidão e falhas. A equipe desfez a atualização. Ninguém sabia que a versão nova não era compatível com a anterior, e voltar atrás fez sumir parte das tarefas da fila. Passaram a recolocá-las à mão [@fca2014, p. 8].

Aí veio a parte que interessa a esta aula. No dia 21, os lotes de um dos bancos estavam mais de um dia atrasados. O lote do dia seguinte começou antes de o atual acabar. Havia arquivos e tarefas de vários dias no mesmo sistema, e uns atrapalharam os outros [@fca2014, p. 8]. O grupo teve ao menos 6,5 milhões de clientes afetados. A maior parte dos sistemas de dois dos bancos voltou em 26 de junho, e a do terceiro, em 10 de julho [@fca2014, p. 9]. O documento é a decisão do regulador, que aplicou multa, e traz a versão dele.

::: teorema Quanto tempo leva para alcançar
Um processo parado por $H$ horas volta a funcionar. Em regime normal, ele ocupa uma fração $\rho < 1$ da sua capacidade. Trabalhando sem folga, ele elimina o atraso em $H\,\rho/(1 - \rho)$ horas.
:::
::: demonstracao
Meça o trabalho em horas de capacidade. Parado, acumulou $H\rho$. Depois, a cada hora chega $\rho$ e saem $1$, então o acúmulo cai $1 - \rho$ por hora.
:::

Uma rotina que usa 6 das 8 horas da noite tem $\rho = 0{,}75$. Se perder uma noite, precisa recuperar 6 horas com 2 de sobra por noite: três noites. Com 7 das 8, são sete. O teorema vale igual para o fluxo, e com uma diferença de gente. No fluxo, o atraso cresce à vista. No lote, a primeira noite parece um incidente encerrado.

Três defesas, em ordem de preço: impedir que duas rodadas da mesma carga rodem juntas; escrever o lote de modo que o dia seja um **parâmetro**, e não "hoje", para que cada dia atrasado tenha o seu lugar, como ensina [aula:backfill]; e ensaiar a volta atrás, e não só a ida.

## Há casos em que o lote é melhor por desenho
Até aqui, o lote foi o jeito barato. Budish, Cramton e Shim defendem algo mais forte: em bolsas de valores, tratar pedidos um a um, na ordem de chegada, criaria um problema que o lote resolve.

O argumento, em resumo. Dois papéis que acompanham o mesmo índice andam juntos em qualquer hora do dia. Na escala de milésimos de segundo, um se mexe antes do outro. Quem chega primeiro compra pelo preço velho. O prêmio não some com a concorrência: a duração dessas oportunidades caiu de 97 para 7 milésimos entre 2005 e 2011, e o ganho por oportunidade ficou quase igual [@budish2015, p. 5 da versão de 2013]. Todos gastam para correr, e quem investe a longo prazo paga a corrida em preços piores.

A proposta é juntar os pedidos em intervalos curtos, como um segundo, e fechar todos do intervalo pelo mesmo preço. Um milésimo de vantagem deixa de decidir, e a disputa volta a ser por preço [@budish2015, p. 2 e 6 da versão de 2013]. É uma proposta com modelo e dados, e não uma medida de bolsas que mudaram.

O que se leva disso para um sistema comum: a ordem de chegada só merece ser respeitada quando ela quer dizer algo. Vagas de uma creche, ingressos muito disputados, distribuição de entregas entre motoristas: atender um a um premia a conexão mais rápida. Juntar por alguns minutos e decidir em conjunto pode ser mais justo e ainda mais barato. A lista de casos é desta aula.

## Quem olha para a cozinha às 11h20
A rede Panela Cheia, com nove cozinhas de almoço popular, é fictícia, assim como as pessoas e os números.

Na segunda, Marlene recebeu a terceira ligação antes do meio-dia. Ela chefia a cozinha da Vila Nova. "Aqui está vermelho, Marlene. Zero refeição. O que houve?" Não houve nada. A Vila Nova abre às 11h30, e eram 11h20. Ela desligou, e o arroz tinha pegado no fundo.

Quem ligava era Everaldo, coordenador da rede. Desde o começo do mês, ele tinha na parede uma tela que contava cada refeição no segundo em que era servida. Tinha pedido aquilo por um motivo que ninguém na rede esquecia. Em março, 140 pessoas ficaram sem almoço na cozinha do Porto, e ele soube às cinco da tarde, por um jornalista.

Wesley construiu a tela. Foi o primeiro fluxo contínuo dele, funcionou desde o primeiro dia, e ele o apresentou em um encontro de tecnologia da cidade.

```svg alt="Linha do tempo das 11h às 13h com 31 ligações; só quatro, entre 11h52 e 12h04, mudaram algo" legenda="Cada risco é uma ligação de duas semanas, posta na hora do dia. Compare a faixa verde, em que a decisão é possível, com o resto. Dados inventados."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><path d="M30 110H370" stroke="#64748b" stroke-width="3"/><path d="M30 104v12" stroke="#64748b" stroke-width="2"/><text x="30" y="136" font-size="15" fill="#a9b7c6" text-anchor="middle">11h</text><path d="M200 104v12" stroke="#64748b" stroke-width="2"/><text x="200" y="136" font-size="15" fill="#a9b7c6" text-anchor="middle">12h</text><path d="M370 104v12" stroke="#64748b" stroke-width="2"/><text x="370" y="136" font-size="15" fill="#a9b7c6" text-anchor="middle">13h</text><rect x="158" y="92" width="71" height="36" fill="#34d399" opacity="0.28"/><path d="M38 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M50 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M61 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M70 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M81 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M87 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M95 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M106 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M118 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M126 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M138 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M146 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M155 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M177 60V104" stroke="#facc15" stroke-width="4"/><path d="M186 60V104" stroke="#facc15" stroke-width="4"/><path d="M194 60V104" stroke="#facc15" stroke-width="4"/><path d="M211 60V104" stroke="#facc15" stroke-width="4"/><path d="M231 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M240 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M254 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M265 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M274 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M285 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M294 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M305 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M316 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M325 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M336 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M344 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M353 74V104" stroke="#fb8b8b" stroke-width="2"/><path d="M364 74V104" stroke="#fb8b8b" stroke-width="2"/><text x="30" y="40" font-size="15" fill="#fb8b8b">27 ligações sem efeito</text><text x="370" y="40" font-size="15" fill="#facc15" text-anchor="end">4 moveram a van</text><text x="193" y="162" font-size="15" fill="#34d399" text-anchor="middle">11h45 a 12h10: ainda dá tempo</text><path d="M172 176v18M228 176v18" stroke="#6aaeff" stroke-width="4"/><text x="200" y="214" font-size="15" fill="#6aaeff" text-anchor="middle">duas fotografias: 11h50 e 12h10</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3s" repeatCount="indefinite" path="M158 110H228"/></circle></svg>
```

### Trinta e uma ligações
Marlene não pediu para desligar a tela. Pediu a Wesley o registro de telefonemas da coordenação. Em duas semanas, Everaldo tinha ligado 31 vezes para as cozinhas entre 11h e 13h. Wesley sentou com as chefes e marcou o que cada ligação mudou. Vinte e sete não mudaram nada. Quatro levaram a uma ação, e as quatro foram a mesma: mandar a van com comida de uma cozinha para outra.

A van leva 25 minutos. Quem decide depois das 12h10 não salva o almoço de ninguém. E, antes das 11h45, ainda não dá para saber onde vai faltar. O minuto valia muito, durante 25 minutos por dia, para **uma** decisão. Nas outras horas, valia zero.

### O que cada um defendia
**Everaldo** não queria vigiar ninguém. Queria nunca mais saber por um jornalista. Há pesquisa a favor dele. Pierce, Snow e McAfee estudaram 392 restaurantes que passaram a usar um sistema de monitoramento de furtos. O furto caiu, a produtividade subiu, e a mudança veio mais do comportamento de quem já trabalhava ali do que de demissões; lemos o resumo [@pierce2015].

**Marlene** também não pedia segredo. Pedia que parassem de ligar para quem está com a panela no fogo. A pesquisa sobre interrupção vai em parte com ela. Em uma empresa financeira holandesa, quatro equipes, 73 pessoas, passaram a ver e-mail em três horários do dia, e três equipes, 39 pessoas, continuaram como antes. As primeiras relataram menos interrupções e, logo ao fim, menos esgotamento. O efeito sumiu em duas semanas [@wijngaards2022]. Outro grupo mediu 40 profissionais com sensores e não achou sinal de que ver e-mail em lotes reduza o estresse [@mark2016, p. 1]. O estudo holandês traz uma pista para esta cena: juntar mensagens ajudou sobretudo quem acreditava que não se esperava resposta imediata.

São estudos de furto e de e-mail. Nenhum é sobre cozinhas com uma tela na parede do chefe. A ponte é nossa. Quando ser visto melhora o trabalho e quando piora é o assunto do experimento contado em [aula:grao].

**Wesley** tinha um interesse, e foi ele quem o disse: "se a conclusão for lote, o meu projeto vira duas linhas de agenda. Desconfiem do que eu recomendar".

### Duas fotografias e um alarme
A proposta saiu da conta das ligações, e não de uma média entre os dois:

- às **11h50** e às **12h10**, uma fotografia das nove cozinhas, com refeições servidas e porções restantes, vai para as chefes e para o motorista da van, que são quem age;
- entre as duas, um alarme único, se alguma cozinha aberta tiver menos de 60 porções e fila;
- Everaldo recebe o fechamento do dia às 15h, e o alarme no mesmo instante que os outros;
- a tela da parede sai.

Marlene ganhou o silêncio e assumiu uma obrigação nova: informar as porções restantes às 11h45, na hora mais cheia do dia. Reclamou, com razão. Everaldo perdeu a tela, e na segunda semana isso doeu. Um vazamento de gás fechou a cozinha da Ladeira às 12h20, dez minutos depois da última fotografia. Ele soube por uma vizinha, com o secretário ao lado. Ligou para Wesley querendo a tela de volta.

Wesley mostrou que a tela também não teria dito: ela contava refeições, e "nenhuma refeição às 12h25" parece uma cozinha que acabou cedo. Faltava um aviso de fechamento, dado por gente. Criaram um botão. Não voltaram à tela, e combinaram rever em três meses, com a contagem das ligações na mão.

::: exercicio Responda ao pedido de tempo real
A diretora de uma rede de clínicas escreve: "quero ver a fila de espera de todas as unidades em tempo real, no meu celular". As recepções já sabem a própria fila. Escreva a resposta, em até seis frases.
:::
::: solucao
Uma versão: "Consigo, e queria acertar o formato com você antes. Quando a fila de uma unidade passar do normal, o que você faria pelo celular, e até que horas isso ainda ajuda? Se for deslocar alguém de outra unidade, sugiro um aviso quando a espera passar de 40 minutos, enviado ao mesmo tempo a você e às duas coordenadoras que podem deslocar. Se for acompanhar, um resumo às 12h e às 18h mostra melhor do que o número do segundo. O que eu evitaria é uma tela ao vivo só na direção, porque ela gera ligações para quem está atendendo. Podemos testar o aviso por um mês e contar quantas vezes ele mudou algo?"

**Correção, de 0 a 5.** Pergunta que ação muda e até quando (2). Leva a informação a quem age, e não só a quem pediu (1). Oferece algo concreto, sem recusar o pedido (1). Propõe medir se serviu (1). Tire um ponto se a resposta começar por custo de máquina: a diretora pode pagar, e a pergunta é outra.
:::

**Um degrau acima.** Quem é especialista calcula o custo do minuto. Uma principal pergunta **de quem** é o minuto, porque a resposta diz para onde a informação deve ir. Quem dirige reconhece a origem do pedido. Everaldo queria a tela porque tinha sido o último a saber. O secretário cobrava dele uma resposta na hora, e ele passou a cobrança adiante, em tempo real, para nove pessoas com panela no fogo.

# agora
## Exercícios, da pia à prova de qualificação
::: exercicio Pior caso e média
Um lote roda a cada 20 minutos e leva 4. Qual é a idade média da tela e a máxima? Que parte dos eventos aparece em até 15 minutos?
:::
::: solucao
Média: $20/2 + 4 = 14$. Máxima: 24. Aparecem em até 15 minutos os que esperam até 11 pelo próximo corte: $11/20 = 55\%$. A média de 14 dentro de um limite de 15 esconde que 45% passam dele.
:::

::: exercicio O melhor intervalo
Cada rodada custa R\$ 0,80. Um minuto de atraso médio custa R\$ 6 por dia. Ache o melhor intervalo, em um dia de 1.440 minutos. O chefe prefere 30 minutos, "que é redondo". Quanto isso custa a mais?
:::
::: solucao
$I^* = \sqrt{2 \cdot 0{,}80 \cdot 1440/6} = \sqrt{384} \approx 19{,}6$ minutos. A parte que depende do intervalo custa $2\sqrt{0{,}80 \cdot 1440 \cdot 6/2} \approx 117{,}60$ por dia. Com 30 minutos, $k = 30/19{,}6 \approx 1{,}53$, e o fator é $(1{,}53 + 0{,}653)/2 \approx 1{,}09$: cerca de 9% a mais, uns R\$ 11 por dia. Aceite os 30 minutos e gaste a discussão em outra coisa.
:::

::: exercicio Junta ou não junta?
Diga se dá para calcular o resultado do dia a partir dos resultados dos lotes, e, se não der, o que guardar a mais: (a) maior venda; (b) número de clientes diferentes; (c) segunda maior venda; (d) variação entre a primeira e a última leitura.
:::
::: solucao
(a) Dá: o maior dos maiores. (b) Não dá com a contagem: a mesma pessoa pode estar em dois lotes. Guarde o conjunto, ou um resumo aproximado dele. (c) Não dá só com a segunda. Guarde as duas maiores de cada lote. (d) Não dá com a variação de cada lote, porque falta o salto entre a última leitura de um e a primeira do outro. Guarde a primeira e a última.
:::

::: exercicio A noite que não coube
Uma rotina noturna usa 5 das 6 horas disponíveis. Falhou na segunda, na terça e na quarta, e foi consertada na quinta à tarde. Quando ela fica em dia? O dono do sistema propõe rodar os quatro dias em paralelo na quinta à noite. O que você pergunta?
:::
::: solucao
Acúmulo: 15 horas. Sobra por noite: 1 hora. São 15 noites além da normal, pela fórmula $3 \cdot 6 \cdot \frac{5/6}{1/6} = 90$ horas de janela, ou 15 noites de 6 horas.

Sobre o paralelo: a máquina aguenta quatro ao mesmo tempo, ou a rotina usa toda a máquina? O dia é um parâmetro, ou o programa lê "hoje"? A terça depende do resultado da segunda, como em um saldo? Se depende, o paralelo está errado, e não só lento. Uma saída comum é pedir a janela do fim de semana e rodar os dias em ordem.
:::

::: exercicio Nível de qualificação: escolher sob dúvida
Você tem só duas opções. Lote de 10 minutos: custa 4.000 por mês. Fluxo: 16.000. A perda depende de um golpe em que o dinheiro sai em $T$ minutos, e cada golpe pego a tempo evita uma perda de 500. São 60 golpes por mês. O lote leva 1 minuto para rodar, e o fluxo avisa em cerca de 1 minuto. Ninguém sabe $T$: a segurança diz "uns 5 minutos", e a área de atendimento, "mais de 15".
1. Escreva o custo total de cada opção em função de $T$.
2. Para que valores de $T$ cada uma ganha?
3. O que você faria antes de escolher?
4. E se o golpista souber do intervalo?
:::
::: solucao
**1.** O lote pega a tempo a parte $q(T) = \min\left(1, \max\left(0, \frac{T - 1}{10}\right)\right)$. O custo é $4.000 + 30.000\,(1 - q)$. O fluxo pega todos com $T > 1$, e custa 16.000.

**2.** O lote ganha quando $30.000\,(1 - q) < 12.000$, isto é, $q > 0{,}6$, ou $T > 7$. Com $T = 5$, o lote custa 22.000 e perde. Com $T = 15$, custa 4.000 e ganha com folga. Abaixo de 1 minuto, nenhum pega nada, e o fluxo gasta 16.000 para perder o mesmo.

**3.** Medir $T$ nos casos passados: a hora do golpe e a hora da saída do dinheiro. São 60 por mês, então uma tarde de trabalho resolve. O valor dessa medida é grande, porque as duas opiniões caem em lados opostos do 7. Se $T$ variar muito entre os casos, use a distribuição inteira, e não a média: o que importa é a média de $q(T)$.

**4.** Se o golpista souber que o corte é às horas redondas, ele começa logo depois do corte, e $q$ vira 0 para $T < 11$. Um intervalo sorteado aproxima de novo a fórmula. O fluxo não tem esse problema. É um argumento a favor dele que não aparece no custo médio.

**Correção, de 0 a 10.** Escreve $q(T)$ com os dois limites (3). Acha o 7 (2). Propõe medir $T$ antes de comprar, e explica por que a medida decide (2). Usa a distribuição, e não a média (1). Trata o adversário (2). Quem escolhe o fluxo "por segurança", sem olhar o caso $T < 1$, fica no máximo com 5.
:::

## Um roteiro de pesquisa que cabe em um mês
**Pergunta.** Que parte das atualizações do seu painel mais frequente muda alguma decisão?

**Dado.** Escolha um painel que se atualiza a cada poucos minutos. Por quatro semanas, registre as ações tomadas por causa dele: hora, pessoa, o que foi feito. Registre também quantas vezes ele foi aberto.

**Método.** Calcule a idade do dado no momento de cada ação. Pergunte à pessoa se teria agido igual com o dado de uma hora antes. Compare o intervalo atual com o mais lento que manteria as mesmas ações.

**Ameaças à validade.** Quem sabe da pesquisa passa a justificar o painel. Ações raras e valiosas podem não ocorrer em quatro semanas: procure as do último ano na memória da equipe. E a resposta "teria agido igual" é uma opinião.

**O que mudaria a conclusão.** Uma única ação rara que pague o ano inteiro. Por isso, conte valor, e não só número de ações.

# lembrar
## O que é prova, o que é medida e o que é escolha
| Afirmação | De que tipo é |
|---|---|
| A idade média é meio intervalo mais o processamento | provado, com lotes regulares |
| O melhor intervalo cresce com a raiz do preço da rodada | provado, com minuto de valor constante |
| Errar o intervalo pelo dobro custa 25% da parte variável | provado, nas mesmas condições |
| Só se junta por pedaços o cálculo em que trocar pedaços iguais não muda o todo | provado |
| Mandar mais atualizações pode envelhecer a tela | provado e simulado, para uma fila com chegadas ao acaso |
| Um lote atrasado interferiu no seguinte e afetou milhões de contas | documentado por um regulador |
| Quanto vale o minuto, e de quem ele é | escolha, com quem age na sala |

**Até onde lemos.** Das 16 obras desta aula, cinco foram lidas só no resumo: a de Harris, a de Young, a de Kaul e colegas, a de Pierce e colegas e a de Mark e colegas. A de Budish e colegas foi lida na versão preliminar de 2013, que propõe intervalos de um segundo; o resumo da versão publicada fala em um décimo de segundo.

::: debate Lote por padrão ou fluxo por padrão?
**Lote por padrão**, defende esta aula: custa menos, é mais direto de refazer, e a maior parte das decisões não muda em minutos.

**Fluxo por padrão**, dizem os que constroem os motores. Akidau e colegas propõem trabalhar sempre como se os dados nunca estivessem completos, porque é o que acontece na prática, e tratar o atraso e o custo como ajustes do mesmo programa [@akidau2015, p. 1792 e 1793]. Com um programa só, passar de diário a contínuo não pede reescrita.

As duas posições se encontram em um conselho: **escreva o cálculo de modo que ele se junte por pedaços, e deixe o intervalo ser um parâmetro.** Rode em lote enquanto o lote bastar. A escolha deixa de ser um casamento.
:::

## Problemas em aberto
::: aberto Escolher o intervalo enquanto a carga muda
O melhor intervalo muda ao longo do dia, e quase todo mundo o fixa uma vez. Lília Sampaio, em seu doutorado na Universidade Federal de Campina Grande, tratou parte do problema com teoria de controle: um controlador observa a vazão de um sistema de lotes curtos e ajusta as máquinas, com uma versão que pesa desempenho e custo juntos. Ela conclui que combinar os dois objetivos foi melhor do que ter dois controladores separados, e que escolher o peso de cada um continua sendo uma parte importante da decisão [@sampaio2022, p. 109 a 111]. **Pergunta:** e se o ajuste for o intervalo, e não o número de máquinas? **Ameaça:** ela testou com tarefas de tamanho parecido, em uma aplicação só.
:::
::: aberto Medir o valor de um minuto
Não encontramos nesta busca um estudo que meça, em empresas, quantas decisões mudam com o dado mais novo. **Método:** o roteiro de um mês acima, com um sorteio: metade das equipes recebe o painel com uma hora de atraso, sabendo disso. **Ameaça:** quem sabe do atraso muda o comportamento. **Mudaria a conclusão:** se as decisões piorarem muito com uma hora, o lote por padrão perde o apoio.
:::

## Para a segunda-feira
Escolha a atualização mais frequente que a sua equipe mantém. Escreva o nome de quem age com ela, a ação e até que horas ela ainda serve. Se faltar uma das três, proponha um intervalo maior por um mês e veja quem reclama. Se ninguém reclamar, você achou dinheiro.

A próxima aula, [aula:incremental], trata do que o lote lê: tudo de novo ou só o que mudou.
