# ideia
## O consumidor produz lugares vazios
A melhor definição de contrapressão é antiga e cabe em uma simetria. Nas suas notas de aula sobre processos que cooperam, Dijkstra liga um produtor e um consumidor por um espaço com $N$ lugares e observa que os dois papéis são iguais: o consumidor consome itens e **produz lugares vazios**; o produtor consome lugares vazios e produz itens. Um semáforo conta itens, outro conta vagas, e cada lado espera quando o contador dele chega a zero [@dijkstra123, seção 4.3].

::: definicao Contrapressão
Um caminho de dados tem contrapressão quando a falta de capacidade em um ponto reduz, em tempo limitado, o ritmo de entrada dos pontos anteriores, sem que o trabalho aceito seja descartado e sem que alguma fila cresça sem limite.
:::

A definição tem três exigências, e cada uma exclui uma imitação. **Reduz a entrada**: um alarme em um painel não é contrapressão. **Em tempo limitado**: um aviso que demora dez minutos deixa dez minutos de excesso entrar. **Sem descartar o aceito**: isso separa a contrapressão do descarte, assunto da aula [aula:descarte]. Quando a pressão chega à borda do sistema e encontra alguém que não se pode frear, os dois se encontram: a recusa com 429 é um descarte para quem recebe e uma contrapressão para quem sabe obedecer.

## Três jeitos de o aviso voltar
| Forma | Como funciona | Onde aparece |
|---|---|---|
| Bloqueio | Quem escreve fica parado até haver vaga | `await fila.put`, a escrita em um arquivo ou soquete |
| Crédito | Quem recebe diz quanto aceita; quem envia desconta | HTTP/2, Reactive Streams |
| Sinal indireto | Quem envia deduz o aperto por perda ou atraso | TCP |

No HTTP/2, a janela é um crédito em bytes, começa em 65.535 para cada fluxo e para a conexão, e quem recebe a renova com uma mensagem própria. Um detalhe da norma muda projetos: o controle vale entre as duas pontas de **um salto**, não do cliente até o último serviço [@rfc9113, seção 5.2.1]. Havendo um intermediário no meio, o aviso só chega à origem se ele o repassar.

O Reactive Streams põe o crédito em itens: quem recebe pede $n$ elementos, e o texto da iniciativa diz para que serve, permitir que as filas entre threads tenham limite. E acrescenta uma condição: o próprio aviso não pode bloquear, ou se perde a vantagem de trabalhar de modo assíncrono [@reactivestreams].

O QUIC, a base do HTTP/3, mudou um detalhe que ensina muito. No HTTP/2, quem recebe manda **acréscimos** à janela. No QUIC, manda o **total** que aceita desde o início, e um valor menor que o já anunciado não tem efeito [@rfc9000, seção 4.1]. A consequência é leitura nossa: um aviso repetido ou fora de ordem não estraga a conta. Se você desenhar um crédito entre serviços seus, onde mensagens se repetem, mande o total, e não a diferença.

## Controle de fluxo e controle de congestionamento
São dois problemas com a mesma cara.

- **Controle de fluxo** protege quem recebe. Há um dono do limite, e ele sabe dizer quanto cabe.
- **Controle de congestionamento** protege o que há no meio, dividido entre desconhecidos. Ninguém sabe quanto cabe, e a capacidade muda.

Jacobson descreve o segundo a partir de um desastre. Em outubro de 1986, a vazão entre dois lugares separados por 400 jardas, uns 370 metros, caiu de 32 mil bits por segundo para 40 [@jacobson1988, p. 1]. O princípio que ele propõe é o da **conservação**: em equilíbrio, um pacote novo só entra quando um velho sai [@jacobson1988, p. 2]. Releia a frase com a palavra "tarefa" no lugar de "pacote" e você tem o limite de trabalho em andamento de qualquer sistema.

A distinção decide o projeto. Entre a sua importação e o seu banco de dados, use crédito ou bloqueio. Entre mil clientes que você não conhece e a sua API, ninguém tem o número, e o cliente precisa procurar o ritmo.

Uma última palavra que confunde: *backpressure routing*, comum em pesquisa de redes, é um método que escolhe por onde e o que enviar a partir das diferenças entre filas. É parente, usado por exemplo na tese de Wu sobre redes sobrecarregadas [@wu2024], e não é o assunto desta aula.

# imagine
## O escorredor é um bom modelo, com uma falta
O escorredor acerta na simetria de Dijkstra: cada prato que Rute tira **é** a permissão para Caio lavar outro. Ninguém precisa contar em voz alta.

Ele esconde a distância. Caio vê o escorredor na mesma hora em que ele enche. Em um sistema, o aviso viaja, e enquanto viaja mais pratos saem da pia. Esses pratos no ar precisam de lugar para pousar. É essa folga, e não a média de pratos, que define o tamanho mínimo de um escorredor distante.

E esconde a visita. Se um convidado traz pratos sem olhar o escorredor, parar Caio não ajuda. Contrapressão só alcança quem escuta.

# preveja
## A intuição pede uma fila maior
Não encontramos medição de como as pessoas erram neste assunto. O erro que as contas desmentem com mais força é este: "perdemos pedidos porque a fila é pequena; aumente a fila".

::: teorema Nenhuma fila corrige um excesso constante
Se chegam em média $\lambda$ itens por segundo, saem no máximo $\mu$ e $\lambda>\mu$, então a fração perdida, com qualquer fila finita, é no mínimo $1-\mu/\lambda$ no longo prazo.
:::

::: demonstracao
O que é aceito ou sai, ou está na fila. Em um tempo $t$, saem no máximo $\mu t$, e na fila cabem no máximo $K$. O aceito é, portanto, no máximo $\mu t+K$. Chegaram cerca de $\lambda t$. A fração aceita não passa de $(\mu t+K)/(\lambda t)$, que tende a $\mu/\lambda$ quando $t$ cresce. O tamanho $K$ desaparece da conta.
:::

Na aula, com 120 contra 100, a perda mínima é um sexto. A fila de um milhão só adia o recibo.

O segundo palpite errado é sobre a volta. Uma parada de 10 minutos em um serviço que recebe 100 por segundo e aguenta 120 não leva 10 minutos para ser absorvida. Acumulam-se 60.000 itens, e a sobra é de 20 por segundo: **50 minutos**. Em geral, uma parada de duração $D$ leva $D\rho/(1-\rho)$ para sumir, com $\rho=\lambda/\mu$. A 95% de uso, dezenove vezes a duração da parada.

# rodar
## Uma fila longa pode zerar o trabalho útil
O programa curto mostra a espera crescer. Falta perguntar o que acontece quando quem pediu **desiste**. Aqui chegam 120 por segundo, o serviço atende 100, e cada pessoa espera no máximo 1 segundo. Quem desistiu continua na fila, porque o servidor não sabe.

```python rodar
from collections import deque


def uteis_por_segundo(limite, mais_novo_primeiro=False, paciencia=100):
    fila, uteis = deque(), 0
    for passo in range(6000):
        for _ in range(2 if passo % 5 == 0 else 1):
            if len(fila) < limite:
                fila.append(passo)
        chegou = fila.pop() if mais_novo_primeiro else fila.popleft()
        uteis += passo - chegou < paciencia
    return uteis / 60


for limite in (50, 80, 200, 10_000):
    print(f"limite {limite:>6}: {uteis_por_segundo(limite):5.1f} respostas a tempo por segundo")
print(f"sem limite, mais novo primeiro: {uteis_por_segundo(10_000, True):5.1f}")
```

Cada passo vale 10 ms. Com limite de 50 ou 80, os 100 atendimentos por segundo são todos úteis. Com limite de **200**, o resultado é quase o mesmo da fila sem limite: 10 em 100. O servidor trabalha o tempo todo, e nove em cada dez respostas chegam para quem já foi embora.

```svg alt="Quatro barras de respostas a tempo por segundo. Limites de 50 e de 80 dão 100. Limites de 200 e de 10 mil dão 10." legenda="Barras: respostas a tempo por segundo, de 100 possíveis. A linha tracejada separa as filas que cabem em 1 segundo de espera das que não cabem."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M20 200H380" stroke="#a9b7c6" stroke-width="2"/><rect x="34" y="50" width="62" height="150" fill="#34d399"/><rect x="118" y="50" width="62" height="150" fill="#34d399"/><rect x="220" y="185" width="62" height="15" fill="#fb8b8b"/><rect x="304" y="185" width="62" height="15" fill="#fb8b8b"/><path d="M200 24V200" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><g font-size="16" text-anchor="middle" font-weight="700"><text x="65" y="42" fill="#34d399">100</text><text x="149" y="42" fill="#34d399">100</text><text x="251" y="176" fill="#fb8b8b">10</text><text x="335" y="176" fill="#fb8b8b">10</text></g><g font-size="15" text-anchor="middle" fill="#e6edf3"><text x="65" y="221">50</text><text x="149" y="221">80</text><text x="251" y="221">200</text><text x="335" y="221">10.000</text></g><text x="200" y="243" font-size="15" fill="#a9b7c6" text-anchor="middle">lugares na fila</text><text x="292" y="60" font-size="15" fill="#facc15" text-anchor="middle">espera maior</text><text x="292" y="80" font-size="15" fill="#facc15" text-anchor="middle">que a paciência</text></svg>
```

Isso refina a regra da parte curta. O tamanho da fila é a vazão vezes a espera aceitável, e a espera aceitável tem de ser **menor que o prazo de quem pediu**. Com paciência de 2 segundos, 200 lugares servem. Com 1 segundo, 200 lugares são um desastre silencioso, porque o painel mostra 100 atendimentos por segundo e nenhum erro.

A última linha do programa mostra outra saída: atender o mais novo primeiro. Quem acabou de chegar ainda está esperando. O preço é cruel e claro: os mais antigos nunca são atendidos. Serve para uma tela, não para lançamentos.

## Quanto a variação cobra
Até aqui tudo chegava em ritmo certo. Com chegadas ao acaso, uma fila perde itens mesmo com capacidade sobrando. O modelo mais usado, chegadas de Poisson, um servidor de tempo exponencial e no máximo $K$ itens no sistema, dá a perda

$$ P_K = \frac{(1-\rho)\,\rho^K}{1-\rho^{K+1}} \quad (\rho\ne1), \qquad P_K=\frac{1}{K+1} \quad (\rho=1) $$

```python rodar
def fila_com_limite(uso, lugares):
    pesos = [uso**n for n in range(lugares + 1)]
    chance = [p / sum(pesos) for p in pesos]
    dentro = sum(n * c for n, c in enumerate(chance))
    perda = chance[-1]
    return perda, dentro / (uso * (1 - perda))


print("uso    lugares   perda   tempo no sistema (em atendimentos)")
for uso in (0.8, 0.95, 1.2):
    for lugares in (10, 50, 200):
        perda, tempo = fila_com_limite(uso, lugares)
        print(f"{uso:<7}{lugares:>7}{perda:>8.1%}{tempo:>10.1f}")
```

Compare os blocos. Com uso de 80%, passar de 10 para 50 lugares elimina uma perda de 2,3% e quase não custa tempo: a fila está fazendo o que sabe, absorver variação. Com uso de 120%, ir de 50 para 200 lugares não muda a perda, 16,7%, que é o limite do teorema, e quadruplica o tempo. **A mesma decisão é ótima em um caso e inútil no outro.** Antes de mexer no tamanho, descubra se o excesso é passageiro.

# linhas
## Quanto precisa caber no caminho
Na linha 4 do programa, quem produz sabe na hora quantos lugares há. Com distância, o crédito demora a voltar. Seja $W$ a janela, o número de itens que podem estar a caminho sem confirmação, e $R$ o tempo de ida e volta.

::: teorema Vazão com janela
Se quem envia só pode ter $W$ itens sem confirmação, cada confirmação volta no mínimo $R$ depois do envio e o consumidor processa no máximo $\mu$ por segundo, a vazão não passa de $\min(\mu,\ W/R)$.
:::

::: demonstracao
O limite $\mu$ é a capacidade do consumidor. Para o outro, aplique a lei de Little ao conjunto dos itens não confirmados: há no máximo $W$ deles, e cada um fica pelo menos $R$ nesse conjunto. A vazão é a média de itens dividida pelo tempo de permanência, no máximo $W/R$.
:::

A janela mínima para não desperdiçar capacidade é $\mu R$, o produto da vazão pelo atraso. Com a janela inicial do HTTP/2, 65.535 bytes, e 100 ms de ida e volta, cada fluxo fica preso a 655 mil bytes por segundo, cerca de 5,2 megabits, por mais rápida que seja a rede. A própria norma avisa que uma janela menor que esse produto limita a vazão [@rfc9113, seção 5.2.3].

Daí uma tensão que não some. Janela pequena desperdiça capacidade quando o caminho é longo. Janela grande é fila: tudo o que passa de $\mu R$ não aumenta a vazão e só espera.

## Crédito limita a fila; taxa limita só a entrada
Há dois modos de dizer "vá mais devagar": "tenha no máximo $W$ itens em aberto" ou "mande no máximo $r$ por segundo". Eles parecem equivalentes no dia em que são configurados.

::: teorema O que cada limite garante
Com crédito $W$, a fila no consumidor nunca passa de $W$, qualquer que seja a velocidade dele. Com taxa $r$, se o consumidor cai para $\mu'<r$, a fila cresce $r-\mu'$ por segundo enquanto a queda durar.
:::

::: demonstracao
No primeiro caso, todo item na fila está em aberto, porque só deixa de estar quando é consumido, e há no máximo $W$ em aberto. No segundo, a cada segundo entram $r$ e saem no máximo $\mu'$, e nada na regra olha a diferença.
:::

A taxa protege contra um cliente voraz e serve para cobrar e dividir. O crédito protege contra um consumidor doente. Um limite de 100 por segundo, calibrado com o banco de dados saudável, vira uma fila sem limite no dia em que ele faz 60. Muitas interfaces precisam dos dois.

Parks chega ao crédito por outro caminho, sem falar em redes. Para limitar cada canal de um programa, ele acrescenta um canal de volta com $b$ fichas. Quem produz gasta uma ficha por item; quem consome devolve uma. A soma de itens e fichas é constante, então o canal nunca passa de $b$, em qualquer ordem de execução [@parks1995, p. 45-46]. É o escorredor da aula, com prova. Ele compara também os dois motores possíveis: produzir assim que há dados, ou só quando alguém pede. **Nenhum** dos dois, sozinho, garante memória limitada em todos os programas em que ela é possível [@parks1995, p. 33-34 e 42-43]. "Nosso sistema é puxado pelo consumidor" não encerra a conversa.

## A história da regra que encolheu
Os roteadores viveram essa tensão em escala. A regra prática era dar a cada saída uma fila de um atraso inteiro, $R\times C$. Appenzeller, Keslassy e McKeown mostraram, com teoria, simulação e roteadores reais, que com $n$ fluxos longos misturados $R C/\sqrt{n}$ são suficientes. Com 10 mil fluxos, dá para cortar 99% da memória com perda desprezível de uso [@appenzeller2004, p. 1]. O motivo é estatístico: os fluxos não oscilam em compasso, e as variações se cancelam.

Spang, Arslan e McKeown voltaram à regra em 2021, porque o algoritmo para o qual ela foi feita deixou de ser o padrão. Para um fluxo só, as filas podem ser de 60% a 75% menores com os algoritmos mais novos. A raiz de $n$ vale em mais condições do que se sabia, e **falha** em outras, como fluxos injustos entre si [@spang2021, p. 1].

A lição para quem escreve serviços não é o número. É que a fila certa depende de quantos produtores existem, de quão independentes eles são e do algoritmo que usam para reagir. Um tamanho copiado de outro sistema traz essas três hipóteses escondidas.

## Medir a fila pelo tempo, e pelo mínimo
Uma fila cheia por um instante é saudável. Uma fila que nunca esvazia é um problema. Como distinguir? O CoDel, descrito na RFC 8289, responde com duas escolhas [@rfc8289].

**Medir o tempo de permanência, não o tamanho.** Duzentos itens são 2 segundos a 100 por segundo e 20 segundos a 10 por segundo. O tempo já traz a vazão embutida e continua certo quando ela muda.

**Olhar o mínimo, não a média.** Uma rajada que se desfaz a cada volta dá uma média alta e um mínimo perto de zero: algum item passou sem esperar, logo a fila esvaziou. Se o menor tempo de permanência em um intervalo de 100 ms fica acima de 5 ms, há uma fila **permanente**, e só então se começa a descartar. A norma é experimental e foi pensada para pacotes na internet; o anexo dela relata a adaptação feita no Google para servidores em centros de dados, com o intervalo ajustado ao atraso medido.

A ideia passa para qualquer fila de trabalho. O texto da Amazon sobre acúmulo em filas mede a idade das mensagens, e não só a quantidade [@awsqueue2019]. O Flink, para processamento contínuo, tem um ajuste que calcula quantos dados deixar em trânsito para que o tempo de consumi-los seja o configurado [@flinkbuf]. São três comunidades diferentes chegando à mesma unidade: segundos.

## O que o CoDel supõe, e quem o critica
O CoDel descarta com calma de propósito. O primeiro descarte espera o intervalo $I$ de 100 ms, e os seguintes vêm a cada $I/\sqrt{n}$, onde $n$ é a contagem [@rfc8289, seção 5]. Isso supõe que cada descarte é **ouvido**: o remetente diminui, e poucos avisos resolvem. Se ninguém ouve, a conta muda.

Para chegar a descartar $E$ por segundo, é preciso que $\sqrt{n}/I=E$, e o tempo até lá é cerca de $2I\sqrt{n}=2I^2E$. Com excesso de 20 por segundo, é menos de meio segundo. Com 1.000 por segundo de clientes que não diminuem, são **20 segundos**, e nesse tempo se acumulam uns 10.000 itens. A conta é nossa, com fluxo contínuo, e diz onde não usar a regra pura: na porta de um serviço cujos clientes repetem em vez de desacelerar. Ali, recuse tudo o que passou do prazo, de uma vez.

As críticas publicadas vêm de três lados.

- **Pedidos muito curtos.** Cho e coautores puseram o CoDel em um servidor de chamadas de 10 microssegundos. Com demanda acima da capacidade, a vazão útil caiu, porque processar e recusar já custava caro [@cho2020, p. 301].
- **Tarefas com várias chamadas.** Nos testes do WeChat, com uma chamada por tarefa o CoDel empatou com os rivais; com duas, ficou bem atrás, porque recusa sem saber de que tarefa se trata [@zhou2018, p. 11]. A aula [aula:descarte] trata disso.
- **Mudanças bruscas.** Kumari e coautores, em simulação e em uma rede de campus na Índia, compararam dois métodos com filas por fluxo, um deles baseado no CoDel. O outro se adaptou mais depressa às mudanças, e os dois foram estáveis em regime. Eles deixam em aberto se a meta de 5 ms e o ritmo de descarte servem ao TCP mais usado hoje [@kumari2025, p. 1 e 6].

Nenhuma delas defende voltar à fila longa sem gestão. Santos, em tese na UFPR sobre vídeo ao vivo, simulou vários métodos: a fila que só descarta quando enche teve o pior resultado em todos os vídeos e deixou de reproduzi-los quando havia 12 fontes de tráfego de fundo [@santos2022, p. 81]. A tese propõe métodos próprios, que saem na frente nos testes dela.

A pesquisa brasileira explorou a mesma pergunta pelo lado do controle. Lima, em tese na Unicamp, trata o TCP com gerência ativa de filas como um sistema com realimentação e projeta controladores ótimos para decidir quando marcar ou descartar pacotes [@lima2005].

## Quando ninguém sabe a capacidade
Clientes que não se conhecem precisam achar o ritmo por tentativa. A regra do TCP é somar aos poucos quando vai bem e **multiplicar** por uma fração quando vai mal. Jacobson justifica a queda multiplicativa porque, em congestionamento, as filas crescem de forma exponencial, e a freada tem de ser pelo menos tão rápida. Para a subida, ele diz com franqueza que apresenta a regra sem justificar [@jacobson1988, p. 9-10]. Chiu e Jain analisaram essa família de regras em um artigo de 1989 [@chiu1989], ao qual tivemos acesso só pela ficha. A prova abaixo é nossa e cobre o caso mais limpo.

::: teorema Somar e multiplicar aproxima; somar e subtrair não
Dois clientes com ritmos $x$ e $y$ recebem o mesmo sinal ao mesmo tempo. Sem congestionamento, cada um soma $a>0$. Com congestionamento, cada um multiplica por $d$, com $0<d<1$. Se há congestionamento sempre que $x+y>C$, a diferença entre eles tende a zero. Se a queda for subtrair uma constante, a diferença nunca muda, enquanto nenhum ritmo chega a zero.
:::

::: demonstracao
Somar $a$ aos dois não altera $x-y$. Multiplicar os dois por $d$ multiplica $x-y$ por $d$. Depois de $m$ quedas, a diferença é $d^m$ vezes a inicial. O número de quedas cresce sem limite, porque entre duas quedas a soma $x+y$ sobe $2a$ por passo e acaba passando de $C$. Como $d<1$, $d^m\to0$. No outro caso, as duas operações somam a mesma constante aos dois ritmos e preservam a diferença.
:::

```python rodar
def dois_clientes(queda, passos=400):
    x, y = 80.0, 10.0
    for _ in range(passos):
        x, y = queda(x, y) if x + y > 100 else (x + 1, y + 1)
    return f"{x:.0f} e {y:.0f}"


print("começo: 80 e 10")
print("queda pela metade:", dois_clientes(lambda x, y: (x / 2, y / 2)))
print("queda de 1 em 1:  ", dois_clientes(lambda x, y: (x - 1, y - 1)))
```

O experimento mostra a justiça e o preço dela. Os dois ficam iguais, e passam parte do tempo abaixo da capacidade: a soma vai de 100 a 50 e sobe de novo. Na vida real, os sinais não chegam juntos nem com o mesmo atraso, e quem está mais longe demora mais a subir. A prova não cobre isso.

Dá para cobrir um pedaço. Mantenha o sinal comum e deixe cada um subir no próprio passo.

::: teorema A divisão segue o passo de subida
Se um cliente soma $a$ e o outro soma $b$ por passo, e os dois multiplicam por $d<1$ no mesmo congestionamento, então a razão entre os ritmos tende a $a/b$.
:::

::: demonstracao
Considere $z=bx-ay$. Na subida, $z$ muda em $ba-ab=0$. Na queda, $z$ é multiplicado por $d$. Como as quedas não param de acontecer, $z\to0$, ou seja, $bx\approx ay$. Entre duas quedas os ritmos não chegam perto de zero, então a razão $x/y$ tende a $a/b$.
:::

O TCP clássico acrescenta um pacote à janela por ida e volta $R$. Em ritmo, que é janela dividida por $R$, isso dá um passo de $1/R^2$ por segundo. Dois clientes a 20 e a 100 ms do servidor dividiriam a capacidade na proporção de 25 para 1. O número vale sob a hipótese do sinal comum, que a rede real não cumpre; a direção do efeito é o que se leva para o projeto. **Justiça por tentativa é justiça entre quem está à mesma distância.**

O próprio Jacobson não prometia mais. Ele escreve que os algoritmos nas pontas impedem que a capacidade seja excedida, mas não garantem divisão justa, e que só no ponto onde os fluxos se encontram há informação para isso [@jacobson1988, p. 11]. O que ele mediu sem o controle dá a escala do problema: quatro conversas que deviam ter 6 mil bytes por segundo cada ficaram com 8, 5, 5 e 0,5, e o resto da capacidade sumiu em repetições [@jacobson1988, p. 13]. Para uma API pública, a tradução é: peça educação aos clientes com o 429 e **imponha** a divisão no servidor, com cota por cliente.

## Várias filas e um só braço
Quando um consumidor atende várias filas, a contrapressão deixa uma pergunta: qual atender agora? Tassiulas e Ephremides trataram o caso geral em 1992, em redes de rádio [@tassiulas1992]; lemos a ficha do artigo e as notas de aula de Neely, que apresentam o método e a análise [@neely2011]. A ideia cabe em um caso pequeno.

Há duas filas e um atendimento por instante. Cada fila só pode ser atendida quando o destino dela está disponível, metade do tempo, ao acaso. Chegam 0,36 itens por instante em cada uma.

```python rodar
import random


def sobra(regra, instantes=200_000):
    sorteio, filas = random.Random(5), [0, 0]
    for _ in range(instantes):
        livres = [sorteio.random() < 0.5, sorteio.random() < 0.5]
        podem = [i for i in (0, 1) if livres[i] and filas[i]]
        if podem:
            filas[regra(podem, filas)] -= 1
        for i in (0, 1):
            filas[i] += sorteio.random() < 0.36
    return filas


print("a primeira tem preferência:", sobra(lambda podem, filas: podem[0]))
print(
    "a mais cheia que pode andar:", sobra(lambda podem, filas: max(podem, key=lambda i: filas[i]))
)
```

Com preferência fixa, a segunda fila só é atendida em $0{,}5\times(1-0{,}36)=0{,}32$ dos instantes, menos que os 0,36 que chegam, e cresce para sempre. Atendendo a mais cheia entre as que podem andar, as duas ficam pequenas. Não entrou capacidade nova.

::: teorema A mais cheia primeiro aguenta tudo o que é possível aguentar
Em cada instante, um de $n$ destinos disponíveis pode ser atendido. Suponha que exista alguma regra, mesmo que conheça todas as taxas e não olhe as filas, que atenda cada fila $i$ com frequência de pelo menos $\lambda_i+\varepsilon$. Então atender a mais cheia entre as disponíveis mantém a soma média das filas em no máximo $n/\varepsilon$, sem conhecer taxa nenhuma.
:::

::: demonstracao
Seja $L=\tfrac12\sum Q_i^2$. Em um instante entram $A_i$ e saem até $S_i$, cada um 0 ou 1. De $(\max(q-s,0)+a)^2\le q^2+s^2+a^2+2q(a-s)$ sai que, em média, $L$ aumenta no máximo $n+\sum Q_i(\lambda_i-\mathrm{E}[S_i])$.

A regra da mais cheia torna $\sum Q_iS_i$ o maior possível em cada instante. Logo esse valor é pelo menos o da outra regra, em média $\sum Q_i(\lambda_i+\varepsilon)$. O aumento médio de $L$ é, então, no máximo $n-\varepsilon\sum Q_i$. Some por $T$ instantes a partir de filas vazias. Como $L$ nunca é negativo, a média de $\sum Q_i$ não passa de $n/\varepsilon$.
:::

Neely acompanha esse argumento até redes inteiras, onde o peso de cada ligação é a **diferença** entre a fila daqui e a de lá: não mande para quem está mais cheio que você [@neely2011, p. 3-5]. E aponta o preço: com pouca carga não há pressão, e um item sozinho pode vagar sem chegar [@neely2011, p. 4]. A garantia é de estabilidade, não de rapidez. Huang e coautores mostram que atender por último a chegar reduz muito o atraso de quase todos os itens, ao custo de uma pequena fração que fica para trás [@huanglifo2010]. É a mesma troca da simulação do começo desta aula.

Para um consumidor com uma fila por cliente, a regra é tentadora e tem um defeito de incentivo, que é observação nossa: quem enche mais a fila é mais atendido. Entre partes do mesmo sistema, use a mais cheia. Entre clientes, use rodízio ou cota.

## Filas limitadas em círculo podem travar
Pôr limite em toda fila parece sempre prudente. Em uma linha reta de etapas, é, e um exercício desta aula prova. Em um círculo, cria um defeito novo.

::: teorema A conversa que trava
Um cliente envia $n$ pedidos e só depois lê as respostas. O servidor lê um pedido, escreve uma resposta e repete. A fila de pedidos e a de respostas têm $b$ lugares cada. O cliente trava se, e somente se, $n>2b+1$.
:::

::: demonstracao
Enquanto o cliente envia, ninguém lê respostas. O servidor consegue escrever $b$ respostas, lê mais um pedido e fica parado com ele na mão. A fila de pedidos guarda mais $b$. Então, antes da primeira leitura, no máximo $b+1+b$ pedidos saem do cliente. Se $n>2b+1$, ele fica preso no envio seguinte, à espera de uma vaga que depende do servidor, que depende de o cliente ler. Ninguém anda. Se $n\le 2b+1$, todos os envios terminam, o cliente passa a ler, e cada leitura libera o servidor.
:::

```python rodar
import asyncio


async def conversa(lugares, ler_junto, total=10):
    pedidos, respostas = asyncio.Queue(lugares), asyncio.Queue(lugares)

    async def servidor():
        for _ in range(total):
            await respostas.put(await pedidos.get())

    async def enviar():
        for numero in range(total):
            await pedidos.put(numero)

    async def ler():
        return [await respostas.get() for _ in range(total)]

    async def cliente():
        if ler_junto:
            return (await asyncio.gather(enviar(), ler()))[1]
        await enviar()
        return await ler()

    tarefa = asyncio.create_task(servidor())
    try:
        return f"{len(await asyncio.wait_for(cliente(), 0.3))} respostas"
    except asyncio.TimeoutError:
        tarefa.cancel()
        return "travou"


async def principal():
    for lugares, junto in ((4, False), (5, False), (1, True)):
        modo = "lê enquanto envia" if junto else "envia tudo e depois lê"
        print(f"{lugares} lugares, {modo}: {await conversa(lugares, junto)}")


asyncio.run(principal())
```

Com 4 lugares cabem 9 pedidos, e o décimo trava. Com 5 cabem 11. O conserto por tamanho é frágil: um dia chegam 12 pedidos. O conserto de verdade é mudar a ordem, lendo enquanto envia, e funciona até com 1 lugar.

## Nem precisa de círculo
Um desvio que se reencontra trava do mesmo jeito. Este exemplo segue um de Parks [@parks1995, p. 48-49]. Uma etapa separa os números em múltiplos de $n$ e os demais. Outra junta os dois ramos em ordem crescente, e para isso precisa ver o próximo de **cada** ramo. Não há volta nenhuma no desenho.

```python rodar
from collections import deque


def trava(n, lugares, meta=200):
    multiplos, demais = deque(), deque()
    proximo, a, b, prontos = 0, None, None, 0
    while prontos < meta:
        andou = False
        ramo = multiplos if proximo % n == 0 else demais
        if len(ramo) < lugares:
            ramo.append(proximo)
            proximo, andou = proximo + 1, True
        if a is None and multiplos:
            a, andou = multiplos.popleft(), True
        if b is None and demais:
            b, andou = demais.popleft(), True
        if a is not None and b is not None:
            a, b = (None, b) if a < b else (a, None)
            prontos, andou = prontos + 1, True
        if not andou:
            return True
    return False


for n in (5, 10, 50):
    print(
        f"múltiplos de {n}: menor fila que não trava = {next(k for k in range(1, 100) if not trava(n, k))}"
    )
```

A junção espera o próximo múltiplo, que está atrás de números que não cabem no outro ramo. A fila mínima é $n-2$, e depende dos **dados**, não da velocidade. É a forma de um pedido que se divide em "itens comuns" e "itens com nota fiscal" e se junta no fim. Funciona por meses e para no dia em que chegam cem itens comuns seguidos.

Em redes de processos gerais, a pergunta fica muito mais difícil. Parks, em sua tese em Berkeley, trata programas formados por processos ligados por canais e chama de **impasse artificial** a parada causada pelo limite, que não existiria com espaço infinito. Saber de antemão se um programa qualquer desses roda para sempre com memória limitada é **indecidível**: nenhum algoritmo responde para todos em tempo finito. A saída dele é prática: começar com limites pequenos e, se houver um impasse artificial, aumentar o menor dos canais cheios e continuar [@parks1995, p. 32, 47 e 49].

# quebre
## O item lento que para todos os outros
A contrapressão tem um efeito colateral com nome próprio, **bloqueio na cabeça da fila**. Se itens de vários destinos dividem uma fila e um destino está lento, o item dele chega à frente e segura quem vem atrás, mesmo que o destino dos outros esteja livre.

::: teorema O destino lento manda em todos
Uma fila única entrega os itens em ordem, e uma fração $f$ deles vai para um destino que aceita no máximo $\mu_A$ por segundo. A vazão total da fila não passa de $\mu_A/f$.
:::

::: demonstracao
Em ordem, a cada $1/f$ itens entregues, em média, um é do destino lento. Se a vazão total fosse $X>\mu_A/f$, chegariam a ele $fX>\mu_A$ por segundo, mais do que aceita.
:::

Com 10% dos itens para um destino que faz 5 por segundo, a fila inteira faz no máximo **50 por segundo**, ainda que os outros 90% pudessem ir a milhares.

```svg alt="Acima, uma fila única em que um item vermelho para um destino lento está na frente e quatro itens verdes esperam atrás, embora o destino verde esteja livre. Abaixo, duas filas separadas: os verdes andam e só os vermelhos esperam." legenda="O item vermelho vai para o destino lento. Compare onde os verdes ficam parados."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="20" y="28" font-size="16" fill="#e6edf3" font-weight="700">uma fila para todos</text><rect x="20" y="42" width="216" height="46" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><g fill="#34d399"><rect x="28" y="50" width="34" height="30" rx="5"/><rect x="70" y="50" width="34" height="30" rx="5"/><rect x="112" y="50" width="34" height="30" rx="5"/><rect x="154" y="50" width="34" height="30" rx="5"/></g><rect x="196" y="50" width="34" height="30" rx="5" fill="#fb8b8b"/><path d="M206 58l14 14m0-14l-14 14" stroke="#14181d" stroke-width="3"/><path d="M238 58L286 48M238 72L286 92" stroke="#a9b7c6" stroke-width="2.5"/><rect x="288" y="32" width="98" height="30" rx="6" fill="none" stroke="#34d399" stroke-width="2"/><text x="337" y="53" font-size="15" fill="#34d399" text-anchor="middle">livre, à toa</text><rect x="288" y="76" width="98" height="30" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="337" y="97" font-size="15" fill="#fb8b8b" text-anchor="middle">lento</text><path d="M20 128H380" stroke="#32404f" stroke-width="2"/><text x="20" y="156" font-size="16" fill="#e6edf3" font-weight="700">uma fila por destino</text><rect x="20" y="168" width="216" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g fill="#34d399"><rect x="112" y="174" width="34" height="26" rx="5"/><rect x="154" y="174" width="34" height="26" rx="5"/><rect x="196" y="174" width="34" height="26" rx="5"/></g><path d="M238 187H280" stroke="#34d399" stroke-width="3"/><path d="M286 187l-10-6v12z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" repeatCount="indefinite" path="M238 187H282"/></circle><rect x="288" y="172" width="98" height="30" rx="6" fill="none" stroke="#34d399" stroke-width="2"/><text x="337" y="193" font-size="15" fill="#34d399" text-anchor="middle">trabalhando</text><rect x="20" y="216" width="216" height="38" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><g fill="#fb8b8b"><rect x="154" y="222" width="34" height="26" rx="5"/><rect x="196" y="222" width="34" height="26" rx="5"/></g><path d="M238 235H286" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 5"/><rect x="288" y="220" width="98" height="30" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="337" y="241" font-size="15" fill="#fb8b8b" text-anchor="middle">lento</text></svg>
```

Goyal e coautores descrevem o caso em redes de centros de dados. O sinal de pausa do Ethernet para a ligação inteira, inclusive o tráfego que iria para portas livres, e a pausa pode se propagar para trás e alargar o estrago. A proposta deles é aplicar a contrapressão por fluxo em cada salto. Em simulação, a latência de cauda dos fluxos curtos ficou de 2,3 a 60 vezes menor que a dos esquemas de ponta a ponta em uso [@goyal2022, p. 2 e 4 do PDF]. É resultado de simulação, dos autores, com um protótipo que mostra a viabilidade no equipamento.

A tradução para serviços é direta: **a contrapressão deve ter o mesmo grão que a falha.** Uma fila por destino, por parte ou por cliente. O texto da Amazon conta o mesmo problema com clientes que dividem uma fila: frear a entrada pelo tamanho dela pune inocentes [@awsqueue2019].

## O mesmo bloqueio, três versões do HTTP
A história do protocolo da web é uma perseguição a esse bloqueio, que muda de andar a cada correção.

**HTTP/1.1.** Uma conexão transfere uma resposta por vez. A lenta segura as outras [@sander2022].

**HTTP/2.** Vários fluxos dividem uma conexão, cada um com a sua janela. O bloqueio sai da aplicação e desce: o TCP entrega bytes em ordem e não sabe que há fluxos. Um pacote perdido para **todos**, mesmo os que não tinham nada nele [@sander2022].

**HTTP/3.** O QUIC conhece os fluxos, e a perda só bloqueia aqueles que tinham dados naquele pacote. A norma faz a ressalva: se um pacote leva dados de vários fluxos, todos esperam, e por isso convém misturar poucos [@rfc9000, seção 13].

O bloqueio não acabou. A janela da **conexão** continua comum: um fluxo que ninguém lê pode gastá-la e parar os demais. E apareceu um impasse novo. Os cabeçalhos comprimidos de um fluxo podem depender de instruções que viajam em outro. Se quem recebe segura o crédito à espera delas, e elas esperam crédito, ninguém anda. A norma dedica uma seção a evitar isso: não comece a escrever uma instrução sem crédito para ela inteira [@rfc9204, seção 2.1.3]. É o teorema da conversa, em produção.

E o ganho? Sander e colegas repetiram 35 sites em laboratório. Com perda ao acaso e pouca banda, enviar em paralelo reduziu o bloqueio e melhorou alguns sites, sobretudo os maiores. Com perdas em rajada, a vantagem sumiu, e com banda larga e pouca perda quase não havia diferença [@sander2022]. Remover um bloqueio só acelera quem estava parado nele.

## Todos os números iguais: o gargalo invisível
Em um sistema de processamento contínuo, a contrapressão funciona tão bem que esconde o culpado. Volte ao desafio curto: ler faz 200, validar 150 e gravar 100. Depois que as filas enchem, o painel mostra 100, 100 e 100. Quem tenta escalar pela vazão observada não vê diferença entre as etapas.

Kalavri e coautores propõem separar duas taxas. A **observada** divide os itens pelo tempo do relógio. A **verdadeira** divide pelo tempo **útil**, sem contar a espera por entrada ou por vaga na saída [@kalavri2018, p. 787]. No exemplo, ler trabalha metade do tempo: 100 itens em meio segundo útil dão 200. O gargalo é quem tem a taxa verdadeira igual à observada, ocupado o tempo todo. Com isso, o sistema deles achou a configuração certa em um passo, contra seis e mais de trinta minutos de um método guiado pela contrapressão [@kalavri2018, p. 783-784].

Uma avaliação independente, em 2024, concorda com a crítica e corta o entusiasmo. Siachamis e coautores observam que, quando a contrapressão aparece, o sistema já está doente. E acrescentam que o método de Kalavri ignora o acúmulo criado pela própria mudança de tamanho, o que eleva a latência. Em alguns cenários, um método genérico, sem nada de fluxo contínuo, foi melhor [@siachamis2024, p. 11 do PDF].

Há ainda um efeito sobre a recuperação de falhas. O Flink grava o estado com marcadores que viajam na mesma fila dos dados. Sob contrapressão forte, eles demoram a passar, e a cópia de segurança atrasa justamente quando mais se precisa dela. As saídas documentadas são reduzir os dados em trânsito ou deixar o marcador ultrapassá-los, gravando-os junto, o que custa mais escrita [@flinkcheck]. Fila longa, mais uma vez, aparece longe de onde foi criada.

## A pressão que se perde no meio
Um único elo sem limite faz o aviso sumir. Os lugares onde ele costuma se perder são discretos:

- uma função que cria uma tarefa por item, sem contar quantas estão abertas;
- uma biblioteca de registro de eventos com memória ilimitada;
- um intermediário que lê tudo do serviço rápido e guarda, enquanto o cliente lento baixa;
- o cliente que, ao receber 429, põe o pedido em uma lista na própria memória.

Em todos, a fila existe. Só não tem nome, limite nem gráfico. A pergunta de revisão é uma só: "se a saída parar agora, onde o trabalho se acumula, e o que acontece quando esse lugar enche?"

## O limite que uma equipe impõe à outra
Muitas pressões que se perdem no meio não foram esquecidas. Alguém recebeu um limite que não entendeu e deu um jeito. A cena é composta e fictícia, com números inventados.

Um estúdio de animação tem 96 máquinas que calculam os quadros do filme, 12 minutos por quadro, 480 quadros por hora. Eliseu cuida delas. Todo dia, às 18h, a equipe de luz, de Ulisses, envia 2.000 quadros de uma vez. São 4 horas e 10 minutos de fila. Quem chega depois espera tudo isso, e quem chega depois é quase sempre a equipe de composição, de Leocádia, que precisa de 40 quadros para fechar uma cena.

Em uma segunda-feira, Eliseu põe um limite: no máximo 100 quadros em aberto por equipe. Manda um aviso com o número e a data. É crédito, a técnica certa desta aula.

Na quinta, a memória das máquinas está ótima, e o clima, péssimo. A equipe de luz escreveu um programa que guarda 1.900 quadros em uma planilha e repõe os que saem. A fila continua existindo. **Agora ela mora onde Eliseu não vê, sem gráfico e sem dono.** E Leocádia ouviu que "a infraestrutura não deixa trabalhar".

### O que cada um sabia, e não disse
**Ulisses** tem entrega na sexta. Mandar tudo às 18h não é gula: a cena só fica pronta às 18h. Ele percebeu que o trabalho passou a terminar mais tarde e concluiu que foi castigado.

**Eliseu** recebeu durante semanas as queixas de Leocádia, e ela pediu que ele não contasse de quem vinham. Então ele escreveu "por motivos de capacidade", que não explica nada. Ulisses leu como desconfiança.

**Leocádia** não queria briga com a equipe que lhe entrega a matéria-prima. Só soube do limite pelo corredor.

E o número tinha um erro de verdade. Entre um quadro acabar e o próximo da planilha chegar, passam 3 minutos. O caminho de ida e volta leva 15, e não 12. Pelo teorema da janela, 100 quadros em aberto rendem 400 por hora, e não 480. À noite, com as máquinas livres, o envio de Ulisses leva 5 horas em vez de 4h10. **Ele tinha perdido 50 minutos por dia, e ninguém sabia dizer por quê.**

### O custo escondido de limitar alguém
Armin Falk e Michael Kosfeld fizeram um jogo com 804 estudantes. Uma pessoa podia exigir da outra um esforço mínimo, ou deixar por conta dela. A maioria dos que receberam a exigência se esforçou menos do que faria sem ela, e muitos a leram como sinal de desconfiança [@falk2006, p. 4, 5 e 10]. Isso parece dar razão a Ulisses.

Outra equipe repetiu o jogo quatro vezes, com 476 pessoas. O custo escondido apareceu de novo, mas em geral não foi grande o bastante para anular o ganho de controlar [@ziegelmeyer2012]. Lemos o resumo deste. São jogos entre desconhecidos, e um teto de máquinas não é um piso de esforço. A lição possível é modesta: o limite costuma valer a pena, **e cobra uma taxa em boa vontade que convém orçar.**

### Renegociar o número com quem vive nele
| Caminho | Ganha | Perde |
|---|---|---|
| Tirar o limite | Ulisses termina às 22h10 | Leocádia volta a esperar 4 horas por 40 quadros |
| Manter e proibir a planilha | a regra fica de pé | a próxima planilha será mais bem escondida |
| 120 em aberto, com um corredor de 10% para pedidos de até 50 quadros | as máquinas ficam cheias, e a composição passa | o envio grande perde até 48 quadros por hora quando o corredor é usado |

Eliseu chama os dois, com autorização de Leocádia para dizer de onde veio o pedido. Mostra a espera dela antes da regra. Ulisses, que nunca tinha visto aquele número, muda de tom e mostra os 50 minutos. O limite passa a 120, que é a vazão vezes o caminho de ida e volta, e entra o corredor. A planilha acaba, porque a fila das máquinas passa a aceitar a lista inteira e mostrar quantos quadros esperam, por equipe.

O preço: em uma noite cheia, o envio de Ulisses termina cerca de meia hora mais tarde do que terminaria sozinho. Ele aceita, com uma cláusula para a semana de entrega: o corredor pode ser suspenso, e quem suspende é Leocádia. Eliseu passa a ter uma reunião de 15 minutos por mês sobre o número. Ele preferia não ter.

::: exercicio Imponha um limite a uma equipe que não é sua
Você precisa limitar o que outra equipe envia ao seu sistema. Escreva o aviso, em até seis frases, de modo que ela não precise esconder a fila de você.
:::
::: solucao
Uma versão: "Ulisses, a partir da outra segunda, cada equipe terá até 120 quadros em aberto por vez. O motivo é que os 2.000 das 18h fazem a composição esperar quatro horas por 40 quadros. O número saiu desta conta: 480 por hora, com 15 minutos de ida e volta. Pode enviar a lista inteira de uma vez; ela fica na nossa fila, e você vê a posição. Calculo que o seu envio termine até meia hora mais tarde em noite cheia. Isso quebra alguma entrega? Se quebrar, quero mudar o número antes da segunda."

**Correção, de 0 a 5.** Diz quem é protegido pelo limite, com autorização dessa pessoa (1). Mostra de onde vem o número (1). Diz o que o outro vai perder (1). Dá um lugar visível para o que não couber (1). Abre uma data para contestar antes de valer (1).
:::

**Um degrau acima.** Uma principal desconfia do limite que ninguém contesta: ou ele é folgado, ou já existe uma planilha. Uma diretora repara no calendário. Foi ela quem marcou as entregas de luz e de composição para a mesma sexta, com as mesmas 96 máquinas, e deixou que duas equipes descobrissem isso uma pela outra. O limite de Eliseu é a decisão de prioridade que ela não tomou.

## Quando a contrapressão é a resposta errada
Quem escreve sobre o tema costuma tratá-la como virtude. Dois autores mostram o outro lado.

**Welsh**, na tese que propôs filas explícitas entre etapas, avisa que bloquear quem escreve até haver vaga pode ser indesejável: os pedidos se acumulam nas etapas anteriores, possivelmente por muito tempo, e gastam memória [@welsh2002, p. 147]. A contrapressão **move** a espera, não a elimina. Se há uma pessoa do outro lado, ela espera igual.

**A Amazon** relata que não a usa em todo lugar. No processamento de pedidos da loja, prefere aceitar mesmo com acúmulo, e atender os mais urgentes primeiro [@awsqueue2019]. Faz sentido econômico: um pedido recusado é uma venda perdida, e o cliente não precisa da resposta em um segundo.

| Se quem envia... | e o trabalho... | então |
|---|---|---|
| é seu e pode esperar | não perde valor com a espera | bloqueie ou use crédito |
| é de fora e obedece | perde valor depressa | recuse com prazo para voltar |
| não pode parar | não pode ser perdido | grave em disco, com alarme de idade |
| não pode parar | pode ser resumido | guarde o último valor ou uma amostra |
| é uma pessoa comprando | vale mais que a pressa | aceite, avise e priorize |

A quarta e a quinta linhas são o motivo de não existir uma regra única. A tabela é da aula.

## O teste que esconde a fila
Um gerador de carga que espera a resposta antes de mandar o próximo pedido recebe a contrapressão e **desacelera**. O gráfico mostra latência boa, porque o testador parou de pressionar na hora ruim. Karimov e coautores apontam esse defeito em comparações anteriores de sistemas de processamento contínuo: medir o tempo a partir da entrada no sistema não enxerga o efeito da contrapressão. Eles separam o gerador do sistema testado, medem a partir do instante em que o evento nasceu e definem a **vazão sustentável**, a maior que o sistema aguenta sem que o atraso cresça sem parar [@karimov2018, p. 2-3].

A regra vale para o seu teste de API. Defina o horário em que cada pedido **deveria** sair, e conte a latência a partir dele.

# agora
## Exercícios
::: exercicio Tamanho da fila de uma API
Um serviço faz 250 por segundo. O cliente desiste em 800 ms, e o atendimento mais a rede tomam 200 ms. Qual o maior limite de fila que ainda evita trabalho inútil? O que muda se a vazão cair para 50 por segundo por causa do banco de dados?
:::
::: solucao
Sobram 600 ms de fila: $250\times0{,}6=150$ lugares, como teto; use menos, para ter folga. Com 50 por segundo, os mesmos 150 lugares são 3 segundos de espera, e quase tudo o que se atende já foi abandonado. Por isso o limite em **tempo** é mais robusto: recuse ou descarte o que passou de 600 ms na fila, qualquer que seja a vazão.
:::

::: exercicio Rajada ou excesso
Chegam 300 por segundo durante 4 segundos e depois 60 por segundo. O serviço faz 100. Que fila absorve a rajada sem perda? Quanto tempo ela leva para esvaziar? Qual a espera do último a entrar na rajada?
:::
::: solucao
Acumulam-se $(300-100)\times4=800$ itens. Esvazia a $100-60=40$ por segundo: 20 segundos. O último da rajada espera $800/100=8$ segundos. A fila de 800 evita a perda e só é uma boa ideia se 8 segundos forem aceitáveis. Se não forem, perder parte da rajada é a resposta honesta.
:::

::: exercicio A janela em outro continente
Uma importação envia blocos de 1 MB e espera a confirmação de cada um antes do próximo. A ida e volta é de 180 ms, e o banco aceita 50 MB por segundo. Qual a vazão? Quantos blocos sem confirmação usam toda a capacidade?
:::
::: solucao
Com janela 1, no máximo $1/0{,}18=5{,}6$ MB por segundo, 11% da capacidade. A janela precisa de $50\times0{,}18=9$ blocos. Com 9 ou 10 a vazão chega ao limite do banco. Com 100, a vazão é a mesma, e uns 91 MB ficam parados na fila do banco.
:::

::: exercicio Perda com uso de 100%
No modelo com um servidor e no máximo $K$ itens, com $\rho=1$, quantos lugares dão perda de 1%? Qual o tempo médio no sistema, em atendimentos? O que isso diz sobre planejar para 100% de uso?
:::
::: solucao
$P_K=1/(K+1)=0{,}01$ dá $K=99$. Todos os estados têm a mesma chance, então a média no sistema é $K/2=49{,}5$. A vazão aceita é $K/(K+1)=0{,}99$ da capacidade. Por Little, o tempo é $49{,}5/0{,}99=50$ atendimentos. Planejar para 100% de uso custa cinquenta vezes o tempo de um atendimento para perder 1%. Com 80% de uso, 10 lugares já dão perda de 2,3% e tempo de 3,8.
:::

::: exercicio Nível de qualificação: uma cadeia inteira
Uma cadeia de $m$ etapas em linha, com filas de limite $b_1,\dots,b_{m-1}$ entre elas. Cada etapa só começa um item se houver vaga na fila seguinte, e a última sempre pode entregar. (a) Prove que ela nunca trava, para qualquer $b_i\ge1$. (b) Dê um limite para o total de itens dentro do sistema. (c) Mostre onde a prova falha se a última etapa puder devolver itens à primeira.
:::
::: solucao
(a) Suponha todas as etapas paradas com trabalho por fazer, e considere a última etapa que tem um item esperando na fila de entrada dela. Se é a etapa $m$, ela pode entregar, então não está parada. Se é a etapa $i<m$, todas as filas depois dela estão vazias, pela escolha de $i$. Logo há vaga na fila seguinte, porque $b_i\ge1$, e ela pode começar. Nos dois casos há contradição. Se nenhuma fila tem itens, só falta a primeira ler a entrada, e há vaga.

(b) Dentro há no máximo $\sum b_i$ itens nas filas e um em cada etapa: $\sum_{i=1}^{m-1} b_i+m$. O limite não depende da entrada, e é ele que garante memória fixa.

(c) A prova usa "a última sempre pode entregar". Com devolução, a entrega da última depende de vaga na primeira fila, que pode estar cheia justamente porque a última não anda. Não existe mais uma "última" com saída livre, e o argumento perde o ponto de partida. Saídas usuais: uma fila à parte para o retorno, com capacidade reservada, ou limitar o número de voltas de cada item.
:::

::: exercicio Achar o gargalo com o painel cheio de contrapressão
Uma linha tem quatro etapas, cada uma com uma instância. Todas mostram 60 itens por segundo. O tempo útil de cada uma, em um minuto, foi: ler 12 s, validar 45 s, enriquecer 60 s, gravar 20 s. Qual é o gargalo? Quantas instâncias cada etapa precisa para 240 por segundo?
:::
::: solucao
Cada etapa tratou 3.600 itens no minuto. As taxas verdadeiras são: ler $3.600/12=300$, validar $3.600/45=80$, enriquecer $3.600/60=60$ e gravar $3.600/20=180$ por segundo. O gargalo é **enriquecer**, a única etapa sem folga.

Para 240 por segundo: ler 1, validar $240/80=3$, enriquecer $240/60=4$ e gravar $240/180$, que sobe para 2. Se você aumentasse só enriquecer, a linha pararia em 80, e validar pareceria o novo culpado. A conta supõe que duas instâncias fazem o dobro, o que um banco de dados comum desmente.
:::

::: exercicio Nível de qualificação: três clientes e dois degraus
Três clientes somam 1, 2 e 5 por passo e dividem por 2 quando a soma passa de 160. (a) Para que divisão eles tendem? (b) Um quarto cliente chega e nunca diminui: fica fixo em 40. O que acontece com os três? (c) O que isso diz sobre confiar só no cliente?
:::
::: solucao
(a) Pelo teorema da divisão, aplicado a cada par, na proporção 1, 2 e 5. No pico, a soma é 160, e os ritmos são 20, 40 e 100.

(b) A soma dos três agora só pode ir até 120. A proporção não muda, porque o argumento de $z=bx-ay$ não depende do valor em que o sinal aparece. No pico ficam com 15, 30 e 75. O quarto manteve 40 inteiros, e a perda foi dividida entre os que obedecem.

(c) Quem não diminui é recompensado. O controle nas pontas supõe boa-fé. Por isso o ponto de encontro precisa medir por cliente e limitar quem não reage.
:::

## Um roteiro de pesquisa pequeno
**Pergunta.** Em um serviço HTTP comum, onde a contrapressão se perde?

**Método.** Monte três serviços em linha na sua máquina e deixe o último dez vezes mais lento por dois minutos. Meça a memória, as conexões abertas e a idade do item mais velho em cada um. Repita com o cliente que baixa devagar, em vez do último serviço lento.

**Medidas.** Quem cresce primeiro, quanto tempo o freio leva para chegar ao começo da linha e quanto tempo tudo leva para voltar ao normal. Compare a volta com $D\rho/(1-\rho)$.

**Ameaças.** O sistema operacional tem filas próprias nos soquetes, invisíveis para o programa; registre o tamanho delas. Um gerador que espera respostas esconde o efeito; use horários fixos de envio.

**Extensão.** Refaça com a fila entre serviços trocada por filas assíncronas dentro do serviço. Brilhante fez isso em dissertação na UFPB, com um gerador de vídeos em Libras. Com falhas injetadas em qualquer componente, a versão original errou de 58% a 71% dos pedidos, e a de filas com 8 trabalhadores, 4,9% no pior cenário [@brilhante2018, p. 89]. Quando a falha caía no único componente sem cópia, a vantagem encolhia muito: 32% a 55% de erros [@brilhante2018, p. 90]. A fila guarda o trabalho enquanto alguém volta; não substitui quem não tem substituto. O texto não menciona limite para essas filas, e medir o que muda com ele é a sua contribuição.

# lembrar
## O que está em debate
::: debate O freio deve agir em cada salto ou só nas pontas?
**Nas pontas.** A tradição da internet deixa a rede guardar pouco e põe a inteligência em quem envia. O TCP de Jacobson precisa só do sinal que toda rede já dá, a perda [@jacobson1988, p. 9].

**Em cada salto.** Goyal e coautores afirmam que o controle de ponta a ponta chegou ao limite prático nos centros de dados, porque a rede ficou rápida demais: quando o aviso chega, o estrago está feito [@goyal2022, p. 2 do PDF].

**O que decide** é a razão entre a duração do trabalho e o atraso do aviso. Se um envio inteiro termina antes de o aviso voltar, só o salto vizinho pode reagir. Em serviços com pedidos longos, as pontas funcionam. A síntese é da aula.
:::

## Problemas em aberto
::: aberto Que fila dar aos algoritmos novos
**Pergunta.** Spang e coautores mostram situações em que a regra da raiz de $n$ não vale, e lembram que pouco se escreveu sobre como as regras mudam com os algoritmos em uso hoje [@spang2021, p. 1]. O que acontece quando algoritmos diferentes dividem a mesma fila?

**Como investigar.** Emule uma ligação com fluxos misturados, varie a proporção entre eles e o tamanho da fila, e meça uso, atraso e divisão entre os fluxos.

**Ameaça.** O emulador tem as próprias filas. **O que mudaria a conclusão:** se a mistura real for dominada por um só algoritmo, a regra dele é suficiente.
:::

::: aberto Escalar antes de a pressão aparecer
**Pergunta.** Siachamis e coautores concluem que os métodos de escala avaliados não contam o acúmulo gerado pela própria mudança e lidam mal com cargas muito variáveis [@siachamis2024]. Dá para decidir pela idade do item mais velho e pela volta prevista, $D\rho/(1-\rho)$, em vez de esperar a contrapressão?

**Como investigar.** Uma linha de três etapas simulada, com o custo de reiniciar incluído. Compare três sinais: contrapressão, taxa verdadeira e taxa verdadeira com acúmulo. Meça a idade máxima e as instâncias usadas.

**Ameaça.** O tempo de reinício real varia muito com o estado guardado. **O que mudaria a conclusão:** se ele dominar tudo, reiniciar menos vale mais que decidir melhor.
:::

::: aberto Justiça com filas que têm limite
**Pergunta.** Wu mostra que políticas que equilibram a sobrecarga com filas ilimitadas podem falhar quando elas têm limite, e propõe uma combinação que alcança o melhor equilíbrio no modelo dele [@wu2024]. O resultado se mantém em cadeias de serviços, onde um item gera vários outros?

**Como investigar.** Comece com três serviços e dois clientes em simulação, com um pedido que se abre em leque. Meça a menor vazão entre os clientes.

**Ameaça.** O modelo do estudo trata o tráfego como um fluido, sem itens indivisíveis, e pedidos grandes podem quebrar a conclusão.
:::

## Para levar
1. Dê a toda fila um limite, um dono e um gráfico da **idade** do item mais velho.
2. Escolha o limite em tempo, menor que a paciência de quem pediu.
3. Antes de aumentar uma fila, pergunte se o excesso é passageiro. Se não for, o tamanho não muda a perda.
4. Separe filas por destino ou cliente, no mesmo grão em que a lentidão aparece.
5. Procure círculos e desvios que se reencontram entre filas limitadas, e quebre a dependência, não o limite.
6. Calcule a volta antes da próxima parada: $D\rho/(1-\rho)$.
