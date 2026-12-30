# ideia
## Três definições de gargalo que podem apontar para três lugares
A primeira passada usou o caso mais limpo: quatro etapas em fila, capacidades muito diferentes e nenhum imprevisto. Ali, a etapa de menor capacidade, a que tem a maior fila e a que mais rende quando melhora são a mesma. Fora desse caso, as três se separam, e boa parte das brigas sobre "quem é o gargalo" é uma briga de definições.

::: definicao Restrição, por três caminhos
- **Pela capacidade.** É o recurso cuja capacidade é igual ou menor que o que se pede dele.
- **Pelo acúmulo.** É a etapa diante da qual o trabalho se junta.
- **Pelo efeito.** É a etapa em que um pequeno aumento de capacidade mais aumenta o resultado do sistema inteiro.
:::

A primeira definição é a dos livros de Eliyahu Goldratt. Ela aparece assim, com a fonte, em um estudo de Moshe Bar Niv, Zvi Lieber e Boaz Ronen sobre tribunais [@barniv2010, p. 267]. A segunda é o conselho prático que a aula dá: olhe onde se acumula. A terceira vem da engenharia de sistemas. Desde os anos 1990, Semyon Meerkov e colegas chamam de gargalo a máquina com o maior efeito na produção do sistema. Como esse efeito é difícil de medir com a linha funcionando, eles usam uma regra indireta, baseada em quanto cada máquina fica bloqueada ou sem material [@biller2008, p. 14889]. Stephan Biller e os coautores tiram dessa definição uma consequência que as outras duas não veem: o gargalo pode mudar de máquina porque a **qualidade** das peças mudou, com todas as capacidades iguais às de antes [@biller2008, p. 14888].

Esta aula usa a terceira como **significado** e as outras duas como **pistas**. O motivo é o dinheiro. Quem procura a restrição quer saber onde o próximo real rende mais, e só a definição pelo efeito responde a isso.

| Situação | Menor capacidade | Maior fila | Maior efeito |
|---|---|---|---|
| Loja da aula, no começo | foto | foto | foto |
| Etapa anterior trabalha em lotes grandes | outra | a que recebe os lotes | talvez a que faz os lotes |
| Todas com capacidade parecida e dias variáveis | nenhuma se destaca | muda de dia para dia | todas têm algum efeito |
| Chegam menos peças do que se pode fazer | a menor da loja | nenhuma | a entrada |

## Nem toda restrição é uma máquina ou uma pessoa
A última linha da tabela já fugiu do galpão. Bar Niv e colegas separam quatro tipos [@barniv2010, p. 268-269].

1. **De recurso.** A foto da loja. Um especialista. Uma sala de cirurgia.
2. **De mercado.** Falta pedido, ou falta peça para vender. É onde a loja chega no fim da parte sobre o que dá errado.
3. **De política.** Uma regra que ninguém revê: "só publicamos às sextas", "todo pedido passa por três assinaturas".
4. **Postiça.** Um recurso barato que trava um caro. O exemplo deles é a juíza que digita os próprios despachos porque falta quem digite.

A dissertação de Fernando de Souza, na USP, registra uma observação de Goldratt que muda a ordem da procura: na maioria das vezes, a restrição física é reflexo de um comportamento ou de um procedimento da organização [@souza1997, p. 6]. Na loja, Lia não fotografa seis peças porque alguém decidiu, sem dizer, que limpar e arrastar é trabalho de quem fotografa. A câmera é a restrição visível. O combinado silencioso é a de trás.

Pieter Pretorius levou isso adiante. Para ele, os cinco passos foram escritos para restrições físicas. Se a restrição é uma política ruim, não faz sentido "aproveitá-la melhor" nem "alinhar o resto a ela". O passo certo é trocar a política [@pretorius2013, p. 5-7 do PDF]. A observação evita um absurdo comum: a equipe que organiza o trabalho inteiro em volta de uma aprovação que ninguém lembra por que existe.

## A ideia é velha, e a disputa sobre o que há de novo também
Que o mais escasso manda no todo é uma observação antiga. Na agronomia ela tem nome de lei. A planta cresce conforme o nutriente que mais falta, e acrescentar os outros não adianta. O princípio costuma ser atribuído a Justus von Liebig. Rienk van der Ploeg, Wolfgang Böhm e Mary Beth Kirkham defendem que Carl Sprengel o publicou antes, em 1828, e propõem dividir o nome entre os dois [@vanderploeg1999].

A versão de Goldratt nasceu longe da lavoura. Em 1979, ele lançou um programa de computador para programar fábricas. Kevin Watson, John Blackstone e Stanley Gardiner contam essa história em uma revisão de mais de quatrocentos textos. O programa vinha em uma caixa lacrada, e a fábrica recebia o plano sem saber como ele tinha sido feito. Algumas estações ficavam ocupadas e outras, paradas. Os operários eram avaliados pela eficiência individual. Resultado previsível: ignoravam o plano e produziam para o estoque, para não parecerem ociosos [@watson2007, p. 390].

O romance *A Meta*, de 1984, foi escrito em boa parte para resolver esse problema de convivência: explicar às pessoas por que uma máquina parada pode ser a decisão certa [@watson2007, p. 391]. Os cinco passos da aula vieram depois. A ordem importa. **O método nasceu de um fracasso de implantação, e o que faltava era conversa, não algoritmo.**

E o que há de novo? Samuel Cogan, em um congresso brasileiro de custos, lembra que calcular o ganho por unidade do recurso escasso já estava nos livros de contabilidade de custos antes de Goldratt [@cogan2004, p. 6 do PDF]. Dan Trietsch é mais duro: diz que o conjunto é um bom roteiro para focar, com histórico respeitável, e que não é uma teoria nem é obrigatório, ao contrário do que a propaganda afirma [@trietsch2005]. Watson e colegas respondem de outro lugar. Para eles, o mérito está em juntar peças conhecidas sob uma base comum e prática [@watson2007, p. 400].

A leitura desta aula: as peças são antigas, a ordem dos cinco passos é uma contribuição útil, e a palavra "teoria" promete mais do que entrega. O que segue separa o que se demonstra, o que se mediu e o que é experiência de quem aplica. O uso da mesma ideia para proteger prazos de projeto, com a corrente crítica, fica para as aulas [aula:critico] e [aula:buffer].

# imagine
## A ponte não conta que os carros têm motoristas
**Onde acerta.** Alargar a estrada antes da ponte aumenta a fila e não muda quantos atravessam. É a primeira regra da aula, visível de longe.

**Onde engana.** A ponte tem uma largura fixa. Uma pessoa não tem. Quem trabalha na etapa mais lenta acelera quando sente a fila crescer, cansa, erra, pede ajuda ou vai embora. A capacidade "3 por dia" da Lia é uma média de como ela trabalhou até agora, com as regras de até agora.

**O que esconde.** Na estrada, ninguém culpa a ponte. Em uma equipe, a etapa mais lenta tem nome e mesa. Dizer "o gargalo é a foto" em uma reunião soa como "o problema é a Lia". O caso da aula mostra o contrário: ela carrega um trabalho que era de outros. Uma forma mais justa e mais exata de falar é: "tudo passa pela foto; o que estamos pondo no caminho dela?".

# preveja
## Pensamos em acrescentar antes de pensar em tirar
A maior parte das pessoas acerta que dobrar o conserto não ajuda, depois de fazer a conta. O tropeço mais comum vem em seguida. Descoberta a foto, a ideia que aparece é comprar a segunda câmera. Tirar da Lia o que não é foto demora mais a ser lembrado.

Gabrielle Adams, Benjamin Converse, Andrew Hales e Leidy Klotz estudaram essa preferência em oito experimentos. Diante de um objeto, um texto ou uma situação para melhorar, as pessoas procuram primeiro o que acrescentar e deixam passar soluções que consistem em retirar. O efeito diminui quando a tarefa lembra que retirar é permitido, e aumenta quando a pessoa está com a cabeça ocupada [@adams2021]. Uma reunião no fim do dia, com a sala entupida de móveis, é um bom exemplo de cabeça ocupada.

Os cinco passos podem ser lidos como um antídoto para isso. O segundo, aproveitar, pergunta o que tirar. O quarto, aumentar, pergunta o que comprar. A ordem obriga a primeira pergunta. Essa leitura é desta aula; os experimentos não testaram o método.

## Olhar quem está mais ocupado aponta para o lugar errado
A segunda intuição que falha é procurar a pessoa mais cansada. Joana trabalha sem parar e não é o limite. Nuno espera a tarde inteira e parece ter sobra de gente. A ocupação diz quanto cada um trabalha. Ela não diz quanto esse trabalho chega ao fim.

A regra 3 de Goldratt e Fox separa as duas coisas: ativar um recurso é diferente de utilizá-lo [@watson2007, tabela 1]. Oito consertos por dia ativam a oficina. Três deles são utilizados. Os outros cinco viram obstáculo na porta da Lia.

É por isso que a medida individual atrapalha. Se a loja premia cada equipe pelo que produz, Joana tem um motivo honesto para encher a sala. Foi o que aconteceu nas fábricas do programa lacrado: ninguém sabotou nada, cada pessoa só fez o que a sua avaliação pedia [@watson2007, p. 390].

## Dividir por igual parece justo e quase não ajuda
A terceira intuição é repartir. "Um quarto do dinheiro para cada etapa." A aula recusa a opção em uma linha. Vale ver o tamanho da perda. Suponha que o dinheiro compre 4 unidades de capacidade diária. Uma para cada etapa leva a foto de 3 para 4, e saem 80 peças em 20 dias. As quatro na foto levam de 3 para 7, e saem 140. A primeira divisão soa equilibrada e entrega um quarto do ganho.

Justiça entre equipes é um valor sério. Ela tem lugar melhor que o orçamento de capacidade: na carga de trabalho, no reconhecimento e em quem é ouvido antes da decisão.

# rodar
## Sem imprevistos, o todo obedece ao menor número
A conta da reunião foi feita com exemplos. Ela vale para qualquer número de etapas.

::: teorema A linha sem variação
Etapas em sequência têm capacidades $c_1, \dots, c_n$ por dia, e chegam $a$ peças por dia. Há espaço livre entre elas e nenhuma variação. Depois de um período inicial, saem por dia
$$ s = \min(a, c_1, \dots, c_n) $$
e a fila antes da etapa $i$ cresce, por dia, $\min(a, c_1, \dots, c_{i-1}) - \min(a, c_1, \dots, c_i)$.
:::
::: demonstracao
Seja $s_i$ o que sai por dia da etapa $i$, com $s_0 = a$. A etapa não passa mais do que recebe nem mais do que pode. Se recebe mais do que pode, trabalha cheia e deixa fila; se recebe menos, passa tudo. Nos dois casos, $s_i = \min(s_{i-1}, c_i)$. Aplicando de 1 a $n$, $s_n = \min(a, c_1, \dots, c_n)$. O que sobra antes da etapa $i$ é $s_{i-1} - s_i$. $\blacksquare$
:::

Duas consequências explicam o que a loja viu. Aumentar uma capacidade que não é o mínimo não muda $s$. E a fila cresce diante de **toda** etapa que é mais lenta que todas as anteriores, e não só da mais lenta de todas. No galpão, o conserto (8) é menor que a entrada (9): há uma fila pequena ali também, de uma peça por dia. Quem para na primeira fila que encontra pode atacar a errada.

## Com dias bons e ruins, o todo entrega menos que o menor
Agora o caso real: cada etapa tem dias bons e dias ruins. *A Meta* ficou famosa por uma brincadeira com dados que mostra isso. Quatro pessoas em fila passam fósforos adiante, e cada uma passa no máximo o que o seu dado mandar. A média de um dado é 3,5. Quanto a fila entrega por rodada?

::: teorema A variação só tira
Se as capacidades de um dia são sorteadas, e não há peças guardadas entre as etapas, a saída média é $E[\min(C_1, \dots, C_n)]$, e
$$ E[\min(C_1, \dots, C_n)] \le \min(E[C_1], \dots, E[C_n]) $$
:::
::: demonstracao
Em qualquer sorteio, $\min(C_1, \dots, C_n) \le C_i$, para cada $i$. Tomando a média, $E[\min] \le E[C_i]$ para cada $i$, inclusive para o menor deles. $\blacksquare$
:::

O dia bom de uma etapa é desperdiçado quando coincide com o dia ruim de outra. O programa conta todos os casos do dado e depois simula a fila com espaço para guardar peças entre as etapas.

```python rodar
from itertools import product
from random import Random

FACES = range(1, 7)


def sem_espera(etapas):
    """Média do menor dado, contando todos os casos."""
    casos = product(FACES, repeat=etapas)
    return sum(min(c) for c in casos) / 6**etapas


def com_espera(dias, vezes=400):
    """Quatro etapas iguais, com espaço livre entre elas."""
    prontas = paradas = 0
    for semente in range(vezes):
        sorteio = Random(semente)
        filas = [0, 0, 0]
        for _ in range(dias):
            passa = sorteio.choice(FACES)
            for i in range(3):
                filas[i] += passa
                passa = min(sorteio.choice(FACES), filas[i])
                filas[i] -= passa
            prontas += passa
        paradas += sum(filas)
    return prontas / vezes / dias, paradas / vezes


for etapas in (1, 2, 4):
    print(f"{etapas} etapa(s), sem espera: {sem_espera(etapas):.2f} por dia")
for dias in (20, 200, 1000):
    media, paradas = com_espera(dias)
    print(f"4 etapas, {dias:4} dias com espera: {media:.2f} por dia, {paradas:.0f} peças paradas")
```

Quatro etapas *idênticas* de 3,5 entregam 1,76 quando nada pode ser guardado. A metade. Com espaço para guardar, a média sobe aos poucos na direção de 3,5, e o preço aparece na última coluna: peças paradas que não param de crescer. Não existe etapa mais lenta nesse exemplo. Ainda assim, há perda e há fila.

Essa é a regra que o caso sem imprevistos escondia. **Em uma linha com variação, igualar todas as capacidades é um mau alvo.** Goldratt e Fox puseram isso na primeira das suas nove regras: equilibre o fluxo, e não a capacidade [@watson2007, tabela 1].

## Onde uma unidade a mais rende mais
Volte à definição pelo efeito. O programa seguinte simula três etapas com variação diária e doze lugares de espera entre elas. Depois aumenta uma unidade em cada etapa, uma por vez, com os mesmos sorteios, e mede a diferença. É um cálculo do efeito que Meerkov e colegas usam na definição, feito no único lugar onde ele é barato: a simulação.

```python rodar
from random import Random

DIAS, ESPACO = 20_000, 12


def saidas(capacidades):
    """Linha com variação diária e 12 lugares entre etapas."""
    sorteio = Random(7)
    filas, total = [0, 0], 0
    for _ in range(DIAS):
        a, b, c = (int(sorteio.random() * (2 * m + 1)) for m in capacidades)
        saiu = min(c, filas[1])
        filas[1] -= saiu
        passou = min(b, filas[0], ESPACO - filas[1])
        filas[0] -= passou
        filas[1] += passou
        filas[0] += min(a, ESPACO - filas[0])
        total += saiu
    return total / DIAS


def ganhos(capacidades):
    base = saidas(capacidades)
    print(f"capacidades {capacidades}: saem {base:.2f} por dia")
    for i, nome in enumerate(("primeira", "segunda", "terceira")):
        maior = list(capacidades)
        maior[i] += 1
        ganho = saidas(maior) - base
        print(f"  mais 1 na {nome:8}: {ganho:+.2f}")


ganhos([8, 3, 10])
ganhos([6, 6, 6])
ganhos([7, 6, 7])
```

São três respostas diferentes.

- **Capacidades 8, 3 e 10.** Uma unidade na segunda rende quase uma peça por dia. Nas outras, nada. É o mundo da primeira passada.
- **Capacidades 6, 6 e 6.** Não há menor. Toda etapa rende um pouco, e a do meio rende mais, porque sofre com a falta de peças de um lado e com a falta de espaço do outro. A linha entrega 4,4, bem abaixo de 6.
- **Capacidades 7, 6 e 7.** A segunda é a menor e rende mais. As vizinhas, com folga de uma unidade, ainda rendem perto de 0,1 cada.

A frase "só a restrição altera o total" é verdadeira quando a diferença entre as etapas é grande, e aproximada quando é pequena. A loja da aula tem 3 contra 8. Ali a frase vale. Se algum dia a foto estiver em 9 e o conserto em 8, dê à frase o peso de uma aproximação e meça.

```svg alt="Três grupos de três barras com o ganho de uma unidade a mais em cada etapa. No grupo 8, 3, 10, só a barra do meio existe, com 0,87. No grupo 6, 6, 6 as três são pequenas e a do meio é um pouco maior. No grupo 7, 6, 7 a do meio é maior e as vizinhas são pequenas, mas existem." legenda="Cada grupo é uma linha com três etapas, e as capacidades estão embaixo. A altura é quantas peças a mais saem por dia quando aquela etapa ganha uma unidade. Quanto mais parecidas as capacidades, menos a palavra gargalo descreve a linha."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">O que rende uma unidade a mais</text><path d="M16 196H388" stroke="#94a3b8" stroke-width="2"/><text x="40" y="189" font-size="15" fill="#6aaeff" text-anchor="middle">0</text><rect x="64" y="65.5" width="28" height="130.5" rx="3" fill="#facc15"/><text x="78" y="58.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">0,87</text><text x="116" y="189" font-size="15" fill="#6aaeff" text-anchor="middle">0</text><text x="78" y="218" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">8 · 3 · 10</text><rect x="150" y="178.0" width="28" height="18.0" rx="3" fill="#6aaeff"/><text x="164" y="171.0" font-size="15" fill="#6aaeff" text-anchor="middle">0,12</text><rect x="188" y="170.5" width="28" height="25.5" rx="3" fill="#facc15"/><text x="202" y="163.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">0,17</text><rect x="226" y="178.0" width="28" height="18.0" rx="3" fill="#6aaeff"/><text x="240" y="171.0" font-size="15" fill="#6aaeff" text-anchor="middle">0,12</text><text x="202" y="218" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">6 · 6 · 6</text><rect x="274" y="184.0" width="28" height="12.0" rx="3" fill="#6aaeff"/><text x="288" y="177.0" font-size="15" fill="#6aaeff" text-anchor="middle">0,08</text><rect x="312" y="161.5" width="28" height="34.5" rx="3" fill="#facc15"/><text x="326" y="154.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">0,23</text><rect x="350" y="182.5" width="28" height="13.5" rx="3" fill="#6aaeff"/><text x="364" y="175.5" font-size="15" fill="#6aaeff" text-anchor="middle">0,09</text><text x="326" y="218" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">7 · 6 · 7</text><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">peças a mais por dia, etapa por etapa</text></svg>
```

::: experimento Quatro pessoas, um dado e um pote de clipes
Sente quatro pessoas em fila. A primeira tem um pote cheio de clipes. A cada rodada, cada pessoa joga o dado e passa adiante no máximo o número que saiu, limitado ao que tem na mesa. Anote quantos clipes chegam ao fim em 20 rodadas e quantos ficaram no meio. A simulação acima prevê, em média, perto de 54 no fim e 16 no meio. Depois dê dois dados a três das pessoas e um só à outra, e compare. O lugar onde os clipes se juntam deixa de ser surpresa.
:::

# linhas
## Passo um, achar: leia quem está travado e quem está à toa
A definição pelo efeito pede um experimento que ninguém quer fazer: aumentar cada etapa e ver o que muda. A regra das setas, de Meerkov e colegas, usa dois estados que se veem de longe [@biller2008, p. 14889].

- Uma etapa está **bloqueada** quando terminou e não tem onde pôr o resultado.
- Uma etapa está **faminta** quando está livre e não recebeu nada para fazer.

Leia a linha como quem segue setas. Se uma etapa vive bloqueada, o problema está depois dela. Se uma etapa vive faminta, o problema está antes. A restrição é o lugar para onde as setas dos dois lados apontam. Na versão medida, compara-se cada par de vizinhas: se a de antes fica bloqueada por mais tempo do que a de depois fica faminta, a seta vai para a frente; no caso contrário, para trás. A etapa de onde não sai nenhuma seta é o gargalo. Na loja, o conserto está bloqueado, porque a sala encheu, e a publicação está faminta. As duas setas se encontram na foto. Foi o que Pedro viu andando pelo galpão, sem nenhuma planilha.

```svg alt="Quatro caixas em fila: conferir, consertar, fotografar e publicar. Uma seta azul sai do lado do conserto, travado, para a direita; uma seta verde sai da publicação, à toa, para a esquerda. As duas se encontram embaixo de fotografar." legenda="Cada seta sai de uma etapa que não consegue trabalhar e aponta para onde está a causa. Travada olha para a frente; faminta olha para trás. A etapa para onde as setas apontam é a candidata a restrição."
<svg viewBox="0 0 400 208" font-family="system-ui"><rect width="400" height="208" fill="#0f1419"/><rect x="8" y="46" width="90" height="46" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="53" y="75" font-size="15" fill="#e6edf3" text-anchor="middle">conferir</text><rect x="106" y="46" width="90" height="46" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="151" y="75" font-size="15" fill="#e6edf3" text-anchor="middle">consertar</text><text x="151" y="114" font-size="15" fill="#6aaeff" text-anchor="middle">travado</text><rect x="204" y="46" width="90" height="46" rx="8" fill="#17202c" stroke="#facc15" stroke-width="4"/><text x="249" y="75" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">fotografar</text><rect x="302" y="46" width="90" height="46" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="347" y="75" font-size="15" fill="#e6edf3" text-anchor="middle">publicar</text><text x="347" y="114" font-size="15" fill="#34d399" text-anchor="middle">à toa</text><path d="M20 136H236" stroke="#6aaeff" stroke-width="3"/><path d="M236 136l-10 -6v12z" fill="#6aaeff"/><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.4s" repeatCount="indefinite" path="M20 136H236"/></circle><path d="M388 136H262" stroke="#34d399" stroke-width="3"/><path d="M262 136l10 -6v12z" fill="#34d399"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.4s" repeatCount="indefinite" path="M388 136H262"/></circle><path d="M249 124V98" stroke="#facc15" stroke-width="3"/><path d="M249 94l-6 11h12z" fill="#facc15"/><text x="128" y="162" font-size="15" fill="#6aaeff" text-anchor="middle">travado olha à frente</text><text x="325" y="162" font-size="15" fill="#34d399" text-anchor="middle">à toa olha atrás</text><text x="200" y="194" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">as setas se encontram na foto</text><text x="200" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">o trabalho anda para a direita</text></svg>
```

A leitura tem três armadilhas em trabalho de escritório.

**Ninguém parece à toa.** Uma pessoa sem trabalho no fluxo principal arruma outro. Nuno responde mensagens à tarde e parece ocupado. A pergunta certa é: "o que você faz quando não chega nada de antes?".

**O bloqueio fica escondido.** Se a etapa pode empilhar sem limite, ela nunca trava. Empilha. É o caso dos cem móveis, até a porta não abrir. Em um sistema digital, a sala não enche nunca, e o sinal só aparece se alguém puser um limite ou olhar a idade dos itens.

**A fila pode ser de lote.** Se a etapa anterior entrega tudo na sexta, a seguinte tem fila na segunda e folga na quinta. A fila média é grande e a capacidade sobra. Conte a fila em dias diferentes antes de concluir.

Quando as pistas discordam, volte à definição. Imagine cada etapa com um dia a mais de trabalho por semana, uma por vez, e pergunte o que chegaria ao fim. Muitas vezes a resposta fica clara só de tentar respondê-la.

## Passo dois, aproveitar: abra o dia da restrição e conte os minutos
Antes de comprar, a loja quer saber quanto a foto faria se Lia só fotografasse. Uma conta pequena organiza a conversa. A capacidade diária de uma etapa é

$$ c = \frac{H \times u \times q}{t} $$

em que $H$ são as horas disponíveis, $u$ é a fração delas usada no trabalho que só aquela etapa faz, $q$ é a fração das peças que saem boas de primeira e $t$ é o tempo por peça. Os números abaixo são inventados, para um dia de 8 horas.

| Situação | Horas | Fração em foto | Boas de primeira | Horas por foto | Fotos por dia |
|---|---|---|---|---|---|
| Hoje | 8 | 50% | 90% | 1,2 | 3,0 |
| Sem limpar nem arrastar | 8 | 90% | 90% | 1,2 | 5,4 |
| E só peça já conferida | 8 | 90% | 100% | 1,2 | 6,0 |
| Segunda câmera, sem mudar nada | 16 | 50% | 90% | 1,2 | 6,0 |

As duas últimas linhas chegam ao mesmo lugar. Uma custa uma câmera e um salário. A outra custa meia hora de conversa e algum trabalho da oficina. A tabela não prova que a mudança de rotina dará 6. Ela diz quanto a loja está deixando de saber quando compra primeiro.

A metade do tempo perdida não é exagero de exercício. Bar Niv e colegas estimam em cerca de 50% o tempo de profissionais do conhecimento gasto no que não é a sua contribuição própria, e dizem que os juízes israelenses que ouviram relataram proporção parecida: audiências adiadas, processos incompletos, tarefas que a secretaria poderia fazer [@barniv2010, p. 270]. É uma estimativa dos autores e uma percepção de quem respondeu, e não uma medição com relógio.

O fator $q$ merece um passo próprio. Uma peça com defeito que passa pela foto gasta a hora mais cara da loja para ser jogada fora. A mesma peça recusada na conferência gasta uma hora que sobrava. Daí a regra: **confira antes da restrição, e não depois.** O nome usado nos tribunais é kit completo. Só começa a audiência o processo que tem tudo. Dos 94 dirigentes e juízes consultados, 32 disseram que trabalhar com o processo completo nas audiências de prova melhoraria o desempenho em mais de 20% [@barniv2010, p. 274].

## Uma fábrica brasileira com sete máquinas abaixo da meta
O manual fala em *a* restrição. A dissertação de José Carlos Martins Júnior, na USP, mostra o que acontece quando a demanda cresce e várias etapas ficam curtas ao mesmo tempo. O cliente passou a pedir uma peça a cada 36,6 segundos. Sete equipamentos da linha eram mais lentos que isso. Trabalhar também nas horas paradas de domingo daria 3,5% a mais, e não resolvia [@martins2009, p. 112-114].

A equipe tratou máquina por máquina, dando prioridade ao que pedisse menos investimento, viesse mais rápido e fosse menos difícil [@martins2009, p. 97].

| Equipamento | Segundos por peça, antes | Depois | O que mudou |
|---|---|---|---|
| Injetora 160 | 43,4 | 36,0 | curso do molde menor e fechamento mais rápido |
| Fornos | 47,3 | 34,8 | uma quarta prateleira dentro do forno |
| Máquina 110 | 46,5 | 29,4 | retirada de uma espera que o programa fazia sem precisar |
| Máquina 140 | 48,8 | 35,1 | esperas internas do programa, e um sinal para o operador |
| Máquina 80 | 39,5 | 36,2 | estoque de proteção; depois, uma bancada nova |
| Máquina 30 | 48,8 | 36,1 | ajustes provisórios, até chegar outra igual |
| Máquina 60 | 48,8 | 32,8 | ajustes provisórios, até chegar outra igual |

Os tempos são os efetivos, já com as paradas [@martins2009, p. 115-129].

Quatro das sete chegaram à meta sem comprar outra máquina. A máquina 110 é a mais instrutiva. Parte do ciclo dela era esperar: o programa segurava a pressão por oito segundos depois de atingi-la, e sete deles não serviam para nada [@martins2009, p. 126-127]. Ninguém tinha olhado, porque a máquina parecia trabalhar. É a Lia arrastando móveis, em versão de metal.

As máquinas 30 e 60 contam o resto. A equipe acelerou a rotação para ganhar tempo, com efeitos colaterais que fizeram a mudança ser desfeita quando a máquina nova chegou [@martins2009, p. 118-121]. Aproveitar mais tem um limite, e passar dele cobra em desgaste. **Uma melhoria que ninguém quer manter é um empréstimo, e é bom saber disso no dia em que se assina.**

O autor participou do trabalho, e o estudo é de uma linha só. Os tempos foram medidos, o que o põe acima da média dos relatos. A dissertação não informa o ganho em dinheiro nem compara com uma linha sem o método.

## Pergunte à restrição o que a ajudaria
Antes de desenhar a mudança, a loja perguntou a Lia. O estudo dos tribunais fez isso com 94 pessoas que ocupam o recurso raro, e as respostas não foram as que uma direção chutaria [@barniv2010, tabela 2].

| Mudança | Quantas esperam ganho acima de 20% |
|---|---|
| Mais assessores jurídicos | 54 |
| Eliminar restrições postiças e de política | 33 |
| Processo completo nas audiências de prova | 32 |
| Audiências seguidas ou próximas | 27 |
| Decisões mais curtas, na maioria dos casos | 26 |
| Menos tempo perdido na sala | 17 |
| Mais estagiários | 9 |

Mais da metade aposta em gente que faça o trabalho ao lado do dela. Os estagiários, que também são ajuda, ficam no fim da lista: quem precisa ser ensinado gasta a hora rara antes de devolvê-la. As demais opções custam pouco.

São opiniões, colhidas em oficinas dadas pelos autores do método, com um grupo que já tinha ouvido a teoria. Servem para escolher o que testar primeiro. O valor maior da pergunta é outro: quem ocupa a restrição conhece as interrupções que nenhuma planilha registra.

## A hora da restrição tem preço, e a das outras vale zero
Suponha agora que a foto continue limitada e que a loja possa escolher **quais** peças fotografar. Uma mesa dá 90 de ganho e ocupa uma hora de foto. Um armário dá 200 e ocupa três. O armário parece melhor. Por hora de foto, ele rende 67, e a mesa rende 90.

::: teorema Com uma restrição só, ordene pelo ganho por unidade dela
Há $C$ horas do recurso limitado. A peça do tipo $j$ dá ganho $g_j$, usa $h_j > 0$ horas dele e tem no máximo $d_j$ pedidos. Se é possível fazer frações de peça, o maior ganho se obtém atendendo os tipos em ordem decrescente de $g_j/h_j$, até as horas acabarem.
:::
::: demonstracao
Suponha um plano em que sobra pedido não atendido de um tipo $a$ e há horas gastas em um tipo $b$, com $g_a/h_a > g_b/h_b$. Passe $\varepsilon$ horas de $b$ para $a$. O uso do recurso não muda, e o ganho aumenta $\varepsilon\,(g_a/h_a - g_b/h_b) > 0$. Logo o plano não era o melhor. No melhor plano não existe tal par, e isso é a ordem do enunciado. $\blacksquare$
:::

A palavra **ganho** aqui é a da contabilidade associada à teoria: o que entra pela venda menos o que se paga a terceiros por aquela peça, como a madeira. Salários e aluguel ficam de fora, porque não mudam com a escolha de hoje. Cogan mostra que essa conta coincide com a margem por unidade de fator limitante dos livros de custos [@cogan2004, p. 6 do PDF].

A contrapartida é a frase mais famosa das nove regras: uma hora economizada fora do gargalo é uma miragem [@watson2007, tabela 1]. Ela pode ser demonstrada.

::: teorema Folga não vale nada
Considere um plano que maximiza um ganho linear sujeito a limites lineares de recursos. Se, no melhor plano $x^*$, um recurso tem folga, aumentar a quantidade dele não aumenta o ganho máximo.
:::
::: demonstracao
Suponha que, com mais desse recurso, exista um plano $x'$ de ganho maior. Considere os planos $x_\varepsilon = (1-\varepsilon)x^* + \varepsilon x'$. Os outros recursos são respeitados, porque $x^*$ e $x'$ os respeitam e os limites são lineares. O recurso com folga também é respeitado, sem aumento nenhum, se $\varepsilon > 0$ for pequeno. O ganho de $x_\varepsilon$ é maior que o de $x^*$, porque é uma média pesada com o de $x'$. Então $x^*$ não era o melhor, contradição. $\blacksquare$
:::

Economistas chamam de **preço-sombra** o quanto o ganho máximo aumenta com uma unidade a mais de um recurso. O teorema diz que o preço-sombra do que sobra é zero. É a versão exata da definição pelo efeito, em um mundo sem sorteios. Cabe um aviso, na mesma linha da simulação: com dias variáveis, o recurso que sobra **em média** pode faltar **hoje**, e o seu valor deixa de ser zero.

## O custo por peça esconde a restrição
Pedro recebe todo mês o custo médio por peça consertada. A equipe da oficina custa 200 por dia, faz 8 peças, e o relatório mostra 25 por peça. Os números são inventados. Veja o que o mesmo relatório diria de cada decisão, em 20 dias, com a sala vazia no início.

| Decisão | Custo por conserto | Peças no site | Peças na sala |
|---|---|---|---|
| Hoje: conserto em 8, foto em 3 | 25 | 60 | 100 |
| O conserto para e segue a foto, em 3 | 67 | 60 | 0 |
| A foto vai a 6 e o conserto a acompanha, em 6 | 33 | 120 | 0 |
| A foto vai a 6 e o conserto continua em 8 | 25 | 120 | 40 |

O relatório dá a melhor nota à situação que entope a sala e reclama das duas em que a loja se organizou. O defeito está no divisor. "Peças consertadas" inclui as que ninguém vai ver.

A contabilidade ligada à teoria troca a pergunta por três, sobre o todo: quanto **ganho** entra por mês, quanto dinheiro está preso em **estoque** e quanto custa manter a casa aberta. Uma decisão é boa quando melhora o conjunto. A equipe da oficina custa 200 por dia nas quatro linhas; o que muda é o que sai e o que fica parado.

Watson e colegas apontam que essa contabilidade também tem problemas próprios. Goldratt usou palavras antigas com sentidos novos, e muitos artigos definem ganho de forma incompleta, como preço menos matéria-prima [@watson2007, p. 398]. O artigo de Cogan lembra que o cálculo central já existia [@cogan2004, p. 6 do PDF]. E há um limite de prazo: tratar salário como fixo é razoável para decidir a semana e errado para decidir o ano. **Use a conta do ganho para escolher o que passa pela restrição nesta semana. Use a conta completa para decidir se a loja deve existir com este tamanho.**

## Com dois limites, a ordem simples erra
Na loja, a foto tem 40 horas na semana e o conserto, 60. Há três tipos de peça, cada um com até 25 pedidos. Os dois recursos estão apertados. O programa enche a semana pela ordem de ganho por hora de um recurso, depois pela do outro, e por fim testa todas as combinações. Os números são inventados.

```python rodar
from itertools import product

# por peça: ganho, horas de foto, horas de conserto
PECAS = {"mesa": (90, 1, 3), "cadeira": (60, 1, 1), "armário": (200, 3, 2)}
FOTO, CONSERTO, PEDIDOS = 40, 60, 25


def total(quantas):
    linhas = list(zip(quantas, PECAS.values()))
    foto = sum(q * p[1] for q, p in linhas)
    conserto = sum(q * p[2] for q, p in linhas)
    if foto > FOTO or conserto > CONSERTO:
        return -1
    return sum(q * p[0] for q, p in linhas)


def pela_restricao(coluna):
    """Enche pela ordem de ganho por hora do recurso."""
    ordem = sorted(PECAS, reverse=True, key=lambda n: PECAS[n][0] / PECAS[n][coluna])
    quantas = dict.fromkeys(PECAS, 0)
    for nome in ordem:
        while quantas[nome] < PEDIDOS:
            quantas[nome] += 1
            if total(quantas.values()) < 0:
                quantas[nome] -= 1
                break
    return total(quantas.values()), quantas


melhor = max(product(range(PEDIDOS + 1), repeat=3), key=total)
print("pela hora de foto:    ", *pela_restricao(1))
print("pela hora de conserto:", *pela_restricao(2))
print("melhor de todas:      ", total(melhor), dict(zip(PECAS, melhor)))
```

Seguir a hora de foto deu 1.800. Seguir a de conserto deu 2.660. A melhor combinação dá 2.980, e não é a ordem de nenhum dos dois recursos. Escolher só mesas usa pouca foto por peça e esgota o conserto na vigésima.

A falha é conhecida há décadas. Cogan relata o desacordo: um grupo de autores, nos anos 1990, sustentava que o método e a programação linear chegam ao mesmo resultado; Gerhard Plenert mostrou que, com vários recursos limitados, a otimização matemática é melhor. O próprio Cogan refez exemplos e concluiu pela equivalência [@cogan2004, resumo]. Um dos argumentos que ele reúne é que a diferença viria de exigir peças inteiras [@cogan2004, p. 16 do PDF].

O exemplo acima não depende disso. Se for permitido fazer frações, o melhor plano dá 3.000, com 14,3 mesas e 8,6 armários, e as duas ordens simples continuam abaixo, com 1.800 e 2.667. Há uma prova curta de que 3.000 é o máximo. Dê à hora de foto o preço de 60 e à de conserto o de 10. A mesa consome $60 + 3 \times 10 = 90$, exatamente o que rende. O armário consome $3 \times 60 + 2 \times 10 = 200$, também o que rende. A cadeira consome 70 e rende 60. Nenhum plano pode render mais que o valor das horas disponíveis: $40 \times 60 + 60 \times 10 = 3.000$. Esses são os preços-sombra da semana. Com dois limites, as duas horas têm preço, e o da foto é seis vezes o do conserto.

Vinicius Sobreiro e Marcelo Nagano, em artigo brasileiro, tratam o problema como o da mochila, um clássico da computação. Eles propõem uma regra melhor que uma anterior do mesmo estilo e a comparam com o ótimo. Nos problemas grandes, ela ficou em média 17% abaixo do ótimo, em segundos em vez de minutos [@sobreiro2013, p. 476]. É uma troca honesta e com número: rapidez contra um sexto do resultado.

**Para uma equipe:** com um limite claro, use a regra simples. Com dois limites próximos e muito dinheiro em jogo, chame quem saiba otimizar. Com dois limites próximos e pouco em jogo, teste três ou quatro combinações em uma planilha e escolha.

## Passo três, alinhar: o difícil é deixar parar
Alinhar o resto à restrição quer dizer que as outras etapas trabalham no ritmo dela. O método tem uma imagem para isso. A restrição é o **tambor**, que marca o passo. Uma pequena reserva antes dela é o **pulmão**. Um sinal que só libera trabalho novo quando a reserva baixa é a **corda**. Na loja: Lia dá o ritmo, há até 18 móveis na espera, e o conserto para quando a espera enche.

O 18 pode ser lido em dias. A aula [aula:littleproc] dá a conversão: 18 peças, com 6 saindo por dia, são 3 dias de proteção. Se o conserto costuma falhar por um dia, 3 é folga. Se uma peça de reposição leva uma semana para chegar, é pouco. O tamanho da reserva vem da duração das falhas que ela precisa cobrir, e a simulação da primeira passada mostra que cada lugar a mais protege menos que o anterior.

O passo parece fácil no papel e é o que mais dói. Ele pede que Joana, em alguns dias, deixe de consertar. Se ela for avaliada por peças consertadas, a regra a pune por colaborar. Por isso o alinhamento começa na medida: a oficina passa a responder por **"a foto nunca parou por falta de peça boa"**, e o tempo livre vai para limpar, transportar, treinar ou descansar. Sem mudar a medida, a corda dura duas semanas.

Limitar o trabalho aberto em todo o quadro, e não só antes de uma etapa, é um assunto parecido e tem aula própria, [aula:wip].

## Passo quatro, aumentar: até onde vale comprar
A loja aumentou a foto e o conserto virou o limite. Aumenta-se o conserto, e a entrada vira o limite. Seguido para sempre, o ciclo tem um destino estranho. Trietsch chama atenção para ele: o método proíbe equilibrar as capacidades, e o quarto passo, repetido, equilibra [@trietsch2005]. É uma contradição interna, e a simulação deu o motivo para se preocupar com ela. Uma linha equilibrada entrega bem menos do que as suas partes.

A saída é trocar "aumente a restrição" por "aumente até o ponto em que vale". Existe uma conta clássica para isso.

::: teorema Até quando comprar capacidade
A demanda diária sobre uma etapa é um número inteiro sorteado $D$. Cada unidade atendida dá ganho $p$, e cada unidade de capacidade custa $k$ por dia, usada ou não, com $k < p$. Passar a capacidade de $K$ para $K+1$ compensa exatamente quando
$$ \Pr[D > K] > \frac{k}{p} $$
:::
::: demonstracao
A unidade a mais só atende alguém nos dias em que $D \ge K + 1$, isto é, $D > K$. Nesses dias ela rende $p$; nos outros, nada. O ganho médio que ela traz é $p \Pr[D > K]$, e o custo é $k$. Compensa quando o primeiro passa o segundo. Como $\Pr[D > K]$ diminui quando $K$ aumenta, compra-se até a primeira vez em que a desigualdade falha. $\blacksquare$
:::

A probabilidade $\Pr[D > K]$ é a chance de aquela etapa ser o limite em um dia qualquer. Trietsch a chama de **criticidade** e propõe que ela acompanhe o valor econômico de cada recurso: o que é caro pode ser o limite com frequência; o que é barato, quase nunca [@trietsch2007]. No modelo de uma etapa, a regra dele é o teorema acima.

Um exemplo. Uma câmera reserva custa 10 por dia, e cada dia sem foto perde 100. Vale comprar enquanto a chance de precisar dela passar de 10%. Já uma pessoa especialista que custa 80 por dia só se justifica se fizer falta em mais de 80% deles. Daí uma orientação que o quinto passo não dá: **escolha onde quer que a restrição fique.** Deixe-a no recurso caro e raro, e dê folga aos baratos. A restrição postiça dos tribunais, a digitação que segura a juíza, é uma criticidade no lugar errado.

```svg alt="Duas barras. A câmera reserva, barata, tem barra curta de 10% dos dias como limite. A especialista, cara, tem barra longa de 80% dos dias." legenda="A barra mostra até que parcela dos dias compensa deixar cada recurso ser o limite. A conta é custo por dia dividido pelo que se perde quando ele falta. Recurso barato que trava o caro com frequência é dinheiro mal distribuído."
<svg viewBox="0 0 400 214" font-family="system-ui"><rect width="400" height="214" fill="#0f1419"/><text x="20" y="28" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Até quando vale conviver com a falta</text><text x="20" y="64" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">câmera reserva: custa 10, a falta custa 100</text><rect x="20" y="74" width="300" height="24" rx="4" fill="#17202c" stroke="#4b5968"/><rect x="20" y="74" width="30" height="24" rx="4" fill="#34d399"/><text x="332" y="92" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">10%</text><text x="20" y="134" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">especialista: custa 80, a falta custa 100</text><rect x="20" y="144" width="300" height="24" rx="4" fill="#17202c" stroke="#4b5968"/><rect x="20" y="144" width="240" height="24" rx="4" fill="#f472b6"/><text x="332" y="162" font-size="16" fill="#f472b6" text-anchor="start" font-weight="700">80%</text><text x="20" y="202" font-size="15" fill="#a9b7c6" text-anchor="start">parcela dos dias em que pode ser o limite</text></svg>
```

# quebre
## Quando a restrição é um conflito entre duas razões boas
A loja concorda que Lia deve só fotografar. Duas semanas depois, ela voltou a arrastar móveis. Ninguém desobedeceu. A oficina entrega a peça no lugar quando dá tempo, e nem sempre dá.

Para casos assim, a teoria tem uma ferramenta que a primeira passada não mostrou. Chama-se **nuvem**, ou diagrama de resolução de conflitos. A dissertação de Eduardo Katayama, na USP, a apresenta com um exemplo de software: a equipe quer vender mais, e por isso precisa de funções novas depressa; também quer vender mais, e por isso precisa de qualidade. As duas necessidades servem ao mesmo objetivo e pedem ações opostas [@katayama2011, p. 27-28]. O método manda escrever as suposições que ligam cada caixa à seguinte e procurar a que é falsa.

Na loja, fica assim.

| Caixa | De um lado | Do outro |
|---|---|---|
| Objetivo comum | Mais peças boas no site | Mais peças boas no site |
| O que cada lado precisa | A foto não parar | O conserto manter o ritmo |
| O que cada lado faz | A oficina transporta a peça | A oficina só conserta |
| Suposição escondida | Só a oficina pode transportar | Todo minuto de conserto vira peça no site |

A suposição da direita é falsa: mais da metade das peças consertadas para na sala. A da esquerda também merece dúvida: a pessoa que publica passa a tarde esperando. Se Nuno transportar, o conflito some sem que ninguém ceda.

A nuvem é boa para tirar a conversa do "quem tem razão". O seu limite é que ela depende do que as pessoas aceitam escrever. Watson e colegas registram a crítica acadêmica: são ferramentas qualitativas, apoiadas em interpretação, e falta demonstrar que duas equipes com o mesmo problema chegam ao mesmo diagrama [@watson2007, p. 399]. Trate a nuvem como roteiro de conversa, e não como prova.

## Oitenta casos de sucesso e nenhum fracasso é uma notícia ruim
Pedro repetiu o investimento porque "da última vez funcionou". A literatura do método tem o mesmo problema, em escala maior.

Victoria Mabin e Steven Balderstone reuniram mais de 80 aplicações da teoria das restrições relatadas em livros e artigos. Encontraram melhorias grandes e, apesar de busca extensa, **nenhum relato de fracasso** [@mabin2003]. Os números médios circulam muito: prazo de entrega 70% menor, em 32 observações; tempo de fabricação 65% menor, em 14; estoque 49% menor, em 32; ganho ou receita 63% maior, em 22, deixando de fora um caso de 600% [@watson2007, p. 400].

Dezessete anos depois, a revisão de Alan Bacelar-Silva, James Cox e Pedro Rodrigues sobre saúde achou 42 implantações. Todas relataram resultado positivo [@bacelar2020]. Os autores foram atrás dos vídeos de congressos da área justamente para reduzir o viés de publicação [@bacelar2020, método]. O congresso, porém, é o da organização que certifica quem aplica o método. Procurar fracassos ali tem pouca chance de dar certo.

Fracassos existem. A revisão de Watson e colegas conta um do começo da história: uma fábrica de doces processou a empresa que vendia o programa, alegando que o produto não servia ao seu caso. O processo terminou em acordo [@watson2007, p. 390]. O mesmo texto diz que várias fábricas tiveram problemas para implantar. Nada disso aparece em uma coleção de casos de sucesso.

Quanto a ausência de fracassos distorce? O programa supõe que o resultado de cada empresa é o efeito verdadeiro mais uma oscilação grande de sorte e contexto, e que só vira relato quem melhorou mais de 20%. Os números são inventados; o mecanismo é real.

```python rodar
from random import Random


def mudancas(verdadeira, quantas=10_000):
    """Resultado de cada empresa, em %: efeito real mais acaso."""
    sorteio = Random(3)
    return [sorteio.gauss(verdadeira, 30) for _ in range(quantas)]


def media(valores):
    return sum(valores) / len(valores)


def relatos(verdadeira):
    todas = mudancas(verdadeira)
    contadas = [m for m in todas if m > 20]
    parte = 100 * len(contadas) / len(todas)
    print(
        f"efeito real {verdadeira:2}%: {parte:.0f}% "
        f"viram relato, com média de {media(contadas):.0f}%"
    )


for verdadeira in (0, 10, 30):
    relatos(verdadeira)
```

Com efeito verdadeiro **zero**, os relatos publicados mostram melhoria média de 38%. Com efeito de 30%, mostram 48%. Olhando só para os relatos, os dois mundos se parecem muito. Daí o que se pode dizer com honestidade: os casos provam que o método *pode* acompanhar grandes melhorias. Não provam quanto dele é efeito do método, nem com que frequência falha.

::: limite O que faltaria para saber
Grupos comparáveis, com e sem a intervenção, escolhidos antes do resultado. Registro do plano antes de começar. Medida feita por quem não vendeu o projeto. Não encontramos nesta busca um ensaio desse tipo para os cinco passos em equipes de conhecimento.
:::

## O resultado de poucas semanas foi embora com uma pessoa
Os mesmos autores da revisão em saúde publicaram depois um caso com uma franqueza rara. Um médico aplicou os cinco passos na sua clínica de exames de olho. A restrição era ele: conseguia examinar cinco pessoas por hora, desde que não parasse para resolver problemas que outros podiam resolver. A agenda de cada período passou de 12 para 15 vagas de imediato e chegou a 18 quatro semanas depois. A quantidade de pacientes atendidos subiu 64%, quase sem gasto [@bacelar2022, resumo e seção 3].

Alguns meses depois, o médico mudou de país. As regras começaram a se desfazer. Não havia descrição escrita das funções nem outra pessoa preparada para conduzir a mudança. Nas limitações, os autores contam que chefias e equipe receberam pouco ou nenhum treinamento no método [@bacelar2022, seções 3 e 4.1].

Leia as duas metades. A primeira é o tipo de número que aparece em apresentação. A segunda explica por que tantos relatos param em "poucas semanas". Quando se mede só o começo, uma melhoria que dura e outra que evapora são iguais.

É pesquisa-ação: quem estuda participa da mudança, em um lugar só. Ela mostra com detalhe o que é possível, e não o que é provável. O que esta aula tira dela é um critério para a loja: a mudança de rotina só conta como feita quando está escrita, quando uma segunda pessoa sabe explicá-la e quando sobrevive às férias de quem a propôs.

## Teoria das restrições, Kanban ou Lean: os estudos se contradizem
A pergunta aparece em toda empresa que já tentou um dos três. Watson e colegas procuraram a resposta nas comparações entre a teoria das restrições e o sistema puxado de origem japonesa, o parente do Kanban. Acharam três resultados: estudos em que a teoria produz menos com mais estoque; estudos em que produz mais com menos; e um em que ela ganha com pouco estoque e perde quando há estoque de sobra para cobrir a variação [@watson2007, p. 398].

O diagnóstico deles é que procedimentos mal definidos levaram pesquisadores a conclusões opostas. O leitor fica sem saber se a diferença existe na prática [@watson2007, p. 398]. O terceiro resultado sugere uma leitura que concilia: o que decide é quanta variação existe e quanto espaço há para absorvê-la, e não o nome do método.

Na prática, as três abordagens fazem perguntas diferentes, e cabem na mesma parede.

| Pergunta | Quem pergunta melhor | Aula |
|---|---|---|
| Quanto trabalho deve estar aberto ao mesmo tempo? | Kanban | [aula:kanban] e [aula:wip] |
| O que a pessoa atendida valoriza, e o que é desperdício? | Lean | [aula:valor] e [aula:vsm] |
| Onde o próximo esforço rende mais? | Teoria das restrições | esta |

Uma equipe pequena pode usar o quadro da primeira, o passeio da segunda e a pergunta da terceira, sem escolher um time. Quem precisa escolher é quem vende treinamento.

## A capacidade muda quando as pessoas percebem o papel dela
A conta da aula trata "3 por dia" como propriedade da etapa. Um experimento de laboratório mostra por que isso engana. Kenneth Schultz e colegas puseram pessoas em linhas com muito ou pouco estoque entre as etapas. Com pouco estoque, quem era a causa da parada **acelerava**. A linha com pouco estoque produziu mais do que os modelos previam. Naquele experimento, o ganho de ritmo anulou por completo a perda causada pelas paradas [@schultz1998].

Isso corta dos dois lados. Há boa notícia: a reserva enorme que o modelo recomenda pode ser desnecessária. E há risco: a aceleração foi vista em laboratório. Ninguém mediu ali o que acontece com quem é a causa da parada todos os dias, durante um ano. Usar esse resultado para manter a Lia sob pressão vai além do que o estudo mostra.

## Quando a restrição é uma pessoa
O vocabulário do método veio de máquinas. "Explorar a restrição" é a tradução literal do segundo passo, e em português a palavra tem um sentido que ninguém deveria querer. Por isso a aula usa *aproveitar*. A troca de palavra não resolve tudo. Três danos são previsíveis.

**Saturação.** Se cada minuto da Lia é um minuto da loja, some a pausa, some a conversa, some o tempo de aprender. Uma pessoa ocupada em 100% do tempo não tem como absorver um imprevisto, e a fila antes dela explode, como mostra a teoria das filas citada em [aula:little]. O alvo é que ela não pare *por falta de peça boa*, e não que ela não pare.

**Poder e culpa.** Quem é a restrição ganha importância e perde férias. A equipe passa a depender dela, e qualquer atraso ganha o seu nome. A pergunta que protege as duas coisas é: **o que acontece se Lia faltar duas semanas?** Se a resposta é "a loja para", existe um risco maior que a fila, e ensinar outra pessoa vem antes de medir minutos.

**Alinhamento sem voz.** Alinhar significa que outras pessoas mudam o próprio dia em benefício de uma etapa. Na loja, foi Joana quem ofereceu a limpeza. Se Pedro tivesse mandado, a conta seria a mesma, e a semana seguinte seria outra. O texto sobre os tribunais discute impor horários a advogados e ao sistema prisional, porque o juiz tem poder legal para isso [@barniv2010, p. 270]. O artigo vê nisso uma vantagem. Vale fazer a pergunta que ele não faz: quanto tempo das outras pessoas está sendo gasto para poupar o da restrição, e alguém somou?

## O slide dizia "gargalo: Iolanda", e quarenta pessoas leram
"Eu estava no fundo da sala. Vi o meu nome antes de entender o gráfico."

Iolanda inspeciona soldas em um estaleiro que faz barcos de pesca. O caso é fictício, e os números também. Nenhum casco segue sem a liberação dela. Renan, consultor contratado para achar a restrição, achou: chegam 11 pedidos de liberação por dia, e ela faz 8. Em 30 dias úteis, a fila foi a 90. Ele escreveu o que mediu e projetou na reunião mensal, em vermelho.

A medida estava certa. A frase, não. Tudo passa pela inspeção; a inspeção não é uma pessoa.

### O que o slide não mostrava
Depois da reunião, Marta, que coordena os cascos, sentou ao lado dela com um caderno. Das 8 horas do dia, 3 vão embora procurando certificado de material que as frentes não anexam. E havia dois papéis que Renan não tinha pedido para ver. Em março e em agosto, Iolanda pediu a formação de uma segunda pessoa, por 14 mil reais. Evaristo, o diretor industrial, negou as duas vezes. No mesmo período, o estaleiro pagou 35 mil de multa por 14 dias de atraso.

Evaristo não foi descuidado. Em março, o banco cortou o crédito, e ele recusou tudo o que não fosse aço ou salário. Renan tinha dez dias de contrato e a obrigação de mostrar um achado. Nenhum dos dois quis ferir ninguém.

Falta um interesse, o mais delicado, e foi a própria Iolanda quem o disse a Marta: "se vier outra pessoa, eu perco as horas extras. E perco ser quem resolve". Ela recebe um quinto do salário em horas extras. Quem pede ajuda também pode temer que ela chegue. Dizer isso em voz alta não a torna culpada da fila; ajuda a desenhar uma saída que ela consiga aceitar.

### Pedir desculpa onde?
Renan quer se desculpar com ela, em particular. É decente e deixa quarenta pessoas com o slide na memória. Marta defende corrigir na mesma sala, na reunião seguinte. Aí aparece o que ninguém queria projetar: os dois pedidos negados. Quem paga essa correção é Evaristo.

Foram as duas coisas. Renan falou com ela no mesmo dia. Antes da reunião, Marta mostrou os papéis a Evaristo, sozinhos, e perguntou como ele queria contar. Ele escolheu contar: "a restrição é a inspeção. Pediram reforço duas vezes, e eu disse não, por caixa. Olhando a multa, disse não ao mais barato". O slide novo trazia as 3 horas de procura e o nome da regra que faltava: sem certificado anexado, o pedido não entra na fila.

**O preço.** Formar alguém tira 6 das 40 horas semanais de Iolanda durante quatro meses. Enquanto isso, se a procura por certificados não cair, ela libera perto de 6,8 por dia em vez de 8, e a fila cresce mais depressa. E o combinado sobre dinheiro custou ao estaleiro: a média das horas extras vira adicional de quem forma e assina, por escrito, com revisão em um ano. Outra inspetora poderia perguntar por que só ela.

### O que se sabe sobre concentrar perguntas em uma pessoa
Anna Velyka e Marco Guerzoni mapearam quem procura quem entre 303 profissionais de sinistros de uma seguradora italiana. O conhecimento se apoiava em poucas pessoas. Quanto mais pedidos uma delas recebia, menor a chance de a resposta ser avaliada com a nota máxima [@velyka2020, p. 18 e 21]. É um texto preliminar, sem revisão por pares que tenhamos encontrado, com notas dadas pelos próprios colegas em um momento só. Ele sustenta uma suspeita: a pessoa mais procurada piora por ser procurada. Não prova que tirar pedidos a faria melhorar.

Sobre a frase em vermelho, há dois experimentos de Jana Raver e colegas. Quem recebe uma crítica sem consideração, na forma e no conteúdo, tende a ver intenção de ferir, a culpar quem falou e a confiar menos nele [@raver2011]. Lemos o resumo. Renan não teve essa intenção, e o achado explica por que isso não o ajudou.

::: exercicio Troque o nome pela etapa
Um relatório que você vai apresentar diz: "O atraso é causado pelo Fausto, do jurídico, que demora a aprovar contratos". Reescreva a frase, diga o que verificaria antes da reunião e o que falaria a Fausto na véspera.
:::
::: solucao
Frase: "Os contratos esperam na aprovação jurídica: chegam mais do que uma pessoa consegue ler, e parte volta por falta de anexo". Antes: quantos chegam e saem, quanto do tempo dele é procura ou devolução, se alguém já pediu ajuda e o que ouviu. A Fausto: "amanhã vou mostrar que a fila está na aprovação. Quero que você veja antes e me diga o que está errado ou falta. Há algo que você já pediu e que eu deveria contar?"

**Correção, de 0 a 5.** A frase nova traz a etapa e um mecanismo, sem apagar o problema (1). Procura o que consome o tempo dele (1). Procura pedidos anteriores e quem respondeu (1). Fausto vê antes e pode corrigir (1). Não promete esconder o dado para agradá-lo (1).
:::

**Um degrau acima.** Uma principal procura, ao lado de toda restrição com nome de gente, o pedido de ajuda que alguém recusou. Uma diretora lê o slide de outro modo: o nome que falta ali é o dela. Ela deixou uma assinatura depender de uma pessoa, premiou quem sempre dava conta com mais horas extras e chamou isso de dedicação. Quem virou indispensável não se nomeou sozinha.

## Tribunais: um caso com medida, e o que o Brasil acrescenta
A aplicação mais bem publicada fora das fábricas é a do Tribunal Distrital de Jerusalém. Shany Azaria, Boaz Ronen e Noam Shamir revisaram o processo judicial com as ferramentas da teoria, implantaram mudanças operacionais e compararam dados de antes e de depois. O resumo fala em *potencial* de reduzir o tempo [@azaria2023]. É uma palavra cuidadosa, e combina com um estudo de antes e depois em um tribunal. O mesmo resumo informa que a intervenção ganhou um prêmio da fundação que leva o nome de Goldratt. As duas informações ajudam a pesar o resultado.

O raciocínio que sustenta o projeto é o da aula. Quem decide é o recurso raro. Aumentar a capacidade dos outros setores, sem aumentar a dos juízes, deixa a vazão do todo onde estava [@barniv2010, p. 269].

O caso brasileiro complica o quadro. Na tese de Adalmir Gomes, com 600 juízes paulistas, ter mais funcionários de apoio vinha com mais sentenças por juiz, como a teoria sugere. Ter mais *juízes* de apoio vinha com um pouco menos sentenças do titular [@gomes2014, p. 70]. Aumentar a restrição mudou o comportamento da restrição. O efeito é pequeno, é uma associação e não separa se o trabalho apenas foi dividido. Ele é suficiente para derrubar a conta ingênua "dobro de juízes, dobro de sentenças".

## Um hospital em que a restrição deve ficar do lado de fora
Daniel Gomes aplicou a teoria à unidade de queimados de um hospital público de emergência em Belo Horizonte. O estudo é um bom exemplo porque a resposta muda duas vezes.

**Primeira resposta: os leitos da enfermaria.** São 24 leitos, com permanência média de 12,37 dias, já com a limpeza. Em um mês de 30 dias, cabem $24 \times 30 / \text{12,37} \approx 58$ pacientes. O bloco cirúrgico daria conta de 105, e a UTI, de 75 [@gomesd2011, p. 120-123]. Repare que essa conta é a lei de Little, virada para dar a vazão.

Há um detalhe de unidade, observado por esta aula. Só um terço dos pacientes passa pela UTI. Setenta e cinco pacientes de UTI correspondem a uns 227 pacientes no total, e não a 75. A enfermaria continua sendo a menor capacidade, e com distância maior do que a figura do estudo mostra. É o mesmo cuidado que o exercício de qualificação cobra.

**Segunda resposta: a demanda.** O autor foi conferir o uso. A enfermaria teve ocupação média de 80,4% em doze meses, de 68,9% em junho a 98,3% em outubro. A conclusão dele: no momento, a restrição é externa. Chegam menos pacientes do que o hospital consegue atender [@gomesd2011, p. 128-129].

Em uma loja, esse achado seria um convite a vender mais. Em um hospital de queimados, ele é uma boa notícia. O texto diz com clareza: um hospital público não pode nem deve funcionar, em média, no limite da sua capacidade, porque precisa de folga para emergências e calamidades [@gomesd2011, p. 129]. Outubro mostra o motivo. Com 98%, um acidente com várias vítimas não teria onde ficar.

Este caso ensina o que o vocabulário do método esconde. "Folga" soa como desperdício quando o objetivo é vender. Quando o objetivo é estar pronto, a folga **é** o produto. Antes de procurar a restrição, pergunte para que o sistema existe. E, se alguém propuser "aumentar o giro do leito", exija ao lado uma medida de dano: retorno em poucos dias, infecção, queixa.

## Software: escrever ficou rápido, revisar não
Um caso atual mostra a restrição mudando de lugar em público. Kaia Newman e colegas ouviram 24 pessoas e receberam 2.590 respostas de desenvolvedores em uma grande empresa de tecnologia, em 2026. O ponto de partida deles: a inteligência artificial escreve código mais rápido do que gente consegue revisar [@newman2026, resumo].

Os relatos seguem o roteiro da aula. Entre quem trabalhava antes dessas ferramentas, 60% encontram mais vezes mudanças grandes demais para revisar bem, contra 13% que as encontram menos. Sobre a pressão para revisar mais rápido, 42% relatam aumento e 13%, queda [@newman2026, p. 9-11]. A solução óbvia seria usar a mesma tecnologia para revisar. Na pesquisa, usar inteligência artificial na revisão **não** apareceu associado a menos dificuldade para acompanhar o volume [@newman2026, resumo]. O que as pessoas disseram ajudar mais foi apoio e tempo para a revisão, e empurrar o cuidado para antes: quem escreve entrega menor, explicado e conferido [@newman2026, resumo]. É o segundo e o terceiro passo, sem o vocabulário.

Vale fazer a conta do limite. Na equipe finlandesa citada em [aula:littleproc], desenvolver ocupava 4,5 dos 57,3 dias que um pedido levava [@leskinen2015, p. 72 e 75]. Dobre a velocidade de desenvolver, e o total cai para 55 dias, 4% menos. Torne o desenvolvimento instantâneo, e cai 8%. O resto é espera por alguém. **O ganho de acelerar uma etapa nunca passa da parte do tempo que ela ocupa.** E, se a etapa seguinte já estava no limite, a pressa ainda aumenta a fila dela.

São relatos de uma empresa só, colhidos por pesquisadores ligados a ela em sua maioria, e os dados são percepções. O estudo não mede tempo de revisão. Serve para mostrar o mecanismo visto por quem está dentro.

## Os cinco passos em uma revisão de segurança
A pergunta de entrevista da primeira passada merece números. O caso é fictício. Quatro equipes entregam, juntas, 20 mudanças por semana que precisam de revisão de segurança. Duas pessoas revisam 12. A fila cresce 8 por semana, e todo mundo pede "mais gente em segurança".

**Achar.** As equipes estão travadas, com mudanças prontas e paradas. A publicação está à toa. As setas se encontram na revisão.

**Aproveitar.** Uma semana de anotação mostra para onde vão as horas das duas pessoas: 40% em mudanças que voltam por falta de informação, 25% em mudanças que não tocam em dado, permissão nem rede, e 35% em casos que precisam mesmo delas. Um formulário curto, preenchido por quem escreve, ataca a primeira parte. Um critério escrito, que libera o que não tem risco, ataca a segunda. Se os dois juntos devolverem metade das horas gastas nessas partes, isto é, 32,5% da semana, a capacidade sobe de 12 para perto de $12 / \text{0,675} \approx 18$ mudanças.

**Alinhar.** Com 18 contra 20, ainda falta. As equipes combinam não ter mais de três mudanças cada uma à espera. Quem chega ao limite ajuda a escrever o teste automático de um risco repetido, em vez de começar outra mudança.

**Aumentar.** Só agora se discute contratar, e a conversa mudou. A pergunta deixou de ser "quantas pessoas?" e passou a ser "que risco ainda exige olho humano?".

**Procurar de novo.** Com a revisão em 20, o limite pode passar à entrada: as equipes talvez não tenham mais 20 mudanças que valham a pena por semana. Chegar aí é um bom problema.

O que vigiar ao lado: falhas de segurança achadas em produção, entre as mudanças liberadas pelo critério. Se elas aparecerem, o critério está largo demais, e a economia era falsa. **Uma restrição que protege contra dano não se alivia sem medir o dano.**

## Quatro jeitos de aplicar os cinco passos e piorar
1. **Congelar a primeira resposta.** "O gargalo é a foto" vira verdade da casa por três anos. O quinto passo existe por isso, e Goldratt o escreveu como aviso contra a inércia. Marque a data de procurar de novo.
2. **Otimizar o que não deveria existir.** Aproveitar melhor uma aprovação inútil é gastar inteligência em um defeito. Pergunte antes se a etapa é necessária, como propõe a aula [aula:valor].
3. **Forçar uma fila única onde há rede.** Se cada peça segue um caminho, a restrição depende da mistura da semana. O método foi pensado para fluxo com caminho reconhecível. Mapear os caminhos vem antes, em [aula:vsm].
4. **Ignorar o que não é volume.** A loja poderia publicar 6 fotos ruins por dia. Toda meta de vazão precisa de uma medida de qualidade ao lado, vista na mesma reunião.

# agora
::: exercicio 1. Onde ficam as filas
Uma cozinha comunitária recebe 11 encomendas por dia. As etapas fazem, por dia: separar, 12; cortar, 9; cozinhar, 10; embalar, 6; entregar, 8. Não há imprevistos. (a) Quantas saem por dia? (b) Onde crescem filas, e quanto por dia? (c) O dono quer dobrar o corte. O que muda?
:::
::: solucao
Aplique o mínimo etapa por etapa. Depois de separar, 11. De cortar, 9. De cozinhar, 9. De embalar, 6. De entregar, 6.

(a) Saem 6.

(b) Antes do corte, $11 - 9 = 2$ por dia. Antes da embalagem, $9 - 6 = 3$ por dia. São duas filas, e só a segunda está diante da restrição.

(c) Com 18 no corte, passam 11 por ele e 10 pela cozinha. A fila do corte some, aparece uma de 1 por dia na cozinha, e a da embalagem cresce $10 - 6 = 4$ por dia. No fim, continuam saindo 6.
:::

::: exercicio 2. Prove o número dos dois dados
Duas etapas em sequência têm, cada uma, a capacidade de um dado comum, sem espaço entre elas. Mostre que a média por dia é $91/36$, perto de 2,53.
:::
::: solucao
Para uma variável com valores inteiros positivos, a média é a soma das chances de ser pelo menos $k$: $E[M] = \sum_{k \ge 1} \Pr[M \ge k]$. O mínimo de dois dados é pelo menos $k$ quando os dois são, o que tem chance $\left(\frac{7-k}{6}\right)^2$. Então
$$ E[M] = \frac{6^2 + 5^2 + 4^2 + 3^2 + 2^2 + 1^2}{36} = \frac{91}{36} \approx 2{,}53 $$
É o que o programa contou. Com $n$ etapas, troque o expoente 2 por $n$. Quando $n$ cresce, só o termo $k = 1$ resiste, e a média tende a 1, o pior resultado possível do dado.
:::

::: exercicio 3. Leia as setas
Em um laboratório com cinco etapas, uma visita de dez minutos anotou: a coleta espera por tubos vazios que não voltam; a triagem tem bandejas cheias e nenhum lugar para pôr mais; a análise trabalha sem parar; o laudo está sem nada para escrever; a entrega joga conversa fora. (a) Marque travadas e famintas. (b) Qual é a candidata? (c) Que fato, se aparecesse, derrubaria a sua resposta?
:::
::: solucao
(a) A triagem está travada: terminou e não tem onde pôr. O laudo e a entrega estão famintos. A coleta também espera, mas por tubos vazios, que vêm do fim de um circuito de limpeza, e não da etapa anterior.

(b) A análise. A seta da triagem aponta para a frente, e as do laudo e da entrega, para trás.

(c) Vários servem. Se a análise recebe tudo de uma vez pela manhã e fica livre à tarde, a fila é de lote. Se os tubos são o que falta, a restrição pode ser o circuito de limpeza: a triagem estaria travada por outra razão, e a coleta logo pararia. Dez minutos são uma fotografia. Volte em outro horário antes de gastar dinheiro.
:::

::: exercicio 4. A hora cara
Uma gráfica tem 30 horas de encadernação por semana, e sobra tempo em todo o resto. Cada livro escolar dá 40 de ganho, usa 0,5 hora e tem até 40 pedidos. Cada tese dá 120, usa 2 horas e tem até 10 pedidos. Cada agenda dá 30, usa 0,25 hora e tem até 20 pedidos. Aceitam-se frações. (a) Qual é o melhor plano? (b) Quanto vale uma hora a mais de encadernação? (c) E uma hora a mais de impressão?
:::
::: solucao
Ganho por hora: agenda, 120; livro, 80; tese, 60.

(a) Agendas: $20 \times \text{0,25} = 5$ horas. Livros: $40 \times \text{0,5} = 20$ horas. Restam 5 horas, que fazem 2,5 teses. O ganho é $600 + 1.600 + 300 = 2.500$.

(b) A próxima hora iria para teses: 60. Vale até o décimo pedido de tese; depois disso, zero.

(c) Zero, pelo teorema da folga. Se alguém oferecer uma impressora mais rápida "para ganhar tempo", pergunte o que será feito com o tempo ganho.
:::

::: exercicio 5. Quem deve ser o limite?
Um ambulatório tem uma médica especialista, que custa 900 por dia, e uma sala de exame simples, que custa 60 por dia cada. Um atendimento perdido por falta de qualquer das duas coisas vale 1.000 por dia de atraso. (a) Até que chance diária de falta compensa conviver com cada uma? (b) Hoje, a médica espera por sala em 30% dos dias. O que fazer?
:::
::: solucao
(a) Pelo teorema, compra-se capacidade enquanto a chance de faltar for maior que $k/p$. Para a médica, $900/1.000 = 90\%$. Para a sala, $60/1.000 = 6\%$.

(b) 30% é cinco vezes o limite da sala. Compensa ter outra. A sala é uma restrição postiça: barata, e segurando a pessoa cara. Note o que o modelo esconde: ele trata o atraso como dinheiro. Se o atraso agrava uma doença, 1.000 está errado para baixo, e a folga deve ser maior nas duas.
:::

::: exercicio 6. O gargalo que não aparece no organograma
Uma equipe publica um relatório por semana. Escrever leva 2 dias, revisar leva 1 e a diretora assina quando volta de viagem, em média 6 dias depois. Todo mundo diz que o limite é a escrita. Descreva a restrição, diga qual dos quatro tipos ela é e aplique os passos que fazem sentido.
:::
::: solucao
A restrição é a regra de que só a diretora assina. Ela é uma pessoa ocupada, e o que limita é a política. Aproveitar melhor a política, por exemplo levando a pasta ao aeroporto, melhora um pouco e mantém o defeito. Como diz Pretorius, aqui o passo é trocar [@pretorius2013].

Perguntas antes de trocar: que risco a assinatura controla? Quantos relatórios ela devolveu no último ano? Se devolveu poucos, delegue a assinatura dos casos comuns e mantenha a dela para os que passarem de um critério escrito. Se devolveu muitos, a assinatura faz um trabalho real, e a causa das devoluções é que precisa mudar de lugar, para antes da escrita.
:::

::: exercicio 7. Questão de qualificação: a conta que demora
O Banco Alameda, fictício, abre contas para pequenas empresas. Chegam 50 pedidos por dia. Os números são inventados.

| Etapa | Capacidade por dia | Fila hoje | Observação |
|---|---|---|---|
| Cadastro | 60 passagens | 40 | |
| Análise de risco | 45 passagens | 300 | 40% das passagens voltam ao cliente por documento faltando e entram de novo |
| Jurídico | 35 passagens | 90 | só 30% dos pedidos aprovados passam por ele |
| Ativação | 400 por semana | 130 | feita toda sexta-feira, de uma vez |

Há quatro propostas. **A:** duas analistas a mais, análise vai a 55 passagens, 40 mil por mês. **B:** uma lista de documentos conferida no cadastro; as devoluções caem de 40% para 10%, o cadastro cai para 50 passagens por dia, 8 mil por mês. **C:** ativar todo dia, 5 mil por mês. **D:** dobrar o jurídico, 35 mil por mês.

O diretor diz: "o jurídico tem o menor número, 35; é ele". A ouvidoria diz: "o que mais ouvimos é que a conta foi aprovada e não abre". Recomende uma sequência, mostre as contas e diga o que mediria.
:::
::: solucao
**Traduza as capacidades para a mesma unidade: pedidos concluídos por dia.** Se cada passagem pela análise volta com chance de 40%, um pedido passa por lá em média $1/(1 - \text{0,4}) = \text{1,67}$ vez. A capacidade útil é $45 / \text{1,67} = 27$ pedidos por dia. O jurídico só vê 30% dos pedidos: $35/\text{0,3} \approx 117$. O cadastro faz 60 e a ativação, 80 por dia útil.

A restrição é a análise, com 27. O diretor comparou números de unidades diferentes. O 35 dele, traduzido, é o maior da tabela.

**A ouvidoria está certa sobre outra coisa.** A ativação não limita a quantidade. Ela faz cada conta aprovada esperar pela sexta-feira, em média metade de uma semana. É uma espera de lote, que não aparece em conta de capacidade e aparece no telefone. O gargalo da vazão e a maior irritação do cliente estão em lugares diferentes, e os dois merecem ação.

**As propostas.**

| Proposta | Pedidos por dia | Custo mensal |
|---|---|---|
| Nada | 27 | 0 |
| A | $55/\text{1,67} = 33$ | 40 mil |
| B | $45/\text{1,11} = \text{40,5}$ | 8 mil |
| C | 27, e uns 3 dias a menos de espera | 5 mil |
| D | 27 | 35 mil |
| B e depois A | $55/\text{1,11} = \text{49,5}$ | 48 mil |

**Sequência defensável.** B e C já. B é o segundo passo: parar de gastar a hora da análise com pedido incompleto. C é barata e resolve a queixa. Medir por quatro semanas. Só então discutir A, porque com B a análise ainda fica abaixo dos 50 que chegam, e a fila de 300 não some sozinha. D fica recusada.

Uma resposta diferente também se sustenta: B, C e A ao mesmo tempo, se houver prazo legal ou multa pela fila atual. O custo é pagar 40 mil sem saber se seriam necessários.

**O aviso que separa a nota máxima.** Depois de B e A, a análise faz 49,5, o cadastro 50 e chegam 50. A linha fica equilibrada e sem folga. Pela simulação da aula, com dias variáveis ela entregará menos que qualquer um desses números. É preciso decidir onde deixar folga, e o cadastro é a etapa barata.

**O dano a vigiar.** A análise de risco existe para barrar fraude e proteger clientes. Mais vazão com mais erro é prejuízo. Acompanhe, na mesma página, contas encerradas por fraude em 90 dias e recusas revertidas. A meta de quantidade não pode ser cobrada de quem analisa.

**Critérios de correção (10 pontos).** Converter para a mesma unidade, com o retrabalho (3). Refutar o diretor com o número traduzido (1). Distinguir vazão de espera de lote (2). Pôr B antes de A pelo custo e pela ordem dos passos (1). Ver o risco da linha equilibrada (1). Propor medida de dano (1). Dizer o que faria mudar de ideia (1). Quem apontar o jurídico pela menor capacidade perde metade.
:::

::: experimento Roteiro de pesquisa pequeno e viável
**Pergunta.** Em equipes de software, a etapa que as pessoas apontam como gargalo é a que mais segura os pedidos?

**Dado.** Históricos de quadros de 15 equipes, com a data de cada mudança de coluna, por seis meses. Uma pergunta única a cada integrante, antes de mostrar qualquer número: "se uma etapa pudesse dobrar de capacidade amanhã, qual ajudaria mais?".

**Método.** Para cada equipe, calcule três candidatos: maior tempo médio na coluna, maior fila média e maior efeito em uma simulação ajustada aos dados. Compare com a resposta mais votada e com a da liderança. Registre o plano antes de abrir os dados.

**Ameaças à validade.** Colunas escondem espera. O quadro é movido com atraso. A simulação supõe que as pessoas mantêm o ritmo, o que o experimento de Schultz contradiz. Equipes que aceitam participar talvez se conheçam melhor que a média.

**Resultado útil em qualquer direção.** Se as respostas coincidem, perguntar é mais barato que medir. Se divergem, a reunião sobre onde investir precisa de dados antes de opinião.
:::

# lembrar
## Três frases que resumem o que mudou desde a primeira passada
- Gargalo é a etapa em que uma unidade a mais mais aumenta o resultado. Menor capacidade e maior fila são pistas, e podem enganar.
- Com dias variáveis, etapas parecidas entregam bem menos do que qualquer uma delas. Escolha onde deixar folga.
- Os casos publicados são quase todos de sucesso. Eles dizem que funciona às vezes, e não quanto.

## O que ainda se discute
::: debate É uma teoria?
Trietsch diz que não: é um roteiro útil para focar, com uma contradição entre proibir o equilíbrio e aumentar a restrição sem limite [@trietsch2005]. Watson, Blackstone e Gardiner tratam o conjunto como uma filosofia de gestão que amadureceu, e listam falhas a resolver, entre elas procedimentos mal definidos que levaram estudos a conclusões opostas [@watson2007, p. 398-400]. A diferença prática é pequena para quem tem uma sala cheia de móveis e grande para quem vai vender um programa de cinco anos. Peça ao fornecedor que diga em que situação o método **não** serve. A resposta separa uma teoria de uma propaganda.
:::

::: debate Equilibrar ou desequilibrar de propósito?
As nove regras mandam equilibrar o fluxo e não a capacidade [@watson2007, tabela 1]. Trietsch propõe um meio-termo calculado: cada recurso com a folga que o seu custo justifica [@trietsch2007]. A simulação desta aula favorece deixar folga nas etapas baratas. O experimento de Schultz e colegas alerta que gente não se comporta como o dado da simulação, e que linhas apertadas podem render mais que o previsto [@schultz1998]. Quem decide precisa saber se o seu caso está mais perto do laboratório ou da fábrica de um ano inteiro.
:::

## Problemas em aberto, e como atacar cada um
::: aberto Achar a restrição quando ela muda de lugar
Watson e colegas apontam a falta de métodos bem testados para linhas desequilibradas, tamanho de lote e tamanho de reserva [@watson2007, p. 398]. **Pergunta:** com dados de um quadro comum, em quanto tempo se detecta que a restrição mudou? **Método:** simular mudanças conhecidas, aplicar as pistas de fila e de espera, e medir atraso e alarme falso. **Dado:** históricos públicos de projetos. **Ameaça:** em trabalho de conhecimento, uma pessoa atua em várias etapas, e "a etapa" pode nem existir.
:::

::: aberto O que acontece com quem é a restrição
O laboratório mostrou pessoas acelerando quando causavam a parada [@schultz1998]. **Pergunta:** depois de seis meses, o ritmo, os erros e a vontade de ficar no emprego mudam em quem ocupa a etapa limite? **Método:** acompanhar equipes que mudaram de restrição em datas diferentes, com questionário curto e registro de saída. **Ameaça:** pessoas mais procuradas podem ter virado restrição por serem as mais experientes.
:::

::: aberto Se a escrita ficou barata, onde investir?
Newman e colegas deixam para estudos futuros o efeito das estratégias que as pessoas dizem ajudar [@newman2026, p. 20]. **Pergunta:** limitar o tamanho das mudanças reduz mais o tempo total que dar mais gente à revisão? **Método:** sortear, por equipe e por mês, uma das duas regras. **Dado:** tempo do pedido à produção, defeitos em 90 dias, satisfação de quem revisa. **Ameaça:** equipes conversam entre si, e o efeito vaza de um grupo para o outro.
:::

## O que fazer na segunda-feira
1. Siga um pedido do começo ao fim, andando. Anote onde ele fica parado, e quem espera o quê de quem.
2. Escreva as capacidades na mesma unidade: pedidos concluídos por dia, com o retrabalho dentro.
3. Aponte a candidata a restrição e diga em voz alta o que mudaria a sua opinião.
4. Pergunte à pessoa dali o que ela faz que outra poderia fazer. Pergunte antes de medir.
5. Mude uma coisa que não custe dinheiro. Escreva a medida e a data de olhar.
6. Combine o que as outras etapas farão com o tempo livre, e mude a medida delas antes.
7. Marque o dia de procurar a restrição de novo.

**Quando não usar.** Se tudo o que chega sai no prazo, a restrição está na entrada, e o assunto é outro. Se o trabalho não tem fluxo reconhecível, mapeie primeiro. Se a restrição é uma lei ou uma proteção de segurança, ela é um limite do problema e não um defeito a eliminar. E, se a reunião está procurando um culpado, pare: o método acha etapas, e será usado para achar pessoas.

## Uma folha para levar à reunião
Este é o registro da loja, preenchido. Cabe em uma página e serve de modelo.

| Pergunta | Resposta da loja |
|---|---|
| Qual é o resultado que importa? | Peças boas no site por dia |
| Onde uma unidade a mais ajudaria mais? | Foto: 3 por dia, contra 8 da vizinha mais próxima |
| Que sinal nos faria mudar de ideia? | A sala esvaziar com a foto ainda em 3 |
| O que ocupa a restrição sem precisar dela? | Limpar e arrastar: metade do dia |
| O que vamos parar de pôr ali? | Peça suja, longe ou com defeito |
| Quem muda o próprio dia, e concordou? | Joana e a oficina; a proposta foi dela |
| O que as outras etapas farão com a folga? | Limpar, treinar uma segunda pessoa na câmera |
| Que dano vamos vigiar? | Fotos refeitas e horas extras da Lia |
| Quando olhamos de novo? | Em duas semanas, com a contagem de fotos |

## O que mudaria a conclusão desta aula
A aula recomenda aproveitar antes de comprar. Um estudo com grupos comparáveis que mostrasse que comprar logo recupera o investimento mais rápido, contado o tempo de discussão, mudaria o conselho para casos em que a compra é barata e reversível. A conta da criticidade já aponta nessa direção: se o recurso custa pouco perto do que se perde, compre a folga e gaste a reunião com outra coisa.
