# ideia
## A lei compara três médias que são tiradas de lugares diferentes
A fórmula $L = \lambda W$ tem três letras e três jeitos distintos de tirar média. É aí que mora quase toda confusão sobre ela.

::: definicao As três quantidades
Considere um sistema com uma fronteira clara: um conjunto de conexões, um serviço, um disco. Observe-o de 0 a $T$. Seja $N(t)$ a quantidade de itens dentro da fronteira no instante $t$, e seja $W_k$ o tempo que o item $k$ passa dentro dela.

- $L$ é a média **no tempo** de $N(t)$: a área sob a curva de $N$, dividida por $T$.
- $\lambda$ é a quantidade de chegadas dividida por $T$.
- $W$ é a média **entre itens** dos $W_k$: cada item conta uma vez, tenha ficado pouco ou muito.
:::

Quem olha um painel a cada dez segundos mede $L$. Quem soma a duração de cada requisição e divide pela quantidade mede $W$. São pessoas olhando para direções diferentes do mesmo desenho, e a lei diz que os dois olhares precisam concordar. John Little explicou o motivo em uma frase, cinquenta anos depois do artigo original: quem está na fila, e por isso é contado, está ao mesmo tempo acumulando minutos de espera [@little2011, p. 538].

## A primeira prova famosa tinha uma falha
A relação era usada em pesquisa operacional antes de alguém demonstrá-la em geral. O físico Philip Morse notou que faltava uma prova geral; seu aluno John Little publicou uma em 1961 [@little1961]. O artigo virou um dos mais citados da área e deu nome à lei.

A revisão de Ward Whitt, de 1991, conta uma parte menos conhecida. A demonstração de 1961 tinha uma falha séria, apontada por Shelby Brumelle: exigia que o processo visto pelos clientes e o processo visto pelo relógio fossem estacionários ao mesmo tempo, o que em geral não acontece. Segundo Whitt, a primeira prova correta foi a de William Jewell, baseada nos instantes em que o sistema esvazia [@whitt1991, p. 249]. Shaler Stidham depois retirou quase toda a probabilidade do argumento: em 1974 ele publicou uma prova sobre uma única trajetória observada, com o título otimista de "última palavra" [@stidham1974]. O próprio Little registra que não foi a última [@little2011, p. 541].

A história importa por causa do que ela mostra. O enunciado sobreviveu à falha da prova, e a versão que ficou precisa de **menos** suposições que a primeira. É ela que você vai demonstrar mais adiante.

## O que cada prova pede e o que cada uma entrega
Dizer que "a lei vale sempre" esconde um desacordo útil. O artigo de 1961 supõe que o número de itens, as permanências e os intervalos entre chegadas formam processos estritamente estacionários, com médias finitas, e que a sequência de intervalos é ergódica: uma única observação longa revela a média verdadeira [@little1961, p. 384]. São cinco páginas, e o próprio autor avisa que a estacionariedade provavelmente não é a exigência mais fraca possível [@little1961, p. 387].

| Caminho | O que supõe | O que entrega |
|---|---|---|
| Little, 1961 | processos estacionários, médias finitas, chegadas ergódicas | igualdade das médias, com a falha que Brumelle corrigiu |
| Jewell | o sistema esvazia de tempos em tempos | igualdade das médias, sem exigir regime estacionário |
| Stidham, por trajetória | existem os limites de chegada e de permanência média, finitos | existe o limite da lotação, e vale a igualdade |
| Franken, estacionário | a sequência de chegadas e permanências é estacionária | constrói o processo da lotação e iguala as *esperanças* |
| Medida em janela | nada além do registro completo da janela | igualdade exata, sem dizer nada sobre o futuro |

As quatro primeiras linhas seguem a revisão de Whitt [@whitt1991, p. 240-249]; a última, a discussão de Little [@little2011, p. 537-539]. Os especialistas não contam a história do mesmo jeito. Whitt fala em falha séria. Ronald Wolff e Yi-Ching Yao, mais de vinte anos depois, tratam a versão de 1961 "aperfeiçoada por Brumelle" como uma terceira família legítima, híbrida entre as outras duas, e dizem que ela é mais fácil de provar que a estacionária, que em troca entrega mais [@wolff2013, p. 267-268].

Para quem opera um serviço, a diferença é concreta. A prova por trajetória fala do *seu* registro, com as suas semanas ruins. A prova estacionária fala do valor esperado de um modelo, e é dela que você precisa para afirmar algo sobre uma capacidade que ainda não existe.

## Lei ou tautologia?
Little e Stephen Graves respondem à provocação sem rodeio: a fórmula é um teorema, logo uma tautologia, e não faz sentido coletar dados no chão de fábrica para testá-la. A lei da gravitação precisa de medição dos dois lados; esta não [@little2008, p. 85].

A consequência é prática. Se os seus três números não fecham, a lei não foi refutada. Ou as hipóteses não valem, ou alguma medida está errada. E, quando fecham, você não descobriu nada sobre o sistema além de que os instrumentos concordam. Guarde isso para a parte em que estudos de equipes e de hospitais usam a fórmula como explicação.

## A mesma relação com três sotaques
| Área | Forma usual | O que se costuma controlar |
|---|---|---|
| Teoria das filas | $L = \lambda W$ | a chegada, vista como dada |
| Operações e fábricas | vazão = trabalho em andamento ÷ tempo de ciclo | o trabalho em andamento [@little2011, p. 545] |
| Desempenho de computadores | $N = X R$ | a vazão $X$, medida nas saídas [@denning1978, p. 236] |

A troca de letra esconde uma troca de ponto de vista. Na fila, $\lambda$ é o que o mundo manda. Na fábrica, a vazão é o que o sistema entrega. Em regime estável as duas são iguais. Fora dele, divergem, e a diferença é a fila que cresce.

A lei também existe longe dos servidores. Em redes, a quantidade de dados em trânsito é a banda vezes o atraso; quando esse produto passa de 64 KiB, o campo original de janela do TCP não dá conta, e foi preciso uma extensão da norma para usar o link inteiro [@rfc7323]. Em supercomputação, a concorrência necessária é a banda da memória vezes a sua latência, forma que David Bailey atribui a Burton Smith e demonstra a partir da lei de Little [@bailey1997, p. 2].

## O que ela não diz
- **Não diz quem causa quem.** Com $L = 45$, você não sabe se a chegada subiu, se o tempo subiu ou se alguém limitou a fila. A lei é uma igualdade entre medidas, como a que liga área, base e altura.
- **Não diz nada sobre o pico.** Ela relaciona médias. O tamanho do conjunto de conexões é uma decisão sobre variação, e a variação precisa de outra teoria.
- **Não é uma lei de filas.** O artigo de 2011 lembra que ela vale em uma adega, onde nada é atendido [@little2011, p. 539]. Na aula [aula:ordemgrandeza] ela apareceu em um arquivo de comprovantes: chegada por dia vezes dias guardados.

# imagine
## O museu acerta no mecanismo e esconde a causa
A imagem acerta no ponto central: segurar as pessoas por mais tempo lota as salas tanto quanto vender mais ingressos. Também acerta ao pôr a fronteira na porta, onde dá para contar.

Ela engana em dois lugares. No museu, a visita não fica mais lenta porque há mais gente; no banco de dados, fica. A lotação aumenta o tempo, e o tempo aumenta a lotação. Além disso, o museu fecha à noite e começa o dia vazio. Um serviço que nunca esvazia tem itens que entraram antes de você começar a medir, e eles aparecem na conta.

# preveja
## O erro comum é multiplicar por um tempo que não é o da lei
A pergunta da aula tem três respostas, e 45 sai de uma regra de três. Não encontrei estudo que meça como as pessoas erram essa previsão, então os três tropeços abaixo são observação da aula, cada um ligado a uma propriedade que se demonstra.

**Usar a mediana no lugar da média.** O painel mostra o p50, que é a mediana. Se 80% das consultas levam 100 ms e 20% levam 1.065 ms, a mediana é 100 ms e a média é 293 ms. Com 50 por segundo, a mediana prevê 5 conexões e a realidade usa 14,65. A lei pede a média, porque a área sob a curva é uma soma.

**Contar só o tempo de processamento.** Se a fronteira é o conjunto de conexões, $W$ é o tempo com a conexão na mão. Se a fronteira inclui quem espera por conexão, $W$ inclui a espera, e $L$ também. Os dois usos são válidos. Misturar o $L$ de um com o $W$ do outro não é.

**Inverter a causa.** "Se eu dobrar as conexões, dobro a vazão" lê a lei como $\lambda = L/W$ e supõe que $W$ fica parado. Quando o gargalo é o banco, dobrar $L$ dobra $W$ e a vazão não muda. A igualdade continua verdadeira o tempo todo; a previsão é que estava errada.

## Quem manda na chegada muda a resposta
Na aula, a chegada não depende da lentidão: 50 por segundo, aconteça o que acontecer. Isso é um **sistema aberto**. Em um **sistema fechado**, há um número fixo de usuários, e cada um só faz o próximo pedido depois de receber a resposta. Se tudo fica três vezes mais lento, os usuários pedem menos, e a lotação não triplica.

Bianca Schroeder, Adam Wierman e Mor Harchol-Balter mostraram que os dois modelos, com a mesma carga e o mesmo trabalho por pedido, podem dar tempos de resposta com ordens de grandeza de diferença [@schroeder2006a, seção 4.1]. O detalhe prático incomoda: eles classificaram dezenas de geradores de carga conhecidos e muitos são fechados [@schroeder2006a, tabela 1]. Um teste feito com 100 usuários virtuais responde a uma pergunta diferente da que a internet faz.

# rodar
## Sobre um intervalo que começa e termina vazio, a lei é uma conta de área
::: teorema Lei de Little em um intervalo vazio nas pontas
Se o sistema está vazio em 0 e em $T$, e $n$ itens passaram por ele, então $L = \lambda W$ exatamente.
:::
::: demonstracao
Desenhe cada item como uma barra de altura 1 que vai da chegada à saída. Em um instante $t$, a quantidade de barras cortadas por uma linha vertical é $N(t)$. Logo a área total é $\int_0^T N(t)\,dt$. Somando por item, a mesma área é $\sum_{k=1}^{n} W_k$. Então
$$ L = \frac{1}{T} \int_0^T N(t)\,dt = \frac{1}{T} \sum_{k=1}^{n} W_k = \frac{n}{T} \cdot \frac{1}{n} \sum_{k=1}^{n} W_k = \lambda W \qquad \blacksquare $$
:::

Little apresenta essa versão em 2011 e insiste em duas consequências [@little2011, p. 538]. A chegada pode variar à vontade ao longo do dia. E a ordem de atendimento não importa: por chegada, ao contrário ou por prioridade, a soma das barras é a mesma.

## Em uma janela qualquer, sobra um termo de borda
Um serviço que não fecha nunca oferece um intervalo vazio. O que muda?

::: teorema Lei de Little com bordas
Em uma janela $[0, T]$, sejam $\lambda$ e $W$ calculados com os itens que **chegam** na janela. Seja $E$ a soma dos tempos, dentro da janela, dos itens que já estavam lá em 0. Seja $S$ a soma dos tempos, depois de $T$, dos itens que chegaram na janela. Então
$$ L = \lambda W + \frac{E - S}{T} $$
:::
::: demonstracao
A área sob $N$ dentro da janela é feita de duas partes. Os itens que já estavam lá contribuem com $E$. Cada item que chega na janela contribui com $W_k$ menos o trecho da sua barra que passa de $T$; somando, $\sum W_k - S$. Logo $\int_0^T N\,dt = \sum W_k + E - S$. Divida por $T$ e use $\sum W_k = \lambda T \cdot W$. $\blacksquare$
:::

```svg alt="Sete barras horizontais, uma por requisição, e uma janela entre duas linhas verticais. Duas barras já estavam abertas antes da janela e duas passam do fim dela." legenda="Cada barra é uma requisição, da chegada à saída. As azuis cabem na janela. As rosa já estavam abertas e somam na lotação sem contar como chegada. O trecho amarelo tracejado fica depois da janela: entra no tempo médio e não na lotação."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="100" y="36" width="200" height="176" fill="#17202c"/><path d="M100 28V218M300 28V218" stroke="#a9b7c6" stroke-width="2"/><g stroke-width="12"><path d="M50 52H100" stroke="#5b3a4a"/><path d="M100 52H150" stroke="#f472b6"/><path d="M70 76H100" stroke="#5b3a4a"/><path d="M100 76H190" stroke="#f472b6"/><path d="M118 100H200M150 124H238M190 148H272" stroke="#6aaeff"/><path d="M232 172H300M262 196H300" stroke="#6aaeff"/><path d="M302 172H340M302 196H372" stroke="#facc15" stroke-dasharray="7 4"/></g><g font-size="15" fill="#e6edf3" text-anchor="middle"><text x="100" y="20">0</text><text x="300" y="20">T</text><text x="200" y="238">janela medida</text></g><text x="20" y="104" font-size="15" fill="#f472b6">entraram</text><text x="20" y="122" font-size="15" fill="#f472b6">antes (E)</text><text x="312" y="134" font-size="15" fill="#facc15">saem</text><text x="312" y="152" font-size="15" fill="#facc15">depois (S)</text></svg>
```

O termo de borda divide por $T$ e some em janelas longas, desde que as durações não cresçam junto. Em janelas curtas ele pode dominar.

## De onde vêm os 0,9 de diferença da aula
A aula prevê 43,9 e mede 44,8 com o banco lento. O texto curto diz que a diferença vem da medição. Agora dá para prestar conta de cada pedaço.

```python rodar
from random import Random

A, B = 5000, 20000
T = B - A


def medir():
    sorteio = Random(4)
    pedidos = [(i * 20, sorteio.randrange(100, 500) * 3) for i in range(1000)]
    prevista = sum(d for _, d in pedidos) / len(pedidos) / 20
    chegadas = sum(d for c, d in pedidos if A <= c < B) / T
    entram = sum(min(c + d, B) - A for c, d in pedidos if c < A < c + d) / T
    saem = sum(c + d - B for c, d in pedidos if A <= c < B < c + d) / T
    area = sum(max(0, min(c + d, B) - max(c, A)) for c, d in pedidos) / T
    fotos = [sum(c <= t < c + d for c, d in pedidos) for t in range(A, B, 10)]
    return prevista, chegadas, entram, saem, area, sum(fotos) / len(fotos)


prevista, chegadas, entram, saem, area, amostras = medir()
print(f"taxa x tempo médio de todos    {prevista:.2f}")
print(f"taxa x tempo de quem chegou    {chegadas:.2f}")
print(f"mais quem já estava lá         {entram:+.2f}")
print(f"menos o que passa do fim       {-saem:+.2f}")
print(f"lotação exata, pela área       {area:.2f}")
print(f"lotação por amostras de 10 ms  {amostras:.2f}")
```

São três causas. As consultas que chegaram na janela eram, por sorte, mais demoradas que a média geral (43,94 para 44,31). As bordas somaram 0,28. E olhar a cada 10 ms arredonda cada duração para cima: uma consulta de 301 ms aparece em 31 fotografias, como se durasse 310. Isso soma os últimos 0,23. Nenhuma parte da diferença é erro da lei. As três são erros de **medição**, e em produção as três existem.

## O mesmo problema já virou controvérsia entre especialistas
O arredondamento das fotografias a cada 10 ms parece detalhe de programador. Em sistemas de tempo discreto, em que tudo acontece em instantes contados, ele gerou afirmações na literatura de que a lei de Little falha sob certas regras de atendimento. Muhammad El-Taha reexaminou o assunto em 2025 e concluiu que a lei vale em todos os casos, desde que lotação e permanência sejam medidas nos *mesmos* instantes de observação. Quando se mistura a permanência real com a lotação vista em outra convenção, aparece um erro de até uma unidade de tempo por item [@eltaha2025, p. 20-21].

É o caso da aula. A duração vem do relógio em milissegundos, e a lotação vem de uma grade de 10 ms. Meça a duração na mesma grade, contando em quantas fotografias cada consulta aparece, e a parcela de 0,23 desaparece. As bordas continuam lá.

## A lei como detector de mentira em dados publicados
Uma identidade serve para conferir instrumentos. Denning e Buzen já listavam esse uso em 1978: se as medidas não obedecem à identidade, há erro nos dados, no jeito de medir ou em uma suposição [@denning1978, p. 229]. Neil Gunther e Mohit Chawla publicaram medições de um servidor de aplicação Java na nuvem, em intervalos de 300 segundos: vazão, tempo médio de resposta e quantidade de requisições simultâneas. O texto afirma que o produto dos dois primeiros confere com o terceiro [@gunther2018, p. 2]. Dá para refazer com as dez linhas da tabela 2 [@gunther2018, p. 3].

```sql rodar
create table medido (vazao double, tempo_s double, simultaneas double);
insert into medido values
  (502.171674, 0.336740, 170.266663), (494.403035, 0.355975, 175.375000),
  (509.541751, 0.360924, 188.866669), (507.089094, 0.367479, 188.437500),
  (532.803039, 0.362905, 191.466660), (528.587722, 0.366283, 201.187500),
  (533.439054, 0.378207, 202.600006), (531.708059, 0.392556, 208.187500),
  (532.693783, 0.379749, 203.266663), (519.748550, 0.381078, 200.937500);
select round(vazao * tempo_s, 1) as pela_lei,
       round(simultaneas, 1) as na_tabela,
       round(100 * (vazao * tempo_s / simultaneas - 1), 1) as diferenca_pct
from medido;
```

Nove das dez diferenças ficam abaixo de 3%, e a maior chega a 3,8%. Para dados de produção, é uma boa concordância; não é a identidade que o artigo descreve. O texto não explica o desvio, e as causas do experimento anterior são candidatas naturais. Se um painel seu mostrar 30% de diferença, a primeira suspeita deve ser a fronteira: a taxa conta uma coisa, o tempo mede outra.

## Dá para estimar o tempo sem cronometrar ninguém
Contar chegadas e olhar a lotação custa pouco. Cronometrar cada requisição custa mais, e em um sistema antigo pode ser impossível. A lei permite trocar um pelo outro: $W \approx L/\lambda$. Falta dizer com que confiança.

Kim e Whitt sugerem dividir o período em blocos, calcular a razão em cada bloco e tratar os resultados como uma amostra [@kim2013, p. 1031]. O programa simula uma hora de consultas, com 80% rápidas e 20% lentas, em 20 blocos de 3 minutos.

```python rodar
from random import Random

BLOCOS, DURACAO = 20, 180


def observar():
    sorteio = Random(1)
    fim = BLOCOS * DURACAO
    area, chegadas, duracoes = [0.0] * BLOCOS, [0] * BLOCOS, []
    agora = -5.0
    while (agora := agora + sorteio.expovariate(50)) < fim:
        duracao = 0.1 if sorteio.random() < 0.8 else 1.065
        if agora >= 0:
            chegadas[int(agora // DURACAO)] += 1
            duracoes.append(duracao)
        inicio, saida = max(agora, 0.0), min(agora + duracao, fim)
        while inicio < saida:
            bloco = int(inicio // DURACAO)
            corte = min(saida, (bloco + 1) * DURACAO)
            area[bloco] += corte - inicio
            inicio = corte
    return [1000 * a / c for a, c in zip(area, chegadas)], 1000 * sum(duracoes) / len(duracoes)


blocos, cronometrado = observar()
centro = sum(blocos) / BLOCOS
desvio = (sum((x - centro) ** 2 for x in blocos) / (BLOCOS - 1)) ** 0.5
print(f"sem cronômetro: {centro:.1f} ms, mais ou menos {2.093 * desvio / BLOCOS**0.5:.1f}")
print(f"com cronômetro: {cronometrado:.1f} ms")
```

O número 2,093 é o ponto da distribuição t de Student para 95% de confiança com 20 blocos. O intervalo contém o valor cronometrado, e tem largura de pouco mais de 1% do tempo médio. Isso funciona porque o bloco de 180 segundos é muito maior que a consulta mais longa, de cerca de um segundo, e o efeito das bordas quase some. Com blocos de 2 segundos ele voltaria.

## A janela curta erra mesmo quando a média está certa
O experimento anterior funcionou porque os blocos eram longos. Quão longos precisam ser? Kim e Whitt mediram isso na central de atendimento de um banco, com permanência média de cerca de 3,4 minutos, comparando o tempo cronometrado com o tempo calculado por $L/\lambda$. A diferença relativa média foi de 20,3% em janelas de 3 minutos, 5,6% em janelas de 30 e 0,5% em janelas de 300 [@kim2013, p. 1037-1038].

O programa abaixo repete a comparação em um modelo limpo: chegadas de Poisson com a taxa daquela central, permanências exponenciais e nenhuma fila.

```python rodar
from random import Random

TAXA, PERMANENCIA = 9.33, 3.38
sorteio = Random(5)


def uma_janela(minutos):
    area = soma = 0.0
    chegaram, marca = 0, sorteio.expovariate(TAXA * PERMANENCIA)
    while marca < 1:
        area += min(sorteio.expovariate(1 / PERMANENCIA), minutos)
        marca += sorteio.expovariate(TAXA * PERMANENCIA)
    agora = sorteio.expovariate(TAXA)
    while agora < minutos:
        duracao = sorteio.expovariate(1 / PERMANENCIA)
        chegaram, soma = chegaram + 1, soma + duracao
        area += min(duracao, minutos - agora)
        agora += sorteio.expovariate(TAXA)
    return area / chegaram, soma / chegaram


def erro_medio(minutos, vezes):
    pares = [uma_janela(minutos) for _ in range(vezes)]
    return sum(abs(a - b) / a for a, b in pares) / vezes


for minutos, vezes in ((3, 2000), (30, 2000), (300, 200)):
    print(f"janela de {minutos:>3} min: {erro_medio(minutos, vezes):.1%} de diferença")
```

Na janela de 3 minutos, o modelo dá praticamente o número publicado. Nas mais longas dá menos, e há um motivo provável, que é leitura nossa: os dados reais têm horas em que a chegada sobe e desce, e o modelo não. Quando a chegada cresce, quem sai depois do fim pesa mais que quem já estava no começo, e o erro ganha direção.

A regra que se tira: a janela precisa ser muito maior que a permanência. O erro da borda cai na proporção de $1/T$. Se a janela dobra, ele cai pela metade.

## Ajustar as definições fecha a conta e estraga o tempo
Há um jeito de zerar a borda por decreto: contar como chegada quem já estava lá e medir só o tempo dentro da janela. Kim e Whitt mostram o preço. No trecho estável do dia, com 20 blocos, a taxa ajustada foi de 11,16 por minuto contra 9,44, e a permanência ajustada foi de 2,86 minutos contra 3,38: erros de 18% e 15% que se cancelam no produto [@kim2013, p. 1038]. Cada pessoa que atravessa a divisa entre dois blocos vira duas chegadas curtas.

O mesmo estudo mostra por que a escolha do trecho importa. No dia inteiro, a permanência média foi estimada em 4,18 minutos, mais ou menos 0,56. Entre 10 e 16 horas, em 3,39, mais ou menos 0,15 [@kim2013, p. 1035]. O intervalo largo é um aviso: ele denuncia que o dia não é um regime só.

::: limite O que esse método supõe
Os blocos precisam ser quase independentes e ter médias de distribuição quase normal, e os autores recomendam conferir isso simulando um modelo parecido [@kim2013, p. 1038]. No teste deles, com 1.000 repetições, a cobertura do intervalo de 95% ficou entre 94% e 96% quando havia folga de atendentes, e caiu para perto de 91% com pouca folga e 20 blocos [@kim2013, p. 1037]. Perto da saturação, a fila de um bloco invade o seguinte.
:::

# linhas
## Linha 6: o que "regime estável" quer dizer, e o que a prova exige
A linha 6 descarta os cinco primeiros segundos. A versão com limites da lei diz o que se ganha com janelas longas.

::: teorema Lei de Little em uma trajetória
Seja $A_1 \le A_2 \le \cdots$ a sequência de chegadas, com $n/A_n \to \lambda$ e $0 < \lambda < \infty$. Se a média $\frac{1}{n}\sum_{k \le n} W_k$ tende a $W < \infty$, então $\frac{1}{T}\int_0^T N(t)\,dt$ tende a $\lambda W$.
:::
::: demonstracao
Seja $a(T)$ a quantidade de chegadas até $T$. Como $n / A_n \to \lambda$, também $a(T)/T \to \lambda$.

*Limite superior.* Até $T$, cada item que chegou acumulou no máximo $W_k$. Logo $\int_0^T N \le \sum_{k \le a(T)} W_k$. Dividindo por $T$, o lado direito é $\frac{a(T)}{T} \cdot \frac{1}{a(T)}\sum_{k \le a(T)} W_k \to \lambda W$.

*Um item sozinho não pesa.* Seja $M_n$ a média dos $n$ primeiros $W_k$. Então $W_n/n = M_n - \frac{n-1}{n} M_{n-1} \to W - W = 0$. Como $A_n / n \to 1/\lambda > 0$, segue que $W_n / A_n \to 0$.

*Limite inferior.* Fixe $\varepsilon > 0$. Existe $m$ tal que $W_k \le \varepsilon A_k$ para todo $k \ge m$. Para esses itens, a saída é no máximo $(1+\varepsilon)A_k$. Portanto, todo item com $k \ge m$ que chegou até $T/(1+\varepsilon)$ já saiu em $T$, e a sua barra inteira está na área:
$$ \int_0^T N \;\ge\; \sum_{k=m}^{a(T/(1+\varepsilon))} W_k $$
Dividindo por $T$ e fazendo $T \to \infty$, o lado direito tende a $\frac{\lambda W}{1+\varepsilon}$, porque os $m-1$ termos que faltam somam uma constante. Como $\varepsilon$ é qualquer, o limite inferior é $\lambda W$, e os dois limites coincidem. $\blacksquare$
:::

O resultado, nesta forma por trajetória, é atribuído a Stidham; a revisão de Whitt traz a versão com as condições equivalentes [@whitt1991, p. 240]. A demonstração acima foi escrita para esta aula.

Leia as suposições pelo que falta nelas. Não há distribuição, independência, número de servidores nem ordem de atendimento. Há só a existência de duas médias finitas. É por isso que a resposta à pergunta de entrevista da aula tem três itens e nenhum deles fala de sorteio.

## Linha 7: contar pessoas é o caso particular de somar custos
A linha 7 soma 1 para cada consulta aberta. E se cada uma somasse os megabytes que ocupa?

::: teorema A relação geral
Suponha que o item $k$ gere um custo $f_k(t) \ge 0$ por unidade de tempo enquanto está no sistema, e nenhum fora dele. Seja $G_k = \int f_k(t)\,dt$ o custo total do item, com média $G$. Em um intervalo com o sistema vazio nas pontas, a média no tempo $H$ do custo total por instante satisfaz $H = \lambda G$.
:::
::: demonstracao
O custo no instante $t$ é $\sum_k f_k(t)$. Integrando de 0 a $T$ e trocando a ordem da soma finita com a integral, $\int_0^T \sum_k f_k = \sum_k G_k$. Dividindo por $T$, $H = \frac{n}{T} \cdot \frac{1}{n}\sum G_k = \lambda G$. $\blacksquare$
:::

Com $f_k = 1$, o custo de cada item é o seu tempo, e volta $L = \lambda W$. Whitt defende que a relação fundamental é esta, e que a lei de Little é o caso especial [@whitt1991, p. 236].

A troca compensa em projeto. Se cada consulta segura 8 MB durante os 293 ms, $G = \text{2,34}$ MB·s e a memória média em uso é $50 \times \text{2,34} = 117$ MB. Se segura 2 MB por 280 ms e 200 MB nos últimos 13 ms, $G = \text{0,56} + \text{2,6} = \text{3,16}$, e a média sobe para 158 MB, embora quase todo o tempo seja leve. A conta por item localiza o custo que o painel de lotação esconde.

## Uma fotografia do sistema mostra quem demora
Você entra no banco lento, pede a lista de consultas abertas e quase todas são pesadas. A conclusão natural é que o banco só recebe consulta pesada. A relação $H = \lambda G$ mostra o engano.

::: teorema Tempo de quem é visto
Em um intervalo com o sistema vazio nas pontas, escolha um instante ao acaso, com peso igual ao número de itens presentes, e um item ao acaso entre eles. A permanência total média do item escolhido é
$$ \frac{\sum_k W_k^2}{\sum_k W_k} = \frac{E[W^2]}{E[W]} = E[W]\,(1 + c^2) $$
em que $c$ é o desvio-padrão de $W$ dividido pela média.
:::
::: demonstracao
Atribua a cada item o custo $f_k(t) = W_k$ enquanto está dentro. O custo total do item é $G_k = W_k^2$, e $H = \lambda E[W^2]$ é a média no tempo da soma das permanências dos presentes. A quantidade média de presentes é $L = \lambda E[W]$. A razão é a média por presente. A última igualdade usa $E[W^2] = E[W]^2 + \operatorname{Var}[W]$. $\blacksquare$
:::

Com 80% das consultas em 100 ms e 20% em 1.065 ms, a média é 293 ms, e a consulta típica da fotografia dura 802 ms. As lentas são 20% do que chega e 73% do que se vê. Nenhum dos dois números está errado. Um responde "o que os clientes pedem?", o outro responde "o que ocupa as conexões?". Para escolher o que otimizar, use o segundo; para falar da experiência do cliente, o primeiro.

```svg alt="Duas faixas de mesma largura. Entre as consultas que chegam, 80% são rápidas e 20% lentas. Entre as que aparecem abertas em um instante, 27% são rápidas e 73% lentas." legenda="A faixa de cima conta quem chega; a de baixo, quem você encontra ao olhar o banco. A cor é a mesma classe nas duas. O que muda entre elas é o tempo de cada consulta."
<svg viewBox="0 0 400 210" font-family="system-ui"><rect width="400" height="210" fill="#0f1419"/><text x="20" y="34" font-size="16" fill="#e6edf3" font-weight="700">quem chega</text><rect x="20" y="46" width="288" height="36" rx="3" fill="#6aaeff"/><rect x="308" y="46" width="72" height="36" rx="3" fill="#f472b6"/><text x="164" y="70" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">rápidas 80%</text><text x="344" y="70" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">20%</text><text x="20" y="114" font-size="16" fill="#e6edf3" font-weight="700">quem aparece na fotografia</text><rect x="20" y="126" width="98" height="36" rx="3" fill="#6aaeff"/><rect x="118" y="126" width="262" height="36" rx="3" fill="#f472b6"/><text x="69" y="150" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">27%</text><text x="249" y="150" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">lentas 73%</text><text x="20" y="194" font-size="15" fill="#a9b7c6">rápidas: 100 ms</text><text x="380" y="194" font-size="15" fill="#a9b7c6" text-anchor="end">lentas: 1.065 ms</text></svg>
```

O efeito aparece em operação medida. Alfonso de Miguel-Arribas e Yamir Moreno estudaram um mês de registros de um armazém na Espanha e observaram que, em um instante qualquer, os paletes antigos estão representados em excesso entre os presentes. A idade média deles não ficava em valor fixo: subia no fim de semana e caía quando a expedição voltava [@miguel2026, p. 8]. É um armazém, um operador e um mês, como eles ressaltam, e o texto ainda é pré-publicação.

## Linha 11: por que 45, e não 15 mais alguma coisa
O programa multiplica todos os tempos por 3 e mantém a chegada. Isso é uma escolha do modelo. Em um banco de verdade, o tempo depende da própria lotação. Um modelo pequeno mostra o que muda: suponha que cada consulta simultânea acrescente uma fração $\alpha$ ao tempo de base $w_0$,

$$ W = w_0 (1 + \alpha L) \quad \Rightarrow \quad L = \frac{\lambda w_0}{1 - \alpha \lambda w_0} $$

A segunda igualdade sai de substituir $W$ em $L = \lambda W$ e isolar $L$. Com $\lambda w_0 = \text{14,65}$:

| $\alpha$ | Lotação média |
|---|---|
| 0 | 14,7 |
| 2% | 20,7 |
| 4% | 35,4 |
| 5% | 54,8 |
| 6% | 121 |
| 6,9% ou mais | não há equilíbrio |

De 4% para 6% de interferência, a lotação mais que triplica. O modelo é inventado e linear demais, mas o formato tem respaldo. Little descreve um servidor comercial em que filas grandes diminuem a velocidade de atendimento, o que aumenta as filas, em uma realimentação que apressa a falha [@little2011, p. 545]. **A lei vale em cada linha da tabela.** Ela não avisa que o equilíbrio está para acabar.

## Quando a chegada depende da saída
A tabela anterior supôs chegada constante. No sistema fechado, a lotação realimenta a chegada, e a conta muda de natureza. Tome o caso mais simples: $n$ usuários, um servidor com tempo de serviço exponencial de média $S$, e pausas exponenciais de média $Z$ entre um pedido e outro.

::: lema Quem chega vê um sistema com uma pessoa a menos
No sistema fechado com $n$ usuários, a distribuição da lotação do servidor vista por um pedido que chega é a distribuição no tempo do mesmo sistema com $n - 1$ usuários.
:::
::: demonstracao
Com $k$ pedidos no servidor, há $n-k$ usuários em pausa, e a taxa de chegada é $(n-k)/Z$. A taxa de saída é $1/S$ quando $k \ge 1$. Igualando os fluxos entre $k-1$ e $k$, a fração do tempo com $k$ pedidos é
$$ p_n(k) = C_n \, \frac{n!}{(n-k)!} \left(\frac{S}{Z}\right)^k $$
com $C_n$ escolhido para a soma dar 1. A fração das *chegadas* que encontram $k$ pedidos é proporcional a $p_n(k)$ vezes a taxa de chegada nesse estado, $(n-k)/Z$. O produto é proporcional a $\frac{n!}{(n-k-1)!}(S/Z)^k = n \cdot \frac{(n-1)!}{(n-1-k)!}(S/Z)^k$, que é proporcional a $p_{n-1}(k)$. Duas distribuições proporcionais são iguais. $\blacksquare$
:::

Junte o lema à lei de Little e tudo se calcula de um em um. Quem chega espera os que encontra e depois é atendido: $R_n = S(1 + L_{n-1})$. A lei no ciclo inteiro dá $X_n = n/(R_n + Z)$. A lei só no servidor dá $L_n = X_n R_n$. Comece com $L_0 = 0$.

```python rodar
SERVICO, PAUSA = 0.012, 1.0


def fechado(usuarios):
    lotacao = 0.0
    for n in range(1, usuarios + 1):
        resposta = SERVICO * (1 + lotacao)
        vazao = n / (resposta + PAUSA)
        lotacao = vazao * resposta
    return vazao, resposta


for usuarios in (10, 50, 85, 100, 200):
    vazao, resposta = fechado(usuarios)
    aberto = SERVICO / (1 - vazao * SERVICO)
    comparado = f"{aberto * 1000:7.0f} ms" if aberto < 60 else "sem limite prático"
    print(
        f"{usuarios:>3} usuários: {vazao:4.1f}/s, uso {vazao * SERVICO:5.1%}, "
        f"fechado {resposta * 1000:5.0f} ms, aberto {comparado}"
    )
```

A última coluna é o tempo de um sistema aberto com a *mesma* vazão. Até 58% de uso, quase não há diferença. Com 99%, o fechado responde em 210 ms e o aberto em mais de um segundo. O número de usuários funciona como um limite de fila escondido: nunca há mais de $n$ pedidos esperando.

Schroeder e colegas transformaram isso em princípio. Para a mesma carga, o tempo médio no sistema fechado é muito menor, porque o número fixo de usuários limita a fila; e aumentar esse número aproxima os dois modelos devagar, com diferença visível mesmo em mil usuários quando a demanda é muito variável [@schroeder2006a, seção 5.1]. Quem dimensiona pela curva do teste fechado subestima o que a internet vai exigir.

Denning e Buzen construíram a teoria geral dessas redes sem falar de probabilidade: exigem equilíbrio de fluxo e que a velocidade de cada recurso dependa só da sua própria fila [@denning1978, p. 227]. São suposições que se conferem no registro. O lema acima foi provado para um servidor e tempos exponenciais; não o use como teorema geral.

## Mudar a fronteira produz outras leis
A lei não diz onde a fronteira deve ficar. Cada escolha dá uma relação útil, e as três abaixo aparecem com esses nomes em Denning e Buzen [@denning1978, p. 235-237].

- **Fronteira em um único processador, sem a fila.** Dentro dela há 0 ou 1 pedido, e a média no tempo é a fração ocupada, $U$. O tempo dentro é o de serviço, $S$. Logo $U = \lambda S$: é a lei da utilização. Com 50 por segundo e 5 ms de processador, 25% de uso.
- **Fronteira em um recurso visitado várias vezes.** Se cada pedido faz $V$ leituras de disco, o disco recebe $\lambda V$ por segundo. É a lei do fluxo forçado.
- **Fronteira em tudo.** A lotação total é a soma das partes, $L = \sum_i L_i$. Dividindo por $\lambda$, o tempo total é a soma dos tempos por visita vezes as visitas: $W = \sum_i V_i W_i$.

Juntas, elas limitam o que um teste de carga consegue mostrar. Seja $D_i = V_i S_i$ o serviço que um pedido exige do recurso $i$, $D$ a soma deles e $D_{max}$ o maior. Com $n$ usuários que pensam por um tempo $Z$, a vazão obedece a

$$ X \le \min\left( \frac{1}{D_{max}},\; \frac{n}{D + Z} \right) $$

O primeiro limite vem de $U = X D_{max} \le 1$. O segundo vem da lei aplicada ao ciclo, $n = X(W + Z)$, com $W \ge D$. Suponha 5 ms de processador e 4 leituras de 3 ms por pedido, com 1 segundo de pausa. Então $D = 17$ ms, $D_{max} = 12$ ms, e os dois limites se cruzam em $n = \text{1,017} / \text{0,012} \approx 85$ usuários. Um teste com 50 usuários virtuais nunca passa de 49 pedidos por segundo, por melhor ou pior que seja o banco, enquanto o disco aguentaria 83. **O teste mediu a si mesmo.**

## Da média ao limite: quanto a lotação oscila
A decisão da aula é "30, o dobro das 15". O dobro é um palpite bom ou desperdício? Para responder é preciso supor algo sobre as chegadas, coisa que a lei nunca pediu.

::: teorema Lotação sem limite de vagas
Se as chegadas formam um processo de Poisson de taxa $\lambda$, os tempos são independentes com média $W$ e ninguém espera por vaga, então, em regime estável, $N$ segue uma distribuição de Poisson de média $\lambda W$, seja qual for a distribuição dos tempos.
:::
::: demonstracao
Olhe o sistema em um instante $t$, funcionando desde sempre. Um item que chegou há um tempo $u$ ainda está lá com probabilidade $p(u) = \Pr[W_k > u]$, independentemente dos outros. Separar os pontos de um processo de Poisson com moedas independentes, mesmo de viés variável, deixa outro processo de Poisson. A quantidade que restou é de Poisson, com média $\int_0^\infty \lambda\, p(u)\,du = \lambda E[W_k] = \lambda W$. $\blacksquare$
:::

A variância de uma Poisson é igual à média. O desvio-padrão é $\sqrt{\text{14,65}} \approx \text{3,8}$, e 30 fica a quatro desvios. A chance de precisar de mais de 30 é de cerca de 0,013%, enquanto a de precisar de mais de 15 é de 40%.

Esse argumento gera uma regra famosa: reserve $s = a + \beta\sqrt{a}$ vagas para uma carga média $a = \lambda W$, com $\beta$ entre 1 e 3 conforme o cuidado. A revisão de Johan van Leeuwaarden, Britt Mathijsen e Bert Zwart mostra por que a folga cresce com a raiz, e não na mesma proporção da carga: as flutuações naturais têm esse tamanho [@vanleeuwaarden2019, p. 3]. Com $a = 15$ e $\beta = 3$, a folga é de 78%. Com $a = 1.500$, é de 8%. **"O dobro da média" é prudente em um serviço pequeno e muito caro em um grande.**

Isso também pesa contra dividir. Seis serviços com média 15 cada, isolados, pedem $6 \times (15 + 3\sqrt{15}) \approx 160$ conexões. Juntos, com média 90, pediriam $90 + 3\sqrt{90} \approx 118$. A decisão da aula paga 180 por isolamento: um serviço lento não derruba os outros cinco. É um preço razoável, e agora ele tem número.

## Com vagas limitadas, a espera aparece antes do que se imagina
Quando há $s$ conexões e quem não encontra vaga espera, a fórmula clássica é a de Erlang. Ela supõe chegadas de Poisson e tempos com distribuição exponencial. A solução da aula usou chegadas quase regulares, então a comparação é instrutiva.

```python rodar
def chance_de_esperar(vagas, carga):
    """Fórmula C de Erlang, pela recorrência da fórmula B."""
    bloqueio = 1.0
    for k in range(1, vagas + 1):
        bloqueio = carga * bloqueio / (k + carga * bloqueio)
    return bloqueio / (1 - carga / vagas * (1 - bloqueio))


tempo_ms = 293
carga = 50 * tempo_ms / 1000
print(f"carga média: {carga:.2f} conexões")
for vagas in (15, 16, 18, 20, 23, 30):
    p = chance_de_esperar(vagas, carga)
    espera = p * tempo_ms / (vagas - carga)
    print(f"{vagas} vagas: {carga / vagas:.0%} de uso, {p:7.2%} esperam, média de {espera:6.1f} ms")
```

Com 16 conexões, a simulação da aula mediu 10 ms de espera. Com chegadas de Poisson e tempos exponenciais, são 140 ms: quatorze vezes mais, com a mesma média de chegada e de duração. A frase final da explicação curta ("chegadas mais irregulares pediriam mais folga") ganha tamanho. Com 23, cerca de 3% das consultas esperam. Entre 23 e 30, o que se compra é tranquilidade para dias fora do modelo.

```svg alt="Barras com a parcela de consultas que esperam por uma conexão: 90% com 15, 65% com 16, 31% com 18, 13% com 20, 3% com 23 e quase zero com 30." legenda="A lei de Little dá a posição da linha tracejada, 14,65. A altura das barras vem da fórmula de Erlang. As primeiras vagas além da média compram muito; as últimas, quase nada."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M30 200H385" stroke="#94a3b8" stroke-width="2"/><path d="M42 40V206" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><text x="36" y="28" font-size="15" fill="#facc15">média: 14,65</text><g fill="#6aaeff"><rect x="56" y="56" width="40" height="144" rx="3"/><rect x="112" y="97" width="40" height="103" rx="3"/><rect x="168" y="150" width="40" height="50" rx="3"/><rect x="224" y="179" width="40" height="21" rx="3"/><rect x="280" y="195" width="40" height="5" rx="2"/><rect x="336" y="199" width="40" height="1"/></g><g font-size="16" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="76" y="50">90%</text><text x="132" y="91">65%</text><text x="188" y="144">31%</text><text x="244" y="173">13%</text><text x="300" y="189">3%</text><text x="356" y="189">0%</text></g><g font-size="16" fill="#e6edf3" text-anchor="middle"><text x="76" y="220">15</text><text x="132" y="220">16</text><text x="188" y="220">18</text><text x="244" y="220">20</text><text x="300" y="220">23</text><text x="356" y="220">30</text></g><text x="206" y="243" font-size="15" fill="#a9b7c6" text-anchor="middle">conexões, e a parcela que espera</text></svg>
```

A dissertação de Frederico Alves, na UFMG, trata de uma situação que esse modelo ignora: atendentes de velocidades diferentes. Ali, usar a fórmula tradicional com a média das velocidades costuma errar mais que a aproximação proposta por ele [@alves2007]. É o caso de um conjunto de conexões que aponta para uma réplica rápida e uma lenta.

## O prazo limita a lotação, e o limite de vagas limita a vazão
A decisão da aula tem dois números além das 30 conexões: espera de até 200 ms e recusa depois disso. A lei diz o que cada um compra.

::: teorema Prazo como teto de lotação
Se nenhum item fica mais que $\tau$ dentro da fronteira, então $N(t)$ nunca passa da quantidade de chegadas nos últimos $\tau$, e $L \le \lambda \tau$.
:::
::: demonstracao
Quem está dentro em $t$ chegou depois de $t - \tau$, senão já teria saído; isso dá a primeira afirmação. A segunda segue de $W \le \tau$ em $L = \lambda W$. $\blacksquare$
:::

Ponha a fronteira na fila de espera. Com 50 chegadas por segundo e 200 ms, a fila tem no máximo 10 pedidos em média, qualquer que seja o estado do banco. Sem prazo, ela não tem teto.

Agora ponha a fronteira nas conexões. Com o banco 3 vezes mais lento, $W = \text{0,879}$ s e $L \le 30$. A vazão atendida é $\lambda' = L/W \le 30/\text{0,879} \approx 34$ por segundo. Das 50 que chegam, ao menos 16 por segundo serão recusadas, perto de um terço. O preço que a aula descreve como "parte das consultas" tem esse tamanho, calculado antes do incidente. Se os clientes tentarem de novo, a chegada sobe, e o assunto passa a ser o da aula [aula:cascata].

## Quando a fila conta a história dos percentis
A média não responde à pergunta do cliente que esperou demais. Há uma versão da lei que liga as **distribuições** de $N$ e $W$. R. Haji e Gordon Newell a obtiveram em 1971, com hipóteses que Little chama de bastante restritivas [@little2011, p. 542]. Julian Keilson e Les Servi exploraram o caso de Poisson [@whitt1991, p. 264]; Dimitris Bertsimas e Daisuke Nakazato trataram casos mais gerais e usos em cálculo [@bertsimas1995].

::: teorema Lei distribucional, chegadas de Poisson
Suponha chegadas de Poisson de taxa $\lambda$, saídas uma a uma e na ordem de chegada, e que o tempo $W$ de cada item não dependa das chegadas posteriores a ele. Em regime estável, a quantidade $N$ no sistema tem a distribuição do número de chegadas durante um tempo $W$: dado $W = w$, é uma Poisson de média $\lambda w$.
:::
::: demonstracao
Quando um item sai, quem fica para trás é exatamente quem chegou durante a permanência dele, porque as saídas seguem a ordem de chegada. Como $W$ não depende das chegadas posteriores, essa quantidade é, dado $W=w$, uma Poisson de média $\lambda w$. Isso descreve a lotação *deixada por quem sai*. Falta passar para um instante qualquer. A lotação muda de um em um, então cada subida de $k$ para $k+1$ é seguida, mais cedo ou mais tarde, de uma descida de $k+1$ para $k$; em regime estável as duas frequências são iguais, e quem chega encontra $k$ com a mesma frequência com que quem sai deixa $k$. E, com chegadas de Poisson, quem chega vê a média no tempo. As três distribuições coincidem. $\blacksquare$
:::

O esquema segue o de Whitt [@whitt1991, p. 265]. A lei comum volta ao tomar a média: $E[N] = \lambda E[W]$. O segundo momento é novo. Para uma Poisson de média $\lambda w$, vale $E[N(N-1)] = \lambda^2 w^2$, logo

$$ E[N(N-1)] = \lambda^2 E[W^2] \qquad \text{e} \qquad \operatorname{Var}[N] = \lambda^2 \operatorname{Var}[W] + \lambda E[W] $$

Um contador de fila, sem cronômetro nenhum, dá o desvio-padrão da espera. E dá percentis aproximados. Há $k$ ou mais chegadas durante $W$ exatamente quando a $k$-ésima chegada ocorre antes de $W$ acabar, e essa chegada acontece perto de $k/\lambda$, com desvio relativo $1/\sqrt{k}$. Então o percentil 95 da espera fica perto do percentil 95 da fila dividido por $\lambda$, e a aproximação melhora quanto maior a fila.

O experimento usa uma fila com um atendente e 80% de uso. Três quartos dos pedidos levam meio segundo, e um quarto leva dois e meio. Ele compara a ordem de chegada com a ordem inversa, em que o último a chegar é atendido primeiro.

```python rodar
from collections import Counter, deque
from random import Random

TAXA = 0.8


def simular(tirar, clientes=100_000):
    sorteio = Random(2)
    chegadas, agora = [], 0.0
    for _ in range(clientes):
        agora += sorteio.expovariate(TAXA)
        chegadas.append(agora)
    servicos = [0.5 if sorteio.random() < 0.75 else 2.5 for _ in chegadas]
    fila, esperas, eventos, proximo, relogio = deque(), [], [], 0, 0.0
    while proximo < clientes or fila:
        if not fila:
            relogio = max(relogio, chegadas[proximo])
        while proximo < clientes and chegadas[proximo] <= relogio:
            fila.append(proximo)
            proximo += 1
        quem = tirar(fila)
        esperas.append(relogio - chegadas[quem])
        eventos += [(chegadas[quem], 1), (relogio, -1)]
        relogio += servicos[quem]
    return sorted(esperas), sorted(eventos)


def pela_fila(eventos):
    tempo_com, dentro, antes = Counter(), 0, 0.0
    for instante, passo in eventos:
        tempo_com[dentro] += instante - antes
        dentro, antes = dentro + passo, instante
    media = sum(n * t for n, t in tempo_com.items()) / antes / TAXA
    segundo = sum(n * (n - 1) * t for n, t in tempo_com.items()) / antes / TAXA**2
    acumulado, p95 = 0.0, 0
    while acumulado + tempo_com[p95] < 0.95 * antes:
        acumulado += tempo_com[p95]
        p95 += 1
    return media, (segundo - media**2) ** 0.5, p95 / TAXA


def mostrar(nome, tirar):
    esperas, eventos = simular(tirar)
    media = sum(esperas) / len(esperas)
    desvio = (sum((x - media) ** 2 for x in esperas) / len(esperas)) ** 0.5
    p95 = esperas[int(0.95 * len(esperas))]
    print(f"{nome}, no relógio: média {media:.1f} s, desvio {desvio:.1f}, p95 {p95:.1f}")
    print(
        "{}, pela fila:   média {:.1f} s, desvio {:.1f}, p95 {:.1f}".format(
            nome, *pela_fila(eventos)
        )
    )


mostrar("por chegada", deque.popleft)
mostrar("inversa    ", deque.pop)
```

Na ordem de chegada, a fila entrega média, desvio e percentil. Na inversa, a **mesma** fila, com a mesma média de espera, esconde um desvio quase três vezes maior e um percentil 95 bem acima do calculado. A lei comum passou nos dois casos. A distribucional exige a ordem.

Em um conjunto de conexões, a saída não segue a entrada, porque uma consulta curta ultrapassa uma longa. Aplique a versão distribucional à fila de espera *na frente* do conjunto, que costuma ser atendida em ordem. Como a espera total de um pedido que se divide em vários depende da mais lenta, o passo seguinte é da aula [aula:cauda].

# quebre
## Fronteira trocada: o erro que passa na revisão de código
O erro da aula, milissegundos no lugar de segundos, sai mil vezes maior e alguém percebe. O erro caro é o que sai 2 vezes maior.

- A taxa vem do balanceador, que conta também as requisições respondidas pelo cache. O tempo vem do banco. O produto não é a lotação de nada.
- O tempo vem de requisições **concluídas**. As que travaram há dez minutos ainda não concluíram, não entram na média e ocupam conexão.
- Uma parte das chegadas é recusada. A taxa que entra é $\lambda(1 - \beta)$, em que $\beta$ é a fração recusada. Whitt usa a lei exatamente assim: três das quantidades (chegada, recusa, tempo e ocupação) determinam a quarta [@whitt1991, p. 248].

**Antes de multiplicar, escreva a fronteira em uma frase**, e confira se os três números foram medidos nela.

## A fronteira também decide quem leva a culpa
Trocar a fronteira sem perceber é erro de conta. Escolher a fronteira que favorece a própria equipe é outra coisa, e quase sempre acontece sem má intenção. A cena é composta e fictícia, com números inventados.

Uma seguradora agrícola recebe 60 avisos de granizo por dia. A diretora Hermínia fixou a meta: laudo em até 5 dias. Leônidas, que chefia os vistoriadores, mostra 4,0 dias, com o quadro verde. Cremilda, que atende os produtores, mostra outra coisa: do telefonema ao dinheiro, 15 dias. Na reunião, cada um acha que o outro está inventando.

Peça as lotações e a lei resolve a briga dos números em um minuto.

| Trecho | Quem cuida | Avisos parados ali | Tempo médio |
|---|---|---|---|
| Do telefonema ao processo completo | ninguém em especial | 300 | 5 dias |
| Do processo completo ao laudo | Leônidas | 240 | 4 dias |
| Do laudo ao pagamento | financeiro | 360 | 6 dias |
| Do telefonema ao pagamento | Hermínia, no papel | 900 | 15 dias |

Os dois estavam certos, cada um na sua fronteira. **E a fronteira de Leônidas começa quando o último documento chega.** Falta uma foto? O aviso volta ao produtor, e os dias da volta não contam para ninguém.

### Por que a fronteira ficou ali
Leônidas não a escolheu para se proteger. Ele herdou o quadro, e a regra tem lógica: o vistoriador não pode sair sem a localização da lavoura. Ele teme responder por uma espera que não controla, com 11 pessoas para 60 avisos por dia.

Cremilda ouve o que o quadro não mostra. Damião, que perdeu o milho, liga pela terceira vez: a janela de replantio fecha em nove dias. Ela já parou de citar a meta ao telefone, porque soa como deboche.

Hermínia queria rapidez para o produtor. Escreveu "laudo" porque era a data que o sistema já guardava. A frase dela virou a fronteira de todos.

### O que aconteceu quando o relógio valia nota
Gwyn Bevan e Richard Hamblin estudaram as ambulâncias inglesas, avaliadas por uma meta: atender 75% dos chamados mais graves em até 8 minutos. A regra dizia que o relógio começava depois de anotados os dados da chamada. Na prática, havia variação preocupante no modo de registrar. A decisão sobre quais chamados eram graves ficava em cada serviço, e a proporção variava cinco vezes entre eles [@bevan2008, seção 3.4].

Uma nova análise achou tempos "corrigidos" à mão em cerca de um terço dos serviços. No serviço em que a prática foi descoberta, a causa principal apontada foi uma cultura em que a equipe se sentia pressionada a registrar a resposta certa. Mas o mesmo artigo contraria quem conclui que meta não presta. As correções mais fortes explicariam no máximo 6%, e a melhora chegou a 20% [@bevan2008, seção 3.5]. O número melhorou, e boa parte da melhora era de verdade. São ambulâncias com nota pública, e não seguros. A pergunta que se transfere é modesta: **quando o relógio começa, quem decide, e o que acontece antes?**

### A escolha, e quem perde com ela
Cremilda pede uma meta única, do telefonema ao pagamento. Leônidas responde que será punido pelo atraso do financeiro. Os dois têm razão de novo. Uma meta só no total deixa três equipes apontando uma para a outra. Três metas separadas repetem o que já existe.

Hermínia decide por um quadro com o total em cima e as três lotações embaixo, somando 900, sem espaço entre elas. O trecho sem dono passa a ser de Cremilda, com uma pessoa a mais, tirada da equipe de Leônidas. Aviso devolvido por falta de documento continua contando os dias. Por três meses, o total não entra na avaliação de ninguém.

O custo é visível. Leônidas perde uma vistoriadora e o quadro verde, e o laudo sobe para 4,4 dias no primeiro mês. Cremilda passa a responder por uma espera que antes só denunciava. Hermínia terá de mostrar 15 dias ao conselho, onde mostrava 4. Para o produtor, nada melhora ainda: o que mudou é que agora se sabe onde ele espera.

::: exercicio Conteste a fronteira, e não a pessoa
Uma equipe apresenta um tempo médio ótimo, e quem você atende espera três vezes mais. Escreva o que diria na reunião, em até cinco frases.
:::
::: solucao
Uma versão: "Leônidas, os seus 4 dias estão certos, e eu confiro com os 240 avisos que estão com vocês. O produtor conta desde o telefonema, e nessa conta há 900 avisos abertos, que dão 15 dias. Há 300 parados antes de chegar a você e 360 depois. Proponho mostrar os três trechos juntos, somando o total, e decidir quem cuida do primeiro. O que a sua equipe precisaria para que esse quadro não virasse cobrança por espera dos outros?"

**Correção, de 0 a 5.** Reconhece que o número do outro está certo na fronteira dele (1). Diz as duas fronteiras com início e fim (1). Mostra que as partes somam o total, com as lotações (1). Aponta o trecho sem dono (1). Pergunta pelo risco de quem vai ser medido (1).
:::

**Um degrau acima.** Uma principal pede, em todo tempo médio, a frase "de quando até quando", e soma as partes antes de discutir a culpa. Uma diretora nota que a fronteira saiu da caneta dela: escreveu na meta a data que dava menos trabalho para extrair, premiou o verde por meses e só soube dos 300 avisos do meio porque alguém insistiu. O que ela mede com nota encolhe até caber na nota.

## Contar na porta dá outro número
Uma dissertação de 2023 da UFMG traz um caso honesto e raro de publicar. Caio Moreira escreveu um simulador de filas e comparou o resultado com a lei de Little. Com quatro servidores e chegadas de Poisson, tudo bateu. Com um servidor e chegadas mais regulares, os números deixaram de concordar [@moreira2023, p. 18-19].

A lei não falhou. O programa contava quantos estavam no sistema **no instante de cada chegada**, e a lei fala da média no tempo. As duas contagens coincidem quando as chegadas são de Poisson, propriedade conhecida pela sigla inglesa PASTA. O autor identifica a causa no próprio texto [@moreira2023, p. 19]. O experimento abaixo refaz a comparação com os parâmetros dele.

```python rodar
from collections import deque
from random import Random


def simular(sortear_intervalo, quantos=200_000):
    sorteio = Random(3)
    agora = livre = area = vistos = 0.0
    dentro = deque()
    for _ in range(quantos):
        agora += sortear_intervalo(sorteio)
        while dentro and dentro[0] <= agora:
            dentro.popleft()
        vistos += len(dentro)
        livre = max(agora, livre) + sorteio.expovariate(4)
        area += livre - agora
        dentro.append(livre)
    return vistos / quantos, area / livre


casos = {
    "regulares": lambda s: s.gammavariate(2, 1 / 3),
    "de Poisson": lambda s: s.expovariate(1.5),
}
for nome, intervalo in casos.items():
    na_porta, no_tempo = simular(intervalo)
    print(f"chegadas {nome}: na porta {na_porta:.2f}, no tempo {no_tempo:.2f}")
```

Para o caso regular existe conta exata. Quem chega encontra em média $\sigma/(1-\sigma)$ pessoas, em que $\sigma$ resolve $\sigma = \left(\frac{3}{3 + 4(1-\sigma)}\right)^2$. A solução é $\sigma = 1/4$: substitua e o lado direito dá $(3/6)^2$. Na porta, $1/3$; no tempo, $\rho/(1-\sigma) = \text{0,375}/\text{0,75} = 1/2$. A diferença de 50% é real e não some com mais amostras.

A versão de produção desse erro é registrar "conexões em uso" dentro do código que pede uma conexão. O gráfico parece uma lotação. É a lotação vista por quem chega. Se as chegadas vêm em rajadas, ela exagera; se são regulares, subestima.

## Um sistema cheio para sempre em que o tempo médio não existe
A prova por trajetória supôs que a média das permanências converge. Se ela não converge, o que sobra? Wolff e Yao dão um exemplo curto [@wolff2013, p. 270]. Chega um item por minuto. Quase todos saem na hora. Os que chegam nos minutos 1, 2, 4, 8, 16 e assim por diante ficam até o próximo da lista chegar.

```python rodar
def media_ate(n):
    soma, longo = 0, 1
    for minuto in range(1, n + 1):
        if minuto == longo:
            soma += longo
            longo *= 2
    return soma / n


for n in (1023, 1024, 1535, 2047, 2048, 3071, 4095):
    print(f"média das {n} primeiras permanências: {media_ate(n):.2f}")
```

Há sempre exatamente um item lá dentro: $L = 1$, e a taxa é 1 por minuto. A média das permanências oscila entre 1 e 2 para sempre. Não há $W$ para pôr na fórmula. Os autores constroem até um caso em que $L$ é 2 e a média das permanências cresce sem limite [@wolff2013, p. 271]. A lei tem mão única: tempo médio finito garante lotação finita, e a recíproca é falsa.

Isso soa exótico até você procurar o equivalente. Uma conexão que o programa esquece de devolver tem permanência sem fim. Enquanto ela está aberta, não aparece na média de duração, que só conta quem terminou. O painel mostra tempo médio normal, taxa normal e uma lotação que sobe um degrau por esquecimento. **Quando a lotação sobe e as outras duas não, procure o que ainda não terminou.**

## Estoque constante também engana
Little e Graves contam uma história parecida com uma loja que mantém 100 bonecas. Ela vende duas por semana e repõe na hora. A conta dá 50 semanas de permanência. Só que as bonecas de chapéu cor de malva quase não vendem, cerca de uma a cada dois anos, e uma em cada dez reposições vem com esse chapéu. O estoque continua em 100, a venda continua em duas, e a loja se enche devagar de bonecas que ninguém quer. Durante essa transição, as 50 semanas não descrevem nada [@little2008, p. 94-95].

Lotação e vazão constantes não bastam como sinal de regime estável. É preciso que a **idade** média do que está dentro também não cresça. Troque bonecas por tarefas paradas em um quadro, mensagens que sempre falham em uma fila ou sessões abandonadas, e a verificação é a mesma: acompanhe a idade do item mais velho. As mensagens que falham têm aula própria, [aula:dlq].

## O pico da lotação pode chegar horas depois do pico de chegada
Multiplicar a taxa da hora cheia pelo tempo médio parece prudente. Só funciona quando o tempo de permanência é curto perto da variação do dia. Ward Whitt e Xiaopei Zhang estudaram um pronto-socorro israelense, onde a permanência dura horas e a semana se repete. A versão periódica da lei diz que a lotação de agora soma as chegadas de cada momento passado, cada uma pesada pela chance de ainda estar lá [@whitt2019, p. 267]:

$$ L(t) = \int_0^\infty \lambda(t - s)\, \Pr[W > s]\, ds $$

```python rodar
from math import exp

curva = [1, 1, 1, 1, 1, 2, 4, 6, 8, 9, 10, 11, 12, 11, 10, 9, 9, 10, 10, 8, 6, 4, 3, 2]
MEDIA = 1  # chegadas por minuto


def taxa(minuto):
    return MEDIA * 24 * curva[minuto % 1440 // 60] / sum(curva)


def lotacao(permanencia):
    pesos = [exp(-(j + 0.5) / permanencia) for j in range(12 * permanencia)]
    return [sum(taxa(m - j) * p for j, p in enumerate(pesos)) for m in range(1440)]


for permanencia in (3, 240):
    dia = lotacao(permanencia)
    maior = max(dia)
    quando = dia.index(maior)
    ingenua = MEDIA * 24 * max(curva) / sum(curva) * permanencia
    print(
        f"permanência de {permanencia} min: pico de {maior:.1f} às "
        f"{quando // 60:02d}h{quando % 60:02d}; taxa máxima x tempo = {ingenua:.1f}"
    )
```

Com permanência de 3 minutos, multiplicar o pico da taxa pelo tempo acerta. Com 4 horas, a mesma conta promete 464 e o pico real é 366, quase sete horas depois do pico de chegadas. Processos em lote, sessões longas, conexões persistentes e pedidos em análise se parecem com o segundo caso.

```svg alt="Duas curvas ao longo de 24 horas. A de chegadas tem o máximo ao meio-dia. A de lotação, com permanência de quatro horas, sobe mais devagar e tem o máximo perto das 19 horas." legenda="As duas curvas estão na própria escala, para comparar a forma. A linha azul é a chegada, com pico ao meio-dia. A rosa tracejada é a lotação, com pico perto das 19 horas. Escalar pela chegada desligaria máquinas na hora em que há mais gente dentro."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M40 190H385" stroke="#94a3b8" stroke-width="2"/><polyline points="45,179 59,179 73,179 88,179 102,179 116,168 130,147 144,125 159,103 173,92 187,82 201,71 215,60 230,71 244,82 258,92 272,92 286,82 301,82 315,103 329,125 343,147 357,158 372,168" fill="none" stroke="#6aaeff" stroke-width="3"/><polyline points="45,122 59,134 73,143 88,151 102,156 116,159 130,157 144,149 159,136 173,122 187,108 201,94 215,80 230,70 244,65 258,64 272,64 286,63 301,61 315,63 329,70 343,81 357,95 372,109" fill="none" stroke="#f472b6" stroke-width="3" stroke-dasharray="8 4"/><path d="M215 60V190M308 61V190" stroke="#a9b7c6" stroke-width="1" stroke-dasharray="3 5"/><g font-size="15" fill="#a9b7c6" text-anchor="middle"><text x="49" y="212">0h</text><text x="215" y="212">12h</text><text x="308" y="212">19h</text></g><text x="120" y="40" font-size="16" fill="#6aaeff" font-weight="700">chegada</text><text x="290" y="40" font-size="16" fill="#f472b6" font-weight="700">lotação</text><text x="200" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">hora do dia</text></svg>
```

## Mais vagas podem reduzir a vazão
A tese de Matt Welsh, de Berkeley, mede um servidor simples que abre uma linha de execução por requisição. A vazão sobe até cerca de 8 linhas e cai muito depois disso, enquanto o tempo de resposta cresce sem limite [@welsh2002, p. 18]. O equipamento é um servidor de quatro processadores de 500 MHz, e o número 8 não serve para o seu. A forma da curva é o que importa: a lei continua valendo em cada ponto, com $L$ e $W$ crescendo juntos e $\lambda$ encolhendo.

Para bancos de dados, Schroeder e colegas limitaram de fora a quantidade de transações simultâneas e procuraram o menor limite que não atrapalhasse. Em todos os experimentos, menos de 20 foram suficientes para vazão e tempo médio quase ótimos, com cem ou mais clientes [@schroeder2006b, seção 4]. O que mais influenciou o limite foi a quantidade de recursos físicos usados em paralelo e a **variabilidade** da demanda das transações, e não a média [@schroeder2006b, resumo].

Trabalho recente chega a uma conclusão parecida em microsserviços: o melhor tamanho dos conjuntos de linhas e de conexões muda com o prazo de resposta e com o hardware, e alocar demais também prejudica. No exemplo dos autores, passar de 2 para 4 núcleos levou o melhor conjunto de linhas de 10 para 30 [@liu2023, p. 44]. Não é proporcional, e a carga do dia normal posta na fórmula não daria esse número.

## Um conjunto de conexões seis contra duzentas
O estudo mais direto que encontramos sobre tamanho de conjuntos é o de Qingyang Wang e colegas, de 2011. Eles mediram uma aplicação web em camadas, com servidor web, servidores de aplicação, um distribuidor de consultas e bancos, e variaram um tamanho por vez. Contaram só as respostas dentro do prazo.

| Montagem | O que variou | Resultado publicado |
|---|---|---|
| 2 servidores de aplicação, 2 bancos | linhas de execução: 6 contra 20 | 20 entregam cerca de 40% mais, com 6.000 usuários [@wang2011, p. 5] |
| 4 servidores de aplicação, 4 bancos | conexões com o banco: 6 contra 200 | **6** entregam cerca de 34% mais, com 7.800 usuários [@wang2011, p. 6] |

Na primeira montagem, faltaram linhas para ocupar o processador. Na segunda, sobraram conexões: cada uma criava uma linha de execução no distribuidor, e a limpeza de memória da máquina Java passou a disputar o processador que decidia o desempenho [@wang2011, p. 6]. A mesma configuração pequena perde em uma montagem e ganha na outra. Copiar o número de um serviço para outro é apostar em qual das duas é a sua.

O método que eles propõem usa a lei de Little, com um cuidado que a conta de cabeça não tem. Primeiro, aumentam a carga até achar o ponto em que o recurso crítico satura. Depois aplicam $L = XR$ com a vazão e o tempo **medidos nesse ponto**, e usam o resultado como tamanho. Na montagem de 4 bancos, o distribuidor processava 2.728 consultas por segundo com 8,2 ms cada: 22,4 em andamento [@wang2011, p. 11]. A lei não previu o ponto de saturação. Converteu uma medida em um limite.

Compare com a decisão da aula. As 15 conexões vieram da carga do dia normal, e 30 é folga sobre elas. O método de Wang daria outra coisa: quantas consultas simultâneas o *banco* aproveita antes de só se atrapalhar. Os dois números respondem a perguntas diferentes, "de quanto preciso?" e "de quanto adianta?". Se o segundo for menor que o primeiro, nenhum tamanho de conjunto resolve.

O estudo tem limites que os autores e o ano deixam claros: um só programa de teste, usuários simulados que esperam a resposta (sistema fechado), equipamento de 2011 e registro ligado, que custou de 10% a 20% da vazão [@wang2011, p. 10].

## Fora da computação: hospitais
Um pronto-socorro tem chegadas, permanência e lotação, e a lei virou ferramenta de escala de equipe. Little descreve o trabalho de Mark Harris em uma empresa que opera centenas deles: a lei dá o mínimo de médicos, e a regra de bolso acrescenta 10% a 20%, porque a variação cobra seu preço perto do limite [@little2011, p. 546]. Descreve também o estudo de William Lovejoy e Jeffrey Desmond sobre pacientes em observação, que ficavam em média 1,14 dia em leitos caros. A análise indicou uma unidade de 14 leitos, com retorno anual estimado em 5,8 milhões de dólares [@little2011, p. 547]. É a estimativa de um hospital, feita antes de construir, e não um resultado medido depois.

O caso em que a conta simples falhou é mais instrutivo. Em 2020, Quentin Leclerc e colegas compararam a ocupação prevista com a real de pacientes com covid-19 em hospitais ingleses. Usar uma permanência média por tipo de leito **subestimou** a ocupação. Separar os caminhos dos pacientes (enfermaria, enfermaria e depois terapia intensiva, e outros) elevou o pico previsto em cerca de 17% nas enfermarias e 18% na terapia intensiva, mais perto do observado em um hospital de Londres [@leclerc2021]. O mesmo método, com médias nacionais, não reproduziu a ocupação do país, e os autores apontam permanências diferentes entre regiões.

A lição para capacidade tem duas partes, e a leitura é desta aula. Uma média única mistura populações com caminhos distintos, e trata quem vai da enfermaria à terapia intensiva e volta como se usasse um só tipo de leito. E a epidemia não era um regime estável: durante a subida, a lotação depende de chegadas passadas, como na equação periódica acima, e não de uma taxa vezes um tempo.

## Fora da computação: armazéns e fábricas
No armazém espanhol, os autores usaram a lei como régua. Para cada palete, compararam o tempo de permanência com o esperado pela quantidade de chegadas durante a estadia. A maioria ficou perto da reta prevista. Um grupo separado, em quase todos os fluxos, ficou bem acima: paletes que chegavam antes do fim de semana e saíam na segunda-feira [@miguel2026, p. 9]. O atraso não vinha de excesso de carga, e sim do calendário. Mais gente não resolve; mudar a regra de corte da sexta-feira, sim.

Em produção, a fórmula aparece como tempo de ciclo igual a trabalho em andamento dividido por vazão, e a tentação é lê-la como receita: reduza o trabalho em andamento e o tempo cai. Little e Graves lembram o que precisa ser verdade. O que entra tem de sair, nada pode se perder, e a idade do que está dentro não pode crescer nem diminuir [@little2008, p. 93-94]. E falta a condição que mais importa ao gestor: a vazão precisa continuar igual depois do corte. A lei não promete isso.

## Fora da computação: equipes de software
As aulas [aula:kanban] e [aula:littleproc] tratam do uso no quadro. Aqui interessa a qualidade da evidência.

- **Um caso favorável.** Em uma unidade de software de saúde da Siemens, 85% das histórias terminavam em até 71 dias antes da mudança, e em até 43 dias na primeira versão com limite de trabalho em andamento [@vacanti2014, p. 8]. Os autores participaram da mudança, não houve grupo de comparação, e outras práticas mudaram junto.
- **Um estudo maior, com resultado misto.** Dag Sjøberg analisou mais de 8 mil itens de cinco equipes ao longo de quatro anos. Menos trabalho em andamento veio com prazos menores, como se espera. Mas mais trabalho em andamento veio com **mais** produtividade, contra o que se costuma defender [@sjoberg2018].
- **Um erro de vocabulário.** Uma dissertação finlandesa de 2015 define o tempo de ciclo como o tempo entre começar e terminar um item, e em seguida escreve que o tempo total é a quantidade em andamento multiplicada pelo tempo de ciclo [@leskinen2015, p. 29]. Com essa definição, a fórmula não é a lei de Little. Ela só é se "tempo de ciclo" for o intervalo entre duas entregas, que é $1/\lambda$. As duas acepções circulam na literatura de gestão, e trocar uma pela outra multiplica o prazo pela quantidade de itens.

A correlação entre trabalho em andamento e prazo merece um cuidado extra. Se a vazão varia pouco, $W = L/\lambda$ **obriga** os dois a andarem juntos. Encontrar a correlação confirma a aritmética, e não que limitar o trabalho *causa* prazos menores. A pergunta que tem conteúdo empírico é a outra: o que acontece com a vazão? O resultado de Sjøberg é interessante exatamente aí, e pede repetição em outras empresas.

::: limite O que a lei garante e o que ela deixa em aberto
Garante: a igualdade entre três médias medidas na mesma fronteira, a menos das bordas. Deixa em aberto: se existe equilíbrio, quanto a lotação oscila, como o tempo reage à lotação e qual das três quantidades mudou primeiro. Todo dimensionamento precisa responder a essas quatro perguntas com medição ou com um modelo adicional.
:::

# agora
## Ler um incidente com três números
Antes dos exercícios, um uso que cabe em um plantão. Peça as três medidas, na mesma fronteira, antes e durante o problema.

| Chegada | Lotação | Tempo | Leitura provável | Próxima pergunta |
|---|---|---|---|---|
| sobe | sobe igual | parado | mais demanda, e o sistema aguenta | até onde há folga? |
| parada | sobe | sobe igual | algo ficou lento, sem novos clientes | que dependência piorou? |
| sobe | sobe mais | sobe | a lotação está alimentando a lentidão | qual recurso saturou? |
| medida na saída cai | parada no teto | sobe | o limite de vagas segurou | quantos estão sendo recusados? |
| parada | sobe | parado | as medidas não fecham | quem usou outra fronteira, ou esqueceu os pedidos travados? |

A última linha é a mais valiosa. As três quantidades não podem fazer aquilo juntas em um período longo, então um dos instrumentos está errado. A tabela é leitura desta aula e indica por onde começar, sem provar a causa.

## Do cálculo de cabeça à prova
::: exercicio Aquecimento
Um serviço recebe 1.200 requisições por minuto e cada uma demora 250 ms em média. Quantas estão em andamento? O painel mostra 9. O que você verifica primeiro?
:::
::: solucao
São 20 por segundo, e $20 \times \text{0,25} = 5$. O painel mostra quase o dobro. Verifique se o tempo inclui a espera por conexão, se as requisições que falham entram na média e se o número do painel é uma média no tempo ou uma leitura feita na chegada.
:::

::: exercicio Dados em trânsito
Um link de 1 Gbit/s liga dois centros de dados com ida e volta de 80 ms. Quantos bytes precisam estar em trânsito para usar o link inteiro? Com janela de 64 KiB, qual é a vazão máxima?
:::
::: solucao
Pela lei, $L = 10^9 \times \text{0,08} = 8 \times 10^7$ bits, ou 10 MB. Com 64 KiB em trânsito, $\lambda = L/W = 65.536 \times 8 / \text{0,08} \approx \text{6,6}$ Mbit/s, menos de 1% do link. É o limite que motivou a extensão da norma [@rfc7323].
:::

::: exercicio Duas classes de consulta
Das 50 consultas por segundo, 40 levam 100 ms e 10 levam 1.065 ms. Quantas conexões cada classe usa em média? Se você reservar um conjunto separado para as lentas, que tamanho dá a cada um com a regra $a + 3\sqrt{a}$?
:::
::: solucao
As rápidas usam $40 \times \text{0,1} = 4$; as lentas, $10 \times \text{1,065} = \text{10,65}$. A soma é 14,65, igual à conta com a média de 293 ms: a lei vale por classe [@little2011, p. 539]. As lentas são 20% das chegadas e 73% da ocupação. Com a regra, $4 + 3 \times 2 = 10$ e $\text{10,65} + 3 \times \text{3,26} \approx 21$. São 31 no total, contra 27 em um conjunto só. Quatro conexões a mais compram a garantia de que as lentas não travam as rápidas.
:::

::: exercicio O teste que engana
Um teste de carga usa 50 usuários virtuais. Cada um espera a resposta, pensa por 1 segundo e pede de novo. O tempo de resposta é 250 ms. (a) Qual é a vazão? (b) O banco piora e a resposta passa a 2 segundos. O que o teste mostra? (c) O que aconteceria na produção, com chegada constante igual à de (a)?
:::
::: solucao
(a) Aplique a lei ao ciclo inteiro, com os 50 usuários dentro da fronteira: $50 = X (\text{0,25} + 1)$, logo $X = 40$ por segundo. É a fórmula do tempo de resposta interativo [@denning1978, p. 237]. (b) $X = 50/3 \approx \text{16,7}$ por segundo, com 33 requisições em andamento. O teste alivia o banco quando ele piora. (c) Com 40 por segundo constantes, seriam $40 \times 2 = 80$ em andamento, e o tempo provavelmente pioraria mais. O teste subestimou a lotação por mais de duas vezes.
:::

::: exercicio Escolher o limite
Use a fórmula C de Erlang para achar o menor conjunto em que menos de 5% das consultas esperam, com o banco normal e com o banco 3 vezes mais lento. Compare com o limite de 30 da aula.
:::
::: solucao
```python rodar
def chance_de_esperar(vagas, carga):
    bloqueio = 1.0
    for k in range(1, vagas + 1):
        bloqueio = carga * bloqueio / (k + carga * bloqueio)
    return bloqueio / (1 - carga / vagas * (1 - bloqueio))


def menor_conjunto(carga, tolerancia):
    vagas = int(carga) + 1
    while chance_de_esperar(vagas, carga) >= tolerancia:
        vagas += 1
    return vagas


for nome, carga in (("normal", 14.65), ("lento", 43.95)):
    vagas = menor_conjunto(carga, 0.05)
    folga = (vagas - carga) / carga**0.5
    print(f"banco {nome}: {vagas} conexões,", end=" ")
    print(f"folga de {folga:.1f} raízes da carga")
```
O limite de 30 cobre com sobra o dia normal. Com o banco lento, a carga de 43,95 passa de 30, e nenhuma espera curta resolve: a fila cresceria sem parar. Por isso a decisão da aula inclui recusar. O limite não foi feito para atender o dia ruim, e sim para impedir que ele se espalhe. Repare que a folga em raízes da carga é parecida nos dois casos, que é o que a regra da raiz quadrada promete.
:::

::: exercicio Nível de qualificação
As chegadas acontecem exatamente a cada $h$ unidades de tempo, e os tempos de permanência são independentes, com a mesma distribuição e vagas ilimitadas. (a) Escreva a média e a variância de $N$ em um instante. (b) Prove que a variância é menor que a do caso de Poisson de mesma média. (c) Avalie para a aula: $h = 20$ ms e tempos uniformes entre 100 e 500 ms.
:::
::: solucao
(a) Observe um instante em que as chegadas ocorreram há $u, u+h, u+2h, \dots$. A chegada $j$ ainda está presente com probabilidade $p_j = \Pr[W > u + jh]$, de forma independente. Então $N$ é uma soma de variáveis 0 ou 1 independentes, com $E[N] = \sum p_j$ e $\operatorname{Var}[N] = \sum p_j (1 - p_j)$. (b) No caso de Poisson, a variância é igual à média, $\sum p_j$. Como $p_j(1-p_j) = p_j - p_j^2$, a diferença é $\sum p_j^2$, positiva sempre que alguma chegada pode estar presente. (c) Aproxime a soma pela integral: $\frac{1}{h}\int_0^\infty p(1-p)\,du$. Até 100 ms, $p = 1$ e o termo é zero. De 100 a 500, $p$ cai linearmente de 1 a 0, e $\int p(1-p) = 400/6$ ms. A variância é $400/(6 \times 20) \approx \text{3,3}$, contra 14,65 no caso de Poisson. O desvio-padrão cai de 3,8 para 1,8. Por isso a simulação da aula, com chegadas de metrônomo, funciona bem com 20 conexões e faz 30 parecer exagero. Na internet, as chegadas não são de metrônomo.
:::

::: exercicio A fotografia
Metade das requisições dura 50 ms e metade dura 950 ms. (a) Qual é a duração média? (b) Você lista as requisições em andamento em vários instantes ao acaso. Qual é a duração média das que vê, e que fração é lenta? (c) Alguém propõe otimizar as rápidas pela metade, porque "são metade do tráfego". Quanto a lotação cai?
:::
::: solucao
(a) 500 ms. (b) $E[W^2]/E[W] = (0{,}5 \times 50^2 + 0{,}5 \times 950^2)/500 = 905$ ms, e as lentas são $0{,}5 \times 950 / 500 = 95\%$ das vistas. (c) A média cai de 500 para 487,5 ms, e a lotação cai 2,5%. O mesmo esforço nas lentas derrubaria 47,5%.
:::

::: exercicio Memória por pedido em um modelo de linguagem
Um pedido com $s$ unidades de texto (tokens) de entrada e $o$ de saída ocupa memória que cresce a cada passo. Com entrada lida em pedaços de $\hat s$, a soma da memória ao longo da vida do pedido, em unidades por passo, é $g(s,o) = \frac{1}{2}\left[(1 + s/\hat s)\,s + 2os + (1+o)\,o\right]$ [@nie2026, p. 5]. Compare um pedido de 1.000 de entrada e 500 de saída com o inverso, para $\hat s = 512$. O que muda na taxa que a máquina sustenta?
:::
::: solucao
No primeiro caso, $g \approx \frac{1}{2}(2.953 + 1.000.000 + 250.500) = 626.727$. No segundo, $g \approx \frac{1}{2}(988 + 1.000.000 + 1.001.000) = 1.000.994$. São 1.500 unidades nos dois, e o segundo ocupa 60% mais memória ao longo do tempo. A taxa limite é a memória dividida por $g$ e pelo tempo de cada passo, então ela cai 37% se o tempo do passo não mudar. Contar unidades de texto, ou contar requisições simultâneas, não enxerga essa diferença. É $H = \lambda G$ com um custo que cresce enquanto o item espera.
:::

::: exercicio Desvio sem cronômetro
Uma fila atendida em ordem de chegada recebe 5 pedidos por segundo, de Poisson. Amostras ao acaso dão média de 10 na fila e variância de 60. Calcule a média e o desvio-padrão da espera. O que a variância de 60 diz que uma variância de 10 não diria?
:::
::: solucao
A média é $10/5 = 2$ s. De $\operatorname{Var}[N] = \lambda^2 \operatorname{Var}[W] + \lambda E[W]$, sai $\operatorname{Var}[W] = (60 - 10)/25 = 2$, e o desvio é 1,4 s. Se a variância fosse 10, igual à média, a espera não variaria: todos esperariam 2 segundos. O excesso de variância da fila sobre a sua média mede a desigualdade entre os clientes. Uma variância *menor* que a média seria um sinal de que alguma hipótese falhou, em geral a das chegadas de Poisson.
:::

## Um roteiro de pesquisa que cabe em um trimestre
**Pergunta.** Dá para estimar o tempo médio de resposta de um serviço só com o contador de chegadas e a lotação, sem rastrear requisições? Com que erro?

**Base.** Song-Hee Kim e Ward Whitt tratam as três médias de um intervalo finito como estimativas com incerteza, recomendam intervalos de confiança por blocos de tempo e mostram como corrigir o viés das bordas, com dados da central de atendimento de um banco americano [@kim2013, p. 1030]. Eles usam 20 blocos em uma parte do dia em que a chegada é quase constante [@kim2013, p. 1035].

**Método.** Escolha um serviço com rastreamento completo, que dará a resposta certa. Grave a lotação a cada segundo e o contador de chegadas. Em trechos de uma hora, divida em 20 blocos de 3 minutos, calcule $L/\lambda$ em cada um e monte o intervalo. Compare com a média medida pelo rastreamento.

**O que registrar.** O erro relativo por trecho, a cobertura dos intervalos e o efeito do período de amostragem: refaça com 1, 10 e 60 segundos.

**Ameaças.** Blocos vizinhos são correlacionados se a permanência for longa em relação a eles. Requisições que nunca terminam distorcem o rastreamento, e não a lotação. Um serviço só não representa os outros.

# lembrar
## Três discussões que continuam
::: debate Mudar a definição ou aceitar a borda?
A lei só é exata em um intervalo qualquer se as definições forem ajustadas. Little, em 2011, conta como "chegada" também quem já estava lá no começo, e mede só o tempo dentro da janela [@little2011, p. 539]. Denning e Buzen, em 1978, defenderam uma teoria inteira de medidas assim, em que cada suposição pode ser verificada no próprio período observado [@denning1978, p. 227]. Kim e Whitt preferem manter as definições usuais e tratar a borda como viés a corrigir: mudar a definição garante a igualdade e prejudica a interpretação [@kim2013, p. 1031].

Cada lado tem razão em um uso. Para conferir se os instrumentos concordam, a igualdade exata é a ferramenta certa. Para inferir o tempo médio que os usuários sentem, ou prever a semana que vem, a definição ajustada responde a outra pergunta. Whitt já tinha dito isso em 1991: a versão de medição não explica como as médias do período se ligam aos limites de longo prazo [@whitt1991, p. 250].
:::

::: debate Limitar por fora ou deixar o banco decidir?
Schroeder e colegas mostram que um limite externo baixo preserva a vazão e dá controle sobre a ordem de atendimento [@schroeder2006b]. O mesmo artigo registra o custo: segurar transações do lado de fora pode fazer uma longa barrar várias curtas, o que importa quando a demanda é muito variável. Com pouca variação, limites perto de 4 bastaram para o tempo médio; com muita, foram precisos de 8 a 15 [@schroeder2006b, seção 4]. Um número único de conexões, copiado entre serviços, ignora justamente a variável que mais pesa.
:::

::: debate O que os dados de lote dos modelos de linguagem permitem concluir?
O artigo do sistema vLLM relata a média de pedidos processados juntos, com um modelo de 13 bilhões de parâmetros e 2 pedidos por segundo: 7,0 no concorrente que reserva memória para o pior caso, 13,6 no concorrente ideal que conhece o tamanho da saída, e 30,4 no vLLM [@kwon2023, p. 10]. A explicação dos autores é que os sistemas anteriores aproveitavam só de 20,4% a 38,2% da memória reservada [@kwon2023, p. 2].

É tentador dividir por 2 e concluir que cada pedido fica 15 segundos em execução no vLLM e 3,5 no concorrente. A conta só vale se os dois sistemas *entregam* 2 por segundo e se a fronteira é a mesma. Se o concorrente está saturado, ele entrega menos que recebe, e a fila que cresce do lado de fora não aparece no lote. O lote maior não significa pedido mais lento: significa que quem antes esperava fora agora está dentro. O artigo informa o tempo por palavra em outra figura, e é ela que decide. Esta leitura é da aula.
:::

## Problemas em aberto
::: aberto Memória que cresce enquanto o pedido espera
Servir um modelo de linguagem ocupa memória de GPU que aumenta a cada palavra gerada. Contar requisições simultâneas não é suficiente; é preciso somar memória ao longo do tempo, como em $H = \lambda G$. Chengyi Nie, Nian Si e Zijie Zhou definem para cada pedido a soma da memória usada durante toda a sua vida e mostram que o sistema fica sobrecarregado quando a taxa passa da memória disponível dividida por essa soma média, medida em tempo [@nie2026, p. 5]. A ligação com $H = \lambda G$ é leitura desta aula. Com entradas e saídas de tamanho parecido, a conta previu 3,26 pedidos por segundo em uma GPU, e a medição deu 3,39; com perguntas de contexto longo, 0,56 contra 0,61 [@nie2026, p. 7]. Eles relatam desvios de até 10% e deixam em aberto as arquiteturas que separam as fases de leitura e de geração em máquinas diferentes [@nie2026, p. 9]. Jim Dai e colegas mostram outro efeito: um teto de requisições por lote muda a forma da região estável, e políticas que nunca deixam a máquina ociosa podem falhar [@dai2025, p. 3]. *Como investigar:* meça a memória por pedido ao longo do tempo em um servidor próprio, calcule $G$ e compare a taxa em que a fila começa a crescer com a taxa prevista. *Ameaça à validade:* reaproveitamento de memória entre pedidos quebra a soma por item.
:::

::: aberto Ajustar o limite enquanto o sistema muda
O artigo de 2006 já chamava a escolha do limite de problema em aberto no projeto de sistemas em geral [@schroeder2006b, resumo]. Em 2023, Jianshu Liu e colegas ainda mostram que o valor ótimo muda com o prazo e com a carga, e propõem ajustá-lo em tempo real [@liu2023, p. 43-44]. *Como investigar:* em um serviço de teste, varie o limite devagar, registre vazão, tempo e lotação, e use a lei para rejeitar pontos em que as três medidas não fecham. *Ameaça à validade:* o próprio ajuste perturba o sistema, e dois serviços que se ajustam ao mesmo tempo podem oscilar juntos. *O que mudaria a conclusão:* se um limite fixo, escolhido com a folga da raiz quadrada, ficar a poucos por cento do ótimo em cargas reais, o controle automático não paga a sua complexidade.
:::

## O que levar para uma entrevista
Diga a fronteira antes da fórmula. Dê as três médias com unidade. Diga que a lei não pede distribuição, e que por isso mesmo não informa o pico. Proponha a folga com a raiz da carga e explique que ela supõe chegadas independentes. Termine com a pergunta que separa quem decorou de quem entendeu: *o que acontece com o tempo quando a lotação sobe?* Se a resposta for "nada", a conta de cabeça serve. Se for "cresce", meça a curva antes de escolher o limite.
