# ideia
## O espaço do nome era um mural, e não a memória
Em 1985, David Gelernter publicou uma linguagem chamada Linda. Nela, dois programas que cooperam não trocam mensagens. Um deles põe um registro no ambiente comum, e o registro passa a existir por conta própria, com nome e independente de quem o criou, até que algum programa resolva pegá-lo. Gelernter resume o efeito dizendo que a linguagem é distribuída no espaço e distribuída no tempo [@gelernter1985].

Pense em um mural na sede da corrida. Quem prega um bilhete não precisa saber quem vai lê-lo. Quem lê pode chegar amanhã. As três operações originais cabem no mural: pôr um bilhete, ler sem tirar e tirar. As duas últimas recebem um **molde**, com alguns campos preenchidos e outros em branco, e devolvem qualquer bilhete que combine. Se nada combina, quem pediu espera [@luiz2009, p. 57-58].

Depois a ideia virou produto. A especificação JavaSpaces, da plataforma Java, tem as mesmas três operações com outros nomes e promete algo que interessa a quem vende vagas: **cada entrada pode ser retirada no máximo uma vez** [@javaspaces, seção JS.1.1]. Dois compradores que tentem tirar o mesmo bilhete não saem os dois com ele. O projeto foi aposentado, e o texto continua público.

A mesma especificação faz uma ressalva que o nome do estilo esconde. Um espaço desses **não é um banco de dados**. Foi feito para resolver coordenação entre programas, e a busca só aceita valor exato ou campo livre [@javaspaces, seção JS.1.3].

## Do mural à máquina que guarda uma fatia
O estilo que hoje se chama space-based nasceu quando alguém juntou o mural com outra ideia: pôr o programa **dentro** da máquina que guarda os dados. A documentação da GigaSpaces, empresa que vende essa tecnologia, define assim.

::: definicao Arquitetura baseada em espaço, segundo a GigaSpaces
A aplicação é um conjunto de **unidades de processamento**. Cada unidade guarda na memória uma parte dos dados e roda os serviços que reagem ao que chega àquela parte. Os dados são repartidos de modo que um serviço não precise ler nem gravar em outra parte. Para alta disponibilidade, cada parte principal tem uma ou mais cópias, que ficam paradas e só assumem se a principal falhar. Cresce-se acrescentando partes [@gigasba].
:::

Na corrida, uma unidade cuidaria da prova de 10 km e outra da de 5 km. A inscrição vai direto à unidade certa, que decide sozinha. O banco recebe depois.

```svg alt="Três nós. Cada um é dono de uma prova e guarda a cópia de outra. Os pedidos chegam ao dono, e os três gravam no banco mais tarde" legenda="Borda cheia: o dono, que decide. Borda tracejada: a cópia parada de outra prova. Nenhum nó guarda o dono e a cópia da mesma prova. A linha tracejada de baixo é a gravação que vem depois da resposta."
<svg viewBox="0 0 400 340" font-family="system-ui"><rect width="400" height="340" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">cada pedido vai ao dono da prova</text><path d="M72 62V84" stroke="#6aaeff" stroke-width="2.5"/><path d="M72 92l-6 -10h12z" fill="#6aaeff"/><text x="72" y="54" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">10 km</text><rect x="12" y="94" width="120" height="138" rx="7" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="72" y="116" font-size="15" fill="#a9b7c6" text-anchor="middle">nó 1</text><rect x="20" y="126" width="104" height="46" rx="7" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="72" y="146" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">dono</text><text x="72" y="164" font-size="15" fill="#c9d5e2" text-anchor="middle">10 km</text><rect x="20" y="180" width="104" height="44" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2" stroke-dasharray="6 4"/><text x="72" y="199" font-size="15" fill="#c9d5e2" text-anchor="middle">cópia</text><text x="72" y="216" font-size="15" fill="#c9d5e2" text-anchor="middle">21 km</text><path d="M72 232V262" stroke="#a9bdd3" stroke-width="2" stroke-dasharray="5 4"/><path d="M200 62V84" stroke="#34d399" stroke-width="2.5"/><path d="M200 92l-6 -10h12z" fill="#34d399"/><text x="200" y="54" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">5 km</text><rect x="140" y="94" width="120" height="138" rx="7" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="200" y="116" font-size="15" fill="#a9b7c6" text-anchor="middle">nó 2</text><rect x="148" y="126" width="104" height="46" rx="7" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="146" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">dono</text><text x="200" y="164" font-size="15" fill="#c9d5e2" text-anchor="middle">5 km</text><rect x="148" y="180" width="104" height="44" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2" stroke-dasharray="6 4"/><text x="200" y="199" font-size="15" fill="#c9d5e2" text-anchor="middle">cópia</text><text x="200" y="216" font-size="15" fill="#c9d5e2" text-anchor="middle">10 km</text><path d="M200 232V262" stroke="#a9bdd3" stroke-width="2" stroke-dasharray="5 4"/><path d="M328 62V84" stroke="#facc15" stroke-width="2.5"/><path d="M328 92l-6 -10h12z" fill="#facc15"/><text x="328" y="54" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">21 km</text><rect x="268" y="94" width="120" height="138" rx="7" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="328" y="116" font-size="15" fill="#a9b7c6" text-anchor="middle">nó 3</text><rect x="276" y="126" width="104" height="46" rx="7" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="328" y="146" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">dono</text><text x="328" y="164" font-size="15" fill="#c9d5e2" text-anchor="middle">21 km</text><rect x="276" y="180" width="104" height="44" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2" stroke-dasharray="6 4"/><text x="328" y="199" font-size="15" fill="#c9d5e2" text-anchor="middle">cópia</text><text x="328" y="216" font-size="15" fill="#c9d5e2" text-anchor="middle">5 km</text><path d="M328 232V262" stroke="#a9bdd3" stroke-width="2" stroke-dasharray="5 4"/><path d="M72 262H328" stroke="#a9bdd3" stroke-width="2" stroke-dasharray="5 4"/><path d="M200 262V280" stroke="#a9bdd3" stroke-width="2" stroke-dasharray="5 4"/><path d="M200 290l-6 -10h12z" fill="#a9bdd3"/><text x="212" y="282" font-size="15" fill="#a9b7c6" text-anchor="start">mais tarde, em lotes</text><rect x="120" y="292" width="160" height="36" rx="7" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="200" y="316" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">banco</text></svg>
```

Compare com o mural. Lá, a força estava no anonimato: qualquer um pega qualquer bilhete. Aqui, a força está no **endereço**: cada bilhete tem uma máquina certa. O nome ficou, e o princípio quase se inverteu. Essa leitura é da aula. Ela explica por que ler sobre espaços de tuplas ajuda pouco a operar uma grade de dados atual.

O mural não morreu por falta de mérito. Vitaly Buravlev, Rocco De Nicola e Claudio Mezzina compararam quatro implementações. Na da GigaSpaces, uma leitura entre máquinas custava de vinte a quase cem vezes a mesma leitura dentro de uma só, conforme o teste [@buravlev2016, p. 22]. A busca por molde, sem endereço, paga essa viagem muitas vezes. No Brasil, a linha acadêmica seguiu por outro lado: Aldelir Fernando Luiz usou o espaço de tuplas para coordenar servidores que podem mentir [@luiz2009], e Rogério Rondini, para distribuir o controle de sessões de telefonia [@rondini2012].

## Por que a ideia voltou nos anos 2000
Guardar o banco na memória era estudado desde os anos 1980. O que mudou foi o preço da memória e o tamanho do problema. Em 2007, Stonebraker e colegas fizeram uma provocação: os bancos comerciais foram desenhados para máquinas com pouca memória, terminais e uma pessoa digitando, e quase todo banco de transações da época já caberia na memória de um pequeno grupo de máquinas [@stonebraker2007, p. 1150-1151].

Eles compararam um protótipo próprio com um produto comercial em um teste padrão de vendas. O protótipo fez 70.416 transações por segundo. O produto, ajustado por dias por um profissional, fez 850: uma razão de **82 vezes** [@stonebraker2007, p. 1157].

Antes de repetir esse número, leia a frase seguinte do artigo. O produto gastava dois terços do tempo registrando em disco, e o protótipo não registrava nada: confiava em cópias em outras máquinas. A comparação mede dois níveis de garantia diferentes. E quem fez a conta construiu o sistema vencedor. O artigo mostra quanto a durabilidade custava, e não que ela era desnecessária.

A GigaSpaces, a Hazelcast e outras levaram o raciocínio ao mercado sem exigir a troca do banco: a memória fica na frente, e o banco antigo atrás. Israel Lacerra, em dissertação na USP, construiu o módulo de consultas distribuídas do Infinispan, um sistema de cache distribuído que funciona também como banco em memória [@lacerra2012]. A frase do resumo dele descreve o território em que o estilo mora: **entre o cache e o banco**. Quase toda confusão de projeto vem de não dizer de que lado se está.

## Três decisões em um nome só
O estilo junta três escolhas. Separá-las evita a maior parte das discussões improdutivas, porque cada uma pode ser adotada sem as outras.

1. **O dado quente mora na memória.** Quem lê e quem grava não esperam o disco.
2. **A resposta sai antes da gravação no banco.** O banco vira destino, e não juiz.
3. **Cada item tem um dono, e o código roda onde o dado está.** Não há viagem para decidir.

A primeira compra velocidade. A segunda compra folga no pico e cria a janela de perda. A terceira compra crescimento e cobra que o negócio caiba em fatias. A parte curta da aula trata das duas primeiras no ensaio com um nó, e da terceira na vaga vendida duas vezes.

| Sistema | Memória | Responde antes do disco | Um dono por item |
|---|---|---|---|
| Cache ao lado do banco | Sim | Não, a gravação vai ao banco | Não |
| Banco em memória com registro em disco | Sim | Não | Depende do produto |
| Banco comum com réplica assíncrona | Em parte | Não, no servidor principal | Sim, o principal |
| Grade com gravação posterior | Sim | Sim | Sim |
| LMAX, vista adiante | Sim | Não, registra a entrada antes | Sim, uma só máquina |

## Quatro vizinhos que se confundem com ele
**O cache.** No Facebook de 2013, o Memcache guardava em memória o resultado de consultas, e os autores escreveram que ele **não é a fonte autorizada** do dado, e por isso pode descartar o que guarda [@nishtala2013, p. 2 do PDF]. Em uma grade space-based, descartar é perder. A aula [aula:cache] trata do primeiro caso. A pergunta que os separa: se a memória sumir agora, o banco sabe tudo?

**A réplica.** Uma cópia de leitura recebe o que o banco já confirmou. A cópia do nó 2, aqui, pode ser o **único** outro lugar em que a inscrição existe. A aula [aula:replica] cuida do atraso entre cópias.

**A fila.** Ela também absorve o pico e também adia o banco. A diferença está na resposta: com a fila, a pessoa ouve "recebemos"; com a memória, ouve "confirmada". A fila guarda pedidos. A memória guarda **decisões**.

**A história como estado.** Guardar cada evento e recalcular o estado, assunto da aula [aula:sourcing], é um jeito de tornar a memória reconstruível. Combina com o estilo e não depende dele.

::: limite O que não lemos
O livro de Mark Richards e Neal Ford, que popularizou o estilo no catálogo atual, é pago. Vimos só a página pública dele, que não descreve o estilo. As definições acima vêm do fornecedor e das especificações, e o fornecedor tem interesse em contar o lado bom.
:::

# imagine
## O que o guarda-volumes mostra e o que ele esconde
O papel acerta no principal. O que está só nele é o tamanho do prejuízo, e esse tamanho tem um teto que alguém escolheu: dez anotações.

Ele esconde quatro coisas.

**O papel também enche.** Se chegam números mais rápido do que o caderno recebe, a pilha de papéis cresce, e o teto de dez deixa de valer. A conta aparece adiante.

**A chuva não cai em um papel só.** Dois atendentes lado a lado, cada um com a sua cópia, molham-se juntos. A segunda cópia protege contra o tropeço de um, e não contra a tempestade.

**O caderno é lido por outras pessoas.** Quem consulta o caderno ao meio-dia vê um guarda-volumes mais vazio do que ele está. O financeiro, o painel e a auditoria trabalham com o caderno.

**Quem tem o tíquete na mão é a pessoa.** Quando o papel some, ela ainda mostra o tíquete. No sistema, a tela com "confirmada" faz o mesmo papel, e isso muda a obrigação de quem perdeu a anotação.

# preveja
## Três palpites que as medidas corrigem
Não encontramos, nas buscas desta aula, um experimento sobre como as pessoas preveem perdas nesse estilo. Os três palpites abaixo são frequentes, e cada um tem uma resposta medida.

**Palpite 1: "o banco é lento por causa do disco; na memória, tudo voa".** Stavros Harizopoulos e colegas tiraram, uma por uma, as peças de um banco de dados que já cabia inteiro na memória. A diferença total chegou a cerca de 20 vezes. E não havia um culpado único: o tempo se espalhava entre registro em disco, travas, índices e gestão de páginas [@harizopoulos2008]. Pôr os dados na memória sem mudar o resto deixa quase todo esse peso no lugar.

**Palpite 2: "com duas cópias, não se perde nada".** Daniel Ford e colegas estudaram quedas de máquinas em dezenas de agrupamentos do Google. Cerca de **37%** das quedas faziam parte de uma rajada de duas ou mais, com no máximo dois minutos entre uma e a seguinte [@ford2010, p. 5 do PDF]. A conta que multiplica probabilidades pequenas supõe quedas sem relação entre si. Mais de um terço delas tinha.

**Palpite 3: "o lote é de 30, então perco 30".** Perde-se no máximo 29, e em média menos. Se a queda pode vir depois de qualquer inscrição com a mesma chance, o número de pendentes é 0, 1, 2, até 29, todos igualmente prováveis. A média é 14,5. O pior caso serve para prometer. A média serve para calcular custo. Confundir os dois leva a reservar vaga de menos ou a gastar demais.

O caso do ensaio, com 20 perdidas, não é azar nem sorte. É um valor comum entre 0 e 29.

## O palpite que faz errar o desenho
Há um quarto, mais caro. A pessoa ouve "gravação em lote" e imagina que a janela de perda é o **tamanho do lote**. Isso só vale enquanto o banco acompanha a chegada. Se ele ficar para trás, os lotes esperam na memória, e a janela passa a ser a **fila de lotes**. A seção seguinte calcula os dois casos, e o segundo é o que acontece no pico, justamente quando o estilo foi escolhido.

# rodar
## Quanto vale um lote, em dinheiro
Aumentar o lote poupa gravações e aumenta a perda. Quando duas parcelas andam em sentidos opostos, costuma haver um ponto de custo mínimo. Vamos achá-lo.

Sejam $N$ as inscrições por ano, $a$ o custo de uma gravação, $f$ as quedas por ano que apagam a memória, $p$ o custo de resolver uma inscrição perdida e $b$ o lote.

::: teorema O lote de menor custo
Suponha que a queda ocorra depois de uma inscrição qualquer, com a mesma chance para cada posição dentro do lote, e que o banco acompanhe a chegada. O custo anual esperado é
$$ C(b)=\frac{aN}{b}+f\,p\,\frac{b-1}{2}, $$
e o valor que o minimiza, tratando $b$ como número contínuo, é $b^*=\sqrt{2aN/(fp)}$.
:::

::: demonstracao
São $N/b$ gravações por ano, cada uma ao custo $a$. Isso dá a primeira parcela.

Logo depois de confirmar uma inscrição, o número de pendentes é um dos valores $0,1,\dots,b-1$, todos igualmente prováveis. A média é $(0+1+\dots+(b-1))/b=(b-1)/2$. Com $f$ quedas e custo $p$ por perdida, vem a segunda parcela.

A derivada é $C'(b)=-aN/b^2+fp/2$. Ela é zero quando $b^2=2aN/(fp)$. Como $C''(b)=2aN/b^3>0$, o ponto é de mínimo.
:::

Quem estudou estoques reconhece a forma: é a mesma conta do lote de compra, com a perda no lugar do aluguel do armazém. O programa usa números inventados: três milhões de inscrições por ano, um décimo de centavo por gravação, duas quedas por ano e 50 reais para resolver cada inscrição perdida.

```python rodar
from math import sqrt

ano, escrita = 3_000_000, 0.001
quedas, perdida = 2, 50.0


def custo(lote):
    gravar = escrita * ano / lote
    perder = quedas * perdida * (lote - 1) / 2
    return gravar, perder


print("lote   gravar   perder    total (reais por ano)")
for lote in (1, 4, 8, 30, 300):
    g, p = custo(lote)
    print(f"{lote:4}{g:9.0f}{p:9.0f}{g + p:9.0f}")
otimo = sqrt(2 * escrita * ano / (quedas * perdida))
print("melhor lote pela formula:", round(otimo, 1))
```

O melhor lote fica perto de 8, e não de 30. Repare na **assimetria**: ir de 8 para 4 custa 175 reais a mais por ano; ir de 8 para 30 custa 825. Quando a perda é cara, errar para menos é mais barato.

A raiz quadrada também ensina. Se as quedas ficarem quatro vezes mais raras, o lote ideal só dobra. E, se você não sabe estimar $p$, escreva a conta ao contrário: escolher 30 equivale a dizer que resolver uma perdida custa $2aN/(fb^2)=6.000/1.800\approx3{,}33$ reais. Mostre esse número a quem atende o telefone e pergunte se está certo.

## Quando o banco não acompanha, o lote deixa de ser o limite
O teorema supôs que o banco dá conta. Falta verificar. Gravar um lote custa uma parte fixa, que é abrir e confirmar a transação, e uma parte por linha. Suponha 25 milissegundos fixos e 5 por linha, números inventados que reproduzem o teste da aula: com uma linha por vez, são 30 milissegundos, ou 2.000 por minuto.

Chegam 6.000 por minuto durante dois minutos. Depois disso, quase nada.

```python rodar
CHEGAM, PICO = 6000, 2


def por_minuto(lote, fixo=25, por_linha=5):
    return 60_000 * lote / (fixo + por_linha * lote)


print("lote   banco/min   na memoria ao fim   esvazia em (min)")
for lote in (1, 3, 5, 8, 30, 300):
    grava = por_minuto(lote)
    sobra = (CHEGAM - grava) * PICO
    pendente = max(lote - 1, sobra)
    demora = max(0, sobra / grava)
    print(f"{lote:4}{grava:12,.0f}{pendente:20,.0f}", end="")
    print(f"{demora:19.1f}")
```

Com lote de 3, há 3.000 inscrições só na memória ao fim do pico. O lote dizia que o máximo seria 2. **A janela de perda é a maior entre o lote e o que o banco ainda não engoliu.**

```svg alt="Linhas do que está só na memória. Com lote de 1, sobe a 8.000 em dois minutos e zera no minuto 6. Com lote de 3, sobe a 3.000. Com lote de 30, fica junto do zero" legenda="A altura é o que se perderia se a memória sumisse naquele instante. O lote pequeno parece mais seguro e, por não dar conta, deixa mais gente em risco e por mais tempo."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">inscrições só na memória</text><path d="M52 40V222H388" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="48" y="142.0" font-size="15" fill="#a9b7c6" text-anchor="end">4 mil</text><path d="M52 137.0H388" stroke="#334155"/><text x="48" y="57.0" font-size="15" fill="#a9b7c6" text-anchor="end">8 mil</text><path d="M52 52.0H388" stroke="#334155"/><text x="52" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="160" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="268" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="376" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="220" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">minutos desde a abertura</text><path d="M160 40V222" stroke="#facc15" stroke-width="1.5" stroke-dasharray="4 4"/><text x="168" y="40" font-size="15" fill="#facc15" text-anchor="start">fim do pico</text><path d="M52 222L160 52.0L376 222" fill="none" stroke="#fb8b8b" stroke-width="3"/><path d="M52 222L160 158.25L196.0 222" fill="none" stroke="#f472b6" stroke-width="3"/><path d="M52 220H376" stroke="#34d399" stroke-width="3"/><text x="251.8" y="112" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">lote de 1</text><text x="108.7" y="208" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">de 3</text><text x="216.7" y="208" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">lote de 30</text></svg>
```

A menor escolha segura sai de uma desigualdade. O banco grava $b$ linhas em $F+rb$ e precisa de ao menos $\lambda$ por unidade de tempo: $b/(F+rb)\ge\lambda$, que dá $b\ge\lambda F/(1-\lambda r)$. Com $\lambda=0{,}1$ por milissegundo, $F=25$ e $r=5$, dá 5. Se $\lambda r\ge1$, **nenhum lote resolve**: a parte por linha sozinha já ocupa o banco inteiro.

Juntando as duas contas, há um piso e um ótimo. O piso é 5, pela capacidade. O ótimo é 8, pelo custo. O lote de 30 da corrida respeita o piso com folga e paga pela folga. Pode ser uma boa decisão, desde que alguém saiba que a tomou.

## O relógio que falta no lote
Um lote só por contagem tem um defeito nas horas calmas. Se chegam 29 inscrições e depois ninguém, elas ficam na memória a noite inteira. Produtos reais usam dois gatilhos, e vale o que disparar primeiro. Na GigaSpaces, os valores de fábrica são 100 operações ou 2.000 milissegundos [@gigamirror].

Com contagem $b$ e prazo $T$, e chegada $\lambda$, o máximo em risco fica perto do menor entre $b-1$ e $\lambda T$. Em 100 inscrições por segundo, o gatilho de contagem dispara a cada segundo. Em uma por segundo, dispara o relógio, e há cerca de duas em risco. O pior momento para cair é sempre o pico.

## O mesmo lote, antes da resposta
Até aqui, o lote ficou **depois** da confirmação. E se ele ficasse antes? A ideia é antiga nos bancos de dados e se chama gravação em grupo: vários pedidos que chegam quase juntos esperam a mesma ida ao disco e são confirmados juntos [@araujo2022, p. 56]. Ninguém ouve "confirmada" antes de estar gravado.

O lote nem precisa de tamanho escolhido. Enquanto o banco grava um grupo, o próximo se forma sozinho com quem chegou. Se a chegada é $\lambda$, o grupo de equilíbrio $b$ é quem chega durante uma gravação: $b=\lambda(F+rb)$, ou $b=\lambda F/(1-\lambda r)$. É a mesma expressão do piso, agora como resultado, e não como escolha.

O programa usa os tempos inventados de antes, 25 milissegundos fixos e 5 por linha, com chegadas ao acaso durante dois minutos.

```python rodar
import random


def simula(por_minuto, minutos=2, fixo=25, linha=5):
    sorteio, chegadas, t = random.Random(3), [], 0.0
    while t < minutos * 60_000:
        t += sorteio.expovariate(por_minuto / 60_000)
        chegadas.append(t)
    livre, i, esperas, lotes = 0.0, 0, [], []
    while i < len(chegadas):
        comeca, fim = max(livre, chegadas[i]), i
        while fim < len(chegadas) and chegadas[fim] <= comeca:
            fim += 1
        livre = comeca + fixo + linha * (fim - i)
        esperas += [livre - c for c in chegadas[i:fim]]
        lotes.append(fim - i)
        i = fim
    esperas.sort()
    return sum(lotes) / len(lotes), max(lotes), esperas


print("por minuto   lote medio   maior   metade ate   99% ate (ms)")
for ritmo in (600, 3000, 6000, 9000):
    medio, maior, e = simula(ritmo)
    meio, cauda = e[len(e) // 2], e[len(e) * 99 // 100]
    print(f"{ritmo:10}{medio:13.1f}{maior:8}", end="")
    print(f"{meio:13.0f}{cauda:15.0f}")
```

Com as 6.000 por minuto da corrida, o grupo médio tem 5 inscrições, metade das pessoas recebe a resposta em até 80 milissegundos, e 99% em até 150. **Nenhuma inscrição confirmada fica só na memória.** O banco que travava em 2.000 por minuto atende o triplo, porque o que o travava era pagar os 25 milissegundos fixos a cada inscrição.

Isso muda a conversa da aula. No quadro de decisão, a opção "uma escrita por inscrição" foi recusada com razão. A gravação em grupo não estava na lista. Com esses números, ela dispensa o segundo nó, a janela de perda e o plano para o dia em que os dois caem.

Quando ela deixa de servir? Quando $\lambda r$ chega perto de 1. A 9.000 por minuto, 99% esperam até um terço de segundo; a 12.000, a parte por linha ocupa o banco inteiro, e a fila cresce sem parar. Ela também não serve quando a pessoa não pode esperar nem 50 milissegundos, ou quando o banco cai e a venda precisa continuar. São esses os casos em que o space-based ganha o lugar dele. **Compare com a melhor versão do banco, e não com a pior.**

## Quanta memória, e quantos nós
A conta de capacidade costuma assustar mais do que devia. Doze mil inscrições de 2 mil bytes são 24 milhões de bytes. Com índices e folga, cinco vezes isso: 120 milhões. Duas cópias, 240 milhões. Cabe em um telefone. **O estilo raramente é escolhido por falta de espaço.** É escolhido por ritmo.

Para o ritmo, a regra é dimensionar para o dia em que um nó falta. Se a carga do pico é $\Lambda$ e um nó atende $C$ com folga, o número é $\lceil\Lambda/C\rceil+1$. Se dois nós dividem a carga meio a meio e cada um trabalha a 60%, a queda de um manda 120% para o outro. A cópia existe, os dados estão lá, e o serviço cai do mesmo jeito. Ter a cópia protege o **dado**; ter a folga protege o **serviço**.

## Duas cópias, medidas com honestidade
A segunda cópia muda o acontecimento que causa a perda. Antes, bastaria um nó cair. Agora, precisam cair os dois antes que uma terceira cópia fique pronta. Quanto isso vale?

Chame de $p$ a chance de um nó cair em uma hora, e de $\beta$ a fração das quedas que têm causa comum e levam os dois. A chance de perder os dois na mesma hora é $\beta p+(1-\beta p)\,[(1-\beta)p]^2$. O programa usa $p=0{,}001$ e mostra o inverso, em horas.

```python rodar
def os_dois(p, comum):
    sozinho = p * (1 - comum)
    return p * comum + (1 - p * comum) * sozinho**2


p = 0.001
print("quedas com causa comum   horas ate cairem os dois")
for comum in (0, 0.01, 0.10, 0.37):
    print(f"{comum:22.0%}{1 / os_dois(p, comum):27,.0f}")
```

Sem causa comum, é um acidente a cada 114 anos. Com 10% de causa comum, é a cada 14 meses. Com os 37% que o Google observou, a cada quatro meses. **Quem manda na conta é a causa comum, e não a confiabilidade de cada máquina.** Trocar por máquinas dez vezes melhores ajuda dez vezes. Reduzir $\beta$ de 10% para 1% ajuda quase o mesmo, e pode custar uma mudança de tomada.

::: limite O que a conta aproveita mal
Os 37% vêm de um ano de dados do armazenamento do Google, publicados em 2010, e contam máquinas quaisquer do mesmo agrupamento. Duas máquinas postas de propósito em prédios diferentes têm $\beta$ menor. O número entra aqui para mostrar a ordem de grandeza, e não para prever a sua instalação.
:::

A pergunta útil para Tainá deixa de ser "quantas cópias?" e passa a ser "o que as duas têm em comum?". Mesma tomada, mesmo armário, mesma versão do sistema, mesma pessoa que reinicia as duas. A última linha da lista aparece em um dos casos mais adiante.

# linhas
## Quem decide: a chave escolhe o dono
A primeira linha da folha diz que o nó guarda e confirma. Com vários nós, aparece a pergunta: **qual** nó? A resposta comum é uma função sobre a chave do item. Na Hazelcast, por exemplo, um cálculo sobre a chave indica a partição, e as partições se espalham pelos membros do grupo, sem que um membro guarde a principal e a cópia da mesma [@hzbackup]. A escolha da chave e a redistribuição são assunto da aula [aula:shard].

O que interessa aqui é o que se ganha com um dono só. Dentro dele, os pedidos sobre o mesmo item formam uma fila, e cada um vê o resultado do anterior. Não é preciso trava entre máquinas. Pat Helland deu nome a essa unidade: a **entidade** mora em uma máquina por vez, e a aplicação só pode contar com transação dentro dela [@helland2007, p. 133-134].

O preço aparece quando um pedido toca dois donos. Faça a conta. Um pedido comum ocupa um nó por uma unidade de tempo. Um pedido que toca dois ocupa os dois, por essa unidade mais o tempo $c$ da conversa entre eles. Se a fração $m$ dos pedidos é do segundo tipo, $K$ nós atendem no máximo
$$ \frac{K}{(1-m)+2m(1+c)} $$
pedidos por unidade de tempo. Com uma conversa dez vezes mais longa que o trabalho, 1% de pedidos duplos tira 17% da capacidade. Com 10%, sobra menos de um terço. A fórmula é da aula e é otimista, porque supõe trabalho perfeitamente dividido.

Por isso o estilo depende de uma pergunta sobre o **negócio**, feita antes de qualquer ferramenta: as decisões cabem dentro de uma chave? Michael Stonebraker e colegas defenderam que muitos sistemas de transações são assim, em forma de árvore, com tudo pendurado em um cliente ou em um pedido [@stonebraker2007, p. 1153]. É a experiência deles com projetos de grandes empresas, e não um levantamento. Uma inscrição em uma prova cabe. "No máximo duas provas por pessoa", com provas em nós diferentes, não cabe.

## Por que duas cópias não podem decidir sozinhas
A aula mostrou Bruna e Hamid com a mesma vaga. Aquilo não foi descuido de quem programou. É impossível fazer diferente, e a prova é curta.

::: teorema Ninguém vende a última vaga sozinho em dois lugares
Dois nós têm cópias do número de vagas. Não existe regra que garanta, ao mesmo tempo: (1) cada nó responde sem falar com o outro; (2) quem pede quando ainda há vaga e ninguém mais está pedindo recebe a vaga; (3) nunca se vende mais do que existe.
:::

::: demonstracao
Suponha que exista uma regra assim e que reste uma vaga. Considere três situações.

Na primeira, só Bruna pede, no nó 1. Pela condição 2, o nó 1 vende.

Na segunda, só Hamid pede, no nó 2. Pela mesma condição, o nó 2 vende.

Na terceira, os dois pedem ao mesmo tempo. Pela condição 1, o nó 1 responde sem saber de Hamid. Tudo o que ele vê é igual ao da primeira situação, e então ele vende. O nó 2 vê o mesmo que na segunda, e vende. São duas vendas para uma vaga, o que contraria a condição 3.
:::

A prova é nossa e trata um caso particular. Peter Bailis e colegas provaram a versão geral. Uma regra do negócio pode ser mantida sem coordenação **se, e somente se**, juntar dois estados válidos, obtidos em separado, sempre dá outro estado válido [@bailis2014, p. 5 da versão estendida]. Na tabela deles, "o saldo fica acima de um mínimo" sobrevive a somas simultâneas e **não** sobrevive a retiradas simultâneas [@bailis2014, p. 7 da versão estendida].

O teorema vira um filtro de projeto. Percorra as regras e pergunte se juntar dois estados válidos pode quebrar cada uma.

| Regra da corrida | Juntar dois estados válidos | Precisa de dono? |
|---|---|---|
| Guardar o nome e o tamanho da camiseta | Continua válido | Não |
| Contar visitas à página | Continua válido, se somar | Não |
| Não passar de 12.000 inscrições | Pode passar | Sim |
| Número de peito único, escolhido pela pessoa | Pode repetir | Sim |
| Número de peito único, dado pelo sistema | Continua válido, se cada nó tiver a sua faixa | Não |

A última linha tem uma lição. A mesma necessidade, número único, exige ou dispensa conversa conforme **quem escolhe o número**. Mudar a regra pode sair mais barato do que mudar a máquina.

## Cotas: conversar antes, e não na hora
Existe uma saída entre "um dono para tudo" e "cópias livres". Patrick O'Neil descreveu em 1986 um método em que a transação reserva uma parte do valor e garante que ela estará disponível, sem impedir os outros de mexer no resto [@oneil1986]. Aplicado a vagas, vira **cota**: cada nó recebe um pedaço do estoque e vende sozinho enquanto o seu durar.

::: teorema Cotas nunca vendem demais
Há $E$ vagas. Cada nó $i$ começa com $q_i$, e a soma dos $q_i$ é no máximo $E$. Um nó só vende se a sua cota for positiva, e então a diminui em 1. Para passar cota adiante, quem dá **subtrai primeiro** e só depois envia; quem recebe soma cada envio uma única vez. Então o total vendido nunca passa de $E$, mesmo que envios atrasem ou se percam.
:::

::: demonstracao
Seja $S$ a soma das cotas nos nós, das vagas em trânsito e das já vendidas. No começo, $S\le E$. Uma venda tira 1 da cota e soma 1 às vendidas: $S$ não muda. Ao dar cota, o que sai do nó passa a estar em trânsito: não muda. Ao receber, sai do trânsito e entra na cota: não muda. Um envio perdido só diminui o que está em trânsito. Nenhum passo aumenta $S$, e então $S\le E$ sempre. As vendidas são uma das parcelas, todas não negativas, e não passam de $S$.
:::

O programa compara três políticas para 130 pedidos e 100 vagas em quatro nós. Mais da metade dos pedidos chega ao nó 0. "Conversa" é uma viagem entre nós antes de responder.

```python rodar
import random


def pedidos(n=130):
    return random.Random(4).choices(range(4), [4, 2, 1, 1], k=n)


def copias(estoque, troca):
    visto, meus, vendidas = 0, [0] * 4, 0
    for i, no in enumerate(pedidos()):
        if i % troca == 0:
            visto, meus = vendidas, [0] * 4
        if visto + meus[no] < estoque:
            meus[no] += 1
            vendidas += 1
    return vendidas, 0


def dono(estoque):
    lista = pedidos()
    return min(estoque, len(lista)), sum(no != 0 for no in lista)


def cotas(estoque):
    cota, vendidas, viagens = [estoque // 4] * 4, 0, 0
    for no in pedidos():
        if cota[no] == 0 and sum(cota):
            rico = cota.index(max(cota))
            leva = (cota[rico] + 1) // 2
            cota[rico] -= leva
            cota[no] += leva
            viagens += 1
        if cota[no]:
            cota[no] -= 1
            vendidas += 1
    return vendidas, viagens


for nome, (v, c) in {
    "copias, troca a cada 40": copias(100, 40),
    "copias, troca a cada 15": copias(100, 15),
    "um dono": dono(100),
    "cotas": cotas(100),
}.items():
    print(f"{nome:23} vendidas {v:3}   conversas {c:3}")
```

As cópias livres não conversam na hora e vendem além: 13 a mais quando trocam notícias a cada 40 pedidos, 3 quando trocam a cada 15. Trocar mais rápido encolhe o erro e não o elimina. Um dono acerta e faz 54 viagens. As cotas acertam com 8.

```svg alt="Quatro colunas de vagas restantes: nó 0 com zero, nó 1 com 13, nó 2 com 17 e nó 3 com 20. Uma seta leva vagas do nó 3 ao nó 0" legenda="A parte verde é o que cada nó ainda pode vender sem falar com ninguém. Só existe conversa quando uma coluna esvazia. Números de ilustração."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">100 vagas em quatro cotas</text><rect x="24" y="60" width="70" height="110" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><rect x="24" y="170.0" width="70" height="0.0" fill="#34d399"/><text x="59" y="190" font-size="15" fill="#a9b7c6" text-anchor="middle">nó 0</text><text x="59" y="120" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">0</text><rect x="118" y="60" width="70" height="110" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><rect x="118" y="112.8" width="70" height="57.2" fill="#34d399"/><text x="153" y="190" font-size="15" fill="#a9b7c6" text-anchor="middle">nó 1</text><text x="153" y="150" font-size="18" fill="#0f1419" text-anchor="middle" font-weight="700">13</text><rect x="212" y="60" width="70" height="110" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><rect x="212" y="95.19999999999999" width="70" height="74.80000000000001" fill="#34d399"/><text x="247" y="190" font-size="15" fill="#a9b7c6" text-anchor="middle">nó 2</text><text x="247" y="150" font-size="18" fill="#0f1419" text-anchor="middle" font-weight="700">17</text><rect x="306" y="60" width="70" height="110" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><rect x="306" y="82.0" width="70" height="88.0" fill="#34d399"/><text x="341" y="190" font-size="15" fill="#a9b7c6" text-anchor="middle">nó 3</text><text x="341" y="150" font-size="18" fill="#0f1419" text-anchor="middle" font-weight="700">20</text><path d="M341 54V44H59V52" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M59 60l-6 -10h12z" fill="#facc15"/><text x="200" y="216" font-size="15" fill="#facc15" text-anchor="middle">o nó 0 vendeu a sua parte e pede mais</text><text x="200" y="238" font-size="15" fill="#e6edf3" text-anchor="middle">o nó 3 subtrai 10 e só depois envia</text></svg>
```

A cota tem dois custos. Uma mensagem perdida deixa vagas presas: o sistema diz "esgotado" com vaga sobrando. É um erro do lado seguro, e precisa de alguém que confira no fim do dia. E as viagens se concentram no final, quando restam poucas. **As últimas vagas sempre custam conversa.** O teorema anterior diz por quê.

## O que "copiado" quer dizer
A solução da aula é copiar para o segundo nó **antes** de responder. A ordem é tudo.

| Ordem | O que a pessoa espera | O que uma queda leva |
|---|---|---|
| Responde, depois copia | Só o nó 1 | O que ainda não foi copiado |
| Copia, depois responde | Uma viagem ao nó 2 | Nada, se o nó 2 assumir com tudo |
| Grava em disco, depois responde | O disco | Nada do que foi gravado, se o disco sobreviver |

A Hazelcast documenta os dois primeiros e adota o segundo por padrão: uma cópia síncrona e nenhuma assíncrona. Cada cópia custa a memória inteira outra vez [@hzbackup]. O Redis em grupo usa cópia assíncrona, e a especificação dele avisa que há sempre uma janela em que gravações já confirmadas podem se perder [@rediscluster].

O Redis tem um comando, `WAIT`, que espera a gravação chegar a um número de réplicas. A documentação é clara: ele **não** torna o sistema fortemente consistente. Mesmo copiada, a gravação pode sumir se, na troca, for promovida uma réplica que não a recebeu [@rediswait].

A lição vale para qualquer produto. Copiar antes de responder é metade da garantia. A outra metade é que **só possa assumir quem tem tudo**. Quando há dúvida sobre quem está vivo, essa segunda parte exige o acordo de uma maioria, que é o assunto da aula [aula:quorum]. Com dois nós, não existe maioria: se um deixa de ouvir o outro, nenhum sabe se o vizinho caiu ou se a rede partiu. Tainá precisa de uma terceira opinião, mesmo que seja uma máquina pequena que não guarda inscrição nenhuma.

## Quem declara que o nó morreu
A cópia só assume depois que alguém decide que o dono caiu. Ninguém vê uma queda. O que se vê é **silêncio**, e silêncio tem outras causas: a rede engasgou, ou o programa parou por instantes para limpar a própria memória.

O prazo é uma escolha com dois erros possíveis. Prazo curto troca o dono sem necessidade, e o antigo, vivo, pode continuar vendendo. Prazo longo deixa a prova sem quem a venda. A Hazelcast oferece um detector que aprende o ritmo dos sinais. Os valores de fábrica dele são um sinal a cada 5 segundos e tolerância a pausas de até 60, e o manual cita a limpeza de memória como motivo da margem [@hzsplit].

Ponha isso na conta da corrida. A 100 inscrições por segundo, um minuto de espera são 6.000 pessoas vendo erro, metade de todas as vagas. **A queda que não perde nenhuma inscrição ainda pode estragar a abertura.** Se o pico dura dois minutos, o prazo de fábrica não foi pensado para ele. Encurtar o prazo pede a outra proteção: o dono antigo precisa ser impedido de vender depois de substituído. O jeito é dar um número a cada mandato e recusar, no banco e na cópia, qualquer gravação com número velho. A aula [aula:lockdist] mostra esse número em ação.

## O botão apertado duas vezes
Volte a Caetano. O nó confirma a inscrição 73 e cai antes de a resposta chegar ao telefone. Ele vê um erro e aperta de novo. O nó 2 tem a 73 e recebe um segundo pedido. São duas inscrições?

Do lado de Caetano, "não chegou" e "chegou, e a resposta se perdeu" são iguais. Nenhum desenho de servidor desfaz essa dúvida sozinho. A saída é o pedido levar um **número próprio**, criado no telefone antes do primeiro toque. O dono guarda o número junto da vaga. Se ele reaparece, devolve a mesma confirmação e não gasta outra vaga.

Há um detalhe que só aparece neste estilo: esse número tem de ser **copiado junto** com a inscrição, no mesmo passo. Se a inscrição chega ao nó 2 e o número não, o nó 2 vende de novo para a mesma pessoa. O dado e a prova de que ele já foi tratado formam uma coisa só. Helland tira a mesma conclusão para qualquer entidade: quem recebe mensagens precisa lembrar as que já tratou [@helland2007, p. 135].

## A gravação que acontece duas vezes
A segunda linha da folha parece inofensiva: a cada 30, o nó grava no banco. Imagine que o banco gravou e o nó caiu antes de saber. O nó novo tenta de novo. Ou que o lote 3 chegou antes do lote 2.

O programa entrega três lotes fora de ordem, com um repetido, e guarda o resultado de dois jeitos.

```python rodar
import sqlite3

banco = sqlite3.connect(":memory:")
banco.execute("create table soma(prova, vendidas)")
banco.execute("create table valor(prova, vendidas, versao)")
banco.execute("insert into soma values ('10 km', 0)")
banco.execute("insert into valor values ('10 km', 0, 0)")

lotes = [(1, 30, 30), (2, 30, 60), (3, 20, 80)]
chegada = [lotes[0], lotes[2], lotes[1], lotes[1]]
for versao, novas, total in chegada:
    banco.execute("update soma set vendidas = vendidas + ?", (novas,))
    banco.execute(
        "update valor set vendidas=?, versao=? where versao < ?",
        (total, versao, versao),
    )
print("somando:  ", *banco.execute("select * from soma"))
print("pelo total:", *banco.execute("select * from valor"))
```

Somar as novas deu 110 inscrições, com 80 pessoas. Guardar o **total com a versão** deu 80. A regra "só aceito versão maior que a minha" torna a repetição inofensiva e resolve a ordem. A aula [aula:idem] trata do princípio geral.

A documentação do Coherence, da Oracle, faz disso exigência: toda operação deve poder ser repetida sem efeito extra. Ela lista outras consequências de gravar depois [@coherence]:

- a transação na memória termina antes da transação no banco, e por isso o banco **não pode recusar**; se puder, é preciso prever como desfazer;
- a ordem das gravações pode mudar, e as restrições de integridade têm de tolerar isso;
- se outra aplicação escreve no mesmo banco, não há como garantir ausência de conflito, e o caso vai para uma regra aproximada ou para uma pessoa.

Leia o primeiro item outra vez. A pessoa recebeu "confirmada", e uma hora depois o banco recusa porque o CPF é inválido. **Toda validação que o banco fazia precisa subir para a memória**, antes da resposta. É trabalho que ninguém põe na estimativa.

Em troca há um ganho pouco lembrado. Se a mesma pessoa muda a camiseta três vezes no intervalo, só a última vai ao banco [@coherence]. Para auditoria, esse ganho é uma perda: as duas mudanças do meio nunca existiram. Quem precisa delas grava eventos, e não estados.

## Levantar de novo: a conta que decide o plantão
Depois de uma queda total, a memória está vazia. Quanto tempo até atender? São duas parcelas: ler a última fotografia, e refazer o que veio depois dela.

$$ R=\frac{D}{v}+\frac{L}{u} $$

$D$ é o tamanho dos dados, $v$ a velocidade de leitura, $L$ o que há no registro desde a foto e $u$ a velocidade de refazer. Fotografias frequentes encolhem $L$ e gastam máquina no dia a dia.

Três medidas publicadas mostram onde está a alavanca.

| Sistema | Dados | Tempo | Por segundo | Com quantas máquinas |
|---|---|---|---|---|
| SiloR, 2014 | 43,2 GB | 106 s | 0,41 GB | 1 |
| RAMCloud, 2011 | 35 GB | 1,6 s | 21,9 GB | 60 |
| RAMCloud, por máquina | | | 0,36 GB | 1 |

Os tempos são dos autores [@zheng2014, p. 465; @ongaro2011, p. 29]; as divisões são nossas. Os dois sistemas são muito diferentes, e a vazão **por máquina** quase coincide. O RAMCloud não lê mais rápido. Ele espalha as cópias por todos os discos do grupo e põe todos para ler ao mesmo tempo. Com isso, guarda **uma** só cópia em memória, e as outras em disco, onde o espaço custa menos [@ongaro2011, p. 29]. É um terceiro caminho entre memória em dobro e espera longa, e só existe com muitas máquinas. Dois nós não têm para onde espalhar.

O laboratório de banco de dados da Universidade Federal do Ceará atacou o mesmo problema por outro lado. A tese de Arlino Magalhães de Araújo parte de um incômodo: o banco só volta a atender quando a recuperação **termina**. Ele propõe organizar o registro como um índice, de modo que cada item possa ser restaurado no momento em que alguém o pede. No protótipo sobre o Redis, a parada antes de voltar a atender foi de 0,0079 segundo. A recuperação completa, porém, demorou **mais** que a tradicional [@araujo2022, p. 92-93]. Trocou-se tempo total por tempo até o primeiro atendimento, e é este que a pessoa na fila sente. Os testes são do próprio autor, com um programa de carga padrão. Uma revisão do mesmo grupo compara as estratégias de recuperação dos produtos atuais [@magalhaes2021].

Falta a pergunta de sempre: alguém já cronometrou? Uma recuperação nunca ensaiada tem tempo desconhecido, e não curto.

## Onde pôr as cópias, com muitas máquinas
Com dois nós, a escolha é uma só. Com centenas, cada bloco de dados vai para três máquinas, e o hábito é sorteá-las. Asaf Cidon e colegas mostraram que o sorteio tem um defeito escondido: com blocos suficientes, **qualquer trio** de máquinas guarda todas as cópias de algum bloco. Se três caem juntas, algo se perde quase com certeza [@cidon2013, p. 37-38].

A alternativa é fixar poucos trios e obrigar cada bloco a morar inteiro em um deles. O programa conta, em nove máquinas, em quantas das quedas triplas se perde alguma coisa.

```python rodar
import random
from itertools import combinations

nos = range(9)
quedas = list(combinations(nos, 3))


def risco(lugares):
    return sum(q in lugares for q in quedas) / len(quedas)


def sortear(blocos):
    return {tuple(sorted(sorteio.sample(nos, 3))) for _ in range(blocos)}


sorteio = random.Random(1)
print("trios que podem cair juntos:", len(quedas))
for blocos in (10, 50, 200, 1000):
    usados = sortear(blocos)
    print(f"{blocos:5} blocos ao acaso: {len(usados):3} trios, perde algo em {risco(usados):.0%}")
fixos = {(0, 1, 2), (3, 4, 5), (6, 7, 8)}
print(f"trios fixos: {risco(fixos):.1%}")
```

```svg alt="Nove máquinas em cada lado. À esquerda, triângulos ligam trios sorteados e se cruzam. À direita, três grupos fixos de três máquinas" legenda="Cada contorno é um trio que guarda todas as cópias de algum bloco. Escolha três máquinas para cair: à esquerda, é provável que formem um dos contornos; à direita, é raro."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="92" y="28" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">sorteadas</text><text x="302" y="28" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">trios fixos</text><path d="M197 44V252" stroke="#475569"/><path d="M92 142L148 142L36 198Z" fill="none" stroke="#fb8b8b" stroke-width="1.5" opacity="0.65"/><path d="M148 198L36 86L36 198Z" fill="none" stroke="#fb8b8b" stroke-width="1.5" opacity="0.65"/><path d="M92 198L36 142L148 142Z" fill="none" stroke="#fb8b8b" stroke-width="1.5" opacity="0.65"/><path d="M36 86L148 86L148 198Z" fill="none" stroke="#fb8b8b" stroke-width="1.5" opacity="0.65"/><path d="M148 142L92 198L36 198Z" fill="none" stroke="#fb8b8b" stroke-width="1.5" opacity="0.65"/><path d="M36 142L36 198L92 142Z" fill="none" stroke="#fb8b8b" stroke-width="1.5" opacity="0.65"/><path d="M92 86L36 142L36 86Z" fill="none" stroke="#fb8b8b" stroke-width="1.5" opacity="0.65"/><path d="M36 142L36 198L148 86Z" fill="none" stroke="#fb8b8b" stroke-width="1.5" opacity="0.65"/><path d="M148 86L36 198L92 86Z" fill="none" stroke="#fb8b8b" stroke-width="1.5" opacity="0.65"/><rect x="222" y="64" width="160" height="44" rx="20" fill="none" stroke="#6aaeff" stroke-width="2.5"/><rect x="222" y="120" width="160" height="44" rx="20" fill="none" stroke="#facc15" stroke-width="2.5"/><rect x="222" y="176" width="160" height="44" rx="20" fill="none" stroke="#34d399" stroke-width="2.5"/><circle cx="36" cy="86" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="36" y="91" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><circle cx="92" cy="86" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="92" y="91" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><circle cx="148" cy="86" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="148" y="91" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><circle cx="36" cy="142" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="36" y="147" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><circle cx="92" cy="142" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="92" y="147" font-size="15" fill="#e6edf3" text-anchor="middle">5</text><circle cx="148" cy="142" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="148" y="147" font-size="15" fill="#e6edf3" text-anchor="middle">6</text><circle cx="36" cy="198" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="36" y="203" font-size="15" fill="#e6edf3" text-anchor="middle">7</text><circle cx="92" cy="198" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="92" y="203" font-size="15" fill="#e6edf3" text-anchor="middle">8</text><circle cx="148" cy="198" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="148" y="203" font-size="15" fill="#e6edf3" text-anchor="middle">9</text><circle cx="246" cy="86" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="246" y="91" font-size="15" fill="#e6edf3" text-anchor="middle">1</text><circle cx="302" cy="86" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="302" y="91" font-size="15" fill="#e6edf3" text-anchor="middle">2</text><circle cx="358" cy="86" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="358" y="91" font-size="15" fill="#e6edf3" text-anchor="middle">3</text><circle cx="246" cy="142" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="246" y="147" font-size="15" fill="#e6edf3" text-anchor="middle">4</text><circle cx="302" cy="142" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="302" y="147" font-size="15" fill="#e6edf3" text-anchor="middle">5</text><circle cx="358" cy="142" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="358" y="147" font-size="15" fill="#e6edf3" text-anchor="middle">6</text><circle cx="246" cy="198" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="246" y="203" font-size="15" fill="#e6edf3" text-anchor="middle">7</text><circle cx="302" cy="198" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="302" y="203" font-size="15" fill="#e6edf3" text-anchor="middle">8</text><circle cx="358" cy="198" r="14" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="358" y="203" font-size="15" fill="#e6edf3" text-anchor="middle">9</text><text x="92" y="244" font-size="15" fill="#e6edf3" text-anchor="middle">muitos trios</text><text x="302" y="244" font-size="15" fill="#e6edf3" text-anchor="middle">só 3 trios em 84</text></svg>
```

Com mil blocos sorteados, toda queda tripla perde algo. Com trios fixos, 3 em 84. Em um grupo de cinco mil máquinas, os autores calculam que a chance de perda em uma falta de energia vai de 99,99% a 0,15% [@cidon2013, p. 37].

Não há milagre: a perda **média** é a mesma. Com trios fixos, quando se perde, perde-se um terço de tudo o que as nove máquinas guardavam. Os autores contam que vários operadores preferem assim, porque cada incidente tem um custo fixo de investigação que não depende do tamanho [@cidon2013, p. 37]. Outros prefeririam o contrário. Para a corrida, perder 20 inscrições toda semana ou 4.000 uma vez na vida é uma pergunta para Ilse, e as duas respostas são defensáveis.

# quebre
## Saldo zero e cartão cobrado de novo: Twilio, 2013
A Twilio vende chamadas e mensagens, e guardava os saldos em uso dos clientes em um Redis na memória, com um servidor principal e várias réplicas em prédios diferentes. O relato público da empresa conta o que houve em 18 de julho de 2013 [@twilio2013].

1. Uma falha de rede desligou todas as réplicas do principal, ao mesmo tempo.
2. Todas voltaram ao mesmo tempo e pediram uma cópia completa. O principal ficou sobrecarregado.
3. A equipe de plantão entendeu que ele precisava ser reiniciado, e reiniciou.
4. Ele subiu com um arquivo de configuração errado, tentou se recuperar de um registro que não existia e **perdeu todos os saldos**. Também subiu em modo de leitura.
5. Com saldo zero, cada mensagem enviada disparava a recarga automática no cartão. O pagamento passava, e o saldo não podia ser atualizado. A próxima mensagem cobrava outra vez.

A empresa informa que 1,4% dos clientes foram afetados. A recuperação foi possível porque existia um segundo registro, independente, em um banco relacional.

Três leituras para o estilo, que são da aula. As réplicas estavam em prédios diferentes e caíram **juntas**, porque dependiam do mesmo principal: a causa comum era o desenho. O estrago maior não veio do dado perdido, e sim de um programa que tratou **"não sei" como "zero"**. E o banco de trás salvou a empresa justamente por não depender da memória.

A correção que eles anunciaram começa por aí: sem saldo conhecido, ou sem poder gravar, o sistema não cobra nem suspende. Na corrida, a frase equivalente é "sem saber quantas vagas restam, não venda e não diga esgotado".

## As cópias em armários diferentes caíram juntas: GitHub, 2016
Em janeiro de 2016, uma breve falha de energia reiniciou pouco mais de 25% dos servidores do GitHub. O serviço ficou fora por duas horas e seis minutos [@github2016].

Os membros de cada grupo de Redis estavam em armários diferentes, como manda o manual. Mesmo assim, houve grupos em que **todos** os membros caíram: as máquinas afetadas eram do mesmo modelo, e um defeito conhecido desse modelo impedia que enxergassem os próprios discos ao religar. Ninguém tinha listado "modelo da máquina" como causa comum.

A segunda surpresa estava no código. A aplicação não conseguia **iniciar** sem o Redis. A equipe relata que essa dependência entrou sem querer. O que era um acelerador tinha virado peça obrigatória. A empresa verificou depois que não houve perda de dados.

Um teste simples teria mostrado as duas coisas: desligar o grupo inteiro da memória, em um dia calmo, e ver o que acontece.

## Quando a rede parte: Hazelcast e Redis sob teste
Kyle Kingsbury mantém o projeto Jepsen, que corta a rede entre máquinas de propósito e confere se o sistema cumpre o que promete. Em 2017, ele testou a Hazelcast 3.8.3, por conta própria e sem pagamento, com a proteção de maioria ligada onde ela existia [@jepsenhz].

- **Fila:** 2% das mensagens confirmadas sumiram em um teste de 20 minutos.
- **Trava:** vários programas conseguiram a mesma trava ao mesmo tempo.
- **Gerador de números únicos:** pouco mais de 10% dos números saíram repetidos em 30 segundos.
- **Mapa com regra de junção própria:** 1.298 gravações confirmadas, nenhuma perdida.

O último item confirma, por experimento, o teorema de Bailis: a estrutura testada só crescia, e juntar dois conjuntos válidos dá um conjunto válido. A aula [aula:crdt] trata dessas estruturas.

Em 2013, ele havia testado o Redis com o vigia de troca automática. De 1.998 gravações confirmadas, 1.126 desapareceram: **56%** [@jepsenredis]. Dois principais aceitaram gravações ao mesmo tempo, e as de um deles foram jogadas fora.

::: limite O que esses testes não dizem
São testes de versões antigas, com cortes de rede provocados e intervalos encurtados. O percentual depende da duração do corte e não estima o que acontece em um ano de produção. Kingsbury também diz para que o produto serve: guardar o que pode ser refeito, e dados em que a perda pesa pouco. A crítica dele é aos nomes. Uma trava que não tranca não deveria se chamar trava.
:::

Um estudo maior mostra que não se trata de dois produtos infelizes. Ahmed Alquraan e colegas analisaram 136 falhas causadas por cortes de rede em 25 sistemas, entre eles Redis, Hazelcast, Infinispan e Ignite. Em 80% o efeito foi grave, e o mais comum foi perda de dados, com 27%. Em 90%, **nenhum aviso** chegou a quem usava [@alquraan2018, seção 4.1]. A amostra foi montada com casos importantes e provocados só por rede, e por isso não diz com que frequência isso acontece. Diz como é quando acontece: em silêncio. Isolar uma única máquina foi suficiente em 88% dos casos [@alquraan2018, p. 2 do PDF], o que cabe em um ensaio de uma tarde.

O que mudou? A documentação da versão 5.5 descreve um subsistema com acordo de maioria para contadores, travas e semáforos. E avisa: sem configurar os membros dele, essas estruturas rodam em um modo **inseguro**, que é o de fábrica, e uma soma confirmada pode se perder [@hzcp]. A proteção por tamanho mínimo do grupo continua existindo, com uma janela de segundos ou dezenas de segundos até perceber a divisão [@hzsplit]. A solução existe, e é preciso ligá-la. Pergunte ao fornecedor pelo valor de fábrica, e não pela lista de recursos.

## Crescer no meio do pico: a maior loja virtual do Brasil
"Se faltar capacidade, a gente põe mais um nó." Em serviço sem memória própria, isso funciona em minutos. Aqui, o nó novo chega **vazio**, e os dados precisam viajar até ele, saindo de máquinas que já estão ocupadas.

Rebecca Taft e colegas mediram o problema com dados da B2W, que o artigo apresenta como a maior loja virtual do Brasil na época. Eram os registros de carrinho e de pagamento, em que o pico do dia é cerca de dez vezes o vale [@taft2018, p. 205 e 213]. Duas pessoas da empresa assinam o trabalho.

O sistema deles prevê a carga e move os dados **antes**. Comparado com o que reage depois da sobrecarga, teve 72% menos violações do limite de demora. Comparado com manter sempre a capacidade do pico, usou metade dos servidores [@taft2018, p. 205].

O detalhe que interessa a quem está desenhando: mover metade de um banco de 1,1 GB sem atrapalhar os pedidos levou 2.112 segundos, cerca de 35 minutos, com um par de processos de envio e recepção [@taft2018, p. 214]. O gargalo não era a rede. Era não roubar processador de quem estava comprando.

Leia com três cuidados. O carrinho tem chaves sorteadas e carga bem espalhada. O estoque, que tem picos imprevisíveis, ficou **fora** do estudo [@taft2018, p. 213]. E as cópias também ficaram fora, para simplificar [@taft2018, p. 206]. A corrida é o caso difícil: um evento por ano, sem histórico, com hora marcada. A resposta dela é mais antiga e mais barata: **acrescentar os nós na véspera**.

## A vaga que todo mundo quer
Dividir por chave só ajuda se os pedidos se dividem também. Se uma prova concentra a fração $h$ dos pedidos e cada nó atende $C$, o total atendido não passa de $C/h$, com quantos nós houver. Com $h=0{,}4$, o teto é de dois nós e meio. O sexto nó da corrida fica olhando.

No Facebook, uma única chave chegava a responder por 20% dos pedidos de um servidor. A equipe avalia que redistribuir as chaves de um servidor caído era arriscado por isso: quem herdasse a chave quente poderia cair também [@nishtala2013, p. 6 do PDF]. Para leitura, a saída é copiar a chave quente em vários lugares. Para **decisão**, é a cota da seção anterior: a prova de 10 km vira quatro pedaços de 2.500 vagas, cada um com o seu dono.

## O banco de trás conta outra história
Durante o pico, há duas verdades. A memória sabe quantas vagas foram vendidas. O banco sabe quantas foram gravadas. Quem lê o banco lê o passado, e raramente é avisado disso.

Acompanhe uma tarde na corrida, com números inventados. Às 12h02, o painel do patrocinador lê o banco e mostra 8.400 inscrições. A memória tem 11.900. O patrocinador compra anúncios para "encher as vagas que faltam". Às 12h03, esgota. Os anúncios chegam às 12h30 e levam gente a uma página fechada. Nenhum programa falhou.

O fornecedor avisa de um caso mais grave. Se a peça que grava no banco para, as mudanças se acumulam em um registro na memória, que transborda para o disco quando cresce. Há um limite configurável de um milhão de pacotes. Ao atingi-lo, há duas opções: recusar novas operações ou **descartar as mais antigas** [@gigamirror]. A primeira para as vendas. A segunda perde dados em silêncio. O valor de fábrica é a primeira, e convém confirmar o da sua instalação.

Três medidas baratas evitam as duas histórias:

1. **Meça o atraso em registros e em segundos**, e mostre-o ao lado de qualquer número que venha do banco.
2. **Confira os totais** depois do pico, por prova e por faixa de horário: vendidas na memória, gravadas no banco, pagamentos recebidos. São três fontes independentes, e a terceira não depende do seu sistema.
3. **Ninguém escreve no banco por fora.** Uma correção manual feita durante o pico será atropelada pelo próximo lote.

## A alternativa que quase ninguém compara
Antes de distribuir, vale perguntar quanto uma máquina só aguenta. A LMAX, uma bolsa de negociação de varejo, fez o contrário do estilo e chegou à mesma velocidade. Martin Fowler descreveu o sistema em 2011: toda a regra de negócio roda na memória, em **uma única linha de execução**, com capacidade informada de 6 milhões de ordens por segundo [@fowler2011].

O segredo da durabilidade é a ordem dos passos. Cada pedido é registrado em disco e enviado às cópias **antes** de ser processado. O estado pode ser refeito a partir dos pedidos. Há duas cópias no prédio principal e uma em outro, todas processando tudo, e só a resposta de uma é usada. Com a fotografia de cada noite, reiniciar leva menos de um minuto.

Não há janela de perda como a da corrida, porque o que se grava é a entrada, em sequência, e não o resultado em um banco. Escrever em sequência é barato até em disco lento.

Os números são da empresa, contados por um autor respeitado que não os mediu. O próprio texto diz que a escolha faz sentido quando cada pedido muda a situação do seguinte. É o caso de vagas em uma prova. Doze mil inscrições em dois minutos são **cem por segundo**. Uma máquina com registro em sequência, e outra pronta para assumir, atende isso com muita folga. A aula escolheu dois nós com lote para o banco, e esta seção sugere uma quarta opção que o quadro de decisão não listou.

## Quando a memória deixa de compensar
Jim Gray e Gianfranco Putzolu fizeram em 1987 a pergunta econômica: a partir de que frequência de uso vale guardar um dado na memória? A resposta sai de igualar o aluguel da memória ao preço de buscar no disco. Com os preços da época, um registro de mil bytes usado mais de uma vez a cada cinco minutos merecia a memória. A conta foi refeita em 1997, 2007 e 2019 [@zhang2025, p. 1].

Em 2025, Tong Zhang e colegas a refizeram de novo para máquinas de inteligência artificial com discos de altíssimo desempenho, e o limite caiu de minutos para **poucos segundos** [@zhang2025, p. 1]. Parte dos autores trabalha em empresas que vendem esses discos e placas, e o equipamento não é o de um servidor comum. A direção merece atenção: quando o disco fica rápido o bastante, cai o argumento de que tudo precisa morar na memória. Sobra o argumento do **dono único**, que não depende do preço da memória.

## Vender a mais também pode ser uma decisão
Até aqui, vender 103 vagas de 100 foi tratado como defeito. As companhias aéreas fazem isso de propósito há décadas, e a pesquisa operacional estuda quanto. Marvin Rothstein conta que elas passaram da negação à admissão aos poucos, e que o assunto continuava mal resolvido para o público [@rothstein1985].

O raciocínio serve à corrida, porque parte dos inscritos não aparece na largada. Cada inscrito vem com chance $q$, sem relação com os outros. Uma vaga ocupada vale $v$. Recusar alguém na largada custa $c$.

::: teorema Até quando vale vender mais uma
Com $n$ inscrições vendidas para $E$ vagas, vender mais uma melhora o resultado esperado enquanto a chance de $E$ ou mais desses $n$ aparecerem for no máximo $v/(v+c)$.
:::

::: demonstracao
A nova inscrição só muda algo se a pessoa vier, o que tem chance $q$. Se menos de $E$ dos outros vierem, ela ocupa uma vaga que ficaria vazia: ganho $v$. Se $E$ ou mais vierem, há uma recusa a mais: custo $c$. Seja $P$ a chance do segundo caso. A mudança esperada é $q[(1-P)v-Pc]$, que não é negativa quando $P\le v/(v+c)$. Como $P$ cresce com $n$, passado esse ponto não compensa mais voltar a vender.
:::

```python rodar
from math import comb


def lota(vendidas, vagas, vem):
    return sum(
        comb(vendidas, k) * vem**k * (1 - vem) ** (vendidas - k) for k in range(vagas, vendidas + 1)
    )


def limite(vagas, vem, valor, custo):
    n = vagas
    while lota(n, vagas, vem) <= valor / (valor + custo):
        n += 1
    return n


print("custo de recusar / valor da vaga   vender (de 100)")
for custo in (1, 4, 20, 100):
    print(f"{custo:26}{limite(100, 0.9, 1, custo):24}")
```

Com 10% de ausências, vender 104 de 100 compensa mesmo que uma recusa custe cem vezes o valor da vaga. Isso muda a discussão técnica. Se a organização **já** aceita vender 104, o erro de 3 das cópias livres, com troca a cada 15 pedidos, cabe na margem, e a conversa entre nós deixa de ser necessária.

A conta tem um buraco, e ele é ético. O $c$ é estimado por quem recusa, e não por quem viajou para correr e ficou na calçada. As ausências também não são independentes: um dia de chuva muda todas juntas. E há lugares em que o número certo é zero: um leito, uma vacina, o último ônibus da noite. A diferença entre um erro e uma política é que a política foi **decidida, escrita e contada** a quem se inscreve.

## O ensaio que os casos pedem
Os casos acima têm algo em comum: a falha já estava lá, e ninguém a tinha visto. O roteiro abaixo cabe em um dia, com carga inventada, um mês antes da abertura. Cada linha vem de um caso.

| Provoque | Observe | De onde veio |
|---|---|---|
| Desligue um nó no pico | Tempo até voltar a vender; vagas perdidas | O ensaio da aula |
| Desligue os dois | Tempo até ler tudo do banco; o que a tela diz | O ensaio da aula |
| Corte a rede entre os nós, sem desligar nenhum | Os dois continuam vendendo? | Hazelcast e Redis |
| Religue tudo de uma vez | O pedido de cópia completa derruba quem está de pé? | Twilio |
| Suba a aplicação sem a memória | Ela inicia e avisa, ou trava? | GitHub |
| Pare a gravação no banco por dez minutos | O que acumula, e o que acontece no limite | Documentação do fornecedor |

Anote o tempo de cada um e quem precisou agir. Se a mesma pessoa aparece em todas as linhas, ela também é uma causa comum.

## Quem descobre a perda é a pessoa
A perda máxima de 29 inscrições foi assinada por Ilse. Caetano não assinou nada. Ele viu "confirmada".

No Brasil, essa tela tem peso. O Código de Defesa do Consumidor diz que informação suficientemente precisa sobre o serviço oferecido **obriga** o fornecedor e integra o contrato. Se ele recusa cumprir, o consumidor escolhe entre exigir o cumprimento, aceitar serviço equivalente ou desfazer o contrato com devolução do que pagou, corrigido, e perdas e danos [@cdc, arts. 30 e 35]. O código fala de oferta, apresentação e publicidade. Se a tela perdida entra aí em um caso concreto é pergunta para uma advogada, e não para a equipe de tecnologia.

O desenho pode facilitar a vida de quem perde. Quatro cuidados cabem na primeira versão:

- a tela e o e-mail de confirmação trazem um **código que a organização consegue conferir** sem o banco, assinado pelo sistema;
- o texto diz a verdade: "recebida" antes da cópia, "confirmada" depois;
- a organização reserva vagas para o pior caso e diz quantas;
- quem perdeu a inscrição **não** precisa provar que é honesto para ser atendido.

O último é uma escolha de poder. Um sistema que perde o registro e pede prova à pessoa transfere a ela o custo de uma decisão que ela não tomou. Quem tem mais tempo, mais estudo e um celular que guarda telas se defende melhor. Quem se inscreveu pelo telefone emprestado, não.

## A perda foi aprovada em reais por quem não a recebe
"Perda máxima: 59 pagamentos, ou R\$ 236." A frase estava no registro de decisão do estacionamento rotativo de uma cidade, assinada pela tecnologia e pelas finanças. É tudo o que esta aula pede: um número, um dono e uma data. E deu errado. A cidade, as pessoas e os números desta cena são fictícios.

O motorista paga R\$ 4 pelo aplicativo, a memória responde "pago", e o banco recebe em lotes de 60. Em uma terça, o nó caiu com 47 pagamentos pendentes. Prejuízo da casa: R\$ 188. Nas duas horas seguintes, a fiscalização passou pelas ruas, consultou o banco e emitiu 40 autos de R\$ 200. Nove eram de gente que tinha pago.

Rosália, entregadora, foi uma das nove. Mostrou a tela com "pago". O formulário de recurso pedia o comprovante **do sistema**, o mesmo que tinha perdido o registro.

### O mesmo lote, com o preço de cada mesa
Nilce atende os recursos. Ela não estava na reunião do lote e soube da queda pela fila. A conta que levou a Josué, da tecnologia, usa a fórmula do lote de menor custo, com 2,4 milhões de pagamentos por ano, R\$ 0,002 por gravação e três quedas.

Para as finanças, um pagamento perdido custa R\$ 4. Para a cidade inteira, um em cada cinco vira auto, com R\$ 200 para o motorista e R\$ 45 de trabalho no recurso: $4 + 0{,}2 \times 245 = 53$ reais.

| Lote | Custo por ano, se cada perda vale R\$ 4 | Se vale R\$ 53 |
|---|---|---|
| 60 (em uso) | R\$ 434 | R\$ 4.771 |
| 28 | **R\$ 333** | R\$ 2.318 |
| 8 | R\$ 642 | **R\$ 1.157** |

Trocar 60 por 8 custa R\$ 520 a mais em gravações, por ano. O valor é pequeno, e por isso a cena incomoda: ninguém escolheu machucar Rosália para poupar R\$ 520. A pergunta "quanto vale uma perdida?" foi feita a quem respondia pela receita.

Nenhum dos três foi descuidado. Josué escreveu a perda em número, coisa que pouca gente faz. Plínio, das finanças, aprovou o que era dele aprovar. E Nilce não reclamou antes porque os recursos chegavam misturados com os de quem não pagou mesmo.

### Quem fica com a dúvida
O lote menor encolhe o problema e não o apaga: até sete pagamentos ainda somem em cada queda. Falta decidir em quem se acredita.

**Cancelar todos os autos da janela da queda** protege as nove pessoas e perdoa as outras 31. São R\$ 6.200 por queda, em uma cidade em que há quem pague todo dia. **Exigir prova de cada um** preserva a receita e escolhe pela paciência: recorre quem tem tempo. Plínio defende a segunda, Nilce, a primeira, e os dois têm um argumento de justiça.

Josué lembra que existe um registro que não depende da memória, o da operadora do cartão. Conferido no dia seguinte, ele acha sete das nove. As duas restantes tinham usado saldo guardado no próprio aplicativo. A regra que saiu: a cada queda, a equipe confere com a operadora **antes** de o auto ser enviado; no que sobrar, vale a palavra de quem declara que pagou. O preço é uma manhã de Josué por queda, três dias a mais para todo auto daquela janela e algumas declarações falsas, que ninguém vai descobrir. Plínio aceitou com um limite: se passarem de dez em um mês, a regra volta à mesa.

::: exercicio Quem faltou na assinatura
Um hospital adota memória com gravação posterior para os pedidos de refeição da internação. O registro diz: "perda máxima de 19 pedidos, R\$ 380". Escreva a mensagem que pede uma terceira assinatura, em até seis frases.
:::
::: solucao
Uma versão: "Antes de publicar, falta uma linha no registro. Os R\$ 380 são o custo da comida. Se o pedido perdido for de uma dieta restrita, o custo é outro, e não sei qual. Peço que a nutrição responda duas coisas: o que acontece no quarto quando um pedido some, e em quanto tempo alguém percebe. Se a resposta mudar o valor por pedido, eu refaço a conta do lote. Até lá, sugiro gravar as dietas restritas antes de responder, o que atrasa essas telas em cerca de um décimo de segundo."

**Correção, de 0 a 5.** Diz de quem é o custo que está no papel (1). Nomeia quem sofre a perda e não assinou (1). Faz uma pergunta cuja resposta pode mudar o lote (2). Propõe uma proteção provisória, com o preço (1). Perde ponto quem trata o valor em reais como má-fé.
:::

### O que a pesquisa deixa dizer
É tentador concluir que as pessoas arriscam mais quando o risco é dos outros. A metanálise de Eleanor Batteux, Eamonn Ferguson e Richard Tunney, com 49 estudos, não achou diferença no conjunto. Quando as opções eram perdas, os participantes foram até **mais** cautelosos pelo outro [@batteux2019].

O resultado tira o vilão da história e aponta outro lugar. Naqueles estudos, quem decide sabe que há outra pessoa na ponta. No registro do estacionamento, ela não aparecia: havia "59 pagamentos". Que a ausência no papel explique o erro é inferência desta aula, e não achado do estudo.

**Um degrau acima.** Uma principal acrescenta uma coluna ao registro: "quanto custa para quem perde, e quem dessa área assinou". Uma diretora encontra a própria letra no problema. Foi ela que pediu decisões com uma assinatura da técnica e outra das finanças, para andar depressa. Andou. O custo que não era de nenhuma das duas foi parar na fila de Nilce, sem número e sem dono.

## Quando não usar
Reunindo as contas e os casos, estas perguntas vêm antes da ferramenta. O quadro é da aula.

| Pergunta | Se a resposta for | Então |
|---|---|---|
| O banco atual foi medido com índice certo e gravação em grupo? | Não | Meça primeiro |
| O pico cabe em uma máquina com registro em sequência? | Sim | Uma máquina e uma reserva |
| A pessoa aceita esperar em uma fila visível? | Sim | Fila na entrada |
| As decisões cabem dentro de uma chave? | Não | Outro estilo |
| Alguém assina a perda máxima? | Não | Grave antes de responder |
| A equipe já ensaiou subir tudo do zero? | Não | Ensaie antes do dia |

O estilo fica de pé quando o pico é curto, os dados quentes são poucos, as decisões cabem em fatias e a perda tem dono. São quatro condições ao mesmo tempo.

# agora
## Exercícios com solução

::: exercicio Aquecimento: qual gatilho dispara
Uma grade grava no banco a cada 100 operações ou a cada 2 segundos, o que vier antes. Quantas operações podem estar em risco, no pior caso, com chegadas de 5, 50 e 500 por segundo? Suponha que o banco acompanhe.
:::

::: solucao
Em 2 segundos chegam 10, 100 e 1.000.

Com 5 por segundo, o relógio dispara primeiro, e há até **10** em risco. Com 50, os dois disparam juntos, e o máximo é **99 ou 100**, conforme qual conta a última. Com 500, a contagem dispara a cada 0,2 segundo, e o máximo é **99**.

O risco em operações quase não passa de 100. O risco em **tempo** varia muito: até 2 segundos de vendas na hora calma, 0,2 no pico. Se o negócio fala em "minutos de venda perdidos", o pico é o melhor momento para cair; se fala em pessoas, é o pior.
:::

::: exercicio O preço escondido em uma escolha
Uma equipe escolheu lote de 200. São 10 milhões de registros por ano, 0,002 real por gravação e três quedas por ano que apagam a memória. Que valor essa escolha atribui a cada registro perdido? O que você faria com o resultado?
:::

::: solucao
O lote ótimo satisfaz $b^2=2aN/(fp)$, de onde $p=2aN/(fb^2)$. São $2\times0{,}002\times10^7=40.000$, divididos por $3\times40.000=120.000$: **0,33 real**.

Quem escolheu 200 agiu como se resolver um registro perdido custasse 33 centavos. Para uma leitura de sensor, pode ser até caro demais. Para um pedido de compra, é absurdo: uma ligação de cinco minutos já custa mais. Leve o número à área que atende as pessoas e pergunte quanto custa de verdade. Com 20 reais, o ótimo seria $\sqrt{40.000/60}\approx26$.
:::

::: exercicio Que regra precisa de dono
Uma biblioteca comunitária guarda na memória de três nós: (a) o total de visitas do dia; (b) no máximo três livros por pessoa; (c) cada exemplar está com uma pessoa só; (d) a lista de títulos desejados; (e) o saldo de multas, que só aceita pagamentos. Quais podem ser decididas em qualquer nó? Escolha a chave das outras.
:::

::: solucao
**(a)** Qualquer nó. Cada um conta as suas, e a soma é válida.

**(b)** Precisa de dono. Dois nós que veem dois livros emprestados aceitam mais um cada, e a junção dá quatro. A chave é a **pessoa**.

**(c)** Precisa de dono. É a última vaga outra vez. A chave é o **exemplar**.

**(d)** Qualquer nó, se a lista só cresce. Se é possível tirar um título, dois nós podem discordar sobre o que saiu, e a regra de junção precisa ser escolhida. A aula [aula:crdt] mostra como.

**(e)** Depende da regra. Somar pagamentos em qualquer ordem é seguro. Se houver "o saldo não pode ficar negativo", dois pagamentos do total, em nós diferentes, quebram a regra.

O conflito está entre (b) e (c): um empréstimo toca a pessoa **e** o exemplar, que têm donos diferentes. Uma saída é a cota: cada pessoa recebe três fichas, guardadas no nó dela. Pedir um livro consome a ficha primeiro e reserva o exemplar depois. Se o exemplar já saiu, a ficha volta. Pode haver recusa temporária, e nunca quatro livros.
:::

::: exercicio Demonstração: devolver sem inventar
Na política de cotas, acrescente o cancelamento: quem desiste devolve a vaga ao nó em que cancelou, que pode não ser o que vendeu. Prove que o total de inscrições ativas nunca passa de $E$. Que hipótese é indispensável?
:::

::: solucao
Seja $S$ a soma das cotas, das vagas em trânsito e das inscrições **ativas**. Um cancelamento tira 1 das ativas e soma 1 à cota do nó: $S$ não muda. Os outros passos já foram verificados. Então $S\le E$, e as ativas, que são uma parcela não negativa, não passam de $E$.

A hipótese indispensável é que cada inscrição seja cancelada **uma única vez**. Se a pessoa aperta o botão duas vezes e dois nós aceitam, as ativas caem 1 e as cotas sobem 2: $S$ cresce, e a prova desmorona. O cancelamento precisa, portanto, de um dono, que é a inscrição. A venda dispensou conversa, e a devolução a trouxe de volta.
:::

::: exercicio Quando o nó volta
Três nós dividem 9.000 pedidos por minuto. Cada um aguenta 4.000. Um cai. O que acontece? E se fossem quatro nós iguais? O nó caído volta em dois minutos, e precisa receber de volta um terço dos dados dos outros dois. Que cuidado isso exige?
:::

::: solucao
Com três, cada um fazia 3.000, 75% da capacidade. Sem um, os dois que restam recebem 4.500 cada, acima de 4.000. Sobram 1.000 pedidos por minuto sem atendimento, e a fila cresce. Os dados estão a salvo, e o serviço, não.

Com quatro, cada um fazia 2.250. Sem um, são 3.000 cada: 75%. Funciona.

Na volta, os dois sobreviventes já estão acima do limite, e mandar dados consome processador deles. É o caso Twilio em miniatura. O cuidado é **não devolver no pico**: o nó volta vazio, fica de fora, e a redistribuição acontece quando a carga baixar. Se for preciso devolver logo, limite o ritmo de envio, como fez o estudo com os dados da B2W.
:::

::: exercicio Nível de qualificação: a vacina e a fila
Um município fictício vai abrir o agendamento de uma vacina: 60.000 doses em 40 postos. Espera-se que 50.000 pessoas tentem nos primeiros dez minutos, com 60% dos pedidos em cinco postos. O banco atual grava uma transação em 20 milissegundos fixos mais 2 por linha. A lei exige que nenhum agendamento confirmado se perca. A prefeitura tem duas pessoas de tecnologia. Um fornecedor oferece uma grade em memória com três nós, gravação posterior a cada 5 segundos, e diz que "o dado fica seguro em três cópias".

Recomende. Mostre as contas, responda ao fornecedor e diga o que faria você mudar de ideia. Números inventados.
:::

::: solucao
**Ritmo.** São 50.000 em 600 segundos, 83 por segundo em média. O começo é mais forte: suponha três vezes, **250 por segundo**, e escreva que é suposição.

**O banco como está.** Uma transação por pedido leva 22 milissegundos: 45 por segundo. Não atende nem a média.

**O banco com gravação em grupo.** Com $\lambda=0{,}25$ por milissegundo, $\lambda r=0{,}5$, e o grupo de equilíbrio é $0{,}25\times20/(1-0{,}5)=10$. Cada grupo leva 40 milissegundos, e uma pessoa espera, em geral, menos de 100. O limite absoluto é $\lambda r=1$, ou 500 por segundo: o dobro do pico suposto. **Atende, e nada confirmado se perde.**

**Resposta ao fornecedor.** Três cópias na memória protegem da queda de uma máquina. Não protegem da falta de energia, de uma atualização com defeito aplicada às três, nem de um reinício errado. Até 5 segundos de agendamentos, 1.250 pessoas no pico, existiriam só ali. A exigência é "nenhum", e não "poucos". Pergunte: as três estão em prédios diferentes? Quem pode reiniciar as três? O que acontece se a gravação no banco parar?

**A chave.** A dose pertence a um posto e a um horário. Cinco postos recebem 60% dos pedidos, mas a decisão é por **horário**, e há muitos em cada posto. A disputa se espalha. Uma restrição de unicidade no banco resolve os últimos horários.

**Recomendação.** Banco atual com gravação em grupo; leitura dos horários livres em cache, com validade de poucos segundos e aviso de que o horário pode ter acabado; fila visível na entrada, para o caso de o pico passar do suposto. Duas pessoas conseguem operar isso.

**O que mudaria a escolha.** Um teste de carga em que o tempo por linha fosse de 6 milissegundos, e não 2: $\lambda r$ passaria de 1. Ou a exigência de seguir agendando com o banco fora do ar.

**Quem fica de fora.** Dez minutos em que tudo se esgota premiam quem tem internet rápida e está livre naquela hora. Reservar doses para telefone e balcão é uma decisão de saúde pública. Nenhuma arquitetura a substitui, e a equipe técnica é quem primeiro vê que ela falta.

**Como corrigir.** Contas dos dois modos de gravação: 3 pontos. Identificar que a exigência exclui responder antes de gravar: 3. Perguntas ao fornecedor sobre causa comum: 2. Condição que inverteria a escolha: 1. Quem fica de fora: 1. Uma solução com grade em memória também recebe nota máxima se gravar em disco de forma durável antes de responder e mostrar quem opera.
:::

## Um registro de decisão preenchido
O caso da corrida, com o que esta aula acrescentou. Copie a forma e troque o conteúdo.

- **Decisão.** Dois nós na memória, com cópia antes da resposta; banco a cada 30 inscrições ou 2 segundos.
- **O que foi comparado.** Uma gravação por inscrição, fila na entrada, gravação em grupo antes da resposta. A última venceu na conta e foi recusada só porque a organização exige continuar vendendo com o banco fora do ar por até dez minutos.
- **Perda máxima.** 29 inscrições com o banco em dia. Com o banco parado por dez minutos, tudo o que entrou nesse tempo. Aprovada por Ilse, em número, com data.
- **O que os dois nós têm em comum.** Nada na energia e no armário. A mesma versão do sistema e a mesma pessoa de plantão. A segunda foi aceita; a primeira muda: um nó atualiza um dia depois do outro.
- **Dono da vaga.** A prova. A de 10 km é dividida em quatro cotas.
- **Sem saldo conhecido.** O sistema não vende e não diz "esgotado". Diz "estamos verificando".
- **Ensaio.** Seis falhas provocadas, um mês antes. Tempos anotados.
- **Quando rever.** Se o banco novo gravar 12.000 linhas por minuto, ou se a exigência de vender com o banco parado cair.

## Um roteiro de pesquisa pequeno
**Pergunta.** Em sistemas que respondem antes de gravar no banco, a perda máxima que a equipe declara bate com a que se mede em uma queda provocada no pico?

**Método.** Convide de dez a quinze equipes. Cada uma escreve, antes, a perda máxima e o tempo de volta que espera. Depois, em ambiente de teste, uma carga conhecida e numerada é aplicada, e os nós são desligados em três momentos sorteados. Conte os números que faltam.

**Dado.** A diferença entre o declarado e o medido, em registros e em segundos, e a explicação que a equipe dá depois.

**Ameaças à validade.** Quem aceita participar tende a confiar no próprio sistema. A carga de teste não imita a real. E a equipe pode ajustar tudo na véspera; por isso, registre a configuração antes do convite.

**O que mudaria a prática.** Se o medido passar do declarado em boa parte dos casos, o número de perda máxima deveria vir sempre com a data do último ensaio, ou não ser aceito.

# lembrar
## O que está em debate
**Registro em disco ou cópia em outra máquina?** Stonebraker e colegas defenderam em 2007 que, com cópias, o registro permanente em disco deixa de ser necessário e só atrapalha [@stonebraker2007, p. 1152-1153]. Wenting Zheng e colegas responderam na prática em 2014: mesmo bancos copiados precisam gravar em disco para sobreviver a falhas **correlacionadas**. O sistema deles registrou tudo e entregou 8,76 milhões de transações por segundo, contra 10,83 sem registro nenhum [@zheng2014, p. 465 e 472]. São 19% a menos, e não 82 vezes. O segundo resultado usa discos rápidos em paralelo, que o primeiro não tinha. Com o equipamento atual, a posição desta aula é que abrir mão do disco exige uma justificativa medida.

**Registrar o que se pediu ou o que resultou?** Nirmesh Malviya e colegas mostraram que registrar só o comando rende 1,5 vez mais transações do que registrar as alterações em detalhe, e que a volta depois da queda é mais lenta, porque é preciso executar tudo outra vez [@malviya2014]. Eles argumentam que, com cópias que cobrem a ausência, a velocidade da volta importa menos. O grupo do Ceará discorda do peso dado a isso: cópias também falham e custam caro [@araujo2022, p. 21]. As duas posições dependem de quanto se confia na independência das cópias.

**Distribuir ou aproveitar uma máquina?** O caso LMAX e as grades respondem ao mesmo pico com desenhos opostos. Não encontramos, nas buscas desta aula, uma comparação independente dos dois no mesmo problema, com o custo de operação junto.

## Problemas em aberto
**Dividir bem as cotas.** Bailis e colegas apontam a adaptação do método de reserva de O'Neil como direção promissora de trabalho [@bailis2014, p. 12 da versão estendida]. Quanto dar a cada nó, e quando pedir de volta, depende de prever a procura de cada um. *Como investigar:* use registros reais de vendas de ingressos, compare divisão igual, proporcional e com previsão, e conte viagens e vagas presas. *Ameaça:* registros de vendas não mostram quem desistiu na fila.

**Escolher o prazo do silêncio.** O detector tem de separar a máquina lenta da máquina morta, e o custo de cada erro muda ao longo do dia. No pico, um minuto parado custa milhares de pessoas; de madrugada, quase nada. *Como investigar:* grave os sinais de um grupo real por um mês, repita-os em simulação com vários prazos e some o custo das trocas desnecessárias e das demoras. *Ameaça:* um mês calmo não contém a pausa longa que interessa.

**Crescer quando o pico não avisa.** O estudo com a B2W deixou o estoque de fora porque a carga dele é irregular, e sugere que outros modelos poderiam servir [@taft2018, p. 213]. *Como investigar:* compare manter folga fixa, prever e dividir só a chave quente, com a mesma carga irregular. *Ameaça:* uma carga gerada por programa reproduz a irregularidade que você imaginou.

**Achar a causa comum antes da queda.** Os casos de 2013 e 2016 tinham cópias bem separadas pelo critério conhecido e juntas por um que ninguém listou. *Como investigar:* reúna relatos públicos de quedas com perda de todas as cópias e classifique o que elas tinham em comum. *Ameaça:* só se publica o que ficou visível, e a causa contada é a que a empresa quis contar.

## O que mudaria a conclusão desta aula
A aula trata o space-based como resposta a uma situação estreita: pico curto, dados quentes pequenos, decisões que cabem em uma chave e uma perda que alguém assina. E sugere comparar antes com a gravação em grupo e com uma máquina só.

Três achados pesariam contra. Medidas de produção mostrando que equipes comuns operam essas grades com menos incidentes do que operam um banco bem ajustado. Um meio de guardar dados tão rápido quanto a memória e tão durável quanto o disco, que apagaria a janela de perda e o dilema. Ou uma forma barata de garantir independência entre cópias, que tornasse os 37% uma lembrança.

Até lá, a pergunta da entrevista continua sendo do negócio, e tem duas partes. **Quanto vocês aceitam perder?** E: **quem conta para a pessoa?**
