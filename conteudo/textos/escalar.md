# ideia
## Um sistema é uma lista de recursos, e o teto é o menor quociente

A parte curta calcula dois tetos e fica com o menor. A forma geral serve para qualquer quantidade de recursos.

::: definicao Demanda, capacidade e gargalo
A **demanda** $D_i$ de um recurso $i$ é o tempo que um pedido ocupa dele, somando todas as visitas. O recurso tem $m_i$ unidades iguais, como núcleos, discos ou conexões. A vazão máxima que ele permite é $m_i / D_i$. O **gargalo** é o recurso com o menor valor, e a vazão do sistema obedece a $X \le \min_i \dfrac{m_i}{D_i}$.
:::

**Com essa conta**, as duas formas de escalar viram duas operações. Escalar **para cima** troca a unidade por outra mais rápida: $D_i$ diminui. Escalar **para os lados** acrescenta unidades: $m_i$ aumenta. Em uma conta de vazão as duas fazem o mesmo efeito. Elas se separam em quatro pontos que a conta não mostra: o tempo de cada pedido, o custo de coordenar as unidades, o preço e o que acontece quando uma unidade quebra. O resto desta aula trata desses quatro pontos.

A definição também explica o caso do Banco Alameda. Para a aplicação, $m = 4$ núcleos por máquina e $D = 12$ ms. Para o banco, $m = 1$ e $D = 2$ ms. Comprar máquinas muda um $m$ que já não aparece no mínimo.

## Em 1990, a palavra "escalável" ainda não tinha definição aceita

Em 1990, Mark Hill tentou definir escalabilidade com rigor e concluiu que não conseguia. A primeira tentativa, exigir eficiência total em todo algoritmo e todo tamanho, exclui qualquer máquina. A segunda, comparar com uma máquina teórica, depende da máquina escolhida. Ele terminou com um desafio à comunidade: definir a palavra com rigor ou parar de usá-la para descrever sistemas [@hill1990, p. 20].

Outros responderam com definições mais modestas, e cada uma mede uma coisa.

| Quem | O que mede | Pergunta que responde |
|---|---|---|
| DeWitt e Gray (1992), aceleração | Mesmo trabalho, sistema $N$ vezes maior | Termino a mesma tarefa em $1/N$ do tempo? |
| DeWitt e Gray (1992), crescimento | Trabalho e sistema $N$ vezes maiores | Atendo $N$ vezes mais no mesmo tempo? |
| Gunther (2008), capacidade relativa | Vazão com $p$ unidades dividida pela vazão com uma | Quanto rende a próxima unidade? |
| Herbst, Kounev e Reussner (2013), elasticidade | Quanto o recurso oferecido acompanha a demanda ao longo do tempo | Cresço **e diminuo** na hora certa? |

A distinção entre as duas primeiras linhas evita uma discussão comum [@dewitt1992, p. 4]. Um relatório que demora uma hora pede aceleração. Um caixa com o dobro de clientes pede crescimento. Muitas transações pequenas e independentes crescem bem para os lados. Uma tarefa única e grande encontra logo a parte que não se divide.

Hill deixou também um conselho prático que continua útil. Para ele, quem projeta uma arquitetura deveria pensar em uma faixa de dez a vinte vezes o tamanho atual, e quem implementa, em duas a quatro vezes. O melhor projeto para um tamanho enorme não tem por que ser o melhor para o seu [@hill1990, p. 20].

## Quatro confusões que saem caro

**Escalável e rápido.** Um sistema pode dobrar de vazão a cada vez que dobra de máquinas e, mesmo assim, perder para um programa bem escrito em um computador só. A parte "Quebre" mostra casos medidos.

**Escalável e elástico.** Escalabilidade não fala de tempo: ela diz que, com mais recurso, o sistema dá conta. Elasticidade pergunta com que rapidez e precisão o recurso acompanha a demanda, e tem a escalabilidade como condição [@herbst2013]. A definição de nuvem do NIST trata a elasticidade rápida como característica essencial, **para fora e para dentro** [@nist800145]. Quem só cresce paga o pico o mês inteiro.

**Mais máquinas e mais disponibilidade.** Quatro máquinas em que três bastam para a carga sobrevivem à queda de uma. Quatro máquinas em que as quatro são necessárias quebram com mais frequência do que uma. A quantidade não protege: o que protege é a sobra.

**Uma máquina e um sistema sem coordenação.** Uma máquina de 48 núcleos também é um conjunto de processadores que trocam mensagens, pela memória. Os problemas de quem escala para os lados aparecem dentro dela. É por isso que as leis da parte "Linhas" servem para núcleos e para servidores.

# imagine
## O que a pizzaria ensina e o que ela esconde

A pizzaria acerta o principal: o dinheiro foi para o recurso visível, e o limite estava em outro. Ela esconde três coisas.

Se a dona contratar uma segunda pessoa para a massa, as duas vão disputar a mesma bancada e a mesma farinha. Com cinco pessoas, elas passam parte do tempo pedindo licença. A analogia mostra o gargalo, mas não o custo de **coordenar**.

Ela também esconde que o gargalo **anda**. Com duas pessoas na massa, o limite pode passar para a entrega. Cada compra certa cria o próximo limite.

E esconde a alternativa mais barata, que é mudar a receita: massa preparada de manhã. Nenhum forno e nenhuma contratação, só menos trabalho no recurso apertado na hora do pico.

# preveja
## A intuição estende a reta

De uma máquina para duas, a vazão foi de 333 para 500. Muita gente espera que de 4 para 8 ela ao menos cresça um pouco. A estimativa estende uma reta a partir dos primeiros pontos, e os primeiros pontos de uma curva de escala são sempre os mais parecidos com uma reta. O exercício 3 mede esse efeito: até quatro máquinas, uma curva com coordenação e uma sem ela diferem em 2%.

## Até especialistas erram o nome do gargalo

O caso mais instrutivo vem de análise de dados. Em 2015, Kay Ousterhout e colegas examinaram três ideias aceitas na área: que a rede limita, que o disco limita e que tarefas atrasadas pesam muito. Eles registraram quanto tempo cada tarefa do Spark passou **parada** esperando cada recurso e recalcularam a duração como se esse recurso fosse infinitamente rápido.

Eliminar a espera por rede encurtaria os trabalhos em no máximo 2%, na mediana. Eliminar a espera por disco, no máximo 19%. O processador era o limite com mais frequência [@ousterhout2015, p. 293]. Os autores avisam que mediram poucas cargas, em grupos de 5 a 20 máquinas, e que o resultado não representa todos os casos. O que se transfere é o **método**: perguntar quanto o total melhoraria se um recurso fosse infinito. Se a resposta for 2%, a compra está recusada.

A mesma pergunta cabe em uma linha para o Banco Alameda. Com processador infinito, a vazão continua em 500. Com banco infinito, ela passa a 1.333 com quatro máquinas. A conta dá o nome do gargalo sem depender de opinião.

## A compra já foi anunciada, e o gargalo é de outra pessoa
A pergunta do recurso infinito responde em uma linha o que limita. Ela não diz como contar isso a quem já prometeu outra coisa. A cena é composta e fictícia, com números inventados.

Uma rede de cinemas vende ingressos pela internet. Na última grande estreia, a venda travou por 50 minutos. Evaristo, diretor comercial, anunciou aos donos das salas: "para a próxima, no dia 14 de maio, vamos de 4 para 10 servidores". A plateia aplaudiu. O contrato custa R$ 37.800 por mês.

Lindalva, a engenheira que vai instalar as máquinas, faz a conta antes. Cada venda ocupa 40 ms de processador, e cada servidor tem 8 núcleos: hoje são 800 vendas por segundo, e com 10 servidores seriam 2.000. Depois da aplicação, toda venda passa pelo mapa de assentos, que grava uma poltrona por vez em 2,5 ms: **400 por segundo**. Com 4 servidores ou com 10, saem 400.

O mapa de assentos é da equipe de Dagmar.

### Por que ninguém disse antes
Lindalva leva a conta ao próprio chefe e ouve: "a verba já saiu, instala". Há razões por trás da frase.

Evaristo deu a palavra em público, diante de quem perdeu dinheiro na estreia. Servidor é algo que se mostra. "Mexer no mapa" não aparece em foto nenhuma, e voltar atrás parece fraqueza.

Dagmar pediu duas pessoas em março para rever o mapa, e o pedido foi negado. Agora alguém quer escrever em um documento que "o gargalo é a equipe dela". Ela lê a frase como sentença. Tem quatro pessoas e uma auditoria em curso.

Repare no que a linguagem técnica faz sem querer. **"Gargalo" nomeia um recurso, e quem ouve costuma entender uma pessoa.** Lindalva troca o título do documento de "O gargalo é o mapa de assentos" para "Quantas vendas por segundo cabem na estreia, e o que muda esse número".

### Por que a solução anunciada quase sempre é uma compra
Fillon e colegas repetiram experimentos em que pessoas propõem melhorias, com 477 adultos franceses. Elas deram 1.155 ideias de acrescentar alguma coisa e 297 de tirar. Quando a instrução lembrava que também era possível tirar, mais gente teve ao menos uma ideia desse tipo [@fillon2025, p. 1].

São tarefas de laboratório, sem verba nem plateia, e o estudo não diz que tirar é melhor. Muitas vezes o certo é comprar. Para esta aula, ele sugere uma pergunta barata, feita **antes** do anúncio: "o que poderíamos deixar de fazer?". No mapa, havia algo. Cada venda gravava a poltrona duas vezes, uma ao escolher e outra ao pagar. Juntar as duas leva o tempo para 1,25 ms, e o limite sobe para 800.

### Três caminhos até o dia 14
| Caminho | Vendas por segundo | O que se perde |
|---|---|---|
| Instalar os 6 servidores, como anunciado | 400 | R$ 37.800 por mês, e a palavra de Evaristo outra vez, no dia da estreia |
| Cancelar tudo e só rever o mapa | 800, sem folga nenhuma | se um servidor cair, volta a 600; e Evaristo se desmente sozinho |
| Rever o mapa e instalar 1 servidor | 800, mesmo com um servidor a menos | cinco semanas da equipe de Dagmar, e a auditoria atrasa |

Lindalva recomenda o terceiro e leva Dagmar junto à reunião, com o combinado de que é ela quem explica o mapa. A promessa muda de forma. Em vez de "10 servidores", Evaristo passa a dizer "o dobro de vendas por segundo". É o que os donos das salas queriam desde o começo, e dá para medir antes da data.

O preço fica escrito. Uma das duas pessoas que Dagmar pediu em março chega agora, paga com parte do que não foi gasto. A auditoria ganha três semanas de prazo, e alguém precisa pedir isso a quem audita. E, se a estreia passar de 800 por segundo, vai haver fila do mesmo jeito. Lindalva diz isso na reunião, e não no dia 15.

::: exercicio Conteste uma compra já anunciada
Seu diretor anunciou uma compra que, pela sua conta, não aumenta a vazão. O recurso que limita é de outra equipe. Escreva o que diria a ele, em até seis frases, antes de falar com mais alguém.
:::
::: solucao
Uma versão: "Evaristo, o que você prometeu às salas foi que a estreia não vai travar, e eu quero que isso aconteça. Pela medida de hoje, 4 servidores aguentam 800 vendas por segundo, e a gravação das poltronas aguenta 400. Com 10 servidores, continuam saindo 400. Dá para dobrar esse número mudando a gravação, em cinco semanas, com a equipe da Dagmar, que pediu gente para isso em março. Posso mostrar o teste amanhã, em 15 minutos? Se ele der mais de 400, eu estava errada e instalo os seis."

**Correção, de 0 a 5.** Começa pelo objetivo da promessa, e não pelo erro (1). Dá os dois limites com número (1). Não transforma a outra equipe em culpada (1). Oferece um teste que pode provar que você está errada, com data (1). Traz um caminho que ele consiga anunciar (1).
:::

**Um degrau acima.** Uma principal conversa com a dona do recurso **antes** de escrever o nome dele em um documento. Uma diretora lê a cena de trás para a frente: em março, a empresa recusou duas pessoas para o mapa, e em abril achou R$ 37.800 por mês para servidores. Quem aprovou as duas coisas ensinou às equipes que pedido de gente se nega e pedido de máquina se aplaude.

# rodar
## Perto do limite, a mudança não é um degrau

A conta da aula corta a vazão em 500 e não diz nada sobre o tempo de resposta. Um modelo um pouco mais completo mostra os dois. Imagine que cada pessoa faz um pedido, recebe a resposta, pensa por 1 segundo e pede de novo. O programa acrescenta uma pessoa por vez e calcula quanto cada uma espera em cada recurso. A cada passo, ele usa a regra de que quem chega a uma fila encontra, em média, a fila que existiria com uma pessoa a menos. A regra vale para um número fixo de clientes e serviço de duração exponencial. O modelo supõe ainda que cada núcleo tem a própria fila.

::: experimento Vazão e resposta com duas, quatro e oito máquinas
```python rodar
def vazao(maquinas, pessoas, pensar=1000, banco=2):
    filas = [12 / (4 * maquinas)] * (4 * maquinas) + [banco]
    ocupadas = [0.0] * len(filas)
    for n in range(1, pessoas + 1):
        tempos = [d * (1 + q) for d, q in zip(filas, ocupadas)]
        por_ms = n / (pensar + sum(tempos))
        ocupadas = [por_ms * t for t in tempos]
    return por_ms * 1000, sum(tempos)


print("pessoas  máquinas  pedidos/s  resposta em ms")
for pessoas in (100, 400, 800):
    for maquinas in (2, 4, 8):
        x, r = vazao(maquinas, pessoas)
        print(f"{pessoas:7} {maquinas:9} {x:10.0f} {r:15.0f}")
```
As demandas são as da aula: 12 ms de processador e 2 ms de banco por pedido.
:::

**Com 100 pessoas**, nada limita, e as três configurações são equivalentes. Com 800, o banco manda, e as três voltam a ser iguais, agora com 600 ms de espera. O meio é o trecho interessante. Com 400 pessoas, passar de 2 para 8 máquinas quase não muda a vazão, de 386 para 391, mas reduz a resposta de 37 para 23 ms.

Isso corrige uma leitura apressada da aula. Máquinas a mais **não aumentam o teto**, mas podem reduzir a fila do processador antes de o teto chegar. Quem mede só a vazão conclui que a compra foi inútil. Quem mede só a resposta em carga média conclui que ela resolveu. As duas pessoas vão se surpreender no dia de pico.

O modelo dá ainda uma conta de bolso. Sem espera nenhuma, um pedido leva $D = 14$ ms e a pessoa pensa por $Z = 1.000$ ms. A vazão não passa de $N/(D+Z)$, com $N$ pessoas, nem de 500. As duas retas se cruzam em $N^* = 500 \times 1{,}014 = 507$ pessoas. Abaixo disso, o sistema tem folga. Acima, cada pessoa nova só aumenta a fila.

```svg alt="Gráfico de vazão pelo número de pessoas: uma reta inclinada de folga e uma reta horizontal em 500 do banco se cruzam em 507 pessoas; a curva do modelo acompanha a primeira, dobra perto do cruzamento e se aproxima da segunda" legenda="As retas tracejadas são os dois tetos. A curva azul é a vazão do modelo com quatro máquinas. O joelho, em 507 pessoas, separa a região em que faltam pessoas da região em que falta banco."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M50 24V210H384" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M50 210L262 42" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5" fill="none"/><path d="M50 60H384" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5" fill="none"/><path d="M50.0 210.0L87.3 180.5L124.7 151.0L162.0 121.8L180.7 107.3L199.3 93.0L210.6 84.6L221.8 76.6L233.0 69.2L239.3 65.6L247.9 62.1L259.1 60.2L274.0 60.0L292.7 60.0L311.4 60.0L348.7 60.0L382.3 60.0" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="239" cy="60" r="6" fill="#f472b6"/><path d="M239 66V210" stroke="#f472b6" stroke-width="1.5" stroke-dasharray="3 4"/><text x="239" y="229" font-size="16" fill="#f472b6" text-anchor="middle" font-weight="700">507</text><text x="330" y="50" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">banco: 500/s</text><text x="112" y="126" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">folga</text><text x="312" y="100" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">vazão do modelo</text><text x="217" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">pessoas usando ao mesmo tempo</text><text x="58" y="22" font-size="15" fill="#a9b7c6">pedidos por segundo</text></svg>
```

## Com a mesma capacidade total, uma unidade grande responde melhor

Oito núcleos de velocidade 1 ou um de velocidade 8? O teto de vazão é igual. O tempo de resposta não é.

::: teorema Uma rápida contra várias lentas
Considere chegadas de Poisson com taxa $\lambda$ e serviço exponencial. Um servidor de taxa $m\mu$ tem tempo médio de resposta menor ou igual ao de $m$ servidores de taxa $\mu$ com fila única, para todo $\lambda < m\mu$.
:::

::: demonstracao
Nos dois sistemas, o número de pedidos presentes sobe uma unidade com taxa $\lambda$. Com $n$ pedidos, ele desce com taxa $m\mu$ no servidor único e com taxa $\min(n, m)\mu$ no grupo, que nunca é maior. No equilíbrio, a razão entre as chances de haver $n$ e $n-1$ pedidos é $\lambda$ dividido pela taxa de descida em $n$. Essa razão é maior ou igual no grupo para todo $n$. Logo, a distribuição do grupo põe mais peso em números grandes, e o número médio de pedidos nele é maior ou igual. Pela lei de Little, o tempo médio é esse número dividido por $\lambda$, que é o mesmo nos dois.
:::

**A causa é visível na demonstração.** Quando há menos de $m$ pedidos, o grupo deixa servidores parados, e o servidor único usa toda a força em quem está lá. A tabela usa como unidade o tempo de serviço de um servidor lento, com $m = 8$:

| Ocupação | Um servidor 8 vezes mais rápido | Oito lentos, fila única | Oito lentos, filas separadas |
|---|---|---|---|
| 30% | 0,18 | 1,00 | 1,43 |
| 50% | 0,25 | 1,01 | 2,00 |
| 80% | 0,63 | 1,29 | 5,00 |
| 95% | 2,50 | 3,11 | 20,00 |

A última coluna traz a lição mais aplicável. Dividir os pedidos ao acaso entre oito filas separadas custa **oito vezes** o tempo do servidor único, em qualquer ocupação. Boa parte do que se perde ao escalar para os lados não vem de ter muitas máquinas. Vem de ter muitas filas.

O teorema tem limites. Ele supõe que existe uma máquina oito vezes mais rápida para **um** pedido. Hoje, máquina maior costuma significar mais núcleos, e não núcleos muito mais rápidos. Nesse caso, escalar para cima é a coluna do meio: fila única, com memória compartilhada. Ainda é bem melhor que a última.

## Quando o recurso apertado é um item só

A conta $m_i/D_i$ supõe que o trabalho se espalha por igual entre as $m_i$ unidades. Se uma fração $s$ dos pedidos vai para o mesmo item, e um item mora em uma única parte, a parte dele recebe pelo menos $s$ do total. A vazão fica limitada a $1/(s D)$, **qualquer que seja o número de partes**. Com 10% dos pedidos em uma conta muito movimentada, mais de dez partes não ajudam a gravação.

A equipe do DynamoDB relata esse caso em produção: tabelas em que a capacidade contratada era suficiente no total, e pedidos eram recusados mesmo assim, porque o tráfego se concentrava em poucos itens. Outro efeito vinha da própria divisão. Ao partir uma tabela que cresceu em tamanho, cada parte ficava com menos vazão, e a aplicação piorava [@elhemali2022, seção 4]. Escolher a chave de divisão é assunto da aula sobre dividir os dados.

## Réplicas de leitura obedecem à lei de Amdahl

Uma resposta comum para um banco no limite é acrescentar réplicas. Quanto isso rende? Suponha que uma fração $w$ dos pedidos grava e que cada gravação precisa ser aplicada em **todas** as réplicas. As leituras se repartem entre $n$. Se cada máquina aguenta $c$ operações por segundo e a vazão total é $X$, cada uma faz $wX + (1-w)X/n$. Igualando a $c$:

$$ X = \frac{c}{w + \frac{1-w}{n}} $$

É a fórmula do desafio da aula, com a fração de gravações no lugar da coordenação. Com 5% de gravações, o teto é 20 vezes a vazão de uma máquina. Com 30%, é 3,3 vezes, e quatro réplicas já entregam 2,1. Com 100%, réplica nenhuma ajuda, e só resta reduzir, trocar por uma máquina maior ou dividir os dados.

A conta supõe leitura e gravação com o mesmo custo e ignora a mensagem entre as máquinas. Ela deixa claro o que perguntar antes de comprar réplicas: **qual é a proporção de gravações no pico?** O preço em leituras atrasadas fica para a aula sobre réplica e atraso.

A decisão do Banco Alameda ataca o outro termo. Cada gravação tem um custo fixo $F$, como confirmar no disco, e um custo variável $v$ por registro. Juntando $b$ registros em uma confirmação, a demanda por registro é $D(b) = F/b + v$. A passagem de 2 para 1 ms com $b = 2$ só acontece se quase tudo for custo fixo. A equipe precisa medir $F$ e $v$ separados antes de prometer o dobro. E juntar registros de pedidos **diferentes** faz o primeiro esperar pelo segundo: ganha-se vazão e paga-se em tempo de resposta. A aula evita esse preço porque junta duas gravações do mesmo pagamento.

# linhas
## Amdahl: a parte que não se divide manda no fim

O desafio da aula usa $1/(\sigma + (1-\sigma)/p)$. A letra $\sigma$ é a fração do trabalho que não se divide, e $p$ é o número de unidades. Multiplicando em cima e embaixo por $p$, a fórmula fica em uma forma que ajuda a comparar com as seguintes:

$$ C(p) = \frac{p}{1 + \sigma (p-1)} $$

O denominador é a multa. Cada unidade a mais acrescenta $\sigma$ à multa. Quando $p$ cresce, $C(p)$ se aproxima de $1/\sigma$.

O artigo de 1967 não traz a equação. Segundo Hill e Marty, Amdahl argumentou em palavras, com limites, e a conclusão dele era a favor de um processador único mais rápido [@hill2008, p. 34]. A lei nasceu, portanto, como argumento para escalar **para cima**.

## Gustafson: se o problema cresce junto, a conta muda

Em 1988, John Gustafson relatou ganhos de 1.016 a 1.021 vezes com 1.024 processadores, em três aplicações com fração serial de 0,4% a 0,8%. A conta de Amdahl, com 0,4% e 1.024 processadores, daria 201. A explicação dele: ninguém usa mil processadores para resolver o mesmo problema pequeno. O tamanho cresce até ocupar o tempo disponível, e quase só a parte paralela cresce [@gustafson1988, p. 532]. A fórmula passa a ser:

$$ G(p) = \sigma' + (1-\sigma')\,p $$

Com 5% e 64 máquinas, Amdahl dá 15,4 e Gustafson dá 60,9. Parece contradição, e não é.

::: teorema As duas leis são a mesma
Se $\sigma'$ é a fração serial medida **no sistema paralelo**, e $\sigma$ é a fração serial do mesmo trabalho medida **em uma unidade**, então $\sigma = \dfrac{\sigma'}{\sigma' + (1-\sigma')p}$ e $C(p) = G(p)$.
:::

::: demonstracao
Tome como 1 a duração no sistema paralelo: $\sigma'$ na parte serial e $1-\sigma'$ na paralela. Em uma unidade só, a parte paralela levaria $p$ vezes mais, e o total seria $T = \sigma' + (1-\sigma')p$, que é $G(p)$. A fração serial medida ali é $\sigma = \sigma'/T$. Então $1 + \sigma(p-1) = \frac{T + \sigma'(p-1)}{T} = \frac{\sigma' + p - \sigma' p + \sigma' p - \sigma'}{T} = \frac{p}{T}$. Logo $C(p) = p \cdot T/p = T = G(p)$.
:::

**No exemplo**, os 5% medidos com 64 máquinas equivalem a 0,08% medidos em uma. **As leis não discordam sobre a conta. Elas discordam sobre o que fica fixo quando a máquina cresce.** Para decidir qual usar, pergunte: a pessoa quer a mesma resposta mais cedo, ou uma resposta maior no mesmo tempo? Uma tela de saldo é o primeiro caso. Um treino de modelo costuma ser o segundo.

Uma dissertação da Universidade Federal do Rio Grande do Norte critica as duas por tratarem a fração paralela como fixa ou linear e por ignorarem o custo de paralelizar. O modelo que ela propõe deixa essa fração variar com o tamanho do problema e com o número de núcleos, e estimou melhor o ganho em dez aplicações, em dois servidores [@oliveira2019].

## Gunther: quando a conversa cresce, a vazão cai

Amdahl prevê que o ganho estaciona. Sistemas reais às vezes **pioram**. A lei universal da escalabilidade acrescenta um termo:

$$ C(p) = \frac{p}{1 + \sigma (p-1) + \kappa\, p (p-1)} $$

O termo com $\sigma$ representa a **disputa**, a fila por algo compartilhado. O termo com $\kappa$ representa a **conversa**, o custo de manter cópias de um dado coerentes entre as unidades. Há $p(p-1)$ pares ordenados de unidades, e por isso o termo cresce com o quadrado. Com $\kappa = 0$, volta a lei de Amdahl [@gunther2008, p. 3].

::: teorema O ponto em que mais vira menos (Gunther)
Se $0 \le \sigma < 1$ e $\kappa > 0$, $C(p)$ cresce até $p^* = \sqrt{(1-\sigma)/\kappa}$ e diminui depois.
:::

::: demonstracao
Escreva $C = p/Q$, com $Q(p) = 1 - \sigma + (\sigma - \kappa)p + \kappa p^2$. O sinal da derivada é o de $Q - pQ'$. Como $pQ' = (\sigma-\kappa)p + 2\kappa p^2$, resta $Q - pQ' = 1 - \sigma - \kappa p^2$. Essa expressão é positiva antes de $p^*$, zero em $p^*$ e negativa depois.
:::

**O pico aparece cedo.** Com $\sigma = 5\%$ e $\kappa = 0{,}2\%$, ele fica em 22 unidades e o ganho máximo é de 7,4 vezes. Amdahl, com os mesmos 5%, prometia 20. Uma conversa de dois milésimos por par consumiu quase dois terços do teto.

```svg alt="Três curvas de ganho por número de máquinas até 64: a de Gustafson sobe quase reta e sai do quadro, a de Amdahl sobe e se achata perto de 15, e a de Gunther chega a 7,4 em 22 máquinas e depois cai até 5,2" legenda="As três usam 5% de parte serial. Gustafson aumenta o problema, Amdahl mantém o problema fixo e Gunther soma o custo de conversa. O ponto rosa marca o número de máquinas a partir do qual comprar piora."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M46 24V220H386" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M50 210L144.9 24" fill="none" stroke="#34d399" stroke-width="3.5" stroke-dasharray="8 5"/><path d="M50.0 210.0L55.3 200.0L60.7 191.0L66.0 182.7L76.7 168.2L87.3 155.8L103.3 140.3L119.3 127.7L140.7 114.0L162.0 103.0L194.0 89.9L226.0 79.9L258.0 71.8L300.7 63.4L343.3 56.7L386.0 51.4" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M50.0 210.0L55.3 200.1L60.7 191.3L66.0 183.5L76.7 170.6L87.3 160.8L103.3 150.7L119.3 144.5L140.7 140.6L162.0 139.6L194.0 141.2L226.0 144.6L258.0 148.5L300.7 153.8L343.3 158.8L386.0 163.4" fill="none" stroke="#facc15" stroke-width="4"/><circle cx="162" cy="139.6" r="6" fill="#f472b6"/><path d="M162 147V220" stroke="#f472b6" stroke-width="1.5" stroke-dasharray="3 4"/><text x="162" y="238" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">22</text><text x="386" y="238" font-size="15" fill="#a9b7c6" text-anchor="end">64</text><text x="50" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="146" y="42" font-size="16" fill="#34d399" font-weight="700">Gustafson</text><text x="282" y="50" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">Amdahl</text><text x="300" y="138" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">Gunther</text><text x="216" y="260" font-size="15" fill="#a9b7c6" text-anchor="middle">número de máquinas</text><text x="54" y="20" font-size="15" fill="#a9b7c6">ganho</text></svg>
```

Gunther mostra ainda que a fórmula é o limite de uma fila conhecida: $p$ máquinas que param ao mesmo tempo e esperam um único técnico, cujo ritmo depende de quantas estão paradas [@gunther2008]. Isso dá um sentido físico aos parâmetros. A parte mais forte do artigo, de que essa forma bastaria para **todos** os casos práticos, é uma afirmação do autor. A próxima parte mostra uma queda mais brusca do que essa curva suave.

DeWitt e Gray chegam ao mesmo aviso com uma conta menor. Se cada processador novo deixa todos os outros 1% mais lentos, o ganho máximo é 37, e um sistema de mil processadores rende 4% de um só [@dewitt1992, p. 5]. Dá para refazer: o ganho é $p \times 0{,}99^{p-1}$, que chega a 36,97 perto de $p = 100$ e cai para 0,04 em $p = 1.000$.

## Nem só para cima, nem só para os lados

Hill e Marty fizeram uma pergunta parecida para um chip. Com um orçamento de $n$ unidades de área, é melhor ter muitos núcleos pequenos ou poucos grandes? Eles supõem que um núcleo feito com $r$ unidades rende $\sqrt r$: quatro vezes o custo, o dobro da velocidade. Com fração paralela $f$:

$$ S(r) = \left( \frac{1-f}{\sqrt r} + \frac{f\, r}{\sqrt r\; n} \right)^{-1} $$

Refiz a conta para $n = 256$. A coluna do meio é a melhor escolha:

| Parte paralela | Só pequenos ($r = 1$) | Melhor tamanho | Um só, gigante ($r = 256$) |
|---|---|---|---|
| 50% | 2,0 | 16,0, com $r = 256$ | 16,0 |
| 90% | 9,7 | 26,7, com $r \approx 28$ | 16,0 |
| 97,5% | 34,7 | 51,2, com $r \approx 7$ | 16,0 |
| 99,9% | 204,0 | 204,0, com $r = 1$ | 16,0 |

O modelo é de chips, e a raiz quadrada é uma suposição deles. Usá-lo para servidores é uma analogia desta aula. Mesmo assim, a forma do resultado se transfere: **entre os extremos costuma haver uma máquina de tamanho médio que ganha dos dois**. O lugar dela depende de quanto do trabalho se divide. A pergunta "para cima ou para os lados?" vira "de que tamanho, e quantas?".

## Descobrir os parâmetros a partir de medidas

Os dois parâmetros saem de uma regressão. Rearranjando, $\frac{p}{C(p)} - 1 = \sigma(p-1) + \kappa\,p(p-1)$, que é linear em $\sigma$ e $\kappa$. O programa ajusta quatro medidas inventadas e repete o ajuste com a última 3% menor e 3% maior.

::: experimento O mesmo sistema, com 3% de erro em uma medida
```python rodar
from math import sqrt


def ajustar(medidas):
    base = medidas[1]
    a = b = c = u = v = 0.0
    for p, x in medidas.items():
        if p == 1:
            continue
        y = p * base / x - 1
        f, g = p - 1, p * (p - 1)
        a, b, c = a + f * f, b + f * g, c + g * g
        u, v = u + f * y, v + g * y
    det = a * c - b * b
    return (u * c - v * b) / det, (a * v - b * u) / det


def prever(base, disputa, conversa, p):
    return base * p / (1 + disputa * (p - 1) + conversa * p * (p - 1))


for ultima in (5470, 5300, 5640):
    medidas = {1: 1000, 2: 1905, 4: 3413, 8: ultima}
    disputa, conversa = ajustar(medidas)
    pico = sqrt((1 - disputa) / conversa)
    p32 = prever(1000, disputa, conversa, 32)
    print(
        f"com 8 = {ultima}: disputa {disputa:.3f}, conversa {conversa:.4f}, pico em {pico:.0f} máquinas, 32 máquinas dão {p32:.0f}"
    )
```
Medidas em pedidos por segundo, com 1, 2, 4 e 8 máquinas. Os números são inventados para a aula.
:::

**Um erro de 3% em um teste de carga** não chama a atenção de ninguém. Aqui ele move o pico de 16 para 34 máquinas, e a previsão para 32 máquinas de 5.227 para 9.213. A curva ajusta bem o que foi medido e quase não informa sobre o que está longe. Use o ajuste para dizer que **existe** disputa ou conversa, e para escolher o próximo teste. Não use para comprar 32 máquinas a partir de medidas com 8.

# quebre
## O colapso pode ser repentino, e a causa pode ser minúscula

A curva de Gunther desce com calma. Em 2012, Boyd-Wickizer e colegas mostraram quedas que não descem com calma. Em um servidor de 48 núcleos com Linux, um programa ia bem com 25 núcleos e desabava com 30. A causa era um tipo de trava em que, a cada liberação, todos os núcleos à espera releem o mesmo ponto da memória. O custo de passar a vez cresce com o número de quem espera, o que alonga a fila, o que aumenta o custo [@boyd2012, p. 1].

O dado mais incômodo é o tamanho da causa. Em um servidor de correio, a trava ocupava 0,8% do tempo de uma operação [@boyd2012, p. 4]. Com essa fração, Amdahl prevê ganho de 34,9 vezes em 48 núcleos. O que se mediu foi colapso. A lei não falhou: ela supõe que a parte serial tem duração fixa, e ali a duração crescia com a fila. **Medir a fração serial com um usuário não prevê o comportamento com quarenta.**

O remédio foi trocar a trava por outra em que cada núcleo espera em seu próprio ponto de memória. Os autores reconhecem a objeção de que a trava melhor só adia o problema, e respondem que adiar tem valor, porque não dá para retirar todos os pontos de disputa ao mesmo tempo.

Dois anos antes, o mesmo grupo havia analisado sete programas em 48 núcleos. Seis encontraram gargalos dentro do sistema operacional, e corrigir um costumava revelar outro. No fim, o limite de cada programa ficou em um lugar diferente: diretório compartilhado, placa de rede, memória, trava do próprio banco de dados [@boyd2010, p. 13]. Não existe "o gargalo típico". Existe o gargalo daquela carga, naquela máquina, naquele mês.

## Escalar bem pode ser sinal de desperdício

A parte curta cita a métrica COST, de McSherry, Isard e Murray: quantos núcleos um sistema precisa para vencer um bom programa de uma linha de execução. Os números explicam por que ela incomodou.

| Tarefa em um grafo de 1,5 bilhão de ligações | Núcleos | Tempo |
|---|---|---|
| Ordem de importância, Spark | 128 | 857 s |
| Ordem de importância, GraphLab | 128 | 249 s |
| Ordem de importância, uma linha de execução | 1 | 300 s |
| Grupos conectados, GraphLab | 128 | 242 s |
| Grupos conectados, uma linha, mesmo método | 1 | 153 s |
| Grupos conectados, uma linha, método melhor | 1 | 15 s |

Os tempos são os publicados para os sistemas distribuídos e os medidos pelos autores em um computador portátil de 2014 [@mcsherry2015, p. 2 a 4]. A última linha é a mais importante. O método das outras linhas se divide bem **porque** faz trabalho demais. O método melhor quase não se divide, e ganha por dez vezes ou mais.

O artigo abre com um truque que vale guardar. Os autores retiram um desperdício de um sistema. Ele fica mais rápido em todas as configurações, e o gráfico de escala **piora**, porque o desperdício era a parte que se dividia bem. Um gráfico de ganho sem o tempo absoluto ao lado, portanto, não informa se o sistema é bom.

A crítica tem limite, e os próprios autores o escrevem. A comparação não é sempre justa, e um sistema distribuído pode oferecer disponibilidade, segurança e integração que um programa solto não tem [@mcsherry2015, p. 5]. Também há dados que não cabem em uma máquina. A métrica não diz "não distribua". Ela diz "mostre a comparação".

## Os estudos que comparam as duas formas não concordam

::: debate Uma máquina grande ou várias comuns?
**Appuswamy e colegas (2013)** compararam, em 11 trabalhos de análise, um servidor de 32 núcleos com um grupo de 8 máquinas que somava 32 núcleos. O servidor ganhou em 9 e ficou a até 11% nos outros dois. Contra 16 máquinas, ganhou em desempenho por dólar em todos [@appuswamy2013, p. 2].

**Michael e colegas (2007)**, em um sistema de busca interativa, encontraram o contrário: melhor relação entre preço e desempenho escalando para os lados. Conheço o resultado pela descrição que Appuswamy e colegas fazem dele, que aponta as diferenças: outro tipo de carga e outro equipamento [@appuswamy2013, p. 11].

**DeWitt e Gray (1992)** defendiam, para bancos de dados paralelos, máquinas que não compartilham nada, por minimizar a interferência [@dewitt1992, p. 6].
:::

**O que separa os resultados** é a carga e a época. O estudo de 2013 só vale depois de um trabalho de ajuste: o Hadoop original ia mal em uma máquina só, e os autores o modificaram. A tese deles se apoia em um dado sobre tamanho. Entre 174 mil trabalhos de um grupo de máquinas da Microsoft, a mediana lia menos de 14 GB [@appuswamy2013, p. 2]. O ponto de virada aparece no próprio artigo. Com 100 GB em um dos testes, a memória do servidor começou a faltar, e as 16 máquinas chegaram a 88% do desempenho por dólar dele [@appuswamy2013, p. 11].

Dados de 2024 reforçam a pergunta sobre tamanho. Na frota do Amazon Redshift, a consulta mediana dura cerca de 100 ms, e o p99,9 é 2.030 vezes maior [@vanrenen2024, p. 3699]. A maior parte das consultas cabe em pouco recurso, e uma cauda pequena exige muito. No mesmo estudo, em metade dos grupos, 80% das consultas são repetições exatas de outras anteriores [@vanrenen2024, p. 3695]. Antes de discutir para cima ou para os lados, há trabalho que não precisava ser feito. É a opção escolhida na decisão da aula.

## O estado é o que impede a cópia, e a interface decide quanto

O programa com defeito da aula guarda a sessão na memória de uma máquina. O conserto leva a sessão para um lugar comum. Isso resolve a correção e cria uma dependência: o lugar comum entra na lista de recursos, com seu $m_i/D_i$.

Dá para saber **antes de programar** quais operações vão precisar conversar? A tese de Austin Clements, no MIT, responde com uma regra. Se duas operações podem trocar de ordem sem que ninguém perceba pela interface, existe uma implementação delas em que nenhum núcleo escreve em um dado que o outro usa, e esse tipo de implementação escala [@clements2014, p. 13]. Criar dois arquivos com nomes diferentes na mesma pasta parece exigir uma fila, porque a pasta é uma só. Mas a ordem não se nota, e portanto há como fazer sem fila [@clements2014, p. 14].

A regra vira ferramenta de projeto. Compare dois requisitos para o comprovante de pagamento:

- "O número é sequencial, sem saltos." Dois pagamentos não podem trocar de ordem: quem veio primeiro recebe o número menor. Todos passam por um ponto só.
- "O número é único." A ordem não se nota. Cada máquina pode ter sua faixa.

A diferença está em uma palavra do requisito, e nenhuma máquina a compensa. Quando uma norma exigir sequência, cumpra e trate o contador como recurso limitado. Quando ninguém souber dizer por que a sequência existe, pergunte. A regra foi formalizada para núcleos de um mesmo computador. Levá-la a serviços em rede é uma extensão desta aula, coerente com a ideia, mas não demonstrada na tese.

## Capacidade que chega tarde não atende o pico

Escalar para os lados de modo automático supõe que a máquina nova chega a tempo. Suponha uma capacidade $\mu_1$, uma chegada $\lambda > \mu_1$ e máquinas novas depois de $L$ segundos, que levam a capacidade a $\mu_2 > \lambda$. A fila cresce até $(\lambda - \mu_1)L$ e depois esvazia no ritmo $\mu_2 - \lambda$. O tempo ruim total é:

$$ L + \frac{(\lambda-\mu_1)\,L}{\mu_2 - \lambda} = L\,\frac{\mu_2 - \mu_1}{\mu_2 - \lambda} $$

::: experimento A mesma compra, três demoras
```python rodar
def fila_na_subida(demora, antes=500, depois=1000, chegada=900):
    fila, pior, segundos_ruins = 0, 0, 0
    for segundo in range(3600):
        capacidade = antes if segundo < demora else depois
        fila = max(0, fila + chegada - capacidade)
        espera = fila / capacidade
        pior = max(pior, espera)
        segundos_ruins += espera > 1
    return pior, segundos_ruins / 60


for demora in (30, 180, 600):
    pior, ruins = fila_na_subida(demora)
    print(
        f"máquinas novas em {demora:3} s: pior espera {pior:3.0f} s, espera acima de 1 s por {ruins:4.1f} minutos"
    )
```
A chegada salta para 900 pedidos por segundo no instante zero. O modelo supõe que ninguém desiste nem tenta de novo.
:::

**Com esses números, cada segundo de demora custa cinco** segundos ruins, porque a sobra depois da compra é pequena. Dobrar a sobra ajuda tanto quanto chegar antes.

A demora real depende de detalhes que ninguém põe no desenho da arquitetura. Katharine Paulo, em dissertação na Universidade Federal de Sergipe, mediu e modelou a criação de contêineres. Com pouca banda e sem a imagem guardada na máquina, o tamanho da imagem pesava muito. No modelo, uma imagem de 54 MB podia levar 150 segundos até ficar pronta com certeza, e cerca de 5 segundos quando já estava na máquina [@paulo2021, p. 51 e 52]. O estudo usou banda de 5 MB/s, e os seus números serão outros.

Paulo Moura, em tese na USP, trata do outro lado do problema. Regras do tipo "acima de 70% de uso, some uma máquina" podem precisar de vários ciclos até alcançar um pico. Ele propõe medir antes a curva de escala do sistema e usá-la para pedir de uma vez a quantidade necessária. Na comparação dele, o desempenho melhorou mais do que o custo subiu [@moura2017].

E lembre do gargalo. O escalonamento automático da aplicação do Banco Alameda, com o banco em 500, compra máquinas durante o pico inteiro sem atender um pedido a mais. Ele ainda abre mais conexões no banco. **Toda regra automática precisa de um teto ligado ao recurso que limita.**

::: limite Validade das contas desta aula
Os modelos supõem carga estável, pedidos parecidos e unidades iguais. Eles não descrevem tarefas de fundo, coleta de lixo, vizinhos na mesma máquina física nem mudança de perfil depois de uma entrega. Trate cada número como hipótese com data, e refaça a medida quando o produto mudar.
:::

# agora
## Cinco exercícios, do teto simples a uma questão de qualificação

::: exercicio Nomear o gargalo
Um pedido usa 20 ms de processador, 2,5 ms de um disco e 0,4 MB de rede. Há 8 núcleos, 1 disco e uma rede de 200 MB por segundo. (a) Qual é o gargalo e a vazão máxima? (b) A equipe pode dobrar um recurso. Qual, e quanto ganha? (c) O que muda se um cache evitar 60% dos acessos ao disco?
:::

::: solucao
(a) Processador: $8/0{,}020 = 400$ por segundo. Disco: $1/0{,}0025 = 400$. Rede: $200/0{,}4 = 500$. Há dois gargalos empatados, com 400.

(b) Dobrar um só não ganha nada, porque o outro continua em 400. É um sistema equilibrado, e nele melhorias isoladas parecem inúteis no teste.

(c) A demanda média de disco cai para $0{,}4 \times 2{,}5 = 1$ ms, e o teto dele sobe para 1.000. O gargalo passa a ser só o processador. Agora dobrar os núcleos leva a 500, e quem limita é a rede. O cache não aumentou a vazão sozinho. Ele tornou útil a compra seguinte.
:::

::: exercicio Ler a curva a partir de uma tabela
Um teste mediu ganhos de 1,90 com 2 máquinas, 3,41 com 4, 5,47 com 8 e 7,17 com 16. (a) Para cada ponto, calcule a fração serial que Amdahl exigiria, $\sigma = \frac{p/C - 1}{p-1}$. (b) O que a tendência diz? (c) Você compraria 32?
:::

::: solucao
(a) Com 2: 5,3%. Com 4: 5,8%. Com 8: 6,6%. Com 16: 8,2%.

(b) Se só houvesse uma parte serial fixa, o valor seria constante. Ele **cresce**, sinal de um custo que aumenta com o número de máquinas. A lei de Gunther explica: nela, a fração aparente é $\sigma + \kappa p$. Os pontos vêm de $\sigma = 5\%$ e $\kappa = 0{,}2\%$, com arredondamento.

(c) Não sem outro teste. Com esses parâmetros, o pico fica em 22 máquinas, e 32 renderiam 7,06, menos que as 16 atuais. A decisão boa é medir com 24 e procurar de onde vem a conversa.

Uma observação de método: com 2 e 4 máquinas, a curva de Amdahl com 5% daria 1,90 e 3,48. A diferença para o medido em 4 é de 2%, menor que o erro comum de um teste. A conversa só aparece quando já há muita gente na sala.
:::

::: exercicio Disponibilidade das duas formas
Cada máquina fica no ar 99,5% do tempo, com falhas independentes. A carga exige três máquinas pequenas ou uma grande. Calcule a disponibilidade com (a) uma grande, (b) três pequenas, (c) quatro pequenas. (d) O banco de dados das três opções é um só, com 99,9%. O que muda?
:::

::: solucao
(a) 99,5%.

(b) As três precisam estar no ar: $0{,}995^3 = 98{,}51\%$. Pior que uma.

(c) Pelo menos três de quatro: $0{,}995^4 + 4 \times 0{,}995^3 \times 0{,}005 = 99{,}985\%$.

(d) Multiplique por 0,999: 99,40%, 98,41% e 99,885%. Na opção (c), o banco responde agora por quase toda a indisponibilidade. A independência é a hipótese mais fraca: uma versão com defeito derruba as quatro juntas, e nenhuma quantidade de máquinas protege disso.
:::

::: exercicio Custo por pedido
Uma máquina custa $c$ por hora e rende $X_1$ pedidos por segundo. Com $p$ máquinas, a vazão segue a lei de Gunther. (a) Escreva o custo por pedido em relação ao de uma máquina. (b) Existe um número de máquinas que o minimiza? (c) Se uma máquina de vazão $kX_1$ custa $k^{a} c$, com $a > 1$, quando ela é mais barata que $p$ pequenas com a mesma vazão?
:::

::: solucao
(a) O custo é $pc$ e a vazão é $X_1 C(p)$. A razão é $p/C(p) = 1 + \sigma(p-1) + \kappa p(p-1)$.

(b) Essa expressão só cresce com $p$. O menor custo por pedido é sempre com **uma** máquina. Escalar para os lados com coordenação compra vazão e disponibilidade, e paga em eficiência. Quem promete economia precisa mostrar de onde ela vem: do preço da máquina pequena ou de desligar o que sobra.

(c) As duas entregam a mesma vazão se $C(p) = k$. A grande vence quando $k^{a} < p$, isto é, quando $a < \ln p / \ln k$, com $k = C(p)$. Com $\sigma = 5\%$, $\kappa = 0{,}2\%$ e $p = 8$, $k = 5{,}47$ e o limite é $a < \ln 8/\ln 5{,}47 = 1{,}22$. A decisão depende de como o preço cresce com o tamanho, que se lê na tabela do fornecedor, e de quanto o seu sistema coordena, que só se mede.
:::

::: exercicio Quando a parte serial depende de quem espera
Uma operação leva tempo 1 fora de uma trava e $s$ dentro dela. Passar a trava adiante custa $h\,w$, em que $w$ é o número de núcleos à espera. (a) Com a trava sempre ocupada e $p$ núcleos no total, em que $w \approx p - 1 - X$, com $X$ a vazão, escreva a vazão. (b) Mostre que, para $p$ grande, ela cai como $1/p$. (c) Compare com Amdahl e com Gunther. (d) Onde fica a transição?
:::

::: solucao
(a) Com a trava sempre ocupada, sai uma operação a cada $s + h w$. Logo $X = \frac{1}{s + h w}$. Em média há $X \cdot 1$ núcleos na parte de fora, pela lei de Little, um dentro da trava e o resto à espera: $w = p - 1 - X$.

(b) Quando $p$ cresce, $X$ fica limitado, $w \approx p$, e $X \approx \frac{1}{s + hp}$, que cai como $\frac{1}{hp}$.

(c) Amdahl estaciona em $1/s$. Em Gunther, $C(p) \approx \frac{1}{\kappa p}$ para $p$ grande: a mesma forma de queda, com $\kappa$ no lugar de $h$. O modelo mostra **de onde** um termo quadrático pode sair: cada unidade paga pela presença das outras.

(d) A transição ocorre quando a trava passa a ficar sempre ocupada. Sem espera, a ocupação dela é perto de $\frac{ps}{1+s}$, que chega a 1 em $p \approx (1+s)/s$. Antes disso, $w$ é quase zero, e o custo $h$ é invisível. Depois, $w$ cresce e realimenta a fila. Por isso o teste com poucos núcleos não avisa. O modelo de Boyd-Wickizer e colegas trata o caso com uma cadeia de Markov completa e reproduz o começo repentino da queda [@boyd2012, p. 2].
:::

## Um roteiro de pesquisa que cabe em três semanas

**Pergunta.** Qual é o próximo gargalo do seu sistema depois que o atual for resolvido?

**Dados.** Um ambiente de teste com a mesma versão do código, dados fictícios de tamanho parecido e um gerador de carga em que os pedidos chegam sem esperar a resposta anterior.

**Método.** Meça a demanda de cada recurso por pedido em carga baixa e calcule os tetos. Escreva a previsão de vazão e o nome do gargalo **antes** do teste. Suba a carga em degraus até a vazão parar de crescer. Em seguida, simule um recurso infinito: troque o banco por uma resposta fixa e repita. O novo teto é o do segundo gargalo. Faça três repetições por ponto e em ordem sorteada.

**Ameaças.** O gerador de carga pode ser o gargalo. Dados fictícios costumam caber na memória, e os reais não. A demanda medida em carga baixa muda quando há disputa, como mostrou a parte "Quebre".

**Entrega.** Uma tabela com recurso, demanda, teto previsto e teto medido, e a lista das duas próximas compras ou reescritas, com o ganho esperado de cada uma.

# lembrar
## Uma ordem de decisão que resiste a perguntas

A escada da parte curta tem quatro degraus. Com o que foi visto, cada um ganha uma condição de saída. A ordem é uma leitura desta aula.

| Degrau | Continue nele enquanto | Passe adiante quando |
|---|---|---|
| Medir | Ninguém souber dizer o que aconteceria com cada recurso infinito | O gargalo tiver nome e número |
| Reduzir | Houver trabalho repetido, método ruim ou ordem que ninguém exigiu | O que sobra for trabalho necessário |
| Máquina maior | Houver tamanho à venda com preço aceitável e uma réplica para a queda | O próximo tamanho não cobrir a faixa de crescimento prevista |
| Dividir | A carga se dividir por uma chave sem item dominante | Nunca é o último: a divisão também precisa ser medida |

Duas frases ajudam em uma reunião. "Qual é o tempo absoluto com uma máquina?" obriga a mostrar a comparação. "O que limita depois disso?" obriga a olhar o degrau seguinte.

Há um motivo fora da vazão que pode inverter a ordem. Se a queda de uma única máquina não é aceitável, você precisa de duas mesmo com 5% de uso. Nesse caso, a segunda existe pela disponibilidade, e a vazão extra é um efeito colateral. Escreva isso na decisão, para que ninguém a desligue por economia.

## O que ainda se discute

::: aberto Escolher quantidade e tamanho ao mesmo tempo
Serviços de nuvem costumam oferecer dois botões, um para o número de máquinas e outro para o tamanho. Um manuscrito de 2025 propõe tratá-los juntos, em um plano, e mover-se também na diagonal. Na simulação deles, em 50 passos, a política diagonal descumpriu a meta em 3, contra 32 da que só acrescenta máquinas e 21 da que só aumenta o tamanho. Os autores dizem que a avaliação é analítica e que falta calibrar com bancos reais [@abdullah2025, p. 1].
**Como investigar.** Pergunta: a vantagem continua com o custo real de mover dados? Método: repetir a política em um banco distribuído aberto, com carga gravada. Ameaça: superfícies de custo inventadas favorecem quem foi ajustado nelas. Mudaria a conclusão: a diagonal perder da vertical quando a redistribuição leva mais que um ciclo de decisão.
:::

::: aberto Testes que se pareçam com a carga de verdade
Van Renen e colegas mostram que os testes padrão de bancos analíticos diferem do uso real em repetição, escrita, variação no tempo e cauda, e publicaram estatísticas de 400 instâncias para apoiar testes melhores [@vanrenen2024, p. 3694].
**Como investigar.** Pergunta: a ordem entre duas arquiteturas muda quando o teste usa essa distribuição? Método: gerar carga com as estatísticas publicadas e comparar uma máquina grande com um grupo. Ameaça: as estatísticas não trazem o texto das consultas nem os dados, e vêm de um só fornecedor.
:::

::: aberto Prever a escala sem medir longe
O experimento da parte "Linhas" mostrou como a previsão é frágil. A dissertação de Victor Oliveira aponta que os modelos costumam supor uma fração paralela fixa [@oliveira2019], e a tese de Paulo Moura mostra valor prático em medir a curva de cada sistema [@moura2017].
**Como investigar.** Pergunta: quantos pontos, e em que tamanhos, bastariam para prever o pico com erro abaixo de 20%? Método: medir uma curva completa em um sistema que você controla, esconder os pontos altos e testar cada modelo. Dado: três sistemas de tipos diferentes. Ameaça: um colapso como o das travas não aparece em nenhum ponto baixo, e nenhum modelo suave o prevê.
:::

## O que mudaria esta aula

A recomendação de reduzir, depois crescer para cima e só então dividir depende de três fatos que mudam com o tempo. O primeiro é o tamanho da maior máquina à venda em relação ao seu problema. O segundo é o preço por unidade nos tamanhos grandes. O terceiro é o custo de operar um sistema dividido, que cai quando um serviço gerenciado assume essa parte.

Em 1967 o argumento favorecia o processador único. Em 1992 favorecia muitas máquinas sem nada compartilhado. Em 2013 e 2015 dois estudos mostraram que boa parte dos trabalhos cabia de novo em uma. Nenhum deles estava errado para a sua carga e a sua época. Guarde o método, que é nomear o recurso, calcular o teto e medir. A resposta tem prazo de validade.

