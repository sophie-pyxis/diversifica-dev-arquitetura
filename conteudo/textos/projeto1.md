# ideia
## Juntar as partes é uma habilidade própria
Você já sabia ler, separar, calcular, decidir e repetir. Mesmo assim, o caixa inteiro pode ter parecido difícil. Isso não é sinal de que faltou estudo. Juntar partes conhecidas é outro trabalho.

A pesquisa sobre ensino de programação estuda esse trabalho há décadas com um exercício famoso, o **problema da chuva**. A pessoa escreve um programa que lê medidas de chuva até um valor de parada, ignora as medidas inválidas e mostra a média [@crichton2021, p. 2]. Troque chuva por banana e você tem quase o caixa da Sandra: ler até o `fim`, recusar o que não serve, somar.

::: definicao Plano e composição de planos
**Plano** é um pedaço de programa que cumpre um objetivo pequeno e reaparece em muitos lugares. "Começar em 0 e somar a cada volta" é um plano. "Repetir até uma palavra de parada" é outro. **Compor** é encaixar planos no mesmo programa sem que um estrague o outro.
:::

Durante muito tempo se repetiu que o problema da chuva derrubava quase todo mundo. Otto Seppälä e colegas reuniram os estudos anteriores e fizeram um novo, em três instituições. Em todas, cerca de metade da turma ou mais resolveu tudo, e a grande maioria chegou perto. O lugar dos erros interessa a esta aula: a maior parte vinha de entrada inválida ou ausente [@seppala2015]. É a linha vazia da parte "Quebre de propósito".

Há também mais de um encaixe correto. Em respostas de estudantes ao problema da chuva, três formas cobriam a grande maioria: fazer tudo em um laço só; limpar os dados primeiro e somar depois; ou limpar separadamente em cada conta [@crichton2021, p. 3]. O seu caixa usa a primeira. A segunda pede um lugar para guardar vários itens, e ele aparece em [aula:lista]. Kathi Fisler observou que a linguagem e o estilo ensinados mudam a forma que a turma escolhe [@fisler2014]. Se a solução de um colega tem outro formato, compare os resultados antes de achar que alguém errou.

## Um programa também é um acordo entre pessoas
O caixa parece ter um pedido só. Ele tem quatro, e eles não cabem todos no mesmo programa.

```svg alt="Quatro pessoas ligadas ao mesmo programa: Sandra pediu e quer a fila andando; Nilo usa e quer voltar um item; Bia revisa e quer ver o teste; você escreve e não quer errar feio" legenda="Cada caixa mostra o papel e o que a pessoa protege. O programa no meio é um só, e por isso alguém precisa juntar os pedidos."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><rect x="16" y="14" width="156" height="92" rx="12" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="94" y="42" fill="#e6edf3" font-size="18" text-anchor="middle" font-weight="700">Sandra</text><text x="94" y="65" fill="#facc15" font-size="16" text-anchor="middle" font-weight="400">pediu</text><text x="94" y="90" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="400">fila andando</text><rect x="228" y="14" width="156" height="92" rx="12" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="306" y="42" fill="#e6edf3" font-size="18" text-anchor="middle" font-weight="700">Nilo</text><text x="306" y="65" fill="#34d399" font-size="16" text-anchor="middle" font-weight="400">usa</text><text x="306" y="90" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="400">voltar um item</text><rect x="16" y="178" width="156" height="92" rx="12" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="94" y="206" fill="#e6edf3" font-size="18" text-anchor="middle" font-weight="700">Bia</text><text x="94" y="229" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="400">revisa</text><text x="94" y="254" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="400">ver o teste</text><rect x="228" y="178" width="156" height="92" rx="12" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="306" y="206" fill="#e6edf3" font-size="18" text-anchor="middle" font-weight="700">Você</text><text x="306" y="229" fill="#f472b6" font-size="16" text-anchor="middle" font-weight="400">escreve</text><text x="306" y="254" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="400">não errar feio</text><path d="M120 106L166 126M280 106L234 126M120 178L166 158M280 178L234 158" stroke="#a9b7c6" stroke-width="2.5"/><rect x="130" y="122" width="140" height="40" rx="8" fill="#e6edf3"/><text x="200" y="148" fill="#14181d" font-size="17" text-anchor="middle" font-weight="700">um programa</text></svg>
```

| Quem | O que pede | O que está protegendo |
|---|---|---|
| Sandra, dona da banca, **quem pediu** | "Dá desconto acima de 30 reais. E a fila não pode parar." | a venda e a freguesia |
| Nilo, ajuda aos sábados, **quem usa** | "Quando eu digitar errado, quero voltar uma." | o próprio trabalho, feito diante da fila |
| Bia, vizinha que programa, **quem revisa** | "Uma parte por vez, e me mostra o teste." | o tempo dela e o seu aprendizado |
| Você, **quem escreve** | "Quero que funcione e não quero passar vergonha." | a confiança que está começando |

Ninguém ali está errado. Sandra não pediu o botão de voltar, porque não é ela quem digita. Nilo não falou de desconto, porque não é ele quem perde a margem. Eles nem sabem que discordam. **Quem escreve o programa costuma ser a primeira pessoa a ver os dois pedidos lado a lado.** Por isso perguntar faz parte de programar.

Aqui está o segundo eixo desta aula. O projeto pede cinco partes de código e também quatro atos: pedir ajuda de um jeito que ajude quem ajuda, dizer "não entendi", errar na frente dos outros e respeitar o tempo de quem ensina.

## Pedir ajuda tem dois sentidos bem diferentes
Pedir ajuda parece uma coisa só. A pesquisa separa duas.

::: definicao Ajuda para aprender e ajuda para se livrar
Na **ajuda instrumental**, a pessoa quer entender para conseguir fazer sozinha depois: "por que esta linha falha?". Na **ajuda executiva**, quer a tarefa pronta: "me manda o código".
:::

Carlton Fong e colegas juntaram 108 estudos com estudantes de ensino superior, 37.941 pessoas ao todo. Pedir ajuda quando precisa tinha relação positiva com as notas, mas muito pequena. O tipo do pedido pesava mais. Ajuda instrumental e ajuda formal, como a de quem dá aula, andavam junto com nota melhor. Ajuda executiva andava junto com nota pior [@fong2023]. São correlações: elas não provam que o jeito de pedir causou a nota.

Com quem acaba de chegar ao trabalho aconteceu algo parecido. Peter Bamberger e D. Geller acompanharam 110 pessoas recém-contratadas em centrais de atendimento de Israel, do primeiro ao sétimo mês. Pedir muita ajuda melhorou o desempenho só de quem pedia para ganhar autonomia, ou de quem se apoiava pouco nos outros para receber a solução inteira [@bamberger2011, p. 2]. O estudo tem um limite sério: metade das 221 pessoas do começo já tinha saído na segunda medida [@bamberger2011, p. 11].

Nem toda ajuda executiva é ruim. Se a fila está parada e você não sabe consertar, "faz para mim agora e me explica à noite" é um pedido honesto. O problema é a segunda metade nunca chegar.

# imagine
## A banca acerta no ritmo e esconde o que a Sandra faz sem pensar
A analogia mostra bem a ordem do trabalho: um produto por vez, a conta que cresce, o desconto no fim. Ela esconde três coisas.

- Sandra corrige sozinha. Se alguém diz "três bananas, não, quatro", ela risca e segue. O programa só sabe corrigir se você escrever como.
- Sandra decide exceções. Para a freguesa que leva 29 reais toda semana, ela talvez dê o desconto. O programa trata 29,99 e 5 reais do mesmo jeito.
- Sandra sabe quando está confusa. O programa não sabe. Ele segue com a conta errada, com a mesma cara de sempre.

A última diferença vale para gente também. A pessoa tem uma vantagem enorme sobre a máquina: pode dizer "não entendi" **antes** de continuar. Um programa só consegue isso se alguém previu a dúvida.

# preveja
## A previsão mais errada desta aula não é sobre código
Você previu a conta do caixa. Preveja agora outra coisa. Você está com uma dúvida de dez minutos e pensa em perguntar à Bia. Qual é a chance de ela topar? E quanto isso vai incomodar?

Francis Flynn e Vanessa Lake fizeram essa pergunta em experimentos. Estudantes precisavam que cinco desconhecidos preenchessem um questionário. Antes de sair, cada pessoa calculou quantas teria de abordar. A previsão média foi de 20,5. O número real foi de 10,5 [@flynn2008, p. 6]. No segundo estudo, os pedidos eram um telefone emprestado ou companhia até o ginásio. Previram 8,6 abordagens, e foram necessárias 5,1 [@flynn2008, p. 8].

Por que erramos assim? A explicação de Flynn e Lake era que esquecemos como é desagradável dizer não. Xuan Zhao e Nicholas Epley testaram outra. Em um jardim público, cinquenta visitantes tiveram de pedir a um desconhecido que tirasse uma foto deles. Quase sempre a primeira pessoa aceitou: houve recusa em 4 casos [@zhao2022, p. 32].

Os dois lados responderam depois às mesmas perguntas, com notas em uma escala. Quem pediu imaginou um incômodo de 3,21. Quem ajudou relatou 0,51. E quem pediu achou que recusar seria **mais** desconfortável do que o outro lado relatou, ao contrário da explicação antiga [@zhao2022, p. 33]. O que se subestimava ali era a vontade de ajudar.

::: debate Dizem sim por gosto ou por pressão?
As duas pesquisas concordam no fato: ouvimos mais "sim" do que esperamos. Discordam do motivo. Isso importa para você. Se o "sim" vier de pressão, pedir demais explora a dificuldade de recusar. Se vier de gosto, não pedir tira do outro algo bom.

Os pedidos estudados eram pequenos, quase todos a desconhecidos e feitos uma vez só. A Bia vai receber o décimo pedido, e não o primeiro. Não encontramos nesta busca um estudo que acompanhe o mesmo par de pessoas por meses. A leitura prudente da aula: peça sem medo do "não", e deixe o "não" barato.
:::

## Deixar o não barato
"Você pode me ajudar?" obriga a pessoa a escolher entre ajudar e parecer ruim. Compare:

- "Bia, tenho uma dúvida de uns dez minutos sobre o desconto. Dá hoje, fica melhor na quinta, ou é melhor eu procurar outra pessoa?"

A frase diz o tamanho, o assunto e três saídas honrosas. Quem recebe escolhe sem precisar inventar desculpa. Isso é respeito, e também é bom para você: um "na quinta" verdadeiro vale mais do que um "claro" que nunca chega.

## O que o iniciante costuma prever errado no próprio caixa
| Previsão comum | O que acontece | Regra esquecida |
|---|---|---|
| "Com 30 reais certos não há desconto" | há desconto | `>=` inclui o próprio limite |
| "Quem compra mais paga mais" | nem sempre, como a próxima parte mostra | o desconto entra de uma vez |
| "`10%` de 1019 centavos é 101,9" | o programa desconta 101 | `//` joga fora a fração |
| "Se eu digitar errado, volto e conserto" | o que entrou na conta fica | nada foi escrito para desfazer |

A primeira linha não é uma pergunta de Python. É uma pergunta para a Sandra. "Acima de 30" inclui o 30? Só ela pode responder, e por isso você perguntou na abertura da aula. Quem escolhe em silêncio decide o preço dela sem avisar.

# rodar
## O desconto da Sandra tem um degrau
O programa faz o que Sandra pediu. Ainda assim, o pedido guarda uma surpresa. Rode a regra para vários totais seguidos, em centavos.

```python rodar
for total in range(2600, 3401, 100):
    desconto = 0
    if total >= 3000:
        desconto = total // 10
    print(f"{total}: paga {total - desconto}")
```

Olhe as linhas de 2900 e 3000. Quem leva 29 reais paga 29. Quem leva 30 paga 27. Levar mais custou menos.

```svg alt="Gráfico do valor pago contra o total da compra. A linha sobe até 3000, cai de repente para 2700 e volta a subir. Uma linha tracejada segue sem queda" legenda="A linha cheia é a regra pedida: ela cai no limite. Quem está na faixa marcada paga mais do que quem leva mais. A tracejada desconta só o que passa do limite."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><path d="M60 30V222H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="100" y="34" width="120" height="188" fill="#fb8b8b" opacity=".2"/><path d="M220 175H100" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 5"/><path d="M220 116L380 46" stroke="#34d399" stroke-width="3" stroke-dasharray="9 6"/><path d="M60 194L220 116M220 175L380 104" stroke="#facc15" stroke-width="4"/><path d="M220 116V175" stroke="#facc15" stroke-width="2" stroke-dasharray="3 4"/><text x="160.0" y="52" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">faixa</text><text x="160.0" y="70" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">ruim</text><text x="238.0" y="198.88888888888889" fill="#facc15" font-size="16" text-anchor="start" font-weight="400">como pedido</text><text x="380.0" y="42" fill="#34d399" font-size="16" text-anchor="end" font-weight="400">sem degrau</text><text x="100.0" y="243" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="400">2700</text><text x="220.0" y="243" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="400">3000</text><text x="222" y="266" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="400">total da compra, em centavos</text><text x="16" y="22" fill="#a9b7c6" font-size="15" text-anchor="start" font-weight="400">paga</text></svg>
```

::: teorema A faixa em que comprar mais custa menos
Seja $L$ o limite, em centavos, com $L$ múltiplo de 10. A regra é: total menor que $L$ paga $t$; total a partir de $L$ paga $t - \lfloor t/10 \rfloor$, em que $\lfloor\ \rfloor$ quer dizer "arredonde para baixo". Todo total entre $0{,}9L$ e $L$, sem contar as pontas, paga mais do que um total de $L$.
:::

::: demonstracao
Quem compra exatamente $L$ paga $L - L/10 = 0{,}9L$. Quem compra $t$, com $0{,}9L < t < L$, não chega ao limite e paga $t$. Como $t > 0{,}9L$, paga mais. $\blacksquare$
:::

Com $L = 3000$, a faixa vai de 2701 a 2999 centavos. Quem está nela faria melhor em pegar mais um maço de coentro. Algumas pessoas vão perceber. Outras vão pagar mais sem saber.

Existe uma regra sem degrau: dar os 10% só sobre o que **passa** de 30 reais.

```python rodar
for total in range(2600, 3401, 200):
    desconto = 0
    if total >= 3000:
        desconto = (total - 3000) // 10
    print(f"{total}: paga {total - desconto}")
```

Agora quem compra mais nunca paga menos. O preço dessa correção é outro: na compra de 37,50 do exemplo, o desconto cai de 3,75 para 0,75. A placa "10% acima de 30" fica menos atraente.

## Quem decide é quem pediu
Você achou o degrau. E agora? Há três respostas razoáveis.

| Escolha | O que ganha | O que custa |
|---|---|---|
| Deixar como a Sandra pediu e não dizer nada | rápido, sem conversa | ela pode descobrir por um freguês, e saber que você sabia |
| Trocar pela regra sem degrau | a conta fica coerente | você mudou o preço de uma banca que não é sua |
| Mostrar as duas linhas e perguntar | a decisão fica com quem responde por ela | gasta tempo da Sandra, e talvez ela mantenha o degrau |

A terceira é a melhor na maioria dos casos. Ela também custa: talvez você ouça "deixa assim, o povo gosta" e precise escrever uma regra que acha torta. Sandra tem motivos que a conta não mostra. O degrau pode ser justamente o empurrão que ela quer dar para a pessoa levar mais um item.

A pergunta que funciona cabe em quatro frases e não usa nenhuma palavra de programação:

::: exemplo A pergunta para quem pediu
"Sandra, achei um caso curioso. Quem leva 29 reais paga 29, e quem leva 30 paga 27. Você quer assim, para a pessoa levar mais um item? Se não quiser, dá para descontar só a parte que passa de 30, e aí a compra de 37,50 teria 75 centavos de desconto em vez de 3,75."
:::

Repare no que a frase evita. Ela não diz "sua regra está errada". Mostra um fato, supõe um bom motivo e oferece uma saída com o preço dela.

## Quanto tempo insistir antes de pedir ajuda
É comum ouvir "tente quinze minutos sozinha antes de perguntar". Não encontramos nesta busca um estudo que sustente um número fixo. Dá para pensar melhor com uma conta pequena. **Os números abaixo são inventados para a aula.**

Suponha que você tente em blocos de 10 minutos. No primeiro, a chance de resolver é de metade. A cada bloco sem resultado, a chance cai pela metade, porque as ideias boas acabam. Pedir ajuda custa um tempo somado: o seu, o de quem ajuda e o de essa pessoa voltar ao que fazia. Cada coluna mostra o gasto médio, em minutos, de quem tenta 0, 1, 2, 3 ou 4 blocos e depois pede.

```python rodar
for custo in range(30, 91, 30):
    chance = 0.5
    presa = 1
    gasto = 0
    linha = f"ajuda custa {custo}:"
    for bloco in range(5):
        total = gasto + presa * custo
        linha = linha + f" {total:.1f}"
        gasto = gasto + presa * 10
        presa = presa * (1 - chance)
        chance = chance / 2
    print(linha)
```

`presa` é a chance de ainda não ter resolvido. O menor valor de cada linha está em lugares diferentes. Se a ajuda custa 30 minutos, vale tentar um bloco. Se custa 60, dois. Se custa 90, três.

::: teorema Quando parar de tentar
No modelo, cada bloco custa $b$ minutos, a ajuda custa $C$, e a chance de resolver no próximo bloco, $p$, só diminui. O gasto médio é menor quando se pede ajuda no primeiro momento em que $p \cdot C \le b$.
:::

::: demonstracao
Compare "pedir agora" com "tentar mais um bloco e então pedir". O primeiro custa $C$. O segundo custa $b + (1-p)C$. Tentar mais um só compensa se $b + (1-p)C < C$, isto é, se $pC > b$. Quando isso deixa de valer, também não volta a valer, porque $p$ só cai. Tentar vários blocos seguidos também não salva a conta: cada um deles, do primeiro ao último, traz de volta, no máximo, o que custa. Logo, pare no primeiro momento em que $pC \le b$. $\blacksquare$
:::

O modelo ensina duas coisas, e nenhuma é um número de minutos. **Pare quando as ideias novas acabarem**, e não quando o relógio mandar. E **insista mais quando o tempo do outro está caro**: Bia no meio de uma entrega não custa o mesmo que Bia tomando café. O que o modelo não vê é o que você aprende tentando. Isso é uma razão para insistir um pouco além da conta em casa, e menos com a fila parada.

# linhas
## A conta está certa em toda volta, e dá para provar
Você testou o caixa com três produtos. Como saber que ele acerta com trezentos? Testando, nunca se termina. Existe outro caminho: achar uma frase que continua verdadeira a cada volta. Ela se chama **invariante**.

::: teorema O invariante do caixa
Sempre que o programa chega à linha 4, `total` vale a soma, em centavos, de todos os produtos já registrados.
:::

::: demonstracao
**Na primeira vez** nenhum produto entrou. A soma de nada é 0, e a linha 3 pôs 0 em `total`.

**De uma volta para a seguinte.** Suponha que a frase valia no começo da volta. Se a linha digitada é um produto, a linha 10 calcula o valor dele, e a linha 11 soma esse valor a `total`. Nenhuma outra linha mexe em `total`. Então a frase vale de novo, agora com um produto a mais.

**Na saída.** Se a linha é `fim`, o `break` sai sem tocar em `total`. O desconto recebe a soma de todos os produtos. $\blacksquare$
:::

Essa prova mostra por que `total = 0` dentro do laço estraga tudo: a frase deixa de valer na segunda volta. Mostra também o que ela **não** garante. Se Nilo digitar o preço errado, o total será a soma exata de números errados. E, se nunca chegar um `fim`, o programa espera para sempre.

## Descontar no fim ou em cada item dá valores diferentes
A linha 15 desconta 10% do total. E se cada item já saísse com desconto? A conta parece a mesma. Rode com três produtos de 10,19.

```python rodar
total = 0
soma_dos_descontos = 0
for item in range(3):
    total = total + 1019
    soma_dos_descontos = soma_dos_descontos + 1019 // 10
print("desconto no fim:", total // 10)
print("item por item:", soma_dos_descontos)
```

Faltam dois centavos. Cada `//` joga fora uma fração, e jogar fora três vezes perde mais.

::: teorema Quanto se perde ao arredondar cedo
Com $n$ itens, a diferença entre descontar no fim e descontar item por item vai de 0 a $n - 1$ centavos.
:::

::: demonstracao
Escreva o valor de cada item como $v_i = 10q_i + r_i$, com $r_i$ de 0 a 9. O desconto do item é $q_i$. A soma dos valores é $10\sum q_i + \sum r_i$, e o desconto no fim é $\sum q_i + \lfloor \sum r_i / 10 \rfloor$. A diferença é $\lfloor \sum r_i / 10 \rfloor$. Como cada $r_i$ é no máximo 9, ela é no máximo $\lfloor 9n/10 \rfloor$, que é menor que $n$. $\blacksquare$
:::

Dois centavos não importam para a freguesa. Importam para a Sandra se a soma dos recibos não bater com o dinheiro da caixa no fim do dia. Alguém vai procurar o erro, e o primeiro suspeito será o Nilo. **Um detalhe de arredondamento pode virar uma desconfiança entre pessoas.** Combine a regra uma vez, escreva no programa em um comentário e diga a quem fecha o caixa. A aula [aula:dinheiro] explica por que os centavos inteiros já evitam a parte pior.

## A tela fala com duas pessoas ao mesmo tempo
Na banca, Nilo lê a tela. A freguesa também. Compare duas mensagens para a mesma falha.

```svg alt="Duas telas. A primeira diz erro do operador, entrada inválida. A segunda diz que faltou o preço, mostra o formato e avisa que o resto da compra está guardado" legenda="As duas telas tratam da mesma falha. A de cima acusa e para. A de baixo descreve, ensina e acalma."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="14" y="14" width="372" height="82" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="30" y="46" fill="#fb8b8b" font-size="18" text-anchor="start" font-weight="700">ERRO DO OPERADOR</text><text x="30" y="74" fill="#e6edf3" font-size="17" text-anchor="start" font-weight="400">entrada inválida</text><text x="370" y="120" fill="#a9b7c6" font-size="16" text-anchor="end" font-weight="400">quem errou? o que faço?</text><rect x="14" y="140" width="372" height="124" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="30" y="170" fill="#34d399" font-size="18" text-anchor="start" font-weight="700">Faltou o preço.</text><text x="30" y="196" fill="#e6edf3" font-size="17" text-anchor="start" font-weight="400">Digite: produto;quantidade;</text><text x="30" y="220" fill="#e6edf3" font-size="17" text-anchor="start" font-weight="400">centavos. O resto da</text><text x="30" y="244" fill="#e6edf3" font-size="17" text-anchor="start" font-weight="400">compra está guardado.</text><text x="370" y="288" fill="#a9b7c6" font-size="16" text-anchor="end" font-weight="400">o que houve, o que fazer</text></svg>
```

As duas estão tecnicamente certas. A primeira põe a culpa em quem digitou, na frente da fila, e não diz o que fazer. A segunda diz o que faltou e mostra o formato. **Escolher o texto de um erro é escolher onde a vergonha cai.** Uma boa mensagem responde a três perguntas: o que aconteceu, o que já está guardado e qual é o próximo passo.

## Linha a linha de um bom pedido de ajuda
Um programa tem partes. Um pedido também. Nicolas Bettenburg e colegas perguntaram a quem conserta programas o que mais ajuda em um aviso de defeito. Entre quem usa os **passos para repetir o problema**, 83% os puseram entre as três informações que mais ajudam. Depois vieram o registro do erro, com 57%, e um caso de teste, com 51% [@bettenburg2008, p. 4]. E o que mais atrasa? Passos errados e informação que falta.

O estudo ouviu também quem escreve os avisos. A maioria **sabia** o que era importante. Não mandava porque era difícil de reunir [@bettenburg2008, p. 4]. Ou seja, o pedido ruim raramente é preguiça. A pessoa não sabe como juntar aquilo. A tabela ensina a juntar.

| Parte | Exemplo da banca | O que poupa a quem ajuda |
|---|---|---|
| o que eu quero | "somar os itens até digitar `fim`" | adivinhar o objetivo |
| como repetir | a menor entrada que falha: `banana;3;450`, linha vazia, `fim` | montar o caso |
| o que eu esperava | "que pulasse a linha vazia" | supor a regra |
| o que veio | a **última linha** do erro, copiada: `ValueError: not enough values to unpack (expected 3, got 1)` | pedir de novo |
| o que já tentei | "pus um `if` depois do `split`; o erro continuou" | sugerir o que já falhou |
| que ajuda eu quero | "uma pista, não o código" | escolher entre ensinar e resolver |

Escrever a segunda linha resolve muita coisa sozinha. Para achar a menor entrada que falha, você tira pedaços até sobrar o culpado. Muitas vezes ele aparece ali, e o pedido nem é enviado.

Em perguntas públicas o padrão se repete. Fabio Calefato e colegas analisaram mais de 87 mil perguntas do Stack Overflow, um site de perguntas de programação. A pergunta com um trecho de código tinha cerca do dobro da chance relativa de receber uma resposta aceita (razão de chances de 2,04). Texto com 200 palavras ou mais, sem contar o código, tinha chance menor (0,65) do que texto curto [@calefato2018, p. 191 e 192]. O tom também contou: desabafo negativo aparecia com menos respostas aceitas.

::: limite O que esses números não garantem
O primeiro estudo ouviu gente de três projetos grandes de código aberto, e só uma parte dos convidados respondeu. O segundo mede associação: quem inclui código talvez já saiba mais. Um site de desconhecidos também não é a sua vizinha. Com a Bia, "estou frustrada" não é ruído. É informação que ela pode querer.
:::

## "Não entendi" também tem partes
A frase "não entendi" é honesta e curta demais. Quem explica não sabe por onde recomeçar e repete tudo, mais devagar. Diga **onde** a compreensão parou.

| O que parou | O que dizer | O que o outro pode fazer |
|---|---|---|
| uma palavra | "O que é `split`?" | definir |
| um passo | "Até a linha 9 eu acompanhei. Na 10, de onde vem o `int`?" | mostrar aquele passo |
| o motivo | "Eu vi o que faz. Não vi por que vem antes" | dar um caso em que faz falta |
| tudo | "Perdi o fio no começo. Podemos refazer com um produto só?" | trocar o exemplo |

Depois da explicação, diga com as suas palavras o que entendeu. "Então o teste do `fim` vem antes porque a palavra não tem três partes." Se estiver errado, o outro percebe na hora. Se estiver certo, ele também fica sabendo. Um "aham" não informa nada, e cobra depois.

# quebre
## Sábado, 11 horas: o programa parou na frente da fila
Você entregou o caixa na sexta e disse à Sandra que estava pronto. No sábado, Nilo aperta Enter sem querer. Aparece um texto em inglês, e a compra de sete produtos some. Há oito pessoas na fila. Alguém ri. Nilo fica vermelho e diz: "eu não fiz nada". Sandra olha para você. Bia, que revisou o programa, está na banca do lado, atendendo um cliente dela.

Veja o que cada pessoa quer nesse minuto.

- **Sandra** quer a fila andando. A causa pode esperar.
- **Nilo** quer que fique claro que a culpa não é dele.
- **Bia** quer terminar o que está fazendo. Também não quer que você ache que ela aprovou sem olhar.
- **A fila** quer pagar e ir embora.
- **Você** quer sumir.

```svg alt="Três passos em ordem: dizer de quem é o erro, pôr a fila para andar com o papel e marcar a hora do conserto" legenda="Leia de cima para baixo. A explicação técnica não aparece, porque ninguém na fila precisa dela."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><rect x="30" y="14" width="340" height="66" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="46" y="41" fill="#facc15" font-size="18" text-anchor="start" font-weight="700">1. Dizer de quem é</text><text x="46" y="66" fill="#e6edf3" font-size="17" text-anchor="start" font-weight="400">“É do programa, não do Nilo.”</text><path d="M200 80v12" stroke="#a9b7c6" stroke-width="2.5"/><path d="M194 90l6 9 6-9z" fill="#a9b7c6"/><rect x="30" y="100" width="340" height="66" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="46" y="127" fill="#34d399" font-size="18" text-anchor="start" font-weight="700">2. Pôr a fila para andar</text><text x="46" y="152" fill="#e6edf3" font-size="17" text-anchor="start" font-weight="400">“Vamos no papel agora.”</text><path d="M200 166v12" stroke="#a9b7c6" stroke-width="2.5"/><path d="M194 176l6 9 6-9z" fill="#a9b7c6"/><rect x="30" y="186" width="340" height="66" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="46" y="213" fill="#6aaeff" font-size="18" text-anchor="start" font-weight="700">3. Marcar a volta</text><text x="46" y="238" fill="#e6edf3" font-size="17" text-anchor="start" font-weight="400">“Conserto hoje à tarde.”</text></svg>
```

Três respostas são razoáveis.

| Escolha | Ganho | Custo |
|---|---|---|
| Consertar ali mesmo | talvez resolva em dois minutos | se falhar, a fila espera em dobro; conserto com plateia sai pior |
| Chamar a Bia | ela sabe mais | tira a Bia do cliente dela, e Nilo continua exposto |
| Dizer "é erro do programa, não do Nilo", voltar ao papel e consertar à tarde | a fila anda, Nilo respira | você admite o erro em público, e a Sandra pode confiar menos em você por um tempo |

A terceira é a melhor na maior parte das vezes. **O custo dela é real**, e convém pagar de olhos abertos. Você pode perder um pouco de prestígio hoje. Se deixar o Nilo com a culpa, perde o Nilo, e ele é quem vai avisar do próximo defeito. Ou não vai.

A frase cabe em quinze segundos: "Isso é erro do programa, e não do Nilo. Vamos no papel agora. Eu conserto hoje à tarde e trago o teste." Ela diz de quem é, o que fazer já e quando volta o resto. Não traz explicação técnica nem dez pedidos de desculpa. Desculpa demais também pede trabalho: obriga os outros a consolar você com a fila parada.

## O que a vergonha faz com quem está aprendendo
Vergonha e culpa se parecem, e a diferença ajuda. A visão mais aceita diz: na culpa, a pessoa julga o que **fez**; na vergonha, julga o que **é**. "Esqueci a linha vazia" contra "eu não sirvo para isso". Maria Miceli e Cristiano Castelfranchi discutem essa separação e acham que ela é limpa demais. Para eles, a vergonha é sentir que falta **capacidade** para chegar ao padrão que você mesma quer alcançar. A culpa é sentir que você causou um mal e podia ter evitado [@miceli2018].

A mesma revisão corrige um conselho comum. Diz-se que a culpa conserta e a vergonha foge. Os estudos reunidos por eles mostram as duas coisas nas duas emoções. Quem sente vergonha também refaz o trabalho e aprende algo novo, **desde que consertar pareça possível**. Se parece difícil demais, a pessoa se esconde [@miceli2018]. A inferência desta aula é prática: em vez de dizer "não tenha vergonha", encurte a distância até o conserto. Um próximo passo pequeno faz mais do que um elogio.

O medo do olhar dos outros tem efeito medido. Katelyn Cooper e colegas ouviram 494 estudantes de biologia em turmas grandes nos Estados Unidos. Para 64%, a preocupação com o que os outros pensam atrapalhava, em algum grau, dizer o que pensavam. Para 53%, atrapalhava o próprio raciocínio. O medo era maior diante de quem dava a aula do que diante de colegas [@cooper2025]. E há o outro lado, que não convém esconder: 60% disseram que o mesmo medo os fazia estudar mais, ao menos um pouco.

::: limite O que esse estudo permite dizer
É uma pergunta feita uma vez, em um curso, em uma universidade. As pessoas relataram o próprio incômodo. Ninguém mediu se elas de fato pensaram pior. O resultado descreve um sentimento comum, não um destino.
:::

Se você trava ao falar em grupo, isso acontece com muita gente. Também dá para mudar o caminho: mande a dúvida por escrito, combine antes com um colega, ou peça a palavra para uma pergunta que já escreveu.

## Errar ensina, com uma condição
Nina Keith e Michael Frese juntaram 24 estudos, com 2.183 pessoas, sobre um tipo de treino que convida a explorar e a errar. Em média, ele funcionou melhor do que treinos que evitam o erro (0,44 desvio-padrão; o desvio-padrão mede o quanto os resultados se espalham). Em tarefas **diferentes** das treinadas, a vantagem foi maior: 0,80 [@keith2008, p. 2, 19]. Vinte e um dos 24 estudos ensinavam a usar programas de computador [@keith2008, p. 21]. É bem perto do que você está fazendo.

Leia também as letras pequenas. **Durante** o treino, quem errava não ia melhor, e podia ir pior. O ganho aparecia depois [@keith2008, p. 20]. A vantagem segura só apareceu nas tarefas em que dava para ver com clareza se o resultado estava certo, embora a comparação não feche a questão [@keith2008, p. 19, 21]. E nenhum dos estudos mediu o desempenho no trabalho [@keith2008, p. 22].

Qian Zhang e Logan Fiorella explicam o motivo provável em duas etapas. Primeiro a pessoa **gera** uma resposta, mesmo errada. Depois **compara** com a certa e corrige. Sem a segunda etapa, o erro é só um erro. Os autores também avisam que a pesquisa sabe pouco sobre o papel da emoção nisso tudo [@zhang2022]. Daí sai uma regra de uso: depois de consertar, escreva uma linha com o que você achava, o que era e como vai notar da próxima vez.

Errar na banca, com a fila, não é treino. O lugar de errar barato é a sua casa, na sexta à noite, digitando de propósito o que o Nilo digitaria sem querer.

## O outro abuso: pedir demais
Até aqui a aula defendeu quem pede. Falta defender quem ensina. Bia tem trabalho próprio. Ela ajuda porque gosta, e ninguém paga essa hora.

Sinais de que a conta passou para o lado dela:

- a mesma dúvida volta, porque você não anotou a resposta;
- a pergunta chega sem o erro, e ela precisa buscar;
- você pergunta às 23 horas algo que podia esperar;
- ela conserta, você copia, e ninguém explica nada;
- quando funciona, ela não fica sabendo.

O último é o mais fácil de esquecer e o mais barato de resolver. "Funcionou. Era o `if` antes do `split`. Escrevi um teste." Essa mensagem fecha o assunto e mostra que o tempo dela virou algo. Diga também à Sandra que a Bia ajudou. Crédito dado em público não diminui o seu.

Existe um limite do lado de quem ajuda. Se a pessoa humilha, ri do erro ou cobra favor em troca, a solução não é perguntar melhor. É procurar outra pessoa. Se for no trabalho ou na escola e se repetir, fale com quem responde por aquele lugar.

## A mensagem que não deixa a compra se perder
O conserto da primeira passada pula a linha vazia. Falta tratar a linha incompleta e o número escrito por extenso. Dá para conferir **antes** de separar, com duas perguntas que o texto sabe responder: `count` conta quantas vezes um pedaço aparece, e `isdecimal` diz se só há algarismos [@pystdtypes].

```python rodar
for linha in ("banana;3;450", "banana;3", "banana;três;450"):
    if linha.count(";") != 2:
        print("faltou parte. Digite: produto;quantidade;centavos")
        continue
    produto, quantidade, centavos = linha.split(";")
    if not (quantidade.isdecimal() and centavos.isdecimal()):
        print("use só algarismos. O resto da compra está guardado")
        continue
    print("ok:", produto)
```

Há uma pegadinha para quem quer ir fundo. Existe também `isdigit`, e ele aceita sinais como o `²`. O `int` não aceita. Com `isdigit`, a conferência diria "pode passar" e a linha seguinte quebraria.

```python rodar falha
print("²".isdigit(), "²".isdecimal())
print(int("²"))
```

E o que a conferência recusa sem você perceber? `0,5`. Se a Sandra vende meio quilo de tomate, o seu programa acabou de proibir uma venda dela. Pergunte antes. Uma validação também é uma regra de negócio.

# agora
## O caixa com o pedido do Nilo
Esta versão junta o pedido da Sandra e o do Nilo: recusa com explicação, guarda o que já entrou e aceita a palavra `desfazer`. A variável `ultimo` lembra o valor do item mais recente. Quando não há item para desfazer, ela vale `None`.

```python rodar
import io, sys

sys.stdin = io.StringIO(
    "banana;3;450\nbanana;3\nTomate;20;700\ndesfazer\ndesfazer\ntomate;2;700\nfim\n"
)
total = 0
itens = 0
correcoes = 0
ultimo = None
while True:
    linha = input().strip().lower()
    if linha == "fim":
        break
    if linha == "desfazer":
        if ultimo is None:
            print("nada para desfazer")
        else:
            total = total - ultimo
            itens = itens - 1
            correcoes = correcoes + 1
            ultimo = None
            print("item retirado")
        continue
    if linha.count(";") != 2:
        print("faltou parte: produto;quantidade;centavos")
        continue
    produto, quantidade, centavos = linha.split(";")
    if not (quantidade.isdecimal() and centavos.isdecimal()):
        print("use só algarismos na quantidade e no preço")
        continue
    ultimo = int(quantidade) * int(centavos)
    total = total + ultimo
    itens = itens + 1
    print(f"{quantidade} x {produto} = R$ {ultimo / 100:.2f}")
desconto = 0
if total >= 3000:
    desconto = total // 10
print(f"{itens} itens, {correcoes} correção")
print(f"A pagar: R$ {(total - desconto) / 100:.2f}")
```

O segundo `desfazer` avisa que não há o que tirar. O programa lembra um item só. Desfazer dois exige guardar vários valores, e a ferramenta para isso é a lista, em [aula:lista].

A última linha antes da conta tem uma escolha escondida: **a contagem de correções**. Sandra gostaria de vê-la, porque item retirado também pode ser venda que saiu sem pagar. Nilo pode ler a mesma linha como "estou sendo vigiado" e parar de usar `desfazer`. Aí os erros continuam, e ninguém mais os vê.

As duas leituras fazem sentido. Um acordo possível: a contagem aparece para os dois, sem nome, e serve para achar problema na tela, não para dar bronca. O custo é que, se um dia houver um desvio de verdade, o programa ajudará pouco. Quem decide é a Sandra, com o Nilo na conversa.

## Uma discussão de 1879
O dilema da contagem é mais velho que o computador. Em 4 de novembro de 1879 saiu nos Estados Unidos a patente de uma caixa registradora, de James e John Ritty. O texto diz para que ela serve: o dono da loja vê, em um relance, quanto os empregados receberam no dia. A máquina tem também uma campainha, que toca quando se aperta uma tecla. Se ela não toca, a **freguesa** percebe que o valor não foi registrado direito [@patente1879].

Repare no desenho. Um único som faz a conta, avisa a freguesa e vigia quem está no balcão. Quem comprou a máquina e quem apertava as teclas provavelmente a ouviam de modos diferentes; esta leitura é da aula, e não da patente. O seu programa herda a mesma questão. **Toda tela que mostra um número mostra também o trabalho de alguém.** Antes de mostrar, pergunte quem vai ver e o que fará com aquilo.

## Os testes que a Bia vai pedir
Bia tem vinte minutos. Se você chegar com os testes prontos, ela gasta o tempo no que é difícil. Os melhores ficam nas bordas, onde a regra muda.

| Entrada | O que deve acontecer | O que o teste protege |
|---|---|---|
| total de 2999 | sem desconto | o limite está em centavos: 3000, e não 30 |
| total de 3000 | desconto de 300 | a resposta da Sandra: `>=`, e não `>` |
| total de 3009 | desconto de 300 | a fração jogada fora |
| `fim` logo na primeira linha | 0 itens, 0 a pagar | o caso vazio |
| ` FIM ` com espaços | encerra | o jeito de cada um digitar |
| `banana;3` | aviso, e a conta continua | a compra que já entrou |
| `desfazer` duas vezes | retira um, avisa no segundo | o item que não pode sair duas vezes |

Leve a tabela com uma coluna a mais: o que aconteceu de verdade. Marque em que linha você ficou em dúvida. É ali que a ajuda dela vale mais.

## Exercícios
Tente antes de abrir a solução. Os de texto não têm uma resposta única. A correção vai de 0 a 5.

::: exercicio 1. O invariante com desfazer
Com o comando `desfazer`, a frase "`total` é a soma dos produtos já registrados" ainda vale em toda volta? Reescreva a frase, se for preciso, e diga o que `ultimo` precisa garantir.

::: solucao
A frase passa a ser: "`total` é a soma dos produtos registrados e **não retirados**; e `ultimo` é o valor do produto mais recente, se ele ainda está na conta, ou `None`".

Ao registrar, somamos o valor e guardamos o mesmo valor em `ultimo`. Ao desfazer, subtraímos `ultimo`, que está dentro da soma, e pomos `None`. Sem esse `None`, dois `desfazer` seguidos tirariam o mesmo item duas vezes.
:::
:::

::: exercicio 2. O brinde
Alguém troca `if ultimo is None` por `if not ultimo`. Em qual compra o programa passa a errar?

::: solucao
Quando o último item é um brinde de 0 centavos. O Python trata o zero como falso, então `not ultimo` é verdadeiro, e o programa diz "nada para desfazer" com um item ali. `None` significa "não há item". Zero significa "há um item, e ele não custa nada". São informações diferentes ([aula:vazio]).

```python rodar
ultimo = 0
print(not ultimo, ultimo is None)
```
:::
:::

::: exercicio 3. Os totais que pagam mais por menos
Com a regra da Sandra, conte quantos totais, de 1 a 2999 centavos, pagam mais do que uma compra de 3000.

::: solucao
A compra de 3000 paga 2700. Abaixo do limite, cada total paga ele mesmo. Os que passam de 2700 vão de 2701 a 2999: são 299.

```python rodar
print(len(range(2701, 3000)))
```

`range` para antes do 3000, então `len` conta de 2701 a 2999. Tirar um do outro, $2999 - 2701 = 298$, esquece uma das pontas. É o engano mais comum nesse tipo de conta.
:::
:::

::: exercicio 4. Por escrito: conserte o pedido
Você recebeu esta mensagem, às 22h40: "oi, meu programa não funciona, já tentei de tudo, me ajuda?? é urgente". Reescreva como se fosse sua. O programa é o caixa, e o defeito é a linha vazia. Use até 90 palavras.

::: solucao
Uma resposta possível: "Oi, Bia. Meu caixa para quando chega uma linha vazia. Entrada: `banana;3;450`, Enter, `fim`. Eu esperava que ele pulasse. A última linha é `ValueError: not enough values to unpack (expected 3, got 1)`. Já pus um `if` depois do `split`, e não mudou. Queria uma pista, não o código. A feira é sábado; hoje estou usando o papel. Amanhã serve? Se não der, me diga que eu procuro outra pessoa."

**Correção, de 0 a 5.** Traz a menor entrada que falha e o que se esperava (1). Copia a última linha do erro (1). Conta uma tentativa concreta (1). Diz o tipo de ajuda, pista ou solução (1). Dá um prazo verdadeiro e uma saída a quem recebe (1). "Já tentei de tudo", sem dizer o quê, não vale como tentativa.
:::
:::

::: exercicio 5. Em voz alta: "não entendi"
Bia explica depressa e pergunta: "deu para entender?". Você entendeu até o `split` e se perdeu no `int`. Outras três pessoas estão ouvindo e parecem ter entendido. Grave ou diga em voz alta a sua resposta, em até 20 segundos.

::: solucao
"Até o `split` eu acompanhei: ele corta em três. Me perdi no `int`. Por que precisa, se o 3 já parece número?"

**Correção, de 0 a 5.** Diz até onde entendeu (1) e onde parou (1). Faz uma pergunta que dá para responder (2). Não se xinga ("sou burra") nem acusa ("você corre demais") (1). Se quiser outro ritmo, peça: "pode repetir essa linha devagar?".

O que se perde com a melhor resposta: por uns segundos, os outros sabem que você não sabia. É possível que alguém ali também não soubesse.
:::
:::

::: exercicio 6. Escolha com custo: a fila ou o conserto
Volte ao sábado, às 11 horas. Agora mude um dado: Sandra tinha dito que preferia continuar no papel, e foi você quem insistiu no programa. Escreva o que diz a ela, ao Nilo e à Bia, nessa ordem, uma ou duas frases para cada. Depois diga o que você perde.

::: solucao
Uma resposta defensável. À Sandra: "É erro do programa. Vamos no papel até o meio-dia, e às três eu mostro o conserto funcionando." Ao Nilo: "Não foi você. Me diz depois o que você apertou, porque isso me ajuda a consertar." À Bia, quando ela terminar o atendimento: "Falhou com linha vazia. Eu conserto; você olha o teste às duas e meia, cinco minutos?"

**Correção, de 0 a 5.** A fila vem antes da explicação (1). A culpa do Nilo é retirada em voz alta, no mesmo lugar em que apareceu (1). O pedido à Bia tem hora e tamanho (1). A perda está escrita sem enfeite (2).

A perda honesta: Sandra cedeu à sua ideia e saiu prejudicada, e pode dizer não à próxima. Quem responde "não perco nada" não leu a situação.
:::
:::

::: exercicio 7. Prova de fôlego: um pedido que parece técnico
Sandra pede: "faz o programa mostrar quantos erros o Nilo fez no dia". O que você responde? Use até 200 palavras. Inclua uma pergunta, uma alternativa e um limite.

::: solucao
Uma resposta forte começa pela pergunta: "o que você quer resolver com esse número?". Se for a fila lenta, conte as linhas recusadas **por motivo**: linha vazia, parte que faltou, letra no lugar de número. Isso mostra o que mudar na tela. Se for dinheiro que não bate, o número de erros de digitação não responde. É preciso comparar vendas e caixa.

Um limite: a contagem com nome muda o que mede. Nilo pode deixar de usar `desfazer` ou anotar no papel, e o número cai sem que nada melhore. Ele também precisa saber que existe contagem e para quê.

**Correção, de 0 a 5.** Pergunta a finalidade antes de aceitar ou recusar (1). Oferece uma medida que serve a ela (1). Prevê o que o Nilo fará com a contagem e defende que ele saiba (2). Reconhece que a Sandra pode ter um motivo sério e que a decisão é dela (1). Recusar com "isso é vigilância" e parar aí vale no máximo 2: não resolve o que a incomoda.
:::
:::

## Um roteiro de pesquisa que cabe em um semestre
**Pergunta.** Uma ficha de pedido de ajuda, com as seis partes desta aula, faz a resposta chegar mais cedo e o aprendizado durar mais?

1. **Quem.** Turmas de primeira disciplina de programação, com consentimento e liberdade de sair sem prejuízo.
2. **Como.** Sorteio por turma. Um grupo pede ajuda com a ficha; o outro, em texto livre com o mesmo número de campos vazios, para que o esforço seja parecido.
3. **Medidas.** Tempo até a primeira resposta útil; quantas perguntas de volta foram necessárias; e um problema parecido, resolvido sozinho, sete dias depois.
4. **Ameaças.** A ficha pode espantar quem já tinha receio de pedir. Conte também **quem não pediu**, ou o resultado parecerá melhor do que é. Quem ajuda percebe o grupo pela forma do texto, e isso não dá para esconder.

# lembrar
## Perguntar a uma máquina custa menos vergonha. E o resto?
Hoje muita gente pergunta primeiro a um assistente de IA. Irene Hou e colegas ouviram estudantes de computação da América do Norte em 2023: 47 no questionário e 8 em entrevista. Para 68,1%, a ferramenta era mais conveniente do que as alternativas. Mas 51,1% discordavam que ela desse uma resposta melhor, e 7 dos 8 entrevistados ainda preferiam perguntar a colegas [@hou2024, p. 6].

Uma das pessoas disse que achava rude pedir mais e mais detalhes a alguém, e que com a máquina não tinha essa preocupação [@hou2024, p. 4]. É a vergonha desta aula, resolvida por um atalho. O atalho tem valor. Ele também tem três custos.

- **Precisa de alguém que confira.** Uma das pessoas entrevistadas contou que a ferramenta gerou um comando que não existia na linguagem [@hou2024, p. 6]. Quem começa é quem menos percebe.
- **Pode virar ajuda executiva.** Pedir o código pronto ficou rápido demais. Peça a pista, e não a solução.
- **Não conhece a Sandra.** A máquina pode dizer que há um degrau no desconto. Só a dona da banca sabe se ela quer o degrau.

O estudo é pequeno e de 2023. As ferramentas mudaram desde então, e as preferências também podem ter mudado.

## O que está firme e o que está aberto
**Firme.** O invariante do laço e as contas do degrau e do arredondamento são provas: valem para qualquer compra que siga as regras. Ouvir mais "sim" do que se espera apareceu em pesquisas de grupos diferentes, com pedidos pequenos [@flynn2008; @zhao2022].

**Provável.** Errar no treino e comparar com o certo ajuda a transferir para tarefas novas [@keith2008, p. 19]. Pedir para entender combina melhor com o aprendizado do que pedir pronto [@fong2023].

**Aberto.** Zhang e Fiorella dizem que falta saber como a emoção de quem erra muda o que ela aprende [@zhang2022]. Para investigar, seria preciso medir a emoção **na hora** do erro, e não meses depois, e comparar turmas em que o erro é tratado de modos diferentes. A ameaça maior: a turma que acolhe o erro também costuma ter outra pessoa ensinando.

No Brasil encontramos pouco. Cassia Guerreiro estudou 86 estudantes de Engenharia de uma instituição militar, do primeiro e do segundo ano. Quem estava no segundo ano tendia mais a **evitar** pedir ajuda do que quem acabara de entrar [@guerreiro2024]. É uma amostra pequena, de um lugar só. Mesmo assim, deixa uma pergunta boa para você: daqui a um ano, com mais gente achando que você já sabe, vai continuar perguntando?

## Um degrau acima
Quem é **principal** olha o sábado e não pergunta "quem errou?". Pergunta por que um programa novo foi para a feira no dia mais cheio, sem um plano de voltar ao papel. Quem é **diretora** repara em outra coisa: se Nilo tivesse medo de falar, o defeito só apareceria no caixa do mês. Para ela, a facilidade com que a pessoa mais nova diz "deu errado" é informação sobre o risco da empresa.

As duas leituras voltam com teoria e crítica em [aula:segpsico], e a arte de dizer "não sei" em uma conversa difícil está em [aula:naosei].

## Para levar na segunda-feira
1. Antes de programar, escreva quem pediu, quem usa e quem revisa. Uma linha para cada.
2. Quando achar um caso estranho, mostre o caso a quem pediu. Não decida o preço dos outros.
3. Pare de tentar quando as ideias novas acabarem.
4. Peça com a entrada que falha, o que esperava, o que veio, o que tentou e o tipo de ajuda.
5. Diga até onde entendeu.
6. Assuma o erro no mesmo lugar em que a culpa caiu.
7. Conte como terminou e quem ajudou.
