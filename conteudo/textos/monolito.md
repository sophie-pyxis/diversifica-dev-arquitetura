# ideia
## Monólito diz como o sistema é entregue, e nada diz sobre o que há dentro
A primeira passada deu a definição curta: um sistema entregue como uma peça só. Ela já resolve metade das discussões, porque a palavra costuma ser usada para outras três coisas ao mesmo tempo.

::: definicao Monólito, nesta aula
Um sistema é um **monólito** quando todas as suas partes são construídas, testadas e postas no ar como **uma unidade**: não existe jeito de publicar uma parte sem publicar as outras.
:::

Quatro perguntas parecidas ficam de fora da definição. Cada uma tem resposta própria.

| Pergunta | O que ela separa | Pode variar dentro de um monólito? |
|---|---|---|
| Quantas unidades vão ao ar? | Monólito ou serviços | Não: é a definição |
| Quantas cópias da unidade rodam? | Uma máquina ou cinquenta | Sim |
| Como o código é dividido por dentro? | Módulos claros ou tudo misturado | Sim, e é assunto de [aula:modular] |
| Quantos bancos existem? | Um dado comum ou vários | Sim, embora um só seja o usual |
| Em quantos repositórios o código mora? | Uma pasta ou várias | Sim |

A segunda linha é a que mais confunde. "Monólito não escala" quase sempre quer dizer "uma máquina só não aguenta". São frases diferentes. A primeira passada mostrou duas cópias da mesma padaria atendendo juntas, e adiante há um caso real com nove.

A última linha também engana. Uma empresa pode guardar centenas de serviços em um repositório só, e outra pode espalhar um monólito por dez repositórios que só funcionam juntos. O que decide é a publicação.

## O insulto nasceu de outra palavra
Em 1997, Brian Foote e Joseph Yoder apresentaram em um congresso um texto com um título que pegou: a grande bola de lama. Era o nome para sistemas sem estrutura visível, crescidos aos remendos, em que qualquer parte sabe de qualquer outra e quase toda informação importante virou global ou duplicada [@foote1997]. Os autores diziam uma coisa incômoda: essa era a arquitetura mais usada de todas, e ninguém escrevia sobre ela.

Vale reparar em duas coisas que se perderam quando o apelido viajou.

A primeira: **lama não é sinônimo de peça única**. A definição deles fala de informação que circula sem controle. Isso acontece dentro de um programa e acontece entre vinte serviços que leem a mesma tabela. Vinte peças enlameadas são piores, porque a lama agora atravessa a rede.

A segunda: **os autores não estavam zombando**. Eles perguntam o que as pessoas que constroem assim estão fazendo **certo**. E respondem que, no começo de um sistema, quando ninguém conhece o assunto, uma estrutura solta pode ser uma vantagem: dá para mexer nas relações entre as partes sem derrubar um plano grandioso. Um sistema pode começar assim, escrevem eles, pelo menos até a equipe entender melhor o que está fazendo [@foote1997]. A lama vira problema quando a compreensão chega e a estrutura não acompanha.

Junte as duas e a frase "isso é um monólito" deixa de ser um diagnóstico. Ela informa o número de entregas. Para saber se há lama, é preciso abrir o código.

## Três presentes que uma peça só dá de graça
A primeira passada mostrou um deles, a transação. Há mais dois, e quem separa um sistema devolve os três de uma vez.

**Uma verdade comum.** Pedido e estoque são gravados juntos ou não são gravados. Ninguém precisa combinar nada, porque o banco combina. A próxima parte mostra que, para algumas regras, isso não é conforto: é a única forma de cumpri-las sem fazer alguém esperar.

**Uma mudança inteira.** Se o módulo de pedidos precisa que o de estoque responda também a validade do pão, quem programa muda os dois lados no mesmo dia, e as duas mudanças entram no ar no mesmo segundo. Dentro do programa, não existe um momento em que metade fala a língua nova. Entre duas unidades, esse momento sempre existe. É preciso publicar um lado que entenda as duas línguas, depois o outro, depois limpar. A técnica tem aula própria, [aula:expandir], e cobra três entregas onde havia uma.

**Uma história única.** Quando algo dá errado, há um programa, um registro e uma ordem dos fatos. Noor abre um arquivo e lê o que aconteceu com o pedido de Aiyra, linha após linha. Em duas unidades há dois relógios e dois registros, e alguém precisa costurá-los.

Nenhum dos três aparece em uma fatura. Por isso são esquecidos na hora de comparar. Quando um folheto lista o que você **ganha** ao separar, faça a lista do que **para de receber**.

## O que as pessoas confundem com tamanho
Em conversas de equipe, "o monólito ficou grande demais" é a frase que abre a discussão. Vale perguntar: grande em quê? Há cinco grandezas, e cada uma tem um remédio diferente.

- **Linhas de código.** Muitas linhas pedem busca boa, testes e módulos. Dividir em serviços não diminui as linhas; costuma acrescentar as da conversa entre eles.
- **Pessoas mexendo.** Muitas pessoas pedem uma esteira rápida e donos claros. A próxima parte faz essa conta.
- **Movimento.** Muitos acessos pedem cópias. Uma peça copiada dez vezes continua sendo uma entrega.
- **Dado.** Muito dado pede índice, arquivo morto e, às vezes, outro banco. O programa pode ficar inteiro.
- **Assuntos.** Muitos assuntos pedem fronteiras. É a única das cinco em que a divisão ataca a causa, e a fronteira pode ser interna.

Só a segunda e a quinta conversam com a decisão de separar. As outras três aparecem na mesma frase e levam a equipe a comprar um remédio para a doença errada.

Há uma sexta grandeza que quase ninguém nomeia: **o tempo que se leva para entender**. Um sistema de cem mil linhas com nomes claros pode ser menor, para quem chega, do que um de vinte mil sem eles. Ela é a que mais pesa para as pessoas e a que menos aparece em painel.

## O que decide se uma peça é a melhor escolha
Esta aula defende um critério com três perguntas. Ele é da aula, montado com as provas e os casos que vêm a seguir.

1. **Há uma regra que precisa valer para duas partes ao mesmo tempo?** Se há, elas querem morar juntas.
2. **As pessoas conseguem publicar sem esperar umas pelas outras?** Se conseguem, a peça única não está cobrando nada delas.
3. **O que derruba o sistema cairia junto de qualquer jeito?** Se sim, separar não protege.

Três respostas "sim" descrevem um sistema em que a peça só é a melhor escolha, e não a escolha de quem ficou para trás. Uma resposta "não" indica onde olhar primeiro. Quanto custa separar, em rede, gente e plantão, é o assunto de [aula:micro]. Como manter a casa arrumada por dentro é o de [aula:modular]. Aqui a pergunta é a que vem antes das duas: há motivo para sair?

# imagine
## A padaria esconde a parede que ninguém vê
O cômodo único acerta no principal: quem percebe a falta fala com quem resolve, e a conta fecha na hora. A comparação deixa escapar três coisas.

**O segundo forno.** Quando a fila cresce, a padaria não precisa abrir outro prédio. Pode pôr mais um forno e mais uma pessoa no mesmo cômodo. É o que uma segunda cópia do sistema faz. A imagem de "um cômodo" sugere um limite que ainda está longe.

**A farinha no ar.** Em uma cozinha sem divisória, um saco de farinha que estoura para todo mundo. Em um programa único é igual: um módulo que consome toda a memória leva os outros junto. A imagem do cômodo é simpática e não mostra esse risco. Ele aparece em "Quebre de propósito".

**O corredor.** Abrir três prédios parece uma decisão sobre paredes. É uma decisão sobre corredores: quem leva o pão de um para o outro, o que acontece quando chove, quem confere se o que saiu chegou. Ao desenhar a separação, as pessoas desenham os prédios e esquecem o corredor.

## Uma casa de três cômodos
Outra imagem ajuda a separar duas ideias. Uma casa tem uma porta da rua e vários cômodos. A porta é a entrega: tudo entra e sai por ali. As paredes internas são os módulos. Dá para ter uma casa com um cômodo só, uma casa bem dividida e três casas no mesmo terreno. Quem reclama que "não acha nada nesta casa" precisa de paredes, e não de outra casa.

# preveja
## Quatro palpites que os dados desmentem em parte
Escreva suas respostas antes de seguir. Os quatro palpites são comuns, e nenhum é absurdo.

**1. A partir de quantas pessoas uma peça só deixa de funcionar?** Muita gente responde dez, ou vinte. Em 2013, o site do Facebook era construído por cerca de mil pessoas em um único programa, com mais de 10 milhões de linhas, publicado todo dia útil [@feitelson2013, p. 3, 6 e 9]. O número não prova que o seu caso aguenta mil. Prova que o limite não é um número de pessoas. É o que elas têm em volta: testes, ferramentas, a possibilidade de voltar atrás. O caso está contado em "Quebre de propósito", com o preço que cobrou.

**2. Um sistema que se espalha por mais máquinas é mais rápido?** Frank McSherry, Michael Isard e Derek Murray fizeram uma pergunta que ninguém queria ouvir. Quantas máquinas um sistema distribuído precisa para vencer **um** programa bem feito, com uma única linha de execução, em um computador portátil? Para uma análise de rede social com 1,5 bilhão de ligações, os sistemas publicados usavam 128 núcleos e levavam de 249 a 857 segundos. O programa simples levou 300 [@mcsherry2015, p. 2]. O único que venceu perdeu de novo quando os autores reordenaram os dados: 110 segundos, ainda em uma linha de execução [@mcsherry2015, p. 3]. Eles deram um nome à medida: quantos núcleos são precisos até **empatar** com o programa simples. Para vários sistemas publicados, a resposta era que nenhuma configuração empatava. Os próprios autores avisam que as comparações não são perfeitas nem sempre justas.

**3. Uma peça só cai mais?** Depende do que a derruba. A conta está na próxima parte, e o resultado costuma surpreender os dois lados da mesa.

**4. A fila da entrega cresce aos poucos?** Não. Ela quase não aparece, e de repente toma o dia. A próxima parte mostra a curva.

## Por que o palpite puxa para separar
Há um motivo para errarmos sempre para o mesmo lado. O custo de ficar junto tem cara e nome: a entrega de terça que atrasou por causa da outra equipe. O custo de separar é uma soma de coisas que ainda não aconteceram. Nós comparamos uma irritação de hoje com uma abstração de amanhã.

O remédio é dar o mesmo tratamento às duas. Se você anota "a esteira nos fez perder quatro horas esta semana", anote também "a transação nos poupou de escrever o caminho de volta do pedido". O segundo registro parece bobo. É ele que fica faltando no dia da reunião.

## E por que às vezes puxa para ficar
O erro oposto existe, e esta aula corre o risco de alimentá-lo. Quem construiu o sistema conhece cada canto dele e não sente mais o peso. A pessoa que chegou há três meses sente. Se só os mais antigos acham que "está ótimo assim", o palpite deles mede costume. Pergunte à pessoa mais nova quanto tempo levou até a primeira mudança dela ir ao ar, e o que a segurou.

# rodar
Quatro contas pequenas, uma para cada dúvida que aparece na mesa da padaria. Os programas são curtos, e os números de entrada são inventados. Troque pelos seus.

## Passo 1: cinco pães, dois lugares para vender
A regra da casa é uma só: o estoque nunca fica abaixo de zero. O programa experimenta três jeitos de cumpri-la. No primeiro, site e balcão usam o mesmo estoque. No segundo, cada um tem a sua cópia e só conversam no fim do dia. No terceiro, os pães são repartidos de manhã: 3 para o site e 2 para o balcão.

```python rodar
from itertools import permutations


def uma_casa(estoque, pedidos):
    aceitos = 0
    for n in pedidos:
        if estoque >= n:
            estoque, aceitos = estoque - n, aceitos + 1
    return estoque, aceitos


def duas_copias(estoque, site, balcao):
    saldo = estoque
    aceitos = 0
    for lado in (site, balcao):
        sobra, ok = uma_casa(estoque, lado)
        saldo -= estoque - sobra
        aceitos += ok
    return saldo, aceitos


def cotas(cota_site, cota_balcao, site, balcao):
    s, a = uma_casa(cota_site, site)
    b, c = uma_casa(cota_balcao, balcao)
    return s + b, a + c


print("uma casa, nas duas ordens:")
for ordem in permutations((3, 4)):
    print(" ", ordem, "sobra, aceitos =", uma_casa(5, ordem))
print("duas cópias sem conversa:", duas_copias(5, [3], [4]))
print("cotas de 3 e 2, pedidos 3 e 4:", cotas(3, 2, [3], [4]))
print("cotas de 3 e 2, pedidos 1 e 4:", cotas(3, 2, [1], [4]))
print("uma casa, pedidos 1 e 4:", uma_casa(5, [1, 4]))
```

Com uma casa só, a ordem dos pedidos muda **quem** leva o pão e não muda a regra: em nenhuma ordem o estoque fica negativo. Com duas cópias sem conversa, os dois pedidos são aceitos e o saldo fica em menos dois. Repare que nenhuma cópia errou. Cada uma conferiu a regra, e a regra valia.

```svg alt="Um estoque de 5 pães é copiado para o site e para o balcão. O site vende 3, o balcão vende 4, e ao juntar o saldo fica em menos 2" legenda="De cima para baixo. Cada cópia cumpre a regra sozinha: 2 e 1 são maiores que zero. A regra só quebra quando as duas histórias se encontram."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><rect x="125" y="12" width="150" height="44" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="40" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">abre com 5</text><rect x="10" y="96" width="180" height="76" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="100" y="122" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">cópia do site</text><text x="100" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">vende 3, sobram 2</text><rect x="210" y="96" width="180" height="76" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="300" y="122" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">cópia do balcão</text><text x="300" y="152" font-size="15" text-anchor="middle" fill="#e6edf3">vende 4, sobra 1</text><rect x="105" y="212" width="190" height="68" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">ao juntar</text><text x="200" y="264" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">5 − 3 − 4 = −2</text><path d="M165 56L108 88" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M235 56L292 88" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M100 172L148 204" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M300 172L252 204" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle cx="103" cy="94" r="5" fill="#a9b7c6"/><circle cx="297" cy="94" r="5" fill="#a9b7c6"/><circle cx="153" cy="210" r="5" fill="#a9b7c6"/><circle cx="247" cy="210" r="5" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M165 56L103 94L100 172L153 210"/></circle></svg>
```

As cotas salvam a regra, e a última dupla de linhas mostra o preço. Chegam pedidos de 1 e de 4, que cabem nos 5 pães. A casa única atende os dois. Com cotas, o balcão recusa os 4, porque só tem 2, enquanto o site fica com pão sobrando. **A regra foi mantida, e uma venda possível foi perdida.** Não há jeito de escapar das duas perdas ao mesmo tempo, e a parte "Linha a linha" prova isso.

## Passo 2: a fila que não avisa
A primeira passada multiplicou equipes por entregas e comparou com os 480 minutos do dia. Aquela conta diz quando **não cabe**. Ela não diz o que acontece antes disso. Para saber, é preciso supor que as mudanças ficam prontas em horas quaisquer, e não em fila indiana. A espera média sai de uma fórmula clássica de filas, explicada na próxima parte.

```python rodar
def espera(equipes, esteira, dia=480, por_equipe=2):
    ocupada = equipes * por_equipe * esteira / dia
    if ocupada >= 1:
        return ocupada, None
    return ocupada, ocupada * esteira / (2 * (1 - ocupada))


def linha(esteira):
    print(f"esteira de {esteira} minutos")
    for equipes in (2, 4, 5, 6, 8):
        cheia, w = espera(equipes, esteira)
        texto = "sem fim" if w is None else f"{w:.0f} min"
        print(f"  {equipes} equipes {cheia:5.0%}  {texto}")


linha(40)
linha(20)
```

Com 4 equipes, a primeira passada dizia "cabe". Cabe mesmo, e cada mudança espera em média 40 minutos antes de começar. Com 5, a esteira ainda tem 17% de folga, e a espera vai a uma hora e quarenta.

```svg alt="Curva da espera conforme a ocupação da esteira. Com 2 equipes a espera é de 10 minutos, com 4 é de 40 e com 5 é de 100. Perto de 100% ela sobe sem limite" legenda="A curva quase não se mexe no começo e dispara no fim. A quinta equipe acrescenta mais espera do que as quatro primeiras juntas. A faixa vermelha é o dia que não cabe."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><rect x="370" y="30" width="28" height="180" fill="#3f2529"/><path d="M60 26V210H398" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M60.0 210.0L63.9 209.7L67.8 209.3L71.6 208.9L75.5 208.6L79.4 208.2L83.2 207.8L87.1 207.4L91.0 207.0L94.9 206.6L98.8 206.1L102.6 205.7L106.5 205.2L110.4 204.8L114.2 204.3L118.1 203.8L122.0 203.2L125.9 202.7L129.8 202.2L133.6 201.6L137.5 201.0L141.4 200.4L145.3 199.8L149.1 199.1L153.0 198.4L156.9 197.7L160.8 197.0L164.6 196.2L168.5 195.5L172.4 194.6L176.3 193.8L180.1 192.9L184.0 192.0L187.9 191.0L191.8 190.0L195.6 189.0L199.5 187.9L203.4 186.8L207.3 185.6L211.1 184.3L215.0 183.0L218.9 181.6L222.8 180.2L226.6 178.6L230.5 177.0L234.4 175.3L238.2 173.5L242.1 171.5L246.0 169.5L249.9 167.3L253.7 165.0L257.6 162.5L261.5 159.9L265.4 157.0L269.2 153.9L273.1 150.6L277.0 147.0L280.9 143.1L284.7 138.8L288.6 134.1L292.5 129.0L296.4 123.3L300.2 117.0L304.1 109.9L308.0 102.0L311.9 93.0L315.7 82.7L319.6 70.8L323.5 57.0L327.4 40.6L331.2 21.0" stroke="#facc15" stroke-width="4" fill="none"/><circle cx="163.3" cy="196.5" r="7" fill="#6aaeff"/><text x="177" y="204" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">2 equipes: 10 min</text><circle cx="266.7" cy="156.0" r="7" fill="#6aaeff"/><text x="255" y="144" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">4 equipes: 40 min</text><circle cx="318.3" cy="75.0" r="7" fill="#6aaeff"/><text x="306" y="63" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">5 equipes: 100 min</text><text x="54" y="215" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="54" y="148" font-size="15" text-anchor="end" fill="#a9b7c6">50</text><text x="54" y="80" font-size="15" text-anchor="end" fill="#a9b7c6">100</text><text x="60" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><text x="215" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">50%</text><text x="370" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">100%</text><text x="8" y="18" font-size="15" text-anchor="start" fill="#a9b7c6">minutos de espera</text><text x="215" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">parte do dia com a esteira ocupada</text></svg>
```

A segunda metade da saída é a mais útil. Com a esteira em 20 minutos, **oito** equipes esperam a metade do que quatro esperavam antes. Encurtar a esteira pela metade fez mais do que qualquer divisão do sistema faria neste mês. É por isso que a pergunta "devemos separar?" costuma chegar cedo demais: a pergunta anterior, "por que a esteira leva 40 minutos?", ainda não foi feita.

## Passo 3: o trem de mudanças
Há outra saída que não mexe no sistema. Em vez de uma mudança por viagem, a esteira leva várias. Se o lote passa, todas entram com uma corrida só. Se falha, o programa supõe o pior jeito de procurar a culpada: testar de novo cada uma, sozinha.

```python rodar
def corridas(lote, falha):
    """Corridas esperadas da esteira por mudança."""
    if lote == 1:
        return 1
    return 1 / lote + 1 - (1 - falha) ** lote


def melhor(falha):
    return min(range(1, 41), key=lambda b: corridas(b, falha))


por_dia = 480 / 40
print("falha  lote  corridas  mudanças por dia")
for falha in (0.01, 0.05, 0.10, 0.20, 0.35):
    b = melhor(falha)
    c = corridas(b, falha)
    print(f"{falha:5.0%} {b:5} {c:9.2f} {por_dia / c:9.0f}")
print("falha de 5%, lote de 20:", round(corridas(20, 0.05), 2))
```

A última coluna conta quantas mudanças cabem no dia. Com uma por vez, eram 12. As oito equipes pedem 16. Com 5% de falhas e lotes de 5, cabem 28.

```svg alt="Barras: lote de 1, 12 mudanças por dia; de 2, 20; de 5, 28; de 8, 26; de 20, 17. A linha tracejada marca as 16 mudanças que oito equipes pedem" legenda="Com 5% de falha, juntar 5 mudanças mais que dobra o que a esteira entrega. Juntar 20 devolve quase todo o ganho."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="8" y="20" font-size="15" text-anchor="start" fill="#a9b7c6">mudanças por dia</text><path d="M20 206H390" stroke="#94a3b8" stroke-width="2"/><rect x="34" y="141.2" width="48" height="64.8" rx="4" fill="#fb8b8b" opacity=".85"/><text x="58" y="165" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">12</text><text x="58" y="226" font-size="15" text-anchor="middle" fill="#e6edf3">1</text><rect x="106" y="97.5" width="48" height="108.5" rx="4" fill="#34d399" opacity=".85"/><text x="130" y="90" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">20</text><text x="130" y="226" font-size="15" text-anchor="middle" fill="#e6edf3">2</text><rect x="178" y="54.0" width="48" height="152.0" rx="4" fill="#34d399" opacity=".85"/><text x="202" y="46" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">28</text><text x="202" y="226" font-size="15" text-anchor="middle" fill="#e6edf3">5</text><rect x="250" y="65.6" width="48" height="140.4" rx="4" fill="#34d399" opacity=".85"/><text x="274" y="58" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">26</text><text x="274" y="226" font-size="15" text-anchor="middle" fill="#e6edf3">8</text><rect x="322" y="112.3" width="48" height="93.7" rx="4" fill="#34d399" opacity=".85"/><text x="346" y="104" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">17</text><text x="346" y="226" font-size="15" text-anchor="middle" fill="#e6edf3">20</text><path d="M20 119.6H390" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="392" y="20" font-size="15" text-anchor="end" fill="#facc15">tracejado: 8 equipes pedem 16</text><text x="200" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">mudanças em cada lote</text></svg>
```

O lote ideal encolhe quando as falhas crescem, e com 35% de falhas ele desaparece: o melhor é voltar a uma por vez. Um trem só anda se quase todo mundo que embarca está em ordem. A qualidade de cada mudança, conferida **antes** da esteira, é o que permite muita gente dividir a mesma peça.

A última linha da saída avisa contra o exagero. Com lotes de 20 e a mesma taxa de 5%, dois em cada três trens param. O ganho quase some.

## Passo 4: o que caiu nas últimas dez vezes
A padaria teve dez quedas no ano. Três foram da máquina, com 40 minutos cada. Sete vieram de uma entrega com defeito, com 50 minutos cada até alguém consertar. O programa compara quatro remédios.

```python rodar
MAQUINA, ENTREGA = 3, 7
planos = {
    "hoje": (40, 50, 0),
    "segunda cópia": (2, 50, 0),
    "volta em 5 minutos": (40, 5, 0),
    "as duas": (2, 5, 0),
    "estoque separado": (40, 50, 3),
}
print("minutos por ano sem encomenda pelo site")
for nome, (maquina, entrega, a_mais) in planos.items():
    m = MAQUINA * maquina * (1 + a_mais / MAQUINA)
    total = m + ENTREGA * entrega
    print(f"{nome:20} {total:5.0f}")
```

A proposta que mais aparece em reunião, separar o estoque, **aumenta** o tempo parado de quem encomenda, porque agora são duas máquinas que podem falhar e as duas são necessárias. A segunda cópia, que parecia a resposta óbvia no sábado, reduz um quarto. O remédio mais forte é o menos vistoso: conseguir voltar à versão anterior em 5 minutos.

```svg alt="Barras com os minutos parados no ano: hoje 470; segunda cópia 356; volta em 5 minutos 155; as duas 41; estoque separado 590" legenda="A parte azul é falha de máquina; a rosa, entrega com defeito. Cada remédio encolhe uma cor só. Separar aumenta a azul."
<svg viewBox="0 0 400 294" font-family="system-ui"><rect width="400" height="294" fill="#0f1419"/><text x="8" y="29" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">hoje</text><rect x="8" y="36" width="67.2" height="18" fill="#6aaeff"/><rect x="75.2" y="36" width="196.0" height="18" fill="#f472b6"/><text x="279" y="50" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">470</text><text x="8" y="79" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">segunda cópia</text><rect x="8" y="86" width="3.4" height="18" fill="#6aaeff"/><rect x="11.4" y="86" width="196.0" height="18" fill="#f472b6"/><text x="215" y="100" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">356</text><text x="8" y="129" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">volta em 5 min</text><rect x="8" y="136" width="67.2" height="18" fill="#6aaeff"/><rect x="75.2" y="136" width="19.6" height="18" fill="#f472b6"/><text x="103" y="150" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">155</text><text x="8" y="179" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">as duas</text><rect x="8" y="186" width="3.4" height="18" fill="#6aaeff"/><rect x="11.4" y="186" width="19.6" height="18" fill="#f472b6"/><text x="39" y="200" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">41</text><text x="8" y="229" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">estoque separado</text><rect x="8" y="236" width="134.4" height="18" fill="#6aaeff"/><rect x="142.4" y="236" width="196.0" height="18" fill="#f472b6"/><text x="346" y="250" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">590</text><rect x="8" y="270" width="16" height="14" fill="#6aaeff"/><text x="30" y="282" font-size="15" text-anchor="start" fill="#a9b7c6">falha de máquina</text><rect x="196" y="270" width="16" height="14" fill="#f472b6"/><text x="218" y="282" font-size="15" text-anchor="start" fill="#a9b7c6">entrega com defeito</text></svg>
```

Troque os números e a resposta muda. Com nove quedas de máquina e uma de entrega, a segunda cópia venceria com folga. O programa não diz "nunca separe". Ele diz que **a escolha do remédio está no registro das quedas**, e não no nome da arquitetura.

::: limite O que os quatro programas não incluem
O passo 1 trata um dia e um produto. O passo 2 supõe chegadas ao acaso e corridas de duração igual. Na vida real, as mudanças se amontoam no fim da tarde, e a espera é maior. O passo 3 supõe que as falhas são independentes. O passo 4 só conta quem encomenda pelo site, e não o balcão, que pode ganhar com a separação. São modelos para discutir com números na mão, e não previsões.
:::

# linhas
## Por que duas cópias não conseguem guardar a mesma promessa
O passo 1 mostrou um caso. Falta saber se foi azar do exemplo. Não foi.

::: definicao Decidir sem conversar
Dois lugares **decidem sem conversar** quando cada um aceita ou recusa um pedido olhando só para o que já sabe, responde na hora e depois troca informações com o outro. Depois da troca, os dois chegam ao mesmo saldo.
:::

::: teorema Estoque sem conversa
Considere um estoque de $S \ge 1$ unidades e dois lugares que decidem sem conversar. Suponha que cada um, sozinho, aceite qualquer pedido que caiba no estoque que ele enxerga. Então existe uma sequência de pedidos que deixa o saldo negativo.
:::

::: demonstracao
Os dois lugares começam enxergando $S$. Chega ao primeiro um pedido de $S$ unidades. Ele cabe, e é aceito. Antes de qualquer troca, chega ao segundo um pedido de $S$ unidades. O segundo não sabe do primeiro: o que ele enxerga é exatamente igual ao que enxergaria se o primeiro pedido não existisse. Nesse outro mundo ele teria de aceitar, porque o pedido cabe. Como a decisão só depende do que ele enxerga, ele aceita também neste. Depois da troca, o saldo é $S - 2S = -S < 0$.
:::

O coração da prova é a frase do meio: **quem não conversa não distingue os dois mundos**. Nenhum programa mais esperto muda isso. O limite está na informação, e não no código.

Peter Bailis e colegas demonstraram o caso geral, em 2014. Um conjunto de operações pode ser executado sem conversa, com resposta garantida e sem quebrar a regra, se e somente se juntar dois estados válidos sempre der um estado válido [@bailis2014, p. 5 e 6]. O nosso estoque reprova nesse teste: 2 é válido, 1 é válido, e a junção das duas histórias dá −2.

A contribuição mais útil para quem projeta é a tabela que eles montaram, regra por regra [@bailis2014, p. 7]. Traduzida para a padaria:

| Regra da casa | Operação | Dá para decidir sem conversar? |
|---|---|---|
| O estoque não fica abaixo de zero | Assar mais pão | Sim: somar nunca quebra |
| O estoque não fica abaixo de zero | Vender pão | Não |
| Cada pedido tem um número único | O sistema sorteia o número | Sim |
| Cada pedido tem um número único | A pessoa escolhe o número | Não |
| Os números dos pedidos são seguidos, sem buraco | Criar pedido | Não |
| Todo pedido aponta para um cliente que existe | Criar pedido | Sim |
| Todo pedido aponta para um cliente que existe | Apagar cliente | Não |

A tabela vira um método. Pegue a fronteira que alguém quer traçar no seu sistema. Liste as regras que **atravessam** essa fronteira. Para cada uma, procure a linha. Se todas são "sim", a peça única não está dando nada que faça falta ali: a fronteira é boa candidata. Se há um "não" que o negócio leva a sério, a separação vai cobrar uma conversa a cada operação, ou uma promessa mais fraca.

A mesma pesquisa traz um contrapeso honesto. Em um conhecido teste de desempenho de bancos, dez das doze regras podiam ser cumpridas sem conversa [@bailis2014, p. 2]. A maior parte das regras não obriga ninguém a morar junto. **Poucas obrigam, e são quase sempre as que envolvem algo que acaba:** pão, assento, saldo, vaga.

## O preço exato das cotas
Há quem responda: "então reparta o estoque de manhã". É uma ideia antiga e boa. Patrick O'Neil descreveu em 1986 um método que reserva quantidades para que transações demoradas não travem umas às outras [@oneil1986]. O que ela custa também dá para provar.

::: teorema Cota segura recusa venda possível
Reparta o estoque $S$ em cotas $a$ e $b$, com $a + b \le S$ e as duas menores que $S$. Cada lugar aceita um pedido se, e somente se, ele cabe no que resta da própria cota. Então (i) o saldo nunca fica negativo, e (ii) existe um pedido que cabe no estoque inteiro e é recusado.
:::

::: demonstracao
(i) Um lugar nunca entrega mais do que a sua cota. O total entregue é no máximo $a + b \le S$.

(ii) Como $a < S$ e $b < S$, o pedido de $S$ unidades, feito no começo do dia, cabe no estoque e não cabe em nenhuma das cotas. É recusado em qualquer lugar em que chegue.
:::

Na padaria, isso significa recusar um pedido grande com a prateleira cheia. Para uma rede com cem lojas e milhares de unidades, a perda é pequena, e a cota é uma solução excelente. Para cinco pães e dois lugares, ela é metade do dia. **Quanto mais escasso o item, mais a peça única vale.**

## Conversar tem um limite de velocidade
Se a regra exige conversa, quanto ela custa? Dentro de uma máquina, muito pouco. Entre máquinas, há um piso que nenhum programa baixa, porque é o tempo de a mensagem ir e voltar.

O raciocínio cabe em uma linha. Se cada venda do mesmo pão precisa segurar o estoque por $d$ segundos, cabem no máximo $1/d$ vendas por segundo. Bailis e colegas calcularam esse teto com medidas de tempo de rede. Entre dois servidores no mesmo centro de dados, 1.125 operações por segundo sobre o mesmo item, no melhor dos dois protocolos. Entre oito servidores, 321. Entre dois centros de dados, um na Virgínia e outro no Oregon, 12 [@bailis2014, p. 3]. Em um servidor só, os mesmos autores falam em dezenas a centenas de milhares [@bailis2014, p. 2].

Leia com cuidado. O teto vale para operações que disputam **o mesmo item**. Dois pães diferentes não brigam entre si. A padaria com 30 encomendas por hora não chega perto de nenhum desses números. O dado serve para derrubar uma frase específica: "vamos separar o estoque para ele aguentar mais vendas". Se as vendas disputam o mesmo item, separar **reduz** o teto.

## O que a segunda cópia compra, e onde ela para
No sábado, a proposta de Noor foi uma segunda cópia da mesma peça. Dá para dizer com precisão o que ela resolve.

Chame de $u$ a chance de uma máquina estar parada, de $b$ a de o banco estar parado e de $m$ a de a versão no ar ter um defeito que derruba o sistema. Suponha as três coisas independentes e que uma cópia dê conta de todo o movimento.

::: teorema Teto das cópias
Com $k$ cópias da mesma versão e um banco, a chance de o sistema atender é
$$ A(k) = (1 - u^k)(1-b)(1-m), $$
e ela nunca passa de $(1-b)(1-m)$, por maior que seja $k$.
:::

::: demonstracao
O sistema atende se há pelo menos uma máquina de pé, se o banco está de pé e se a versão não tem o defeito. A primeira condição falha só quando as $k$ máquinas estão paradas, com chance $u^k$. O defeito está em todas as cópias, porque a versão é a mesma, e por isso conta uma vez só. As três são independentes, e as chances se multiplicam. O primeiro fator é menor que 1.
:::

Com $u = 1\%$, a segunda cópia leva o primeiro fator de 99% para 99,99%. A terceira o leva a 99,9999%, e ninguém percebe, porque o banco e os defeitos já mandam na conta. **A segunda cópia é um ótimo negócio. A quinta é superstição**, a não ser que o movimento a exija.

Os dois tetos pedem remédios próprios. O do banco pede uma réplica pronta para assumir. O do defeito pede que as cópias **não** tenham todas a mesma versão por algum tempo: publicar primeiro em uma, olhar, e só depois nas outras. É a publicação em ondas, e é o único jeito de fazer cópias protegerem contra a própria equipe.

## Quantas versões do mundo existem durante uma publicação
A publicação em ondas cria uma situação que a frase "tudo muda junto" esconde. Por alguns minutos, há cópias velhas e cópias novas no ar, usando o mesmo banco.

Faça a contagem. Com uma peça só, em ondas, existem no máximo duas versões vivas: a velha e a nova. Cada mudança no banco precisa funcionar com as duas. Com $n$ peças publicadas de modo independente, cada uma com até duas versões vivas, as combinações possíveis chegam a $2^n$. Com quatro peças, 16. Com dez, 1.024.

Ninguém testa 1.024 combinações, e ninguém precisa: a disciplina de só fazer mudanças que a versão anterior entende reduz o problema a pares vizinhos. O ponto é que essa disciplina passa a ser **obrigatória e permanente**. Na peça única, ela é necessária só na fronteira entre o programa e o banco, e só durante a onda. É outra forma de enxergar o segundo presente, o da mudança inteira: ele não some com as cópias, e encolhe.

## De onde sai a espera
A fórmula do passo 2 tem história e condições. Suponha que as mudanças cheguem ao acaso, a uma taxa constante, e que uma esteira as atenda na ordem. Chame de $\rho$ a parte do tempo em que a esteira está ocupada e de $R$ o tempo que falta para terminar a corrida em andamento. A apostila de Ivo Adan e Jacques Resing deduz a espera média em poucas linhas [@adan2015, p. 70]:

$$ E(W) = \frac{\rho\,E(R)}{1 - \rho}. $$

Quem chega encontra, com chance $\rho$, uma corrida pela metade. Se todas duram o mesmo tempo $T$, falta em média $T/2$, e a espera fica

$$ E(W) = \frac{\rho\,T}{2(1-\rho)}. $$

O denominador é o que assusta. Com $\rho = 0{,}5$, ele vale 1. Com $0{,}9$, vale $0{,}2$. Cada passo para perto de 1 divide por um número menor.

Duas consequências práticas. A primeira: **corridas desiguais pioram a fila**. Se algumas levam 10 minutos e outras 90, o tempo que falta cresce, porque é mais provável chegar no meio de uma longa. A mesma página mostra que ele depende da variação das durações, e não só da média. Dar à corrida um tempo previsível já melhora a espera de todo mundo.

A segunda: encurtar $T$ ajuda duas vezes. Ele aparece no numerador e também dentro de $\rho$, porque uma corrida menor ocupa menos o dia. É por isso que cortar a esteira pela metade derrubou a espera de quatro equipes de 40 para 5 minutos, e não para 20.

## Quando o lote compensa
Seja $p$ a chance de uma mudança falhar e $b$ o tamanho do lote. O lote gasta uma corrida. Se falhar, gasta mais $b$, uma para cada mudança. Por mudança, o esperado é

$$ f(b) = \frac{1}{b} + 1 - (1-p)^b \qquad (b \ge 2). $$

::: teorema Limite do lote
Se $p > 1 - 3^{-1/3} \approx 0{,}307$, nenhum tamanho de lote é melhor do que testar uma por vez.
:::

::: demonstracao
O lote de tamanho $b$ é melhor quando $f(b) < 1$, isto é, quando $(1-p)^b > 1/b$, ou $1 - p > b^{-1/b}$. Então algum lote compensa se, e somente se, $1 - p$ é maior que o menor valor de $b^{-1/b}$ para $b \ge 2$ inteiro.

Como $\ln b^{-1/b} = -\frac{\ln b}{b}$, minimizar $b^{-1/b}$ é maximizar $\frac{\ln b}{b}$, cuja derivada $\frac{1 - \ln b}{b^2}$ é positiva antes de $e$ e negativa depois. O máximo inteiro está em 2 ou em 3. Como $\frac{\ln 3}{3} \approx 0{,}3662$ é maior que $\frac{\ln 2}{2} \approx 0{,}3466$, o melhor é $b = 3$. A condição vira $1 - p > 3^{-1/3} \approx 0{,}693$.
:::

Para $p$ pequeno, $(1-p)^b$ é perto de $1 - pb$, e $f(b)$ fica perto de $1/b + pb$. O mínimo dessa expressão está em $b = 1/\sqrt{p}$ e vale $2\sqrt{p}$. Com 1% de falhas, lotes perto de 10 e cerca de um quinto do trabalho. Com 4%, lotes de 5 e dois quintos. **Reduzir as falhas a um quarto dobra a capacidade da mesma esteira.**

O problema é mais velho do que a computação. Robert Dorfman o tratou em 1943, para encontrar poucos casos em populações grandes [@dorfman1943]; lemos só a ficha do artigo. Em software, há procedimentos melhores do que testar um por um, como dividir o lote ao meio até achar a culpada. Emad Fallahzadeh, Amir Bavand e Peter Rigby avaliaram variantes com dados da Ericsson e com 276 milhões de resultados de teste do navegador Chrome. Lotes fixos de 4 cortaram até 75% das execuções. Eles citam um estudo anterior em que a técnica compensa enquanto menos de 40% das construções falham [@fallahzadeh2023, p. 1]. O nosso limite de 31% é mais severo porque o nosso jeito de procurar é o pior. Os dois contam a mesma história.

## A conta de voltar
Uma empresa separou e desconfia de que errou. Dá para escrever a decisão de juntar de novo como uma conta de poucas parcelas.

Chame de $q$ a parte das mudanças que mexem nas duas peças ao mesmo tempo, de $n$ o número de mudanças por mês e de $c$ o custo extra de combinar duas entregas. Chame de $o$ o custo mensal de operar a peça a mais, de $g$ o que a separação economiza por mês em espera ou em escala, e de $J$ o custo de juntar. Voltar compensa em $h$ meses quando

$$ h\,\bigl(q\,n\,c + o - g\bigr) > J. $$

Nenhuma parcela é difícil de estimar. A mais reveladora é $q$, porque sai do histórico em uma tarde: pegue as últimas cinquenta mudanças e conte quantas precisaram das duas peças. Se $q$ é alto, as duas peças são uma só com um corredor no meio.

A parcela que falta em quase toda reunião é $g$. Quem quer voltar lista os custos da separação e esquece o que ela dá. Se uma equipe publica sozinha dez vezes por semana graças ao corte, isso tem valor, e a conta honesta o inclui.

O custo $J$ não é uma lei da natureza. Na tese de doutorado que defendeu na Universidade de Fortaleza, Augusto Freire propôs uma forma de tirar partes de um monólito em produção que também permite **voltar**, com pouca mudança no código e nos dados. Testou em duas aplicações usadas como prova de conceito, e a avaliação em uma nuvem pública não mostrou perda importante de desempenho ou aumento importante de custo [@freire2021]. São duas aplicações, e lemos só o resumo. A ideia importa mais do que a técnica: **quem separa com o caminho de volta pronto paga um $J$ pequeno, e pode errar.**

::: exemplo Uma conta com números inventados
Pedidos e estoque foram separados há um ano. São $n = 30$ mudanças por mês, das quais $q = 40\%$ mexem nos dois. Combinar as entregas custa $c = 3$ horas. A peça a mais pede $o = 20$ horas por mês, entre plantão e atualizações. A separação poupa $g = 10$ horas de espera. O ganho mensal de voltar é $0{,}4 \times 30 \times 3 + 20 - 10 = 46$ horas. Se juntar custa $J = 300$ horas, a volta se paga em 6,5 meses. Se $q$ fosse 5%, o ganho cairia para 14,5 horas, e a volta levaria perto de 21 meses. A decisão muda sem que ninguém mude de opinião sobre arquitetura.
:::

# quebre
## Caso 1: mil pessoas, um programa, e o dia em que o trem parou de caber
O relato mais detalhado que encontramos de uma peça só em grande escala vem de dentro do Facebook. Dror Feitelson, da Universidade Hebraica de Jerusalém, escreveu com dois engenheiros da empresa sobre como o site era construído e publicado em 2013 [@feitelson2013].

Os números, na época: mais de 10 milhões de linhas de código no site, até 500 envios de código por dia, um arquivo executável de 1,5 gigabyte [@feitelson2013, p. 1 a 3]. Cerca de mil pessoas programavam, e três cuidavam das publicações [@feitelson2013, p. 9]. Uma publicação grande por semana, às terças, com milhares de mudanças, e duas menores por dia nos outros dias úteis [@feitelson2013, p. 6 e 7].

Como isso não desabava? O texto descreve quatro apoios, e nenhum é o desenho do sistema.

- **Publicar em ondas.** Primeiro máquinas internas, depois alguns milhares que atendem uma pequena parte das pessoas, depois todas [@feitelson2013, p. 8].
- **Voltar uma mudança só.** Como os envios eram pequenos e independentes, quase sempre dava para desfazer um sem desfazer o trem inteiro [@feitelson2013, p. 8].
- **Separar publicar de ligar.** O código ia ao ar desligado, e uma ferramenta decidia para quem ele aparecia. Se desse problema, desligava-se, sem nova publicação [@feitelson2013, p. 9].
- **Quem escreveu está presente.** Se a pessoa não respondesse no momento da publicação diária, a mudança dela saía do trem [@feitelson2013, p. 8].

Um segundo estudo, de 2016, com autores da empresa e de universidades, mediu seis anos e meio. O número de pessoas cresceu mais de vinte vezes, e as linhas entregues por pessoa por semana ficaram praticamente estáveis [@savor2016, p. 5]. Os problemas críticos também quase não cresceram com o número de entregas [@savor2016, p. 6].

O final da história costuma ser omitido por quem a conta para defender monólitos. Em 2017, a empresa explicou por que abandonou o esquema. O trem semanal chegava a 10 mil mudanças, e o esforço manual de coordenar aquilo deixou de ser sustentável. A solução **não** foi partir o site em serviços. Foi publicar o mesmo programa o dia todo, em pacotes de dezenas a centenas de mudanças a cada poucas horas [@rossi2017].

::: limite O que esse caso não prova
Os três textos têm autores da própria empresa. Linhas por pessoa é uma medida fraca de produtividade: dá para escrever muitas linhas ruins. Os autores do segundo estudo avisam que são duas empresas e que as causas são hipóteses [@savor2016, p. 9]. E "o site" não era tudo: por trás dele havia muitos outros sistemas, que os textos não descrevem. O caso derruba a frase "com mais de vinte pessoas não dá". Não sustenta a frase "sempre dá".
:::

## Caso 2: nove servidores e muita folga
Em fevereiro de 2016, Nick Craver, engenheiro do Stack Overflow, publicou os números de um dia comum do site de perguntas e respostas. Foram 209 milhões de requisições, das quais 66 milhões eram páginas. A aplicação principal era uma só, e atendia todos os sites da rede. Rodava em nove servidores. Ele conta que, sem querer, já tinham testado funcionar com um, e avisa que não recomenda [@craver2016]. Quem publicava eram umas 15 pessoas, com 5 a 10 publicações por dia, cada uma em menos de nove minutos [@craver2016b].

O caso é um bom antídoto contra "peça única não escala". Dois cuidados, porém. O primeiro: não era tudo uma coisa só. A busca, a memória compartilhada e um motor que casa perguntas com etiquetas rodavam à parte [@craver2016]. O motor saiu porque tinha um uso de memória muito diferente do resto. É a separação com motivo medido, e não por princípio. O segundo: o site lê muito mais do que escreve, e guarda respostas prontas. Um sistema em que cada visita grava algo não herda esses números.

Junte este caso com o de McSherry. Antes de dividir para ganhar velocidade, faça a pergunta que ele propôs: **quão rápido isto roda bem feito, em uma máquina boa?** Se ninguém sabe, a divisão está resolvendo um problema que ninguém mediu.

## Caso 3: quatrocentas mudanças por dia em uma porta só
A Shopify, de lojas virtuais, contou em 2019 o que acontece quando a porta aperta. Mais de mil pessoas programavam no mesmo sistema, com cerca de 400 mudanças e 40 publicações por dia. Três coisas deram errado. Mudanças que passavam nos testes sozinhas falhavam quando se encontravam. O código aceito ia ficando longe do publicado. E, em dias de incidente, mais de 50 mudanças se acumulavam na fila, com horas para escoar [@li2019].

O remédio foi um trem com regras: a fila testa a mudança **já combinada** com as que estão à frente, retira a que falha e publica em lotes. Eles escolheram lotes de 8, como equilíbrio entre vazão e risco: um lote maior rende mais e faz voltar atrás mais vezes [@li2019]. É a curva do passo 3, encontrada na prática.

O conflito que só aparece na combinação merece nome, porque é o ponto fraco mais específico da peça única. Marlene muda a regra do troco. Davi, no mesmo dia, usa a regra antiga em uma tela nova. Os dois testes passam, cada um no seu mundo. Juntos, quebram. Em duas unidades, o mesmo conflito existe e aparece em produção, porque ninguém testa a combinação. Na peça única, ele aparece na esteira. Incomoda mais e machuca menos.

O que a mesma empresa fez **por dentro** para manter as fronteiras está em [aula:modular].

## Caso 4: um sistema brasileiro, de meia hora para cinco minutos
Na Universidade Católica de Brasília, Igor Garcez dos Santos escreveu em 2023 uma dissertação de mestrado sobre um sistema real de uma instituição: um monólito em .NET, com um banco antigo. Publicar era um processo manual. Ele montou uma esteira automática e mediu 18 corridas, com média de cinco minutos. O processo manual, segundo quem o fazia, levava trinta. Com dez publicações por mês, a conta do autor é de 50 horas poupadas por ano [@santos2023, p. 49 e 50].

Refizemos a média com a lista publicada: a soma é 91 minutos, e 91 dividido por 18 dá 5,06. Confere. A fraqueza está do outro lado: os trinta minutos vieram da memória de duas pessoas, as únicas que responderam ao questionário [@santos2023, p. 48 e 49]. E ninguém mediu quantas publicações quebraram antes e depois, que é o que mais interessaria a quem usa o sistema.

O caso vale por uma razão simples de dizer. O resumo do trabalho lembra que muitos textos da área exaltam os microsserviços diante dos monólitos. Os resultados mostram que o ganho estava disponível **sem** mudar a arquitetura. Muitas dores atribuídas ao monólito são dores de publicar à mão, e viajam junto quando alguém separa.

## O que derruba sistemas grandes
Haryadi Gunawi e colegas leram 1.247 notícias e relatos públicos sobre 32 serviços de internet e encontraram 597 interrupções entre 2009 e 2015 [@gunawi2016, p. 1]. Em 355 delas, a causa não foi divulgada. Entre as que tinham causa conhecida, atualizações lideravam, com 16%. Defeitos de programa, 15%. Rede, 15%. Configuração, 10%. Servidores somavam 3%, e equipamento em geral, 1% [@gunawi2016, p. 6].

Há uma armadilha na leitura. Essas empresas têm muitas cópias de tudo, então a falha de uma máquina quase nunca vira notícia. A lista mostra o que **sobra** depois das cópias. E o que sobra é, em grande parte, mudança: atualizar, configurar, programar. Os autores resumem que eliminar o ponto único de falha não é só ter cópias; depende de toda a corrente de recuperação funcionar [@gunawi2016, p. 2].

Para a padaria, a leitura é direta. A segunda cópia resolve a parte que essas empresas já resolveram. Depois dela, o inimigo é a própria mudança, com qualquer arquitetura. Por isso o passo 4 deu o resultado que deu.

## Quatro voltas, e o que elas não provam
Ruoyu Su, Xiaozhou Li e Davide Taibi procuraram empresas que tinham separado e voltaram para uma peça. Acharam quatro: Istio, um serviço de monitoramento do Prime Video, Segment e InVision. Os cinco motivos citados foram custo, complexidade, dificuldade de crescer, desempenho e organização [@su2023, p. 2 a 4]. O primeiro caso está contado por dentro em [aula:c4cont], e o da Segment, em [aula:micro].

A pergunta da entrevista, na primeira passada, era se quem volta fracassou. O material permite uma resposta mais fina.

**São poucas e bem contadas.** Quatro casos em uma busca que juntou 29 textos, com um só artigo acadêmico entre eles [@su2023, p. 2 e 5]. Nove dos textos falavam do mesmo caso. Os autores dizem que é cedo para chamar de tendência [@su2023, p. 5]. Quem lê "todo mundo está voltando" está lendo nove vezes a mesma história.

**A volta raramente é da empresa inteira.** No Prime Video, o que voltou foi **um** serviço. A economia de mais de 90% é da infraestrutura daquele serviço, segundo a empresa [@su2023, p. 3]. Não é a conta da Amazon.

**Ninguém publica o que perdeu.** Um relato de volta é escrito por quem decidiu voltar. Um relato de separação é escrito por quem decidiu separar. Os dois têm final feliz. Faltam os textos de quem mudou e se arrependeu em silêncio.

**O que elas ensinam é o padrão, e não a direção.** No Istio, os componentes separados eram sempre publicados juntos, na mesma versão [@su2023, p. 3]. É o nosso $q$ perto de 100%. Na InVision, uma equipe pequena herdou mais repositórios, linguagens e bancos do que conseguia cuidar [@su2023, p. 4]. Quem volta não costuma ter descoberto que serviços são ruins. Descobriu que **aquele** corte não tinha gente ou não tinha independência.

## O argumento contrário, na sua melhor forma
Até aqui, quase tudo favorece a peça única. Stefan Tilkov, consultor alemão, escreveu em 2015 o texto que mais merece ser lido por quem gosta desta aula. Ele discorda da ideia de começar com um monólito para dividir depois [@tilkov2015].

O argumento dele não é sobre escala. É sobre o que as pessoas fazem quando não há parede. Dentro de uma peça, as partes passam a usar as mesmas bibliotecas, os mesmos objetos, o mesmo banco. Contam com a transação para tudo. Cada atalho é razoável, e a soma é um sistema que não se corta mais. A própria comodidade de mover código de um lado para outro é o que torna difícil separá-lo depois.

Martin Fowler, no texto mais citado do lado oposto, concede boa parte disso. Ele diz que ficaria mais confortável com a própria recomendação se conhecesse um bom número de casos em que ela deu certo, e que qualquer conselho sobre o assunto deve ser lido como provisório [@fowler2015]. Tilkov, por sua vez, concede que uma dupla construindo algo em poucas semanas talvez não precise de nada disso, e que é preciso conhecer muito bem o assunto para cortar cedo [@tilkov2015].

::: debate Os dois concordam mais do que parece
Tirando o título, sobra isto. Os dois exigem conhecer o assunto antes de cortar. Os dois aceitam começar com poucas peças grandes. Discordam de uma previsão sobre gente: **uma equipe mantém fronteiras que ninguém a obriga a manter?** Fowler acha possível, com esforço. Tilkov diz que viu isso raras vezes.

É uma pergunta sobre a **sua** equipe, e tem resposta observável. Se há uma verificação automática que reprova quem atravessa a fronteira, como as de [aula:cincofitness], a aposta de Fowler fica mais segura. Se a fronteira mora em um documento que ninguém abre, Tilkov tem razão. A transação que esta aula elogiou tem dois lados: ela é o melhor motivo para ficar junto e a cola que torna caro sair.
:::

## O mesmo debate, um andar abaixo
A melhor evidência **contra** a peça única que encontramos não vem de lojas nem de redes sociais. Vem dos sistemas operacionais, onde a discussão é bem mais velha. O Linux tem um núcleo monolítico: quase todos os serviços do sistema rodam em um mesmo espaço, com poder total sobre a máquina. A alternativa é um núcleo mínimo, com os serviços do lado de fora, cada um cercado.

Simon Biggs, Damon Lee e Gernot Heiser examinaram as falhas de segurança críticas do Linux, uma por uma, e perguntaram o que cada uma causaria no desenho cercado. Quase todas perderiam a gravidade crítica, e cerca de 40% deixariam de existir como ameaça [@biggs2018, p. 1]. O estudo é de um grupo que constrói núcleos pequenos, e a comparação é com um sistema hipotético. O detalhe dos números, com a nossa recontagem, e a história da briga estão em [aula:microkernel].

O que isso ensina à padaria? Três coisas, e a passagem de um mundo para o outro é nossa.

**O argumento forte contra a peça única é o alcance de um defeito, e não a velocidade nem a modernidade.** Quando todas as partes têm todos os poderes, a mais descuidada decide a segurança de todas.

**A cerca custa em cada travessia.** No sistema operacional, são trocas de contexto. Entre serviços, são viagens de rede, muito mais caras. A mesma cerca que compensa em um andar pode não compensar no outro.

**O que vale cercar é o que tem poder.** O módulo que guarda cartões merece parede antes do módulo que sorteia a frase do dia, mesmo que o segundo mude mais. Quem escolhe a fronteira pelo ritmo de mudança e esquece o poder deixa a porta mais importante para depois.

O monólito mais conhecido do mundo continua sendo monolítico, com esse defeito conhecido e medido. Isso também é um dado. Um custo real pode ser pago de propósito, por décadas, quando o que se recebe em troca vale mais para quem decide.

## Cinco jeitos de uma peça só fazer mal
Uma aula que defende o monólito precisa dizer onde ele machuca. Os cinco abaixo são da experiência comum do ofício, reunidos por nós, e não de um estudo.

| O que acontece | Sinal que aparece antes | Primeiro remédio, sem separar tudo |
|---|---|---|
| Um módulo consome a memória e leva os outros junto | Um relatório pesado coincide com lentidão no site | Rodar a **mesma peça** em dois papéis: cópias só para o site, cópias só para relatórios |
| Uma parte precisa de máquina diferente das outras | Paga-se máquina cara para o sistema inteiro por causa de um módulo | Tirar **aquele** módulo, como o motor de etiquetas do caso 2 |
| Todo mundo que publica pode mudar tudo | Quem mexe no cardápio tem acesso ao dado de pagamento | Dono por pasta, revisão obrigatória, banco com permissões por módulo |
| Um dia proibido para uma parte proíbe todas | O fechamento do mês congela até o texto da página inicial | Publicar desligado e ligar depois |
| A peça prende a escolha técnica | Uma biblioteca antiga impede de atualizar o resto | Atualizar primeiro; se for impossível, isolar o que depende dela |

A primeira linha guarda a técnica menos conhecida e mais barata desta aula. Uma entrega não obriga todas as cópias a fazerem o mesmo trabalho. O mesmo programa pode atender o site em três cópias e gerar relatórios em uma quarta. Se a quarta cair, ninguém deixa de comprar pão. Continua sendo um monólito, com uma esteira e uma transação, e já isola a falha mais comum.

A terceira linha é a que mais pode justificar uma separação por um motivo que não é técnico. Dado de saúde e dado de cartão pedem que pouca gente chegue perto. Uma peça menor, com poucas pessoas e um registro de acessos, pode ser a forma mais honesta de cumprir isso. A decisão deixa de ser sobre velocidade.

## Quem paga em cada desenho
Na padaria, a peça única cobra de quem espera a vez de publicar e de Marlene, que fica sem nada quando tudo cai. A separação cobra de quem atende o telefone de madrugada, porque há mais coisa para quebrar e as mesmas quatro pessoas.

Repare em quem fala na reunião. Davi, que propôs separar, ganha experiência com uma técnica valorizada. Isso é legítimo e deveria ser dito. Noor, que propôs ficar, conhece o sistema atual melhor do que ninguém, e mudar diminui essa vantagem. Também é legítimo e também deveria ser dito. Marlene não ganha nada com nenhuma das duas e é quem escreve encomendas em um caderno quando dá errado. **Pergunte a ela primeiro.** A resposta dela no caso, "eu só não quero prometer um pão que não existe", era a especificação mais precisa que a equipe tinha.

## Quem conhece a peça inteira defende a peça inteira
Na padaria, o interesse de cada lado coube em um parágrafo. Em uma equipe maior, ele pode ficar escondido atrás de um diagrama. A cena é fictícia, em uma locadora de guindastes com nove pessoas em tecnologia.

O sistema é uma peça só e cuida de contratos, manutenção e agenda. Há uma regra que atravessa tudo: um guindaste não pode estar em duas obras no mesmo dia. Odila ajudou a escrevê-lo e o acompanha há quatorze anos. Suemi chegou há quatro meses.

A primeira mudança de Suemi levou 23 dias para ir ao ar. Ela programou em 4 e esperou 19 pela revisão. Na reunião seguinte, propôs separar a agenda em um serviço próprio. Odila respondeu: "esse sistema nunca deixou uma obra sem guindaste. Vocês querem trocar o que funciona por moda".

As duas trouxeram um fato. Nenhuma trouxe o fato da outra.

### O gargalo tinha nome, e não era o do sistema
Wagner, que coordena o grupo, abriu o histórico em vez de abrir o debate. Nas últimas 12 semanas foram ao ar 60 mudanças. Odila revisou 46.

```python rodar
semanas, mudancas, por_odila = 12, 60, 46
print(f"passam por Odila: {por_odila / mudancas:.0%}")

ferias = 3
paradas = por_odila / semanas * ferias
print(f"param em {ferias} semanas de férias: cerca de {paradas:.1f}")

programar, esperar = 4, 19
fila = esperar / (programar + esperar)
print(f"fila, nos 23 dias de Suemi: {fila:.0%}")
```

A esteira não aparece nessas linhas. Ela roda em doze minutos e está quase sempre livre. Separar a agenda criaria duas peças com a mesma revisora, e ainda poria a regra dos guindastes entre dois bancos. Suemi estava certa sobre a dor e errada sobre a parede.

Odila também estava errada em algo. "Funciona" era verdade para quem não precisa pedir licença para mexer.

### O que cada uma não disse
Odila não disse que interrompeu as últimas três férias para liberar mudanças. Nem que, se a agenda sair, ela não sabe qual será o seu trabalho. Quatorze anos de conhecimento estavam sendo chamados de atraso por alguém que ainda não conhecia a regra dos guindastes.

Suemi não disse que o período de experiência dela terminava em um mês, com uma entrega para mostrar. Uma proposta de arquitetura aparece mais do que uma fila de revisão.

Wagner sabia da fila havia um ano. Não falou porque Odila poderia ouvir como acusação, e porque a dependência era confortável: qualquer dúvida tinha uma resposta em dez minutos.

### A pesquisa dá razão às duas
Audris Mockus estudou um grande projeto de software e ligou mudanças na organização a defeitos relatados por clientes. Saídas recentes de pessoas vieram com **mais** defeitos [@mockus2010]. Quem diz "ela é insubstituível" tem aí um argumento a favor de Odila. E quem lê até o fim encontra o argumento contrário: o conhecimento que só está nela sai com ela.

Repartir tampouco é de graça. No Windows Vista e no Windows 7, Christian Bird e colegas acharam relação entre falhas e o número de pessoas com pouca experiência que mexiam em um componente [@bird2011]. Lemos os dois resumos. São associações, em empresas enormes, e nenhuma testou o que acontece quando se ensina alguém de propósito. Mas a direção avisa: distribuir revisão sem ensinar troca fila por defeito.

### Oito semanas mais lentas, de propósito
Wagner propôs manter a peça e dividir a chave. Odila escolheu primeiro as três partes que só ela revisaria, entre elas a regra dos guindastes. As outras ganharam duas revisoras cada. Durante oito semanas, ela revisaria **ao lado** de alguém, e nenhuma mudança grande seria aceita.

O diretor comercial perdeu uma tela prometida para março, e reclamou com razão. Suemi não ganhou o serviço que queria apresentar: ganhou a guarda do módulo de agenda, com o nome no arquivo de donos. Odila perdeu a última palavra em dois terços do sistema. Em troca, pediu por escrito duas coisas: férias sem telefone e o papel de quem ensina na descrição do cargo. Wagner conseguiu a primeira na hora. A segunda levou quatro meses, e ele avisou desde o começo que não dependia só dele.

O sinal combinado foi a fila. Se em oito semanas a espera mediana não caísse de seis dias para dois, a separação da agenda voltaria à mesa, e Odila ajudaria a desenhá-la.

::: exercicio Responda às duas
Em uma gráfica, Neide mantém o sistema há onze anos e revisa quase tudo. Pedro, novo, propõe reescrevê-lo em cinco serviços. Você coordena os dois. Escreva o que diria a Neide e o que diria a Pedro, em conversas separadas, até três frases para cada um.
:::
::: solucao
A Neide: "Quarenta das últimas cinquenta mudanças esperaram por você, e isso é falha do modo como organizei o trabalho. Quero que você escolha as partes que continuam só suas e ensine as outras. O que precisa sair da sua mesa para ter tempo de ensinar?" A Pedro: "A demora que você sentiu é real, e eu medi: está na revisão, e não no sistema. Cinco serviços manteriam a mesma fila. Quero você como segundo revisor do módulo de orçamento, e a proposta volta se a fila não cair em dois meses."

**Correção, de 0 a 5.** Usa o mesmo número com os dois (1). Não atribui a Neide a culpa da fila (1). Não chama de moda a proposta de Pedro (1). Dá a cada um algo concreto, com o preço dito (1). Marca o que reabriria a decisão (1). Perde ponto quem diz a um algo que negaria ao outro.
:::

**Um degrau acima.** Uma principal, diante de "vamos separar", pede dois históricos: o da esteira e o de quem aprova. Uma diretora encara uma conta que é dela. Por quatorze anos, o plano de continuidade da empresa foi Odila atender o telefone. Isso nunca apareceu como risco em relatório nenhum, e apareceu como elogio na festa de fim de ano.

# agora
## Um atestado que cabe em uma página
Este documento registra por que o sistema é uma peça só, e quando deixa de ser. Ele foi preenchido para a padaria. Serve também ao contrário: se você não consegue preencher as três primeiras linhas, a peça única está ali por hábito.

| Campo | Grão da Serra, 29 de dezembro de 2026 |
|---|---|
| Regras que atravessam as partes | Estoque nunca abaixo de zero, entre pedido e estoque |
| Quantas mudanças mexem nos dois lados | 11 das últimas 30 |
| Espera média antes de a esteira começar | 4 minutos; 4 pessoas |
| O que caiu no último ano | 3 vezes a máquina; 7 vezes uma entrega |
| Tempo para voltar à versão anterior | 50 minutos hoje; meta de 5 até março |
| Papéis em que a mesma peça roda | Site; relatório da noite, em cópia à parte |
| O que seria tirado primeiro | A página pública do cardápio: só leitura, sem regra em comum |
| Sinal que reabre a decisão | Espera acima de 30 minutos por duas semanas, ou uma segunda equipe |
| Quem olha o sinal | Noor, na primeira segunda-feira do mês |

A linha mais importante é a penúltima. "Revisar quando crescer" não é um sinal, porque ninguém sabe em que manhã o crescimento aconteceu. Um número e um prazo podem ser vistos por qualquer pessoa.

## Uma hora na segunda-feira, em cinco passos
1. **Dez minutos: as regras.** Escreva as frases do tipo "nunca" e "sempre" que envolvem duas partes do sistema. Marque as que tratam de algo que acaba.
2. **Quinze minutos: o histórico.** Pegue as últimas trinta mudanças e conte quantas mexeram em mais de uma parte. O número costuma surpreender.
3. **Dez minutos: a fila.** Para cinco mudanças da semana passada, anote a hora em que ficaram prontas e a hora em que a esteira começou. A diferença é a espera.
4. **Quinze minutos: as quedas.** Liste as últimas dez. Ao lado de cada uma, escreva máquina, entrega, banco ou outro sistema.
5. **Dez minutos: a escolha.** Com as quatro folhas na mesa, escreva o próximo passo mais barato. Em geral ele não é separar nada.

Se só houver tempo para um passo, faça o quarto. É o que mais muda opiniões, porque quase todo mundo se lembra errado do que caiu.

## A ordem de gastar quando a peça aperta
Quando a dor é real, a equipe costuma pular do incômodo para o redesenho. A lista abaixo está em ordem de preço e de facilidade de desfazer. A ordem é da aula. Pule um degrau só com um motivo escrito.

| Degrau | O que fazer | Que dor ataca | Como saber que não foi suficiente |
|---|---|---|---|
| 1 | Volta rápida à versão anterior e publicação em ondas | Queda depois de entrega | As quedas continuam longas |
| 2 | Esteira mais curta: testes em paralelo, testes lentos em outro horário | Espera | Ocupação acima de 70% por um mês |
| 3 | Lotes, com conferência da combinação | Espera com muita gente | O lote falha mais de uma vez em cada três |
| 4 | Segunda cópia; cópias com papéis diferentes | Queda de máquina; módulo pesado | O banco virou o gargalo |
| 5 | Paredes internas com verificação automática | Mudança que se espalha | As equipes ainda esperam umas pelas outras |
| 6 | Tirar **uma** parte, a que não divide regra com nenhuma outra | Carga, risco ou dado com outro perfil | Outra parte pede o mesmo, com os mesmos sinais |

Os números da última coluna são pontos de partida, e não achados de pesquisa. O 70% vem da curva da fila, que passa a subir depressa por ali. O "um em cada três" vem da conta do lote: com lotes de 8 e 5% de falhas por mudança, a chance de o lote falhar já é de 34%.

Quem chega ao sexto degrau não fracassou nos anteriores. Chega com uma esteira rápida, volta em minutos e paredes conferidas, que são as três coisas sem as quais uma peça separada adoece. Os cinco primeiros degraus são a melhor preparação para o sexto, e muitas equipes descobrem que não precisam dele.

## Três frases que você vai ouvir, e uma resposta para cada
**"Ninguém mais faz assim."** Peça o nome de um caso e pergunte três coisas: quantas pessoas cuidam só da plataforma, que dor eles tinham antes e o que mediram depois. Se a pessoa souber responder, você ganhou uma boa conversa. Se não souber, a frase era sobre moda.

**"Depois vai ser impossível separar."** É o melhor argumento da lista, e não deve ser descartado. Mostre a parede interna e a verificação que a segura. Se não houver nenhuma das duas, a pessoa tem razão, e o próximo trabalho é esse.

**"Se cair, cai tudo."** Concorde, e abra o registro das quedas. Em seguida pergunte o que quem usa o sistema faria com metade dele no ar. Para quem compra pão, metade do caminho da compra não serve. Para quem consulta o cardápio, serve muito.

## Quando esta aula não se aplica
Se cada parte já tem equipe, ritmo e dado próprios, e elas quase nunca mudam juntas, a separação existe na prática, e a peça única só atrapalha. Se a lei ou um contrato exige isolar um dado, a decisão já foi tomada fora da sala. E se o sistema é comprado, a pergunta sobre peças é de quem vende; a sua é sobre como conversar com ele.

## Exercícios
::: exercicio 1. O nome certo
Diga, em cada caso, se é um monólito pela definição desta aula. (a) Uma loja com um programa, 12 cópias e dois bancos. (b) Seis serviços em repositórios diferentes, que só podem ser publicados na mesma noite e na mesma versão. (c) Um aplicativo de celular e o servidor dele, publicados em dias diferentes.
:::

::: solucao
(a) Sim. O que conta é a unidade de entrega. Cópias e bancos não mudam isso.

(b) Sim, na prática. Não há como publicar uma parte sem as outras. É o pior dos dois lados: uma entrega só, com rede no meio. Muita gente chama isso de monólito distribuído.

(c) Não. São duas unidades, e o servidor precisa atender versões antigas do aplicativo. Quem nunca pensou nisso como "dois serviços" acaba de ver por que o aplicativo de celular dá tanto trabalho.
:::

::: exercicio 2. A linha da tabela
Um teatro vende ingressos numerados pelo site e na bilheteria. A direção quer separar os dois canais em dois sistemas com bancos próprios. As regras: (i) ninguém vende o mesmo assento duas vezes; (ii) todo ingresso tem um código que não se repete; (iii) o total vendido no relatório é a soma dos canais. (a) Quais delas podem ser cumpridas sem conversa? (b) Proponha cotas para a que não pode. (c) Em que noite as cotas doem mais?
:::

::: solucao
(a) A (i) não pode: escolher um assento específico é escolher um valor único. A (ii) pode, se o sistema sortear o código ou se cada canal usar um prefixo próprio. A (iii) pode, se o relatório aceitar ficar atrasado até juntar as vendas.

(b) Reservar as filas A a F para a bilheteria e o resto para o site. Cada canal decide sozinho dentro das suas filas.

(c) Na noite de casa quase cheia. A bilheteria recusa quem chega enquanto há lugares no site, ou o contrário. Um conserto comum é devolver as cotas ao bolo duas horas antes do espetáculo, o que exige uma conversa, uma vez só. Numa terça vazia, ninguém nota nada.
:::

::: exercicio 3. A esteira de verdade
Uma equipe tem uma esteira de 30 minutos e 12 mudanças por dia de 480 minutos, com chegada ao acaso. (a) Qual é a ocupação e a espera média? (b) A equipe pode reduzir a esteira para 24 minutos ou comprar uma segunda, igual, que divide as mudanças meio a meio. Compare a espera. (c) Alguém propõe separar o sistema em dois, cada um com sua esteira de 30 minutos e metade das mudanças. Que diferença há em relação à segunda esteira?
:::

::: solucao
(a) $\rho = 12 \times 30/480 = 0{,}75$. $E(W) = 0{,}75 \times 30/(2 \times 0{,}25) = 45$ minutos.

(b) Com 24 minutos: $\rho = 0{,}6$ e $E(W) = 0{,}6 \times 24/(2 \times 0{,}4) = 18$ minutos. Com duas esteiras, cada uma recebe 6: $\rho = 0{,}375$ e $E(W) = 0{,}375 \times 30/(2 \times 0{,}625) = 9$ minutos. A segunda esteira ganha na espera. Do começo ao fim, porém, são 18 + 24 = 42 minutos contra 9 + 30 = 39: quase um empate, e o preço decide. As duas esteiras paralelas ainda exigem cuidado com mudanças que só quebram quando se encontram.

(c) Na fila, nenhuma: a conta é igual. A diferença está no resto. A separação corta a transação e acrescenta operação para obter o que uma segunda máquina de testes daria. Se a esteira é a única dor, separar é um jeito caro de comprar uma máquina.
:::

::: exercicio 4. O lote e a raiva
Uma empresa usa lotes de 10 e tem 8% de falhas por mudança. (a) Quantas corridas por mudança, pela fórmula desta aula? (b) Qual é o melhor lote? (c) A diretora propõe punir quem faz o lote falhar. O que você responde?
:::

::: solucao
(a) $1/10 + 1 - 0{,}92^{10} = 0{,}1 + 1 - 0{,}434 = 0{,}666$.

(b) Perto de $1/\sqrt{0{,}08} \approx 3{,}5$. Testando: $b = 3$ dá 0,555; $b = 4$ dá 0,534; $b = 5$ dá 0,541. O melhor é 4.

(c) Com lotes de 10 e 8% de falhas, 57% dos lotes falham mesmo que todos trabalhem bem. Punir o resultado de uma conta ensina a esconder mudanças ou a juntá-las em pacotes maiores, que falham mais. O que reduz a falha é testar antes de embarcar e fazer mudanças pequenas. Se a diretora quer um número para acompanhar, o tempo entre a falha e o conserto diz mais sobre a equipe do que a falha.
:::

::: exercicio 5. Voltar ou não
Uma empresa separou cobrança e assinaturas há dois anos. Nos últimos três meses: 90 mudanças, 27 delas nos dois serviços; cada combinação custa 4 horas; operar o serviço a mais custa 25 horas por mês; a equipe de assinaturas publica sozinha e estima poupar 40 horas por mês de espera. Juntar custaria 400 horas. (a) Em quantos meses a volta se paga? (b) Que número você conferiria antes de decidir? (c) Dê um remédio mais barato que juntar.
:::

::: solucao
(a) São 30 mudanças por mês, com $q = 0{,}3$. O ganho é $0{,}3 \times 30 \times 4 + 25 - 40 = 21$ horas por mês. $400/21 \approx 19$ meses.

(b) As 40 horas de espera, porque são uma estimativa de quem se beneficia, e a decisão depende dela. Com 20 horas, o ganho sobe para 41 e a volta se paga em menos de dez meses. Com 65 horas, o ganho é negativo, e a volta nunca se paga.

(c) Olhar as 27 mudanças conjuntas. Se 20 delas mexem na mesma regra, por exemplo o cálculo do desconto, mover **essa regra** para um lado só derruba $q$ sem juntar nada. A fronteira pode estar no lugar errado, e não ser um erro existir.
:::

::: exercicio 6. Prove com um lugar a mais
Generalize o teorema das cotas para $k$ lugares. (a) Mostre que cotas $a_1, \dots, a_k$, com soma até $S$, mantêm o saldo sem ficar negativo. (b) Qual é o maior pedido que com certeza é aceito em **algum** lugar no começo do dia? (c) Se as cotas são iguais, o que acontece com esse pedido quando $k$ cresce, e o que isso diz sobre dividir um item escasso?
:::

::: solucao
(a) O lugar $i$ entrega no máximo $a_i$. O total é no máximo $\sum a_i \le S$.

(b) O maior $a_i$. Um pedido maior que todas as cotas é recusado em qualquer lugar.

(c) Com cotas iguais, ele é $S/k$. Cinco pães em cinco lugares: ninguém pode levar dois. Quanto mais lugares, menor o maior pedido possível, com a mesma quantidade na prateleira. Itens escassos perdem mais ao serem divididos. Quando $S/k$ é muito maior que o pedido típico, a perda some, e a cota vira uma boa ideia.
:::

::: exercicio 7. Qualificação: a cooperativa de saúde
A Cooperativa Vale do Capim, fictícia, tem um sistema em uma peça só para agenda, prontuário e faturamento de oito clínicas. São nove pessoas na tecnologia, em duas equipes. O conselho pediu um parecer sobre separar o sistema em três serviços. Os dados do ano:

- A espera média antes da esteira é de 55 minutos. A corrida leva 45 minutos, e 30 deles são um único conjunto de testes de tela.
- Houve oito quedas: cinco depois de publicações, duas do banco e uma por falta de memória, causada por um relatório de faturamento.
- De 60 mudanças, 9 mexeram em mais de um dos três assuntos. Sete dessas 9 envolvem agenda e faturamento.
- A regra "não faturar consulta sem registro no prontuário" é exigida pelos convênios.
- Uma auditoria apontou que as nove pessoas da tecnologia conseguem ler prontuários.
- A equipe do faturamento escreveu ao conselho, sem copiar a outra, dizendo que o sistema "é um monólito ultrapassado".

Escreva um parecer de até uma página, com o que fazer em 30 dias, em seis meses, e o que fica para depois. Há mais de uma resposta defensável.
:::

::: solucao
**O que os dados dizem.** São cinco problemas diferentes com o mesmo apelido. A espera vem de um conjunto de testes. As quedas vêm de publicações. A memória vem de um relatório. O acesso ao prontuário é uma questão de permissão e de lei. A carta é uma questão de relação entre equipes.

**Em 30 dias, em qualquer resposta.** Restringir a leitura dos prontuários, porque há pessoas expostas agora e nenhuma arquitetura nova é necessária para isso: permissões no banco, acesso com registro e motivo. Rodar o relatório de faturamento em uma cópia à parte. Medir e encurtar a volta à versão anterior. Tirar da esteira de cada mudança o conjunto de testes de 30 minutos e rodá-lo em paralelo ou em horários fixos.

**Resposta A: ficar com uma peça.** Depois dos 30 dias, a corrida cai para perto de 15 minutos. A espera, que hoje é de 55, cairia para perto de 2, pela fórmula desta aula. Na vida real cai menos, porque as mudanças se amontoam, e ainda assim muda o dia das duas equipes. A regra dos convênios continua protegida por uma transação. Rever em seis meses, com a espera e as quedas na mão.

**Resposta B: separar o prontuário.** Não pela velocidade, e sim pelo dado. Só 2 das 60 mudanças envolvem prontuário junto com outro assunto (são 9 conjuntas, menos as 7 de agenda e faturamento). A fronteira é boa. O preço é a regra dos convênios: faturar passa a exigir uma consulta ao serviço de prontuários, e é preciso decidir o que acontece quando ele não responde. "Segurar o faturamento e tentar de novo" é aceitável, porque ninguém deixa de ser atendido.

**O que não se defende.** Separar agenda e faturamento, que mudam juntos em 7 de 9 vezes. Ou separar os três de uma vez para resolver uma espera que vem de um conjunto de testes.

**A carta.** Não responda com arquitetura. Junte as duas equipes para ler os mesmos dados e pergunte à do faturamento o que ela tentou publicar e não conseguiu. O parecer registra a dor, "publicar leva quase duas horas", e não a acusação.

**Critérios de correção (10 pontos).** Trata a exposição dos prontuários como urgente e separada da decisão (2). Liga a espera ao conjunto de testes (2). Lê as 9 mudanças por par, e não só o total (1). Percebe o que acontece com a regra dos convênios em cada resposta (2). Isola o relatório sem separar o sistema (1). Define sinal e data de revisão (1). Trata a carta como sinal de relação, sem expor ninguém (1). Quem escreve "microsserviços são melhores para equipes" ou "monólito é mais simples" sem usar os dados perde metade.
:::

## Um projeto de pesquisa que cabe em quatro meses
**Pergunta.** Em sistemas abertos de uma peça só, que parte da demora entre a mudança pronta e a mudança no ar vem da espera pela esteira, e que parte vem de outras causas?

**Método.** Escolha dez projetos abertos com uma entrega única e histórico público de esteira. Para 200 mudanças de cada um, registre quatro horários: última alteração do código, aprovação, começo da corrida, publicação. Separe a demora em revisão, espera, corrida e decisão de publicar.

**Medidas.** A mediana de cada parcela e a distância entre os extremos. A ocupação da esteira por hora do dia. A diferença entre a espera observada e a que a fórmula desta aula prevê.

**Ameaças.** Projetos abertos têm gente voluntária e fusos diferentes, e a revisão pode dominar por esse motivo. O horário de aprovação nem sempre é o da decisão. Projetos com histórico completo são mais organizados que a média. A fórmula supõe chegadas ao acaso; confira antes de culpá-la.

**O que mudaria a prática.** Se a espera pela esteira for uma fração pequena, o argumento mais comum para separar estaria mirando a parcela errada. Se for a maior, a primeira despesa a propor é uma esteira melhor.

# lembrar
## O debate de hoje, sem torcida
Três posições dividem quem pensa sobre o assunto, e cada uma apoia-se em algo real.

**Comece junto e separe se precisar.** Apoia-se na dificuldade de acertar fronteiras cedo. A fraqueza é a evidência: o próprio Fowler chamou de provisório o que tinha para mostrar [@fowler2015].

**Comece com poucas peças separadas.** Apoia-se em uma observação sobre gente: sem parede, as partes se grudam [@tilkov2015]. A fraqueza é exigir conhecimento do assunto que quase ninguém tem no primeiro dia.

**Escreva junto e decida depois como publicar.** Algumas ferramentas recentes prometem que o mesmo código rode como uma peça ou como várias. A promessa está descrita em [aula:micro] e em [aula:modular]. A dúvida que esta aula acrescenta vem do primeiro teorema. Se duas partes dividem uma regra sobre algo que acaba, nenhuma ferramenta torna indiferente o lugar em que elas rodam. A distância volta como espera ou como promessa mais fraca.

As três concordam em um ponto pouco citado: **o que torna barato mudar de ideia é a fronteira interna**. Quem a tem pode ficar, sair ou voltar. O valor de adiar uma decisão reversível está em [aula:reversivel].

## O que está em aberto
::: aberto Quanto uma peça só limita o número de pessoas?
Os dados do Facebook mostram produção por pessoa estável com vinte vezes mais gente [@savor2016, p. 5]. São de uma empresa, com ferramentas que poucas têm, e a medida é linha de código. Não encontramos, nesta busca, um estudo que compare várias organizações com a mesma medida. **Como investigar:** acompanhar de dez a vinte equipes que crescem, medindo a espera antes da esteira e o tempo até a primeira mudança de quem chega. **Ameaça:** quem sofre muito separa, e some da amostra. Os que restam parecem prova de que ficar junto funciona.
:::

::: aberto Quantas das regras de um sistema real obrigam a conversar?
No teste estudado por Bailis e colegas, dez de doze regras dispensavam conversa [@bailis2014, p. 2]. É um teste de laboratório, desenhado para medir bancos. Falta saber a proporção em sistemas de clínicas, escolas e lojas, em que muitas regras moram na cabeça das pessoas ou em telas. **Como investigar:** entrevistar quem opera cinco sistemas, escrever as regras em frases e classificar cada uma com a tabela de [@bailis2014, p. 7]. **O que mudaria a conclusão desta aula:** se quase nenhuma exigisse conversa, o presente da transação valeria menos do que dissemos.
:::

::: aberto O que acontece com quem volta, dois anos depois?
A revisão de Su e colegas achou quatro casos, todos contados por quem decidiu [@su2023, p. 2]. Ninguém mostra a espera, as quedas e a satisfação das pessoas antes e depois da volta. **Como investigar:** entrevistar, em cada caso, alguém que discordou da decisão e alguém que atende as pessoas que usam o sistema. **Ameaça:** quem discordou talvez tenha saído da empresa, e esse já é um dado.
:::

## O que levar desta aula
**Monólito é um número de entregas.** Bagunça, lentidão e código antigo são outros assuntos.

**Uma peça só dá três presentes:** verdade comum, mudança inteira, história única. Liste os três antes de trocá-los.

**Regras sobre o que acaba querem morar juntas.** Pão, assento, saldo, vaga. Sem conversa, a promessa quebra. Com cotas, perde-se venda.

**A fila não avisa.** Com a esteira 83% ocupada, a espera já passa de uma hora e meia.

**Encurte a esteira antes de dividir o sistema.** Depois tente o lote. Depois converse sobre separar.

**A segunda cópia protege da máquina. A volta rápida protege da equipe.** Olhe o que caiu antes de escolher.

**A mesma peça pode ter dois papéis.** O relatório pesado não precisa morar ao lado do site.

**Escreva o sinal que reabre a decisão,** com um número, um prazo e o nome de quem olha.
