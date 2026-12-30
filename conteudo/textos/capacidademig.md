# ideia
## Chegou um cliente novo, e ele não foi convidado
Uma transportadora prepara o banco de dados para o Natal, para uma promoção, para a entrada de um grande cliente. Faz conta, reserva máquina, combina plantão. Depois começa uma migração e não faz nada disso, porque a migração "é interna".

Para o banco, não existe carga interna. A cópia do histórico lê o mesmo disco que o rastreio de pacotes. A captura de mudanças ocupa a mesma rede. A conferência faz as consultas mais pesadas do dia. Se a Vento Leste recebesse um cliente que sozinho pede o que a cópia pede, haveria uma reunião. **Trate a migração como esse cliente**: com volume previsto, limite contratado, horário, e alguém que responde por ela.

::: definicao Carga e folga da migração, nesta aula
A **carga da migração** é tudo o que a mudança pede aos sistemas em uso e que não existiria sem ela: a cópia, a captura, a conferência, a sombra, os índices novos, as réplicas extras. A **folga** de um recurso, em um instante, é o que sobra entre o que as pessoas estão usando e o maior uso em que a promessa feita a elas ainda se cumpre.
:::

Repare no que a folga **não** é. Ela não é o que falta para a máquina parar. Sean Barker e colegas, que deram o nome de *migration slack* a essa medida, a definem a partir de um limite menor que a capacidade: o maior uso em que o acordo de tempo de resposta ainda vale [@barker2012, p. 435]. Entre esse limite e a parada existe uma faixa em que nada cai e todo mundo espera. É nela que as migrações mal planejadas vivem.

E a folga é **por recurso**. Processador com 40% livre e disco com 5% livre significa 5% de folga. Barker e colegas apontam essa dificuldade: descobrir qual recurso manda, medi-lo e prever como ele reage é difícil. A saída deles foi não medir recurso nenhum, e olhar para o tempo que o cliente espera [@barker2012, p. 436]. Guarde a ideia; ela é o centro desta aula.

## Quatro respostas para "quando o trabalho de fundo pode andar?"
A pergunta é mais velha que as migrações. Cópia de segurança, antivírus, reorganização de disco: todos são trabalhos que ninguém espera e que atrasam quem espera. Em três décadas apareceram quatro famílias de resposta.

| Família | Como decide | Onde falha |
|---|---|---|
| **Horário** | Roda de madrugada | Serviço que não dorme; noite atípica |
| **Prioridade** | Só anda quando não há mais ninguém | O pedido que chega no meio do lote espera |
| **Realimentação** | Mede quem espera e ajusta o ritmo | Mede errado, ou reage tarde |
| **Previsão** | Sabe a curva do dia e escolhe a hora | O dia que não segue a curva |

**Horário.** Chenyang Lu, Guillermo Alvarez e John Wilkes já a chamavam de abordagem antiga em 2002, porque negócios que atendem o mundo inteiro não têm noite [@lu2002, p. 221].

**Prioridade.** Lars Eggert e Joseph Touch perceberam que ceder a vez é pouco: em muitos sistemas, o trabalho de fundo reduzia o desempenho de quem estava na frente em 50% ou mais. Propuseram deixar o recurso **parado de propósito** por um intervalo curto depois de cada pedido, para não começar um lote segundos antes do próximo cliente [@eggert2005]. Ningfang Mi e colegas estudaram quando essa espera compensa: quando os intervalos livres variam muito de tamanho [@mi2009]. Dos dois trabalhos, lemos os resumos.

**Realimentação.** Em 1999, John Douceur e William Bolosky, da Microsoft, fizeram o trabalho de fundo vigiar **o próprio progresso**: se ele está andando devagar, alguém deve estar disputando a máquina, então ele para. Um programa que aumentava em 90% o tempo do vizinho passou a aumentar de 7% a 12% [@douceur1999, p. 247]. Em 2002, o Aqueduct, de Lu e colegas, inverteu o ouvido: mede o tempo de resposta **das aplicações** e regula a velocidade da mudança por ele [@lu2002, p. 220]. Em 2004, a IBM descreveu um controle parecido para as tarefas administrativas do banco DB2, com uma regra que qualquer gerente entende: no máximo tantos por cento de piora [@parekh2004]. Em 2012 veio o Slacker, de Barker, para mover bancos inteiros.

**Previsão.** Se a curva do dia se repete, dá para agir antes. Voltaremos a ela com dados de uma varejista brasileira e com duas pesquisas feitas no Brasil.

As quatro não competem. Uma migração cuidadosa usa a previsão para montar o calendário, o horário para as etapas perigosas e a realimentação o tempo todo.

## O que prometer, e a quem, enquanto a obra dura
Definir a promessa de um serviço está em [aula:slo], e dar decisão a cada sigla, em [aula:slxkpi]. Ligar a falha acumulada à decisão de seguir para a próxima onda está em [aula:gateonda]. Aqui entra o que a migração acrescenta à promessa: **três escolhas que o serviço normal não obrigava a fazer**.

**A medida.** O Aqueduct promete que a média, no período inteiro, fica dentro do contrato. Cumpriu: 9,1 milissegundos para um contrato de 10. E, no mesmo teste, 17% das janelas de um minuto passaram do limite [@lu2002, p. 226]. As duas frases são verdadeiras. Quem usou o serviço em uma daquelas janelas não viveu a média. Prometa um percentil em janela curta, e escreva a janela.

**A comparação.** "Não piorar" precisa de uma referência medida **antes** de a obra começar, no mesmo dia da semana e na mesma hora. Depois que a cópia começou, não existe mais o serviço sem cópia para comparar.

**O dono da piora.** Se o tempo de resposta estourar às 10h, foi a migração ou foram os clientes? Quem não consegue separar vai discutir em vez de agir. Por isso toda carga da migração precisa sair com nome próprio: usuário de banco próprio, etiqueta própria, gráfico próprio.

Uma promessa de período de obra, escrita com as três escolhas:

**"De segunda a domingo, em cada janela de 5 minutos, 95% das consultas de rastreio respondem em até 300 ms. É a promessa de sempre. Enquanto a cópia durar, o aumento causado por ela fica em até 30 ms, medido contra a média das quatro semanas anteriores na mesma hora. Se passar disso em duas janelas seguidas, a cópia para sozinha."**

## O que fica nas aulas vizinhas
Copiar sem perder mudanças e saber se a cópia alcança a origem está em [aula:migrarbanco]. Por que o percentil importa, em [aula:percentil], e como a cauda se forma, em [aula:cauda]. Como uma fila cresce e como o excesso é recusado, em [aula:pressao]. Por que um serviço continua no chão depois que a causa passou, em [aula:cascata]. O calendário de dias proibidos, em [aula:diascriticos]. Aqui fica a conta que junta tudo: quanto a obra pede, quanto cabe, e em que ritmo.

# imagine
## O que a recepção do posto mostra e o que esconde
**Onde acerta.** Uma equipe só, dois trabalhos, e um deles não tem ninguém esperando. Quem digitaliza fichas com a sala vazia não atrasa ninguém. A regra "sala cheia, nenhuma ficha" é um freio que ouve as pessoas, e não o relógio.

**Onde engana.** A atendente larga a ficha no meio e atende quem chegou. Um banco de dados nem sempre larga. Se a cópia pediu um milhão de linhas em um comando só, ou segura uma trava, a pessoa espera o comando acabar. O tamanho da ficha é o que decide quanto se espera, e a próxima parte prova isso.

**O que esconde.** O posto tem mais do que uma recepção. A digitalização usa também a impressora, a rede e a paciência de quem arquiva. A fila pode crescer na farmácia, que ninguém estava olhando. E há quem só pode ir ao posto na hora vazia: a enfermeira que sai do plantão, o motorista da madrugada. Para eles, a hora boa da obra é a única hora que têm.

# preveja
## Quanto custa pedir um pouco mais de pressa?
A equipe do Slacker fez um teste que toda equipe de migração deveria ver antes de discutir prazo. Um banco de 1 GB, com clientes usando. Sem cópia, cada transação levava 79 milissegundos, em média. Depois, copiaram o banco em velocidade fixa, e mediram de novo.

| Velocidade da cópia | Tempo médio da transação | Duração do teste |
|---|---|---|
| Sem cópia | 79 ms | |
| 4 MB por segundo | 153 ms | 281 s |
| 8 MB por segundo | 410 ms | 164 s |
| 12 MB por segundo | 720 ms | 130 s |
| 16 MB por segundo | ? | 95 s |

Escreva o seu palpite para a última linha. Quem continua a sequência a olho costuma dizer algo entre 1.000 e 1.500.

Foram **20.254 milissegundos** [@barker2012, p. 436-437]. Vinte segundos por transação. Acima de um ponto, as transações chegavam mais depressa do que o banco as atendia, e a fila cresceu até a cópia acabar.

```svg alt="Cinco barras em escala multiplicativa: 79, 153, 410, 720 e 20.254 milissegundos, para cópia parada, 4, 8, 12 e 16 megabytes por segundo" legenda="Cada degrau da escala vale dez vezes o anterior. Da quarta para a quinta barra, a velocidade da cópia subiu um terço e o tempo de espera ficou 28 vezes maior. Dados de Barker e colegas; desenho desta aula."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M66 206.0H388" stroke="#22303d" stroke-width="1.5"/><text x="60" y="211" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><path d="M66 156.0H388" stroke="#22303d" stroke-width="1.5"/><text x="60" y="161" font-size="15" fill="#a9b7c6" text-anchor="end">100</text><path d="M66 106.0H388" stroke="#22303d" stroke-width="1.5"/><text x="60" y="111" font-size="15" fill="#a9b7c6" text-anchor="end">1.000</text><path d="M66 56.0H388" stroke="#22303d" stroke-width="1.5"/><text x="60" y="61" font-size="15" fill="#a9b7c6" text-anchor="end">10.000</text><rect x="78" y="161.1" width="44" height="44.9" rx="4" fill="#6aaeff"/><text x="100" y="154.119" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">79</text><text x="100" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><rect x="141" y="146.8" width="44" height="59.2" rx="4" fill="#facc15"/><text x="163" y="139.765" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">153</text><text x="163" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><rect x="204" y="125.4" width="44" height="80.6" rx="4" fill="#facc15"/><text x="226" y="118.361" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">410</text><text x="226" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><rect x="267" y="113.1" width="44" height="92.9" rx="4" fill="#facc15"/><text x="289" y="106.133" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">720</text><text x="289" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><rect x="330" y="40.7" width="44" height="165.3" rx="4" fill="#f472b6"/><text x="352" y="33.6745" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">20.254</text><text x="352" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">16</text><text x="227" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">velocidade da cópia, em MB por segundo</text><text x="66" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">ms por transação</text></svg>
```

Três leituras. A primeira: **o preço da pressa não é uma reta.** Passar de 4 para 8 economizou dois minutos e somou 257 ms. Passar de 12 para 16 economizou 35 segundos e somou quase vinte segundos.

A segunda: o ponto de ruptura não estava escrito em lugar nenhum. Só apareceu porque alguém subiu a velocidade de propósito, com um banco de teste. Em outra configuração, a mesma equipe encontrou a ruptura perto de 25 MB por segundo [@barker2012, p. 440]. O limite pertence ao **conjunto**, carga e máquina, e não à ferramenta.

A terceira é uma honestidade. A fórmula de fila mais conhecida, com a espera proporcional a $1/(1-\rho)$, não passa por esses cinco pontos: se 4 MB por segundo quase dobram o tempo, ela preveria a parada antes de 9. Bancos reais têm memória rápida, disco e vários pedidos ao mesmo tempo. A fórmula ensina a **forma** da curva. O número sai do teste.

## Quatro apostas de reunião
| A aposta | O que acontece |
|---|---|
| "De madrugada não atrapalha." | Atrapalha menos gente. Quem está lá espera o lote inteiro, como de dia. |
| "É só leitura." | Leitura também ocupa disco e expulsa da memória os dados que os clientes usavam. |
| "Se der problema, a gente para." | Parar a cópia nem sempre devolve o serviço. E alguém precisa saber como se para. |
| "O teste passou com metade das máquinas, então com todas sobra." | Um banco inglês pensou assim em 2018. A história está mais adiante. |

# rodar
## O que a obra pede, peça por peça
Antes de qualquer fórmula, uma lista. Cada peça da migração pesa em um lugar diferente, e quase todas pesam em mais de um.

| Peça | Onde pesa | De que depende |
|---|---|---|
| Cópia do histórico | Disco e memória da origem; escrita no destino | Volume e velocidade escolhida |
| Captura de mudanças | Leitura do log; rede | O que os **clientes** gravam |
| Gravação dupla | Tempo de cada pedido | O que os clientes gravam |
| Tráfego-sombra | Todos os serviços por trás do novo | O que os clientes pedem |
| Conferência | Disco e processador, nos dois lados | Volume e frequência |
| Índices no destino | Processador e disco do destino | Volume |
| Réplica extra | Rede; log retido na origem | O que os clientes gravam |

A coluna da direita separa dois tipos. As peças que dependem do **volume** você acelera e freia. As que dependem dos **clientes** acompanham o movimento: no pico, elas também estão no pico. A captura às 10h pesa mais do que às 2h, e não existe botão para isso.

Uma consequência que costuma surpreender: a peça que você consegue parar é a menos perigosa. A outra precisa **caber no pico**, somada a ele, antes de a migração começar. A documentação do serviço de migração da AWS dá um exemplo de multiplicação escondida: cada tarefa lê o log de transações por conta própria, e dividir o trabalho em muitas tarefas pode pesar na origem [@awsdms]. Oito tarefas "para ir mais rápido" são oito leitores.

Escreva a soma por recurso, na pior hora:
$$ U = C\,(1+k) + F + V $$
em que $C$ é o que os clientes usam, $k$ é o acréscimo por pedido das peças que os acompanham, $F$ é o que tem freio e $V$ é o que roda em horário marcado. No exercício curto da aula, $C=500$, $k=0{,}16$ e $V=120$ no pico: 700. Tirar $V$ do pico salvou o plano porque $V$ era a única parcela que dava para mover.

## O lote cobra metade do seu tamanho, de qualquer pessoa, em qualquer hora
A regra "a cópia só anda quando não há ninguém esperando" parece inofensiva. Ela tem um preço exato, e o preço não depende da hora.

O modelo: uma atendente. As pessoas chegam ao acaso e são atendidas em ordem. Quando não há ninguém, ela copia um lote; ao terminar, olha a fila; se está vazia, copia outro. Um lote começado vai até o fim. Yonatan Levy e Uri Yechiali estudaram esse arranjo em 1975, com o nome de fila com férias: a atendente que sai para outro trabalho quando fica livre [@levy1975].

::: teorema A espera ganha metade do lote
As pessoas chegam ao acaso, com ritmo constante, e o atendimento de cada uma dura $S$. A atendente está ocupada com pessoas uma fração $\rho<1$ do tempo. Cada lote de cópia dura $L$. Em regime estável, a espera média é
$$ E(W) = \underbrace{\frac{\rho}{1-\rho}\cdot\frac{E(S^2)}{2\,E(S)}}_{\text{a fila de sempre}} \;+\; \underbrace{\frac{E(L^2)}{2\,E(L)}}_{\text{a obra}} $$
Se todos os lotes duram o mesmo tempo $L$, a segunda parcela é $L/2$.
:::

::: demonstracao
Quem chega ao acaso vê o sistema como ele é em média no tempo. Com chance $\rho$, encontra a atendente com uma pessoa; falta terminar, em média, $\frac{E(S^2)}{2E(S)}$. Com chance $1-\rho$, ela está em um lote, porque nunca fica parada; falta terminar, em média, $\frac{E(L^2)}{2E(L)}$. Além disso, quem chega espera o atendimento das $E(N)$ pessoas que estão na fila à sua frente, cada uma com duração média $E(S)$. Portanto
$$ E(W) = E(N)\,E(S) + \rho\,\frac{E(S^2)}{2E(S)} + (1-\rho)\,\frac{E(L^2)}{2E(L)}. $$
Pela lei de Little, de [aula:little], $E(N)=\lambda E(W)$, em que $\lambda$ é o ritmo de chegada, e $\lambda E(S)=\rho$. Então $E(N)E(S)=\rho E(W)$. Passe esse termo para o lado esquerdo e divida por $1-\rho$. A primeira parcela fica com o $1-\rho$ embaixo; na segunda, ele se cancela.
:::

A conta da "fila de sempre" está em [aula:monolito], com outro nome. O interessante é a segunda parcela: o $1-\rho$ **sumiu**. De madrugada, com a sala vazia, a obra acrescenta a mesma espera que ao meio-dia. O motivo é que, com menos gente, há mais lotes em andamento, e quem chega quase sempre encontra um.

O programa simula 30 mil pedidos de 10 ms cada, com lotes de 20 e de 200 ms, e compara com a fórmula.

```python rodar
import random


def esperas(uso, lote, pedidos=30_000):
    """Um atendente. Sem fila, ele copia um lote e volta."""
    sorte = random.Random(7)
    relogio, livre, lista = 0.0, 0.0, []
    for _ in range(pedidos):
        relogio += sorte.expovariate(uso / 10)
        while lote and livre < relogio:
            livre += lote
        inicio = max(relogio, livre)
        lista.append(inicio - relogio)
        livre = inicio + sorte.expovariate(1 / 10)
    lista.sort()
    return sum(lista) / pedidos, lista[int(0.99 * pedidos)]


print("uso   lote    média  prevista    p99   (ms)")
for uso in (0.3, 0.7):
    for lote in (0, 20, 200):
        media, p99 = esperas(uso, lote)
        conta = 10 * uso / (1 - uso) + lote / 2
        print(f"{uso:.0%}{lote:>7}{media:>9.0f}", end="")
        print(f"{conta:>10.0f}{p99:>7.0f}")
```

Compare as linhas de 30%. Com lotes de 200 ms, a espera média foi de 4 para 104. Quem mede uso de processador à noite e conclui "há 70% livre" está certo sobre a máquina e errado sobre a espera. Veja também que a cópia andou o mesmo tanto com lotes de 20: a atendente trabalha o tempo todo nos dois casos.

```svg alt="Linha do tempo de uma atendente. Em cima, lotes longos: uma pessoa chega no meio e espera o lote acabar. Embaixo, lotes curtos: a pessoa espera um pedaço pequeno" legenda="Os blocos amarelos são lotes de cópia; os azuis, pessoas atendidas. A pessoa chega no mesmo instante nas duas linhas. A faixa rosa é o que ela espera. O total de cópia é quase igual."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="20" y="34" font-size="15" fill="#e6edf3" text-anchor="start">lotes longos</text><rect x="20" y="46" width="117" height="30" rx="3" fill="#facc15"/><rect x="140" y="46" width="117" height="30" rx="3" fill="#facc15"/><rect x="170" y="82" width="90" height="10" fill="#f472b6"/><rect x="260" y="46" width="42" height="30" rx="3" fill="#6aaeff"/><text x="20" y="140" font-size="15" fill="#e6edf3" text-anchor="start">lotes curtos</text><rect x="20" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="41" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="62" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="83" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="104" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="125" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="146" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="167" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="170" y="188" width="18" height="10" fill="#f472b6"/><rect x="188" y="152" width="42" height="30" rx="3" fill="#6aaeff"/><rect x="233" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="254" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="275" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="296" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="317" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="338" y="152" width="18" height="30" rx="3" fill="#facc15"/><rect x="359" y="152" width="18" height="30" rx="3" fill="#facc15"/><path d="M170 26V200" stroke="#e6edf3" stroke-width="2" stroke-dasharray="5 5"/><text x="178" y="30" font-size="15" fill="#e6edf3" text-anchor="start">a pessoa chega</text><text x="178" y="112" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">espera longa</text><text x="192" y="214" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">espera curta</text><rect x="20" y="232" width="16" height="14" rx="3" fill="#facc15"/><text x="42" y="245" font-size="15" fill="#a9b7c6" text-anchor="start">cópia</text><rect x="120" y="232" width="16" height="14" rx="3" fill="#6aaeff"/><text x="142" y="245" font-size="15" fill="#a9b7c6" text-anchor="start">pessoa atendida</text></svg>
```

Então o lote deve ser mínimo? Quase. Cada lote tem um custo fixo: abrir a transação, achar o começo, confirmar, gravar onde parou. Com 5 ms de custo fixo:

| Trabalho útil por lote | Aproveitamento | Espera que a obra soma |
|---|---|---|
| 5 ms | 50% | 5 ms |
| 15 ms | 75% | 10 ms |
| 45 ms | 90% | 25 ms |
| 95 ms | 95% | 50 ms |
| 495 ms | 99% | 250 ms |

Cada corte pela metade no desperdício **dobra** a espera das pessoas. Entre 90% e 99% de aproveitamento, a cópia fica 10% mais rápida e a espera fica dez vezes maior. Poucas trocas em engenharia são tão ruins. Escolha o maior lote que cabe na promessa, e pare aí.

::: limite O que uma atendente não ensina sobre um banco
Um banco atende muitos pedidos ao mesmo tempo, e um lote ocupa uma parte dele, e não ele todo. A parcela $L/2$ é o pior caso, o de um recurso que só faz uma coisa por vez: um disco mecânico, uma trava, uma partição de um banco em memória. Com vários atendentes, quem chega pode encontrar outro livre, e a soma é menor. A direção do efeito permanece, e o tamanho você mede.
:::

Uma forma de prioridade mais forte **interrompe** o lote quando alguém chega. Elimina a parcela, se o trabalho puder ser cortado sem prejuízo. Em um banco, cortar um comando pela metade desfaz o que ele fez. Lotes curtos são a interrupção de quem não pode interromper.

## Um freio que ouve as pessoas
Escolher um lote pequeno limita o dano de cada passo. Falta decidir quantos passos por minuto. O Aqueduct faz isso com uma linha de conta, a cada minuto [@lu2002, p. 222-223]:
$$ r_{\text{próximo}} = r_{\text{atual}} + K\,(\text{meta} - \text{tempo medido}) $$
Tempo abaixo da meta: acelera. Acima: freia. Quanto mais longe, maior o ajuste. O número $K$ é a força do pé.

Parece que qualquer $K$ serve. Não serve.

::: teorema Quando o freio acalma e quando ele balança
Suponha que cada unidade a mais no ritmo da cópia aumenta o tempo de resposta em $G$, e que nada mais muda. Com a regra acima, a distância até a meta é multiplicada por $1-KG$ a cada passo. Ela tende a zero se e só se $0<KG<2$. Se $KG\le1$, o tempo se aproxima da meta por um lado só. Se $1<KG<2$, ele passa da meta e volta, cada vez menos.
:::

::: demonstracao
Seja $e$ a distância, meta menos tempo medido. O ritmo muda em $Ke$, e por isso o tempo muda em $GKe$. A nova distância é $e - GKe = (1-KG)\,e$. Depois de $n$ passos, ela é $(1-KG)^n$ vezes a primeira, e isso tende a zero se e só se $|1-KG|<1$, isto é, $0<KG<2$. O sinal de $1-KG$ decide se ela troca de lado a cada passo.
:::

A condição está no artigo, e dá para conferir os números dele. No teste com um servidor de correio, a equipe mediu $G=1{,}41$ e escolheu $K=0{,}36$: o fator é $1-0{,}51=0{,}49$. Na carga sintética, $1{,}12 \times 1{,}09$ dá um fator de $-0{,}22$, que vai e volta depressa [@lu2002, p. 225 e 228]. O programa usa o $G$ e a meta do correio, 8 ms, e um ponto de partida de 3 ms, suposto para a aula.

```python rodar
def freio(ganho, passos=10):
    """Meta de 8. Sem cópia, 3; cada unidade soma 1,41."""
    ritmo, historia = 0.0, []
    for _ in range(passos):
        tempo = 3 + 1.41 * ritmo
        historia.append(tempo)
        ritmo = max(0, ritmo + ganho * (8 - tempo))
    return historia


print("tempo de resposta a cada minuto, em ms")
for ganho in (0.1, 0.36, 1.2, 1.6):
    linha = " ".join(f"{t:5.1f}" for t in freio(ganho))
    print(f"K = {ganho:<5}{linha}")
```

Com 0,1, o freio é tímido: dez minutos depois ainda sobra folga. Com 0,36, chega perto em quatro. Com 1,2, a primeira reação passa muito da meta e o serviço balança. Com 1,6, ele nunca acalma: um minuto a cópia corre demais, no outro para, para sempre. Do lado de fora, isso parece um banco "instável", e a equipe procura o defeito no banco.

```svg alt="Três curvas do tempo de resposta ao longo de dez minutos. A verde sobe até a meta de 8 e fica. A amarela passa da meta e oscila cada vez menos. A rosa salta entre 3 e 14 sem parar" legenda="A linha tracejada é a meta. Verde: K de 0,36. Amarelo: K de 1,2. Rosa: K de 1,6. A mesma regra, com três forças de pé."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M50 208H384" stroke="#a9b7c6" stroke-width="2"/><text x="44" y="167" font-size="15" fill="#a9b7c6" text-anchor="end">4</text><text x="44" y="121" font-size="15" fill="#a9b7c6" text-anchor="end">8</text><text x="44" y="75" font-size="15" fill="#a9b7c6" text-anchor="end">12</text><path d="M50 116H384" stroke="#e6edf3" stroke-width="2" stroke-dasharray="7 6"/><path d="M56 173.5L91 43.8L126 173.5L161 43.8L196 173.5L231 43.8L266 173.5L301 43.8L336 173.5L371 43.8" fill="none" stroke="#f472b6" stroke-width="2.5" stroke-linejoin="round"/><path d="M56 173.5L91 76.2L126 143.5L161 96.9L196 129.2L231 106.9L266 122.3L301 111.6L336 119.0L371 113.9" fill="none" stroke="#facc15" stroke-width="3" stroke-linejoin="round"/><path d="M56 173.5L91 144.3L126 129.9L161 122.9L196 119.4L231 117.7L266 116.8L301 116.4L336 116.2L371 116.1" fill="none" stroke="#34d399" stroke-width="4" stroke-linejoin="round"/><text x="50" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">ms</text><text x="92" y="24" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">K = 0,36</text><text x="190" y="24" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">K = 1,2</text><text x="286" y="24" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">K = 1,6</text><text x="56" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="161" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="266" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="371" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">9</text><text x="216" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">minutos</text></svg>
```

## O freio testado de madrugada é outro freio de manhã
Agora junte as duas contas, e aparece um perigo que esta aula deduz e que os artigos tratam de passagem. O $G$ **não é constante**. Perto do limite, cada unidade a mais custa muito mais tempo. Na fila mais simples, o tempo no sistema é proporcional a $1/(1-\rho)$, e a sensibilidade dele ao uso é $1/(1-\rho)^2$. Com 50% de uso, isso vale 4. Com 90%, vale 100: **vinte e cinco vezes mais**.

Uma equipe ajusta o $K$ às duas da manhã, com $KG=0{,}5$, e tudo fica macio. Às dez, o mesmo $K$ encontra um $G$ várias vezes maior, e $KG$ passa de 2. O freio que protegia passa a sacudir o serviço, na pior hora. A equipe do Aqueduct viu que cada carga pedia o seu $K$ e propôs ajustá-lo sozinho, como trabalho futuro [@lu2002, p. 223 e 229].

Três defesas, da mais barata para a mais cara. **Subir devagar e descer depressa**: aumentar o ritmo em passos fixos pequenos e cortá-lo pela metade ao primeiro sinal ruim, como a rede faz em [aula:pressao]. **Ajustar o $K$ no pico**, aceitando que de madrugada a cópia acelera devagar. **Ter um teto fixo** por cima do controle, para limitar o estrago de um controlador enganado.

O Slacker mostra por que vale o esforço. No meio de uma cópia, a equipe aumentou em 40% a chegada de pedidos. Com velocidade fixa, o tempo de resposta disparou. Com o controle, a cópia desacelerou e o tempo voltou para perto da meta. Em outros momentos, ela chegou a parar por completo [@barker2012, p. 441].

## Em quem o freio deve encostar o ouvido
| O que ele mede | A favor | Contra |
|---|---|---|
| Tempo de resposta dos clientes | É a própria promessa | Exige medir por fora; pode piorar por outro motivo |
| Atraso da réplica | Aparece cedo | Só vê o que é gravado |
| Conexões ou pedidos em andamento | Todo banco informa | O limite certo muda com a carga |
| Progresso da própria cópia | Não precisa de acesso a mais nada | Só funciona se os dois sofrem juntos |

A última linha é a ideia de Douceur e Bolosky, com a condição que eles mesmos escreveram: a disputa precisa machucar os dois lados de modo parecido [@douceur1999, p. 248]. Se a cópia prejudica os clientes e segue rápida, ela não percebe nada. Os autores listam outro risco que vale para qualquer freio: se o trabalho é suspenso **segurando uma trava**, quem precisa dela espera um trabalho que não está andando [@douceur1999, p. 249]. O freio só pode agir entre lotes.

O gh-ost, ferramenta do GitHub para mudar tabelas do MySQL, combina vários sinais: atraso das réplicas, medidas do servidor, uma consulta escrita por você, um endereço na rede, um arquivo criado à mão. Se **um** deles pedir pausa, a cópia para, e nenhum outro pode anular o pedido [@ghost]. É uma boa regra de desenho: parar é decisão de qualquer um, continuar é decisão de todos.

E há uma armadilha de referência. Os protocolos de rede feitos para tráfego de fundo medem quanto a espera cresceu em relação ao **menor** tempo já visto. O padrão LEDBAT descreve o que acontece com quem chega tarde: ele mede o caminho já cheio, acha que aquilo é o normal, e empurra a fila ainda mais para cima [@rfc6817, seção 4.4]. Um freio de migração ligado em um dia ruim aprende o dia ruim como referência. Meça a referência antes, e escreva o número à mão.

# linhas
## Linha 1: de onde sai o 800
"O banco aguenta 1.000. O teto combinado é 800." Os dois números precisam de origem. O primeiro vem de um teste. O segundo, de uma decisão.

Rebecca Taft e colegas, do MIT e parceiros, descrevem um jeito de achar os dois. Suba a carga em um servidor até a promessa de tempo de resposta quebrar; esse é o ponto de saturação. Marque 80% dele como o **máximo** que se aceita. Marque 65% como o alvo do dia a dia, para que a variação normal não encoste no máximo. No banco que estudaram, a saturação foi de 438 transações por segundo, o máximo ficou em 350 e o alvo em 285 [@taft2018, p. 207 e 213]. Os 80% e os 65% são escolhas deles, e não leis.

O teste que acha o primeiro número engana com facilidade. Se a ferramenta espera a resposta antes de mandar o próximo pedido, ela desacelera junto com o banco e nunca o vê em apuros. Bianca Schroeder, Adam Wierman e Mor Harchol-Balter mostraram que, com a mesma carga, o tempo médio nesse arranjo pode ser dez vezes menor do que no arranjo em que as pessoas chegam sem perguntar se há vaga [@schroeder2006, p. 240]. Clientes de rastreio não esperam uns pelos outros. O teste também não pode. A equipe do Slacker trocou o gerador de carga por esse motivo [@barker2012, p. 439].

O segundo número tem ainda um inimigo: a máquina que cai. Se há $N$ servidores iguais e você precisa aguentar a perda de um, os que sobram recebem a parte dele. Para que ninguém passe do máximo $u$ depois da queda, o uso antes dela tem de ficar em $u\,(N-1)/N$.

| Servidores | Uso máximo antes da queda, com $u=80\%$ |
|---|---|
| 2 | 40% |
| 3 | 53% |
| 4 | 60% |
| 6 | 67% |
| 10 | 72% |

Com dois servidores, 45% de uso parece desperdício e já é excesso. É comum uma migração "caber" porque alguém contou a máquina reserva como folga. Ela não é folga. É uma promessa feita a outra pessoa.

## Linha 2: a frase que decide a briga antes da briga
"A cópia usa só o que sobra até o teto." Essa frase tem uma prova a favor: entre todos os jeitos de respeitar o teto, usar sempre toda a folga é o que termina primeiro.

::: teorema Usar a folga toda termina antes
A carga dos clientes é $c(t)$, e o teto é $H$. Um plano de cópia escolhe a cada instante um ritmo $r(t)$ entre zero e a folga $s(t)=\max(0, H-c(t))$. Faltam $B$ unidades. Nenhum plano termina antes do instante $T$ em que a folga acumulada desde o começo chega a $B$, e o plano $r=s$ termina exatamente em $T$.
:::

::: demonstracao
Até um instante qualquer $t<T$, um plano copiou $\int_0^t r \le \int_0^t s < B$, então não terminou. O plano $r=s$ copiou $\int_0^T s = B$ em $T$.
:::

A prova é curta, e o que ela proíbe é útil. **Não existe esperteza de agenda** que encurte o prazo sem subir o teto, reduzir o volume ou aumentar a máquina. Quando pedirem para "otimizar" o plano, mostre a conta: são só três alavancas, e cada uma tem um dono. Reduzir o volume é a mais esquecida. Migrar treze meses de entregas em vez de dez anos, e o resto depois, sem pressa, corta o $B$ que interessa.

Na prática ninguém usa a folga inteira, porque o freio reage com atraso. Conte com uma fração dela, medida na primeira noite.

## Linhas 3 a 6: a curva do dia, e o quanto ela é frágil
Os quatro períodos da aula são um resumo. Uma curva de verdade tem 24 pontos por dia. A da B2W, varejista brasileira estudada por Taft, parece uma onda: o pico é cerca de dez vezes o vale [@taft2018, p. 205]. A curva abaixo é inventada, com pico de 88 e vale de 11, em porcentagem da capacidade.

```svg alt="Curva da carga dos clientes ao longo de 24 horas, com vale às 4h e pico às 18h. Uma linha tracejada marca o teto de 80. A área entre a curva e o teto é grande de madrugada e some no fim da tarde" legenda="Azul: os clientes. Tracejado: o teto. A área amarela é tudo o que a cópia pode usar em um dia. Mais de 80% dela está entre 22h e 7h. Onde a curva passa do teto, não há folga, e já havia um problema antes da migração."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><path d="M50.0 66.0H395.6L395.6 153.5L381.2 136.0L366.8 115.0L352.4 90.5L338.0 69.5L323.6 66.0L309.2 66.0L294.8 66.0L280.4 66.0L266.0 69.5L251.6 73.0L237.2 76.5L222.8 73.0L208.4 66.0L194.0 69.5L179.6 80.0L165.2 101.0L150.8 132.5L136.4 162.2L122.0 181.5L107.6 186.8L93.2 185.0L78.8 178.0L64.4 167.5L50.0 153.5Z" fill="#facc15" opacity=".35"/><path d="M50 206H396" stroke="#a9b7c6" stroke-width="2"/><path d="M50.0 153.5L64.4 167.5L78.8 178.0L93.2 185.0L107.6 186.8L122.0 181.5L136.4 162.2L150.8 132.5L165.2 101.0L179.6 80.0L194.0 69.5L208.4 66.0L222.8 73.0L237.2 76.5L251.6 73.0L266.0 69.5L280.4 66.0L294.8 59.0L309.2 52.0L323.6 55.5L338.0 69.5L352.4 90.5L366.8 115.0L381.2 136.0L395.6 153.5" fill="none" stroke="#6aaeff" stroke-width="4" stroke-linejoin="round"/><path d="M50 66.0H396" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="8 6"/><text x="44" y="71" font-size="15" fill="#f472b6" text-anchor="end" font-weight="700">80</text><text x="44" y="211" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="56" y="56" font-size="15" fill="#f472b6" text-anchor="start">teto</text><text x="118" y="115" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">folga</text><text x="290" y="136" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">clientes</text><text x="50" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">0h</text><text x="136.4" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">6h</text><text x="222.8" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">12h</text><text x="309.2" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">18h</text><text x="384" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">24h</text></svg>
```

A folga some depressa quando os clientes crescem, e mais depressa do que eles. Com carga $c$ e teto $H$, um aumento de 10% nos clientes tira $0{,}1\,c/(H-c)$ da folga:

| Uso dos clientes, com teto de 80% | 10% a mais de clientes tira da folga |
|---|---|
| 50% | 17% |
| 60% | 30% |
| 70% | 70% |

É a mesma alavanca de quem vive com o salário no limite. **Um plano de cópia feito em março, para rodar em novembro, não é o mesmo plano.** Refaça a curva na véspera.

O programa faz duas contas com a curva inventada: a direta, e outra em que a vida acontece. Nele, cada dia tem um movimento um pouco diferente, com desvio de 10%, e em 15% dos dias não se copia nada, por causa de alarme, manutenção ou feriado. Os dois valores são supostos.

```python rodar
import random

clientes = [
    30,
    22,
    16,
    12,
    11,
    14,
    25,
    42,
    60,
    72,
    78,
    80,
    76,
    74,
    76,
    78,
    80,
    84,
    88,
    86,
    78,
    66,
    52,
    40,
]


def um_dia(teto, fator):
    return sum(max(0, teto - fator * c) for c in clientes)


def datas(trabalho, teto, vezes=2000):
    sorte, lista = random.Random(5), []
    for _ in range(vezes):
        falta, dia = trabalho, 0
        while falta > 0:
            dia += 1
            if sorte.random() >= 0.15:
                falta -= um_dia(teto, sorte.gauss(1, 0.1))
        lista.append(dia)
    lista.sort()
    return [lista[int(p * vezes)] for p in (0.5, 0.8, 0.95)]


print("folga em um dia normal:", um_dia(80, 1))
print("com 10% a mais de clientes:", round(um_dia(80, 1.1)))
print("conta direta:", round(5000 / um_dia(80, 1), 1), "dias")
print("50%, 80% e 95% das vezes:", datas(5000, 80))
```

A conta direta promete 8,4 dias, que alguém arredonda para 9. Metade das vezes o trabalho leva até 10. Para cumprir a data em 95% das vezes, prometa 13. A diferença não é gordura: é o preço de não atropelar os clientes nos dias ruins. O método para prever com o histórico está em [aula:previsao], e o jeito de dizer a data em faixa, em [aula:faixa].

Troque os números pelos seus. O programa aceita qualquer lista de 24 valores, e a parte que mais muda o resultado costuma ser o 0,15, que ninguém mede.

## Linha 5: a cópia em zero, e o banco acima do teto
Às 10h os clientes usam 900, com teto de 800. A cópia para. O comentário curto da aula avisa que isso é um alerta à parte. Ele muda o plano inteiro.

As peças que acompanham os clientes não param junto com a cópia. Se a captura custa 16% por pedido, às 10h ela pede 144, e o total vai a 1.044. O banco já passou do limite **com a cópia desligada**. Uma migração que só freia o que dá para frear estoura do mesmo jeito.

A ordem certa, então, é: primeiro some as peças sem freio no pior horário; se não couber, aumente a capacidade ou alivie o serviço **antes** de ligar a captura; só depois planeje a cópia.

## Esperar ficar cheio ou agir antes?
O freio responde à pergunta "como não piorar". Existe outra: **em que hora começar?** A pesquisa de Taft comparou respostas com a carga real da B2W, reproduzida em laboratório. O trabalho a fazer era redistribuir dados entre servidores, que é uma migração em miniatura. A tabela conta os segundos em que o percentil passou de 500 ms, em um ensaio de 7,2 horas [@taft2018, p. 214-215].

| Estratégia | Servidores, em média | Segundos ruins no p95 | Segundos ruins no p99 |
|---|---|---|---|
| 10 servidores fixos | 10 | 13 | 25 |
| 4 servidores fixos | 4 | 157 | 249 |
| Aumentar quando enche | 4,02 | 220 | 327 |
| Aumentar antes de encher | 5,05 | 37 | 92 |

A terceira linha é a que merece ser mostrada em reunião. Reagir ao aperto foi **pior do que não fazer nada**: a mudança dos dados começou quando o sistema já estava cheio, e somou carga à carga. Prever e agir antes cortou 72% dos segundos ruins, com um servidor a mais em média.

É o argumento mais forte que conhecemos para migrar cedo. Quem espera o banco antigo ficar insuportável vai copiá-lo na pior hora da vida dele.

Duas pesquisas brasileiras chegaram perto da mesma ideia. Leonardo Moreira, em tese na Universidade Federal do Ceará, previu a carga de bancos em nuvem dez minutos à frente. No ensaio, a mudança começou antes da violação e levou 217 segundos, contra 254 na versão que reagia [@moreira2014, p. 93-95]. A tese também mostra o outro lado: em um segundo momento, a versão preditiva deixou um cliente em 0,521 segundo, acima do limite de meio segundo, porque o manteve em máquina compartilhada, e a reativa, que tinha comprado uma máquina só para ele, ficou em 0,401 [@moreira2014, p. 96]. Prever economizou máquina e gastou um pouco de promessa.

Artur Baruchi, Edson Midorikawa e Liria Sato, da USP, com Marco Netto, da IBM, procuraram ciclos no uso de máquinas virtuais e adiaram cada mudança para o vale do ciclo. O tempo de migração caiu até 74% nos programas de teste e até 67% nas aplicações reais. O tempo **fora do ar** não melhorou, e em algumas máquinas foi maior [@baruchi2016, p. 19-21]. Escolher a hora ajuda a cópia. Não ajuda a troca final, que obedece a outras causas.

::: limite O que esses ensaios permitem concluir
São laboratórios: um banco de pesquisa em memória, com 1,1 GB de dados e tempo acelerado dez vezes, no caso de Taft; bancos de até 500 MB, no de Moreira; quatro máquinas virtuais, no de Baruchi. As comparações entre estratégias, no mesmo ensaio, são o que vale. Os valores não se transportam para o seu banco.
:::

## Quando correr é o mais gentil
Até aqui, ir devagar pareceu sempre melhor. O mesmo artigo de Taft traz o contraexemplo. Em um dia de setembro, a carga saltou sem aviso. Se os dados fossem movidos no ritmo cuidadoso, haveria 143 segundos ruins no p99. Movidos **oito vezes mais depressa**, 51. A média no começo foi pior, e a crise acabou antes [@taft2018, p. 215].

Compare com os números do Slacker. Multiplique o que cada velocidade somou ao tempo de resposta pela duração do teste:

| Velocidade | Piora média | Duração | Piora × duração |
|---|---|---|---|
| 4 MB/s | 74 ms | 281 s | 21 mil |
| 8 MB/s | 331 ms | 164 s | 54 mil |
| 12 MB/s | 641 ms | 130 s | 83 mil |
| 16 MB/s | 20.175 ms | 95 s | 1,9 milhão |

A multiplicação é desta aula. Com chegada constante de pedidos, ela é proporcional à espera total que as pessoas sofreram por causa da cópia. Ali, cada pressa custou mais do que economizou.

A diferença entre os dois casos dá a regra. No Slacker, sem a cópia, **ninguém estava sofrendo**: cada segundo de obra só trazia custo, e o melhor era espalhá-la fina. Na B2W, durante o surto, as pessoas já sofriam **por falta** da mudança, e cada minuto de demora tinha preço. Pergunte qual é o seu. "O banco antigo está falhando toda tarde?" é outro projeto, com outro ritmo. Quanto vale cada dia de espera, em geral, está em [aula:atrasocusto].

## O destino precisa caber, e no primeiro dia ele está frio
Toda a aula olhou para a origem, porque é nela que as pessoas estão. No dia da troca, elas chegam ao destino.

O banco antigo tem anos de uso. Os dados mais pedidos já estão na memória, e quase nada vai ao disco. O novo acabou de receber uma carga em ordem de chave, que não se parece em nada com o que os clientes pedem. Ele tem a mesma máquina e outra capacidade.

A conta é curta. Se uma fração $h$ das leituras é respondida pela memória, o disco recebe $1-h$. No antigo, com $h=95\%$, são 5 leituras de disco em cada 100. No novo, com $h=50\%$ na primeira hora, são 50. **O mesmo movimento pesa dez vezes mais no disco.** Uma máquina "igual à antiga" pode não aguentar a primeira manhã e estar sobrando na semana seguinte.

Quatro medidas, da mais barata para a mais cara:

1. Trocar no vale da curva, para o aquecimento acontecer com pouca gente.
2. Mandar para o novo uma parte crescente das leituras antes da troca. A sombra faz isso de graça, desde que use pedidos reais, e o cuidado com a multiplicação está em [aula:sombra].
3. Aquecer de propósito, relendo as tabelas e os índices mais usados.
4. Começar com uma máquina maior e uma **data para reduzi-la**.

A quarta costuma ficar sem a data. Escreva-a no mesmo documento em que pediu a máquina.

O fim do projeto traz de volta outra capacidade esquecida: a volta. Se o plano diz "se der errado, voltamos ao antigo", o antigo precisa conseguir receber todo mundo naquele dia. Uma semana depois, ele também esfriou. Se alguém já o reduziu para economizar, o caminho de volta existe no papel. Quando manter e quando fechar esse caminho está em [aula:corte].

## Quanto uma mudança dessas atrasa, quando é bem feita
Falta calibrar a esperança. O Google publicou o que aconteceu com as pessoas durante 19 mudanças de estrutura no banco de anúncios, com cerca de 1.500 servidores, em dez semanas. As reorganizações rodavam em segundo plano, em pedaços que podiam ser retomados [@rae2013, p. 1055-1056].

| | Fora das mudanças | Durante | Diferença |
|---|---|---|---|
| Leitura, mediana | 2,84 ms | 2,94 ms | +3,5% |
| Leitura, p99 | 170 ms | 178 ms | +4,5% |
| Gravação, mediana | 107 ms | 179 ms | +67% |
| Gravação, p99 | 966 ms | 1.077 ms | +11,5% |

Quem olhasse só a leitura diria "imperceptível". Quem olhasse só o p99 diria "11%". A gravação **comum** ficou dois terços mais lenta. O hábito de vigiar a cauda, tão útil em outros momentos, aqui esconderia o maior efeito. Durante uma migração, separe leitura de gravação e olhe a mediana **e** a cauda.

E repare em quem publicou. É uma das equipes mais experientes do mundo, com ferramenta própria. Se o seu plano promete "zero impacto", ele promete mais do que esse grupo mediu.

# quebre
## O recado do plantão tem uma frase verdadeira
"Testamos às 2h e não houve problema." O defeito da aula é um ritmo fixo escolhido na hora vazia. Nos casos desta parte, a cópia ia bem, ou nem era mais o assunto. O que faltou foi olhar para outra coisa: a capacidade que some, o recurso sem gráfico, a tarefa que ninguém reconhece, o teste que respondia a outra pergunta.

## GitHub, 27 de novembro de 2021: a última etapa tira capacidade
Mudanças de estrutura no GitHub eram rotina e levavam semanas. Naquele sábado, uma delas estava no fim: faltava renomear a tabela nova para pô-la no lugar. É um passo de instantes.

Uma parte grande das réplicas de leitura travou nesse passo e entrou em recuperação. As saudáveis receberam os pedidos das que saíram, e não havia réplicas suficientes. A equipe pôs em produção todas as réplicas internas que estavam bem, usadas para cópia de segurança e análise. Não foi suficiente. Réplicas voltavam, recebiam a carga e caíam outra vez. A saída foi **tirar todo o tráfego** das que estavam quebradas, aceitando menos serviço, até que terminassem de processar a troca. Foram 2 horas e 50 minutos. As gravações continuaram, e nada se corrompeu [@github2021].

Três lições, na leitura desta aula.

**A carga não aumentou; a capacidade diminuiu.** Todo o planejamento do ritmo da cópia era irrelevante naquela hora. Com $N$ réplicas usadas a uma fração $u$, se $k$ saem, as outras vão a $uN/(N-k)$. Com dez réplicas a 60%, perder três leva a 86%; perder quatro, a 100%. A conta do plano precisa de uma linha para isso: "quantas réplicas podem travar **ao mesmo tempo** no passo final?". Se a resposta é "todas, porque todas executam o mesmo comando", o teto é outro.

**O risco estava no fim, quando a atenção acaba.** Semanas de cópia sem susto treinam a equipe a relaxar. O passo que troca as tabelas merece o plantão completo, no horário de menor uso, com alguém olhando as réplicas uma a uma.

**A reserva já tinha dono.** As réplicas internas ajudaram, e deixaram cópia de segurança e análise sem máquina. As medidas anunciadas depois foram duas: partir o banco para que uma mudança possa ser ensaiada em um pedaço só, e aumentar a sobra de cada conjunto [@github2021].

## PostHog, novembro de 2025: o recurso que não tinha gráfico
A PostHog, empresa de análise de produtos, guardava dados de pessoas em uma tabela enorme. O PostgreSQL põe valores grandes em uma tabela à parte e dá a cada um um número tirado de um conjunto **finito**, de cerca de 4 bilhões. Quando os números livres ficam raros, o banco precisa procurar muito antes de cada gravação. A leitura por gravação passou de 10 kB para 15 MB. As gravações ficaram cem vezes mais lentas, e os eventos dos clientes atrasaram de dez minutos a dois dias [@posthog2025].

Processador, memória, disco, travas: os painéis de sempre não apontavam a causa. Foi preciso cerca de um dia e meio para descobri-la.

O conserto foi uma migração, feita com o serviço no ar e a casa em chamas: tabela nova, gatilhos para manter as duas iguais, cópia do histórico, leitura na nova com volta à antiga. Deu certo, sem perda de dados. E ensina três coisas sobre capacidade.

**Folga é do recurso mais apertado, e o mais apertado pode não ter nome.** A equipe anunciou medidas novas: leitura por gravação, tamanho da tabela auxiliar, limites do próprio motor. Faça essa lista antes de migrar. Que contadores finitos existem? Conexões, identificadores, arquivos abertos, posições de log.

**Pôr em dia também é um pico.** Resolvida a causa, o sistema engoliu os dias de atraso de uma vez. A fila guardava em disco as últimas quatro horas de dados, e essas quatro horas ficaram muito mais densas do que o normal. O disco chegou a 85%, e a equipe parou a entrada para não perdê-lo [@posthog2025]. Toda pausa de migração devolve o trabalho depois, com juros. Dimensione a retomada, e não só a pausa.

**A cópia não tinha painel.** O programa da carga inicial precisou ser refeito em outra ferramenta no meio do incidente, para que alguém pudesse vê-lo. Uma cópia sem progresso visível, sem pausa e sem retomada não está pronta para uso, mesmo que copie certo.

## Honeycomb, agosto de 2022: ninguém reconheceu a própria cópia
A Honeycomb vende monitoramento. Quando um cliente cria uma medida nova, o sistema relê o passado para calculá-la, em uma carga de até 60 dias. Uma dessas medidas nunca devolvia um valor válido. O sistema não guardava resultado e concluía que a carga ainda não tinha sido feita. A cada minuto, uma verificação a lançava de novo, por **dias** [@honeycomb2022].

A carga consumiu a capacidade que as consultas de alerta também usavam. A equipe suspeitou de outra causa, que era real e pequena, e passou horas nela. Quem achou foi uma engenheira ou um engenheiro de fora do plantão, que recomeçou do zero. O pior durou quatro horas; a investigação, nove. O autor do relato diz que, a rigor, não havia defeito nenhum: cada parte fez o que devia [@honeycomb2022].

O incidente cabe em qualquer migração. A cópia que falha no fim e recomeça sozinha. A conferência agendada duas vezes. A tarefa de um projeto cancelado, que ninguém desligou. Quatro proteções:

1. Toda tarefa de fundo tem nome, dona e data de fim, visíveis em um lugar só.
2. A carga dela aparece **separada** no gráfico de cada recurso, para que a pergunta "quem está usando?" leve segundos.
3. Uma tarefa que recomeçou mais de algumas vezes para e chama alguém.
4. Existe um botão que desliga todas, e ele foi usado neste mês.

## Metade da capacidade, conclusão inteira: TSB, 2018
O banco britânico TSB mudou milhões de clientes de plataforma em um fim de semana, e os canais digitais falharam. A história completa está em [aula:bigbang]. Aqui interessa **um teste**.

O plano era testar os canais com carga nos dois centros de dados ao mesmo tempo, como funcionariam depois. O teste derrubaria por algumas horas serviços que já estavam no ar, como caixas eletrônicos. Em 28 de fevereiro, a equipe tinha decidido fazê-lo assim. Depois aceitou uma contraproposta: usar só um dos centros. O raciocínio está no relatório do regulador: se passa com metade da capacidade, passa com folga com o dobro [@fca2022, p. 63-64].

A conta está certa e a conclusão está errada. O teste respondeu "um centro aguenta o volume?". A pergunta era "os dois juntos funcionam?". O defeito estava **entre** os dois: o cliente entrava por um centro e o pedido seguinte caía no outro, que não o conhecia [@fca2022, p. 61]. Nenhuma quantidade de carga em um centro só mostraria isso. Segundo o regulador, o teste completo provavelmente o teria mostrado, e a decisão foi tomada de modo informal, sem registro e sem que o risco de **não** testar fosse escrito [@fca2022, p. 65].

A segunda lição de capacidade do caso é humana. O banco aumentou o atendimento telefônico para suportar até 50% a mais de ligações. No primeiro dia útil, chegaram 69 mil até as 14h, e um defeito de configuração deixou no ar cerca de um quarto das linhas [@fca2022, p. 15]. **O telefone é parte da capacidade da migração.** Benedita sabia disso antes de Norma.

## O freio solta, e o serviço não volta
A frase "se der problema, a gente para a cópia" supõe que o estrago acaba com a causa. Nem sempre. Quando as respostas demoram, programas e pessoas repetem o pedido. As repetições mantêm o banco cheio depois que a cópia parou.

Lexiang Huang e colegas analisaram incidentes publicados com esse formato. Um gatilho sobe a carga **ou diminui a capacidade**, e um efeito que se sustenta sozinho impede a volta. Recusar parte dos pedidos foi o remédio em mais de 55% dos casos [@huang2022, p. 76-77]. Uma migração pode fornecer os dois gatilhos: a cópia soma, a troca final subtrai. O mecanismo está em [aula:cascata].

O plano de parada precisa, então, de um segundo passo. "Parar a cópia. Se em cinco minutos o tempo de resposta não voltar, limitar as repetições e recusar o que for menos urgente, nesta ordem." Escreva a ordem de dia, com quem atende os clientes na sala.

## O freio que nunca solta
O defeito oposto não aparece em relatório de incidente, porque não derruba nada. A meta foi posta tão baixa que a cópia passa o dia parada. O painel mostra 61% há duas semanas. Ninguém é chamado, porque nada está errado.

Uma cópia parada também custa. O gh-ost avisa que, durante a pausa, ele deixa de ler o log de mudanças e precisa retomar de onde parou; se o banco apagar esse log antes, a volta fica impossível. E, depois de uma pausa longa, pôr as mudanças em dia pode levar dias [@ghost].

Dê ao freio um prazo. "Se em três dias o avanço ficar abaixo de um terço do previsto, o plano volta para a mesa." A volta à mesa tem quatro opções: outra hora, menos volume, mais máquina, ou aceitar em público um pouco mais de espera.

## "Qualquer pessoa pode parar", e ninguém parou
Entre o freio que não traz o serviço de volta e o que nunca solta, existe um terceiro: o que está à mão, funciona, e a pessoa não puxa. O caso é fictício. Uma concessionária de estradas copia o cadastro das etiquetas dos carros para um banco novo, das 23h às 6h. São doze noites. A primeira linha do guia do plantão diz: "qualquer pessoa pode parar a cópia, a qualquer momento, sem pedir licença".

Na quinta noite, às 5h10, Ezequiel estava sozinho no plantão. O tempo para reconhecer uma etiqueta e abrir a cancela subiu 2,2 segundos. O alarme não tocou, porque o limite era de 3. Ele viu a curva, abriu o guia, leu a primeira linha e resolveu esperar. A cópia terminaria às 6h, de qualquer modo.

Dois segundos parecem pouco. Faça a conta de uma pista na época da safra.

| | Antes | Com a cópia |
|---|---|---|
| Tempo por caminhão | 12 s | 14,2 s |
| Quantos passam por hora | 300 | 254 |
| Quantos chegam por hora | 264 | 264 |

Com 12 segundos, a pista dá conta. Com 14,2, chegam mais do que passam, e a fila cresce dez caminhões por hora. Em 22 pistas e 50 minutos, foram cerca de **190 caminhões** parados na estrada, no escuro. Belmira, supervisora da praça, ligou três vezes para a central. A central não sabia que havia uma cópia.

### Por que ele esperou
Às 8h, Tibério perguntou, sem gritar: "por que você não parou?". Tibério conduz a migração. Ezequiel respondeu: "achei que ia passar". Era verdade, e não era tudo.

Em janeiro, uma colega tinha parado a cópia em uma noite parecida. Era alarme falso. Ninguém a repreendeu. No dia seguinte, porém, ela explicou o que fez em três reuniões, a seis pessoas, e ouviu de Tibério um comentário cansado: "que pena, estava em 94%". Ezequiel estava na sala. Aprendeu ali o preço de usar a primeira linha do guia.

Do lado de Tibério, a frase não era uma ameaça. Ele tinha prometido o fim da cópia para a sexta-feira e vinha de duas semanas dormindo mal. Nem se lembrava de tê-la dito.

E havia um problema de desenho, que nenhum dos dois tinha criado de propósito. A única opção do guia era **parar**. Parar significava perder a noite, retomar à mão e dar explicações. Entre "está tudo bem" e "derrubei a migração", não havia nada.

### O que a pesquisa diz sobre dar autoridade
Jop Havinga, Kym Bancroft e Andrew Rae acompanharam de perto equipes de uma companhia de água e observaram como elas decidiam interromper um trabalho. Interrompiam com frequência, em geral passando a tarefa a outra equipe. A decisão era tranquila quando podia ser vista como **o melhor jeito de terminar o serviço**. O estudo põe em dúvida que o melhor apoio seja o treino de assertividade ou uma política de "autoridade para parar", e sugere oferecer outros modos de concluir, que a própria equipe possa acionar [@havinga2021]. É uma empresa só, em trabalho de campo, e lemos o resumo. A frase do guia era exatamente uma política de autoridade.

Tibério começou por mudar as opções. O plantão ganhou três comandos: **devagar**, que baixa a cópia a um quarto do ritmo e não pede explicação; **pausa**, que retoma sozinha às 23h; e **parar tudo**, que chama alguém. "Devagar" é um modo de continuar.

Depois veio a escolha cara. Os caminhões começam antes das 5h todos os dias, e não naquele. Parar sempre às 4h45 tira uma hora e quinze de cada noite, e as doze noites viram **quinze**. A alternativa era confiar no comando novo e manter o prazo. Belmira pediu a primeira. A diretoria comercial esperava a segunda, porque o desconto para frotistas dependia do banco novo. Tibério escolheu as quinze noites e avisou no mesmo dia que a sexta-feira não valia mais. A campanha saiu sem o desconto. Ele também deu à praça de Belmira o telefone do plantão, que devia estar lá desde a primeira noite.

::: exercicio A manhã seguinte a um alarme falso
Na nona noite, Ezequiel usa "pausa" às 3h. De manhã, descobre-se que a lentidão vinha de um relatório, e não da cópia. Perdeu-se 1 hora e 45 minutos de avanço; as quinze noites tinham pouco mais de duas horas de sobra. Escreva a mensagem que Tibério manda ao grupo, em até cinco frases.
:::
::: solucao
Uma versão: "Às 3h, Ezequiel pausou a cópia porque as cancelas ficaram lentas. A causa era outra, um relatório das 3h, que vai mudar de horário hoje. Com a informação que ele tinha, pausar era o certo, e eu quero que a próxima pessoa faça igual. A pausa gastou quase toda a sobra do plano; a data continua a mesma, e a próxima perda vai mudá-la. Belmira, a praça sentiu alguma coisa entre 2h30 e 3h?"

**Correção, de 0 a 5.** Conta o fato antes do julgamento (1). Julga pela informação da hora, e não pelo desfecho (1). Diz o que muda no sistema, com data (1). Diz com franqueza o que a pausa custou, sem lamento (1). Procura quem estava na ponta (1). "Parabéns pela proatividade, mas vamos ter mais critério" vale zero: a segunda metade apaga a primeira, e o grupo só ouve a segunda.
:::

**Um degrau acima.** Quem é principal desconfia de um botão que nunca foi usado, e pergunta o que aconteceu com a última pessoa que o apertou. A diretora da concessionária acompanhava a obra por um único número, a porcentagem copiada, toda manhã às 9h. Ela nunca pediu a ninguém que ignorasse as filas. O painel dela pediu. Se ao lado dos 94% aparecesse "tempo na cancela, às 5h", a frase cansada de Tibério talvez fosse outra, e Ezequiel teria aprendido outra coisa.

## Trinta segundos parados não duram trinta segundos
Algumas etapas não gastam máquina: elas **trancam**. Criar um índice do jeito comum, no PostgreSQL, impede gravações na tabela até o fim. Há uma forma que não impede, com mais trabalho total e mais demora, e o próprio manual avisa que o processador e o disco extras podem atrasar as outras operações [@pgindice].

Durante a trava, as pessoas continuam chegando. Depois dela, o banco atende quem esperou **e** quem chega. É a mesma conta da cópia que precisa alcançar a origem, provada em [aula:migrarbanco], agora com gente no lugar de mudanças. Com chegada $w$ e capacidade $a$, uma trava de $D$ segundos incomoda durante $aD/(a-w)$ segundos.

| Clientes por segundo, com capacidade de 1.000 | Trava de 30 s incomoda por | Pessoas que esperaram |
|---|---|---|
| 200 | 38 s | 7.500 |
| 500 | 60 s | 30 mil |
| 800 | 150 s | 120 mil |

A mesma trava atinge dezesseis vezes mais gente com 800 pedidos por segundo do que com 200. Por isso as etapas que trancam merecem o vale da curva **mesmo quando** a cópia tem freio. E merecem a regra da decisão da aula: um tempo máximo de espera curto, desistir, tentar de novo. Desistir dez vezes às 3h é um registro no log. Insistir uma vez às 10h é uma tarde de telefone.

## A madrugada também é o horário de alguém
O plano manda a obra para a hora de menor movimento. Menor não é zero. Quem rastreia pacote às 3h costuma ser motorista, porteiro, enfermeira, quem trabalha à noite. Para essas pessoas, o serviço fica pior **sempre que usam**, durante semanas.

A promessa escrita em porcentagem do total não enxerga isso. Se a noite tem 3% dos pedidos, ela pode falhar inteira e o mês ainda fecha em 97%. Meça a promessa por faixa de hora, e olhe a pior. Avise quem usa de noite, em vez de publicar que "não haverá impacto relevante".

O outro lado da madrugada é quem trabalha nela. O freio automático existe também para que ninguém precise vigiar gráfico às quatro. Uma obra de treze noites com vigília humana não é um plano de capacidade: é um plano de cansaço, e a decisão mais difícil costuma cair na última noite.

## Quando este cuidado é demais
**Pouco volume.** Se a cópia inteira cabe em dez minutos de folga, um lote pequeno, uma pausa fixa e alguém olhando resolvem.

**Serviço que pode parar.** Um sistema fechado no domingo aceita a cópia sem freio, com a conferência feita sobre dado quieto. Pergunte antes de supor que não pode.

**Uma cópia de leitura disponível.** Se há uma réplica que não atende ninguém, copie dela. O cuidado muda de lugar: a réplica atrasa, e o log na origem se acumula.

**Máquina que se aluga por uma semana.** Dobrar o banco por sete dias pode custar menos do que o tempo de quem construiria um controlador. Faça a conta com as horas das pessoas dentro.

# agora
## O plano de capacidade da obra, preenchido
Uma página, da Vento Leste, com números inventados. Cada linha tem uma origem, e é ela que se discute na reunião.

| Campo | Valor | De onde veio |
|---|---|---|
| Promessa | 95% dos rastreios em até 300 ms, em janelas de 5 min | A de sempre |
| Piora permitida pela obra | 30 ms sobre a média das quatro semanas anteriores, na mesma hora | Decisão do atendimento e do negócio |
| Saturação do banco | 1.000 operações por segundo | Teste de carga com chegada aberta, em 12 de março |
| Teto | 800 | 80% da saturação |
| Clientes no pico | 900, às 10h | Medição de quatro semanas |
| Peças sem freio no pico | Captura, 16% por pedido | Ensaio de uma hora |
| Peça com freio | Cópia, em lotes de 45 ms | Ensaio com 15, 45 e 95 ms |
| Peça com hora marcada | Conferência, às 3h | Fora do pico |
| Volume | 1.500 unidades, os últimos 13 meses | O resto vai depois, sem data de cliente |
| Previsão | 3 noites em metade das vezes, 5 em 95% | Simulação, com noites perdidas |
| Passo final | Troca de tabela; no máximo 2 réplicas ao mesmo tempo | Lição do caso do GitHub |
| Quem para | Qualquer pessoa do plantão, com o comando na primeira linha do guia | Testado em 14 de março |
| Se parar e não voltar | Limitar repetições; recusar relatórios; depois, histórico | Ordem escrita com Benedita |
| Telefone | Duas pessoas a mais nas três primeiras manhãs | Pedido do atendimento |

A tabela já traz a má notícia. Às 10h, os clientes sozinhos passam do teto, e a captura soma mais. Pelo que a parte anterior mostrou, **esta obra não pode ligar a captura assim**. A primeira linha do plano de verdade é: aumentar o banco, ou aliviar o pico, antes de começar. Um bom plano é aquele em que isso aparece no papel, e não na terça-feira.

## Três ensaios antes da primeira noite
**O do limite.** Em uma cópia do ambiente, suba a carga com chegada aberta até a promessa quebrar. Anote o ponto. Repita com a captura ligada.

**O do lote.** Com carga de clientes parecida com a real, rode a cópia com três tamanhos de lote. Olhe o p95 das pessoas e o avanço. Escolha o maior lote que não aparece no primeiro.

**O do botão.** Em produção, com a cópia andando devagar, peça a alguém que não participou do projeto que a pare, só com o guia. Conte o tempo. Depois faça a cópia retomar e confira se ela continuou de onde estava.

O terceiro parece o menos técnico. É o que mais falha.

## Exercícios
::: exercicio 1. A folga que não era
Um banco com dois servidores iguais trabalha a 45% cada um. O uso máximo aceitável é de 80%. A equipe calcula folga de 35 pontos em cada servidor para a cópia. O que está errado, e qual é a folga?
:::
::: solucao
Se um servidor cair, o outro recebe 90%, acima do máximo. O limite antes da queda é $80\% \times 1/2 = 40\%$. O uso atual já o ultrapassa em 5 pontos: não há folga, e há um problema anterior à migração. Três saídas: um terceiro servidor, cujo limite por servidor passa a 53% e cujo uso cai para 30%, com 23 pontos de folga; aceitar por escrito que, durante a obra, a queda de um servidor derruba o serviço; ou uma cópia que para sozinha e na hora quando um servidor cai. A terceira só vale se o uso dos clientes, sem cópia, couber em um servidor, e aqui não cabe.
:::

::: exercicio 2. O tamanho do lote
Cada lote tem 8 ms de custo fixo. A promessa permite que a obra some no máximo 20 ms à espera média. No modelo de uma atendente, qual é o maior lote, e qual é o aproveitamento? O gerente pede 95% de aproveitamento. Quanto isso custa às pessoas?
:::
::: solucao
A obra soma metade da duração do lote. Para 20 ms, o lote dura 40 ms, com $40-8=32$ de trabalho útil: aproveitamento de 80%.

Para 95%, o custo fixo é 5% da duração: $8/0{,}05 = 160$ ms. A espera somada vai a 80 ms, quatro vezes o permitido. A cópia ficaria $95/80 = 1{,}19$ vez mais rápida. Mostre as duas frações juntas: 19% mais rápido, 300% a mais de espera.
:::

::: exercicio 3. O freio que balança
Você mede que cada lote por minuto a mais soma 0,8 ms ao tempo de resposta, de madrugada. O $K$ está em 1,0. (a) O freio é estável? (b) Às 10h, a mesma mudança soma 3 ms. E agora? (c) Que $K$ serve para as duas horas sem oscilar em nenhuma, e o que se perde?
:::
::: solucao
(a) $KG = 0{,}8$: estável, sem passar da meta. (b) $KG = 3$: fora do intervalo. O fator é $-2$, e cada passo dobra a distância. Na prática, a cópia vai a zero, volta alta demais, vai a zero outra vez. (c) Para $KG\le1$ às 10h, $K \le 1/3$. De madrugada, $KG = 0{,}27$, e a distância até a meta cai 27% por passo: leva 8 passos para chegar a 10% da distância inicial, porque $0{,}73^{7} = 0{,}11$ e $0{,}73^{8}=0{,}08$. Perde-se um pouco de folga a cada mudança de carga. É um seguro barato.
:::

::: exercicio 4. Demonstração: nenhum plano com o mesmo teto entrega mais cedo em média
A carga dos clientes é incerta. Mostre que, seja qual for a curva que aconteça, o plano "usar toda a folga" termina no mesmo dia ou antes de qualquer outro que respeite o teto. Conclua sobre a data média. Depois diga por que isso **não** prova que ele é o melhor plano.
:::
::: solucao
Fixe uma curva qualquer. O teorema da parte anterior vale para ela: o plano que usa toda a folga termina em $T$, e nenhum outro antes de $T$. Isso vale para **cada** curva possível. A média de números que são todos menores ou iguais é menor ou igual, então a data média também não é maior, e o mesmo vale para o percentil 95.

Não prova que é o melhor porque a única medida usada foi a data. Copiar até encostar no teto o tempo todo deixa o serviço sem espaço para um salto que dure menos do que a reação do freio. Dois planos que respeitam o teto podem expor as pessoas a riscos diferentes. O teorema diz o preço da prudência, em dias; não diz se vale pagar.
:::

::: exercicio 5. Leia a tabela da B2W
Na tabela das quatro estratégias, "aumentar quando enche" usou 4,02 servidores em média e teve mais segundos ruins do que quatro fixos. (a) Como é possível, se teve pelo menos a mesma máquina? (b) Dez servidores fixos tiveram menos segundos ruins do que "aumentar antes". Por que alguém ainda escolheria a segunda? (c) O que você precisaria saber para usar esse resultado na sua empresa?
:::
::: solucao
(a) A mudança dos dados gasta capacidade. Ela começou com o sistema cheio, e somou carga quando não havia folga. Média de máquinas igual não quer dizer capacidade igual na hora que importa.

(b) Por custo: metade das máquinas em média, 5,05 contra 10. E o artigo registra que dez não bastariam em um dia como a Black Friday. A escolha depende do preço de um segundo ruim.

(c) Se a sua curva se repete como a deles; se mover dados pesa tanto quanto no banco usado, que fica na memória; quanto dura uma mudança no seu volume; e quantas vezes por ano o dia foge da curva. Os números absolutos não se transferem, porque o ensaio correu dez vezes mais rápido do que o tempo real.
:::

::: exercicio 6. A trava das nove
Uma etapa segura uma trava por 20 segundos. Chegam 600 pedidos por segundo, e o banco atende 1.000. Quanto tempo dura o incômodo e quantas pessoas esperam? Os programas dos clientes desistem em 5 segundos e tentam de novo, até três vezes. O que muda?
:::
::: solucao
Sem repetição, o incômodo dura $20 \times 1.000/(1.000-600) = 50$ segundos, e $600 \times 50 = 30$ mil pedidos esperam.

Com repetição, cada pessoa que chegou no começo da trava pode gerar até quatro pedidos antes do fim, e o banco pode ainda estar guardando os que ela abandonou. Se em média forem 2,5 pedidos por pessoa durante a trava, a fila no fim tem $600 \times 20 \times 2{,}5 = 30$ mil em vez de 12 mil. Para esvaziá-la a 400 por segundo, são 75 segundos em vez de 30, e só se as repetições pararem. Se continuarem, a chegada passa de 1.000 e a fila não acaba. O número 2,5 é suposto. A lição é que a conta sem repetição é o **melhor** caso.
:::

## Um caso com mais de uma resposta defensável
::: exercicio 7. Questão de qualificação: a matrícula de Pedra Branca
A rede municipal de Pedra Branca é fictícia. O banco de matrículas precisa sair de um servidor cujo contrato de suporte acaba em **31 de janeiro**. A matrícula do ano seguinte abre em **5 de janeiro**, às 8h, e é o pico do ano. Hoje é 1º de dezembro. O que se sabe:

- Fora do período de matrícula, os clientes usam 30% do banco de dia e 5% à noite. No pico de matrícula do ano passado, usaram 92%, por três manhãs.
- A cópia do histórico, em ensaio às 2h, levaria 9 noites. O ensaio não mediu o tempo de resposta das pessoas.
- A captura de mudanças soma 12% ao que os clientes usam.
- O fornecedor aceita prorrogar o suporte por 60 dias, pelo dobro do preço mensal.
- A secretaria quer "tudo novo na abertura da matrícula", e já disse isso em entrevista.
- A equipe tem duas pessoas, e uma delas sai de férias em 20 de dezembro.
- A cópia de segurança noturna usa 40% do banco, da 1h às 4h. Ela não aparece no ensaio, que foi feito em uma noite em que ela falhou.

Escreva a recomendação, em até uma página, com o plano, o que pode dar errado e o que dizer à secretaria.
:::
::: solucao Uma resposta defensável, comentada
**O fato que muda a conta.** O ensaio foi feito sem a cópia de segurança. Com ela, a madrugada tem três horas com menos folga, e as 9 noites não valem. Se o teto for de 80%, da 1h às 4h a folga cai de 75 para 35 pontos. O primeiro passo é refazer o ensaio em uma noite normal, medindo o p95 das pessoas.

**O pico não comporta a convivência.** Com 92% no pico, a captura soma 11 pontos e leva a 103%. Então não se pode chegar a 5 de janeiro **no meio** da migração. Há dois planos limpos: terminar tudo antes, com sobra, ou não começar a captura até a matrícula acabar.

**Plano A, terminar antes.** Refazer o ensaio até 5 de dezembro. Copiar de 8 a 19, enquanto as duas pessoas estão. Trocar em um fim de semana de dezembro. O destino passa pela primeira semana frio e com uma pessoa só, e o pico é a sua primeira prova de verdade. Só serve se o destino passar por um teste de carga de matrícula **antes** da troca.

**Plano B, prorrogar.** Pagar 60 dias de suporte. Atravessar a matrícula no banco conhecido, sem captura. Migrar em fevereiro, com as duas pessoas, curva baixa e tempo para ensaiar. O custo é conhecido e tem teto.

**A escolha.** Defendo o B, com um critério para mudar de ideia: se até 12 de dezembro o ensaio novo couber em sete noites **e** o destino aguentar 120% do pico do ano passado, o A volta. O motivo é assimetria: o erro do B custa um valor escrito no contrato; o erro do A custa famílias sem matrícula na manhã em que todas tentam.

**À secretaria:** "O portal novo pode abrir na matrícula. O banco por trás dele muda em fevereiro. Prorrogar custa X e protege as três manhãs mais importantes do ano." A frase dada em entrevista fica verdadeira, se o portal puder ser separado do banco. É preciso verificar isso antes de escrever.

**Outra resposta defensável** é o A, para quem tem o teste do destino pronto e considera que um servidor antigo a 92% também é um risco. Ela precisa dizer o que acontece se, em 20 de dezembro, a cópia estiver em 80%.

**Critérios de correção.** Cópia de segurança identificada como falha do ensaio (2 pontos). Conta da captura no pico (2). Nenhuma proposta atravessa o pico com a captura ligada (2). Critério e data para trocar de plano (1). Férias e tamanho da equipe tratados como capacidade (1). Mensagem honesta à secretaria (1). Destino testado, e não só a origem (1). Perde pontos quem usa as 9 noites sem ressalva.
:::

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** Em relatos públicos de incidentes ligados a mudanças de dados, o que falhou foi a carga somada ou a capacidade retirada?

**Método.** Reúna de 30 a 50 relatos publicados pelas próprias empresas, de 2018 em diante, em que uma migração, uma carga inicial ou uma mudança de estrutura aparece na sequência de eventos. Para cada um, registre: o recurso que faltou, se havia gráfico dele, em que etapa ocorreu (cópia, retomada, troca final, volta), se parar a cópia resolveu, e quanto tempo levou para achar a causa. Duas pessoas classificam separadas.

**Dado.** Só textos públicos, com data de acesso.

**Ameaças à validade.** Empresas que publicam são poucas e parecidas entre si. Relatos de sucesso não entram, então o estudo descreve **como** falha, e não **quanto** falha. O relato foi escrito por quem tem interesse em parecer competente. E a palavra "migração" pode não estar no texto; busque também pelos nomes das etapas.

**O que já valeria o trabalho.** Uma lista dos recursos que faltaram sem que houvesse gráfico, com a frequência de cada um.

# lembrar
## O que está firme e o que é aposta
**Provado aqui, sob hipóteses escritas.** Um lote que não se interrompe soma metade da sua duração à espera média, em qualquer hora. A regra do freio só acalma com $0<KG<2$. Usar toda a folga até o teto é o plano mais rápido entre os que o respeitam.

**Medido, em laboratório ou em um serviço só.** A curva que explode acima de um ponto, no Slacker. Reagir tarde pior do que não reagir, com a carga da B2W. A gravação comum 67% mais lenta durante as mudanças do Google. São sistemas específicos; leve a forma, e não o número.

**Relatado por quem viveu.** GitHub, PostHog, Honeycomb. Textos escritos pela própria empresa, sem revisão externa.

**Escolha.** Os 80% de teto, os 65% de alvo, os 15% de noites perdidas. São pontos de partida razoáveis, e a sua medição vale mais.

## Prometer antes ou reagir na hora?
::: debate Duas escolas para o mesmo banco
**Realimentação.** Não é preciso conhecer o recurso que manda nem prever o dia. Olhe para quem espera e ajuste. É a posição do Slacker e do Aqueduct, e funciona em um banco que ninguém entende por inteiro [@barker2012, p. 436; @lu2002, p. 220].

**Previsão.** Reagir é admitir que alguém já esperou. Se o dia se repete, dá para agir antes, e a demora em agir custa mais do que a máquina extra [@taft2018, p. 206].

**O que as separa.** A primeira erra quando a reação é mais lenta do que o surto, ou quando o sinal mente. A segunda, no dia que não se parece com os outros. Os próprios autores da P-Store defendem as duas juntas, com ajuste manual para datas conhecidas [@taft2018, p. 206]. Para uma migração, a divisão que esta aula recomenda: a previsão monta o calendário e proíbe datas; a realimentação manda no minuto.
:::

## Problemas em aberto
::: aberto Um freio que se ajusta sozinho e não se engana
**Estado.** O Aqueduct deixou o autoajuste como trabalho futuro em 2002, junto com um controle que limitasse ao mesmo tempo a média e a fração de janelas ruins [@lu2002, p. 229]. O Slacker ajustou os seus parâmetros à mão, dez anos depois, e aponta o controle adaptativo como caminho [@barker2012, p. 442]. Não encontramos, nesta busca, uma ferramenta de migração de uso geral que documente esse ajuste.

**Como investigar.** Em um banco de teste, comparar três freios (fixo, com $K$ constante, com $K$ ajustado) sob a mesma curva de um dia. **Medida:** fração de janelas ruins e horas de cópia. **Ameaça:** a curva de laboratório é mais regular do que a de um serviço.
:::

::: aberto Prever o efeito de copiar antes de copiar
**Estado.** Descobrir qual recurso limita, e como ele responde à carga somada, é descrito como difícil pelos autores do Slacker, que preferiram não tentar [@barker2012, p. 436]. O caso da PostHog mostra um limite que nem era medido.

**Como investigar.** Reunir ensaios em que se conhece a velocidade da cópia e o tempo de resposta, em vários bancos, e testar se poucas medidas feitas em carga baixa preveem o ponto de ruptura. **O que mudaria a conclusão:** um método que acertasse o ponto com erro de 10% tornaria desnecessário o ensaio do limite.
:::

## O que faria esta aula mudar de conselho
Se os bancos passassem a isolar de verdade a carga de fundo, por recurso e com garantia, o freio do lado de fora perderia a razão de existir. Se estudos com muitas empresas mostrassem que o passo final causa poucos incidentes, a ênfase nele seria exagero de três casos famosos. E se dobrar a máquina por uma semana ficasse quase gratuito, a maior parte destas contas serviria só para a troca final.

## Sete perguntas para segunda-feira
1. Qual recurso acaba primeiro quando a carga sobe? Quem testou, e em que dia?
2. Quanto as peças **sem freio** somam no pior horário?
3. Quanto dura o maior lote da nossa cópia?
4. Quem pode parar a cópia, e em quantos segundos já parou, em um teste?
5. Quantas réplicas podem travar ao mesmo tempo no passo final?
6. Que data prometemos: a de metade das vezes ou a de 95% das vezes?
7. Quem usa o serviço às três da manhã, e quem vai avisar essa pessoa?

## Se você guardar quatro frases
A migração é um cliente novo e enorme. Dê a ela limite, horário e nome.

Quem chega espera metade do lote, até de madrugada. Lote pequeno é gentileza.

O freio ouve as pessoas, e não o relógio. E é ajustado para a pior hora.

O passo final não soma carga: tira capacidade. Guarde a melhor atenção para ele.
