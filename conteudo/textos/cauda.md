# ideia
## Cauda é a parte de cima da distribuição, e a tela a encontra pelo máximo

O texto acima fala em "lento" e "rápido". Para calcular com cuidado, é preciso trocar as duas palavras por uma distribuição. Chame de $X$ o tempo de resposta de uma chamada e de $F(x) = \Pr[X \le x]$ a proporção de chamadas que terminam em até $x$ milissegundos.

::: definicao Quantil, cauda e abertura em leque
O **quantil** de ordem $p$ é o menor tempo que cobre uma proporção $p$ das chamadas: $x_p = \inf\{x : F(x) \ge p\}$. O p99 é $x_{0{,}99}$. A **cauda** acima de $x$ é a proporção que passa desse tempo: $\bar F(x) = 1 - F(x)$. Um pedido **abre em leque** com largura $n$ quando dispara $n$ chamadas e só termina quando todas terminam. O tempo dele é $M_n = \max(X_1, \dots, X_n)$.
:::

**A última linha contém a aula inteira.** Quem espera todos não recebe uma chamada típica: recebe a pior de $n$. Por isso a pergunta útil sobre um serviço chamado por outros não é "qual é o tempo médio dele?". É "com que frequência ele passa do prazo, e quantas vezes por pedido alguém depende dele?".

Se as chamadas têm a mesma distribuição e são independentes, o máximo fica abaixo de $x$ quando todas ficam abaixo de $x$. As chances se multiplicam:

$$ \Pr[M_n \le x] = F(x)^n \qquad \Pr[M_n > x] = 1 - F(x)^n $$

O programa da aula calcula a segunda expressão com $F(x) = 0{,}99$.

## O nome é de 2013, mas a prática de medir a cauda já existia

Em 2007, a equipe do Dynamo, o banco de chave e valor da Amazon, explicou por que não escrevia metas com média nem com mediana. Um cliente com histórico longo de compras exige mais trabalho do sistema, e uma meta na média esconderia justamente esse cliente. As metas internas eram medidas no percentil 99,9, e o texto registra um limite econômico: ir além dele custaria demais para o ganho obtido [@decandia2007, p. 207]. No mesmo artigo, os percentis 99,9 de leitura e de escrita ficam cerca de dez vezes acima das médias [@decandia2007, p. 214].

Esse trabalho trata a cauda como questão de **quem** sofre. Em 2013, Jeffrey Dean e Luiz André Barroso acrescentaram a questão de **quantos** sofrem, e deram nome ao problema [@dean2013]. O argumento deles é um paralelo com tolerância a falhas. Ninguém constrói um centro de dados supondo que nenhum disco vai quebrar: constrói-se um todo confiável com partes que falham. Do mesmo modo, eliminar toda a variação de tempo é inviável em escala grande, e o que resta é montar um todo previsível com partes imprevisíveis.

Dois números do artigo mostram o tamanho do efeito. O primeiro é hipotético: com uma resposta lenta em cada 10.000 e 2.000 servidores por pedido, quase um pedido em cada cinco fica lento [@dean2013, p. 76]. A conta da aula confirma: $1 - 0{,}9999^{2000} = 18{,}1\%$. O segundo foi medido em um serviço real do Google, visto da raiz da árvore de chamadas:

| O que terminou | p50 | p95 | p99 |
|---|---|---|---|
| Uma folha sorteada | 1 ms | 5 ms | 10 ms |
| 95% das folhas | 12 ms | 32 ms | 70 ms |
| Todas as folhas | 40 ms | 87 ms | 140 ms |

Compare a primeira e a última linha [@dean2013, p. 77]. O p99 de uma folha é 10 ms, e metade dos pedidos completos leva 40 ms ou mais. Ninguém que olhasse o painel de uma folha preveria isso. Compare também as duas últimas: esperar os 5% finais responde por metade do p99 do pedido completo.

## O leque existe fora dos exemplos, e tem um tamanho conhecido

Alguém poderia achar que 40 ou 100 chamadas são exagero de aula. Um estudo de 2023 sobre os microsserviços da Meta mediu os rastros de três famílias de pedidos. Na família que monta páginas, a profundidade mediana é de 4 níveis e a largura mediana é de 472 chamadas em um mesmo nível. No percentil 99, a profundidade sobe só para 6, enquanto a largura passa de 7 mil [@huye2023, p. 9]. As árvores são rasas e largas, e os autores ligam parte disso à divisão dos dados: buscar uma coleção de itens exige perguntar a muitas partes.

Duas cautelas evitam uma leitura apressada. A largura soma todas as chamadas do nível, e nem todas correm ao mesmo tempo nem são obrigatórias. E as outras duas famílias do estudo têm largura mediana de 1 e de 3. O leque largo é real, mas o seu sistema pode não o ter. **Conte antes de otimizar.**

## Cinco grupos olham a mesma cauda e apontam causas diferentes

Autores que concordam sobre a conta discordam sobre a origem da lentidão. Isso importa porque cada origem pede um remédio.

| Quem | De onde vem a cauda | O que sugere fazer |
|---|---|---|
| Dean e Barroso (2013) | Interferência: máquina compartilhada, tarefas de fundo, coleta de lixo, filas, energia | Conviver e mascarar, com réplicas |
| Li e outros (2014) | Uma parte é inevitável, por causa da fila; o excesso vem do sistema operacional e da configuração | Comparar com o ideal da fila e remover o excesso |
| Primorac e outros (2021) | Soma de trabalho da consulta e soluço da máquina | Mascarar só o soluço, e só com folga |
| Gardner (2017) | Produto do tamanho da tarefa pela lentidão do servidor | Copiar só para servidor ocioso |
| Wodislawski e Morrison (2026) | O próprio código, em caminhos raros | Medir e consertar os pedidos lentos |

Li e colegas começam pela teoria das filas e calculam a melhor cauda possível para um servidor. Mesmo com trabalho de duração fixa, pedidos que chegam em rajada formam fila, e a fila cria cauda [@li2014, p. 2]. Depois medem três servidores reais e procuram a diferença. No Memcached em quatro núcleos, a 80% de uso, o p99,9 caiu de 14 ms para 32 µs quando eles corrigiram agendamento, interrupções e economia de energia [@li2014, p. 2]. É um resultado incômodo para a ideia de que a cauda é um fato da natureza: naquele caso, quase toda ela era configuração.

Primorac, Argyraki e Bugnion escrevem o tempo de serviço como $S = P + J$. $P$ depende da consulta e se repete em qualquer réplica. $J$ depende do estado da máquina naquele instante [@primorac2021, p. 375]. Gardner, em sua tese de doutorado, usa um produto, $X \cdot S$, em que $X$ é o tamanho próprio da tarefa e $S$ é a lentidão do servidor [@gardner2017, p. 110]. As duas formas dizem a mesma coisa em essência: **uma tarefa grande é grande em todas as réplicas**. Mandar uma cópia só ajuda contra a outra parcela.

Wodislawski e Morrison, em um manuscrito de outubro de 2026, lembram que muitos serviços têm tempos dispersos mesmo com a máquina sob controle, e que então vale procurar no código o caminho que só os pedidos lentos percorrem. Em cinco serviços de um conjunto de testes, eles relatam p99 de latência entre 21% e 5 vezes melhor nos casos otimizados [@wodislawski2026, p. 1]. É um texto recente, ainda sem revisão por pares conhecida por esta aula.

Os cinco não se anulam. Um roteiro que os combina, e que é leitura desta aula, faz três perguntas em ordem. A cauda aparece em **uma** réplica por vez ou em todas juntas? O mesmo pedido, repetido, continua lento? A fila explica o que sobra?

## Quatro vizinhos com que a cauda é confundida

**Média alta.** Um serviço pode ter média ótima e cauda ruim. No exemplo de Dean e Barroso, uma chamada típica leva 10 ms e 1 em 100 leva 1 segundo. A média é perto de 20 ms, e nenhum pedido real leva 20 ms.

**Componente lento.** Se um dos 40 serviços é sempre lento, a tela é sempre lenta, e o rastro mostra o culpado. A cauda ampliada é outra coisa: todos cumprem a meta, e o culpado muda a cada pedido. Procurar "o serviço lento" nesse caso leva a uma investigação sem fim.

**Chamadas em série.** Quando uma chamada espera a anterior, os tempos se **somam**. No leque eles competem, e fica o **maior**. As duas situações pioram com a quantidade, mas por contas diferentes, que a parte "Rodar" separa.

**Disponibilidade.** A conta $0{,}99^{40}$ é a mesma de 40 dependências obrigatórias que ficam no ar 99% do tempo. A semelhança é verdadeira: uma resposta que chega depois do prazo vale, para a tela, o mesmo que uma resposta que não chegou. A diferença está no remédio, porque uma resposta atrasada ainda pode ser aproveitada.

# imagine
## O ônibus acerta a regra e esconde três detalhes

A excursão acerta o principal: a saída é marcada pelo último, e a causa muda a cada passeio. Ela engana em três pontos.

O primeiro é a independência. Se chover, dez pessoas atrasam juntas. O ônibus sai atrasado **uma** vez, e não dez. Atrasos com causa comum concentram o estrago em menos passeios do que a conta de multiplicar prevê. A parte "Linhas" demonstra isso.

O segundo é que a pessoa do ônibus não tem cópia. Um serviço costuma ter réplicas, e é isso que permite pedir a mesma informação a duas máquinas. Seria como poder convidar duas pessoas para o mesmo lugar e levar quem chegar antes.

O terceiro é o motorista. Ele pode sair às 8h com quem estiver lá. A analogia faz a espera parecer obrigatória, quando na maior parte das telas ela é uma escolha de projeto.

# preveja
## A intuição fica presa ao número que foi dado

Quem responde "1%" ou "uns 10%" à pergunta da aula está em boa companhia. Em um texto clássico de 1974, Amos Tversky e Daniel Kahneman descrevem apostas com bolas coloridas. Tirar bola vermelha sete vezes seguidas, de um saco com 90% de vermelhas, tem chance de 48%. Tirar vermelha ao menos uma vez em sete, de um saco com 10% de vermelhas, tem chance de 52%. A maioria preferia apostar no primeiro caso a apostar em um evento simples de 50%, e preferia o evento simples ao segundo caso. Nas duas comparações, escolhia a opção menos provável [@tversky1974, p. 1129].

Os autores resumem assim: as pessoas superestimam a chance de **tudo** dar certo e subestimam a chance de **alguma coisa** dar errado. A explicação deles é a ancoragem: a pessoa parte do número oferecido, 90% ou 10%, e ajusta pouco. Na nossa pergunta, o 1% é a âncora. O próprio artigo aplica a ideia a sistemas complexos, em que a chance de falha de cada parte é pequena e a do conjunto é subestimada [@tversky1974, p. 1129].

O experimento usou apostas, não painéis de latência. Que o mesmo viés apareça em equipes de software é uma suposição razoável desta aula, e não um resultado daquele estudo.

## Uma conta de cabeça que funciona, e até onde

A correção mais barata é multiplicar: $n$ chamadas com chance $p$ de lentidão dão perto de $np$. Isso é um teto, e vale até sem independência, porque a chance de uma união nunca passa da soma das chances. Com independência, também há um piso próximo:

$$ np - \binom{n}{2}p^2 \;\le\; 1-(1-p)^n \;\le\; np $$

| Chamadas, com $p = 1\%$ | $np$ | Valor exato |
|---|---|---|
| 10 | 10% | 9,6% |
| 40 | 40% | 33,1% |
| 100 | 100% | 63,4% |

Enquanto $np$ fica abaixo de 10%, a multiplicação erra menos de meio ponto. Quando $np$ chega perto de 1, ela perde o sentido, e a aproximação boa passa a ser $1 - e^{-np}$: com $np = 1$, dá 63,2%. É por isso que o caso das 100 chamadas para em torno de 63%, e não em 100%.

Outro erro comum é subtrair em vez de multiplicar no sentido contrário: "cada serviço precisa ser um pouco melhor". Para a tela com 40 chamadas ser rápida em 99% das vezes, cada chamada precisa ser rápida em $0{,}99^{1/40} = 99{,}975\%$. A tolerância cai de 1 em 100 para 1 em 4.000. Quem lê "99%" e "99,975%" vê uma diferença pequena. Quem lê "1 em 100" e "1 em 4.000" vê o tamanho do pedido.

# rodar
## O p99 da tela é um quantil muito mais alto de cada serviço

A fórmula do máximo pode ser lida ao contrário. Se $\Pr[M_n \le x] = F(x)^n$, o quantil $p$ da tela é o ponto em que $F(x)^n = p$. Logo:

$$ x_p(M_n) = x_{p^{1/n}}(X) $$

Em palavras: **o p99 da tela é o p99,975 de cada serviço, quando são 40**. A tela não inventa lentidão. Ela traz para o dia a dia um pedaço da distribuição que o painel do serviço não mostra.

| Chamadas | O p99 da tela lê este quantil do serviço | Isto é, 1 em |
|---|---|---|
| 1 | 99% | 100 |
| 10 | 99,8995% | 995 |
| 40 | 99,9749% | 3.980 |
| 100 | 99,98995% | 9.950 |
| 1.000 | 99,998995% | 99.500 |

A consequência prática é forte. Com 100 chamadas, o p99 do serviço não informa **quase nada** sobre o p99 da tela. O que decide é o que acontece uma vez em cada dez mil. Se o seu sistema de medição guarda até o p99, ele não consegue responder à pergunta.

## A forma da cauda decide quanto custa crescer

Dois serviços com o mesmo p99 podem se comportar de modos opostos quando o leque aumenta. O experimento abaixo compara três formas, todas com p99 de 10 ms, e calcula o p99 da tela pela fórmula acima. Nada é sorteado.

::: experimento Três serviços com o mesmo p99
```python rodar
from math import log


def exponencial(q):
    return 2.17 * -log(1 - q)


def pareto(q):
    return 1.0 * (1 - q) ** (-1 / 2)


def dois_modos(q):
    return 1000.0 if q > 0.99 else 10.0


formas = {"exponencial": exponencial, "pareto": pareto, "dois modos": dois_modos}
print("n      ", *(f"{nome:>12}" for nome in formas))
for n in (1, 10, 100, 1000):
    q = 0.99 ** (1 / n)
    print(f"{n:<7}", *(f"{f(q):>12.1f}" for f in formas.values()))
```
Cada coluna é um serviço e cada linha é uma largura de leque. Leia de cima para baixo.
:::

**Na exponencial**, multiplicar o leque por 10 **soma** 5 ms. Na de Pareto com expoente 2, multiplicar por 10 **multiplica** o tempo por 3,16, a raiz de 10. Na de dois modos, que é a da aula, tudo salta de 10 para 1.000 ms assim que o leque existe, e depois não piora: a cauda tem um teto.

```svg alt="Gráfico com o número de chamadas em escala de dez no eixo de baixo e o p99 da tela em escala de dez no eixo da esquerda; a linha de dois modos salta para 1.000 ms e fica reta, a de Pareto sobe em rampa até 315 ms e a exponencial quase não sobe, de 10 a 25 ms" legenda="Três serviços com o mesmo p99 de 10 ms. Os dois eixos crescem de dez em dez vezes. A forma da cauda, e não o p99 do serviço, decide o preço de aumentar o leque."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M60 30V215H385" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M60 145H385M60 75H385" stroke="#334155" stroke-width="1" fill="none"/><path d="M75 215L165 75H345" fill="none" stroke="#fb8b8b" stroke-width="4" stroke-dasharray="9 5"/><path d="M75 215L165 180L255 145L345 110" fill="none" stroke="#facc15" stroke-width="4"/><path d="M75 215L165 202.7L255 193.9L345 187.1" fill="none" stroke="#34d399" stroke-width="4" stroke-dasharray="3 5"/><text x="52" y="220" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><text x="52" y="150" font-size="15" fill="#a9b7c6" text-anchor="end">100</text><text x="52" y="80" font-size="15" fill="#a9b7c6" text-anchor="end">1.000</text><text x="75" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="165" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="255" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">100</text><text x="345" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">1.000</text><text x="222" y="260" font-size="15" fill="#a9b7c6" text-anchor="middle">chamadas em paralelo</text><text x="62" y="22" font-size="15" fill="#a9b7c6">p99 da tela, em ms</text><text x="262" y="64" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">dois modos</text><text x="292" y="112" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">Pareto</text><text x="318" y="178" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">exponencial</text></svg>
```

A leitura para projeto é direta. Diante de uma cauda de dois modos, vale caçar a causa do segundo modo ou mascará-la, porque reduzir o leque de 100 para 50 quase não muda nada. Diante de uma cauda de Pareto, reduzir o leque paga bem. Diante de uma exponencial, o leque é barato, e o esforço rende mais em outro lugar.

## Os números do Google mostram uma cauda que engrossa

A tabela de 2013 permite uma verificação que o artigo não faz. A conta a seguir é desta aula, e supõe folhas independentes e uma largura $n$ igual em todos os pedidos.

Metade dos pedidos completos termina em 40 ms: $F(40)^n = 0{,}5$. E 99% terminam em 140 ms: $F(140)^n = 0{,}99$. Tomando logaritmos e dividindo, a largura $n$ desaparece:

$$ \frac{\ln F(40)}{\ln F(140)} = \frac{\ln 0{,}5}{\ln 0{,}99} \approx 69 $$

Para caudas pequenas, $-\ln F(x) \approx \bar F(x)$. Então passar de 40 ms é cerca de 69 vezes mais comum que passar de 140 ms. Se a cauda fosse exponencial nesse trecho, a constante de tempo dela seria $100/\ln 69 \approx 23{,}6$ ms. Mas entre o p95 e o p99 de uma folha, 5 e 10 ms, a constante seria $5/\ln 5 \approx 3{,}1$ ms.

A cauda decai quase oito vezes mais devagar longe do que perto. Uma única exponencial não descreve as duas regiões. Isso é compatível com a mistura que o artigo descreve em palavras: um regime normal e interferências raras. E ensina uma regra de medição: **não estenda para cima uma curva ajustada no p95**.

## Esperar quase todos muda a conta de classe

Se a tela aceita aparecer com até $m$ respostas faltando, ela só fica lenta quando $m+1$ chamadas ou mais atrasam. O número de lentas segue a distribuição binomial:

$$ \Pr[\text{tela lenta}] = 1 - \sum_{i=0}^{m} \binom{n}{i} p^i (1-p)^{n-i} $$

| Respostas que podem faltar | 40 chamadas | 100 chamadas |
|---|---|---|
| nenhuma | 33,1% | 63,4% |
| 1 | 6,1% | 26,4% |
| 2 | 0,7% | 7,9% |
| 3 | menos de 0,1% | 1,8% |

Tolerar **duas** faltas em 40 leva a tela de 33,1% para 0,7% de lentidão, sem tocar em nenhum serviço. Para chegar ao mesmo resultado esperando todos, cada serviço teria de baixar a lentidão de 1 em 100 para cerca de 1 em 5.300. É a base do que Dean e Barroso chamam de resposta boa o bastante: nos sistemas de busca do Google, quando uma fração suficiente das folhas respondeu, o resultado sai, com o cuidado de manter raros os casos incompletos [@dean2013, p. 79].

O mesmo mecanismo explica por que gravar em maioria costuma ter cauda melhor do que ler de todos. Se três réplicas recebem a gravação e duas confirmações encerram o pedido, ele só é lento quando duas ou mais são lentas: $3p^2(1-p) + p^3$. Com $p = 1\%$, isso dá 0,03%. Dean e Barroso observam que algoritmos de quórum toleram a cauda por construção, porque esperam por parte de três a cinco réplicas [@dean2013, p. 80]. Quórum é assunto de outra aula deste nível; aqui interessa que "esperar 2 de 3" e "esperar 3 de 3" estão em lados opostos da mesma fórmula.

A conta tem uma condição escondida: as faltas precisam ser **trocáveis**. Em uma busca, qualquer folha pode faltar. Na tela do Banco Alameda, faltar o saldo e faltar uma propaganda não são a mesma coisa. Por isso a decisão da aula separa um item obrigatório dos demais, em vez de aceitar "qualquer 38 de 40".

## Em série, os tempos somam e os percentis não

Uma chamada que depende da anterior forma uma cadeia. A média da cadeia é a soma das médias, sempre. O p99 da cadeia **não** é a soma dos p99, e pode errar para os dois lados.

::: experimento Dois serviços em série
```python rodar
from itertools import product


def quantil(dist, q):
    soma = 0.0
    for valor, chance in sorted(dist.items()):
        soma += chance
        if soma >= q - 1e-12:
            return valor


def somar(a, b):
    total = {}
    for (x, p), (y, q) in product(a.items(), b.items()):
        total[x + y] = total.get(x + y, 0) + p * q
    return total


for chance in (0.009, 0.004):
    etapa = {10: 1 - chance, 500: chance}
    duas = somar(etapa, etapa)
    print(
        f"lenta em {chance:.1%}: p99 de uma = {quantil(etapa, 0.99)} ms, p99 de duas em série = {quantil(duas, 0.99)} ms"
    )
```
A distribuição é exata. Cada etapa leva 10 ms, ou 500 ms quando soluça.
:::

**Com soluço em 0,9% das vezes**, cada etapa tem p99 de 10 ms, e as duas juntas têm p99 de 510 ms. A soma dos p99 daria 20. O motivo é o mesmo do leque: duas chances de soluço passam de 1%. Com soluço em 0,4%, a soma acerta. A diferença entre os dois casos **não aparece** no p99 de cada etapa.

Em um sistema real, leques e cadeias se combinam em árvore. O tempo do pedido é o do **caminho crítico**, a sequência mais demorada de chamadas dependentes. A equipe do CRISP, na Uber, calcula esse caminho para cada pedido e depois agrega milhões deles, porque o caminho muda de um pedido para outro [@zhang2022, p. 656]. Em um dos casos relatados, uma chamada ausente do caminho nos rastros do p50 ocupava 47% do tempo nos do p95 [@zhang2022, p. 663]. Quem olha o rastro típico não vê o que faz a cauda.

## Cada técnica mexe em uma letra da fórmula

Com o que já foi derivado, as técnicas conhecidas deixam de ser uma lista para decorar. Cada uma altera um termo.

| Técnica | O que ela muda | O que ela cobra |
|---|---|---|
| Resumo pronto, menos chamadas | Diminui $n$ | Dado com algum atraso |
| Resposta parcial com prazo | Troca $m = 0$ por $m > 0$ | Tela incompleta e uma meta de completude |
| Corrigir a origem do soluço | Diminui $p$ | Investigação em cada serviço |
| Pedido de reserva | Troca $p$ por $p \cdot p$ na parte independente | Envios extras e operação que possa repetir |
| Pedidos amarrados | O mesmo, com a cópia já na fila da outra máquina | Servidores que se avisam e cancelam |
| Sincronizar tarefas de fundo | Aumenta a parte comum e diminui a própria | Todos soluçam juntos, por pouco tempo |

Os pedidos amarrados merecem uma explicação. O cliente envia a duas máquinas logo de início, e cada cópia sabe da outra. Quando uma começa a executar, avisa a outra para desistir. O ganho está em não precisar esperar um prazo para reagir. No teste de leitura do BigTable, o p99 caiu 37% em um grupo de máquinas quase ocioso, com menos de 1% de uso extra de disco [@dean2013, p. 78]. A técnica só faz sentido quando a espera está na **fila**. Se a lentidão surge durante a execução, as duas já se decidiram e o aviso não ajuda.

A última linha da tabela também surpreende. Ela não reduz o trabalho de ninguém: muda a **correlação**. A próxima parte mostra a conta.

# linhas
## Por que o máximo cresce devagar ou depressa: duas derivações

A tabela da parte "Rodar" mostrou a exponencial somando e a de Pareto multiplicando. Agora vem o motivo.

::: teorema Crescimento do máximo
Sejam $X_1, \dots, X_n$ independentes, com a mesma distribuição.
(a) Se $\Pr[X > x] = e^{-\mu x}$, então $E[M_n] = \frac{1}{\mu}\left(1 + \frac12 + \dots + \frac1n\right)$, que cresce como $\frac{\ln n}{\mu}$.
(b) Se $\Pr[X > x] = (x_0/x)^{\alpha}$ para $x \ge x_0$, então $\Pr[M_n \le n^{1/\alpha} x_0\, y] \to e^{-y^{-\alpha}}$ para todo $y > 0$: o máximo cresce como $n^{1/\alpha}$.
:::

::: demonstracao
**(a)** Imagine as $n$ chamadas correndo ao mesmo tempo. A primeira a terminar é o mínimo de $n$ exponenciais, que também é exponencial, com taxa $n\mu$, e leva em média $\frac{1}{n\mu}$. A exponencial não tem memória: as $n-1$ que restam se comportam como se começassem agora. A próxima termina depois de $\frac{1}{(n-1)\mu}$ em média, e assim por diante, até a última, que leva $\frac{1}{\mu}$ sozinha. A soma dessas esperas é $\frac1\mu \sum_{i=1}^n \frac1i$. A soma dos inversos cresce como $\ln n$.

**(b)** Para $n$ grande, $n^{1/\alpha} y \ge 1$, e a cauda no ponto $x = n^{1/\alpha} x_0 y$ vale $(n^{1/\alpha} y)^{-\alpha} = y^{-\alpha}/n$. Logo $\Pr[M_n \le x] = \left(1 - \frac{y^{-\alpha}}{n}\right)^n$, que tende a $e^{-y^{-\alpha}}$ pelo limite que define a exponencial.
:::

**A demonstração de (a) traz uma imagem útil.** Com 100 chamadas exponenciais, a espera média é 5,19 vezes a de uma. Dessas 5,19 unidades, a **última** chamada responde por 1 inteira, e as duas últimas por 1,5. É a versão teórica do que a tabela do Google mostrou com os 5% finais.

Os dois limites não são uma coleção de casos avulsos. Fisher e Tippett mostraram, em 1928, que a distribuição limite do maior valor de uma amostra grande precisa satisfazer uma equação que restringe muito a forma dela [@fisher1928]. Isso explica por que vale classificar caudas em famílias em vez de decorar curvas.

## Se a lentidão tem causa comum, a conta independente é um teto

A aula avisa que a conta supõe independência. Falta dizer **para que lado** ela erra. A resposta depende de como a dependência surge.

Suponha que exista uma condição $Z$ compartilhada: a hora do dia, a carga do banco, o estado da rede. Dada a condição, cada chamada é lenta com chance $Q = q(Z)$, sem influência das outras. Em média, $E[Q] = p$: o painel de cada serviço continua mostrando 1%.

::: teorema Causa comum
Nesse modelo, $\;p \;\le\; \Pr[M_n \text{ lento}] \;\le\; 1 - (1-p)^n$.
:::

::: demonstracao
Dada a condição, a chance de todas serem rápidas é $(1-Q)^n$. Tirando a média, $\Pr[\text{todas rápidas}] = E[(1-Q)^n]$. A função $t \mapsto t^n$ é convexa em $[0,1]$. Pela desigualdade de Jensen, a média da função é maior ou igual à função da média: $E[(1-Q)^n] \ge (1 - E[Q])^n = (1-p)^n$. Isso dá o teto. O piso vale porque, se a primeira chamada é lenta, a tela é lenta.
:::

**O experimento reparte o mesmo 1% entre uma causa comum**, que atinge todos de uma vez, e uma causa própria de cada chamada.

::: experimento O mesmo 1%, três origens
```python rodar
from random import Random

sorteio = Random(11)


def tela(n, comum, propria):
    if sorteio.random() < comum:
        return True
    return any(sorteio.random() < propria for _ in range(n))


n, telas = 40, 20000
for fatia in (0.0, 0.5, 0.9):
    comum = 0.01 * fatia
    propria = (0.01 - comum) / (1 - comum)
    lentas = sum(tela(n, comum, propria) for _ in range(telas)) / telas
    conta = 1 - (1 - comum) * (1 - propria) ** n
    print(f"causa comum {fatia:.0%}: simulado {lentas:.1%}, conta {conta:.1%}")
```
A coluna da conta usa a fórmula exata do modelo de duas causas. Nos três casos, cada serviço isolado é lento em 1% das vezes.
:::

**A tela vai de 33% para 5% de lentidão sem que nenhum painel de serviço mude.** Esse é o motivo de uma equipe calcular 33% e medir 12%: a conta não está errada, a suposição está.

Há um caso em que a conta erra para o outro lado. Imagine 100 servidores que fazem manutenção em rodízio, um de cada vez, sem parar. Cada um está ocupado 1% do tempo, e **sempre** existe um ocupado. Uma tela que precisa dos 100 é lenta em 100% das vezes, e não em 63%. Aqui a dependência é negativa: a lentidão de um garante a rapidez dos outros. O único limite geral é a soma, $\min(1, np)$. Daí vem uma recomendação de Dean e Barroso que parece errada à primeira vista: em leques largos, vale **sincronizar** a manutenção das máquinas, para que todas solucem no mesmo instante breve e estraguem poucos pedidos [@dean2013, p. 76].

```svg alt="Duas linhas do tempo com quatro servidores cada. À esquerda, as manutenções estão espalhadas e oito das oito telas encontram alguma. À direita, as manutenções acontecem juntas e só duas das oito telas são atingidas" legenda="Cada linha é um servidor, e o bloco rosa é a manutenção dele. O trabalho total é igual nos dois quadros. Espalhada, a manutenção atinge toda coluna de telas; junta, atinge duas de oito."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="105" y="26" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">em rodízio</text><text x="295" y="26" font-size="17" fill="#34d399" text-anchor="middle" font-weight="700">sincronizada</text><g fill="#17202c" stroke="#334155" stroke-width="1.5"><rect x="25" y="44" width="160" height="26"/><rect x="25" y="76" width="160" height="26"/><rect x="25" y="108" width="160" height="26"/><rect x="25" y="140" width="160" height="26"/><rect x="215" y="44" width="160" height="26"/><rect x="215" y="76" width="160" height="26"/><rect x="215" y="108" width="160" height="26"/><rect x="215" y="140" width="160" height="26"/></g><g fill="#f472b6"><rect x="25" y="46" width="40" height="22"/><rect x="65" y="78" width="40" height="22"/><rect x="105" y="110" width="40" height="22"/><rect x="145" y="142" width="40" height="22"/><rect x="255" y="46" width="40" height="22"/><rect x="255" y="78" width="40" height="22"/><rect x="255" y="110" width="40" height="22"/><rect x="255" y="142" width="40" height="22"/></g><g fill="#fb8b8b"><path d="M29 178h12v12h-12zM49 178h12v12h-12zM69 178h12v12h-12zM89 178h12v12h-12zM109 178h12v12h-12zM129 178h12v12h-12zM149 178h12v12h-12zM169 178h12v12h-12zM259 178h12v12h-12zM279 178h12v12h-12z"/></g><g fill="#34d399"><circle cx="225" cy="184" r="6"/><circle cx="245" cy="184" r="6"/><circle cx="305" cy="184" r="6"/><circle cx="325" cy="184" r="6"/><circle cx="345" cy="184" r="6"/><circle cx="365" cy="184" r="6"/></g><text x="105" y="214" font-size="16" fill="#e6edf3" text-anchor="middle">8 de 8 telas lentas</text><text x="295" y="214" font-size="16" fill="#e6edf3" text-anchor="middle">2 de 8 telas lentas</text><text x="200" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">tempo, da esquerda para a direita</text></svg>
```

## Qual serviço melhorar primeiro quando eles não são iguais

Em sistemas reais, cada chamada $i$ tem sua chance $p_i$ de atraso. Com independência, a tela é rápida com chance $R = \prod (1-p_i)$. Quanto $R$ melhora se um serviço melhora um pouco? Derivando:

$$ -\frac{\partial R}{\partial p_i} = \prod_{j \ne i}(1-p_j) = \frac{R}{1-p_i} $$

Com chances pequenas, esse valor é quase igual para todos. Tirar um ponto percentual de atraso de **qualquer** serviço vale quase o mesmo para a tela. Isso contraria um impulso comum, o de tratar o serviço mais importante para o negócio como o mais importante para a cauda. A prioridade passa a ser o preço: onde custa menos retirar um ponto?

Dois limites práticos. Um serviço não pode melhorar mais do que o seu próprio $p_i$. Se 39 serviços atrasam 0,1% e um atrasa 5%, a tela atrasa 8,6%. Zerar esse um leva a 3,8%, e zerar **dez** dos outros leva só a 7,7%. E um serviço chamado várias vezes pela mesma tela conta várias vezes: com $k$ chamadas, a chance entra como $(1-p_i)^k$, e a derivada é multiplicada por quase $k$. Procure primeiro quem é chamado em laço.

## A mesma cauda pesa mais em quem precisa de mais chamadas
A seção anterior escolhe o serviço a melhorar pela tela. Falta perguntar **de quem** é a tela. Um leque que cresce com a vida da pessoa distribui a lentidão de modo desigual, mesmo quando cada serviço trata todo mundo igual. A cena é composta e fictícia, com números inventados.

A rede municipal de ensino abriu a matrícula pela internet. A página faz 12 chamadas por criança, todas obrigatórias, e cada uma passa de 10 segundos em 1% das vezes. Quando passa, muita gente recomeça o formulário. Na primeira semana entraram 20 mil famílias.

| Crianças na família | Famílias | Chamadas | Chance de tela lenta | Famílias com tela lenta |
|---|---|---|---|---|
| 1 | 14.000 | 12 | 11,4% | 1.591 |
| 2 | 4.000 | 24 | 21,4% | 857 |
| 3 | 1.400 | 36 | 30,4% | 425 |
| 4 | 600 | 48 | 38,3% | 230 |

A conta supõe independência, como no começo da aula. No total, 15,5% das telas foram lentas.

### Três pessoas, três números verdadeiros
Rosália, responsável pelo produto, apresenta à prefeitura: "84,5% das telas rápidas". É verdade, e o contrato pede 80%.

Silas chefia o serviço de vagas, chamado em todas as telas. O p99 dele está na meta. Já passou dois fins de semana investigando "a lentidão das vagas" e não achou defeito, porque não há. Quando ouve falar em matrícula, prepara a defesa.

Severina trabalha na secretaria de uma escola afastada. Ela não tem número, tem uma fila no balcão: mães e avós com três ou quatro crianças, celular emprestado, na terceira tentativa. Mandou um recado: "aqui não funciona". Responderam que o painel estava verde.

### Quem reclama não é uma amostra de quem espera
Rosália faz o que parece justo: abre as reclamações. São 96 de famílias com uma criança e 5 de famílias com quatro. Conclui que o problema está nas famílias pequenas. Divida pelo que cada grupo sofreu: reclamaram 6% das famílias de uma criança que pegaram tela lenta, e 2% das de quatro. Quem tem quatro crianças foi ao balcão, ou desistiu por aquele dia.

Isso não é só da cena. Zhi Liu, Uma Bhandaram e Nikhil Garg estudaram mais de 100 mil avisos de moradores ao departamento de parques de Nova York. Usaram os avisos repetidos sobre o mesmo problema para estimar a demora em avisar. Problemas parecidos eram informados em ritmo bem diferente conforme o bairro, com diferenças de até três vezes, e o ritmo subia com renda e escolaridade [@liu2023, p. 1 e 3]. São árvores caídas, e não telas, e a correlação não diz a causa. A leitura desta aula é curta: **reclamação mede a lentidão multiplicada pela facilidade de reclamar.**

E há um contrapeso honesto. Metade das telas lentas, 1.591 de 3.103, é mesmo de famílias com uma criança. Olhar só para as famílias grandes também deixaria muita gente esperando.

### Três consertos, e quem paga cada um
| Conserto | Telas lentas | Quem paga |
|---|---|---|
| Baixar a lentidão de cada serviço | depende de quanto cada um consegue | todas as equipes, inclusive as que já cumprem a meta |
| Mostrar a página sem a lista de vagas | some a espera | a família, que escolhe a escola sem saber se há lugar |
| Uma chamada por família, e não por criança | 11,4% para todos os tamanhos | a equipe de Silas, por seis semanas |

O terceiro leva as telas lentas de 3.103 para 2.272 e acaba com a desigualdade entre famílias. A equipe de Silas não tem defeito nenhum e é quem vai trabalhar. A busca de vagas por mapa, que ela prometeu às escolas para março, passa para abril.

Rosália leva a proposta e muda a frase de abertura. Em vez de "o seu serviço está lento", diz: "o seu serviço cumpre a meta. A nossa página é que o chama quatro vezes para a mesma família, e só você consegue mudar isso". Silas pede duas coisas: que o atraso do mapa seja anunciado por ela, com o motivo, e que o painel passe a mostrar a lentidão por número de crianças. Enquanto isso, Severina recebe um telefone para marcar matrícula assistida. É um remendo, custa horas de gente, e atende quem está na fila hoje.

::: exercicio Mostre quem a média esconde
O painel do seu produto está na meta, e uma pessoa que atende o público diz que "não funciona". Escreva a mensagem à responsável pelo produto, em até seis frases, propondo o que medir.
:::
::: solucao
Uma versão: "Rosália, os 84,5% estão certos, e o recado da Severina também pode estar. A página faz 12 chamadas por criança, então a chance de lentidão vai de 11% com uma criança a 38% com quatro. As reclamações não mostram isso, porque quem tem mais crianças reclama menos vezes para cada tela lenta. Proponho abrir o painel por número de crianças nesta semana. Se a diferença não aparecer, a minha explicação está errada, e vou à escola ver o que acontece. Se aparecer, o conserto é nosso, e não da equipe de vagas."

**Correção, de 0 a 5.** Não desmente o número existente (1). Liga a lentidão a uma característica de uso, com conta (2). Diz o que a derrubaria (1). Não acusa a equipe que cumpre a meta (1). Perde ponto quem usa a família como história comovente, sem propor medida.
:::

**Um degrau acima.** Uma principal pergunta, em todo painel, "quem faz mais chamadas do que a média?", porque essa pessoa mora na cauda. Uma diretora vê que aceitou uma meta única no contrato e, com ela, combinou que uma em cada cinco telas pode falhar sem que ninguém precise dizer de quem. O verde de Rosália e a fila de Severina saíram da mesma assinatura.

## Quanto vale um pedido de reserva, com a fórmula e com a dependência

No pedido de reserva, a cópia sai depois de um prazo $d$. Se $X$ e $Y$ são os tempos das duas réplicas, o tempo percebido é $T = \min(X, d + Y)$. Com réplicas independentes e a mesma cauda $\bar F$:

$$ \Pr[T > t] = \begin{cases} \bar F(t) & t < d \\ \bar F(t)\,\bar F(t-d) & t \ge d \end{cases} \qquad \text{envios extras por chamada} = \bar F(d) $$

A primeira linha diz que nada muda antes de $d$. A segunda diz que, para passar de $t$, as **duas** precisam falhar. O custo é escolhido por quem opera: pôr $d$ no p95 limita os envios extras a 5%, que é a sugestão de Dean e Barroso [@dean2013, p. 77].

A fórmula permite conferir o desafio da aula. Lá, a tela é lenta quando passa de 1.000 ms, o que exige dois soluços: $0{,}01 \times 0{,}01 = 0{,}0001$ por chamada. Em 40 chamadas, $1 - 0{,}9999^{40} = 0{,}40\%$. O programa mostrou 0,2%. Não há contradição: em 2.000 telas esperam-se 8 lentas, e saíram 4. Um resultado de 4 ou menos acontece em 10% das simulações. **Quanto melhor o remédio, mais amostras são necessárias para medi-lo.** A redução real é de 33,1% para 0,40%, perto de 83 vezes, e não de 160 vezes, como a simulação sugere.

Em uma cauda de Pareto, o produto $\bar F(t)\bar F(t-d)$ se comporta como $t^{-2\alpha}$ para $t$ grande. O expoente dobra, e o crescimento com o leque passa de $n^{1/\alpha}$ para $n^{1/(2\alpha)}$. Na coluna Pareto da parte "Rodar", multiplicar o leque por 10 custaria 1,78 vez em vez de 3,16. O pedido de reserva não só abaixa a curva: ele muda a inclinação dela.

Agora volte à causa comum. Se a condição $Z$ atinge as duas réplicas, a chance de as duas falharem deixa de ser $p^2$:

$$ E[Q^2] = p^2 + \operatorname{Var}(Q) $$

O termo da variância é a parte da lentidão que a cópia **não** alcança. A tabela aplica o modelo de duas causas às telas de 40 chamadas:

| Fatia do 1% que é comum | Sem reserva | Com reserva | Ganho |
|---|---|---|---|
| 0% | 33,1% | 0,40% | 83 vezes |
| 50% | 18,7% | 0,60% | 31 vezes |
| 90% | 4,8% | 0,90% | 5 vezes |
| 100% | 1,0% | 1,0% | nenhum |

A coluna do meio nunca desce abaixo da fatia comum. Antes de construir a reserva, vale medir essa fatia, e o exercício 4 mostra como.

## Quando a cópia deixa de ajudar: o limite de um terço

Até aqui a cópia não custou nada ao resto do sistema. Custa. Cada cópia ocupa uma máquina e aumenta a fila de outros pedidos. Vulimiri e colegas analisaram o caso extremo, em que **todo** pedido vai em dobro e nenhum é cancelado, e definiram a carga limite: a maior ocupação abaixo da qual duplicar sempre reduz a média [@vulimiri2013].

::: teorema Limite de um terço (Vulimiri e outros)
Em servidores com chegadas de Poisson, serviço exponencial e réplicas tratadas como independentes, duplicar todos os pedidos reduz o tempo médio se, e somente se, a carga original $\rho$ for menor que $1/3$.
:::

::: demonstracao
Tome como unidade o tempo médio de serviço. Sem cópias, cada servidor é uma fila M/M/1 com carga $\rho$, e o tempo de resposta é exponencial com taxa $1-\rho$. A média é $\frac{1}{1-\rho}$. Com cópias, a carga dobra e cada servidor responde com taxa $1 - 2\rho$. O pedido fica com a menor de duas respostas, que é exponencial com taxa $2(1-2\rho)$. Duplicar ganha quando $2(1-2\rho) > 1-\rho$, isto é, quando $\rho < \frac13$.
:::

**Há um detalhe que a prova entrega de graça.** Os dois tempos são exponenciais, então a comparação das taxas vale para **todos os percentis**, e não só para a média. Nesse modelo, a carga em que a cópia passa a atrapalhar o p99 é também de um terço.

Com outras distribuições, os autores têm evidência forte, mas sem prova geral, de que o limite fica entre 25% e 50% da carga, e se aproxima de 50% quando o serviço varia muito [@vulimiri2013]. O teto de 50% é imediato: acima dele, dobrar a carga passa de 100%. O experimento repete a ideia com um serviço parecido com o de Primorac: trabalho exponencial mais um soluço raro e longo.

::: experimento A cópia ajuda até a fila cobrar
```python rodar
from random import Random


def simular(carga, copias, pedidos=60000, servidores=20):
    sorteio = Random(5)
    livre = [0.0] * servidores
    agora, tempos = 0.0, []
    for _ in range(pedidos):
        agora += sorteio.expovariate(carga * servidores)
        fins = []
        for s in sorteio.sample(range(servidores), copias):
            soluco = 14.0 if sorteio.random() < 0.01 else 0.0
            servico = sorteio.expovariate(1 / 0.86) + soluco
            livre[s] = max(agora, livre[s]) + servico
            fins.append(livre[s] - agora)
        tempos.append(min(fins))
    tempos.sort()
    return sum(tempos) / pedidos, tempos[int(0.99 * pedidos)]


print("carga   média 1 / 2 cópias    p99 1 / 2 cópias")
for carga in (0.1, 0.2, 0.3, 0.4, 0.45):
    (m1, p1), (m2, p2) = simular(carga, 1), simular(carga, 2)
    print(f"{carga:.2f}    {m1:6.2f} / {m2:6.2f}      {p1:6.1f} / {p2:6.1f}")
```
Vinte servidores, serviço médio de 1 unidade de tempo, soluço de 14 unidades em 1% das vezes. As cópias não são canceladas. Os números são de uma simulação com uma semente, e as casas decimais mudam com outra.
:::

**Com carga de 10%**, a cópia corta o p99 de 14,2 para 3,0. Com 40%, ela o **aumenta** de 16,0 para 22,6. O mesmo código, no mesmo sistema, é remédio de madrugada e veneno no horário de pico.

## Três teorias da cópia, e a condição em que cada uma vale

Os teóricos chegaram a respostas que parecem opostas. A diferença está nas hipóteses.

| Estudo | Hipótese que decide | Conclusão |
|---|---|---|
| Shah, Lee e Ramchandran (2013) | Tempos independentes entre réplicas; retirada instantânea da cópia | Com serviço sem memória, enviar a todas é ótimo em qualquer carga; com cauda leve e carga alta, o ótimo é não copiar |
| Joshi, Soljanin e Wornell (2017) | Tempos independentes; custo contado em tempo de máquina | A forma da cauda decide: se for log-convexa, copiar reduz tempo e custo; se for log-côncava, só reduz o tempo com pouca carga |
| Gardner (2017) | O tamanho da tarefa é o mesmo em todas as réplicas | Um pouco de cópia ajuda; cópia demais leva o sistema à instabilidade |

No primeiro estudo, a mesma vantagem desaparece quando retirar a cópia leva tempo e a carga é alta [@shah2013, p. 2]. No segundo, log-convexa quer dizer, em termos práticos, que uma chamada que já demorou tende a demorar ainda mais, e então começar de novo em outra máquina compensa [@joshi2017, p. 5]. A tese de Joshi já trazia a afirmação que surpreende: há regimes em que a cópia reduz também a carga nas filas [@joshi2016].

Gardner ataca a hipótese dos outros dois. Com tempos independentes, uma tarefa enorme pode ficar minúscula por sorteio em alguma réplica, o que não acontece com trabalho de verdade [@gardner2017, p. 110]. Quando o tamanho é o mesmo em todas, o tempo médio primeiro cai e depois explode conforme aumentam as cópias. Poloczek e Ciucu chegam a um aviso parecido por outro caminho: uma réplica a mais pode estabilizar um sistema sobrecarregado, e outra pode derrubá-lo de novo [@poloczek2016, p. 1].

A saída de Gardner é uma regra de despacho: consulte algumas réplicas, copie só para as que estiverem **ociosas** e, se nenhuma estiver, envie uma única vez. Ela demonstra que essa regra não leva o sistema à sobrecarga [@gardner2017, p. 111]. A regra de Primorac e colegas, publicada quatro anos depois, segue o mesmo princípio com uma fila central por parte dos dados [@primorac2021, p. 380].

## Prever a cauda com dois números

Medir o p99,9998 de um serviço exige milhões de amostras. Um caminho alternativo ajusta uma curva com o que é barato medir. Nguyen e colegas propõem, para servidores muito ocupados, a forma $F(x) = (1 - e^{-\mu x})^{\alpha}$, cujos parâmetros saem da **média** e da **variância** do tempo de uma tarefa. Para um leque de $N$ partes iguais e independentes, a tela herda a mesma forma, com $\alpha$ multiplicado por $N$:

$$ x_p = -\frac{1}{\mu}\,\ln\!\left(1 - p^{1/(N\alpha)}\right) $$

Em simulações com carga de 90% e até 1.000 partes, o erro no p99 ficou dentro de 10% [@nguyen2016, p. 4]. Com 80%, chegou a 20% nos casos sem corte de cauda. O texto se apresenta como trabalho em andamento, e a justificativa teórica é a aproximação de tráfego pesado, que só vale com fila longa.

Repare na tensão com a seção sobre os números do Google. A fórmula supõe que uma curva suave liga o meio à ponta. Quando a cauda vem de soluços raros, e não de fila, média e variância não enxergam a ponta. A previsão serve para planejar capacidade em sistema cheio. Ela não serve para prometer um p99,9 em sistema folgado.

# quebre
## A média de percentis não é percentil de nada

A parte curta avisa que a média dos p99 não é o p99 da tela. O erro também aparece longe de telas, no painel de um serviço só. Duas réplicas informam seu p99 a cada minuto, e o painel mostra a média delas.

::: experimento Duas réplicas, um painel
```python rodar
from random import Random

sorteio = Random(3)


def p99(valores):
    return sorted(valores)[int(0.99 * len(valores))]


def medir(quantas, media):
    return [sorteio.expovariate(1 / media) for _ in range(quantas)]


rapida, lenta = medir(90000, 10), medir(10000, 100)
print(f"p99 de cada réplica: {p99(rapida):.0f} ms e {p99(lenta):.0f} ms")
print(f"média dos dois p99: {(p99(rapida) + p99(lenta)) / 2:.0f} ms")
print(f"média ponderada pelo tráfego: {0.9 * p99(rapida) + 0.1 * p99(lenta):.0f} ms")
print(f"p99 de todos os pedidos juntos: {p99(rapida + lenta):.0f} ms")
```
Nove em cada dez pedidos vão para a réplica rápida.
:::

**A média simples erra para cima e a ponderada erra muito para baixo.** Nenhuma correção de pesos resolve, porque dois percentis não guardam a informação necessária para achar o terceiro. É preciso juntar as **distribuições**.

Guardar todas as medidas custa caro. A saída são resumos que se combinam, os *sketches*. Masson, Rim e Lee mostram por que o tipo de erro do resumo importa. Um resumo com erro de meio ponto na **posição** pode devolver, no lugar do p99, qualquer valor entre o p98,5 e o p99,5. Nos 2 milhões de tempos de resposta que eles analisam, isso vai de 2 a 20 segundos. O DDSketch, proposto por eles, limita o erro em relação ao **valor**, e dois resumos somados têm a mesma garantia de um só [@masson2019, p. 2]. Os autores trabalham em uma empresa que vende monitoração e usam o próprio método, o que vale saber ao ler as comparações. A garantia é demonstrada no artigo e não depende disso.

A ideia cabe em poucas linhas. O experimento guarda, para cada medida, só o número de uma caixa, e as caixas crescem em proporção fixa. Somar dois resumos é somar contadores. É uma versão reduzida, escrita para esta aula a partir da descrição do artigo, sem o limite de memória do original.

::: experimento Somar resumos em vez de tirar média
```python rodar
from collections import Counter
from math import ceil, log
from random import Random

alfa = 0.02
base = (1 + alfa) / (1 - alfa)


def resumir(valores):
    return Counter(ceil(log(v, base)) for v in valores)


def quantil(resumo, q):
    posicao, vistos = q * (sum(resumo.values()) - 1), 0
    for caixa in sorted(resumo):
        vistos += resumo[caixa]
        if vistos > posicao:
            return 2 * base**caixa / (base + 1)


def medir(sorteio, quantas, media):
    return [sorteio.expovariate(1 / media) for _ in range(quantas)]


sorteio = Random(3)
rapida, lenta = medir(sorteio, 90000, 10), medir(sorteio, 10000, 100)
juntos = resumir(rapida) + resumir(lenta)
exato = sorted(rapida + lenta)[int(0.99 * 99999)]
print(f"p99 exato: {exato:.1f} ms")
print(f"p99 pela soma dos resumos: {quantil(juntos, 0.99):.1f} ms")
print(f"guardados: {len(juntos)} contadores no lugar de 100000 medidas")
```
São as mesmas duas réplicas do experimento anterior. O erro permitido é de 2% do valor.
:::

**O resumo erra 0,7%**, dentro dos 2% prometidos. A média ponderada dos p99 errava 61%.

Ao escolher uma ferramenta de métricas, a pergunta concreta é: "quando o painel junta dez máquinas ou dez minutos, ele soma histogramas ou faz média de percentis?".

## O medidor que espera junto não vê a fila

Muitos testes de carga funcionam assim: enviar um pedido, esperar a resposta, enviar o próximo. Quando o servidor trava, o medidor trava com ele e deixa de enviar justamente os pedidos que sofreriam.

::: experimento Dois segundos de travamento, dois medidores
```python rodar
def p99(valores):
    return sorted(valores)[int(0.99 * len(valores))]


def servir(chegadas):
    livre, tempos = 0, []
    for chegada in chegadas:
        inicio = max(chegada, livre)
        if 30000 <= inicio < 32000:
            inicio = 32000
        livre = inicio + 1
        tempos.append(livre - chegada)
    return tempos


def fechado(total):
    livre, tempos = 0, []
    while livre < total:
        envio = livre + 9
        inicio = 32000 if 30000 <= envio < 32000 else envio
        livre = inicio + 1
        tempos.append(livre - envio)
    return tempos


aberto = servir(range(0, 60000, 10))
um_por_vez = fechado(60000)
for nome, tempos in (("um por vez", um_por_vez), ("chegada fixa", aberto)):
    lentos = sum(t > 100 for t in tempos)
    print(f"{nome}: {len(tempos)} medidas, {lentos} acima de 100 ms, p99 = {p99(tempos)} ms")
```
O serviço leva 1 ms e trava por 2 segundos no meio de um minuto. Os dois medidores enviam cerca de 100 pedidos por segundo enquanto tudo vai bem.
:::

**O mesmo servidor**, com o mesmo travamento, tem p99 de 1 ms em um medidor e de 1.470 ms no outro. O primeiro registrou **uma** resposta lenta. O segundo registrou 212.

Schroeder, Wierman e Harchol-Balter estudaram a diferença entre os dois modelos em servidores web, banco de dados, leilão e supercomputação. No sistema **fechado**, um pedido novo só nasce quando outro termina. No **aberto**, os pedidos chegam sem olhar para trás. Com a mesma carga, o tempo médio no aberto pode passar o do fechado em dez vezes ou mais. A variação do tamanho das tarefas pesa muito no aberto e pouco no fechado. Eles também notam que muitos geradores de carga não dizem qual modelo usam [@schroeder2006, p. 2]. Clientes de internet costumam ficar no meio dos dois.

A regra prática é medir a partir do instante em que o pedido **deveria** ter saído, e não de quando saiu.

## Poucas amostras transformam o p99,9 em sorteio

Um teste com 1.000 pedidos tem 37% de chance de não conter **nenhum** dos pedidos mais lentos que o p99,9 verdadeiro, porque $0{,}999^{1000} = 0{,}368$. O número que o relatório mostra nesse caso é otimista, e ninguém percebe.

| Medidas | Quantas se esperam além do p99,9 | Variação típica |
|---|---|---|
| 1.000 | 1 | mais ou menos 1 |
| 10.000 | 10 | mais ou menos 3 |
| 100.000 | 100 | mais ou menos 10 |

Dá para dizer mais do que "poucas amostras são ruins". Ordene as $N$ medidas. O número de medidas abaixo do quantil verdadeiro $x_q$ segue uma binomial com parâmetros $N$ e $q$, **qualquer que seja** a distribuição dos tempos. Escolhendo duas posições que deixem 2,5% de chance de cada lado, a faixa entre elas cobre $x_q$ em pelo menos 95% dos testes:

| Medidas | Quantil | Faixa de 95%, em posições ordenadas |
|---|---|---|
| 1.000 | p99 | da 983ª à 997ª |
| 10.000 | p99 | da 9.880ª à 9.920ª |
| 10.000 | p99,9 | da 9.983ª à 9.997ª |
| 1.000 | p99,9 | da 997ª até além da última |

Para usar, leia os dois tempos nessas posições e publique os dois. A última linha é um aviso: com 1.000 medidas, **não existe** limite superior de 95% para o p99,9. Nenhuma fórmula cria a informação que falta. O cálculo supõe medidas independentes, e logo abaixo aparece o motivo de isso ser otimista.

Junte isso à tabela da parte "Rodar". O p99 da tela de 40 chamadas depende do p99,975 de cada serviço. Para esperar dez medidas além desse ponto, são necessárias 40 mil por serviço, colhidas em condições parecidas. Um teste de dois minutos antes da entrega não fornece isso.

Uma medida a mais, em um p99,9, também não é uma medida **independente**. Soluços vêm em rajadas: duzentos pedidos lentos do mesmo travamento contam como um acontecimento só. Dez mil amostras de dez minutos dizem menos sobre a cauda do que dez mil espalhadas por uma semana.

## O remédio famoso não se repete em qualquer condição

::: debate O pedido de reserva funciona?
**Dean e Barroso (2013)** relatam um teste no Google: ler mil chaves em cem servidores, com cópia após 10 ms, reduziu o p99,9 de 1.800 para 74 ms, com 2% de pedidos a mais [@dean2013, p. 77].

**Primorac, Argyraki e Bugnion (2021)** simularam a mesma política com o prazo ajustado com cuidado pelos autores. Ela ficou à frente entre cerca de 10% e 45% de ocupação, e o sistema entrou em colapso perto de 60%. Acima dessa ocupação, nem uma política ideal, que adivinhasse o futuro, ganharia de modo relevante de uma boa distribuição de carga sem cópia [@primorac2021, p. 378].

**Fireman (2021)**, em tese defendida na Universidade Federal de Campina Grande, simulou o efeito da coleta de lixo. Quando ela atingia 0,18% dos pedidos, a reserva eliminava o problema. Quando atingia 1,8%, a reserva não evitava a piora, de 2,33 vezes, enquanto a técnica proposta, que tira a réplica da fila durante a coleta, evitava [@fireman2021, p. 59].
:::

**Os três resultados podem ser verdadeiros ao mesmo tempo**, porque mudam três condições. A **ocupação**: Dean e Barroso não a informam para esse teste. A **raridade** do soluço: a cópia supõe que a segunda réplica está bem. O **cancelamento**: Dean e Barroso cancelam a cópia que sobra, e Fireman decidiu não cancelar, por considerar que isso raramente é viável com as ferramentas que examinou [@fireman2021, p. 55]. Nas simulações de Primorac, o cancelamento sem custo quase não ajudou [@primorac2021, p. 382]. Ou seja, há desacordo até sobre qual dos detalhes importa.

Cada estudo tem seu limite. O primeiro é um relato de empresa, sem descrição que permita repetir. O segundo usa 5 partes com 2 réplicas no teste real, e a escala maior é simulada. O terceiro compara as técnicas em simulação, com parâmetros medidos em um só serviço.

Uma resposta diferente ao mesmo problema é escolher melhor a **primeira** réplica. O C3, avaliado com o banco Cassandra, ordena as réplicas pelo retorno que recebe delas e controla o ritmo de envio. Os autores relatam até 3 vezes de melhora no p99,9 [@suresh2015, p. 513], e alertam que copiar pedidos em cima de uma escolha ruim de réplica gasta capacidade por pouco ganho.

## A cópia pode sustentar a própria pane

A reserva reage à lentidão enviando mais trabalho. Se a lentidão **vem** de excesso de trabalho, forma-se um ciclo. Bronson e colegas descrevem essa família de panes, chamadas metaestáveis: um gatilho passageiro empurra o sistema, e um efeito que o próprio sistema produz o mantém no chão depois que o gatilho some. O exemplo deles é a nova tentativa [@bronson2021, p. 2]. A reserva tem o mesmo ingrediente, a multiplicação do trabalho. A aula sobre falha em cascata trata do assunto.

Por isso, uma reserva responsável tem um **orçamento**: por exemplo, no máximo 5% de envios extras sobre o total, contados em uma janela curta. Quando o orçamento acaba, ela se desliga sozinha. Um prazo fixo não faz isso. Se tudo ficar lento, todos os pedidos passam do prazo, e os envios extras saltam de 5% para 100%.

::: experimento Um solavanco curto, três orçamentos
```python rodar
from heapq import heappop, heappush
from random import Random


def simular(orcamento, pedidos=30000, servidores=20, carga=0.6):
    sorteio = Random(9)
    livre, tempos = [0.0] * servidores, [0.0] * pedidos
    eventos, copias, credito = [], 0, 0.0
    agora = 0.0
    for i in range(pedidos):
        agora += sorteio.expovariate(carga * servidores)
        heappush(eventos, (agora, 0, i, agora))
    while eventos:
        instante, copia, i, chegada = heappop(eventos)
        if copia:
            if credito < 1:
                continue
            credito -= 1
            copias += 1
        else:
            credito = min(credito + orcamento, 20)
        s = sorteio.randrange(servidores)
        lentidao = 4 if 10000 <= i < 11000 else 1
        livre[s] = max(instante, livre[s]) + lentidao * sorteio.expovariate(1)
        tempo = livre[s] - chegada
        tempos[i] = min(tempos[i], tempo) if copia else tempo
        if not copia and tempo > 8:
            heappush(eventos, (chegada + 8, 1, i, chegada))
    antes, depois = sorted(tempos[5000:10000]), sorted(tempos[20000:])
    return copias / pedidos, antes[4950], depois[9900]


print("orçamento  cópias   p99 antes  p99 bem depois")
for nome, orcamento in (("nenhuma", 0), ("5%", 0.05), ("sem limite", 1)):
    copias, antes, depois = simular(orcamento)
    print(f"{nome:<10} {copias:6.1%} {antes:10.1f} {depois:12.1f}")
```
Vinte servidores a 60% de ocupação. Entre os pedidos 10.000 e 11.000, o serviço fica 4 vezes mais lento e depois volta ao normal. A cópia sai após 8 unidades de tempo e não é cancelada. A última coluna mede os pedidos de 20.000 a 30.000, muito depois da volta.
:::

**Antes do solavanco**, copiar sem limite parecia ótimo: p99 de 10,9 contra 11,7 sem cópia. Depois dele, o p99 fica em 632,7, e o serviço já está normal há milhares de pedidos. A fila deixa os pedidos lentos, a lentidão gera cópias e as cópias mantêm a fila. Com orçamento de 5%, o sistema se recupera. **Um teste feito em dia calmo aprova as duas versões.**

Os padrões da internet trazem esse cuidado escrito. O algoritmo que os navegadores usam para tentar conexões por mais de um endereço, na RFC 8305, é um pedido de reserva: ele recomenda esperar 250 ms antes da segunda tentativa. E **proíbe** esperar menos de 10 ms, para evitar colapso por congestionamento [@rfc8305, seção 5].

Quanto a repetir sem estrago, a RFC 9110 define método idempotente como aquele em que várias solicitações iguais têm o mesmo efeito pretendido de uma só. PUT, DELETE e os métodos seguros são; POST não está na lista [@rfc9110, seção 9.2.2]. A definição fala da intenção no servidor. Um GET que dispara um relatório pesado é seguro para os dados e caro para a máquina.

## O que o número 63% não afirma

::: limite Validade da conta de independência
A conta $1-(1-p)^n$ exige que as chamadas sejam simultâneas, obrigatórias, igualmente distribuídas e independentes. Nos sistemas estudados, cada exigência falha em algum grau. Trate o resultado como um **teto sob causa comum**, e nunca como previsão. Meça a tela.
:::

**Se o valor medido fica muito abaixo do teto**, há uma causa compartilhada para procurar. Se fica acima, desconfie de manutenção em rodízio, de chamadas que não estavam na conta ou de lentidão da própria tela.

# agora
## Cinco exercícios, do cálculo direto a uma questão de qualificação

::: exercicio Conta direta e conta inversa
Uma página faz 25 chamadas obrigatórias em paralelo, independentes, cada uma dentro do prazo em 99,5% das vezes. (a) Qual é a proporção de páginas fora do prazo? (b) Que proporção cada serviço precisaria cumprir para 99% das páginas ficarem no prazo?
:::

::: solucao
(a) $1 - 0{,}995^{25} = 11{,}8\%$. A multiplicação de cabeça dá $25 \times 0{,}5\% = 12{,}5\%$, um teto próximo.

(b) $0{,}99^{1/25} = 99{,}96\%$. Cada serviço teria de sair de 1 falha em 200 para 1 em cerca de 2.500.
:::

::: exercicio Obrigatórias e opcionais
Uma tela tem 3 chamadas obrigatórias, cada uma pronta em até 200 ms em 99,9% das vezes, e 20 opcionais, prontas em até 200 ms em 98% das vezes. A tela aparece aos 200 ms com o que tiver chegado, desde que as obrigatórias estejam lá. (a) Em que proporção das vezes ela aparece no prazo? (b) Em que proporção ela aparece no prazo e **completa**? (c) O que você mostraria à área de negócio?
:::

::: solucao
(a) As opcionais não seguram a tela: $0{,}999^3 = 99{,}70\%$.

(b) Todas precisam chegar: $0{,}999^3 \times 0{,}98^{20} = 0{,}9970 \times 0{,}6676 = 66{,}6\%$.

(c) Os dois números. Um terço das telas sai com algum espaço vazio. A meta de tempo foi cumprida transferindo o problema para a completude, e essa troca é uma decisão de negócio. O segundo número precisa de meta e de painel próprios. Sem isso, uma opcional quebrada por semanas não aparece em lugar nenhum.
:::

::: exercicio Descobrir a causa comum a partir de dois números
O Banco Alameda mede 1% de lentidão em cada um de 40 serviços e 12% nas telas que esperam os 40. (a) Quantas chamadas independentes dariam 12%? (b) No modelo de duas causas da parte "Linhas", que chance tem a causa comum? (c) Se a causa comum atinge também as réplicas, até quanto a reserva poderia baixar os 12%?
:::

::: solucao
(a) Resolva $1 - 0{,}99^{m} = 0{,}12$: $m = \ln 0{,}88 / \ln 0{,}99 = 12{,}7$. As 40 chamadas se comportam como 13.

(b) Seja $c$ a chance da causa comum e $r = (0{,}01 - c)/(1-c)$ a chance própria. Resolva $1 - (1-c)(1-r)^{40} = 0{,}12$. A solução numérica é $c \approx 0{,}70\%$ e $r \approx 0{,}30\%$. Cerca de 70% da lentidão que cada painel mostra vem de algo compartilhado.

(c) Com a reserva, a parte própria vira $r^2$: $1 - (1-c)(1-r^2)^{40} \approx 0{,}74\%$. Quase tudo que sobra é a causa comum. Atacar primeiro a causa compartilhada, sem reserva nenhuma, levaria a tela a $1 - (1-r)^{40} \approx 11{,}4\%$. As duas medidas têm efeitos muito diferentes aqui: a causa comum pesa pouco na tela, porque estraga poucos pedidos de cada vez, e pesa muito no painel de cada serviço.

O modelo tem duas causas por escolha nossa. Dois números medidos não provam que ele é o certo. Para testar, separe as telas por minuto e veja se as chamadas lentas se agrupam.
:::

::: exercicio Orçamento de tempo sem supor independência
Uma cadeia tem duas etapas em série com tempos $A$ e $B$. Sejam $a$ e $b$ os p99,5 de cada uma. Prove que o p99 da soma é no máximo $a + b$, seja qual for a dependência entre as etapas. Generalize para $k$ etapas.
:::

::: solucao
Se $A + B > a + b$, então $A > a$ ou $B > b$, porque as duas não podem estar abaixo ao mesmo tempo. Pela soma das chances, $\Pr[A + B > a + b] \le \Pr[A > a] + \Pr[B > b] \le 0{,}005 + 0{,}005 = 0{,}01$. Logo $\Pr[A+B \le a+b] \ge 0{,}99$, e o menor tempo que cobre 99% é no máximo $a+b$.

Para $k$ etapas, reparta a tolerância: $\varepsilon_1 + \dots + \varepsilon_k = 0{,}01$. A soma dos quantis $1-\varepsilon_i$ limita o p99 da cadeia. O argumento não usou independência em nenhum passo. Compare com o experimento da parte "Rodar": com soluço em 0,9%, o p99,5 de cada etapa já é 500 ms, e o limite de 1.000 ms é verdadeiro, embora folgado diante dos 510.

A mesma ideia serve ao leque: se cada chamada $i$ cumpre o prazo com tolerância $\varepsilon_i$, a tela o cumpre com tolerância de no máximo $\sum \varepsilon_i$. É uma forma segura de dividir uma meta entre equipes, sem discutir correlação.
:::

::: exercicio Quando o trabalho é o mesmo nas duas réplicas
Seja $S_i = P + J_i$ o tempo na réplica $i$, com $P$ comum às duas réplicas e $J_1, J_2$ independentes entre si e de $P$, com cauda $\bar G$. Um pedido vai às duas réplicas ao mesmo tempo, sem fila. (a) Escreva $\Pr[\min(S_1,S_2) > t]$. (b) Mostre que ela nunca é menor que $\Pr[S_1 > t]^2$. (c) Suponha que $J$ valha 0 ou $h$, com chance $\epsilon$ de valer $h$. Para que valores de $t$ a cópia quase não ajuda? (d) O que isso diz sobre medir antes de copiar?
:::

::: solucao
(a) Dado $P$, as réplicas são independentes. Logo $\Pr[\min > t] = E\left[\bar G(t - P)^2\right]$, com $\bar G(u) = 1$ para $u < 0$.

(b) Pela desigualdade de Jensen com o quadrado, $E[\bar G(t-P)^2] \ge \left(E[\bar G(t-P)]\right)^2 = \Pr[S_1>t]^2$. A igualdade exige que $\bar G(t-P)$ não varie com $P$. Tratar as réplicas como independentes, portanto, **promete demais**.

(c) $\bar G(t-P)$ vale 1 se $P > t$, vale $\epsilon$ se $t-h < P \le t$ e vale 0 se $P \le t-h$. Então, com duas cópias, a cauda é $\Pr[P>t] + \epsilon^2 \Pr[t-h < P \le t]$, e com uma é $\Pr[P>t] + \epsilon \Pr[t-h<P\le t]$. A cópia só reduz a segunda parcela. Ela quase não ajuda quando $\Pr[P > t]$ domina, isto é, quando os pedidos acima de $t$ são trabalhosos por natureza.

(d) Repita os mesmos pedidos lentos, fora do pico, várias vezes. Primorac e colegas fizeram isso com 10.000 consultas, mil vezes cada, e usaram o menor tempo como estimativa de $P$ [@primorac2021, p. 382]. Se os pedidos lentos continuam lentos, o remédio está na consulta, no índice ou no tamanho da resposta. Se ficam rápidos, há soluço para mascarar.
:::

## Um roteiro de pesquisa que cabe em duas semanas

**Pergunta.** No seu sistema, quanto da lentidão das chamadas é compartilhada?

**Dados.** Rastros de uma tela ou rotina com pelo menos 10 chamadas paralelas, durante uma semana. De cada chamada, guarde o instante previsto de saída, a duração, o serviço e a máquina. Não guarde conteúdo nem identificação de pessoas.

**Método.** Primeiro, fixe um limite de lentidão antes de olhar os resultados. Calcule a proporção lenta de cada serviço e a conta independente com proporções diferentes, $1 - \prod (1-p_i)$. Compare com a proporção de telas lentas medida. Depois, embaralhe: para cada serviço, troque ao acaso as durações entre telas da **mesma hora** e refaça a proporção mil vezes. O embaralhamento preserva a carga da hora e desfaz a ligação dentro de cada tela. Se o valor medido fica fora da faixa embaralhada, há dependência dentro da tela que a hora não explica.

**Ameaças.** Rastros costumam ser amostrados, e algumas políticas guardam de preferência os lentos. Chamadas canceladas somem dos dados. Relógios de máquinas diferentes discordam, então use durações medidas por quem chamou. Uma semana pode não conter a virada do mês.

**Entrega.** Uma figura com o valor medido e a faixa embaralhada por hora, e uma recomendação: atacar a causa comum, reduzir esperas ou testar a reserva.

# lembrar
## A ordem das medidas segue a força da evidência

Juntando as contas e os estudos, a resposta da entrevista ganha justificativa. A ordem é uma leitura desta aula.

1. **Esperar menos.** Tornar opcional o que pode faltar. O efeito é aritmético e não depende de réplica nem de folga.
2. **Achar a origem.** Repetir os pedidos lentos e procurar causa comum. O estudo de Li e colegas mostra que configuração pode responder pela maior parte da cauda [@li2014].
3. **Tirar o soluço do caminho.** Sincronizar tarefas de fundo, ou retirar a réplica da fila enquanto ela faz manutenção, como propõe Fireman [@fireman2021].
4. **Escolher melhor a réplica.** Evita trabalho extra.
5. **Copiar com orçamento.** Só para operação que pode repetir, com folga de capacidade e desligamento automático.

```svg alt="Fluxo de decisão em três perguntas: a resposta pode faltar, leva a torná-la opcional; o mesmo pedido repetido segue lento, leva a consertar a consulta; as réplicas ficam lentas juntas, leva a tratar a causa comum; se nenhuma resposta for sim, usar reserva com orçamento" legenda="Leia de cima para baixo. Cada sim leva a um remédio que ataca a origem. A reserva fica para quem respondeu não às três perguntas."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><g fill="#17202c" stroke="#6aaeff" stroke-width="2"><rect x="14" y="16" width="190" height="52" rx="9"/><rect x="14" y="96" width="190" height="52" rx="9"/><rect x="14" y="176" width="190" height="52" rx="9"/></g><g fill="#12261f" stroke="#34d399" stroke-width="2"><rect x="262" y="16" width="126" height="52" rx="9"/><rect x="262" y="96" width="126" height="52" rx="9"/><rect x="262" y="176" width="126" height="52" rx="9"/></g><rect x="14" y="258" width="374" height="52" rx="9" fill="#2a2410" stroke="#facc15" stroke-width="2"/><g fill="none" stroke="#a9b7c6" stroke-width="2.5"><path d="M204 42H252M204 122H252M204 202H252M109 68V88M109 148V168M109 228V250"/></g><g fill="#a9b7c6"><path d="M262 42l-11-6v12zM262 122l-11-6v12zM262 202l-11-6v12zM109 96l-6-11h12zM109 176l-6-11h12zM109 258l-6-11h12z"/></g><g font-size="16" fill="#e6edf3" text-anchor="middle"><text x="109" y="38">A resposta</text><text x="109" y="58">pode faltar?</text><text x="109" y="118">Repetido, o pedido</text><text x="109" y="138">segue lento?</text><text x="109" y="198">As réplicas ficam</text><text x="109" y="218">lentas juntas?</text><text x="325" y="38">Torne-a</text><text x="325" y="58">opcional</text><text x="325" y="118">Conserte</text><text x="325" y="138">a consulta</text><text x="325" y="198">Trate a</text><text x="325" y="218">causa comum</text></g><g font-size="15" fill="#34d399" text-anchor="middle"><text x="231" y="34">sim</text><text x="231" y="114">sim</text><text x="231" y="194">sim</text></g><g font-size="15" fill="#facc15"><text x="118" y="87">não</text><text x="118" y="167">não</text><text x="118" y="247">não</text></g><text x="201" y="290" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">Reserva, com orçamento de envios</text></svg>
```

## O que ainda se discute

::: aberto Copiar sem fila central e com carga alta
Acima de cerca de 60% de ocupação, Primorac e colegas não veem ganho relevante em nenhuma política de cópia, no cenário que simularam. Eles deixam para trabalho futuro combinar cancelamento com previsão de soluço, porque cancelar a cópia errada custa caro [@primorac2021, p. 381 e 384].
**Como investigar.** Pergunta: prever o soluço por sinais do sistema operacional desloca o ponto em que copiar deixa de valer? Método: repetir a simulação com um previsor de acerto variável e, depois, um teste em máquinas reais. Ameaça: o soluço simulado tem duração única, e o real não. Mudaria a conclusão: ganho acima de 20% no p99 com ocupação de 70%.
:::

::: aberto Achar no código a causa de um evento em mil
Um perfilador comum procura o que gasta mais tempo no total, e o caminho que só aparece em um pedido a cada mil fica invisível. O PonyTail grava os caminhos de cada pedido e compara os lentos com os demais. O preço é aumentar o tempo médio de serviço entre 9% e 24%, o que os próprios autores consideram alto demais para uso contínuo em todo um centro de dados [@wodislawski2026, p. 2].
**Como investigar.** Pergunta: quanto da gravação pode ser ligada só quando um pedido já está atrasado, sem perder a causa? Método: comparar o diagnóstico completo com o parcial nos mesmos serviços. Ameaça: cinco serviços de um conjunto de testes não representam os seus. A tese de Inho Cho, no MIT, trata da mesma busca com uma ferramenta que aponta as funções que causam a cauda com baixo custo [@cho2023].
:::

::: aberto Que leques existem de verdade?
Boa parte das técnicas é avaliada em sistemas de teste pequenos. Huye e colegas mostram que os pedidos reais da Meta variam em número de filhas, em conjunto de filhas e em simultaneidade, mesmo quando partem do mesmo ponto, e defendem que os bancos de teste passem a incluir essa variação [@huye2023, p. 12].
**Como investigar.** Pergunta: a ordem das técnicas muda quando o leque deixa de ser fixo? Método: gerar pedidos com a distribuição de largura medida e refazer a comparação. Dado: distribuições publicadas por mais de uma empresa. Ameaça: o estudo cobre uma empresa e três famílias de pedidos, com rastros incompletos.
:::

## A cauda também é uma escolha de custo

Existe um remédio que quase sempre funciona: deixar as máquinas ociosas. Com pouca ocupação, a fila some e a cópia fica barata. A tese de Amy Ousterhout, no MIT, nomeia o conflito: aplicações pedem latência da ordem de microssegundos, quem opera o centro de dados pede uso alto das máquinas, e os sistemas da época não entregavam os dois juntos. O sistema que ela apresenta redistribui núcleos entre aplicações a cada poucos microssegundos para reduzir essa troca [@ousterhout2019].

Para quem decide arquitetura, a pergunta final não é técnica. Quanto vale, em dinheiro e em confiança, a diferença entre o p99 e o p99,9 desta tela? A equipe do Dynamo respondeu com uma análise de custo e benefício e parou no p99,9 [@decandia2007, p. 207]. A sua resposta pode parar antes. O que não se sustenta é prometer o p99 da tela sem ter contado as chamadas.

