# ideia
## O nome veio dos sistemas operacionais, e a palavra importante é "tolerar"
Um laboratório que encaixa aparelhos e o sistema dentro de um telefone parecem assuntos distantes. A ideia de arquitetura é a mesma, e o sistema operacional a estudou primeiro, com medida.

Todo sistema operacional tem uma parte que roda com poder total sobre a máquina. Essa parte é o **núcleo**. Quem está dentro dela pode ler qualquer memória e travar tudo. Quem está fora só alcança o que lhe deram. A pergunta de projeto é: o que precisa morar lá dentro?

Jochen Liedtke deu em 1995 a resposta que ficou conhecida como **princípio da minimalidade**: um conceito só é tolerado dentro do núcleo se tirá-lo de lá, permitindo versões concorrentes do lado de fora, impedisse o sistema de cumprir o que precisa [@liedtke1995, p. 2]. Ele escreveu "tolerado". A posição normal de qualquer função é do lado de fora, e quem quer entrar precisa se justificar. O critério usado é a função, e não o desempenho.

::: definicao Microkernel, nesta aula
Um núcleo que contém só o que é obrigatório e igual para todos, e um **contrato** por onde as variações se ligam a ele. As variações não conhecem umas às outras, e o núcleo não conhece nenhuma pelo nome.
:::

A definição é da aula e serve aos dois mundos. Aplicada ao caso: gravar o exame fica dentro; saber que a marca B escreve ao contrário fica fora.

## A história começa em 1970, com um núcleo feito para ser estendido
Per Brinch Hansen e colegas construíram na Dinamarca o sistema do RC 4000. O incômodo deles era que cada sistema operacional vinha preso a um modo de uso, e trocá-lo era quase impossível, porque todo o resto dependia das convenções dele. A saída foi inverter o problema. A tarefa principal deixou de ser atender necessidades específicas e passou a ser oferecer um **núcleo que pudesse ser estendido** com sistemas novos, de modo ordenado [@brinchhansen1970, p. 2].

O resultado lista três propriedades que qualquer produto com plug-ins gostaria de anunciar: sistemas novos entram sem modificar o núcleo, podem ser trocados com a máquina funcionando, e programas rodam sob sistemas diferentes desde que haja acordo sobre a conversa entre eles [@brinchhansen1970, p. 9]. A palavra microkernel ainda não existia. Liedtke registra que ela apareceu bem depois da coisa [@liedtke1995, p. 1].

Nos anos 80, o Mach levou a ideia para o Unix e a tornou famosa, com os problemas de desempenho que a próxima parte conta. Nos anos 90, a família L4 mostrou que o problema era a construção. Hoje, segundo Gernot Heiser e Kevin Elphinstone, versões do L4 estão em modems de celular e no processador de segurança dos aparelhos da Apple, com distribuição na casa dos bilhões [@heiser2016, p. 3].

## Do sistema para o produto: a mesma forma, outra proteção
A passagem para programas comuns tem um texto de base que não fala de núcleo. Em 1979, David Parnas tratou a extensão como um caso de projetar para a mudança. O caminho dele passa por identificar o **subconjunto mínimo** que já é útil e as **extensões mínimas** sobre ele, com atenção a que parte usa qual [@parnas1979]. Troque os nomes e você tem núcleo e plug-ins.

Dorian Birsan descreveu em 2005 a virada seguinte. O plug-in nasceu como um acréscimo a uma aplicação pronta. Em algumas arquiteturas, virou o material de que a aplicação inteira é feita [@birsan2005]. O Eclipse, ferramenta de programação, é o exemplo clássico: um pequeno gerenciador e um conjunto de plug-ins, em que até as partes centrais são plug-ins [@bolour2003].

Só que uma peça se perdeu no caminho. O que torna um microkernel de sistema operacional **seguro** é a separação de memória imposta pelo processador. A maioria dos produtos com plug-ins copiou o desenho e deixou a proteção para trás: a peça de terceiros roda dentro do mesmo programa, com os mesmos poderes.

| | Microkernel de sistema operacional | Produto com plug-ins |
|---|---|---|
| O que é comum | Memória, atividades, mensagens | Regras do produto, gravação, registro de falhas |
| O que varia | Arquivos, rede, aparelhos | Marcas, formatos, telas, cálculos |
| Quem impõe a fronteira | O processador | Em geral, só a boa vontade |
| Se a peça trava | Cai a peça | Muitas vezes, cai o produto |
| Custo da fronteira | Troca de contexto a cada conversa | Quase nenhum, se tudo roda junto |

A tabela é o mapa desta aula. As duas últimas linhas são o preço uma da outra, e quase todo caso adiante é alguém que quis uma sem pagar a outra.

## O que o núcleo recusa saber
A sexta linha da folha diz que o núcleo não conhece marca nenhuma. Em sistemas operacionais, isso se chama separar **mecanismo** de **política**: o núcleo oferece um jeito de fazer, e alguém de fora decide o que fazer.

Nem os especialistas conseguem pureza. Heiser e Elphinstone admitem que nenhum projetista de L4 afirma ter um microkernel puro. Todos deixaram dentro do núcleo uma decisão sobre quem usa o processador primeiro, porque ninguém achou um mecanismo geral e barato para tirá-la [@heiser2016, p. 6]. Depois de vinte anos, eles chamam isso de a última grande política que resta lá dentro [@heiser2016, p. 26].

Isso é um consolo e um método. Quando uma decisão específica ficar no seu núcleo, escreva que ela ficou, por quê e o que permitiria tirá-la.

## O tamanho que a extensão tinha no começo
Vale ver o RC 4000 por dentro, porque ele desfaz a ideia de que estender exige muito. O núcleo ocupava 4.800 palavras de memória, das quais só 2.400 eram as operações básicas. O resto cuidava de aparelhos e descrições. O sistema operacional de base, que rodava por cima como uma extensão qualquer, tinha 1.400 [@brinchhansen1970, p. 10].

Os processos conversavam por quatro operações: mandar mensagem, esperar resposta, esperar mensagem e mandar resposta. Cada uma levava cerca de meio milissegundo, em uma máquina que gastava quatro **micro**ssegundos por instrução [@brinchhansen1970, p. 9-10]. Uma conversa completa consumia o tempo de centenas de instruções. O pedágio nasceu junto com a ideia, e o artigo de apresentação já trazia a medida.

O detalhe mais atual é a justificativa. Brinch Hansen explica que travas simples não eram suficientes em um ambiente em que alguns processos podem se revelar caixas-pretas com defeito [@brinchhansen1970, p. 3]. A mensagem foi escolhida porque **não se confia** em quem está do outro lado. É a mesma pergunta que separa o plug-in da casa do plug-in de terceiros.

## Vizinhos que se confundem
| Vizinho | O que tem em comum | O que é diferente |
|---|---|---|
| Biblioteca | Código de terceiros com interface | O programa chama a biblioteca; o plug-in é chamado pelo programa |
| Camadas | Fronteiras fixas | A camada de cima depende da de baixo; plug-ins são irmãos; veja [aula:camadas] |
| Portas e adaptadores | O centro define o contrato | O objetivo é proteger a regra; no microkernel, é aceitar o que ainda não existe; veja [aula:hexagonal] |
| Monólito modular | Um programa só, com partes | As partes são conhecidas e do mesmo time; veja [aula:modular] |
| Configuração | Muda o comportamento sem mexer no centro | Escolhe entre opções previstas; o plug-in traz uma não prevista |

A última linha separa mais casos do que parece. Se todas as variações cabem em uma lista de opções que você já conhece, um arquivo de configuração resolve com menos risco. O estilo se paga quando a próxima variação é uma surpresa.

::: limite O que esta aula leu e o que não leu
Os artigos de Brinch Hansen, Liedtke, Härtig, Heiser, Klein e Biggs foram lidos em cópias oferecidas pelos autores ou pelas universidades deles. O artigo original do Mach não foi lido, e o que se diz dele vem de quem o mediu. Os livros pagos que catalogam o microkernel como estilo de arquitetura também não foram abertos: a aula não os resume.
:::

# imagine
## A furadeira acerta no encaixe e esconde o motor queimado
**Onde acerta.** O tamanho do encaixe foi decidido uma vez e vale para brocas que ainda não foram inventadas. O fabricante da broca não pede licença ao do motor. É isso que um contrato de extensão compra.

**Onde engana.** Uma broca ruim quebra sozinha. Um plug-in ruim, dentro do mesmo programa, é uma broca que consegue mexer na fiação do motor. A furadeira tem a separação de graça, porque aço não atravessa aço. Em software, a separação precisa ser construída, e custa.

**O que esconde.** Só se usa uma broca por vez. Em um produto, vinte plug-ins ficam ligados juntos, e dois deles podem querer a mesma coisa. A analogia não tem nada a dizer sobre a briga entre a lixa e a escova, e essa briga é uma das maiores fontes de defeito medidas em sistemas reais.

# preveja
## A previsão que dominou uma década: "separar é lento demais"
Toda vez que se propõe tirar uma peça de dentro do programa principal, alguém prevê lentidão. Em sistemas operacionais, a previsão foi levada a sério, medida e refeita. Vale acompanhar, porque o erro dos dois lados é instrutivo.

A fronteira cobra pedágio. Em um sistema tradicional, pedir um serviço custa duas trocas de modo: entrar no núcleo e sair. Com o serviço em um programa separado, são quatro trocas de modo e duas de contexto [@biggs2018, p. 2].

```svg alt="À esquerda, um programa chama o núcleo e recebe a resposta, com duas travessias da fronteira. À direita, o pedido passa pelo núcleo até o serviço de arquivos e volta, com quatro travessias" legenda="Conte as linhas que cruzam o tracejado. Separar o serviço de arquivos dobra as travessias. Em troca, uma falha dele deixa de alcançar o núcleo."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><text x="94" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">núcleo único</text><text x="294" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">microkernel</text><path d="M190 10V262" stroke="#475569" stroke-width="1.5"/><path d="M10 150H390" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><rect x="44" y="46" width="100" height="44" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="94" y="73" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Programa</text><rect x="20" y="186" width="148" height="56" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="94" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Núcleo</text><text x="94" y="231" font-size="15" text-anchor="middle" fill="#a9b7c6">com arquivos</text><path d="M80 90V184" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-0s" repeatCount="indefinite" path="M80 90V184"/></circle><path d="M108 184V92" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-1.5s" repeatCount="indefinite" path="M108 184V92"/></circle><rect x="202" y="46" width="88" height="44" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="246" y="73" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Programa</text><rect x="302" y="46" width="86" height="44" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="345" y="73" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Arquivos</text><rect x="212" y="186" width="168" height="56" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="296" y="210" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Núcleo</text><text x="296" y="231" font-size="15" text-anchor="middle" fill="#a9b7c6">leva mensagens</text><path d="M234 90V184" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-0s" repeatCount="indefinite" path="M234 90V184"/></circle><path d="M330 184V92" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-0.7s" repeatCount="indefinite" path="M330 184V92"/></circle><path d="M356 90V184" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-1.4s" repeatCount="indefinite" path="M356 90V184"/></circle><path d="M260 184V92" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-2.1s" repeatCount="indefinite" path="M260 184V92"/></circle><text x="94" y="276" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">2 travessias</text><text x="296" y="276" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">4 travessias</text><text x="200" y="302" font-size="15" text-anchor="middle" fill="#fb8b8b">tracejado: fronteira de proteção</text></svg>
```

Os primeiros números deram razão aos pessimistas. J. Bradley Chen e Brian Bershad compararam em 1993 o Ultrix, tradicional, com o Mach acompanhado de um servidor Unix. Para o mesmo trabalho, o sistema com microkernel executava bem mais instruções de sistema, e cada instrução saía mais cara em acesso à memória [@chen1993].

A conclusão que muita gente tirou foi "microkernels são lentos". Liedtke fez a pergunta que faltava: lentos por causa **da ideia** ou por causa **deste núcleo**? Ele reexaminou os dados do próprio Chen e Bershad. A diferença vinha quase toda de faltas de cache causadas pelo sistema, e o que restava como suspeito era o Mach, que ocupava cache demais [@liedtke1995, p. 8-9].

## O experimento que separou a ideia da obra
Uma medição isolada mostrou o tamanho do desperdício. Em um processador 486, entrar e sair do núcleo custava no mínimo 107 ciclos. O Mach gastava 900. O L3, do próprio Liedtke, ficava entre 123 e 180 [@liedtke1995, p. 5]. Uma mensagem simples entre programas custava 5.750 ciclos no Mach e 250 no L3, na mesma máquina: 23 vezes menos [@liedtke1995, p. 7].

Faltava ver isso em um sistema inteiro. Em 1997, um grupo de Dresden, com Liedtke entre os autores, pôs o **mesmo Linux** sobre dois núcleos diferentes e comparou com o Linux comum. Um teste de carga com muitos usuários deu este resultado.

```svg alt="Barras de vazão: Linux comum 100%, Linux sobre L4 95%, sobre Mach dentro do núcleo 73%, sobre Mach separado 62%" legenda="Compare a segunda barra com a terceira. O núcleo bem construído, com proteção, venceu o outro mesmo sem proteção. Dados de Härtig e outros (1997), em um Pentium de 133 MHz; desenho da aula."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">vazão máxima, em % do original</text><text x="14" y="54" font-size="15" text-anchor="start" fill="#e6edf3">Linux comum</text><rect x="14" y="62" width="310" height="20" fill="#6aaeff"/><text x="332" y="78" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">100%</text><text x="14" y="110" font-size="15" text-anchor="start" fill="#e6edf3">Linux sobre L4</text><rect x="14" y="118" width="294.5" height="20" fill="#34d399"/><text x="316.5" y="134" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">95%</text><text x="14" y="166" font-size="15" text-anchor="start" fill="#e6edf3">sobre Mach, dentro</text><text x="386" y="166" font-size="15" text-anchor="end" fill="#a9b7c6">sem proteção</text><rect x="14" y="174" width="226.3" height="20" fill="#facc15"/><text x="248.3" y="190" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">73%</text><text x="14" y="222" font-size="15" text-anchor="start" fill="#e6edf3">sobre Mach, separado</text><rect x="14" y="230" width="192.2" height="20" fill="#fb8b8b"/><text x="214.2" y="246" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">62%</text></svg>
```

O Linux sobre L4 chegou a 95% da vazão do original. Sobre o Mach, a 62%, e a 73% quando o servidor foi posto dentro do núcleo para ganhar tempo [@hartig1997]. Leia o último número com calma. **Abrir mão da proteção rendeu menos do que trocar o núcleo ruim pelo bom.**

Nas operações miúdas o preço continua visível. A chamada mais curta do sistema custou 223 ciclos no Linux comum, 526 sobre L4 e 14.710 sobre Mach em modo separado [@hartig1997]. Um programa que só fizesse isso ficaria 2,4 vezes mais lento mesmo no melhor caso. Programas de verdade fazem outras coisas entre uma chamada e outra.

::: exemplo Refaça a previsão com a sua conta
A pergunta certa nunca é "quanto custa atravessar a fronteira?". É "quanto custa atravessar, **vezes** quantas atravessadas?". No laboratório, são 200 exames por dia. Se cada conversa com um plug-in isolado custasse dez milésimos de segundo a mais, o dia inteiro perderia dois segundos. A objeção de desempenho estaria medindo a coisa errada.
:::

## Um erro que uma folha de papel teria evitado
O grupo de Dresden deixou no artigo uma confissão rara e útil. A primeira versão do Linux sobre L4 imitava o Linux original: mapeava a memória de cada programa dentro do servidor, para que o processador fizesse as traduções sozinho. Parecia mais rápido, por usar a máquina em vez de cálculo.

O desenho obrigou a replicar o servidor, trouxe sincronização difícil e ficou **lento**: a chamada mais curta levava 18 microssegundos, contra 4 na versão que o substituiu. Os autores escrevem que uma análise, feita antes de programar, teria mostrado que a primeira opção não podia ganhar [@hartig1997]. A conta tinha dois números: uns 25 ciclos por tradução feita pela máquina, naquela situação, contra 11 a 30 por tradução em software.

A lição serve para previsões de arquitetura em geral. Copiar o mecanismo de um sistema para outro, com fronteiras em lugares diferentes, leva junto o custo e deixa para trás o motivo.

## Quem pagou caro por prever o contrário
O otimismo também tem a sua conta. Nos anos 90, a IBM tentou construir sobre um núcleo derivado do Mach um sistema com várias "personalidades": cada uma imitaria um sistema operacional diferente, lado a lado. O projeto, chamado Workplace OS, é citado por Biggs e colegas como um fracasso de 2 bilhões de dólares [@biggs2018, p. 2]. Não lemos o estudo de caso original, e a cifra vem dessa citação.

O caso cabe nesta parte porque a previsão era parecida com a de muita plataforma interna: um núcleo neutro, em que qualquer coisa se encaixa. Um núcleo neutro demais empurra para cada peça o trabalho de ser um produto inteiro. A pergunta que faltou é a do início da aula, feita ao contrário: o que é **comum de verdade** a todas as variações? Se a resposta for "quase nada", não há núcleo, há um conjunto de produtos dividindo o mesmo prédio.

## Outras duas previsões que falham
**"É só um plug-in, não derruba nada."** A próxima parte faz a conta. Com cinquenta peças de boa qualidade dentro do mesmo programa, a queda geral deixa de ser raridade.

**"Se passou no teste do contrato, funciona com os outros."** O contrato fala da conversa entre a peça e o núcleo. Ele costuma calar sobre a conversa que não deveria existir, a das peças entre si.

# rodar
## Quanto da máquina vai embora no pedágio
A conta do pedágio cabe em uma linha: a parte do processador gasta atravessando a fronteira é o número de idas e voltas por segundo, vezes o custo de cada uma, dividido pela velocidade.

$$ \text{parte} = \frac{f \cdot c}{F} $$

O programa usa dois custos de ida e volta calculados com a tabela de Liedtke, o dobro do valor de ida: 500 ciclos para o L3 e 11.500 para o Mach. As frequências são médias medidas pela Huawei em aparelhos com o microkernel HongMeng: 600 trocas por segundo em roteadores, 7 mil em carros e 41 mil em telefones [@chen2024, p. 467]. A velocidade de 2 GHz é uma escolha da aula, e juntar números de épocas diferentes serve para dar ordem de grandeza.

```python rodar
RELOGIO = 2_000_000_000
ritmos = [("roteador", 600), ("carro", 7_000), ("telefone", 41_000)]
custos = [("L3", 500), ("Mach", 11_500)]

for aparelho, trocas in ritmos:
    print(f"{aparelho:9}", end="")
    for nucleo, ciclos in custos:
        parte = 100 * trocas * ciclos / RELOGIO
        print(f"  {nucleo}: {parte:6.3f}%", end="")
    print()
```

Em um roteador, até o núcleo ruim passa despercebido. Em um telefone, ele comeria quase um quarto da máquina, e o bom ficaria em torno de 1%. A mesma arquitetura é barata ou cara conforme a **frequência** da conversa. Por isso a discussão "microkernel é lento?" não termina: as pessoas estão pensando em aparelhos diferentes.

A equipe do HongMeng acrescenta uma surpresa de quem levou isso para dezenas de milhões de aparelhos. Mesmo com a troca de mensagens muito rápida, sobrou custo em dois lugares que ninguém media. Peças separadas guardavam **cópias do mesmo estado**, e o acesso a objetos protegidos exigia pedidos demais [@chen2024, p. 466-468]. A saída deles foi juntar de novo as peças que conversavam o tempo todo, em aparelhos que pedem desempenho, e mantê-las separadas onde a segurança manda.

## O que a cerca do núcleo compra
Na segunda-feira às 8h, o plug-in C falhou e os exames de A e B seguiram. Na primeira versão, o lote parava. Compare as duas versões com uma conta.

::: teorema A cerca troca o "e" pelo "cada um"
Suponha $n$ plug-ins, cada um com probabilidade $p$ de falhar em um dia, de modo independente. Sem isolamento, o produto só funciona se nenhum falhar, o que tem probabilidade $(1-p)^n$. Com isolamento perfeito, a fração esperada do trabalho perdida é $p$, para qualquer $n$, se o trabalho se divide por igual.
:::

::: demonstracao
Sem isolamento, uma falha qualquer derruba tudo. O dia é inteiro quando os $n$ eventos "não falhou" ocorrem juntos, e a independência dá o produto $(1-p)^n$. Com isolamento, o plug-in $i$ perde a sua parte $1/n$ quando falha. A perda esperada é a soma de $n$ termos iguais a $p/n$, que vale $p$.
:::

```python rodar
def dia_inteiro(pecas, falha):
    return (1 - falha) ** pecas


for pecas in (10, 50, 200):
    sem = 100 * dia_inteiro(pecas, 0.001)
    parados = 365 * (1 - sem / 100)
    pares = pecas * (pecas - 1) // 2
    print(f"{pecas:3} peças: {sem:5.1f}% dos dias", end="")
    print(f"  {parados:5.1f} dias com queda  {pares:5} pares")
```

Cada peça falha uma vez em mil dias, o que é muito bom. Com dez, são menos de quatro dias por ano com queda geral. Com duzentas, são sessenta e seis. **A qualidade de cada peça não mudou; mudou quantas dividem o mesmo destino.** Produtos com plug-ins envelhecem assim: ficam instáveis por sucesso.

A última coluna conta os pares de peças. Ela cresce com o quadrado e lembra o que a cerca não resolve. Se duas peças disputam o mesmo recurso, a falha não é de nenhuma delas.

## A causa que atinge todas no mesmo dia
A conta acima supõe que cada peça falha por conta própria. Atualizações, certificados vencidos e viradas de ano não respeitam isso. Acrescente uma causa comum, que em um dia qualquer derruba todas as peças com probabilidade $q$.

::: teorema A cerca não protege da causa comum
Se cada plug-in falha por conta própria com probabilidade $p$ e uma causa comum, independente dessas, derruba todos com probabilidade $q$, a perda esperada **com** isolamento perfeito é $p + q - pq$, para qualquer $n$. Sem isolamento, a chance de um dia inteiro é $(1-q)(1-p)^n$.
:::

::: demonstracao
Com isolamento, a peça $i$ funciona quando a causa comum não ocorre e ela não falha sozinha, o que tem probabilidade $(1-q)(1-p)$. A sua perda esperada é o complemento, $p + q - pq$, vezes a parte $1/n$. A soma das $n$ parcelas iguais é $p + q - pq$. Sem isolamento, o dia é inteiro quando a causa comum e as $n$ falhas próprias deixam de ocorrer, e a independência dá o produto.
:::

Com 50 peças, $p = 0{,}001$ e $q = 0{,}002$, o produto sem cerca teria uns 18 ou 19 dias com queda por ano. Com cerca, a perda esperada é de 0,3% do trabalho. A cerca continua valendo muito. Só que **dois terços do que sobra vêm da causa comum**, e nenhum muro entre as peças mexe nela. O remédio é outro: não entregar a mesma novidade a todas no mesmo dia. É a razão da entrega em etapas, que volta no caso de 2024.

## Três cercas, da cortina ao muro
"Cercar a chamada" pode querer dizer coisas muito diferentes.

| Cerca | Segura | Não segura | Preço |
|---|---|---|---|
| Tratar o erro e seguir | Uma recusa, como a vírgula do aparelho C | Travamento, memória esgotada, dado alheio lido | Quase zero |
| Processo separado, com prazo | Travamento e queda da peça | Peça que manda um valor errado e bem formado | Uma conversa entre programas, e alguém para reiniciar |
| Processo separado e com poderes mínimos | Também leitura e escrita indevidas | O dano que cabe dentro dos poderes dados | Projetar cada permissão |

O laboratório usa a primeira, e a primeira passada já avisa que ela não serve para peças de terceiros. Repare na coluna do meio: nenhuma cerca segura um **erro plausível**. Se o plug-in B trocar amostra e valor de um jeito que ainda pareça válido, os dois campos chegam certos na forma e errados no sentido. Contra isso só há conferência de conteúdo, como faixa possível de cada exame e amostras de controle.

O Visual Studio Code mostra a segunda linha em um produto que muita gente usa. As extensões rodam em um hospedeiro próprio, e a documentação diz o que ele impede: que uma extensão atrase a abertura, trave as operações da tela ou altere a interface [@vscode2026]. É também uma lista do que extensões costumavam fazer.

## Três milhões de defeitos de propósito
Quanto confiar na terceira cerca? Um grupo da Vrije Universiteit, de Amsterdã, mediu no MINIX 3, o sistema que ele próprio criou. Jorrit Herder e colegas estragaram de propósito o código de drivers de rede em funcionamento: trocaram um bit, um endereço, uma comparação. No teste principal, foram 3,2 milhões de defeitos em quatro montagens. Os drivers caíram 24.883 vezes, e nenhuma queda passou para o resto do sistema de modo que se notasse [@herder2009, p. 8].

O número bonito esconde a parte mais útil. Ele é do teste **final**, depois de várias rodadas de conserto. As rodadas anteriores acharam uma dúzia de defeitos na própria cerca. Dois ensinam a qualquer produto. O serviço central ficava preso esperando a resposta de um driver mudo, e toda conversa com peça não confiável passou a ser sem espera. E uma permissão dada por engano deixava um driver copiar qualquer memória, o que corrompeu o serviço de rede [@herder2009, p. 9].

Os autores tiram a lição: alguns defeitos raros só apareceram depois de **milhões** de tentativas, enquanto trabalhos anteriores paravam em poucos milhares [@herder2009, p. 9]. Também contam dois limites. Uma placa de rede às vezes ficava em um estado que só o reinício da máquina resolvia, e outra congelava o computador inteiro com um comando permitido. A cerca de software não alcança o defeito do aparelho.

Para o laboratório, vira um hábito barato. Antes de confiar na cerca, estrague a peça de propósito: linha cortada ao meio, resposta que nunca vem, memória que cresce sem parar. Se ninguém nunca viu a cerca segurar, ela é uma suposição.

## O mesmo produto pode ter três cercas ao mesmo tempo
Escolher uma cerca para todas as peças é uma decisão grosseira. O HongMeng usa três classes de isolamento e mede o preço de cada uma, em ciclos de ida e volta, na mesma placa [@chen2024, p. 471].

| Conversa entre | Ciclos | Quem fica nessa classe |
|---|---|---|
| Peças dentro do núcleo, sem isolamento | 18 | Uma só, a que imita as chamadas do Linux |
| Peças no espaço do núcleo, com domínios separados | 752 | Serviços maduros, verificados e muito chamados |
| Peças em programas separados | 1.439 | Código grande, que muda muito, como drivers |

A coluna do meio é uma invenção de compromisso: usa recursos do processador para impedir que uma peça toque na memória da outra, sem o custo inteiro de trocar de programa. Os autores reconhecem que ela abre novas superfícies de ataque, porque passa a confiar no mecanismo de separação.

O critério de quem vai para onde é o que interessa a um produto comum. Eles não perguntaram "é importante?". Perguntaram três coisas: **está madura e verificada? é chamada demais para pagar o preço? muda muito ou tem código demais para conferir?** Uma peça importante e que muda toda semana vai para o lado de fora, justamente por ser importante.

No laboratório, a tabela viraria duas classes. Os tradutores da casa, curtos e estáveis, ficam no mesmo programa, com o erro tratado. O de um fabricante, que chega pronto e fechado, roda separado, com prazo. Escreva a classe na ficha do plug-in, e o que faria a peça mudar de classe.

## O aviso precisa acusar a peça certa
Na primeira versão do laboratório, a tela falava da vírgula, e o problema de desenho era outro. Com muitas peças, a pergunta "quem falhou?" fica difícil por três razões: a falha aparece longe da causa, a peça culpada pode ter terminado bem, e quem aparece na tela é o produto, e não ela.

O núcleo é o único que vê todas as chamadas, então é ele que pode contar a história. Para cada chamada, cinco dados resolvem quase toda investigação: qual peça, em que versão, qual entrada (identificada, e não copiada, se houver dado de paciente), quanto demorou e como terminou. Com isso, duas perguntas ganham resposta em minutos. "Qual peça falha mais desde terça?" "O que mudou na terça?"

Há uma consequência de convivência. Se a pessoa culpa o produto pelo erro de uma peça, a equipe do núcleo recebe chamados que não pode resolver, e responde com má vontade. Mostrar "o tradutor do aparelho C recusou esta linha, versão 1.3" leva o chamado a quem conserta. Diga o nome da peça, e não o da pessoa que a escreveu.

## Religar funciona quando a peça não guarda nada
Isolar dá a chance de reiniciar só o que falhou. No MINIX 3, um serviço de "reencarnação" sobe uma cópia nova de um driver que caiu e pode guardar a imagem do morto para investigação [@tanenbaum2006]. No HongMeng, em área protegida do telefone, um driver volta em centenas de milissegundos, enquanto no desenho tradicional seria preciso reiniciar tudo [@chen2024, p. 477].

Existe uma condição que as duas equipes deixam ver. Os drivers em questão são tratados como **sem estado**: iniciar de novo é suficiente. Para serviços que guardam estado, a equipe do HongMeng diz que falta trabalho, e o deixa para o futuro [@chen2024, p. 477].

::: teorema Quando repetir depois de religar é seguro
Suponha que uma peça caia em um ponto desconhecido do tratamento de um pedido e que o núcleo religue a peça e repita o pedido. O resultado final é igual ao de um tratamento sem queda se o tratamento for **idempotente**: fazê-lo uma vez ou mais de uma deixa o mundo no mesmo estado.
:::

::: demonstracao
Há dois casos. Se a queda ocorreu antes de qualquer efeito, a repetição é a primeira execução efetiva. Se ocorreu depois do efeito, a repetição o aplica de novo, e a idempotência garante o mesmo estado. O caso de efeito parcial reduz-se a esses dois quando o efeito é gravado de uma vez, por inteiro ou nada. Sem essa última condição, a conclusão não vale.
:::

O tradutor de aparelho do laboratório passa no teste sem esforço: lê uma linha e devolve dois campos, sem gravar nada. Quem grava é o núcleo, e ele pode recusar uma amostra repetida. Isso não é coincidência. **Deixar todo efeito duradouro no núcleo** é o que torna as peças descartáveis. Se um dia um plug-in precisar guardar um contador, peça que ele o entregue ao núcleo, como dado, e o receba de volta ao religar. A idempotência em sistemas distribuídos está em [aula:mensagens].

# linhas
## A primeira linha é um contrato de mão dupla
"Todo plug-in entrega ao núcleo dois campos" parece uma regra só. Um contrato de extensão tem duas metades, e elas envelhecem de modos opostos.

A primeira metade é o que a peça **entrega** e o núcleo recebe. A segunda é o que o núcleo **oferece** e a peça usa: a linha lida do aparelho, o relógio, o registro de falhas. Chame de $N_p$ o que a peça precisa do núcleo e de $O_k$ o que o núcleo oferece. Chame de $E_p$ o que a peça sabe entregar e de $X_k$ o que o núcleo exige.

::: teorema Encaixe, e o que cada mudança quebra
A peça $p$ encaixa no núcleo $k$ quando $N_p \subseteq O_k$ e $X_k \subseteq E_p$, com o mesmo significado dos dois lados. Se o núcleo só **acrescenta ofertas**, nenhuma peça que encaixava deixa de encaixar. Se o núcleo **acrescenta exigências**, pode quebrar todas.
:::

::: demonstracao
Seja $k'$ a versão nova. Se $O_k \subseteq O_{k'}$ e $X_{k'} = X_k$, então $N_p \subseteq O_k \subseteq O_{k'}$ e a segunda condição não mudou: o encaixe continua. Se $X_{k'} = X_k \cup \{x\}$ com $x$ novo, qualquer peça escrita antes, com $x \notin E_p$, viola $X_{k'} \subseteq E_p$.
:::

Essa assimetria decide o desafio da primeira passada. A versão 3 do contrato **exige** um campo novo. É do tipo que quebra. Se o mesmo campo fosse opcional, com valor padrão "não informado", ele viraria oferta de escuta, e as peças antigas seguiriam.

Leia agora as linhas da folha com o teorema na mão. "E nada mais", no fim da primeira, fecha uma porta: impede que a peça mande um terceiro campo que alguém comece a usar sem combinar. É antipático e evita o pior tipo de contrato, o que ninguém escreveu.

## Quem confere precisa conferir contra o núcleo que está rodando
A folha diz que o núcleo confere os dois campos. Há um jeito sutil de errar isso, e ele derrubou computadores com Windows em 19 de julho de 2024.

O produto de segurança da CrowdStrike tem uma peça que roda dentro do núcleo do Windows e recebe, com frequência, arquivos de conteúdo com regras novas. O relatório da própria empresa conta a sequência. O **tipo** de regra foi definido com 21 campos de entrada. O código que chamava o interpretador fornecia 20. Os primeiros conteúdos aceitavam qualquer valor no campo 21, e por isso ninguém o lia. Naquele dia, chegou um conteúdo que usava o campo 21. O interpretador foi buscar um valor que não existia, leu fora da área permitida e o sistema caiu [@crowdstrike2024, p. 2].

```svg alt="Duas fileiras de quadrados. A definição tem 21 campos. O núcleo entrega 20, e o último está vazio. Uma seta mostra a regra nova lendo o campo que não existe" legenda="A fileira de cima é o papel. A de baixo é o que acontece. O conferidor olhou para a de cima. Com base no relatório da CrowdStrike (2024), p. 2 e 5."
<svg viewBox="0 0 400 294" font-family="system-ui"><rect width="400" height="294" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">o que a definição promete: 21</text><rect x="16" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="33.6" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="51.2" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="68.8" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="86.4" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="104" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="121.6" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="139.2" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="156.8" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="174.4" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="192" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="209.6" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="227.2" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="244.8" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="262.4" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="280" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="297.6" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="315.2" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="332.8" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="350.4" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="368" y="36" width="14" height="24" rx="3" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="14" y="92" font-size="15" text-anchor="start" fill="#a9b7c6">o conferidor compara aqui e aprova</text><text x="14" y="134" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">o que o núcleo entrega: 20</text><rect x="16" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="33.6" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="51.2" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="68.8" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="86.4" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="104" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="121.6" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="139.2" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="156.8" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="174.4" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="192" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="209.6" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="227.2" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="244.8" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="262.4" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="280" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="297.6" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="315.2" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="332.8" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="350.4" y="146" width="14" height="24" rx="3" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="368" y="146" width="14" height="24" rx="3" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="3 3"/><path d="M375 238V178" stroke="#fb8b8b" stroke-width="3"/><path d="M375 174l-6 11h12z" fill="#fb8b8b"/><text x="386" y="258" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">regra nova lê o campo 21</text><text x="386" y="280" font-size="15" text-anchor="end" fill="#a9b7c6">leitura fora da área, e o sistema cai</text></svg>
```

Havia um conferidor, e ele aprovou. Ele comparou o conteúdo com a definição, que dizia 21, e não com o que o núcleo entregava de verdade, que era 20 [@crowdstrike2024, p. 5]. No vocabulário do teorema: ele verificou $N_p \subseteq O$ com o $O$ **do papel**.

Três lições servem ao laboratório de Samira.

1. **A conferência usa o que o núcleo declara ao rodar**, e não um documento ao lado. O número de campos deve sair do próprio programa.
2. **O interpretador também confere.** Faltava uma verificação de limite na hora do uso [@crowdstrike2024, p. 3]. Conferir na entrada não dispensa conferir no uso.
3. **Dado é peça.** O relatório chama o arquivo de conteúdo de configuração, e não de código [@crowdstrike2024, p. 8]. O efeito foi o de um plug-in. Se um arquivo muda o que o programa faz, ele merece teste, versão e entrega em etapas.

A entrega em etapas, aliás, entrou como correção depois do incidente [@crowdstrike2024, p. 6]. O relatório é da empresa que causou o problema. Os números de campos são verificáveis pela correção publicada; o julgamento sobre a própria responsabilidade pede outra fonte.

## O que faz o núcleo ficar pequeno, com um preço que se pode medir
Por que tanta insistência em tamanho? Porque algumas garantias só são possíveis abaixo de certo tamanho. O laboratório sabe disso: validar o núcleo custa três semanas.

O caso extremo é o seL4, um microkernel cujo código em C, com 8.700 linhas, teve a correção **demonstrada** com ajuda de computador: o que ele faz é o que a especificação diz. O esforço da prova ficou em torno de 20 pessoas-ano, das quais 11 específicas daquele núcleo e o resto em ferramentas [@klein2009, p. 10]. Antes da prova, testes e uso tinham achado 16 defeitos. A prova achou mais 144 [@klein2009, p. 11].

Mais útil para quem não vai provar nada é o que a equipe mediu sobre **mudar** depois. Juntar chamadas existentes em uma operação nova e independente custou menos de uma pessoa-semana de prova. Recursos grandes que cruzavam várias partes levaram de 1,5 a 2 pessoas-ano, 32% do esforço anterior. Um recurso pequeno que mexia em ideias centrais, menos de 5% do código, custou cerca de uma pessoa-ano, 17% do esforço original [@klein2009, p. 11].

::: exemplo A mesma régua no laboratório
O preço de mexer no núcleo não acompanha o número de linhas. Acompanha quantas **promessas** a mudança toca. Acrescentar um registro de horário à gravação é local. Permitir que um exame tenha dois valores toca o contrato, a conferência, a gravação e todas as peças. As duas mudanças podem ter dez linhas. A pergunta para Otto, da qualidade, é "que promessas isso toca?", e não "quantas linhas são?".
:::

E a minimalidade se sustenta? O L4 original tinha 6.400 linhas. O seL4, vinte anos depois, umas 10.200 [@heiser2016, p. 5]. A equipe chama isso de incomum em software. O HongMeng, que atende telefones, tem 90 mil no núcleo e mais de um milhão nas peças de fora [@chen2024, p. 476]. O núcleo cresce com a ambição, e o que importa é a proporção.

A mesma equipe discorda, na prática, de que a prova completa sirva para todos. Com um código que cresce rápido e ganha funções, ela a considerou insustentável, e ficou com verificação parcial das peças críticas e testes guiados [@chen2024, p. 478]. Não há contradição entre os dois grupos. Um escolheu o tamanho para poder provar. O outro escolheu as funções e aceitou uma garantia menor. No laboratório, essa é a conversa entre Otto e quem pede novidades para o núcleo.

## Duas ideias rivais: deixar entrar com vigia, ou tirar quase tudo
O microkernel não foi a única resposta ao núcleo gigante. Nos anos 90, duas propostas seguiram por caminhos opostos, e as duas têm parentes em produtos.

**Deixar a extensão entrar, depois de examinada.** O sistema SPIN aceitava código de usuários **dentro** do núcleo. Um compilador de confiança garantia que esse código não violasse a proteção. O ganho é não atravessar a fronteira a cada pedido. Liedtke reconheceu a ideia e questionou as medidas publicadas: em parte dos casos, o custo ainda ficava longe do ideal [@liedtke1995, p. 11]. Em um produto, o parente é a linguagem restrita: em vez de um programa, a peça é uma fórmula ou uma regra que o núcleo sabe examinar.

**Tirar até as abstrações.** O exokernel foi mais longe que o microkernel. O núcleo só protege os recursos da máquina, e cada aplicação leva a sua própria biblioteca de sistema. No protótipo do MIT, operações básicas saíram de 10 a 100 vezes mais rápidas que no Ultrix, segundo os autores [@engler1995, p. 1]. O preço é que cada aplicação carrega decisões que antes eram de todos.

| Pergunta | Se a resposta for sim, olhe para |
|---|---|
| As variações cabem em regras curtas que dá para examinar? | Linguagem restrita dentro do núcleo |
| São programas de gente em quem você não confia? | Processo separado |
| São programas da casa, com conversa muito intensa? | Módulo no mesmo programa, com contrato |
| Cada cliente precisa de um comportamento básico diferente? | Uma biblioteca por cliente, e um centro mínimo |

No laboratório, o tradutor de cada marca faz sempre a mesma coisa: separar campos e pôr em ordem. Ele caberia na primeira linha. Um formato declarado, com separador, ordem e tipo de número, seria mais seguro do que um programa. O aparelho C teria precisado de uma palavra: "vírgula".

## Como a peça se anuncia
O programa principal não conhece os plug-ins pelo nome, então alguém precisa apresentá-los. Há três jeitos comuns.

- **Uma pasta.** O que estiver nela é carregado. Direto, e perigoso: quem consegue gravar na pasta manda no programa.
- **Um manifesto.** Um arquivo que descreve a peça sem executá-la: nome, versão, o que oferece, do que depende. No Eclipse, ele diz quais pontos de extensão a peça preenche, e o código só é carregado quando faz falta [@bolour2003].
- **Um anúncio na instalação.** Em Python, um pacote declara pontos de entrada com grupo, nome e referência. O padrão avisa que dois pacotes podem anunciar o mesmo nome, e que decidir o conflito é tarefa de quem consome [@entrypoints2026].

O manifesto tem uma vantagem de arquitetura: a conferência acontece **antes** de qualquer linha da peça rodar. É ela que permite recusar o leitor novo na entrada. O último aviso, o do nome repetido, costuma ser descoberto em produção. Decida antes: recusar os dois, preferir o mais antigo ou perguntar a alguém. Escolher em silêncio o primeiro que aparecer é a pior opção, porque a ordem pode mudar de uma máquina para outra.

## Quem pode depender de quem
A linha 5 da folha comenta que o plug-in B não conhece o A. É a regra que mais se perde com o tempo. Alguém percebe que A já sabe ler datas, e B passa a chamar A.

O Eclipse permite duas relações entre peças: **depender** de outra e **estender** outra. Uma peça fora do centro só é ativada se houver um caminho dessas relações até uma peça central; a que não tem caminho poderia nem estar instalada [@bolour2003]. Isso transforma o conjunto de plug-ins em um grafo, com perguntas de grafo.

- **Há ciclo?** Se A precisa de B e B precisa de A, nenhuma pode ser ligada antes da outra, nem atualizada sozinha. Parnas usa a relação "quem usa quem" para manter subconjuntos úteis; com ciclos, o menor subconjunto é o ciclo inteiro. A definição cuidadosa dessa relação está em [aula:inverter].
- **Quem cai junto?** Se 30 peças dependem de uma, ela virou núcleo sem ter passado pela validação do núcleo.
- **Quem segura a versão?** Se C precisa da versão 1 de A e D precisa da 2, o produto precisa aceitar as duas lado a lado ou recusar uma das peças.

Uma regra simples evita a maior parte disso no laboratório: peça só fala com o núcleo. Quando duas precisarem da mesma habilidade, ela desce para uma biblioteca, copiada em cada peça, ou sobe para o núcleo, com validação. A cópia parece desperdício e compra independência. Os limites dessa troca aparecem em [aula:abstracao].

## Quando duas peças respondem à mesma pergunta
O contrato de tradutor tem uma peça por aparelho, e a briga não acontece. Muitos pontos de extensão são diferentes: várias peças escutam o mesmo momento, como "exame gravado". Aí alguém precisa decidir o que fazer com várias respostas, e quem deve decidir é o contrato.

| Regra de combinação | Serve para | O que dá errado |
|---|---|---|
| Uma só peça permitida | Tradução, cálculo oficial | Ninguém pode acrescentar nada |
| Todas são avisadas, nenhuma responde | Registro, lembrete, estatística | Uma peça lenta atrasa as outras, se a espera for em fila |
| Todas opinam, e uma recusa vence | Verificações de segurança | Uma peça com defeito para tudo |
| Uma passa o resultado à seguinte | Formatar, enriquecer | A ordem muda o resultado |

A quarta linha é a mais usada e a mais traiçoeira. Se $f$ arredonda e $g$ converte a unidade, $f(g(x))$ e $g(f(x))$ dão números diferentes. A saída comum é dar a cada peça um número de prioridade, e ele só adia o problema: dois autores escolhem o mesmo número, ou cada um escolhe um menor do que o do outro.

Três decisões reduzem a briga. Prefira avisar a pedir resposta. Quando precisar de resposta, faça a peça devolver um **pedido** ("acrescente esta observação"), e não um resultado pronto, para que o núcleo combine. E, se a ordem importar, declare-a em um lugar só, visível, mantido por quem monta o produto. É esse o motivo de a ordem de execução aparecer em 41% das incompatibilidades medidas no WordPress, na leitura da aula.

## O que vinte anos apagaram de um contrato famoso
Contratos também envelhecem, e o do L4 é um dos poucos com o histórico publicado pelos próprios responsáveis. Heiser e Elphinstone fizeram uma tabela do que ficou, do que foi trocado e do que foi abandonado [@heiser2016, p. 25]. Três abandonos valem para qualquer contrato de extensão.

**O recurso que ninguém sabia ajustar.** Cada mensagem aceitava quatro prazos de espera, com valores de um milissegundo a semanas. Não havia teoria nem regra prática para escolher. No uso, só apareciam dois valores: zero e infinito [@heiser2016, p. 9]. Viraram um sinal de dois estados. Se os seus usuários só usam os extremos de uma opção, ela é uma chave, e não um botão de girar.

**O recurso completo e pouco usado.** Mensagens longas evitavam cópias e cobriam todos os casos. Traziam tanta complexidade para dentro do núcleo que foram retiradas, porque memória compartilhada resolvia o mesmo do lado de fora [@heiser2016, p. 8].

**O controle que virou política.** Para vigiar conversas, os processos eram organizados em grupos com um chefe, que filtrava o que entrava e saía. O custo era ínfimo no papel. Na prática, a hierarquia rígida foi, segundo os autores, talvez o recurso mais amaldiçoado por quem construía sobre o L4, e tudo degenerava em um chefe por processo [@heiser2016, p. 10]. O núcleo tinha imposto **um jeito** de organizar.

O que ficou é curto: poucas operações, drivers do lado de fora e atenção obsessiva ao custo da conversa. Há ainda uma virada divertida para quem gosta de certezas. Liedtke defendeu em 1995 que esses núcleos eram, por natureza, impossíveis de portar entre processadores [@liedtke1995, p. 9]. A família acabou adotando um código quase todo independente de processador [@heiser2016, p. 25]. O princípio sobreviveu ao autor, e a certeza sobre a implementação, não.

## A conta que diz se o estilo se paga
O contrato custa antes de render. Suponha, com números inventados, que desenhar o contrato e a conferência leve 10 semanas, que cada plug-in leve 1 semana e que mexer no núcleo custe as 3 semanas do caso.

$$ \text{com plug-ins: } 10 + n \qquad \text{direto no núcleo: } 3n $$

Os dois empatam em $n = 5$. Com uma marca nova a cada dois meses, o laboratório passa desse ponto no sexto aparelho, ao fim de um ano, e dali em diante ganha duas semanas por aparelho. Se chegasse uma marca por ano, o empate levaria cinco anos, tempo suficiente para o contrato já estar errado.

A conta supõe que o contrato acerta de primeira, o que é otimista. Desenhar a interface com **uma** variação conhecida produz um retrato dela. Com duas, aparece o que é acidente. No caso, o aparelho A escreve na mesma ordem do contrato, e quem só visse o A juraria que a tradução é desnecessária. Espere a segunda variação antes de publicar, e de preferência a terceira.

Existe ainda o valor de poder decidir depois. Um encaixe publicado permite aceitar uma marca que ainda não existe. Isso tem valor mesmo se ela nunca chegar, e tem custo, que é manter a promessa. A forma de pensar esse valor está em [aula:opcoes].

# quebre
## O debate de 1992, e o que cada lado viu primeiro
Em janeiro de 1992, em um grupo de discussão da internet, o professor Andrew Tanenbaum declarou o Linux obsoleto por ser um núcleo único, em plena era dos microkernels. Entre quem projeta sistemas, escreveu, a discussão tinha acabado [@composminix1992]. Um dos participantes respondeu com a frase que resistiu melhor ao tempo: a disponibilidade ganha da qualidade técnica todas as vezes [@composminix1992].

Outro fez uma objeção técnica que voltaria trinta anos depois. Para imitar tudo o que o Unix faz, você acaba escrevendo um servidor enorme sobre o microkernel, e o monólito reaparece com outro nome [@composminix1992]. O HongMeng encontrou justamente isso ao buscar compatibilidade com o Linux.

A conversa voltou em 2006. Tanenbaum resumiu assim a crítica de Linus Torvalds: microkernels exigem algoritmos distribuídos, que são muito difíceis, e estruturas de dados compartilhadas são uma boa ideia. A resposta dele: em uma máquina só, os piores problemas de sistemas distribuídos não aparecem, e compartilhar estruturas é a receita dos erros de sincronização [@tanenbaum2006]. Lemos o argumento de Torvalds pela voz do adversário, o que pede cautela.

::: debate Quem tinha razão?
**Sobre desempenho**, os dois lados. Os microkernels de 1992 eram lentos, e a causa era de construção.

**Sobre o mercado de computadores pessoais**, os defensores do núcleo único. O Linux venceu, e ganhou módulos carregáveis, que são plug-ins sem muro.

**Sobre segurança e aparelhos embarcados**, os defensores do microkernel. É lá que ele está, aos bilhões.

**Sobre o que decide a adoção**, nenhum dos dois discutia: a compatibilidade com o que já existe.
:::

O próprio Tanenbaum disse em 2006 algo que muda o tom da briga. O interesse dele não era o microkernel. Era um sistema confiável, que nunca precisasse do botão de reiniciar, e o microkernel era um bom instrumento para isso [@tanenbaum2006]. Vale para a sua próxima discussão de arquitetura: pergunte qual é o botão que cada um quer eliminar.

## Quanto a separação protegeria: a conta e quem a fez
Simon Biggs, Damon Lee e Gernot Heiser examinaram as 115 vulnerabilidades críticas do Linux registradas até o fim de 2017. Para cada uma, perguntaram o que aconteceria com uma aplicação cuidadosa se o mesmo defeito existisse em um sistema com microkernel [@biggs2018].

```svg alt="Barra dividida em cinco partes: 33 falhas sumiriam, 12 sumiriam com prova, 19 perderiam um serviço, 43 ainda vazariam ou alterariam dados, 5 não mudariam" legenda="Da esquerda para a direita, do melhor para o pior. O verde some; o amarelo, a maior parte, fica menor e continua doendo. Dados de Biggs, Lee e Heiser (2018), p. 6; desenho da aula."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">112 falhas críticas do Linux</text><rect x="14" y="38" width="107.607" height="44" fill="#34d399"/><text x="68.8036" y="66" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">33</text><rect x="123.607" y="38" width="37.8571" height="44" fill="#5eead4"/><text x="143.536" y="66" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">12</text><rect x="163.464" y="38" width="61.1071" height="44" fill="#6aaeff"/><text x="195.018" y="66" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">19</text><rect x="226.571" y="38" width="140.821" height="44" fill="#facc15"/><text x="297.982" y="66" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">43</text><rect x="369.393" y="38" width="14.6071" height="44" fill="#fb8b8b"/><rect x="14" y="99" width="16" height="16" fill="#34d399"/><text x="40" y="112" font-size="15" text-anchor="start" fill="#e6edf3">sumiria</text><text x="386" y="112" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">29%</text><rect x="14" y="129" width="16" height="16" fill="#5eead4"/><text x="40" y="142" font-size="15" text-anchor="start" fill="#e6edf3">sumiria, com prova</text><text x="386" y="142" font-size="15" text-anchor="end" fill="#5eead4" font-weight="700">11%</text><rect x="14" y="159" width="16" height="16" fill="#6aaeff"/><text x="40" y="172" font-size="15" text-anchor="start" fill="#e6edf3">perde um serviço</text><text x="386" y="172" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">17%</text><rect x="14" y="189" width="16" height="16" fill="#facc15"/><text x="40" y="202" font-size="15" text-anchor="start" fill="#e6edf3">ainda vaza ou altera</text><text x="386" y="202" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">38%</text><rect x="14" y="219" width="16" height="16" fill="#fb8b8b"/><text x="40" y="232" font-size="15" text-anchor="start" fill="#e6edf3">nada muda</text><text x="386" y="232" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">4%</text></svg>
```

Das 112 que puderam ser classificadas, 29% deixariam de existir como ameaça e outras 11% sumiriam se o núcleo fosse demonstrado correto. Em 17%, o dano ficaria restrito a perder um serviço. Em 38%, ainda haveria vazamento ou alteração de dados, sem tomar o sistema inteiro. Em 4%, nada mudaria [@biggs2018, p. 6]. Refizemos a contagem pela tabela publicada, caso a caso: 33, 12, 19, 43 e 5 somam 112, e os 3 sem informação completam os 115. Com tão poucos casos, os próprios autores estimam uma incerteza de uns nove pontos percentuais [@biggs2018, p. 7].

::: limite Três cuidados antes de citar "96%"
**Os autores são parte interessada.** Heiser lidera o grupo que criou o seL4. O método é aberto, com dois avaliadores independentes e um terceiro para desempatar, e isso ajuda.

**O sistema comparado não existe.** É um sistema hipotético, com todas as funções do Linux, sobre o seL4. E a aplicação foi desenhada para confiar pouco nos serviços, o que os próprios autores chamam de melhor cenário [@biggs2018, p. 5].

**"Deixa de ser crítica" é diferente de "deixa de doer".** O grupo maior, 38%, ainda perde sigilo ou integridade.
:::

A leitura honesta para produtos: isolar **reduz o alcance** em quase todos os casos e **elimina** a falha em menos da metade.

## O muro que ninguém quis pagar
Se a separação protege tanto, por que o produto de segurança rodava no núcleo? O relatório da CrowdStrike lista os motivos: enxergar tudo o que acontece no sistema, impedir ações antes que terminem e começar a funcionar cedo, antes de outros programas [@crowdstrike2024, p. 7-8]. São razões reais. Um plug-in que vigia os outros precisa de um lugar alto.

Dez dias depois, cerca de 99% dos sensores estavam de novo no ar, na conta da própria empresa [@crowdstrike2024, p. 1]. Uma máquina que não consegue iniciar também não recebe correção pela rede, e alguém precisa ir até ela. É a diferença entre o plug-in C do laboratório, que falhou e deixou uma anotação, e uma peça que derruba o lugar onde a anotação seria feita.

A Apple escolheu mudar o contrato. Desde o macOS Catalina, produtos de rede e de segurança podem estender o sistema **sem** acesso ao núcleo, por extensões que rodam do lado de fora. As antigas, que rodavam dentro, foram declaradas em fim de vida, e as que usam interfaces retiradas deixaram de carregar por padrão no Big Sur [@apple2026].

Note o que tornou isso possível. O dono da plataforma ofereceu **antes** uma alternativa para cada necessidade legítima, e só depois fechou a porta. Fechar primeiro teria produzido atalhos.

## A permissão que parecia pequena
Cercar uma peça e dar poderes mínimos exige saber o que cada poder alcança. Um dos poucos casos em que o microkernel **não** ajudaria, no estudo das falhas do Linux, é o de um driver de tela sensível ao toque. Para funcionar, ele precisava de acesso a uma via interna do telefone. Pela mesma via, dava para regravar o programa que inicia o aparelho, que não era assinado. Quem dominasse o driver da tela dominava a máquina antes de qualquer núcleo, até de um demonstrado correto [@biggs2018, p. 6].

"Acesso à via do toque" soa inofensivo em uma lista de permissões. O equivalente em produtos aparece todo dia. Um plug-in de relatório pede "leitura do banco", e o banco guarda senhas. Um plug-in de etiquetas pede "acesso à pasta de saída", e outra máquina executa o que cai nessa pasta.

O exercício que revela isso é escrever cada permissão como **pior uso**, e não como finalidade. Em vez de "ler exames para imprimir", escreva "copiar todos os exames para fora, se tiver rede". A resposta costuma ser dividir a permissão, ou tirar uma segunda que, sozinha, também parecia inocente.

## O Linux recusa o contrato, e explica por quê
O maior sistema de extensões do mundo talvez seja o de drivers do Linux, e ele não promete interface estável. A documentação oficial defende a recusa. Interfaces internas mudam para corrigir erros, melhorar desempenho e fechar falhas de segurança. Quando mudam, quem mudou conserta todos os usos de uma vez. Mantê-las estáveis obrigaria a carregar a versão velha e quebrada, com trabalho extra e sem ganho [@linuxabi2026].

O argumento depende de uma condição que o texto deixa clara: o driver precisa estar **dentro** da árvore de código. Quem fica fora corre atrás sozinho.

| Condição | Contrato estável | Contrato que muda |
|---|---|---|
| Quem escreve as extensões | Qualquer pessoa, em qualquer lugar | Gente que aceita entrar na mesma casa |
| Quem paga a mudança | Todos os autores de extensões, ou o núcleo, para sempre | Quem fez a mudança, uma vez |
| Extensão fechada ou comercial | Viável | Sofrida |
| Limpeza do núcleo | Lenta | Rápida |

As duas políticas são coerentes. O erro é misturar: prometer estabilidade e mudar mesmo assim, ou recusar a promessa sem oferecer um lugar para morar.

## O que custa de verdade é a compatibilidade
Quem defende um núcleo novo costuma orçar o núcleo. A experiência do HongMeng mostra onde está o resto da conta. Para roteadores, eram menos de 20 drivers. Para telefones e carros, eram mais de 700. Reescrevê-los tomaria, na estimativa da equipe, mais de 5 mil pessoas-ano [@chen2024, p. 468].

A saída foi construir uma peça que se comporta como o Linux para os drivers do Linux e reaproveitar os 700 sem modificá-los [@chen2024, p. 475]. O mesmo valeu para aplicativos: muitos chegam prontos, sem código-fonte, e precisam encontrar o que esperam. A ordem recomendada pela equipe é ser compatível primeiro e migrar aos poucos para as interfaces próprias [@chen2024, p. 478].

Traduza para uma empresa que quer transformar o seu produto em plataforma. O núcleo novo é a parte animada. O trabalho está nas trinta integrações que já existem, feitas por gente que saiu, com comportamentos que ninguém escreveu. Um plano honesto tem uma linha para um **plug-in de compatibilidade**, que faz o contrato novo parecer o antigo, com data para sair. Sem ele, o núcleo elegante espera na prateleira. É um parente próximo da camada tratada em [aula:acl].

Os autores são da empresa que fez o sistema e compararam com o Linux que ela mesma ajustava. O número de drivers é um fato de projeto. A estimativa de esforço é uma estimativa.

## O que se mediu em ecossistemas de plug-ins
**WordPress.** Jiahuei Lin, Mohammed Sayagh e Ahmed Hassan estudaram os 500 plug-ins com mais versões publicadas, de um universo de 54.777. Incompatibilidade é a terceira maior causa de versões consertadas às pressas, em menos de um dia. Dessas incompatibilidades, 32% são entre plug-in e WordPress e 19% entre plug-ins [@lin2023, p. 1 e 7].

O número que mais ensina sobre contrato é o do atraso. Há autores de plug-ins que usam uma função nova do WordPress um dia depois de ela sair. Para deixar de usar uma que foi **removida**, a mediana é de 873 dias [@lin2023, p. 3]. Oferta nova corre; aviso de retirada anda. Se o seu plano de mudança supõe que todos vão ler o aviso, ele supõe algo que não acontece.

Há um segundo par de números, bom para quem confia em manifestos. Os plug-ins se declaram compatíveis com uma versão nova do WordPress em 38 dias, na mediana. As mudanças de código que ela pede chegam em 431 [@lin2023, p. 9-10]. **A etiqueta anda mais rápido que o conserto.** Um manifesto diz o que a autora acredita. Os testes dizem o que a peça faz.

**A briga entre irmãos.** O mesmo estudo leu 110 incompatibilidades entre plug-ins e encontrou seis recursos disputados. Os três maiores: dados alterados por outra peça, em 53% dos casos; ordem de execução, em 41%; desenho da tela, em 32%. Uma briga pode envolver mais de um. Depois vêm bibliotecas, nomes e memória temporária [@lin2023, p. 21]. Os autores acham esperado dividir a tela e a ordem, e surpreendente dividir dados [@lin2023, p. 19]. Um exemplo: dois plug-ins usam o mesmo nome de estilo para uma caixa de texto, e o código de um passa a agir na caixa do outro [@lin2023, p. 21]. O contrato com o núcleo foi cumprido pelos dois.

**Segurança.** A dissertação de Oslien Mesa Rodríguez, na PUC-Rio, analisou 895 boletins de vulnerabilidade sobre plug-ins do WordPress. Três tipos conhecidos há anos somam 683 ocorrências: script injetado na página, comando injetado no banco e requisição forjada [@mesa2019, p. 26]. Nos 119 consertos examinados, a mudança mediana tocou um arquivo. Os defeitos tinham ficado no código por uma mediana de 470 dias [@mesa2019, p. 29-30]. Conserto pequeno, permanência longa. O texto traz duas médias diferentes para esse tempo, e por isso citamos só a mediana.

**Eclipse.** Uma parte grande dos plug-ins de terceiros usava interfaces internas, que o contrato mandava não usar. Os números e o motivo estão em [aula:ocultar]. A lição para cá: se a porta oficial não oferece o que as pessoas precisam, elas entram pela janela, e a janela vira contrato.

## Um caso brasileiro: virar plataforma no meio do caminho
O UnBBayes é um programa de raciocínio com incerteza feito na Universidade de Brasília. Em 2011, a dissertação de Shou Matsumoto o reorganizou em torno de plug-ins, para que cada linha de pesquisa pudesse acrescentar o seu modelo sem mexer no resto [@matsumoto2011, p. iii]. A lista de requisitos dele serve de modelo: gerenciar dependências, ativar só com tudo resolvido, conviver com duas versões da mesma peça, permitir plug-ins de plug-ins, recarregar sem reiniciar e, se duas peças disserem que sabem abrir o mesmo arquivo, **perguntar à pessoa** [@matsumoto2011, p. 61-62].

O trabalho também conta o outro lado do balcão. Ele precisava usar outro programa com plug-ins, o Protégé, como se fosse uma biblioteca. A versão nova dependia tanto da própria infraestrutura de plug-ins, com partes privadas, que o uso por fora ficou bem difícil [@matsumoto2011, p. 59]. **Um produto aberto a extensões pode ser fechado para ser extensão de outro.** Quem projeta o núcleo costuma imaginar que será sempre o hospedeiro.

E há uma cláusula que arquitetos esquecem: a licença. Como o núcleo do UnBBayes usa a GPL, os plug-ins precisam de licença compatível [@matsumoto2011, p. 61]. O contrato de extensão é também jurídico, e essa parte pede uma pessoa habilitada.

## Poder: quem define o encaixe governa quem encaixa
Um contrato de extensão distribui trabalho e também distribui poder. O dono do núcleo decide o que é possível, o que é recusado e quando a regra muda. Quem escreveu a peça investiu tempo em algo que só funciona ali.

Três perguntas mostram se o acordo é justo. **Quanto aviso** quem depende do contrato recebe antes de uma mudança? **Quem recusa** uma peça, com que motivo por escrito e com que recurso? **O dono compete** com as peças, copiando para dentro do núcleo a que fizer sucesso? No laboratório, o fabricante do aparelho C talvez queira escrever o próprio plug-in. Nesse dia, o contrato de dois campos vira um acordo entre empresas, e as questões de dependência entram; veja [aula:lockin].

Há quem não apareça em nenhuma dessas contas: a pessoa que mantém sozinha um plug-in gratuito do qual muitos dependem. Os 873 dias de atraso do WordPress também são o retrato de gente sem tempo nem pagamento. Um plano de mudança que só sabe cobrar essas pessoas vai falhar, e será injusto antes disso.

## O extra de um cliente que 118 outros carregam
Até aqui, o poder estava com quem define o encaixe. Às vezes ele está com quem paga. A empresa, as pessoas e os números desta cena são fictícios.

Um programa de bilheteria atende 119 clientes. Um deles é a Rede Ribalta, com cinemas em nove cidades. Os outros 118 são salas independentes, quase todas de uma tela.

| | Clientes | Pagam por mês, somados | Parte da receita |
|---|---|---|---|
| Rede Ribalta | 1 | R\$ 82.000 | 41% |
| Salas independentes | 118 | R\$ 118.000 | 59% |

A Ribalta quer pontos de fidelidade no próprio balcão, em três semanas. Dentro do núcleo, cabe no prazo. Como peça separada, são sete semanas, porque o encaixe ainda não existe.

Décio, de vendas, resume: "quem paga 41% não espera". Tainá, que cuida do núcleo, responde: "e quem paga 59% nem sabe que esta reunião existe".

### O que cada um tem a perder
Marina, da Ribalta, assinou com uma bandeira de cartão. Se os pontos não começarem no dia 12, há multa de R\$ 30 mil. Ela não pediu "no núcleo". Pediu uma data.

Décio perde comissão se a Ribalta sair, e não só isso. Foi ele que segurou esse cliente no ano em que a empresa quase fechou. Tainá lembra do ano seguinte, em que cada versão atrasava por causa de regras de um cliente só.

Nonato tem um cinema de 90 lugares e paga em dia há nove anos. Ele não está na reunião e ninguém fala por ele. Se os pontos entrarem no núcleo, a próxima versão pedirá a cada sala uma hora e meia de teste no balcão: 177 horas somadas, por um recurso que nenhuma das 118 vai usar. E cada versão ganha dois dias de validação. Com dez versões por ano, são vinte dias em que o conserto que Nonato espera fica na fila.

### Seguir o cliente grande faz mal?
A resposta honesta tem três partes, e elas não combinam entre si.

**Pode fazer.** Clayton Christensen e Joseph Bower estudaram a indústria de discos rígidos. As empresas líderes desenvolviam até tecnologias radicais, quando os clientes que já tinham as pediam. Falhavam nas mais simples, úteis no começo só para mercados novos, porque verba e energia iam para os projetos dos clientes poderosos [@christensenbower1996].

**Pode render.** Panos Patatoukas reuniu dados de três décadas de fornecedores e encontrou o contrário do que se costuma supor: receita mais concentrada em poucos clientes andou junto com rentabilidade **maior** no mesmo período, com menos despesa por venda [@patatoukas2011].

**Depende da idade da relação.** Paul Irvine e colegas acharam ligação negativa nos primeiros anos, quando o fornecedor investe em algo que só serve àquele cliente, e positiva quando a relação amadurece [@irvine2013].

Lemos os três resumos. Tratam de fabricantes de discos e de fornecedores com ações em bolsa, e não de um programa com 119 clientes. Nenhum mede o que acontece com os clientes **pequenos**, que é a pergunta de Nonato. Juntos, eles derrubam duas frases prontas: "o cliente grande sempre afunda você" e "quem paga mais decide".

### A pergunta que abriu uma quarta saída
Tainá perguntou a Marina: "o contrato exige que os pontos apareçam na hora?". Ela foi ler. Exigia em até 48 horas.

| Saída | A Ribalta | As 118 salas | A empresa |
|---|---|---|---|
| No núcleo, em 3 semanas | tudo na data | 177 horas de teste, versões mais lentas | vinte dias por ano |
| Peça, em 7 semanas | multa de R\$ 30 mil | nada muda | um cliente zangado |
| Recusar | procura outro programa | nada muda agora | risco sobre 41% da receita |
| Peça em 7 semanas, com ponte de 4 | pontos no dia seguinte, por um mês | nada muda | duas semanas de uma pessoa, jogadas fora |

A ponte é um arquivo noturno com as vendas, calculado fora do produto. É feio e tem dia para morrer. Marina aceitou, contrariada: o balcão dela vai ouvir "cadê meus pontos?" durante um mês. Décio teve de dizer isso a ela antes de Tainá começar, e não depois. E Tainá perdeu duas semanas que já tinha prometido a um conserto das salas pequenas. Ela escreveu às 118 dizendo qual conserto atrasou, e por quê, sem citar a cliente.

O encaixe de pontos ficou público. Se uma associação de salas quiser um cartão comum, já há onde encaixar. Talvez nunca queira. Aí a empresa terá pago por uma porta que serve a uma visita só, e convém que o preço da peça diga isso à Ribalta.

::: exercicio Responda ao pedido que pesa 35%
Um programa para oficinas mecânicas tem um cliente com 35% da receita. Ele quer, em um mês, um relatório próprio dentro do núcleo. As outras 80 oficinas não vão usá-lo. Escreva a resposta à pessoa de vendas, em até sete frases, e termine com uma pergunta ao cliente.
:::
::: solucao
Uma versão: "Quero que esse cliente receba o relatório na data dele. No núcleo, as outras 80 testariam algo que não usam, e toda versão ficaria mais lenta, inclusive para ele. Proponho uma peça separada, que leva seis semanas. Para as duas semanas de diferença, mando o relatório pronto por arquivo, toda manhã. Isso custa três dias de uma pessoa e atrasa a tela de peças, e eu aviso as oficinas. O preço da peça sai no contrato dele. Pergunta para ele: o que acontece no dia em que o relatório não chega, e quem o lê?"

**Correção, de 0 a 5.** Trata a data como legítima (1). Diz quem carrega o custo e não está na conversa (1). Oferece um caminho com o preço dito (1). Diz quem paga a peça (1). A pergunta busca a necessidade por trás do pedido (1). Perde 1 ponto quem trata vendas como adversário.
:::

**Um degrau acima.** Uma principal leva às reuniões uma cadeira para quem não veio: "o que Nonato diria disto?", com o número dele. Uma diretora olha para a comissão de Décio, que ela aprovou. O prêmio dele conta o contrato fechado e ignora os vinte dias por ano que ele pode custar. Enquanto for assim, Tainá será sempre a pessoa que atrapalha.

## Quando a separação volta atrás
Nem toda separação deve durar. A equipe do HongMeng juntou o sistema de arquivos e o gerente de memória nos telefones, porque a divisão custava caro e as duas peças eram da mesma casa e de igual confiança. Nos carros e na área protegida, manteve tudo separado [@chen2024, p. 476-477]. O código é o mesmo, e a montagem é diferente.

Sistemas de arquivos em programas separados contam história parecida. Bharath Vangoor, Vasily Tarasov e Erez Zadok mediram a técnica mais usada no Linux, em 45 cargas de trabalho. Conforme a carga e o disco, a perda ia de imperceptível a 83%, mesmo com otimização [@vangoor2017, p. 59]. A média entre "nada" e "quase tudo" não ajudaria ninguém a decidir.

O critério que une os casos: separe por **confiança** e por **ritmo de mudança**. Junte por **frequência de conversa**, desde que a confiança seja a mesma. Uma peça de terceiros que conversa muito é o caso difícil, e o caminho é mudar a conversa, com pedidos maiores e menos numerosos, antes de derrubar o muro.

# agora
## Um roteiro para a segunda-feira
Use em um produto que já acumula condições do tipo "se for o cliente X".

1. **Liste as variações dos últimos dois anos.** Para cada uma: quem pediu, quantos lugares do código mudaram, quanto custou validar.
2. **Procure a forma comum.** Se três variações respondem à mesma pergunta com respostas diferentes, há um encaixe. Se cada uma mexe em um lugar próprio, ainda não há.
3. **Escreva o contrato em meia página.** O modelo está logo abaixo.
4. **Escolha a cerca pela confiança.** Peça da casa: tratar o erro. Peça de fora: processo separado, com prazo e poderes mínimos.
5. **Faça o núcleo declarar o que oferece**, em tempo de execução, e recuse na entrada quem pede mais.
6. **Quebre de propósito.** Uma peça que falha, uma que trava, uma que consome tudo e uma que mente com educação.
7. **Conte os nomes.** Procure nomes de marcas e clientes dentro do núcleo. A meta é zero, e a contagem vira um teste automático; veja [aula:tiposfitness].

::: exemplo Um contrato de extensão preenchido
**Ponto de extensão:** tradutor de aparelho, versão 2. **Para quem:** equipe do laboratório e fabricantes convidados.
**O núcleo entrega:** uma linha de texto, até 1.000 caracteres; o código do aparelho. **A peça devolve:** amostra (texto) e valor (número), ou uma recusa com motivo.
**Prazo:** 1 segundo por linha. Depois disso, a peça é interrompida e a linha vai para revisão.
**A peça não pode:** gravar em disco, usar a rede, ler outras linhas, guardar dado de paciente.
**Dois tradutores para o mesmo aparelho:** o núcleo recusa os dois e avisa.
**Mudança:** campo opcional a qualquer momento; campo obrigatório só em versão nova, com a anterior aceita por 12 meses.
**Quem decide exceções:** Otto e Samira, por escrito.
:::

**Quando não usar.** Com variações que cabem em configuração, com uma só variação conhecida, ou quando as peças precisam combinar resultados entre si. Nesse último caso, o que você tem é um processo, e a orquestração dele merece um desenho próprio; veja [aula:pipefilter].

## Como sair de "se for o cliente X" sem parar o produto
Poucas equipes começam do zero. A maioria tem um núcleo que já conhece todo mundo pelo nome. Um caminho em cinco passos, um ponto de extensão por vez:

1. **Agrupe as condições pela pergunta que respondem.** Duzentas condições costumam ser dez ou quinze perguntas. "Como este cliente calcula o prazo?" é uma pergunta; os nomes de cliente são respostas.
2. **Escolha a pergunta que mais mudou no último ano.** Não a mais feia. Mexer em condições que não mudam há cinco anos gasta risco sem retorno.
3. **Crie o encaixe com as respostas atuais, sem mudar nenhuma.** O comportamento deve ser idêntico. Compare as saídas antigas e novas com dados reais guardados.
4. **Leve uma resposta por vez para fora.** A mais isolada primeiro. Depois de cada uma, o produto pode ser lançado.
5. **Proíba nomes novos no núcleo.** Um teste que falha quando aparece um nome de cliente impede a volta. As condições antigas ficam em uma lista que só pode diminuir.

O passo 3 revela diferenças que ninguém lembrava. Dois clientes com "a mesma regra" têm arredondamentos distintos, e um deles depende disso. Registre, pergunte e só então unifique. A troca gradual de sistemas inteiros usa a mesma ideia, em [aula:strangler].

## Um conjunto de testes para quem escreve peças
O contrato escrito diz o que se espera. Um conjunto de testes entregue a quem escreve a peça **mostra**. Ele muda a relação: o fabricante descobre o problema na mesa dele, e não na bancada de Yara. Seis testes cobrem o tradutor de aparelho.

| Teste | O que o conjunto faz | O que a peça deve fazer |
|---|---|---|
| Caso comum | Manda dez linhas reais, com nomes trocados | Devolver os dez pares certos |
| Vírgula e ponto | Manda "7,3" e "7.3" | Tratar os dois ou recusar com motivo |
| Linha partida | Manda metade de uma linha | Recusar, sem adivinhar |
| Linha enorme | Manda 1.000 caracteres | Responder dentro do prazo |
| Repetição | Manda a mesma linha duas vezes | Devolver o mesmo resultado |
| Valor impossível | Manda um número fora da faixa do exame | Entregar como veio; quem julga a faixa é o núcleo |

A última linha é a que gera conversa. Se a peça "conserta" um valor estranho, ela esconde um defeito do aparelho, e ninguém fica sabendo. Dizer de quem é o julgamento faz parte do contrato.

Guarde os testes junto da versão do contrato e rode-os também **do lado do núcleo**, a cada peça que chega. Um conjunto só do lado do autor depende da boa vontade. As regras sanitárias de um laboratório de verdade vão além desta aula e pedem quem responde tecnicamente por ele.

## Como responder a "põe direto no núcleo, só desta vez"
O pedido virá, com urgência verdadeira. Três frases que mantêm a conversa aberta, sugeridas pela aula:

- "Quais promessas do núcleo essa mudança toca?" Se nenhuma, talvez caiba. Se uma, já não é pequena.
- "Se outra marca fizer igual, o que copiamos?" Mostra se a exceção é da peça ou do contrato.
- "Quem tira, e em que dia?" Uma exceção com data e nome é dívida. Sem eles, é o novo desenho.

Dizer sim pode ser correto. Se for, registre o motivo como decisão; veja [aula:adr].

## Exercícios
::: exercicio 1. Dentro ou fora
Em um aplicativo de agenda para clínicas, decida o que é núcleo e o que é plug-in: (a) impedir dois atendimentos no mesmo horário e sala; (b) enviar lembrete por mensagem; (c) calcular o valor por convênio; (d) registrar quem alterou um horário; (e) importar feriados da cidade.
:::

::: solucao
(a) Núcleo: vale para todos, e o produto perde o sentido sem isso. (d) Núcleo: um registro que uma peça pode desligar não serve de prova. (b) Plug-in: muda por canal. (c) Plug-in: muda por convênio, com muita frequência. (e) Costuma parecer plug-in, e pode ser menos que isso: um arquivo de datas resolve, sem código. Se a clínica pedir um cálculo de feriado móvel próprio, volte à pergunta. Aplique a régua de Liedtke: tirar (b) impede o sistema de cumprir o que promete? Não.
:::

::: exercicio 2. Que mudança quebra
O núcleo do laboratório vai: (a) passar a oferecer às peças a temperatura da sala; (b) exigir a unidade de medida; (c) aceitar a unidade, com "não informada" como padrão; (d) reduzir o prazo de 1 segundo para 100 milissegundos; (e) trocar o significado do valor, de "medido" para "corrigido pela temperatura", com o mesmo nome.
:::

::: solucao
(a) Oferta nova: não quebra. (b) Exigência nova: quebra toda peça antiga. (c) Não quebra. (d) Quebra as peças lentas, e o tipo dos campos nem mudou: prazo é parte do contrato. (e) É a pior. Toda conferência de forma passa, e os resultados mudam em silêncio. O teorema exige o mesmo significado dos dois lados, e aqui ele falha. Dê um nome novo ao campo novo.
:::

::: exercicio 3. Quanto isolamento comprar
Um produto tem 40 plug-ins. Cada um falha com probabilidade 0,002 por dia. Uma queda geral custa 5.000 reais. Isolar todos custa 60 mil reais por ano. Vale a pena? E se 5 dos 40, os de terceiros, tiverem falha de 0,01 e os outros 35, de 0,0005?
:::

::: solucao
**Caso uniforme.** A chance de um dia com queda é $1 - 0{,}998^{40} \approx 7{,}7\%$, cerca de 28 dias por ano. A 5 mil cada, são uns 140 mil reais. Isolar por 60 mil compensa.

**Caso desigual.** Só os de terceiros: $1 - 0{,}99^{5} \approx 4{,}9\%$, uns 18 dias. Só os da casa: $1 - 0{,}9995^{35} \approx 1{,}7\%$, uns 6 dias. Isolar só os cinco remove a maior parte do prejuízo. Se o custo for proporcional, 7.500 reais por ano evitam perto de 90 mil.

**O que falta na conta.** Falhas simultâneas na mesma causa, como uma atualização, quebram a hipótese de independência. E isolado não quer dizer grátis: a peça ainda falha, e alguém ainda espera.
:::

::: exercicio 4. Prove um limite do estilo
Mostre que, se duas peças escrevem no mesmo recurso compartilhado sem combinação, cumprir o contrato com o núcleo não garante o resultado certo.
:::

::: solucao
Um contraexemplo é suficiente. O contrato diz: "a peça recebe a tela e pode acrescentar um botão na posição livre". A peça $p$ lê a posição livre, 3, e põe o botão em 3. A peça $q$ leu a posição livre antes de $p$ escrever, também 3, e põe o dela em 3. As duas cumpriram o contrato. O botão de $p$ sumiu.

A propriedade "cada peça cumpre o contrato com o núcleo" fala de pares (peça, núcleo). O resultado desejado, "os dois botões aparecem", fala de trios (peça, peça, núcleo). Nenhuma quantidade de verificações do primeiro tipo implica o segundo. O conserto é tirar a decisão das peças: elas **pedem** um botão, e o núcleo escolhe a posição.
:::

::: exercicio 5. Leitura crítica
Um diretor cita "96% das falhas críticas do Linux sumiriam com microkernel" para defender a reescrita do produto da empresa em um núcleo com plug-ins isolados. O que há de errado na frase e no salto?
:::

::: solucao
**A frase.** O estudo diz que 96% deixariam de ser **críticas**. Sumiriam 29%, ou 40% com um núcleo demonstrado correto.

**O salto.** O estudo trata de vulnerabilidades em sistemas operacionais, com atacante, e de uma aplicação que desconfia dos serviços. O produto da empresa talvez sofra mais com regra errada do que com invasão, e isolamento não conserta regra errada.

**A autoria.** O grupo que fez a conta criou o principal beneficiário dela.

**O que aproveitar.** O método. Pegue as últimas 50 falhas graves do **seu** produto e classifique cada uma: sumiria, ficaria menor ou continuaria igual com isolamento? Duas pessoas em separado, uma terceira desempata. Em uma semana, a decisão tem dados próprios.
:::

::: exercicio 6. Questão de qualificação: o núcleo de seis hospitais
Uma empresa fictícia vende um sistema a 6 hospitais. O núcleo tem 180 mil linhas, com 214 condições por nome de hospital. Há 31 "plug-ins", todos no mesmo processo, 9 feitos por hospitais. No último ano: 11 quedas gerais, 7 causadas por peças de hospitais; 5 atrasos de lançamento por peças que usavam partes internas; e 2 erros em que uma peça alterou dados de outra. Um hospital, que responde por 40% da receita, exige manter a peça dele dentro do processo, porque ela faz 20 mil chamadas por minuto. A auditoria exige rastrear quem alterou cada dado. Você tem 12 meses e 5 pessoas. Proponha a arquitetura e o plano.
:::

::: solucao
**Uma resposta defensável.**

*O que os dados dizem.* Sete das onze quedas vêm de nove peças: o isolamento deve começar por elas. Os cinco atrasos são de contrato, e isolamento não os resolve. Os dois erros entre peças são de recurso compartilhado. As 214 condições mostram que o núcleo já sabe demais.

*A exigência do hospital grande.* Vinte mil chamadas por minuto são 333 por segundo. Com 0,1 milissegundo a mais por chamada, um valor a **medir**, seriam 33 milissegundos por segundo, uns 3% de um processador. O argumento de desempenho provavelmente não se sustenta, e o de confiança também conta: ofereça uma medição conjunta, com limite acertado antes. Se passar do limite, mude a conversa para pedidos em lote antes de abrir exceção.

*Plano.* Meses 1 a 2: inventário de usos internos e das 214 condições, agrupadas por pergunta. Meses 3 a 5: contrato versão 1 para os dois encaixes mais usados, com registro de autoria feito pelo **núcleo**. Meses 5 a 8: processo separado para as nove peças de hospitais, uma por vez, da mais instável para a menos. Meses 8 a 12: oferta oficial para os três usos internos mais comuns; aviso de 12 meses para fechar o resto.

*O que recuso.* Reescrever tudo: 12 meses e 5 pessoas não cobrem 180 mil linhas validadas. Isolar as 31 peças: as 22 da casa causam menos quedas e dividem a mesma confiança.

*O que me faria mudar.* Medição acima do limite no hospital grande; ou mais de 3 das 9 peças impossíveis de separar por usarem dados internos demais.

**Outra resposta defensável.** Começar pelo contrato e pelas condições, porque os atrasos afetam os seis hospitais, e deixar o isolamento para o segundo semestre. Precisa justificar por que aceita mais meses de queda.

**Critérios de correção (10 pontos).** Liga cada tipo de falha ao remédio certo: 3. Converte a exigência do hospital em número e propõe medir: 2. Põe o rastro de autoria no núcleo: 1. Cuida da briga entre peças, e não só da fronteira com o núcleo: 1. Trata o hospital como parte do acordo, com aviso e recurso: 1. Diz o que recusa, com motivo: 1. Dá condição de revisão com número: 1.
:::

## Um projeto de pesquisa pequeno e viável
**Pergunta.** Em um ecossistema de plug-ins, que proporção das incompatibilidades poderia ser recusada na entrada, por um manifesto, e que proporção só aparece em uso?

**Método.** Escolha um produto aberto com repositório de peças. Colete 150 relatos de incompatibilidade já resolvidos. Duas pessoas classificam cada um, em separado: oferta que faltou, exigência nova, significado mudado, recurso disputado ou outra causa. Para as duas primeiras, verifique se um manifesto com versões teria recusado a peça.

**Medida.** A fração evitável na entrada, com intervalo de confiança, e a concordância entre as pessoas.

**Ameaças.** Só há relato do que alguém notou e registrou. Peças abandonadas não aparecem. O conserto pode esconder a causa. E um produto só não representa os outros.

# lembrar
## O que se sabe, e com que firmeza
| Afirmação | De onde vem a confiança |
|---|---|
| O custo da fronteira depende do núcleo e da frequência, e não só da ideia | Medidas repetidas por grupos diferentes, de 1993 a 2024 |
| Isolar reduz o alcance de quase toda falha e elimina menos da metade | Um estudo de 112 casos, feito por parte interessada, com tabela aberta |
| Uma cerca bem testada segura quase toda queda de peça | Um experimento com 3,2 milhões de defeitos injetados, em um sistema só, por quem o criou |
| Peças que cumprem o contrato ainda brigam entre si | Demonstração curta e um estudo com 110 casos |
| Avisar não é suficiente para que uma função retirada deixe de ser usada | Mediana de 873 dias em 500 plug-ins de um só ecossistema |
| O dono do núcleo ganha poder sobre quem estende | Argumento da aula, com casos; sem medida |

## Três perguntas de projeto que resumem a aula
**O que o núcleo pode ignorar?** Cada nome próprio que aparece nele é uma variação que escapou.

**Contra o quê é a cerca?** Recusa, travamento, invasão e valor plausível pedem respostas diferentes. A última não tem cerca.

**Quem confere usa o mesmo contrato que executa?** Se houver dois lugares dizendo quantos campos existem, um deles vai errar primeiro.

## O que ainda está em aberto
**O tempo.** Heiser e Elphinstone apontam o uso do processador como a última política que nenhum núcleo da família conseguiu pôr para fora de modo satisfatório [@heiser2016, p. 26]. Em produtos, o equivalente é dividir com justiça o tempo entre plug-ins. Para investigar: medir a espera de cada peça quando uma vizinha abusa. Ameaça: o resultado depende da carga escolhida.

**A quebra que ninguém vê.** Uma revisão sistemática de 2026, com 97 estudos sobre mudanças que quebram quem depende, conclui que achar quebras de **forma** está bem resolvido e achar quebras de **comportamento**, em escala, continua em aberto. Também descreve o número de versão como sinal pouco confiável, porque versões que prometem compatibilidade quebram com frequência [@chen2026, p. 1 e 3]. É uma versão ainda sem revisão por pares. Para um contrato de extensão, a consequência é prática: exemplos executáveis valem mais do que o número.

**A compatibilidade como limite real.** A equipe do HongMeng conta que cumprir a especificação não foi suficiente, porque os programas dependem de qualquer comportamento observável, e que só testes em larga escala revelaram as diferenças [@chen2024, p. 478]. Quanto de um contrato é o que está escrito, e quanto é o que as peças já descobriram? Não encontramos, nesta busca, uma medida disso em produtos com plug-ins.

## O que mudaria a conclusão desta aula
Se isolar passasse a custar quase nada em qualquer produto, a coluna do meio das decisões sumiria, e o padrão deveria ser o muro. A tendência das medidas vai nessa direção: a página pública do seL4, lida em 29 de dezembro de 2026, mostra uma chamada a um servidor em outro espaço de memória entre 372 e 794 ciclos, conforme o processador [@sel4perf2026]. A três bilhões de ciclos por segundo, é menos de um terço de microssegundo. Os números são do próprio projeto e usam a melhor configuração dele.

O que continuaria de pé é a parte que não é de máquina: descobrir o contrato certo, manter a promessa e conviver com quem depende dela.

## Leve com você
Antes de criar um encaixe, espere a segunda variação. Antes de aceitar uma peça, pergunte o que ela pode estragar. E, antes de mudar o contrato, conte quantas pessoas de fora vão trabalhar por causa disso.
