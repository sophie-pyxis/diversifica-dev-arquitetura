# ideia
## Fila e tópico são dois extremos da mesma regra
A aula curta separa fila e tópico por uma pergunta: os leitores fazem o mesmo trabalho? Essa pergunta tem uma forma mais geral, que cobre os dois e o que há entre eles.

::: definicao Grupo de assinantes
Um canal tem um conjunto de **grupos** $G$. Cada grupo tem um ou mais membros. A regra de entrega é: toda mensagem vai a **cada** grupo, e dentro do grupo vai a **um** membro.
:::

**Com um grupo só**, cheio de membros, você tem uma fila: cada mensagem, um trabalhador. Com vários grupos de um membro cada, você tem um tópico: cada mensagem, uma cópia por interessado. Com vários grupos de vários membros, você tem o caso mais comum em empresas: o estoque com três cópias do programa, a nota com duas, e os dois recebendo todos os pedidos.

Se chegam $m$ mensagens e nada falha, há $m \cdot |G|$ entregas. O número de membros não aparece na conta. Pôr mais um trabalhador em um grupo divide o trabalho; criar mais um grupo multiplica as entregas. São dois botões diferentes, e o erro da aula curta foi girar um achando que era o outro.

Essa regra está em norma. O MQTT 5.0, padrão da OASIS muito usado em dispositivos, define dois tipos de assinatura. Na comum, cada cliente recebe a própria cópia, e o texto avisa que ela não serve para dividir carga. Na **compartilhada**, a mensagem vai a uma só das sessões que a dividem, e o nome do grupo faz parte da assinatura [@mqtt5, seção 4.8]. No Kafka, cada partição de um tópico é lida por exatamente um consumidor de cada grupo por vez [@kafka44, seção The Consumer].

```svg alt="Um tópico no alto manda uma seta para três grupos. O grupo estoque tem três membros e só um recebe. O grupo nota tem dois membros e só um recebe. O grupo auditoria tem um membro, que recebe" legenda="Conte as setas acesas. Cada grupo recebe a mensagem p1 uma vez. Dentro do grupo, um membro só fica com ela. Mais membros não criam mais cópias."
<svg viewBox="0 0 400 270"><rect width="400" height="270" rx="12" fill="#0f1419"/>
<rect x="130" y="14" width="140" height="38" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="39" font-size="16" fill="#e6edf3" text-anchor="middle">tópico: p1</text>
<path d="M170 54 L74 92 M200 54 V92 M230 54 L326 92" stroke="#facc15" stroke-width="3" fill="none"/>
<rect x="14" y="94" width="118" height="160" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="73" y="116" font-size="15" fill="#6aaeff" text-anchor="middle">estoque</text>
<rect x="142" y="94" width="118" height="160" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="201" y="116" font-size="15" fill="#34d399" text-anchor="middle">nota</text>
<rect x="270" y="94" width="118" height="160" rx="10" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="329" y="116" font-size="15" fill="#f472b6" text-anchor="middle">auditoria</text>
<rect x="26" y="128" width="94" height="32" rx="6" fill="#facc15"/><text x="73" y="149" font-size="15" fill="#0f1419" text-anchor="middle">1 fica: p1</text>
<rect x="26" y="168" width="94" height="32" rx="6" fill="#0f1419" stroke="#a9b7c6"/><text x="73" y="189" font-size="15" fill="#a9b7c6" text-anchor="middle">2 livre</text>
<rect x="26" y="208" width="94" height="32" rx="6" fill="#0f1419" stroke="#a9b7c6"/><text x="73" y="229" font-size="15" fill="#a9b7c6" text-anchor="middle">3 livre</text>
<rect x="154" y="128" width="94" height="32" rx="6" fill="#0f1419" stroke="#a9b7c6"/><text x="201" y="149" font-size="15" fill="#a9b7c6" text-anchor="middle">1 livre</text>
<rect x="154" y="168" width="94" height="32" rx="6" fill="#facc15"/><text x="201" y="189" font-size="15" fill="#0f1419" text-anchor="middle">2 fica: p1</text>
<rect x="282" y="128" width="94" height="32" rx="6" fill="#facc15"/><text x="329" y="149" font-size="15" fill="#0f1419" text-anchor="middle">1 fica: p1</text></svg>
```

## Desacoplar tem três partes, e a fila entrega duas e meia
Eugster e colegas procuraram o que há de comum entre as muitas formas de publicar e assinar. Chegaram a três separações [@eugster2003, p. 115-116]:

- **No espaço.** Quem publica não guarda referência a quem assina nem sabe quantos são, e o contrário também vale.
- **No tempo.** As duas partes não precisam estar ativas ao mesmo tempo.
- **Na sincronização.** Quem publica não fica bloqueado, e quem assina pode ser avisado enquanto faz outra coisa.

A comparação deles traz um detalhe que quase sempre se perde. A fila separa no espaço e no tempo. Na sincronização, ela separa só o lado de quem produz: o consumidor puxa a mensagem e espera por ela [@eugster2003, p. 120-121]. Muitos produtos atuais avisam o consumidor em vez de esperar que ele pergunte, e a linha entre os dois ficou menos nítida. A tabela de 2003 descreve os sistemas de então. A pergunta por trás dela continua boa: **quem fica parado, e à espera de quê?**

Há uma quarta ligação que nenhuma das três separações corta: o significado. Se o estoque lê `quantidade` como caixas e a loja publica unidades, os dois estão desacoplados no espaço, no tempo e na sincronização, e errados juntos.

## Três jeitos de dizer o que interessa
Assinar é declarar interesse. A literatura distingue como essa declaração é feita [@eugster2003, p. 120-123].

| Forma | A pessoa assina | Quem classifica | Limite |
|---|---|---|---|
| Por tópico | Um nome, como `pedidos` | Quem publica, antes | Classificação fixa; interesse fino exige muitos tópicos |
| Por conteúdo | Uma condição, como `valor > 500` | O canal, a cada mensagem | Filtrar custa trabalho para o canal |
| Por tipo | Uma estrutura, como `PedidoPago` | O sistema de tipos | As partes precisam compartilhar os tipos |

O roteador da aula curta é a segunda forma feita à mão: a condição mora no roteador, e não na assinatura. O trabalho de Carzaniga e colegas com o serviço SIENA descreveu a tensão entre as duas: dar o máximo de expressão a quem assina sem sacrificar a escala da entrega [@carzaniga2001, p. 333-334].

## Uma história em três viradas
As filas cresceram em produtos que ofereciam garantias de transação, prazo e ordem. Os tópicos têm parentesco com a comunicação em grupo: assinar um tópico é como entrar em um grupo que recebe a mesma notícia [@eugster2003, p. 119-121]. O encontro dos dois aparece em produtos chamados de middleware orientado a mensagens. Um exemplo brasileiro é o Hermes, descrito por Calabria em um mestrado na UFPE. O resumo lista o que se pedia desses sistemas em 2004: volume, concorrência, garantia de entrega, tolerância a falhas, balanceamento de carga [@calabria2004].

A virada seguinte foi guardar a mensagem depois de lida. Em um registro que só cresce, ler não apaga: cada grupo guarda a posição em que parou. A documentação do Kafka explica o ganho: o estado de um consumidor em uma partição vira um número [@kafka44, seção The Consumer]. Dobbelaere e Esmaili comparam os dois modelos em detalhe: no RabbitMQ, a decisão de rota acontece no intermediário, e a mensagem termina em filas; no Kafka, ela vai para um registro em disco que muitos consumidores leem por posição [@dobbelaere2017, p. 1].

# imagine
## A senha do açougue esconde o cliente que volta
A analogia acerta no essencial: uma senha, um atendimento; um aviso, todos ouvem. Ela engana em dois pontos.

No açougue, se a balconista desmaia com a senha 32 na mão, todo mundo vê. Em uma fila, o sistema só percebe que ninguém confirmou, espera um prazo e chama a 32 de novo. Se a balconista só estava lenta, dois pedaços de carne são cortados.

E o alto-falante não guarda nada. Quem entrou na loja depois do aviso não o ouviu. Um tópico pode ser assim ou pode guardar mensagens para quem estava fora. Eugster e colegas observam que sistemas centralizados costumam guardar, e os distribuídos, em que o produtor envia direto a todos, em geral não [@eugster2003, p. 127]. Pergunte sempre: o assinante que ficou fora do ar por uma hora recebe o que perdeu?

# preveja
## A intuição de que "a fila mantém a ordem" falha com dois leitores
A fila entrega em ordem. As pessoas concluem que o trabalho termina em ordem. Entre a entrega e o fim há o tempo de processar, e ele varia.

Suponha dois trabalhadores. Um pega `p1`; o outro pega `p2` um tempo $d$ depois. Os tempos de trabalho são independentes e seguem a distribuição exponencial com média 1, uma suposição que facilita a conta. A chance de `p2` terminar primeiro é

$$ \Pr[S_1 > S_2 + d] = \int_0^\infty e^{-s} \, e^{-(s+d)} \, ds = \frac{e^{-d}}{2} $$

Se os dois começam juntos, a ordem se inverte em metade das vezes. Se `p2` começa um tempo médio depois, ainda se inverte em 18%.

```python rodar
import math
import random


def invertidas(d, n=40_000, semente=7):
    r = random.Random(semente)
    return sum(r.expovariate(1) > r.expovariate(1) + d for _ in range(n)) / n


for d in (0, 1, 3):
    print(f"atraso {d}: conta {math.exp(-d) / 2:.3f}, simulação {invertidas(d):.2f}")
```

Repare que nenhuma falha foi necessária. A inversão é o funcionamento normal de uma fila com dois leitores. O padrão MQTT reconhece isso: a garantia de tópico ordenado, que o servidor deve dar por padrão, vale para as assinaturas **não** compartilhadas [@mqtt5, seção 4.6].

## A intuição de que "mais leitores resolvem" falha por outro motivo
Quando um consumidor se atrasa, o reflexo é adicionar cópias. Em um tópico partido, uma partição é lida por um membro do grupo por vez. Com seis partições, o sétimo membro fica parado. E se todo o atraso está em uma partição, nem o segundo ajuda. A próxima parte mostra a conta que decide.

# rodar
## Juntar as filas encurta a espera; separar preserva a ordem
Você tem quatro trabalhadores. Pode pôr todos na mesma fila, ou dar a cada um a sua fila e distribuir as mensagens entre elas. A carga por trabalhador é igual nos dois casos. A espera não é.

O motivo cabe em uma frase: com filas separadas, uma pode ter gente esperando enquanto o trabalhador da outra está livre. Com fila única, isso não acontece. Smith e Whitt mostraram em 1981 que essa intuição era aceita por engenheiros de telefonia, que muitas vezes julgavam a prova trivial ou já publicada, e que não era o caso para os dois problemas básicos. Eles a demonstraram para modelos simples de bloqueio e de espera [@smith1981].

Para chegadas ao acaso e tempos de trabalho exponenciais, a fórmula de Erlang dá a espera média. Aqui, $c$ é o número de trabalhadores, $a$ é a carga total oferecida em trabalhadores ocupados e $\rho = a/c$:

$$ C(c, a) = \frac{\dfrac{a^c}{c!\,(1-\rho)}}{\displaystyle\sum_{k=0}^{c-1} \frac{a^k}{k!} + \frac{a^c}{c!\,(1-\rho)}} \qquad W_q = \frac{C(c,a)}{c\,(1-\rho)} $$

$C$ é a chance de chegar e ter de esperar. $W_q$ é a espera média, medida em tempos médios de trabalho.

```python rodar
from math import factorial


def espera(c, rho):
    a = c * rho
    topo = a**c / factorial(c) / (1 - rho)
    chance = topo / (sum(a**k / factorial(k) for k in range(c)) + topo)
    return chance / (c * (1 - rho))


for c in (1, 2, 4, 8):
    print(f"{c} na mesma fila: {espera(c, 0.8):.2f} | {c} filas separadas: {espera(1, 0.8):.2f}")
```

A 80% de ocupação, quatro trabalhadores em uma fila só fazem a mensagem esperar 0,75 de um tempo de trabalho. Com quatro filas, espera 4. Cinco vezes mais, com a mesma gente. O resultado depende das suposições: chegadas ao acaso e distribuição igual entre as filas. Se a distribuição for desigual, a separação fica ainda pior.

Então por que alguém separaria? Pela ordem. Se todas as mensagens de um cliente vão para a mesma fila, com um leitor, elas terminam em ordem. A partição do Kafka é essa troca, transformada em botão: mais partições, mais paralelismo; dentro de cada uma, ordem; entre elas, nenhuma promessa [@dobbelaere2017, p. 7]. O preço da ordem por chave é parte da espera que a fila única economizaria.

## A reserva antecipada desfaz a fila única sem avisar
A conta anterior supõe que cada trabalhador pega uma mensagem por vez. Na prática, o canal manda várias adiantadas, para não pagar uma ida à rede por mensagem. No RabbitMQ, esse número se chama *prefetch*: o máximo de entregas sem confirmação que um canal de consumo pode ter. A documentação avisa que aumentar o valor melhora o ritmo de entrega e também aumenta o que está entregue e ainda não processado [@rabbitconfirms].

As mensagens reservadas saíram da fila comum. Elas estão na fila particular de um trabalhador. Se cada uma leva 50 ms e a reserva é de 100, a última espera cerca de cinco segundos atrás das outras, mesmo que o colega ao lado esteja livre. Com reserva grande, a fila única se comporta como filas separadas, e você paga a espera sem ganhar a ordem.

```python rodar
def fim(reserva, trabalhos, trabalhadores=2):
    livre = [0] * trabalhadores
    for i in range(0, len(trabalhos), reserva):
        quem = livre.index(min(livre))
        livre[quem] += sum(trabalhos[i : i + reserva])
    return max(livre)


trabalhos = [900, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50, 50]
for reserva in (1, 3, 6):
    print(f"reserva {reserva}: termina em {fim(reserva, trabalhos)} ms")
```

A primeira mensagem é lenta, e as que foram reservadas junto com ela ficam presas. É uma simplificação: a reserva real se repõe a cada confirmação, e aqui ela vai em blocos. O efeito tem a mesma direção. Trabalho curto e parecido pede reserva maior. Trabalho longo ou irregular pede reserva pequena, às vezes de um.

## O cliente grande decide o teto
Quando a ordem é por chave, as mensagens de uma chave não se dividem. Isso dá um limite que nenhuma máquina extra supera.

::: teorema Teto do paralelismo por chave
Suponha que cada mensagem tenha uma chave, que as mensagens de uma mesma chave sejam processadas uma por vez e que todas tenham o mesmo custo. Se a chave mais frequente tem uma fração $p_{\max}$ das mensagens, então, com qualquer número de trabalhadores, o ganho sobre um trabalhador só é no máximo $1 / p_{\max}$.
:::

::: demonstracao
Seja $N$ o número de mensagens e $s$ o custo de cada uma. Um trabalhador leva $Ns$. A chave mais frequente tem $N p_{\max}$ mensagens, processadas em sequência, o que leva ao menos $N p_{\max} s$. O trabalho todo não termina antes disso. O ganho é no máximo $Ns / (N p_{\max} s) = 1/p_{\max}$.
:::

**Se um cliente concentra 25% dos pedidos**, o ganho para em quatro vezes. Com 6 ou com 60 partições. O teorema lembra a lei de Amdahl, com a chave grande no papel da parte que não se divide. Ele também aponta a saída: escolher uma chave mais fina. Talvez a ordem precise valer por pedido, e não por cliente.

O problema da distribuição desigual é real e recente. A estratégia comum dá a cada consumidor o mesmo **número** de partições. Se as partições recebem em ritmos diferentes, isso não divide o trabalho. Pior: acrescentar um consumidor pode aumentar a carga do mais ocupado, porque muda quem fica junto com quem.

```python rodar
ritmos = [9, 1, 8, 1, 7, 1, 6, 1]


def por_numero(k):
    carga = [0] * k
    for i, ritmo in enumerate(ritmos):
        carga[i % k] += ritmo
    return max(carga)


def por_ritmo(k):
    carga = [0] * k
    for ritmo in sorted(ritmos, reverse=True):
        carga[carga.index(min(carga))] += ritmo
    return max(carga)


for k in range(3, 9):
    print(
        f"{k} consumidores: o mais ocupado leva {por_numero(k):>2} por número, {por_ritmo(k):>2} por ritmo"
    )
```

De cinco para seis consumidores, a divisão por número **piora**, de 10 para 15. A divisão por ritmo entrega primeiro a partição mais pesada ao consumidor mais livre. Com quatro consumidores, ela já chega ao piso, que é a partição de ritmo 9: nenhuma divisão passa dele, porque uma partição tem um leitor.

Landau e colegas trataram o caso com ritmos que mudam no tempo. É um problema de empacotar itens de tamanho variável, com um segundo custo: enquanto uma partição muda de consumidor, ninguém a lê, e o atraso dela cresce com o ritmo [@landau2024, p. 4-5]. No cenário deles, com 32 partições, a proposta usou 15 consumidores em média e teve percentil 90 da latência de 4,52 s. A divisão por número, com os mesmos 15, teve 217 s, e aumentar o grupo não melhorava de modo confiável [@landau2024, p. 11-12].

Leia esses números com cuidado. O resumo do artigo não conta que as latências saem de um **modelo de cálculo** alimentado por ritmos gerados, com pausa de 5 s por mudança; o texto completo conta [@landau2024, p. 10-11]. A parte medida em produção foi o tempo de reação do sistema. A direção é a mesma do programa acima: contar partições não é contar trabalho.

## Duas escolhas valem quase tanto quanto saber tudo
Entre a fila única e as filas separadas há um meio-termo barato. Quem envia sorteia **duas** filas e põe a mensagem na menor.

Mitzenmacher estudou esse modelo com chegadas ao acaso e tempos exponenciais de média 1, com carga $\lambda < 1$ por servidor. Quando o número de servidores cresce, o tempo esperado no sistema com $d \ge 2$ escolhas fica limitado por

$$ T_d = \sum_{i=1}^{\infty} \lambda^{\frac{d^i - d}{d - 1}} \qquad \text{contra} \qquad T_1 = \frac{1}{1 - \lambda} $$

com um erro que some conforme os servidores aumentam [@mitzenmacher2001, p. 1094-1095]. O expoente cresce de modo exponencial, e a soma acaba depressa.

```python rodar
def tempo(carga, d, termos=12):
    if d == 1:
        return 1 / (1 - carga)
    return sum(carga ** ((d**i - d) // (d - 1)) for i in range(1, termos))


for carga in (0.5, 0.9, 0.99):
    print(
        f"carga {carga:.0%}: "
        + ", ".join(f"{d} escolha(s) {tempo(carga, d):.2f}" for d in (1, 2, 3))
    )
```

A 99% de carga, a segunda escolha derruba o tempo de 100 para 5,4. A terceira quase não ajuda. O resultado compara filas **sorteadas** com filas escolhidas entre duas. A fila única continua sendo o melhor caso; o ganho aqui é não precisar de um ponto central que conheça todas.

Dá para usar isso com chaves? Não diretamente: se a mesma chave pode ir a duas filas, a ordem dela se perde. Nasir e colegas aceitaram essa perda onde a ordem não importa. Cada chave tem duas casas fixas, e cada mensagem vai para a mais vazia no momento. O estado da chave fica dividido em dois, e um agregador junta os pedaços [@nasir2015, p. 2, 4].

```python rodar
import random


def espalhar(duas_casas, trabalhadores=10, n=50_000):
    r = random.Random(5)
    casas = [r.sample(range(trabalhadores), 2) for _ in range(1000)]
    pesos = [1 / (k + 1) for k in range(1000)]
    carga = [0] * trabalhadores
    for chave in r.choices(range(1000), pesos, k=n):
        a, b = casas[chave]
        carga[b if duas_casas and carga[b] < carga[a] else a] += 1
    return max(carga) / (n / trabalhadores)


print(f"uma casa por chave: o mais ocupado leva {espalhar(False):.2f} vezes a média")
print(f"duas casas por chave: {espalhar(True):.2f} vezes a média")
```

As chaves seguem uma popularidade desigual, com a mais comum em 13% das mensagens. Em um sistema real de fluxo, os autores relatam até 60% mais vazão e até 45% menos latência que a divisão por chave [@nasir2015, p. 1-2]. A regra para levar: se a operação é uma contagem ou soma, a chave pode ter duas casas, e a aula [aula:tradutor] mostra como juntar os pedaços. Se a operação depende da ordem, uma casa só, e o teto da chave grande continua.

# linhas
## O roteador é uma partição do mundo, e dá para conferir
Um roteador por conteúdo é uma lista de regras. Cada regra $R_i$ é o conjunto de mensagens que ela aceita. Para que toda mensagem tenha exatamente um destino, os conjuntos precisam cumprir duas condições:

$$ \bigcup_i R_i = M \quad \text{(nada fica de fora)} \qquad R_i \cap R_j = \varnothing \ \text{ para } i \neq j \quad \text{(nada vai a dois lugares)} $$

Falha na primeira é mensagem sem rota. Falha na segunda depende da implementação: se as regras são testadas em ordem, ganha a primeira, e a ordem do arquivo vira regra de negócio escondida; se todas são testadas, a mensagem sai em dobro.

Quando os campos têm poucos valores, você pode conferir todas as combinações antes de publicar o roteador.

```python rodar
from itertools import product

regras = {
    "envio": lambda formato, pais, urgente: formato == "digital",
    "separação": lambda formato, pais, urgente: formato == "impresso" and pais == "BR",
    "expresso": lambda formato, pais, urgente: formato == "impresso" and urgente,
}


def conferir():
    for caso in product(["digital", "impresso"], ["BR", "PT"], [False, True]):
        aceitam = [nome for nome, regra in regras.items() if regra(*caso)]
        if len(aceitam) != 1:
            print(caso, "->", aceitam or "SEM ROTA")


conferir()
```

Duas falhas em oito casos, em um roteador com três regras que pareciam razoáveis. O impresso urgente no Brasil cai em duas regras. O impresso para Portugal sem urgência não cai em nenhuma. O canal `sem rota` da aula curta recolhe o segundo caso em produção. A conferência o encontra antes.

Com campos numéricos, você testa as fronteiras: 499, 500 e 501 para uma regra em 500. Com texto livre, não há lista completa, e a regra de reserva é obrigatória.

## Filtrar para milhões de assinantes é um problema de estrutura de dados
O jeito direto de encontrar quem quer uma mensagem é testar todas as assinaturas. O custo cresce com o número delas. Aguilera e colegas provaram em 1999 que, para condições redutíveis a conjunções de testes elementares, o tempo esperado pode crescer menos que linearmente com o número de assinaturas, com espaço linear [@aguilera1999]. A ideia é organizar os testes em árvore, para que assinaturas parecidas compartilhem perguntas. Fabret e colegas foram pela engenharia: combinando estruturas de dados e uso cuidadoso da memória rápida, relataram 600 eventos por segundo com 6 milhões de assinaturas em uma carga típica [@fabret2001].

Kulik, em um doutorado no MIT, atacou o mesmo ponto por outro lado: calcular antes as relações entre os assuntos e entregar o resultado aos roteadores da rede. O resumo conta que a velocidade de processamento superou a de um sistema por conteúdo de referência, e apresenta esse preparo como o que distingue a proposta [@kulik2004].

Os três trabalhos discordam sobre onde pôr o esforço, e cada um tem sua condição. Se as assinaturas mudam pouco e as mensagens chegam muito, preparar antes compensa. Se as assinaturas mudam a toda hora, o preparo envelhece. Em uma empresa com vinte assinantes, nada disso importa: teste os vinte. A lição para o seu desenho é outra: **filtro no canal economiza rede e gasta processador do canal; filtro no assinante faz o contrário**. Escolha onde sobra.

## Uma assinatura pode dispensar outra
Com vários servidores, há um segundo problema: até onde uma assinatura precisa viajar? O SIENA responde com uma relação entre filtros.

::: definicao Cobertura
O filtro $f_1$ **cobre** $f_2$ quando toda mensagem aceita por $f_2$ também é aceita por $f_1$ [@carzaniga2001, p. 343].
:::

::: teorema Poda de assinaturas
Um servidor já encaminhou o filtro $f_1$ a um vizinho. Se $f_1$ cobre $f_2$, encaminhar $f_2$ ao mesmo vizinho não muda as mensagens que ele devolve.
:::

::: demonstracao
O vizinho devolve toda mensagem aceita por algum filtro recebido. Com $f_1$ e $f_2$, devolve as aceitas por $f_1$ ou por $f_2$. Como as aceitas por $f_2$ estão entre as aceitas por $f_1$, a união é o conjunto de $f_1$. O servidor de cá recebe tudo de que precisa e aplica $f_2$ localmente para o assinante dele.
:::

**`valor > 0` cobre `valor > 500`.** Se uma filial já assina o primeiro, o segundo não precisa sair do prédio. O SIENA usa isso para podar os caminhos por onde as assinaturas se espalham [@carzaniga2001, p. 351]. A volta é delicada: quando o filtro amplo é cancelado, os estreitos que ele dispensava precisam ser encaminhados. Quem guarda só "o que já enviei" perde assinantes no cancelamento.

O mesmo estudo simulou formas de ligar os servidores. O servidor central saiu caro em quase todos os cenários. A hierarquia ia bem com poucos produtores e poucos assinantes, e perdia vantagem conforme cresciam, porque toda notificação sobe até a raiz, haja ou não interessados do outro lado. A rede entre pares, com encaminhamento de assinaturas, foi a mais previsível [@carzaniga2001, p. 369-371]. São simulações de 2001, para redes do tamanho da internet. O raciocínio serve a uma empresa com filiais: evite que toda mensagem passe pela matriz.

## Quantos assuntos criar: a conta do que se joga fora
Um tópico só, `eventos`, se acha depressa e custa caro para ler. Um tópico para cada combinação de campos é barato de ler e impossível de administrar. Entre os dois há uma conta. Eugster e colegas descrevem a escolha: sem filtro por conteúdo, o assinante descarta o que não interessa, ou os tópicos precisam ser divididos [@eugster2003, p. 123].

Chame de $s_j$ a fração das mensagens do tópico que interessa ao assinante $j$. De tudo que o canal entrega a ele, $1 - s_j$ é desperdício. Para $m$ mensagens e $k$ assinantes, as entregas inúteis são

$$ D = m \sum_{j=1}^{k} (1 - s_j) $$

Se dez sistemas assinam `eventos` e cada um usa 10% dele, são 9 entregas inúteis por mensagem publicada. Dividir em dez tópicos zera o desperdício e cria dez itens com dono, esquema, retenção e permissão. Três perguntas ajudam a parar no meio:

1. **Quem lê um lê o outro?** Se sim, junte. A ordem entre eles também se preserva.
2. **Precisam de ordem entre si?** `PedidoCriado` e `PedidoCancelado` do mesmo pedido precisam. Em tópicos separados, o cancelamento pode ser lido antes.
3. **Têm o mesmo dono e a mesma permissão?** Um evento com CPF no meio de eventos públicos obriga o tópico inteiro a seguir a regra mais dura.

A segunda pergunta costuma vencer as outras. Separar por tipo de evento parece organizado e destrói a única ordem que o canal dava.

## Mudar o número de partições embaralha as chaves
A chave escolhe a partição por uma conta como `hash(chave) % partições`. O resto da divisão muda quando o divisor muda. De 6 para 8 partições, quantas chaves ficam no lugar?

::: teorema Chaves que ficam
Se o valor $h$ de cada chave é uniforme e se passa de $P$ para $Q$ partições, com $P < Q$, a fração de chaves que mantêm a partição é $P / \text{mmc}(P, Q)$.
:::

::: demonstracao
Uma chave fica se $h \bmod P = h \bmod Q$. Chame de $r$ esse valor comum: $r < P$, e tanto $P$ quanto $Q$ dividem $h - r$. Logo o mínimo múltiplo comum $L$ divide $h - r$, e $h \bmod L = r < P$, pois $r < P \le L$. A volta é direta: se $h \bmod L = r < P$, os dois restos são $r$. Dos $L$ restos possíveis, $P$ servem.
:::

```python rodar
import zlib
from math import lcm


def ficam(p, q, n=20_000):
    valores = [zlib.crc32(f"cliente-{i}".encode()) for i in range(n)]
    return sum(v % p == v % q for v in valores) / n


for p, q in ((6, 8), (6, 12), (6, 7)):
    print(f"de {p} para {q}: teoria {p / lcm(p, q):.0%}, medido {ficam(p, q):.0%}")
```

De 6 para 8, três em cada quatro clientes mudam de partição. As mensagens antigas do cliente ficam na partição velha, e as novas vão para outra, lida por outro membro. Durante a transição, a ordem daquele cliente não está garantida. Dobrar perde menos, metade, e ainda perde. O remédio é esvaziar antes de mudar, ou criar um tópico novo e migrar. A aula [aula:shard] mostra esquemas que movem menos chaves.

## Ordenar no canal ou ordenar no dado
Em 1993, Cheriton e Skeen criticaram os sistemas que ofereciam ordem causal ou total na camada de comunicação. Eles listaram quatro limites, e cada um tem um equivalente nas filas de hoje [@cheriton1993, p. 46-48].

1. **O canal não vê tudo.** Uma fábrica recebe "comece o lote A" e logo "pare o lote A". Os dois pedidos passam por servidores diferentes, que usam o mesmo banco. O banco ordenou os pedidos; o canal não sabe disso, e pode entregar "pare" antes de "comece". O banco é um canal escondido.
2. **O canal ordena mensagens, e não grupos.** Uma mudança que ocupa três mensagens precisa de trava ou transação. Quando elas existem, a ordem do canal deixa de ser necessária.
3. **O canal não conhece a regra.** Restrições do negócio costumam ser mais fortes que "chegou antes".
4. **O canal cobra de todos.** Ele atrasa mensagens que só *poderiam* depender uma da outra.

O remédio deles para a fábrica é um número de versão no registro do lote. Com ele, quem recebe ordena sozinho, e a ordem do canal vira dispensável [@cheriton1993, p. 47]. É a aplicação do princípio fim a fim, de Saltzer, Reed e Clark. Sobre confirmação, eles dizem o que toda equipe de filas acaba aprendendo: saber que a mensagem chegou importa pouco; o que a aplicação quer saber é se o destino **agiu**. E mesmo uma rede que elimina duplicatas não ajuda se a própria aplicação envia o pedido de novo, porque para a rede são duas mensagens diferentes [@saltzer1984, p. 5-6].

O artigo de 1993 gerou uma disputa conhecida, e a posição oposta também tem razão. Quando todos os fatos sobre uma chave passam pelo mesmo canal, a ordem por partição é barata e evita código em cada consumidor. A regra prática junta as duas: use a ordem do canal para reduzir o número de casos, e a versão no dado para garantir a correção.

## Uma garantia é uma frase com hipóteses
"Ao menos uma vez" e "em ordem" só querem dizer algo com a parte de baixo da frase. A tabela completa duas promessas com o que elas supõem.

| Promessa | Vale enquanto | Deixa de valer quando |
|---|---|---|
| Uma vez, na ordem de quem enviou [@oki1993, p. 61] | Ninguém cai e a rede não se parte por muito tempo | Há queda: passa a ser no máximo uma vez |
| Em ordem na partição [@dobbelaere2017, p. 11] | O produtor tem um só pedido em aberto por vez | Há vários em aberto e um falha e é repetido |
| O intermediário confirmou [@dobbelaere2017, p. 10-11] | A confirmação espera a gravação ou as réplicas | Configuração confirma antes, e a máquina perde energia |
| Em ordem no tópico [@mqtt5, seção 4.6] | A assinatura não é compartilhada | O grupo tem dois membros |

As duas linhas do meio descrevem as versões estudadas em 2017. Produtos mudam o padrão, e produtores idempotentes afrouxam a segunda. A forma da pergunta não muda: **peça sempre a segunda e a terceira colunas**.

Há um caso que surpreende. No RabbitMQ daquele estudo, uma mensagem que não combina com nenhuma fila também é **confirmada**: o intermediário verificou que ela não tem destino e deu o trabalho por encerrado [@dobbelaere2017, p. 10]. O produtor recebe um sinal verde por uma mensagem que ninguém lerá. O `sem rota` da aula curta existe para isso, e o produto oferece um desvio equivalente, que precisa ser configurado.

# quebre
## O grupo errado é um defeito sem mensagem de erro
Na aula curta, estoque e nota leram a mesma fila e cada um perdeu metade. Em produção, o caminho até esse defeito é curto: alguém copia o arquivo de configuração do estoque para criar a nota e esquece de mudar o nome do grupo. Nada falha. O atraso até **diminui**, porque há mais leitores.

Três sinais ajudam a achar.

1. **O atraso cai quando um sistema novo entra.** Sistemas independentes não deveriam aliviar uns aos outros.
2. **A contagem não fecha.** Com $m$ mensagens publicadas, cada grupo deve confirmar $m$ mensagens distintas. Compare por dia e por grupo.
3. **A falta tem padrão.** Os pedidos perdidos são todos de certas partições.

A segunda verificação cabe em uma consulta. Ela compara o que cada sistema **deveria** ter com o que tem, e por isso não depende do canal estar certo.

```sql rodar
create table pedido as select * from (values ('p1'), ('p2'), ('p3'), ('p4')) t(id);
create table efeito as select * from (values
  ('estoque', 'p1'), ('estoque', 'p3'), ('nota', 'p2'), ('nota', 'p4'), ('nota', 'p4')) t(sistema, id);
create table esperado as select * from (values ('estoque'), ('nota')) t(sistema);

select e.sistema,
       count(distinct p.id) as publicados,
       count(distinct f.id) as aplicados,
       count(f.id) - count(distinct f.id) as repetidos
from esperado e cross join pedido p
left join efeito f on f.sistema = e.sistema and f.id = p.id
group by e.sistema order by e.sistema;
```

A lista de sistemas esperados vem de fora, de um cadastro. Se ela viesse da própria tabela de efeitos, um sistema que não recebeu nada sumiria do relatório.

## Copiar para várias filas à mão abre uma janela de falha
Sem tópico, uma equipe pode escrever a cópia ela mesma: para cada interessado, envie à fila dele. Se o programa cai depois da primeira fila e antes da segunda, o estoque baixou e a nota nunca saberá. Repetir tudo conserta a nota e duplica o estoque.

Com um tópico, a loja faz **uma** gravação, e o canal cuida das cópias. A janela não desapareceu do mundo: ela mudou para dentro do canal, que foi feito para retomar de onde parou. Restou a outra janela, entre o banco da loja e o tópico, assunto da aula [aula:duplaescrita].

O roteador tem uma janela parecida. Ele lê de um canal, grava em outro e confirma o primeiro. Se confirmar antes de gravar, uma queda perde a mensagem. Se gravar antes de confirmar, uma queda a repete. Escolha repetir, e faça o destino aguentar.

## O desacoplamento no tempo tem prazo de validade
"O assinante pode ficar fora do ar" é verdade até a retenção acabar. Seja $R$ o tempo que o canal guarda as mensagens, $\lambda$ o ritmo de chegada e $\mu > \lambda$ o ritmo em que o assinante processa. Se ele fica parado por um tempo $T$, volta com $\lambda T$ mensagens de atraso e precisa de

$$ T_{\text{recuperar}} = \frac{\lambda T}{\mu - \lambda} $$

para alcançar o presente. O perigo está no denominador. Com $\mu$ 10% acima de $\lambda$, uma parada de um fim de semana de 48 horas leva 480 horas, 20 dias, para ser recuperada. Nesse período, a mensagem mais antiga ainda não lida tem idade próxima de $T$ e vai diminuindo; por isso a perda acontece se $T > R$, e não por causa da recuperação lenta. O que a recuperação lenta tira é a folga: durante esses 20 dias, uma segunda parada soma atraso à primeira.

Dimensione, então, duas coisas. A retenção, pela parada mais longa que você aceita, com margem. E a sobra de capacidade, pelo tempo de recuperação que o negócio aguenta. Wendt, em um mestrado na Unisinos, estudou aumentar e diminuir automaticamente a capacidade do intermediário na nuvem. O resumo relata redução de até 81,2% no tempo de tratar uma carga e vazão de 54,95 para 235,29 mensagens por segundo em um dos ambientes [@wendt2017]. É outra peça do problema: ela alarga o canal, e não o consumidor lento.

## O tópico que virou banco, contrato e barramento
Três usos corroem a separação que o tópico prometia.

- **O publicador que olha para trás.** A loja publica o pedido e espera um evento de resposta do estoque antes de mostrar a tela. Voltou o acoplamento no tempo, agora mais difícil de ver. Se precisa da resposta, chame.
- **O campo que só um assinante usa.** A nota pede um campo novo, a loja o põe no evento de todos. Depois ninguém sabe quem depende dele. Laigner e colegas encontraram dúvidas recorrentes sobre modelar eventos e sobre cargas grandes demais [@laigner2024, p. 27, 30].
- **O roteador com consulta ao banco.** A rota passa a depender do estado do banco no momento em que a mensagem passou. A mesma mensagem, reprocessada amanhã, vai a outro lugar. O roteador deixou de ser uma função da mensagem, e o reprocessamento deixou de ser confiável.

## O assinante que ninguém convidou
Um tópico deixa quem publica livre de conhecer quem lê. A obrigação com essas pessoas não some junto. Comece pelo exercício, antes da história. A cena é composta e fictícia, com números inventados.

O serviço de meteorologia de uma cidade publica `leitura_de_chuva`: 48 pluviômetros, uma mensagem por minuto cada um. São 69.120 mensagens por dia. Celina, que cuida do tópico, recebeu ordem de cortar custo, e uma leitura a cada dez minutos reduziria tudo a 6.912. O cadastro mostra cinco assinantes. A contagem de grupos que leem mostra nove.

::: exercicio Escreva para quem você não conhece
Escreva o aviso de mudança que Celina manda aos cinco cadastrados e publica no mural da prefeitura para os quatro desconhecidos. Até seis frases.
:::
::: solucao
Uma versão: "A partir de 3 de maio, `leitura_de_chuva` passará de uma leitura por minuto para uma a cada dez minutos, para reduzir custo. Quem usa a média do dia não deve notar. Quem decide algo **durante** a chuva pode ser prejudicado, e é essa pessoa que eu mais preciso encontrar. Há quatro programas lendo o tópico sem cadastro, e não há problema em aparecer agora. Responda até 12 de abril dizendo o que o seu programa decide e quantos minutos ele aguenta esperar. Se isso machucar alguém, a mudança espera."

**Correção, de 0 a 5.** Diz o que muda, quando e por quê (1). Descreve o uso que será prejudicado, para que a pessoa se reconheça (2). Tira o medo de quem está sem cadastro (1). Pede um dado que muda a decisão, com prazo (1). "Favor verificar impactos" vale zero: transfere o trabalho e não ajuda ninguém a saber se é com ele.
:::

### Quem respondeu
Ismael, da secretaria de transportes, escreveu no mesmo dia. O programa dele lê seis pluviômetros perto de três passagens subterrâneas. Se a chuva aperta, ele manda as peruas escolares por outro caminho. A água sobe ali em cerca de oito minutos. Com uma leitura a cada dez, o aviso pode chegar depois da água.

Por que ele nunca se cadastrou? Porque tentou. O formulário pedia três assinaturas, e a última levou seis semanas. As aulas começavam em duas. Ele tinha uma credencial de outro projeto, o tópico estava aberto, e o programa funcionou. Depois disso, aparecer significava confessar.

Lourival, que administra a plataforma, criou o formulário por um motivo bom: um ano antes, um tópico com endereço de moradores tinha sido lido por quem não devia. Ele aplicou a mesma regra a tudo, da chuva ao CPF. Nenhum dos três agiu mal. O resultado foi uma decisão sobre crianças apoiada em um assinante que oficialmente não existia.

### Por que quem consome demora a falar
Cleidson de Souza e colegas acompanharam por 11 semanas um projeto de software com 57 pessoas em cinco times. As interfaces entre os times faziam o que se espera delas: cada um trabalhava sem esperar pelo outro. O efeito colateral foi perder o outro de vista. Havia quem publicasse uma interface sem saber quem a consumia, e mudanças que não chegavam a quem dependia delas. E havia consumidores que evitavam perguntar, para não parecer que pressionavam [@desouza2004, p. 2-3 e 5-6 do PDF].

Era uma empresa só, com chamadas entre programas, e não tópicos. Em um tópico, a aula supõe que o efeito seja mais forte, porque o anonimato é o próprio recurso. O estudo não mediu isso.

### Três caminhos, e o que cada um tira de alguém
- **Desligar por uma hora e ver quem reclama.** Acha todos depressa. Aqui, poderia achar uma perua dentro da água. Só serve onde a falta não machuca.
- **Manter tudo por minuto.** Ninguém se fere, e Celina explica sozinha por que não cortou o custo.
- **Seis pluviômetros por minuto e 42 a cada dez.** São 14.688 mensagens por dia, 79% a menos, e não 90%. Celina fica abaixo da meta e com dois ritmos para manter.

Escolhem o terceiro. O cadastro muda junto. Para tópicos sem dado pessoal, vira um registro de três linhas, sem aprovação: quem lê, o que decide, quem chamar. Em troca, só quem está registrado tem a garantia de 30 dias de aviso. Lourival perde o portão que o protegia, e pergunta com razão quem responderá se um tópico for classificado errado. A resposta fica escrita: quem o publica. É mais uma tarefa para Celina, que tinha começado a semana querendo cortar uma.

**Um degrau acima.** Uma principal compara, todo mês, a lista de cadastrados com a de grupos que leem de verdade, e trata a diferença como medida do **cadastro**, e não da disciplina alheia. Uma diretora nota que pediu corte de custo e controle de acesso a duas pessoas, em meses diferentes, e não perguntou a nenhuma o que a outra regra faria. Ismael contornou um processo que ela aprovou.

## O que as comparações de produtos medem
Dobbelaere e Esmaili publicaram uma das comparações mais citadas entre Kafka e RabbitMQ. O texto mostra boa prática: define critérios antes, separa análise e medida, e avisa que a tabela de decisão simplifica demais o problema [@dobbelaere2017, p. 23]. Uma lição sobrevive aos números. No Kafka testado, a vazão subiu com as partições até um ponto e depois caiu; naquele servidor, o pico foi perto de 200 [@dobbelaere2017, p. 17]. Tudo rodou em uma máquina só, por 60 segundos por teste [@dobbelaere2017, p. 13]. O pico será outro na sua, e existe. Ele também mostra o limite do gênero. É de 2017, e os dois produtos mudaram. Naquele retrato, um consumidor por partição era a regra no Kafka. A documentação atual traz os grupos de compartilhamento: vários consumidores leem a mesma partição, cada registro é confirmado sozinho e as tentativas são contadas [@kafka44, seção The Share Consumer]. A diferença "Kafka é registro, RabbitMQ é fila" ficou mais fraca. Decida pela semântica que você precisa e confira na documentação da versão que vai usar.

# agora
## Do grupo ao teto
::: exercicio Quantas entregas?
Um tópico recebe 1.000 pedidos. O estoque tem 3 cópias em um grupo, a nota tem 2 em outro e a auditoria tem 1. Quantas entregas acontecem, sem falhas? E se a nota passar a ter 5 cópias?
:::
::: solucao
São três grupos, logo 3.000 entregas. Com 5 cópias da nota, continuam 3.000. O número de membros não entra na conta. O que muda é quantos pedidos cada cópia da nota recebe: de 500 para 200, em média.
:::

::: exercicio Fila, tópico ou chamada?
Escolha para cada caso: (a) gerar miniaturas de fotos enviadas; (b) avisar que um cliente mudou de endereço; (c) confirmar se há saldo antes de liberar a catraca.
:::
::: solucao
(a) Fila: as cópias do gerador são intercambiáveis. (b) Tópico: cobrança, entrega e cadastro fazem coisas diferentes com o mesmo fato. (c) Chamada direta: a pessoa está parada na catraca, e a resposta decide o próximo passo.
:::

::: exercicio O sétimo consumidor
Um tópico tem 6 partições e um grupo com 6 consumidores, todos com atraso crescente. Alguém propõe subir para 12 consumidores. O que acontece? E se forem 12 partições e 12 consumidores, com 30% das mensagens de um só cliente e ordem por cliente?
:::
::: solucao
Com 6 partições, seis dos doze ficam parados, porque cada partição tem um leitor por grupo. O atraso não muda. Com 12 e 12, o teto é $1/0{,}30 \approx 3{,}3$ vezes a vazão de um consumidor, por causa do cliente grande. As outras partições se recuperam, e a dele não. Antes de adicionar partições, meça o atraso de cada uma. Se é uma só, o caminho é uma chave mais fina, ou um processamento mais barato.

Lembre ainda que mudar de 6 para 12 partições mantém no lugar metade das chaves. A outra metade perde a garantia de ordem durante a transição.
:::

::: exercicio Quem cobre quem?
Uma filial assina: (a) `valor > 100`; (b) `valor > 500 e pais = BR`; (c) `pais = BR`; (d) `valor > 50`. Quais filtros precisam ir à matriz? O que acontece quando (d) é cancelado?
:::
::: solucao
(d) cobre (a), porque quem passa de 100 passa de 50. (d) também cobre (b), que exige mais de 500. (c) cobre (b) por outro caminho. (c) e (d) não se cobrem: um pedido de 10 no Brasil só entra em (c), e um de 80 em Portugal só entra em (d). Vão (c) e (d).

Com o cancelamento de (d), (a) perde quem o dispensava e precisa ser encaminhado. (b) continua coberto por (c). Um servidor que não guarda **por que** deixou de encaminhar (a) o esquece, e a filial deixa de receber pedidos acima de 100 de fora do Brasil. Nenhum erro aparece.
:::

::: exercicio Consertar o roteador
Conserte as três regras conferidas antes nesta aula para que cada combinação tenha exatamente uma rota. O impresso urgente deve ir para `expresso` em qualquer país.
:::
::: solucao
Escreva as regras sem depender da ordem: `envio` aceita `digital`; `expresso` aceita `impresso` e urgente; `separação` aceita `impresso`, não urgente e `BR`; falta `exportação`, para `impresso`, não urgente e fora de `BR`. As quatro são disjuntas: a primeira difere das outras pelo formato, a segunda das duas últimas pela urgência, e as duas últimas pelo país. E cobrem tudo, porque os três campos esgotam os casos. A rota `exportação` não foi um detalhe técnico: alguém do negócio precisa dizer o que fazer com aqueles pedidos. O programa encontrou uma pergunta, e não só um defeito.
:::

::: exercicio Quanto custa a ordem?
Este caberia em uma prova de qualificação. Chegam mensagens ao acaso, com $c$ trabalhadores e tempos exponenciais de média 1, ocupação $\rho$. (a) Mostre que, com $c = 2$, a espera na fila única é $\rho^2 / (1 - \rho^2)$. (b) Compare com duas filas separadas, com metade das chegadas em cada. (c) O que acontece com a razão entre as duas quando $\rho \to 1$? Interprete.
:::
::: solucao
**(a)** Com $c = 2$, $a = 2\rho$. O termo do topo é $\dfrac{(2\rho)^2}{2(1-\rho)} = \dfrac{2\rho^2}{1-\rho}$. O denominador é $1 + 2\rho + \dfrac{2\rho^2}{1-\rho} = \dfrac{(1+2\rho)(1-\rho) + 2\rho^2}{1-\rho} = \dfrac{1+\rho}{1-\rho}$. Então $C = \dfrac{2\rho^2}{1+\rho}$ e
$$ W_q = \frac{C}{2(1-\rho)} = \frac{\rho^2}{(1+\rho)(1-\rho)} = \frac{\rho^2}{1-\rho^2} $$

**(b)** Cada fila separada tem um trabalhador com ocupação $\rho$, e a espera é $\rho/(1-\rho)$. Confira com $\rho = 0{,}8$: 1,78 contra 4,00, os números do programa.

**(c)** A razão é
$$ \frac{\rho/(1-\rho)}{\rho^2/(1-\rho^2)} = \frac{1+\rho}{\rho} \longrightarrow 2 $$
Perto da saturação, separar em duas dobra a espera. Com carga baixa, a razão cresce sem limite, mas as duas esperas são minúsculas, e a diferença absoluta não importa. O preço da ordem por chave, em tempo, só pesa quando o sistema está ocupado. É também quando ninguém quer rever o desenho.
:::

## Um roteiro de pesquisa pequeno
**Pergunta.** Em um conjunto de tópicos reais, quanto do teto de paralelismo é perdido por chaves desiguais?

**Dado.** Um registro público de eventos com autor e horário, como o histórico aberto de um repositório de código grande. Trate o autor como chave. **Método.** Para cada hora, calcule $p_{\max}$ e o teto $1/p_{\max}$. Depois distribua as chaves em 6, 12 e 24 partições e meça a carga da mais cheia. **Resultado esperado.** Uma curva que para de subir em algum número de partições. **Ameaças.** Autores automáticos concentram eventos e talvez não existam no seu domínio; mostre os resultados com e sem eles. Todas as mensagens foram tratadas como tendo o mesmo custo.

# lembrar
## Os dois botões, e o que cada um cobra
Pense no canal como dois botões. O número de **grupos** diz quantos trabalhos diferentes existem. O número de **membros** diz quantas mãos cada trabalho tem. O primeiro custa entregas. O segundo custa ordem, ou então fica preso no teto da chave.

```svg alt="Gráfico de barras da espera média com 80 por cento de ocupação: filas separadas esperam 4 tempos de trabalho; uma fila única com 2 trabalhadores espera 1,78; com 4, 0,75; com 8, 0,29" legenda="Barras mais curtas são melhores. A ocupação é igual em todas: 80%. Quem quer ordem por chave fica na barra de cima; quem aceita qualquer ordem desce."
<svg viewBox="0 0 400 230"><rect width="400" height="230" rx="12" fill="#0f1419"/>
<text x="16" y="26" font-size="15" fill="#a9b7c6">Espera média, em tempos de trabalho</text>
<text x="16" y="62" font-size="15" fill="#e6edf3">separadas</text><rect x="120" y="46" width="220" height="24" rx="4" fill="#fb8b8b"/><text x="348" y="63" font-size="15" fill="#fb8b8b">4,00</text>
<text x="16" y="104" font-size="15" fill="#e6edf3">única, 2</text><rect x="120" y="88" width="98" height="24" rx="4" fill="#6aaeff"/><text x="226" y="105" font-size="15" fill="#6aaeff">1,78</text>
<text x="16" y="146" font-size="15" fill="#e6edf3">única, 4</text><rect x="120" y="130" width="41" height="24" rx="4" fill="#6aaeff"/><text x="169" y="147" font-size="15" fill="#6aaeff">0,75</text>
<text x="16" y="188" font-size="15" fill="#e6edf3">única, 8</text><rect x="120" y="172" width="16" height="24" rx="4" fill="#6aaeff"/><text x="144" y="189" font-size="15" fill="#6aaeff">0,29</text>
<path d="M120 38 V206" stroke="#a9b7c6" stroke-width="2"/></svg>
```

## O debate que mudou de forma
::: debate Onde deve morar a inteligência?
Carzaniga e colegas puseram seleção e entrega na infraestrutura, para que ela servisse a aplicações muito diferentes [@carzaniga2001]. Cheriton e Skeen defenderam que ordenar na comunicação resolve no lugar errado [@cheriton1993]. O Kafka ficou perto do segundo lado: o canal guarda e entrega por posição, e quem lê decide o resto. O RabbitMQ manteve rotas no intermediário [@dobbelaere2017, p. 1]. Os grupos de compartilhamento agora levam ao Kafka um pouco da memória por mensagem que ele havia tirado do intermediário [@kafka44, seção The Share Consumer]. A leitura da aula: o pêndulo não aponta um vencedor. Ele mostra que o custo de lembrar cada mensagem compensa para tarefas longas e independentes, e não compensa para fluxos grandes e ordenados.
:::

## Problemas em aberto
::: aberto Ordem por chave com trabalho dividido
O grupo comum dá ordem e prende uma partição a um leitor. O compartilhado divide a partição e confirma registro a registro. As duas casas de Nasir e colegas equilibram a carga e perdem a ordem [@nasir2015, p. 4]. **Pergunta:** quanto se ganha com um esquema que trave só a chave em processamento e libere as outras? **Como investigar:** simule os três modos com chaves de popularidade desigual e meça espera, memória para lembrar chaves travadas e número de inversões. **Ameaça:** tempos exponenciais escondem mensagens que demoram cem vezes mais; repita com tempos de cauda pesada. **O que mudaria a conclusão:** se a tabela de chaves travadas custar tanto quanto o estado por mensagem, a vantagem some.
:::

::: aberto Ajustar consumidores sem parar a leitura
Landau e colegas mostram que os dois objetivos competem: no cenário de maior variação, a proposta deles cortou 23% do custo de mudança ao preço de 8,8% mais consumidores [@landau2024, p. 14]. **Pergunta:** que regra decide quando a mudança compensa a pausa? **Método:** repetir cargas gravadas com e sem previsão de demanda. **Ameaça:** cargas gravadas não reagem à lentidão; clientes reais tentam de novo e mudam a própria carga.
:::

::: aberto Perceber o assinante que falta
Se quem publica não sabe quem assina, ninguém no canal sabe que um assinante **deveria** existir. Laigner e colegas relatam a dificuldade de observar interrupções no fluxo de eventos entre serviços [@laigner2024, p. 32]. **Pergunta:** dá para inferir, do histórico, quais efeitos deveriam seguir cada evento e avisar quando um deles falta? **Dado:** rastros com pares de evento e efeito. **Ameaça:** efeitos raros parecem falta. **O que mudaria a conclusão:** um cadastro obrigatório de assinantes, com dono, talvez resolva o mesmo problema sem inferência nenhuma.
:::
