# ideia
## Dividir são duas decisões, e só uma delas pode mudar com frequência
A parte curta falou em uma regra. Olhando de perto, são duas funções em sequência. A primeira leva a chave a um pedaço. A segunda leva o pedaço a uma máquina.

::: definicao Particionamento horizontal
Seja $K$ o conjunto das chaves, $P$ o conjunto dos pedaços e $M_v$ o conjunto das máquinas na versão $v$ do sistema. Um particionamento é um par de funções:

$$ p : K \to P \qquad\qquad d_v : P \to M_v $$

A dona da chave $k$ na versão $v$ é $d_v(p(k))$. O índice $v$ aparece só na segunda função: $p$ fica fixa, e crescer é trocar $d_v$ por $d_{v+1}$.
:::

A regra do resto, `ponto(conta) % maquinas`, funde as duas funções em uma. O número de máquinas entra na conta que define o pedaço, então mudar a frota muda a própria definição de pedaço. É essa fusão que custa caro, e não o operador `%`: a decisão da aula também usa resto, só que por 256, um número que nunca muda.

A equipe do Dynamo, da Amazon, chegou à mesma conclusão pela operação. Na primeira versão, cada máquina recebia posições sorteadas em um círculo, e essas posições definiam ao mesmo tempo onde os pedaços começavam e de quem eles eram. Os autores apontam o acoplamento entre dividir e colocar como o problema de fundo: não dava para acrescentar máquinas sem mexer na divisão. Uma entrada de máquina em época de compras chegou a levar quase um dia, porque a antiga dona precisava varrer o disco para separar o que ia embora [@decandia2007, seção 6.2]. A versão final corta o espaço em pedaços iguais e fixos e distribui os pedaços. Um pedaço vira um arquivo que se transfere inteiro.

O mesmo objeto aparece com nomes diferentes, e reconhecê-lo ajuda a ler qualquer manual:

| Sistema | Nome do pedaço | Como se define | Quem guarda a segunda função |
|---|---|---|---|
| Bigtable | *tablet* | faixa contígua de chaves, em ordem alfabética | tabela de metadados em três níveis [@chang2006, seção 5.1] |
| Spanner | *directory* | chaves vizinhas com o mesmo prefixo | grupos de consenso; é a unidade que se move [@corbett2012, seção 2.2] |
| Redis Cluster | *hash slot* | CRC16 da chave, resto por 16.384 | cada servidor, espalhado por fofoca entre eles [@redis2026] |
| DynamoDB | partição | faixa do hash da chave de partição | serviço de metadados, consultado pelos roteadores [@elhemali2022, seção 3] |
| Slicer (Google) | *slice* | faixa de um hash de 63 bits | serviço central, com cópia nos clientes [@adya2016, seção 2] |

## Três cortes clássicos, e a pergunta que cada um responde bem
DeWitt e Gray organizaram o assunto em 1992, ao explicar por que bancos paralelos sobre máquinas independentes tinham dado certo. Eles separam três cortes: rodízio, hash e faixa [@dewitt1992, seção 2.3]. Cada um favorece um tipo de pergunta.

| Corte | Pergunta que fica barata | Pergunta que fica cara | Risco típico |
|---|---|---|---|
| Rodízio | ler tudo em paralelo | achar um item pelo valor | nenhuma localidade |
| Hash | achar um item pela chave exata | intervalo ("de março a maio") | vizinhos espalhados |
| Faixa | intervalo e varredura ordenada | nenhuma em especial | desequilíbrio quando os valores se concentram |

O texto deles traz um vocabulário que esta aula usa até o fim. Três ameaças impedem que o dobro de máquinas dê o dobro de resultado: o custo de começar, a interferência e o **desequilíbrio** (*skew*). Neste último, o trabalho termina quando termina a parte mais lenta, e por isso a variação entre as partes importa mais que a média delas [@dewitt1992, seção 2].

::: definicao Desequilíbrio
Com carga $L_m$ na máquina $m$ e $N$ máquinas, o desequilíbrio é a razão entre a mais cheia e a média:

$$ \beta = \frac{\max_m L_m}{\frac{1}{N}\sum_m L_m} $$

Se cada máquina aguenta $C$ pedidos por segundo, a frota inteira aguenta $NC/\beta$. Um $\beta$ de 2 joga metade do dinheiro fora.
:::

Quase vinte anos depois, Curino e colegas mudaram a pergunta. Em sistemas de transações curtas, espalhar bem não resolve se cada transação toca duas máquinas. O Schism representa cada linha do banco como um ponto, liga dois pontos quando uma transação usa os dois, e procura o corte que atravessa menos ligações e mantém os lados equilibrados [@curino2010, seção 4]. Para DeWitt e Gray, bom é o corte que equilibra. Para Curino, é o que separa menos do que anda junto. Os dois têm razão em cargas diferentes: a consulta analítica quer muitas máquinas trabalhando na mesma pergunta, e o pagamento quer uma só.

A dissertação de Ivens Porto, na Universidade Federal de Uberlândia, olha pelo lado da arquitetura. Ela descreve a divisão como um padrão, com forças, estrutura e consequências, e distingue a divisão **horizontal**, em que cada parte tem as mesmas tabelas com linhas diferentes, da **vertical**, em que cada parte cuida de uma função do sistema [@porto2009, p. 61-63]. A recomendação dele é tentar primeiro a vertical, mais direta de conceber, e dividir horizontalmente o que se mostrar gargalo [@porto2009, p. 69]. É uma recomendação de projeto, apoiada em um estudo de laboratório, e não uma medição de campo.

## O que "consistente" quer dizer em hash consistente
A palavra engana. Hash consistente não tem relação com a consistência de dados das aulas de réplica e de CAP. Karger e colegas, em 1997, estavam pensando em caches da web: cada navegador conhecia um conjunto um pouco diferente de servidores, e com o resto da divisão cada um procuraria a mesma página em um lugar. A função é consistente no sentido de que **visões diferentes da frota quase sempre concordam** [@karger1997, seção 4].

O artigo define quatro propriedades. Em palavras:

- **Equilíbrio**: em uma visão fixa, cada máquina recebe uma fração parecida das chaves.
- **Monotonicidade**: quando entra uma máquina, uma chave pode ir de uma antiga para a nova, e nunca de uma antiga para outra antiga.
- **Dispersão** (*spread*): entre muitas visões diferentes, uma mesma chave é atribuída a poucas máquinas.
- **Carga** (*load*): entre muitas visões, uma mesma máquina recebe poucas chaves distintas.

Lamping e Veach, do Google, fizeram em 2014 uma observação que economiza muita confusão. As duas últimas só importam quando os clientes discordam sobre a frota. Em um banco de dados, a frota é uma informação controlada e a morte de um servidor não apaga o pedaço dele, que continua existindo nas réplicas. Restam duas exigências: equilíbrio e monotonicidade [@lamping2014, p. 3]. A decisão desta aula, 256 fatias e uma tabela, satisfaz as duas sem círculo nenhum.

O próprio artigo de 1997 prova que a ideia é maior do que o círculo. Toda função monótona equivale a dar a cada chave uma lista de preferência com todas as máquinas e escolher a primeira que estiver disponível, e toda lista assim gera uma função monótona [@karger1997, teorema 4.3]. O círculo é uma maneira econômica de guardar essas listas.

## Vizinhos com que a divisão é confundida
**Réplica** copia o mesmo dado para sobreviver a falhas e servir leituras. A divisão põe dados diferentes em lugares diferentes para caber mais escrita. Sistemas grandes fazem as duas: dividem, e replicam cada pedaço. A aula de réplica e a de quórum cuidam da segunda parte.

**Partição de tabela** dentro de um servidor separa, por exemplo, um arquivo por mês. Ajuda a apagar o passado e a ler menos, e não acrescenta nenhuma máquina. O manual do Citus, que divide bancos PostgreSQL, trata os dois como peças que se combinam: a divisão entre máquinas pela entidade e a partição local pelo tempo [@citus2026].

**Partição de rede**, a letra P de CAP, é uma falha de comunicação. Só o nome coincide.

# imagine
## O que o armário mostra e o que ele esconde
A cena acerta no principal: a regra antiga funcionava, e o custo só apareceu no dia em que a frota mudou. Acerta também na escala da mudança, um punhado de cada armário.

Ela engana em três pontos. A secretaria fecha a sala para arrumar as pastas; um banco move os dados com gente gravando neles, e é aí que mora a dificuldade, tratada mais abaixo. Pastas têm pesos parecidos; contas não, e uma única conta pode pesar mais que um armário inteiro. E quem procura uma pasta vê o armário novo na sala. Um programa que guardou a lista antiga na memória continua abrindo o armário errado até alguém avisar.

# preveja
## Quando a regra do resto move quase tudo, e quando move o mínimo
A previsão errada mais comum é 200, porque parece justo que só mude a parte da máquina nova. A conta exata cabe em poucas linhas.

::: teorema Custo de mudança da regra do resto
Se o ponto da chave é uniforme e a frota passa de $N$ para $M$ máquinas, a fração de chaves que muda de lugar pela regra do resto é

$$ 1 - \frac{\min(N, M)}{\mathrm{mmc}(N, M)} $$
:::

::: demonstracao
Seja $L = \mathrm{mmc}(N, M)$. O par de restos $(x \bmod N,\; x \bmod M)$ se repete a cada $L$ números, então olhamos $x$ de $0$ a $L - 1$, todos igualmente prováveis. A chave fica quando os dois restos são o mesmo valor $s$. Esse $s$ é menor que $N$ e menor que $M$. Se $x$ deixa resto $s$ por $N$ e por $M$, então $x - s$ é múltiplo dos dois, logo múltiplo de $L$; como $x$ está entre $0$ e $L-1$, só resta $x = s$. Existe portanto exatamente um $x$ para cada $s$ de $0$ a $\min(N, M) - 1$. Ficam $\min(N, M)$ casos em $L$, e os outros mudam.
:::

De 4 para 5, o mmc é 20 e ficam 4 em 20: mudam 80%, contra os 791 em 1.000 que o programa mediu. A tabela mostra o que a fórmula diz em outros crescimentos:

| De | Para | Resto move | Mínimo possível |
|---|---|---|---|
| 4 | 5 | 80% | 20% |
| 4 | 6 | 66,7% | 33,3% |
| 10 | 12 | 83,3% | 16,7% |
| 100 | 101 | 99% | 1% |
| 4 | 8 | 50% | 50% |

A última linha surpreende quem decorou que "resto é ruim". Quando a frota **dobra**, ou cresce por um múltiplo inteiro, a regra do resto move exatamente o mínimo: cada máquina antiga se parte em duas e metade dela vai embora. Por isso tantas equipes dividem "de 4 para 8" e não "de 4 para 5". O preço dessa saída é comprar capacidade em degraus que dobram.

Silva, em dissertação na UFMG, mediu a diferença em simulação, com 15.000 chaves e redes de 10 a 100 nós. As funções tradicionais distribuíram as chaves de modo mais uniforme que o hash consistente com um ponto por nó. Na chegada de um nó, porém, a regra do resto moveu perto do total, e o hash consistente, muito menos [@silva2006, p. 22-24]. Os dois resultados juntos são a troca em miniatura: uniformidade parada contra estabilidade na mudança.

## O erro que especialistas cometeram: chave espalhada não é carga espalhada
Uma segunda previsão falha com mais frequência em produção: "se o hash espalha as chaves, a carga também se espalha". Ela confunde quantidade de chaves com quantidade de pedidos.

O caso mais bem documentado é o do DynamoDB. A versão inicial dividia a vazão contratada em partes iguais entre as partições. Uma tabela com 6.000 unidades de escrita e 8 partições dava 750 a cada uma. O artigo de 2022 conta que a regra se apoiava em duas suposições, a de acesso uniforme às chaves e a de que partir um pedaço por tamanho também parte o uso ao meio, e que as cargas reais contrariavam as duas [@elhemali2022, seção 4]. Clientes eram recusados com a tabela longe do limite total. Muitos reagiram comprando mais do que precisavam. Pior: uma partição quente que era dividida por ter crescido ficava com menos vazão disponível para o mesmo ponto quente.

O Dynamo original já registrava a suposição por escrito: o projeto contava com um número suficiente de chaves populares para que o acaso as espalhasse. A medição em produção mostrou o limite disso. Com 15% de tolerância em torno da média, cerca de 10% das máquinas ficavam fora do equilíbrio nos horários cheios, e cerca de 20% nos vazios, quando menos chaves populares estavam ativas [@decandia2007, seção 6.2].

## Quanto 216 poderia variar
O círculo da aula moveu 216 contas, e não 200. Vale prever se isso é azar ou defeito. Duas fontes de acaso se somam: o tamanho do pedaço que coube à máquina nova e o sorteio das contas dentro dele. A próxima parte deriva a primeira. Com 5 máquinas e 100 pontos cada, a fatia da nova tem média 0,2 e desvio de 0,0179, ou seja, 17,9 contas em mil. O sorteio de mil contas acrescenta $\sqrt{1000 \times \text{0,2} \times \text{0,8}} \approx \text{12,6}$. Somadas em quadrado, dão um desvio de cerca de 22 contas. O 216 está a menos de um desvio da média: é um resultado comum. Com outra função de resumo, 180 ou 235 também seriam.

# rodar
## Nenhuma regra move menos do que a parte da máquina nova
Antes de comparar regras, convém saber qual é o piso.

::: teorema Piso da mudança
Se os dados estão divididos por igual em $N$ máquinas e devem terminar divididos por igual em $M > N$, ao menos a fração $(M - N)/M$ dos dados precisa mudar de lugar.
:::

::: demonstracao
No fim, as $M - N$ máquinas novas guardam juntas $(M - N)/M$ dos dados. No começo não guardavam nada. Tudo o que está nelas veio de outro lugar.
:::

O argumento é curto e tem consequência grande: quem promete crescer "sem mover dados" abriu mão do equilíbrio, ou separou o armazenamento do processamento. A segunda saída existe. O Albatross, de Das e colegas, supõe os dados em um armazenamento compartilhado e move entre servidores só o cache e o estado das transações ativas, com janela de indisponibilidade que, no melhor caso dos testes dos autores, ficou em 300 milissegundos [@das2011, p. 494]. O piso do teorema vale para sistemas em que cada máquina é dona do próprio disco.

## Por que o círculo precisa de tantos pontos
O comentário da linha 8 diz que com um ponto só os pedaços ficariam desiguais. Dá para calcular quanto.

::: teorema Desigualdade no círculo
Com $N$ máquinas e $V$ pontos sorteados para cada uma, a fração do círculo que cabe a uma máquina tem média $1/N$ e coeficiente de variação (desvio dividido pela média)

$$ c = \sqrt{\frac{N - 1}{NV + 1}} \approx \frac{1}{\sqrt{V}} $$
:::

::: demonstracao
São $n = NV$ pontos uniformes em um círculo de comprimento 1. Eles o cortam em $n$ arcos $S_1, \dots, S_n$ que somam 1. É um resultado clássico que esses arcos seguem a distribuição de Dirichlet com todos os parâmetros iguais a 1, da qual saem

$$ E[S_i^2] = \frac{2}{n(n+1)} \qquad E[S_i S_j] = \frac{1}{n(n+1)} \quad (i \neq j) $$

A máquina fica com a soma $T$ de $V$ arcos, de média $V/n = 1/N$. Então $E[T^2]$ tem $V$ termos do primeiro tipo e $V(V-1)$ do segundo:

$$ \mathrm{Var}(T) = \frac{2V + V(V-1)}{n(n+1)} - \frac{V^2}{n^2} = \frac{V(n - V)}{n^2(n+1)} $$

Dividindo pela média ao quadrado, $V^2/n^2$, sobra $\frac{n - V}{V(n+1)}$. Com $n = NV$, isso é $\frac{N-1}{NV+1}$. A raiz dá $c$.
:::

A fórmula confere com um número publicado. Lamping e Veach relatam que os experimentos de Karger usaram mil pontos por máquina e chegaram a um desvio de 3,2% [@lamping2014, p. 2]; $1/\sqrt{1000}$ é 3,16%. O programa abaixo confere a conta em sorteios repetidos, com 4 máquinas:

```python rodar
from bisect import bisect
from hashlib import sha256
from math import sqrt


def ponto(texto):
    return int.from_bytes(sha256(texto.encode()).digest()[:8]) / 2**64


def fatias_do_circulo(maquinas, pontos, rodada):
    roda = sorted((ponto(f"{rodada}/{m}-{v}"), m) for m in range(maquinas) for v in range(pontos))
    parte, anterior = [0.0] * maquinas, roda[-1][0] - 1
    for lugar, m in roda:
        parte[m] += lugar - anterior
        anterior = lugar
    return parte


def medir():
    print("pontos  previsto  medido  pior máquina")
    for pontos in (1, 10, 100, 1000):
        partes = []
        for rodada in range(200 if pontos < 1000 else 20):
            partes.append(fatias_do_circulo(4, pontos, rodada))
        desvio = sqrt(sum((p * 4 - 1) ** 2 for r in partes for p in r) / (4 * len(partes)))
        pior = sum(max(r) * 4 for r in partes) / len(partes)
        print(f"{pontos:>6}  {sqrt(3 / (4 * pontos + 1)):>8.3f}  {desvio:>6.3f}  {pior:>6.2f}")


medir()
```

```svg alt="Barras com a carga da máquina mais cheia em relação à média: 2,08 com 1 ponto, 1,35 com 10, 1,10 com 100 e 1,03 com 1.000" legenda="A máquina mais cheia, em relação à média, em 4 máquinas. Cada barra multiplica os pontos por dez; o ganho encolhe a cada passo, porque o erro cai só com a raiz."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M60 200H385" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><path d="M60 120H385" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="384" y="112" font-size="15" fill="#34d399" text-anchor="end">média = 1</text><rect x="70" y="33.6" width="50" height="166.4" rx="4" fill="#fb8b8b"/><text x="95" y="27.6" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2,08</text><text x="95" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><rect x="150" y="92" width="50" height="108" rx="4" fill="#facc15"/><text x="175" y="192" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">1,35</text><text x="175" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">10</text><rect x="230" y="112" width="50" height="88" rx="4" fill="#6aaeff"/><text x="255" y="192" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">1,10</text><text x="255" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">100</text><rect x="310" y="117.6" width="50" height="82.4" rx="4" fill="#6aaeff"/><text x="335" y="192" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">1,03</text><text x="335" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">1.000</text><text x="222" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">pontos por máquina no círculo</text></svg>
```

A última coluna é a que dói no bolso. Com um ponto por máquina, a mais cheia recebe em média o dobro da parte justa. Para cortar o erro pela metade é preciso quadruplicar os pontos, e cada ponto ocupa memória em todos os clientes.

O erro também piora com o tamanho da frota, porque a pior de muitas máquinas é pior do que a pior de poucas. Com um ponto só, a carga máxima esperada cresce proporcionalmente ao logaritmo do número de máquinas [@mirrokni2018, seção 1.1]. Sherman, no mestrado do MIT que transformou a teoria de 1997 em um sistema de cache que funcionava, explica as cópias pelo mesmo caminho: arcos menores e mais numerosos somam valores mais parecidos [@sherman1999, p. 20-24].

## Fatias fixas: a mesma mudança, sem sorteio
A decisão da aula troca o círculo por 256 fatias e uma tabela. O programa cresce de 4 a 8 máquinas, uma por vez, tirando sempre uma fatia da máquina que tem mais:

```python rodar
from collections import Counter
from hashlib import sha256


def ponto(texto):
    return int(sha256(texto.encode()).hexdigest(), 16)


FATIAS = 256
contas = list(map("c{}".format, range(100_000)))


def migrar(tabela, maquinas):
    tabela, alvo = dict(tabela), FATIAS // maquinas
    donos = Counter(tabela.values())
    nova = maquinas - 1
    while donos[nova] < alvo:
        cheia = max(range(nova), key=lambda m: (donos[m], -m))
        fatia = min(f for f, m in tabela.items() if m == cheia)
        tabela[fatia] = nova
        donos[cheia] -= 1
        donos[nova] += 1
    return tabela


def medir():
    fatia_da_conta = {c: ponto(c) % FATIAS for c in contas}
    tabela = {f: f % 4 for f in range(FATIAS)}
    for maquinas in (5, 6, 7, 8):
        nova = migrar(tabela, maquinas)
        mexidas = sum(tabela[f] != nova[f] for f in range(FATIAS))
        mudam = sum(tabela[f] != nova[f] for f in fatia_da_conta.values())
        resto = sum(ponto(c) % (maquinas - 1) != ponto(c) % maquinas for c in contas)
        carga = Counter(nova[f] for f in fatia_da_conta.values())
        pior = max(carga.values()) * maquinas / len(contas)
        print(
            f"{maquinas - 1} para {maquinas}: {mexidas} fatias, {mudam / 1000:.1f}% das contas, "
            f"resto moveria {resto / 1000:.1f}%, mais cheia {pior:.3f}"
        )
        tabela = nova


medir()
```

Três coisas aparecem. O movimento fica colado no piso. A diferença que resta entre máquinas, em torno de 2%, vem de contas distribuídas entre fatias e do arredondamento: 256 não se divide por 5. E a regra do resto, medida ao lado, moveria mais de 80% em cada passo.

::: teorema Arredondamento das fatias
Com $F$ fatias de peso igual em $N \le F$ máquinas, distribuídas o mais igualmente possível, $\beta \le 1 + N/F$.
:::

::: demonstracao
A máquina mais cheia tem $\lceil F/N \rceil$ fatias, que é menor que $F/N + 1$. Dividindo pela média $F/N$, o resultado é menor que $1 + N/F$.
:::

Daí sai uma regra de escolha com dois lados. Para o desequilíbrio de arredondamento ficar abaixo de $\varepsilon$ na maior frota prevista, use $F \ge N_{\max}/\varepsilon$. Para uma fatia caber em uma janela de cópia $J$ a uma velocidade $w$, com $D$ de dados, use $F \ge D/(wJ)$. Vale a maior das duas. Um exemplo com números inventados: 40 máquinas no horizonte e 5% de folga pedem 800 fatias; 20 TB copiados a 50 MB/s em janelas de 10 minutos pedem $20 \times 10^{12} / (50 \times 10^6 \times 600) \approx 667$. A potência de dois seguinte é 1.024.

O limite do outro lado também existe. Cada fatia custa metadados, arquivos abertos, tarefas de manutenção e, em sistemas replicados, combinações de máquinas que a parte de falhas discute. O Redis Cluster fixou 16.384 fatias e sugere no máximo cerca de mil nós [@redis2026], uma razão de 16 para 1, com arredondamento de até 6%. O Slicer mantém entre 50 e 150 pedaços por tarefa e avisa que os números vieram da observação das aplicações, sem estudo rigoroso de sensibilidade [@adya2016, seção 4.4.1].

A escolha de um número com muitos divisores ajuda em frotas pequenas. Porto mostra o caso de 10 pedaços em 3 computadores, em que um fica com 4 e os outros com 3, ou seja, 33% mais. Com 12 pedaços, 2, 3, 4 e 6 computadores ficam exatos [@porto2009, p. 69-70].

## Quanto tempo leva, e por que a capacidade chega atrasada
Comprar a máquina não dá capacidade. Ela aparece à medida que os dados chegam. Rebecca Taft, no doutorado do MIT, modelou essa demora para decidir com antecedência quando crescer [@taft2017, p. 87-93]. Seja $D$ o tempo de copiar o banco inteiro com um só fluxo. Entre $B$ e $A$ máquinas, com $A > B$ e um fluxo por máquina, o número de cópias paralelas é limitado pelo lado menor, e o tempo da mudança é

$$ T(B, A) = \frac{D}{\min(B,\, A - B)} \left(1 - \frac{B}{A}\right) $$

Quando uma parte $f$ da mudança já aconteceu, as máquinas antigas ainda são as mais cheias, e a frota inteira rende tanto quanto

$$ \mathrm{ef}(f) = \frac{1}{\frac{1}{B} - f\left(\frac{1}{B} - \frac{1}{A}\right)} $$

máquinas equilibradas. Com 4 TB a 50 MB/s, $D$ é de 22,2 horas. As contas, feitas pela aula com as fórmulas da tese:

| Mudança | Cópias em paralelo | Dados que mudam | Tempo | Rende na metade |
|---|---|---|---|---|
| 4 para 5 | 1 | 20% | 4,4 h | 4,44 máquinas |
| 4 para 6 | 2 | 33,3% | 3,7 h | 4,80 máquinas |
| 4 para 8 | 4 | 50% | 2,8 h | 5,33 máquinas |

```svg alt="Duas curvas de capacidade útil durante a cópia: de 4 para 5 sobe quase em linha reta; de 4 para 8 fica em 5,3 na metade e só chega a 8 no fim" legenda="Quantas máquinas equilibradas a frota rende enquanto copia. As linhas tracejadas são as máquinas já ligadas. O espaço entre a tracejada e a curva é o que se paga e ainda não se usa."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M60 20V215H375" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><text x="50" y="201" font-size="15" fill="#a9b7c6" text-anchor="end">4</text><text x="50" y="163" font-size="15" fill="#a9b7c6" text-anchor="end">5</text><text x="50" y="125" font-size="15" fill="#a9b7c6" text-anchor="end">6</text><text x="50" y="87" font-size="15" fill="#a9b7c6" text-anchor="end">7</text><text x="50" y="49" font-size="15" fill="#a9b7c6" text-anchor="end">8</text><path d="M60 44H360" fill="none" stroke="#facc15" stroke-width="1.5" stroke-dasharray="5 5"/><path d="M60 158H360" fill="none" stroke="#6aaeff" stroke-width="1.5" stroke-dasharray="5 5"/><path d="M60 196.0 L75 192.1 L90 188.0 L105 183.7 L120 179.1 L135 174.3 L150 169.2 L165 163.8 L180 158.0 L195 151.9 L210 145.3 L225 138.3 L240 130.9 L255 122.8 L270 114.2 L285 104.8 L300 94.7 L315 83.7 L330 71.6 L345 58.5 L360 44.0" fill="none" stroke="#facc15" stroke-width="3"/><path d="M60 196.0 L75 194.5 L90 192.9 L105 191.3 L120 189.7 L135 188.0 L150 186.3 L165 184.6 L180 182.8 L195 181.0 L210 179.1 L225 177.2 L240 175.3 L255 173.3 L270 171.3 L285 169.2 L300 167.0 L315 164.9 L330 162.6 L345 160.3 L360 158.0" fill="none" stroke="#6aaeff" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" begin="-0s" repeatCount="indefinite" path="M60 196.0 L75 192.1 L90 188.0 L105 183.7 L120 179.1 L135 174.3 L150 169.2 L165 163.8 L180 158.0 L195 151.9 L210 145.3 L225 138.3 L240 130.9 L255 122.8 L270 114.2 L285 104.8 L300 94.7 L315 83.7 L330 71.6 L345 58.5 L360 44.0"/></circle><text x="72" y="64" font-size="15" fill="#facc15" text-anchor="start">8 ligadas e pagas</text><text x="72" y="151" font-size="15" fill="#6aaeff" text-anchor="start">5 ligadas</text><text x="60" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="210" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">50%</text><text x="360" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="215" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">parte da mudança já copiada</text></svg>
```

Dobrar a frota termina antes de acrescentar uma máquina, apesar de mover mais dados, porque há mais pares copiando ao mesmo tempo. E no meio do caminho a frota de 8 rende só 5,3. Quem espera o alarme de 90% para começar passa pela pior fase com o sistema cheio e ainda pagando a cópia. A tese relata justamente isso no sistema que reagia à carga: o desempenho piorava durante a mudança, porque ela só começava sob pressão [@taft2017, p. 27].

O modelo tem uma condição escrita pela autora: vale para carga uniforme entre chaves, e adaptá-lo a chaves muito quentes ficou como trabalho futuro [@taft2017, p. 93]. Os dados que o testaram vieram de uma varejista brasileira, a B2W. Lá, as chaves de carrinho são aleatórias e o hash mascara o resto: em 30 partições e 24 horas, a mais acessada ficou 10,15% acima da média [@taft2017, p. 103]. Um banco com contas de lojistas gigantes não herda esse número.

# linhas
## O que `bisect` faz e quanto custa procurar no círculo
A linha 11 procura em uma lista ordenada. Com $NV$ pontos, a busca binária precisa de cerca de $\log_2(NV)$ comparações: 500 pontos pedem 9. Karger e colegas mostram como chegar a tempo médio constante, cortando o círculo em intervalos iguais com uma pequena busca dentro de cada um [@karger1997, seção 4.3]. Na prática, o custo que pesa é a memória, porque a lista mora em todo cliente e precisa ser igual em todos.

Essa memória motivou uma família de algoritmos. Todos garantem a monotonicidade; diferem no que cobram por ela.

| Regra | Memória | Tempo por busca | Tira qualquer máquina? | Pior sobre a média, com muitas chaves |
|---|---|---|---|---|
| Círculo com $V$ pontos | $NV$ | $\log(NV)$ | sim | cai com $1/\sqrt{V}$ |
| Maior peso (*rendezvous*) | $N$ | $N$ | sim | perto de 1 |
| Salto (*jump*) | nenhuma | $\log N$ | só a última | perto de 1 |
| Várias sondas | $N$ | $1 + 1/\varepsilon$ sondas | sim | $1 + \varepsilon$ |
| Fatias e tabela | $F$ | constante | sim, e à escolha | até $1 + N/F$ |

As linhas do círculo, do maior peso e do salto resumem a comparação de Appleton e O'Reilly, que propõem a quarta: guardar um ponto por máquina e sortear vários pontos por *chave*, ficando com o mais próximo. Com 21 sondas, a pior máquina fica cerca de 5% acima da média [@appleton2015, p. 2-5]. A última linha é a conta desta aula.

Duas dessas regras cabem em poucas linhas. A de **maior peso** calcula um número para cada par de chave e máquina, e fica com a máquina de maior número. A de **salto** simula o crescimento da frota, de 1 em diante, e calcula direto em que tamanhos a chave mudaria de lugar; o multiplicador vem do artigo [@lamping2014, p. 2-5].

```python rodar
from collections import Counter
from hashlib import sha256


def numero(texto):
    return int.from_bytes(sha256(texto.encode()).digest()[:8])


def preferencia(chave, maquinas):
    return max(maquinas, key=lambda m: numero(f"{m}|{chave}"))


def salto(chave, quantas):
    k, atual, proxima = numero(chave), -1, 0
    while proxima < quantas:
        atual = proxima
        k = (k * 2862933555777941757 + 1) % 2**64
        proxima = int((atual + 1) * (2**31 / ((k >> 33) + 1)))
    return atual


def medir():
    contas = [f"c{i}" for i in range(20_000)]
    regras = {"preferência": lambda c, n: preferencia(c, range(n)), "salto": salto}
    for nome, regra in regras.items():
        antes = {c: regra(c, 4) for c in contas}
        depois = {c: regra(c, 5) for c in contas}
        mudam = [c for c in contas if antes[c] != depois[c]]
        entre_antigas = sum(depois[c] != 4 for c in mudam)
        pior = max(Counter(depois.values()).values()) * 5 / len(contas)
        print(
            f"{nome}: {len(mudam) / len(contas):.1%} mudam, {entre_antigas} entre antigas, mais cheia {pior:.3f}"
        )

    caiu = [c for c in contas if preferencia(c, range(4)) == 1]
    novos = Counter(preferencia(c, [0, 2, 3]) for c in caiu)
    print("sem a máquina 1, as chaves dela vão para", dict(sorted(novos.items())))


medir()
```

O resultado "0 entre antigas" é a monotonicidade observada. A última linha mostra uma virtude da regra de maior peso: quando uma máquina cai, as chaves dela se repartem entre todas as outras. No círculo com um ponto por máquina, iriam todas para a vizinha.

O salto não sabe perder uma máquina do meio, só a última. Coluzzi e colegas consideram isso impraticável em produção e propõem o MementoHash, que acrescenta ao salto uma memória só das máquinas que caíram [@coluzzi2024, seção 2]. Lamping e Veach já tinham respondido por outro lado: em um banco, a máquina que morre é substituída por uma réplica com o mesmo número, e só mudanças de capacidade alteram a quantidade [@lamping2014, p. 3]. Os dois grupos descrevem sistemas diferentes. Se a perda de um nó redistribui chaves, como em um cache, a crítica de Coluzzi vale. Se a perda de um nó promove uma réplica, vale a de Lamping.

## Uma tampa em cada máquina
Nenhuma regra acima promete um teto. Mirrokni, Thorup e Zadimoghaddam acrescentam um: cada máquina aceita no máximo $\lceil c \cdot m/n \rceil$ chaves, para $m$ chaves, $n$ máquinas e um $c > 1$ escolhido por quem opera. Quem encontra a máquina cheia segue pelo círculo até a próxima com vaga.

O resultado que torna a ideia útil é sobre movimento. Com $c = 1 + \varepsilon$ e $\varepsilon \le 1$, cada entrada ou saída desloca em média no máximo um múltiplo de $1/\varepsilon^2$ do mínimo possível, e para $c$ grande o excesso some [@mirrokni2018, teoremas 2 e 3]. O parâmetro vira um botão com dois lados: apertar a tampa equilibra e aumenta a mexida. Os autores contam que uma empresa de vídeo adotou $c = \text{1,25}$ [@mirrokni2018, seção 1].

A tampa conta chaves, e não pedidos. Para pedidos, a mesma ideia exige saber a carga de cada máquina no momento, e isso só serve quando qualquer máquina pode atender a chave. Um cache pode. A dona do saldo de uma conta não pode desviar o débito para a vizinha.

## Mover uma fatia com gente gravando nela
A tabela resolve *qual* fatia vai para onde. Falta o *como*. Durante a cópia, clientes continuam gravando, e os roteadores não recebem a tabela nova no mesmo instante. O programa simula 100 gravações em uma fatia que está de mudança, com dois roteadores, o segundo atrasado:

```python rodar
def migrar(protocolo):
    velho, novo, diario = {}, {}, []
    dono, aceita_velho = {"roteador 1": "velho", "roteador 2": "velho"}, True
    copiado, aceitas = 0, {}
    for passo in range(100):
        if passo == 20:
            novo.update(velho)
            copiado = len(diario)
        if passo == 40 and protocolo != "copia e troca":
            novo.update(diario[copiado:])
            copiado = len(diario)
        if passo == 50:
            if protocolo == "copia, diário e cerca":
                aceita_velho = False
                novo.update(diario[copiado:])
            dono["roteador 1"] = "novo"
        if passo == 60:
            dono["roteador 2"] = "novo"
        roteador = f"roteador {passo % 2 + 1}"
        if dono[roteador] == "velho" and not aceita_velho:
            dono[roteador] = "novo"
        if dono[roteador] == "velho":
            velho[passo] = passo
            diario.append((passo, passo))
        else:
            novo[passo] = passo
        aceitas[passo] = passo
    return len(aceitas), len(aceitas.keys() - novo.keys())


for protocolo in ("copia e troca", "copia e diário", "copia, diário e cerca"):
    aceitas, perdidas = migrar(protocolo)
    print(f"{protocolo}: {aceitas} escritas aceitas, {perdidas} sumiram")
```

O primeiro protocolo copia e troca. Ele perde as 30 gravações feitas entre a cópia e a troca, mais 5 do roteador atrasado. O segundo acompanha o diário de mudanças e para de acompanhar cedo demais: perde 10 do intervalo e as mesmas 5. O terceiro não perde nada, e a diferença está em uma **cerca**: a dona antiga deixa de aceitar gravação antes que a nova comece.

```svg alt="Linha do tempo com duas faixas. A máquina antiga aceita escrita até a cerca e depois recusa. A nova recebe a cópia, depois o diário, e só aceita escrita depois da troca. Entre cerca e troca há uma pausa curta" legenda="Leia da esquerda para a direita. A escrita só é aceita em uma faixa de cada vez; o preço é a pausa curta entre a cerca e a troca, enquanto o fim do diário é aplicado."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="12" y="64" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Antiga</text><text x="12" y="134" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">Nova</text><rect x="76" y="40" width="204" height="40" rx="6" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="178" y="65" font-size="15" fill="#e6edf3" text-anchor="middle">aceita escrita</text><rect x="280" y="40" width="34" height="40" fill="#3a2020" stroke="#fb8b8b" stroke-width="2"/><rect x="314" y="40" width="76" height="40" rx="6" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="352" y="65" font-size="15" fill="#e6edf3" text-anchor="middle">recusa</text><rect x="110" y="110" width="84" height="40" rx="6" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="152" y="135" font-size="15" fill="#e6edf3" text-anchor="middle">cópia</text><rect x="194" y="110" width="120" height="40" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="254" y="135" font-size="15" fill="#e6edf3" text-anchor="middle">diário</text><rect x="314" y="110" width="76" height="40" rx="6" fill="#12332a" stroke="#34d399" stroke-width="2"/><text x="352" y="135" font-size="15" fill="#e6edf3" text-anchor="middle">aceita</text><path d="M280 24V166" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><path d="M314 24V166" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="5 4"/><text x="276" y="184" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">cerca</text><text x="318" y="184" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">troca</text><text x="297" y="18" font-size="15" fill="#facc15" text-anchor="middle">pausa curta</text><path d="M76 206H390" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><text x="76" y="228" font-size="15" fill="#a9b7c6" text-anchor="start">início</text><text x="390" y="228" font-size="15" fill="#a9b7c6" text-anchor="end">tempo</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" begin="-0s" repeatCount="indefinite" path="M76 206H390"/></circle></svg>
```

::: teorema Mudança sem perda
Suponha que toda gravação aceita pela antiga entra no diário dela em ordem; que a cerca faz a antiga recusar tudo a partir de um ponto $x$ do diário; que a nova só aceita gravações depois de aplicar a cópia e todo o diário até $x$; e que a nova aplica cada item do diário uma única vez em efeito. Então nenhuma gravação aceita se perde, e em nenhum momento as duas aceitam.
:::

::: demonstracao
Tome uma gravação aceita. Se foi a antiga quem aceitou, ela está no diário em posição até $x$, porque depois de $x$ a antiga recusa. A nova aplicou o diário até $x$ antes de abrir, então a contém. Se foi a nova quem aceitou, ela está lá. Quanto à exclusividade: a nova só abre depois de conhecer $x$, e $x$ só existe quando a antiga já fechou.
:::

A prova mostra onde os sistemas reais quebram. Cada hipótese é uma peça de engenharia. O diário é o registro de escrita do banco. A cerca precisa valer mesmo que a antiga esteja lenta ou isolada, e isso é o assunto da aula de trava distribuída, com o número que cresce a cada troca. O efeito único pede gravação com identificador.

Quatro sistemas, quatro formas de pagar a pausa:

- **Redis Cluster** move chave por chave. Enquanto a fatia está de mudança, a antiga responde pelo que ainda tem e devolve um desvio válido só para aquela pergunta (`ASK`) quando a chave já foi. Terminada a mudança, o desvio passa a ser definitivo (`MOVED`) e o cliente atualiza a tabela. A documentação avisa que chaves enormes são um problema, porque a chave trava enquanto viaja [@redis2026].
- **Spanner** copia em segundo plano, sem transação, e usa uma transação só para o restinho e para a troca dos metadados [@corbett2012, seção 2.2].
- **Vitess** copia, segue o diário, oferece uma comparação dos dados entre origem e destino, troca o tráfego segurando as consultas por um instante, e permite **trocar de volta** enquanto a operação não foi encerrada [@vitess2026].
- **Slicer**, no modo de dono único, só tira do ar as fatias que mudam. Sem esse cuidado, os autores estimam que a aplicação inteira pararia por segundos a cada mudança de tabela: a mediana de recolher as permissões era de 2,6 segundos [@adya2016, seção 4.5].

O Squall, de Elmore e colegas, leva a mudança para dentro do banco: o resumo do artigo relata reconfiguração sem parada, com transações que cruzam partes e dados replicados, e pouco efeito na latência [@elmore2015].

## Como saber que a cópia está igual
A prova supõe que o diário foi aplicado direito. Em produção, isso se confere antes da troca. Amostrar linhas dá uma sensação de segurança que a conta não sustenta. Se uma única linha entre $n$ está errada, uma amostra de $a$ linhas a encontra com probabilidade $a/n$. O programa compara a amostra com um resumo da fatia inteira:

```python rodar
from hashlib import sha256


def resumo(linhas):
    total = 0
    for chave, valor in linhas:
        total += int.from_bytes(sha256(f"{chave}|{valor}".encode()).digest()[:16])
    return total % 2**128


def comparar():
    antiga = [(f"c{i}", i * 7 % 1000) for i in range(50_000)]
    nova = antiga[25_000:] + antiga[:25_000]
    print("mesmas linhas, outra ordem:", resumo(antiga) == resumo(nova))
    nova[123] = (nova[123][0], nova[123][1] + 1)
    print("uma linha alterada:", resumo(antiga) == resumo(nova))
    for amostra in (100, 1_000, 10_000):
        print(f"amostra de {amostra}: acha a linha em {amostra / len(antiga):.1%} das vezes")


comparar()
```

O resumo soma um número derivado de cada linha. Somar não depende da ordem, então as duas máquinas podem varrer na ordem que lhes convier e trocar só o total. Uma amostra de 20% deixa passar o defeito em quatro de cada cinco vezes; o resumo o acusa sempre, salvo uma coincidência entre $2^{128}$ valores. Ele defende contra acidentes, e não contra alguém que fabrique linhas para enganar a soma.

Há uma sutileza de tempo. As duas pontas precisam ser resumidas **no mesmo ponto do diário**, ou uma gravação em trânsito parece erro. O momento natural é logo depois da cerca, mas aí a varredura alongaria a pausa. A saída é resumir em pedaços menores durante a cópia, guardar em que ponto do diário cada resumo foi tirado e repetir só os que divergirem. Quando houver divergência, a troca não acontece. Escreva essa regra antes do dia da mudança, porque no dia haverá pressão para seguir.

## E se a primeira função precisar mudar
Tudo até aqui supôs que a chave de divisão continua a mesma. Trocar a *chave*, de agência para conta, por exemplo, é outro projeto. Todo pedaço antigo contribui para todo pedaço novo, e nenhuma fatia pode ser copiada como arquivo.

O caminho é construir um segundo particionamento ao lado do primeiro, alimentado pelo diário, conferir, trocar as leituras, trocar as gravações e só então apagar o antigo. Durante a obra, paga-se armazenamento em dobro e toda gravação é feita duas vezes. O MongoDB oferece a troca como operação do produto desde a versão 5.0, e uma alternativa mais barata que só **acrescenta** campos ao fim da chave, para partir valores que ficaram grandes [@mongodb2026]. A segunda opção sugere um cuidado de projeto: uma chave que começa pelo campo certo pode ser refinada depois; uma que começa pelo campo errado precisa ser refeita.

## Onde mora a tabela, e o que acontece quando ela está velha
A tabela é pequena e lida em todo pedido. Consultá-la em um servidor central a cada vez faria dela o gargalo, risco que Porto já anotava em 2009, com a recomendação de guardá-la em cache [@porto2009, p. 62 e 67]. Todos os sistemas citados fazem isso, e a consequência é inevitável: **sempre haverá alguém com a tabela velha**. No Slicer, 95% das tabelas novas chegavam aos assinantes em menos de 1,7 segundo, e 99,9% em menos de 9 [@adya2016, seção 5.1]. Nove segundos são uma eternidade para quem grava saldo.

A solução comum tem duas partes. O cliente pode errar, e o servidor não pode aceitar o erro: cada pedido leva a versão da tabela, e quem não é mais dono recusa e informa a versão nova. Assim a tabela velha custa uma ida e volta, e nunca um dado errado. O Bigtable faz o cliente guardar a posição de cada pedaço e subir a hierarquia de metadados quando descobre que ela não vale mais [@chang2006, seção 5.1].

Há uma segunda separação que vale copiar. No Slicer, quem calcula a tabela fica fora do caminho dos pedidos. Se o calculador para, os pedidos continuam com a última tabela, e o que se perde é a capacidade de reequilibrar [@adya2016, seções 4.3 e 5.2.2]. Para o Banco Alameda, isso vira um requisito testável: desligue o serviço da tabela por uma hora e nenhum pagamento pode falhar.

# quebre
## Data, sequência e relógio: chaves que andam juntas
O exemplo curto divide pelo dia com a regra do resto. Em bancos que cortam por faixa, a falha é a mesma com outro mecanismo: a chave que só cresce cai sempre no último pedaço. O manual do MongoDB lista três propriedades a examinar em uma chave candidata, e avisa que nenhuma delas garante sozinha uma boa distribuição [@mongodb2026]:

- **cardinalidade**: quantos valores distintos existem. Ela limita o número de pedaços possíveis;
- **frequência**: quanto cada valor se repete. Um valor dominante enche um pedaço;
- **monotonia**: se os valores novos são sempre maiores que os antigos.

Dividir automaticamente não conserta a terceira. O DynamoDB parte um pedaço quente no ponto que equilibra os acessos observados, e o artigo diz com franqueza quando isso não ajuda: um item único muito acessado e uma faixa lida em sequência. O sistema detecta os dois casos e desiste de dividir [@elhemali2022, seção 4.4].

O manual do Citus chama de erro mais comum, em séries temporais, usar o próprio instante como chave de distribuição. Aplicar hash ao instante resolve a gravação e estraga a leitura, porque as perguntas são por intervalo [@citus2026]. A saída usual é uma chave de duas partes: a entidade decide a máquina e o tempo ordena dentro dela.

## O teto da chave quente
O desafio da aula mostrou uma loja com 40% dos pagamentos. O caso geral é um teorema de uma linha com consequências desagradáveis.

::: teorema Teto da chave indivisível
Se a chave mais pedida recebe a fração $q$ da carga e cada chave mora em uma só máquina, então $\beta \ge \max(1, Nq)$, e a frota nunca rende mais do que $1/q$ máquinas, por maior que seja $N$.
:::

::: demonstracao
A máquina dona dessa chave tem carga de ao menos $q$ do total. A média é $1/N$ do total. A razão entre as duas é ao menos $Nq$, e nenhuma máquina mais cheia está abaixo da média. O rendimento é $N/\beta \le N/(Nq) = 1/q$.
:::

É o mesmo formato da lei de Amdahl, com a chave quente no papel da parte que não se divide. Falta saber quanto vale $q$ na prática. Um modelo comum é a lei de Zipf: a chave de posição $i$ recebe carga proporcional a $1/i^s$. Com um milhão de chaves:

```python rodar
def h(s, chaves):
    return sum(i**-s for i in range(1, chaves + 1))


CHAVES = 1_000_000
print("s     chave mais quente  teto de máquinas úteis")
for s in (0.8, 1.0, 1.2, 1.5):
    maior = 1 / h(s, CHAVES)
    print(f"{s:<4}  {maior:>16.1%}  {1 / maior:>12.1f}")
```

Com $s = \text{1,2}$, a sexta máquina já não ajuda. E valores assim aparecem: em 153 agrupamentos de cache do Twitter, a maioria das cargas seguia uma lei de Zipf com expoente acima de 1 [@yang2020, p. 197]. O artigo do E-Store cita a bolsa de Nova York, em que de 40% a 60% do volume se concentrava em 40 de cerca de 4.000 ações [@taft2014, p. 245]. Cache e bolsa não são conta bancária, e a aula não conhece medida pública equivalente para contas. Meça a sua.

A cura para uma chave indivisível é deixar de tratá-la como indivisível. Com sufixo, a carga de gravação se reparte, e a leitura passa a consultar os pedaços. A documentação do DynamoDB descreve a variante sorteada e a calculada, em que o sufixo sai de um atributo do item para que se possa achar um item específico sem ler todos os pedaços [@dynamodb2026].

Há um detalhe que o desafio da aula esconde. Se os pedaços vão para as máquinas por hash, eles colidem. Com 4 pedaços em 4 máquinas, a chance de caírem em 4 lugares diferentes é $4!/4^4$, menos de 10%. O programa repete o desafio com 2.000 nomes de loja, comparando sorteio com rodízio:

```python rodar
from hashlib import sha256
from collections import Counter


def ponto(texto):
    return int(sha256(texto.encode()).hexdigest(), 16)


MAQUINAS, LOJA, OUTRAS = 4, 400, 600


def medir():
    for pedacos in (1, 2, 4, 8, 16, 64):
        sorteado = []
        for loja in range(2000):
            carga = Counter(ponto(f"loja{loja}-{p}") % MAQUINAS for p in range(pedacos))
            sorteado.append(max(carga.values()) / pedacos * LOJA + OUTRAS / MAQUINAS)
        em_roda = -(-pedacos // MAQUINAS) / pedacos * LOJA + OUTRAS / MAQUINAS
        print(
            f"{pedacos:>2} pedaços: sorteados {sum(sorteado) / len(sorteado):.0f}, em rodízio {em_roda:.0f}, "
            f"leitura consulta {min(pedacos, MAQUINAS)}"
        )


medir()
```

O 268 da parte curta foi um sorteio de sorte: o esperado com 4 pedaços sorteados é perto de 362, e o rodízio dá 250. **Coloque** os pedaços da chave quente de propósito, uma vantagem de quem tem tabela. É também a conclusão do E-Store, que trata em dois níveis: poucas chaves quentes são colocadas uma a uma, e o resto vai em blocos grandes. Sob forte desequilíbrio, os autores mediram até 4 vezes mais vazão que sem rebalancear, em cinco máquinas e com cargas de laboratório [@taft2014, seções 1 e 6].

Outras duas curas mudam o problema. Para **leitura**, um cache pequeno: Liu e colegas citam o resultado de que guardar da ordem de $n \log n$ itens mais quentes equilibra $n$ servidores, qualquer que seja a distribuição, desde que o cache aguente toda essa carga [@liu2019, seção 1]. Para **contagens e somas**, dar a cada chave duas máquinas possíveis e escolher a menos cheia a cada mensagem. A tese de Mitzenmacher mostra por que a segunda opção muda tanto o resultado: com $n$ bolas em $n$ caixas, a pior caixa cai da ordem de $\log n / \log\log n$ para $\log\log n$ [@mitzenmacher1996, resumo]. Nasir e colegas levaram isso a fluxos com chaves repetidas, com até 60% mais vazão em um sistema real; em troca, o total de cada chave fica em dois lugares e precisa ser somado [@nasir2015, p. 1-2].

## O cliente grande enche a máquina, e o pequeno não reclama
O teorema diz que a chave quente segura a frota. Falta dizer quem **mora com ela**. A empresa, as pessoas e os números desta cena são fictícios.

Um serviço atende 640 administradoras de condomínio: boletos, portaria, reserva do salão. Os dados são divididos por administradora, em oito máquinas. A Cedro Grande tem 900 prédios e 31% da carga. O hash a colocou junto com outras 79, quase todas de três ou quatro prédios. Essas 79 somam 8,5% da carga. A máquina delas trabalha com 39,5% do total, mais de três vezes a média.

No dia 5, a Cedro emite boletos. No prédio de dona Celeste, que administra quatro condomínios com a filha, a tela da portaria leva 14 segundos para dizer se o entregador pode subir. O porteiro desiste e anota no caderno.

### O que chega à reunião
Rogério cuida da conta da Cedro. Ivana coordena o atendimento. Naldo mantém os bancos. Na mesa, um gráfico de chamados do trimestre: Cedro, 41; as outras 79 juntas, 6.

Rogério pede prioridade para a Cedro, e tem base. Ela paga 22% da receita, o que inclui a equipe de Naldo, e o contrato que ele assinou diz "sem limite de emissão". Naldo quer mexer em uma coisa de cada vez. Ivana sente que falta algo no gráfico e não sabe provar.

O que faltava estava em outra planilha, a de cancelamentos:

| | Clientes | Saíram no trimestre |
|---|---|---|
| Vizinhas da Cedro | 79 | 11 (14%) |
| As que moram nas outras máquinas | 560 | 22 (4%) |

Se as vizinhas saíssem como as demais, seriam três. Dona Celeste não abriu chamado nesse trimestre. Pediu a exportação dos dados.

### Reclamar também é coisa de quem se sente ouvido
Albert Hirschman deu nome às duas reações de quem recebe um serviço pior: **sair** ou **falar**. Joshua Gans, Avi Goldfarb e Mara Lederman foram contar as falas. Juntaram dois anos de mensagens públicas a sete companhias aéreas dos Estados Unidos com os atrasos dos voos de cada dia. Mais atraso trazia mais mensagens, sobretudo nos aeroportos em que a companhia dominava [@gans2017, p. 3 do manuscrito]. E ela respondia mais a quem valia mais para ela: gente desses lugares, ou quem citava o programa de fidelidade [@gans2017, p. 4 do manuscrito].

A explicação dos autores é um acordo não escrito: quem espera ser atendido avisa, e quem não espera vai embora. Eles marcam a parte das respostas como mais especulativa, porque só viam as públicas [@gans2017, p. 4 do manuscrito]. São passageiros em uma rede social, e não administradoras com contrato. Repare também no outro lado: a fala **subia** quando o serviço piorava, então chamado traz informação.

Para a mesa de Ivana, sobra uma pergunta. A Cedro tem uma pessoa cujo trabalho é abrir chamado, e sempre recebeu resposta. Dona Celeste abriu um, no ano anterior, e ele foi fechado por falta de retorno. O gráfico mede o problema junto com a esperança de cada cliente.

### Três consertos e o que cada um esconde
**Dar uma máquina só para a Cedro.** É a ideia que todos trazem, por R\$ 6.900 ao mês. Salva as vizinhas. A Cedro, porém, ficaria com 31% da carga em uma de nove máquinas, 2,8 vezes a média, e continuaria lenta no dia 5.

**Limitar a Cedro.** Fica pronto em um dia, e protege todo mundo, menos ela: os boletos passariam a sair em 3 horas, e não em 1h10. Contraria a palavra de Rogério.

**Dividir a Cedro por condomínio.** São 900 chaves pequenas no lugar de uma enorme, e a carga se espalha. Custa cinco semanas de trabalho. O relatório consolidado, que a direção da Cedro abre toda manhã, passa a consultar as oito máquinas, de 3 para 11 segundos.

Escolheram a terceira, com a segunda como ponte durante as cinco semanas. Rogério ligou para a Cedro **antes** de o limite entrar: "No próximo dia 5 os boletos saem em três horas. Eu prometi sem limite, e hoje isso atrasa vocês e quem divide a máquina com vocês. Em cinco semanas, o limite acaba. O relatório da manhã vai ficar mais lento, e quero combinar isso agora." A Cedro pediu um desconto de um mês, e levou. Dona Celeste não recebeu telefonema nenhum até Ivana perguntar quem ligaria para ela.

::: exercicio Fale por quem não abriu chamado
Uma plataforma de cursos divide os dados por escola. A maior rede abriu 30 chamados sobre lentidão no dia de provas. As 50 escolas pequenas da mesma máquina abriram dois. A reunião vai decidir o que consertar primeiro. Escreva a sua fala, em até seis frases.
:::
::: solucao
Uma versão: "A rede maior está sofrendo, e o problema dela é real. Antes de ordenar pela contagem, quero lembrar que ela tem uma equipe para abrir chamado, e as escolas pequenas, não. Medi o tempo de resposta por escola: no dia de provas, as 50 esperam 12 segundos, contra 1 nas outras máquinas. Então o sintoma é o mesmo, e a causa também. Proponho dividir a rede maior por unidade, o que resolve os dois lados, e avisar as 50 que nós sabemos. Se só couber uma coisa nesta semana, peço o limite temporário, e eu ajudo a explicá-lo à rede."

**Correção, de 0 a 5.** Reconhece o problema do cliente grande (1). Explica por que as duas contagens não se comparam (1). Traz uma medida que não depende de alguém reclamar (2). Propõe algo e diz o que custa ou quem explica (1). Transformar o cliente grande em vilão perde um ponto: ele paga por um serviço e recebe o mesmo atraso.
:::

**Um degrau acima.** Uma principal acrescenta ao painel o tempo de resposta **por cliente**, com o pior em cima, e a lista de quem mora com quem. Uma diretora divide receita por carga. A Cedro paga 22% e usa 31%; as 79 pagam 9% e usam 8,5%. As pequenas ajudavam a pagar a lentidão que as expulsava. A tabela de preços, que cobra por administradora e não pelo uso, tinha sido aprovada por ela.

## A pergunta que não traz a chave
Uma consulta sem a chave de divisão vai a todas as máquinas. Seja $f$ a fração dessas consultas, e suponha que cada máquina gaste com ela o mesmo que gastaria com uma consulta comum. Cada máquina recebe $(1-f)/N$ da carga normal e a totalidade das consultas largas. A vazão, em unidades de uma máquina, é

$$ X(N) = \frac{N}{1 + f(N - 1)} \qquad \lim_{N \to \infty} X(N) = \frac{1}{f} $$

```svg alt="Três curvas em escala logarítmica: sem consultas largas a vazão cresce com as máquinas; com 1% ela para perto de 100; com 10% para perto de 10" legenda="Cada curva é uma fração de consultas sem a chave. As escalas multiplicam por dez a cada marca. A curva que deita mostra máquinas compradas que não rendem."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><path d="M60 15V210H385" fill="none" stroke="#a9b7c6" stroke-width="1.5"/><text x="50" y="215" font-size="15" fill="#a9b7c6" text-anchor="end">1</text><text x="60" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="50" y="153" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><text x="165" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="50" y="91" font-size="15" fill="#a9b7c6" text-anchor="end">100</text><text x="270" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">100</text><text x="50" y="29" font-size="15" fill="#a9b7c6" text-anchor="end">1.000</text><text x="375" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">1.000</text><path d="M60 210.0 L69 204.8 L78 199.7 L86 194.5 L95 189.3 L104 184.2 L112 179.0 L121 173.8 L130 168.7 L139 163.5 L148 158.3 L156 153.2 L165 148.0 L174 142.8 L182 137.7 L191 132.5 L200 127.3 L209 122.2 L218 117.0 L226 111.8 L235 106.7 L244 101.5 L252 96.3 L261 91.2 L270 86.0 L279 80.8 L288 75.7 L296 70.5 L305 65.3 L314 60.2 L322 55.0 L331 49.8 L340 44.7 L349 39.5 L358 34.3 L366 29.2 L375 24.0" fill="none" stroke="#34d399" stroke-width="3"/><path d="M60 210.0 L69 204.9 L78 199.8 L86 194.7 L95 189.6 L104 184.6 L112 179.6 L121 174.6 L130 169.6 L139 164.7 L148 159.9 L156 155.1 L165 150.3 L174 145.7 L182 141.1 L191 136.7 L200 132.4 L209 128.2 L218 124.2 L226 120.4 L235 116.7 L244 113.3 L252 110.2 L261 107.2 L270 104.5 L279 102.1 L288 99.9 L296 97.9 L305 96.2 L314 94.7 L322 93.3 L331 92.2 L340 91.2 L349 90.4 L358 89.7 L366 89.1 L375 88.5" fill="none" stroke="#facc15" stroke-width="3"/><path d="M60 210.0 L69 205.4 L78 200.9 L86 196.5 L95 192.3 L104 188.2 L112 184.3 L121 180.5 L130 177.0 L139 173.7 L148 170.7 L156 167.9 L165 165.3 L174 163.0 L182 160.9 L191 159.0 L200 157.4 L209 156.0 L218 154.7 L226 153.7 L235 152.8 L244 152.0 L252 151.3 L261 150.8 L270 150.3 L279 149.9 L288 149.6 L296 149.3 L305 149.1 L314 148.9 L322 148.8 L331 148.6 L340 148.5 L349 148.4 L358 148.4 L366 148.3 L375 148.2" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" begin="-0s" repeatCount="indefinite" path="M60 210.0 L69 204.9 L78 199.8 L86 194.7 L95 189.6 L104 184.6 L112 179.6 L121 174.6 L130 169.6 L139 164.7 L148 159.9 L156 155.1 L165 150.3 L174 145.7 L182 141.1 L191 136.7 L200 132.4 L209 128.2 L218 124.2 L226 120.4 L235 116.7 L244 113.3 L252 110.2 L261 107.2 L270 104.5 L279 102.1 L288 99.9 L296 97.9 L305 96.2 L314 94.7 L322 93.3 L331 92.2 L340 91.2 L349 90.4 L358 89.7 L366 89.1 L375 88.5"/></circle><text x="215" y="66" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">nenhuma</text><text x="372" y="78" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">1%</text><text x="372" y="140" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">10%</text><text x="222" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">máquinas</text><text x="70" y="22" font-size="15" fill="#a9b7c6" text-anchor="start">vazão, em máquinas úteis</text></svg>
```

Um por cento de consultas largas limita a frota a 100 máquinas úteis, e com 100 máquinas rende 50. O modelo é pessimista quando a consulta larga fica mais barata em cada parte, por ler menos dados, e otimista porque ignora a cauda: a resposta espera a parte mais lenta, assunto da aula de cauda.

O índice secundário é o mesmo problema com outro nome. Se cada máquina indexa só o que é dela, gravar é barato e a busca pelo índice vai a todas. Se o índice tem divisão própria, a busca vai a uma, e cada gravação passa a tocar duas máquinas. Não existe terceira opção gratuita: escolhe-se quem paga, a leitura ou a gravação.

## Transações que cruzam partes: três equipes, três veredictos
Uma transferência entre contas sorteadas por hash em $N$ máquinas cruza partes com probabilidade $1 - 1/N$: metade delas com 2 máquinas, 94% com 16. Quanto isso custa?

::: debate Quanto pesa uma transação distribuída
**Curino e colegas** mediram em MySQL, em até cinco servidores, transações que liam duas linhas. Feitas em duas máquinas em vez de uma, a vazão caiu para cerca de metade e a latência dobrou, de 3,5 para 6,7 milissegundos [@curino2010, seção 3].

**Serafini e colegas** citam um estudo em que a vazão caiu à metade com apenas 10% de transações distribuídas [@serafini2016, p. 445].

**Corbett e colegas**, do Spanner, discordam da conclusão prática. Preferem oferecer a transação e deixar que o time de cada aplicação cuide do abuso, em vez de obrigar todos a programar em volta da falta dela. Eles mediram a confirmação em duas fases com até 50 participantes sem piora relevante, a cerca de 43 milissegundos em média [@corbett2012, seções 2.3 e 5.1].
:::

Os números não se contradizem. Se uma transação larga custa $c$ vezes uma local, a vazão relativa com fração $f$ delas é $1/(1 + (c-1)f)$. O experimento de Curino dá $c \approx 2$. Para perder metade com $f = \text{0,1}$, é preciso $c = 11$. A diferença está na arquitetura: bancos que executam uma transação por vez em cada parte ficam **parados** esperando a outra ponta, enquanto o MySQL atende outros clientes. A explicação é leitura da aula. O Spanner paga em latência, dezenas de milissegundos, o que não derruba a vazão se as transações não disputam as mesmas linhas.

A pergunta útil para o Banco Alameda, então, não é "transação distribuída é cara?". É "quantas teremos, em que motor, e quanto tempo elas seguram a conta mais disputada?". As aulas de saga e de escrita dupla tratam de quem decide evitá-las.

## Mais pedaços, mais combinações que perdem dados
Pedaços pequenos espalhados por toda a frota equilibram a carga e aceleram a recuperação, porque muitas máquinas ajudam a refazer a que caiu. Há uma conta escondida. Com 3 cópias por pedaço, perde-se dado quando caem as três máquinas de *algum* pedaço. Quanto mais pedaços em trios diferentes, mais trios fatais. Cidon e colegas dão nome a cada um desses conjuntos, *copyset*, e calculam que em 5.000 máquinas com colocação aleatória uma queda de energia que mata 1% delas perde algum dado em 99,99% das vezes. Restringindo os trios permitidos, 0,15% [@cidon2013, p. 37-40]. Em escala de Banco Alameda:

```python rodar
from itertools import combinations
from random import Random

MAQUINAS, FATIAS, COPIAS = 12, 256, 3


def medir():
    trios = list(combinations(range(MAQUINAS), COPIAS))
    sorteio = Random(14)
    espalhado = [tuple(sorted(sorteio.sample(range(MAQUINAS), COPIAS))) for _ in range(FATIAS)]
    grupos = [(g, g + 1, g + 2) for g in range(0, MAQUINAS, 3)]
    agrupado = [grupos[f % len(grupos)] for f in range(FATIAS)]

    for nome, lugar in (("espalhado", espalhado), ("agrupado", agrupado)):
        perdas = [sum(set(t) == set(l) for l in lugar) for t in trios]
        fatais = sum(p > 0 for p in perdas)
        media = sum(perdas) / len(trios)
        print(
            f"{nome}: {fatais} de {len(trios)} trios fatais ({fatais / len(trios):.1%}), "
            f"perda média {media:.2f} fatia, pior caso {max(perdas)}"
        )


medir()
```

```svg alt="À esquerda, trios de máquinas ligados de forma cruzada; à direita, três grupos fechados de três" legenda="Cada linha liga as três máquinas que guardam as cópias de um pedaço. O desenho mostra 9 máquinas; os números são da simulação com 12. À direita há poucas linhas, logo poucos trios fatais."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="100" y="26" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Espalhado</text><path d="M50 58 L100 108 L150 158" fill="none" stroke="#facc15" stroke-width="3"/><path d="M100 58 L150 58 L100 158" fill="none" stroke="#f472b6" stroke-width="3"/><path d="M50 108 L150 108 L50 158" fill="none" stroke="#34d399" stroke-width="3"/><path d="M50 58 L150 58 L150 108" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="50" cy="58" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="50" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><circle cx="100" cy="58" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="100" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><circle cx="150" cy="58" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="150" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><circle cx="50" cy="108" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="50" y="113" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><circle cx="100" cy="108" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="100" y="113" font-size="15" fill="#e6edf3" text-anchor="middle">5</text><circle cx="150" cy="108" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="150" y="113" font-size="15" fill="#e6edf3" text-anchor="middle">6</text><circle cx="50" cy="158" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="50" y="163" font-size="15" fill="#e6edf3" text-anchor="middle">7</text><circle cx="100" cy="158" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="100" y="163" font-size="15" fill="#e6edf3" text-anchor="middle">8</text><circle cx="150" cy="158" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="150" y="163" font-size="15" fill="#e6edf3" text-anchor="middle">9</text><text x="300" y="26" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Agrupado</text><path d="M250 58 L300 58 L350 58" fill="none" stroke="#facc15" stroke-width="3"/><path d="M250 108 L300 108 L350 108" fill="none" stroke="#f472b6" stroke-width="3"/><path d="M250 158 L300 158 L350 158" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="250" cy="58" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="250" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><circle cx="300" cy="58" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="300" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><circle cx="350" cy="58" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="350" y="63" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><circle cx="250" cy="108" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="250" y="113" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><circle cx="300" cy="108" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="300" y="113" font-size="15" fill="#e6edf3" text-anchor="middle">5</text><circle cx="350" cy="108" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="350" y="113" font-size="15" fill="#e6edf3" text-anchor="middle">6</text><circle cx="250" cy="158" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="250" y="163" font-size="15" fill="#e6edf3" text-anchor="middle">7</text><circle cx="300" cy="158" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="300" y="163" font-size="15" fill="#e6edf3" text-anchor="middle">8</text><circle cx="350" cy="158" r="13" fill="#222c38" stroke="#a9b7c6" stroke-width="2"/><text x="350" y="163" font-size="15" fill="#e6edf3" text-anchor="middle">9</text><text x="100" y="206" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">143 de 220 trios</text><text x="300" y="206" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">4 de 220 trios</text><text x="200" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">trios cuja queda conjunta perde dado</text></svg>
```

A perda média é idêntica. Muda a forma do risco: frequente e pequena, ou rara e enorme. Agrupar também tem preço, porque só duas máquinas ajudam a recuperar a terceira. A documentação do Cassandra faz a mesma conta para os pontos do círculo: mais pontos por máquina significam mais vizinhos e maior chance de indisponibilidade. O padrão antigo de 256 foi abandonado por um número menor com colocação calculada [@cassandra2026].

A mesma combinatória pode trabalhar a favor. Quando o perigo é um cliente que derruba quem o atende, dar a cada cliente uma combinação própria de servidores limita o estrago: com 8 servidores em pares há 28 combinações, contra 4 grupos fixos [@aws2019]. Observe a diferença de objetivo. Para dado durável, poucas combinações. Para isolar clientes em serviços que qualquer servidor atende, muitas.

## Um caso de dois anos
O sistema de anúncios do Google guardava seus dados em MySQL dividido à mão por cliente. O banco tinha dezenas de terabytes. O artigo do Spanner conta que a última redivisão levou mais de dois anos de trabalho intenso, com dezenas de equipes, e que depois disso o time passou a conter o crescimento pondo dados em outro lugar, o que quebrou transações e consultas [@corbett2012, seção 5.4]. O dado é relato dos próprios autores do sistema que o substituiu, então leia com o desconto devido. Ainda assim, ele ilustra o que esta aula defende: a conta da redivisão é paga por quem não a planejou, e cresce com o número de programas que sabem como os dados estão divididos.

## Cuidado com os números desta literatura
Três ameaças à validade voltam em quase todos os artigos.

**Cargas de laboratório.** Muitos resultados usam o YCSB, um gerador de carga. Cao e colegas compararam esse gerador com registros reais do Facebook e viram diferenças grandes: chaves quentes reais ficam próximas umas das outras, e o gerador as espalha, a ponto de causar ao menos 500% mais bytes lidos do disco do que a carga real [@cao2020, seção 1]. Um método de divisão avaliado só ali pode falhar justamente na localidade.

**Autores avaliam o próprio sistema.** Taft, Curino, Serafini, Adya e Elhemali medem o que construíram. O Clay anuncia até 15 vezes mais vazão; a tabela de sensibilidade do mesmo artigo mostra 0,9 vez, ou seja, nenhuma vantagem, quando não há chaves quentes, situação em que os autores dizem que ele não deveria ser acionado [@serafini2016, p. 455-456]. O ganho é do remédio certo na doença certa.

**Média esconde o pior momento.** O Dynamo parecia mais equilibrado nos horários cheios e pior nos vazios. Quem mede uma hora só conclui o que a hora mostrar.

# agora
## Antes dos exercícios: compare chaves com os seus dados
A escolha da chave costuma ser discutida de memória, em reunião. Ela cabe em uma consulta. A tabela abaixo é inventada, com 100 mil pagamentos em 25 dias, 40 agências e uma loja com 4% do total. A consulta testa cinco chaves candidatas em 256 fatias e 16 máquinas:

```sql rodar
create table pagamentos as
select i as id,
       case when i % 25 = 0 then 'loja' else 'c' || (i * 7919 % 5000) end as conta,
       'ag' || (i * 31 % 40) as agencia,
       case when i % 50 = 0 then 'devolvido' else 'pago' end as situacao,
       date '2026-12-01' + cast(i // 4000 as integer) as dia
from range(100000) t(i);

with candidatas as (
  unpivot (select cast(id as varchar) as id, conta, agencia, situacao, cast(dia as varchar) as dia from pagamentos)
  on id, conta, agencia, situacao, dia into name chave value valor
),
pesos as (
  select chave, valor, count(*) as n,
         cast('0x' || substr(md5(valor), 1, 8) as ubigint) % 256 % 16 as maquina
  from candidatas group by all
),
cargas as (select chave, maquina, sum(n) as carga from pesos group by all)
select chave,
       (select count(*) from pesos p where p.chave = c.chave) as valores,
       (select round(100 * max(n) / 100000, 1) from pesos p where p.chave = c.chave) as maior_pct,
       count(*) as maquinas_usadas,
       round(max(carga) / (100000 / 16), 2) as pior_sobre_media
from cargas c group by chave order by pior_sobre_media, chave;
```

Leia as três colunas do meio como as três propriedades da parte anterior. `situacao` tem dois valores e usa duas máquinas. `agencia` e `dia` têm dezenas de valores e deixam a pior máquina com mais que o dobro da média, porque poucos valores não preenchem 16 máquinas por igual. `conta` sofre com a loja. `id` equilibra quase perfeitamente, e seria uma escolha ruim: nenhuma pergunta do banco começa por ele, e o extrato consultaria as 16.

A consulta não vê duas coisas, e as duas decidem: quais transações tocam mais de um valor da chave, e quais perguntas chegam sem ela. Para isso é preciso o registro das consultas, que o Schism usa como entrada [@curino2010, seção 2].

## Exercícios
::: exercicio Resto em dois crescimentos
Um sistema usa a regra do resto com 6 máquinas. A equipe hesita entre ir para 9 ou para 12. Que fração muda em cada caso? Quanto disso é inevitável?
:::
::: solucao
Para 9, o mmc de 6 e 9 é 18, e ficam 6 em 18. Mudam 66,7%, e o piso é $(9-6)/9 = \text{33,3}\%$. Para 12, o mmc é 12, ficam 6 em 12, mudam 50% e o piso também é 50%. A frota de 12 move menos dados no total que a de 9, e sem desperdício. Se 12 máquinas forem caras demais, o argumento certo é trocar a regra, e não aceitar os 66,7%.
:::

::: exercicio Dimensionar as fatias e a mudança
São 30 TB, cópia a 100 MB/s por par de máquinas, janela de 15 minutos por fatia, frota de no máximo 60 e folga de arredondamento de 5%. Quantas fatias? Com 12 máquinas hoje, compare ir para 13, 18 e 24.
:::
::: solucao
```python rodar
DADOS, VELOCIDADE, JANELA = 30e12, 100e6, 15 * 60
MAIOR_FROTA, FOLGA = 60, 0.05
print("fatias pelo arredondamento:", round(MAIOR_FROTA / FOLGA))
print("fatias pela janela de cópia:", round(DADOS / (VELOCIDADE * JANELA)))
inteiro = DADOS / VELOCIDADE / 3600
for antes, depois in ((12, 13), (12, 18), (12, 24)):
    tempo = inteiro / min(antes, depois - antes) * (1 - antes / depois)
    metade = 1 / (1 / antes - 0.5 * (1 / antes - 1 / depois))
    print(f"{antes} para {depois}: {tempo:.1f} h, rende {metade:.1f} na metade")
```
O arredondamento manda: 1.200 fatias ou mais. Uma frota de 60 divide 1.200 exatamente, assim como 12, 15, 20, 24, 30 e 40, o que torna o número melhor que a potência de dois mais próxima. Acrescentar uma só máquina é a mudança mais lenta, porque um único par copia por vez. O modelo supõe carga uniforme e ignora o limite de rede da máquina nova.
:::

::: exercicio Dois tetos no mesmo sistema
A conta mais pedida tem 3% da carga. Consultas sem a chave são 2% do total. A frota tem 50 máquinas. Qual dos dois limites aperta primeiro? O que você consertaria antes?
:::
::: solucao
O teto da chave é $1/\text{0,03} \approx 33$ máquinas úteis. O das consultas largas, com 50 máquinas, é $50/(1 + \text{0,02} \times 49) \approx 25$. As consultas apertam primeiro. Reduzi-las a 0,2%, com uma cópia organizada para esse uso, leva o segundo número a $50/(1 + \text{0,002} \times 49) \approx \text{45,5}$, e aí a chave quente passa a mandar, com 33. Repartir a conta antes de tratar as consultas não mudaria nada visível. Os dois tetos são limites superiores separados; juntos, o sistema rende menos que o menor deles.
:::

::: exercicio Achar as chaves quentes sem contar todas
Contar pedidos por chave exige um contador por conta. Com $k$ contadores apenas, faça assim: chave já contada soma 1; havendo vaga, a chave nova entra com 1; sem vaga, ela toma o lugar da menor e continua a contagem dela, somando 1. Prove que o erro de cada estimativa é no máximo $m/k$ depois de $m$ pedidos, e que toda chave com mais de $m/k$ pedidos está na lista.
:::
::: solucao
Cada pedido soma exatamente 1 ao total dos contadores, então a soma deles é $m$. São $k$ contadores, logo o menor nunca passa de $m/k$. Uma chave que entra herda no máximo esse menor valor, e é daí que vem todo o excesso da estimativa: o erro para mais é de até $m/k$.

Falta a segunda parte. Primeiro, a estimativa de uma chave na lista nunca é menor que o número real. Quando ela é expulsa, seu contador era o menor; o menor valor da lista nunca diminui; e quando ela volta, herda ao menos aquele valor. Então o que ela já tinha acumulado está coberto. Pelo mesmo motivo, uma chave fora da lista tem número real de no máximo o menor valor atual, que é até $m/k$. Quem tem mais que isso não pode estar fora.

```python rodar
from collections import Counter
from random import Random


def mais_quentes(fluxo, vagas):
    conta = {}
    for chave in fluxo:
        if chave in conta or len(conta) < vagas:
            conta[chave] = conta.get(chave, 0) + 1
        else:
            menor = min(conta, key=lambda c: (conta[c], c))
            conta[chave] = conta.pop(menor) + 1
    return sorted(conta.items(), key=lambda par: (-par[1], par[0]))


def medir():
    chaves = [f"c{i}" for i in range(20_000)]
    pesos = [1 / (i + 1) for i in range(20_000)]
    fluxo = Random(14).choices(chaves, pesos, k=50_000)
    real = Counter(fluxo)
    print("erro máximo permitido:", len(fluxo) // 100)
    for chave, estimado in mais_quentes(fluxo, 100)[:4]:
        print(chave, "estimado", estimado, "real", real[chave])


medir()
```
Cem contadores acharam as quatro contas mais quentes entre 20 mil, com contagem exata neste sorteio. A garantia é bem mais fraca do que o resultado: erro de até 500. A tese de Taft sugere algoritmos dessa família para baratear o monitor do E-Store [@taft2017, p. 120].
:::

::: exercicio Trocar uma máquina por outra (nível de qualificação)
Uma regra dá a cada chave uma ordem aleatória uniforme de todas as máquinas possíveis e escolhe a primeira que estiver na frota. Prove que, ao passar da frota $A$ para a frota $B$, a fração esperada de chaves que **não** mudam é $\lvert A \cap B \rvert / \lvert A \cup B \rvert$. Use isso para avaliar a troca de 1 máquina entre 10. A regra é ótima?
:::
::: solucao
Olhe a primeira máquina $u$ da ordem da chave que pertence a $A \cup B$. Pela simetria, $u$ é uniforme em $A \cup B$. Se $u \in A \cap B$, ela é a primeira da ordem nas duas frotas, e a chave não muda. Se $u$ está só em $A$, a chave morava em $u$, que não existe em $B$: muda. Se $u$ está só em $B$, a chave vai para $u$, onde não podia estar: muda. Portanto a chance de ficar é exatamente a de $u$ cair na interseção. O enunciado é o teorema 4.4 de Karger e colegas [@karger1997, teorema 4.4]; a prova acima é da aula.

Ao trocar 1 de 10, a interseção tem 9 máquinas e a união 11. Ficam 9/11, e mudam 18,2%.

```python rodar
from hashlib import sha256


def numero(texto):
    return int.from_bytes(sha256(texto.encode()).digest()[:8])


def preferencia(chave, maquinas):
    return max(maquinas, key=lambda m: numero(f"{m}|{chave}"))


def medir():
    contas = [f"c{i}" for i in range(20_000)]
    antes, depois = list(range(10)), list(range(1, 11))
    muda = sum(preferencia(c, antes) != preferencia(c, depois) for c in contas)
    print(f"medido {muda / len(contas):.1%}, teorema {1 - 9 / 11:.1%}, tabela {1 / 10:.1%}")


medir()
```
O piso é 10%, porque a máquina nova precisa receber um décimo dos dados. A regra move quase o dobro: as chaves da que saiu se espalham por todas, e a que entrou toma um pouco de todas. Monotonicidade garante movimento mínimo quando só se acrescenta **ou** só se retira. Na substituição, a tabela ganha: copia-se da que sai para a que entra. Em um círculo, consegue-se o mesmo dando à substituta o nome da antiga, o argumento de Lamping e Veach sobre réplicas.
:::

::: exercicio Desenhar a mudança sob falha
A fatia 37 vai da máquina B para a E. Escreva o que acontece se E cai (a) durante a cópia, (b) entre a cerca e a troca, (c) logo depois da troca. Diga o que o sistema faz e o que o cliente vê.
:::
::: solucao
(a) Nada muda para o cliente. A cópia é descartada e recomeça em outra máquina. A tabela ainda aponta para B.

(b) É o caso delicado. B já recusa e E não abriu. A fatia fica sem dona, e quem grava recebe recusa com pedido de tentar de novo. Como a troca não foi registrada, o coordenador pode desfazer a cerca, com um número de versão **maior** que o anterior, e devolver a posse a B. Desfazer com o número antigo permitiria que uma ordem atrasada fizesse E abrir depois.

(c) E é a dona registrada e já pode ter aceitado gravações que B não tem. Voltar para B perderia essas gravações. Só há duas saídas: uma réplica de E assume, ou espera-se E voltar. Por isso cada fatia nova precisa ter suas réplicas prontas **antes** da troca, e por isso o caminho de volta que ferramentas como o Vitess oferecem depende de copiar as gravações novas também no sentido contrário. Escreva esse terceiro caso no plano; ele costuma faltar.
:::

## Um roteiro de pesquisa que cabe em seis semanas
**Pergunta.** A chave de divisão que equilibra a carga de hoje continua a melhor depois de meses de uso?

**Dados.** O registro de consultas de um sistema seu, com as chaves trocadas por códigos, em ao menos oito semanas. Sem acesso a um, registros públicos de cache, como os que Yang e colegas liberaram [@yang2020], servem para a parte de concentração, e não para a de transações.

**Método.** Escolha de 3 a 5 chaves candidatas olhando só a primeira semana. Para cada semana seguinte, calcule o desequilíbrio $\beta$, a fração de transações que cruzam partes e a de consultas sem a chave. Compare a ordem das candidatas entre semanas.

**Análise.** Declare antes qual diferença mudaria a decisão, por exemplo, $\beta$ 20% maior. Trate a semana como unidade: pedidos dentro da mesma semana são parecidos entre si, e contar cada um como observação independente produz certeza falsa.

**Ameaças.** Uma empresa não representa as outras. Oito semanas não pegam o fim do ano. E quem escreveu as consultas já conhecia o banco atual, o que favorece a chave em uso.

**Resultado útil mesmo que seja negativo.** Se a ordem não muda, você tem evidência para escolher com uma semana de dados.

# lembrar
## Círculo ou tabela: quem defende o quê, e em que condição
::: debate Regra calculada contra tabela guardada
**A favor da regra.** Karger e colegas partem de clientes que discordam sobre a frota, sem ninguém no centro [@karger1997]. Coluzzi e colegas mostram que a memória e o tempo dessas regras já são quase nada [@coluzzi2024]. O próprio DynamoDB usa um anel de hash entre os servidores que controlam a vazão, cujo estado é temporário e pode ser refeito [@elhemali2022, seção 4.2].

**A favor da tabela.** O Dynamo trocou posições sorteadas por pedaços fixos [@decandia2007, seção 6.2]. O Slicer rodou 18 meses com hash consistente sensível à carga e o abandonou: ao aliviar uma máquina, a carga retirada caía em lugares sorteados, e não na máquina fria [@adya2016, seções 4.4.4 e 4.5].

**A resposta da aula.** A regra ganha quando perder o lugar custa pouco, como em cache e contadores, ou quando não há coordenação possível. A tabela ganha quando o dado mora no lugar e alguém precisa *escolher* o que vai para onde. O argumento decisivo é o controle, e não a quantidade de dados movidos, que é quase igual nas duas.
:::

O Slicer deixa ainda uma medida do valor de olhar a carga em vez de confiar no sorteio: comparado a uma divisão estática simulada com os mesmos pedidos, a tarefa mais cheia do serviço mediano ficou 63% menos carregada [@adya2016, seção 5.1.2]. A comparação é contra um modelo, e os autores são os donos do sistema.

## O que ainda está em aberto
::: aberto Regras sem centro quando as máquinas discordam sobre as falhas
**De onde vem.** Coluzzi e colegas deixam como trabalho futuro manter a consistência total quando os nós não concordam sobre a *ordem* das remoções, e combinar o método com carga limitada [@coluzzi2024, seção 10].
**Como investigar.** Modele clientes que recebem as mesmas remoções em ordens diferentes e meça a dispersão de cada chave. Um verificador de modelos acha o menor contraexemplo.
**Ameaça.** Em sistemas com um serviço de tabela, a discordância dura segundos; a pergunta só importa onde esse serviço não existe.
:::

::: aberto Prever a mudança quando a carga se concentra
**De onde vem.** A tese de Taft aponta como próximo passo unir previsão e tratamento de chaves quentes, porque as fórmulas de tempo e capacidade supõem carga uniforme [@taft2017, p. 119]. Em 2022, o DynamoDB ainda relatava cargas que a divisão automática não resolve, como um item único muito pedido [@elhemali2022, seção 4.4].
**Como investigar.** Troque, na fórmula da capacidade útil, a fração de dados pela fração de *carga* e escolha a ordem das fatias para baixar o máximo o quanto antes. Compare com a ordem sorteada em registros reais.
**Ameaça.** A chave quente de ontem pode esfriar durante a cópia, e o plano perseguir o passado.
:::

::: aberto Uma camada de divisão que sirva a quase todos
**De onde vem.** Lee e colegas estudaram centenas de aplicações divididas no Facebook e perguntaram por que as camadas genéricas não eram adotadas. O resumo aponta duas barreiras principais: aplicações espalhadas pelo mundo e a disponibilidade durante eventos *planejados*, como atualizações, que acontecem cerca de mil vezes mais que as falhas. O sistema deles atendia por volta de 54% das aplicações divididas da empresa [@lee2021].
**Como investigar.** Repita a classificação em outra empresa: para cada aplicação dividida, registre o motivo de não usar a camada comum.
**Ameaça.** Uma empresa com uma só plataforma interna não representa quem monta o sistema com produtos de mercado.
:::

A escolha da chave também virou problema de aprendizado de máquina. Hilprecht e colegas treinam um agente que propõe divisões para bancos analíticos em nuvem e, segundo o resumo, superam métodos automáticos anteriores [@hilprecht2020]. O alcance declarado é a carga analítica. Em pagamentos, a decisão inclui transações entre contas e regras de negócio que não aparecem no tempo de resposta.

## O que faria esta aula mudar de resposta
A decisão das 256 fatias por conta se apoia em quatro fatos do Banco Alameda. Se um deles mudar, a resposta muda:

- **a conta deixa de ser a unidade das transações**. Se a maioria das operações passar a envolver grupos de contas, a chave deve ser o grupo;
- **a maior conta passa de $1/N$ da carga**. O teorema do teto diz que ela precisa ser repartida antes da próxima máquina;
- **o armazenamento fica fora das máquinas**. Mudar de dona vira passar uma permissão, e o piso de dados copiados deixa de valer;
- **uma máquina maior atende por mais dois anos**. A tese de Taft lista como pergunta aberta quando crescer para cima vence crescer para os lados, e indica que cargas com muitas transações entre partes tendem a favorecer a máquina maior [@taft2017, p. 122].

Dividir é uma das decisões mais caras de desfazer em um sistema de dados. A boa notícia é que a parte cara de desfazer é a primeira função, a que leva a chave ao pedaço. Escolha essa com cuidado, com muitos pedaços e com os seus números. A segunda foi feita para mudar toda semana.
