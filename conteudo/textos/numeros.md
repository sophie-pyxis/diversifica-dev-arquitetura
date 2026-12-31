# ideia
## O tipo é um combinado sobre o que se pode fazer com o valor
Você já sabe que `12` é `int` e que `12.0` é `float`. Falta uma pergunta: para que serve saber o tipo?

Serve para prever. Todo valor no Python tem um **tipo**, e o tipo diz quais contas aquele valor aceita e o que cada conta devolve. O mesmo sinal pode fazer coisas diferentes, conforme o tipo que encontra.

```python rodar
print(12 * 2)
print(12.0 * 2)
print("12" * 2)
```

As três linhas pedem "vezes 2". A primeira devolve um inteiro. A segunda devolve um decimal. A terceira repete o texto, porque para textos o `*` quer dizer repetir. Nenhuma dá erro. Por isso o tipo importa: ele decide o que acontece mesmo quando a tela não reclama.

```svg alt="Três valores, 12, 12.0 e 12 entre aspas, passam pela mesma ordem vezes 2 e saem como 24, 24.0 e 1212" legenda="Cada linha segue da esquerda para a direita. A ordem é a mesma nas três. O que muda o resultado é o tipo de quem entra."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="164" y="16" width="72" height="238" rx="12" fill="#322a46" stroke="#c084fc" stroke-width="3"/><text x="200" y="145" text-anchor="middle" font-family="monospace" font-size="26" font-weight="700" fill="#e6edf3">* 2</text><g stroke-width="3" fill="none"><path d="M116 60H156" stroke="#6aaeff"/><path d="M116 135H156" stroke="#34d399"/><path d="M116 210H156" stroke="#facc15"/><path d="M244 60H284" stroke="#6aaeff"/><path d="M244 135H284" stroke="#34d399"/><path d="M244 210H284" stroke="#facc15"/></g><g stroke-width="2.5"><rect x="16" y="34" width="100" height="52" rx="26" fill="#12304f" stroke="#6aaeff"/><rect x="16" y="109" width="100" height="52" rx="26" fill="#123328" stroke="#34d399"/><rect x="16" y="184" width="100" height="52" rx="6" fill="#3a3110" stroke="#facc15"/><rect x="286" y="34" width="100" height="52" rx="26" fill="#12304f" stroke="#6aaeff"/><rect x="286" y="109" width="100" height="52" rx="26" fill="#123328" stroke="#34d399"/><rect x="286" y="184" width="100" height="52" rx="6" fill="#3a3110" stroke="#facc15"/></g><g font-family="monospace" font-size="21" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="66" y="61">12</text><text x="66" y="136">12.0</text><text x="66" y="211">"12"</text><text x="336" y="61">24</text><text x="336" y="136">24.0</text><text x="336" y="211">1212</text></g><g font-size="15" text-anchor="middle"><g fill="#6aaeff"><text x="66" y="79">inteiro</text><text x="336" y="79">inteiro</text></g><g fill="#34d399"><text x="66" y="154">decimal</text><text x="336" y="154">decimal</text></g><g fill="#facc15"><text x="66" y="229">texto</text><text x="336" y="229">repetiu</text></g></g><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="2.4s" repeatCount="indefinite" path="M116 60H284"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.4s" repeatCount="indefinite" path="M116 135H284"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M116 210H284"/></circle></svg>
```

::: definicao Tipo
Um **tipo** é um conjunto de valores junto com as operações que valem para eles. `int` são os números inteiros, com sinal, sem limite de tamanho além da memória do computador. `float` são números com parte decimal, guardados em um espaço de tamanho fixo [@pystdtypes].
:::

A palavra *float* vem de "ponto flutuante". O ponto pode andar: 2.5, 250.0 e 0.0025 usam os mesmos algarismos com o ponto em lugares diferentes. A segunda parte desta aula mostra o que esse espaço fixo custa.

## Contar e medir é uma boa primeira pergunta, e não uma lei
A regra da primeira passada ("contou, `int`; mediu, `float`") acerta quase sempre. Vale saber de onde ela vem e onde ela falha.

Em 1946, o psicólogo S. S. Stevens propôs separar os números pelo que eles representam. Alguns são só nomes, como o número na camisa de um time. Outros indicam ordem. Outros são quantidades de verdade, com um zero que quer dizer "nada". Para cada grupo, ele dizia quais contas fazem sentido. A classificação entrou em muitos livros de estatística [@velleman1993].

Paul Velleman e Leland Wilkinson discordaram. Eles contam a história de uma festa em que cada pessoa recebia, na entrada, um bilhete numerado em sequência. O sorteado foi o 126. Uma participante olhou o próprio bilhete para saber se tinha ganhado. Ali, 126 era um nome. Em seguida ela olhou a sala e estranhou, porque não parecia haver 126 pessoas. Agora, o mesmo 126 era uma contagem. Os autores concluem que o sentido de um número depende também da pergunta que se faz a ele [@velleman1993].

Os dois lados ajudam você. De Stevens, fique com a pergunta: **o que este número representa?** Dos críticos, fique com o cuidado: a resposta não está dentro do número. O Python também não sabe. Ele sabe que `126` é `int`. Se é bilhete, gente ou quilo, só você sabe.

## Um código feito de algarismos não é uma quantidade
CEP, telefone, matrícula e número de ficha usam algarismos, mas ninguém soma dois CEPs. São nomes. Guarde como texto, entre aspas.

A razão prática é o zero da esquerda. Para uma quantidade, `0412` e `412` são a mesma coisa. Para um código, são duas fichas diferentes. O Python nem aceita o zero na frente de um inteiro:

```python rodar falha
ficha = 0412
```

A mensagem diz que zeros à esquerda não são permitidos em um inteiro e sugere outra escrita, usada para uma base diferente de 10. Aqui a sugestão não serve. O conserto é `ficha = "0412"`.

O JSON, um formato de texto muito usado para mandar dados de um programa a outro, tem a mesma proibição para números [@rfc8259, seção 6]. Quem manda a ficha como número perde o zero antes de a mensagem sair.

Um teste rápido para decidir: **faz sentido perguntar "quanto dá a metade disso?"**. Metade de 40 quilos, sim. Metade da ficha 0412, não.

# imagine
## A fita métrica acerta na diferença e esconde duas coisas
A loja de tecidos acerta no principal: gente se conta, pano se mede. Mas a imagem engana em dois pontos.

- **A fita parece contínua.** Entre dois tracinhos sempre dá para imaginar outro ponto. No `float`, não: existe um vizinho seguinte, e nada entre os dois. A distância entre vizinhos é minúscula perto do 1 e cresce junto com o número.
- **A fita traz a unidade escrita.** Ela é de centímetros, e todo mundo vê. O número no Python não traz unidade nenhuma. `2.5` pode ser metro, quilo ou hora, e a conta sai do mesmo jeito.

O primeiro ponto explica as surpresas da próxima parte. O segundo já custou uma sonda espacial, e a história está mais abaixo.

# preveja
## A resposta certa desta previsão já foi outra
Se você previu `2` para a última linha da primeira passada, a sua resposta já esteve certa. No Python 2, `10 / 5` dava `2`, e `7 / 2` dava `3`. Dois inteiros devolviam um inteiro, e o resto sumia sem aviso.

Guido van Rossum, que criou o Python, conta que copiou essa regra da linguagem C e que depois passou a vê-la como um erro de projeto com consequências enormes. O motivo é que todas as outras contas dão o mesmo valor com `10` e com `10.0`. Só a divisão mudava, e mudava calada. Ele mesmo caiu nisso em um programa que desenhava um relógio de ponteiros: a posição saía errada, e só dava para notar em certas horas do dia [@rossum2009].

A mudança teve oposição. Havia quem achasse que descobrir a divisão inteira era uma espécie de rito de entrada de quem programa [@rossum2009]. A proposta que resolveu a questão é de 2001. Ela separou dois sinais: `/` para a divisão comum e `//` para a que fica só com a parte inteira. O novo `/` virou padrão no Python 3 [@pep238].

Repare no princípio que ganhou: **o tipo do resultado deve depender da conta, e não de um acaso nos valores**. Com `/`, o resultado é `float` sempre. Você sabe disso antes de conhecer os números.

## Em outras linguagens a surpresa continua
Um grupo da Universidade de São Paulo examinou 2.233 programas de estudantes de engenharia que refaziam a disciplina introdutória. Entre os que usavam C, esperar um resultado decimal da divisão de dois inteiros apareceu em nove ocorrências. Em uma delas a pessoa não chegou a resolver. O conserto levou, em média, 3,3 envios [@bosse2021, tabela 1].

O número é pequeno, e o grupo é particular: só 34 pessoas usavam C, e todas já tinham sido reprovadas uma vez. Ele mostra que o tropeço existe, e não quanto ele é comum.

Tobias Kohn, na tese em que descreve um ambiente de ensino baseado no Python 2, trocou o comportamento da divisão pelo do Python 3. A razão que ele dá é a previsão: olhando só o nome de uma variável, ninguém sabe se ali dentro há um inteiro ou um decimal, e então ninguém sabe o que a conta vai dar [@kohn2017, p. 34].

## Quatro previsões que costumam falhar
| Conta | Previsão comum | O que sai | Regra |
|---|---|---|---|
| `6 / 3` | `2` | `2.0` | `/` devolve `float` |
| `0.5 + 0.5` | `1` | `1.0` | dois `float` dão `float`, mesmo inteiro no valor |
| `2 * 3.0` | `6` | `6.0` | na mistura, o inteiro vira `float` |
| `6 == 6.0` | `False` | `True` | o sinal `==` compara o valor, e não o tipo |

A última linha usa um sinal que você verá em breve: `==` pergunta se dois valores são iguais. Os tipos são diferentes e o valor é o mesmo. As duas coisas são verdade.

# rodar
## O inteiro ganha espaço; o float recebe uma mala de tamanho fixo
A partir daqui o texto sobe um pouco. Se for a sua primeira leitura, olhe os desenhos, rode os programas e volte outro dia para as contas.

O computador guarda números com zeros e uns. Cada 0 ou 1 é um **bit**. O `int` do Python usa quantos bits precisar. Um número maior ocupa mais memória, e pronto:

```python rodar
print(2**10)
print(2**100)
```

O sinal `**` é a potência: 2 multiplicado por ele mesmo, 10 vezes e 100 vezes. O segundo resultado tem 31 algarismos, todos certos.

O `float` faz outra escolha. Em quase todas as máquinas de hoje, ele segue um padrão que reserva 53 bits para os algarismos do número [@pyfloating]. São 53, quer você guarde o peso de uma formiga, quer guarde a distância até o Sol. Em troca, a conta é rápida, e o tamanho na memória é sempre igual.

```svg alt="Em cima, um trem com vagões que podem aumentar representa o int. Embaixo, uma mala fechada com 53 espaços representa o float" legenda="O trem do `int` engata mais um vagão quando o número cresce. A mala do `float` tem sempre 53 espaços: o que não cabe é arredondado."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#17202c"/><text x="16" y="30" font-size="18" font-weight="700" fill="#6aaeff">int: cresce quando precisa</text><path d="M0 116H400" stroke="#64748b" stroke-width="4"/><path d="M0 122H400" stroke="#33445a" stroke-width="3" stroke-dasharray="10 8"/><g><path d="M20 96V62h34V50h26v46z" fill="#fb8b8b"/><rect x="60" y="56" width="14" height="14" fill="#17202c"/><rect x="26" y="44" width="10" height="18" fill="#fb8b8b"/><g fill="#6aaeff"><rect x="90" y="60" width="62" height="36" rx="4"/><rect x="162" y="60" width="62" height="36" rx="4"/><rect x="234" y="60" width="62" height="36" rx="4"/></g><g fill="#e6edf3"><circle cx="34" cy="104" r="9"/><circle cx="66" cy="104" r="9"/><circle cx="106" cy="104" r="9"/><circle cx="138" cy="104" r="9"/><circle cx="178" cy="104" r="9"/><circle cx="210" cy="104" r="9"/><circle cx="250" cy="104" r="9"/><circle cx="282" cy="104" r="9"/></g></g><g class="move"><rect x="314" y="60" width="62" height="36" rx="4" fill="none" stroke="#6aaeff" stroke-width="3" stroke-dasharray="6 4"/><text x="345" y="86" text-anchor="middle" font-size="24" font-weight="700" fill="#6aaeff">+</text><animateTransform attributeName="transform" type="translate" values="8 0;-6 0;8 0" dur="2.8s" repeatCount="indefinite"/></g><text x="16" y="160" font-size="18" font-weight="700" fill="#c084fc">float: a mala tem sempre 53 espaços</text><path d="M120 186v-12h54v12" fill="none" stroke="#c9a86a" stroke-width="6"/><rect x="16" y="184" width="262" height="84" rx="12" fill="#8a5a35" stroke="#c9a86a" stroke-width="4"/><g stroke="#f3ead2" stroke-width="7" stroke-dasharray="7 5"><path d="M34 208H262M34 226H262M34 244H226"/></g><g class="move"><rect x="306" y="204" width="34" height="38" rx="5" fill="#facc15"/><text x="323" y="231" text-anchor="middle" font-size="22" font-weight="700" fill="#14181d">3</text><animateTransform attributeName="transform" type="translate" values="0 0;10 5;0 0" dur="2.4s" repeatCount="indefinite"/></g><text x="339" y="266" text-anchor="middle" font-size="15" fill="#facc15">não coube</text></svg>
```

Na base 10, 53 bits equivalem a mais ou menos 15 ou 16 algarismos. Para medir pano, terra ou tempo, sobra. Veja o que acontece quando não sobra:

```python rodar
grande = 9007199254740993
print(grande)
print(float(grande))
```

`float(...)` pede ao Python a versão decimal do número. O 3 do fim virou 2. Não houve erro na tela. O número não cabia nos 53 bits, e o Python guardou o vizinho mais próximo que cabia.

## Os vizinhos se afastam conforme o número cresce
Imagine uma escada em que os degraus de baixo são baixinhos e os de cima são altos. O `float` é assim. Ele só pisa nos degraus. Perto do 1, o degrau seguinte está a uma distância que nenhuma balança percebe. Perto de nove quatrilhões, o degrau seguinte está a 2 unidades.

```svg alt="Escada com degraus cada vez mais altos. Perto de 1 o degrau é quase invisível, perto de um milhão ainda é minúsculo e perto de nove quatrilhões mede 2" legenda="Fora de escala. O `float` só pisa nos degraus. Quanto maior o número, maior o salto até o vizinho seguinte."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M14 250V240H44V232H74V222H104V206H150V186H196V156H250V114H306V56H386V250z" fill="#12304f" stroke="#6aaeff" stroke-width="3"/><g stroke="#facc15" stroke-width="2.5" fill="none"><path d="M296 114V56M290 62l6-7 6 7M290 108l6 7 6-7"/></g><g font-size="16"><text x="16" y="156" fill="#34d399">perto de 1</text><text x="16" y="178" fill="#34d399" font-size="15">quase nada</text><text x="190" y="92" fill="#facc15" font-weight="700">salto de 2</text></g><g font-size="15" fill="#e6edf3" text-anchor="middle"><text x="60" y="270">1</text><text x="180" y="270">1 milhão</text><text x="330" y="270">9 quatrilhões</text></g><circle class="move" cx="0" cy="0" r="9" fill="#f472b6"><animateMotion dur="6s" repeatCount="indefinite" path="M30 230 L58 222 L90 212 L126 196 L172 176 L222 146 L276 104 L344 46 L344 46"/></circle><text x="16" y="32" font-size="17" font-weight="700" fill="#e6edf3">O float só pisa nos degraus</text></svg>
```

O programa abaixo mede o tamanho do degrau. Ele usa recursos que você ainda não estudou. Leia como quem lê uma tabela: à esquerda, o número; à direita, a distância até o próximo `float`.

```python rodar
import math

for x in (1.0, 1000.0, 1000000.0, 2.0**53):
    print(x, math.ulp(x))
```

A escrita `e-16` quer dizer "ande com o ponto 16 casas para a esquerda". O primeiro degrau é 0,0000000000000002, com arredondamento.

## Em outras linguagens, o inteiro também viaja de mala
O inteiro sem limite é uma escolha do Python, e não uma lei dos computadores. No começo havia dois tipos de inteiro na linguagem. O comum tinha tamanho fixo, em geral 32 ou 64 bits, e dava erro quando a conta passava do limite. Uma proposta de 2001 juntou os dois. Um dos argumentos foi pensado em você: é uma coisa a menos para aprender antes de começar [@pep237].

Muitos programas e bancos de dados ainda guardam inteiros em 32 bits. Com um bit para o sinal, o maior valor possível é este:

```python rodar
maior = 2**31 - 1
print(maior)
print(maior + 1)
```

São pouco mais de dois bilhões. O Python soma 1 sem se importar. Em um campo de 32 bits, o número seguinte não existe, e o sistema recusa, para ou mostra um valor sem sentido, conforme a linguagem. Guarde a pergunta para o dia em que o seu número sair do Python e for morar em outro lugar: **qual é o maior valor que cabe lá?**

## Onde isso aparece no trabalho de verdade
Quase ninguém conta até nove quatrilhões. Mas muitos sistemas dão a cada pedido, mensagem ou cliente um número de identificação enorme. Se esse número passar por um `float` no caminho, os últimos algarismos podem mudar, e o pedido de uma pessoa vira o de outra.

A norma do JSON avisa: só os inteiros de $-(2^{53}-1)$ a $2^{53}-1$ têm garantia de chegar iguais a programas que guardam números nesse formato [@rfc8259, seção 6]. É a mesma fronteira do nosso exemplo. A saída também é a mesma da ficha 0412: identificação é nome, e nome vai como texto.

# linhas
## Na mistura, quem cede é o inteiro
A documentação descreve a regra com uma imagem de largura: quando os dois lados da conta têm tipos diferentes, o mais estreito é alargado para o tipo do outro. Entre `int` e `float`, quem muda é o `int` [@pystdtypes].

Faz sentido? Se fosse o contrário, `10 + 2.5` perderia o meio. O inteiro consegue virar `10.0` sem perder nada, desde que não seja grande demais. "Grande demais" tem um valor exato, e dá para provar qual é.

::: teorema Até onde todo inteiro cabe
Todo inteiro de 0 a $2^{53}$ tem um `float` exatamente igual a ele. O inteiro $2^{53}+1$ não tem.
:::

::: demonstracao
Um `float` positivo tem a forma $m \times 2^{e}$, em que $m$ é um inteiro menor que $2^{53}$ (são os 53 bits) e $e$ é um inteiro que diz para onde o ponto anda. Os limites de $e$ são largos e não atrapalham aqui.

*Primeira parte.* Se $n$ é menor que $2^{53}$, escolha $m = n$ e $e = 0$. Dá $n \times 1 = n$. Se $n$ é igual a $2^{53}$, escolha $m = 2^{52}$ e $e = 1$. Dá $2^{52} \times 2 = 2^{53}$.

*Segunda parte.* Suponha que $2^{53}+1 = m \times 2^{e}$. Há dois casos. Se $e$ é 1 ou mais, o lado direito é par, e $2^{53}+1$ é ímpar. Não pode. Se $e$ é 0 ou negativo, então $m = (2^{53}+1) \times 2^{-e}$, que é pelo menos $2^{53}+1$. Mas $m$ tem de ser menor que $2^{53}$. Também não pode. Logo, esse `float` não existe. $\blacksquare$
:::

O número do programa, 9007199254740993, é justamente $2^{53}+1$. A demonstração foi escrita para esta aula; o resultado é conhecido e está por trás do aviso da norma do JSON.

## O tipo pode mudar no meio do programa
Uma variável não tem tipo fixo. Quem tem tipo é o valor guardado nela. Acompanhe `total` neste programa de uma horta, em quilos:

```python rodar
total = 0
print(total, type(total))
total = total + 12
print(total, type(total))
total = total + 3.5
print(total, type(total))
total = total - 0.5
print(total, type(total))
```

Nas duas primeiras linhas da tela, `total` é inteiro. Entra um 3.5 e ele vira `float`. No fim o valor volta a ser redondo, 15, e a tela mostra `15.0`. **Depois que um decimal entra na conta, somar e subtrair não trazem o inteiro de volta.** Você precisa pedir, com `int` ou `round`.

Isso dá um jeito de investigar. Quando um `.0` aparecer onde você não esperava, volte linha por linha e procure o primeiro lugar em que entrou um ponto ou uma barra `/`. Um `print(type(total))` no meio do caminho mostra de que lado da mudança você está. Depois apague essa linha: ela é uma lanterna, e não parte da casa.

## De volta para inteiro: cortar é diferente de arredondar
Às vezes você tem 3.9 e quer um inteiro. O Python oferece dois caminhos, e eles não concordam:

```python rodar
print(int(3.9))
print(round(3.9))
print(int(-3.9))
```

`int` corta o que vem depois do ponto e fica com o que estava antes. `round` procura o inteiro mais próximo. Se a pergunta é "quantos metros inteiros eu já tenho?", corte. Se é "mais ou menos quantos metros?", arredonde. A aula [aula:dinheiro] trata do caso em que a diferença entre os dois é de centavos e alguém paga por ela.

# quebre
## O sinal que separa milhares em um lugar separa decimais em outro
No Brasil, o ponto agrupa os milhares e a vírgula separa os decimais: 1.250,75. No Reino Unido é o contrário: 1,250.75. O Python usa o ponto para os decimais e não aceita separador de milhar com ponto nem com vírgula. Se quiser agrupar, use o traço baixo: `1_250`.

| Você digita | O Python entende | Avisa? |
|---|---|---|
| `1250` | mil duzentos e cinquenta | certo |
| `1_250` | mil duzentos e cinquenta | certo |
| `1.250` | um e vinte e cinco | não |
| `1,250` | dois números, 1 e 250 | não |

As duas últimas linhas são perigosas porque o programa segue em frente.

Existe uma regra mundial? Existe um acordo. O documento oficial do Sistema Internacional de Unidades aceita o ponto **ou** a vírgula como separador decimal, conforme o costume da língua. Para agrupar os algarismos de três em três, ele manda usar um espaço, e nunca ponto nem vírgula [@bipm2019, seção 5.4.4]. Com o espaço, 1 250 não tem duas leituras. É uma boa escolha para uma folha que várias pessoas vão ler.

## A folha no portão dizia menos de um terço da verdade
Nilza está no segundo mês de estágio na Volta Inteira, uma cooperativa de reciclagem. O lugar, as pessoas e os números são inventados. Naquela manhã três caminhões passaram pela balança. O comprovante de cada um dizia: `1.250`, `980` e `1.100`, em quilos. Nilza copiou os números como estavam:

```python rodar
carga1 = 1.250
carga2 = 980
carga3 = 1.100
print(carga1 + carga2 + carga3)
```

O programa rodou sem erro. Fábio, que fecha o pagamento, estava com pressa e pediu a folha impressa. Às 8h ela foi para o portão: "Total da manhã: 982.35 kg".

```svg alt="Caminhão sobre a balança, com visor 1.250. À esquerda, Marlene lê mil duzentos e cinquenta quilos. À direita, o Python lê um e vinte e cinco" legenda="O mesmo visor chega a dois leitores. Cada um usa o ponto do seu jeito, e nenhum avisa o outro."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#17202c"/><rect x="90" y="110" width="220" height="12" rx="3" fill="#a9b7c6"/><g><rect x="112" y="42" width="116" height="50" rx="4" fill="#34d399"/><path d="M232 92V56h30l20 20v16z" fill="#facc15"/><path d="M242 62h16l12 14h-28z" fill="#17202c"/><g fill="#0a0e12" stroke="#e6edf3" stroke-width="3"><circle cx="140" cy="98" r="11"/><circle cx="200" cy="98" r="11"/><circle cx="258" cy="98" r="11"/></g><path d="M156 76l14-22 14 22zM170 58" fill="none" stroke="#17202c" stroke-width="4"/></g><rect x="140" y="130" width="120" height="42" rx="6" fill="#0a0e12" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="160" text-anchor="middle" font-family="monospace" font-size="25" font-weight="700" fill="#fb8b8b">1.250</text><g fill="none" stroke-width="3"><path d="M140 152H86V194" stroke="#34d399"/><path d="M260 152H314V194" stroke="#c084fc"/></g><g stroke-width="2.5"><rect x="12" y="196" width="180" height="80" rx="10" fill="#123328" stroke="#34d399"/><rect x="208" y="196" width="180" height="80" rx="10" fill="#322a46" stroke="#c084fc"/></g><g><circle cx="36" cy="222" r="10" fill="#8a5a35"/><path d="M22 250c0-22 28-22 28 0z" fill="#f472b6"/><rect x="220" y="214" width="30" height="24" rx="3" fill="#0a0e12" stroke="#e6edf3" stroke-width="2"/><path d="M214 244h42" stroke="#e6edf3" stroke-width="4"/></g><g font-size="16" fill="#e6edf3"><text x="60" y="226">Marlene</text><text x="264" y="226">Python</text></g><g font-size="19" font-weight="700"><text x="60" y="256" fill="#34d399">1 250 kg</text><text x="264" y="256" fill="#c084fc">1.25</text></g><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.4s" repeatCount="indefinite" path="M140 152H86V194"/></circle><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="2.4s" repeatCount="indefinite" path="M260 152H314V194"/></circle></svg>
```

Às 11h, Marlene, que trabalha na separação, chamou Nilza. Ela não lê código. Disse assim: "Um caminhão desses sozinho traz quase isso. Foram três".

Nilza respondeu o que muita gente responde: "O programa está certo, eu conferi a soma". A soma estava certa mesmo. O que estava errado tinha entrado antes dela.

Olhe o que cada pessoa tinha na mão. Fábio tinha um prazo e uma folha que parecia limpa. Nilza tinha um programa sem mensagem de erro e usou isso como prova. Marlene tinha anos olhando caminhão. Foi a única que comparou o número com o mundo.

Nilza refez a conta com `1250` e `1100` e chegou a 3330. E agora? Fábio sugeriu trocar a folha em silêncio: ninguém tinha recebido por aquele número, e um aviso assustaria à toa. Ele tinha um argumento. Aviso demais também cansa. Só que dois cooperados já tinham lido a folha e ido almoçar achando que a manhã tinha rendido menos de um terço do que rendeu. Trocar calado consertava o papel e deixava os dois com o número antigo na cabeça.

Ela trocou a folha e escreveu embaixo, à mão:

"A folha das 8h estava errada. O total é 3 330 kg, e não 982,35. Eu li 1.250 como um e vinte e cinco. Ninguém foi pago por aquele número. Quem achou foi a Marlene. Nilza, 11h20."

Isso custou. Um colega passou a tarde chamando Nilza de "dona vírgula". E a próxima folha saiu vinte minutos mais tarde, porque agora alguém confere antes. O que ela ganhou só aparece depois: as pessoas passaram a trazer dúvidas para ela, porque viram o que ela faz com um erro.

O gesto que Nilza guardou não é de Python. **Antes de imprimir um total, ela diz em voz alta quanto ele deveria dar, mais ou menos.** Três caminhões, cada um perto de mil quilos: uns três mil. Se a tela mostra 982, a conversa começa ali, e não no portão.

## Um quinto dos artigos, com o mesmo tipo de engano
Programas que adivinham o tipo por você têm um risco próprio. Em 2016, três pesquisadores examinaram planilhas anexadas a artigos de genética. Genes têm nomes curtos, e alguns se parecem com datas: um deles se chamava SEPT2. O Excel, na configuração de fábrica, transforma esse texto em 2 de setembro. Códigos de identificação com um E no meio viram números com expoente. Entre 3.597 artigos com listas de genes, 704 tinham o defeito: 19,6% [@ziemann2016].

O alerta correu o mundo. Cinco anos depois, um grupo repetiu a busca, com uma amostra mais ampla, de 2014 a 2020. Achou o problema em 3.436 de 11.117 artigos, ou 30,9% [@abeysooriya2021].

```svg alt="Duas fileiras de dez folhas. Na de 2016, duas folhas estão marcadas, 19,6%. Na de 2021, três folhas estão marcadas, 30,9%" legenda="Cada folha vale mais ou menos um décimo dos artigos com lista de genes. As marcadas com ! têm nome trocado. As duas amostras são diferentes, então a figura não mostra um aumento."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="14" y="32" font-size="17" font-weight="700" fill="#e6edf3">Estudo de 2016: 19,6%</text><text x="14" y="138" font-size="17" font-weight="700" fill="#e6edf3">Estudo de 2021: 30,9%</text><path d="M16 50h18l8 8v28h-26z" fill="#fb8b8b"/><path d="M21 64h14M21 71h14M21 78h9" stroke="#14181d" stroke-width="2.5"/><path d="M53 50h18l8 8v28h-26z" fill="#fb8b8b"/><path d="M58 64h14M58 71h14M58 78h9" stroke="#14181d" stroke-width="2.5"/><path d="M90 50h18l8 8v28h-26z" fill="#5b6b80"/><path d="M95 64h14M95 71h14M95 78h9" stroke="#14181d" stroke-width="2.5"/><path d="M127 50h18l8 8v28h-26z" fill="#5b6b80"/><path d="M132 64h14M132 71h14M132 78h9" stroke="#14181d" stroke-width="2.5"/><path d="M164 50h18l8 8v28h-26z" fill="#5b6b80"/><path d="M169 64h14M169 71h14M169 78h9" stroke="#14181d" stroke-width="2.5"/><path d="M201 50h18l8 8v28h-26z" fill="#5b6b80"/><path d="M206 64h14M206 71h14M206 78h9" stroke="#14181d" stroke-width="2.5"/><path d="M238 50h18l8 8v28h-26z" fill="#5b6b80"/><path d="M243 64h14M243 71h14M243 78h9" stroke="#14181d" stroke-width="2.5"/><path d="M275 50h18l8 8v28h-26z" fill="#5b6b80"/><path d="M280 64h14M280 71h14M280 78h9" stroke="#14181d" stroke-width="2.5"/><path d="M312 50h18l8 8v28h-26z" fill="#5b6b80"/><path d="M317 64h14M317 71h14M317 78h9" stroke="#14181d" stroke-width="2.5"/><path d="M349 50h18l8 8v28h-26z" fill="#5b6b80"/><path d="M354 64h14M354 71h14M354 78h9" stroke="#14181d" stroke-width="2.5"/><path d="M16 156h18l8 8v28h-26z" fill="#fb8b8b"/><path d="M21 170h14M21 177h14M21 184h9" stroke="#14181d" stroke-width="2.5"/><path d="M53 156h18l8 8v28h-26z" fill="#fb8b8b"/><path d="M58 170h14M58 177h14M58 184h9" stroke="#14181d" stroke-width="2.5"/><path d="M90 156h18l8 8v28h-26z" fill="#fb8b8b"/><path d="M95 170h14M95 177h14M95 184h9" stroke="#14181d" stroke-width="2.5"/><path d="M127 156h18l8 8v28h-26z" fill="#5b6b80"/><path d="M132 170h14M132 177h14M132 184h9" stroke="#14181d" stroke-width="2.5"/><path d="M164 156h18l8 8v28h-26z" fill="#5b6b80"/><path d="M169 170h14M169 177h14M169 184h9" stroke="#14181d" stroke-width="2.5"/><path d="M201 156h18l8 8v28h-26z" fill="#5b6b80"/><path d="M206 170h14M206 177h14M206 184h9" stroke="#14181d" stroke-width="2.5"/><path d="M238 156h18l8 8v28h-26z" fill="#5b6b80"/><path d="M243 170h14M243 177h14M243 184h9" stroke="#14181d" stroke-width="2.5"/><path d="M275 156h18l8 8v28h-26z" fill="#5b6b80"/><path d="M280 170h14M280 177h14M280 184h9" stroke="#14181d" stroke-width="2.5"/><path d="M312 156h18l8 8v28h-26z" fill="#5b6b80"/><path d="M317 170h14M317 177h14M317 184h9" stroke="#14181d" stroke-width="2.5"/><path d="M349 156h18l8 8v28h-26z" fill="#5b6b80"/><path d="M354 170h14M354 177h14M354 184h9" stroke="#14181d" stroke-width="2.5"/><g font-size="19" font-weight="700" fill="#facc15" text-anchor="middle"><text x="29" y="106">!</text><text x="66" y="106">!</text><text x="29" y="212">!</text><text x="66" y="212">!</text><text x="103" y="212">!</text></g><rect class="move" x="10" y="46" width="34" height="44" rx="5" fill="none" stroke="#facc15" stroke-width="2.5"><animateTransform attributeName="transform" type="translate" values="0 0;333 0;0 0" dur="7s" repeatCount="indefinite"/></rect></svg>
```

::: limite Piorou mesmo?
Não dá para concluir isso comparando 19,6% com 30,9%. O segundo estudo usou outra coleção de revistas e reconheceu mais formas do erro. Os próprios autores apontam essas duas diferenças. O que se pode dizer é que, dentro do período de 2014 a 2020, a proporção não caiu de forma relevante, apesar do alerta de 2016 [@abeysooriya2021].
:::

O desfecho ensina sobre trabalho em equipe. O comitê que dá nome aos genes decidiu trocar os nomes: SEPT1 passou a SEPTIN1 [@abeysooriya2021]. Foi mais viável mudar o nome dos genes do que mudar o hábito de todo mundo. Às vezes o melhor conserto é deixar o engano impossível, em vez de pedir mais atenção.

## O tipo certo com a unidade errada
Em setembro de 1999, uma sonda da NASA chegou a Marte e se perdeu. A comissão que investigou apontou a causa principal: um arquivo de computador trazia a força dos pequenos motores em unidades inglesas, e quem lia esperava unidades métricas. O efeito dos motores foi subestimado em 4,45 vezes [@nasa1999, seções 2 e 4].

O tipo estava perfeito dos dois lados. Eram números com decimais. O que faltava não cabe em `float`: a palavra que diz *de quê*.

O relatório conta também a parte humana. Meses antes, pessoas da equipe tinham visto que as contas não batiam. A diferença foi comentada de modo informal, por e-mail, e não entrou no sistema que registrava problemas [@nasa1999, seção 5]. Havia uma Marlene ali. O que faltou foi um lugar em que a frase dela virasse tarefa de alguém.

O conserto ao seu alcance hoje custa três letras: ponha a unidade no nome. `carga_kg` em vez de `carga`. `prazo_dias` em vez de `prazo`. O Python não confere a unidade, mas a pessoa que lê o programa passa a conferir. A aula [aula:nomes] fala mais sobre isso.

# agora
## Antes de somar, três perguntas
Leve este quadro para a próxima vez que alguém entregar uma coluna de números a você.

```svg alt="Quatro caminhos a partir da pergunta o que é este número: conta gente ou coisa, int; mede, float; é dinheiro, centavos ou Decimal; é código, texto" legenda="Comece pela pergunta do alto e desça pelo desenho que combina com o seu número. A última linha diz o que usar."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="80" y="12" width="240" height="42" rx="21" fill="#322a46" stroke="#c084fc" stroke-width="2.5"/><text x="200" y="39" text-anchor="middle" font-size="18" font-weight="700" fill="#e6edf3">O que é este número?</text><g fill="none" stroke="#a9b7c6" stroke-width="2.5"><path d="M200 54V76H54V96M200 76H152V96M200 76H248V96M200 76H346V96"/></g><g stroke-width="2.5"><rect x="10" y="98" width="88" height="86" rx="10" fill="#12304f" stroke="#6aaeff"/><rect x="108" y="98" width="88" height="86" rx="10" fill="#123328" stroke="#34d399"/><rect x="204" y="98" width="88" height="86" rx="10" fill="#3a3110" stroke="#facc15"/><rect x="302" y="98" width="88" height="86" rx="10" fill="#3a2226" stroke="#fb8b8b"/></g><g><g fill="#6aaeff"><circle cx="36" cy="120" r="8"/><path d="M24 148c0-24 24-24 24 0z"/><circle cx="70" cy="120" r="8"/><path d="M58 148c0-24 24-24 24 0z"/></g><rect x="120" y="120" width="64" height="20" fill="#34d399"/><path d="M130 120v10M142 120v14M154 120v10M166 120v14M176 120v10" stroke="#14181d" stroke-width="2.5"/><circle cx="240" cy="132" r="16" fill="#e0a45a" stroke="#7a4a18" stroke-width="3"/><circle cx="260" cy="124" r="16" fill="#facc15" stroke="#7a4a18" stroke-width="3"/><path d="M318 114h50l8 14-8 14h-50z" fill="#fb8b8b"/><text x="342" y="134" text-anchor="middle" font-family="monospace" font-size="16" font-weight="700" fill="#14181d">0412</text></g><g font-size="16" fill="#e6edf3" text-anchor="middle"><text x="54" y="174">conta</text><text x="152" y="174">medida</text><text x="248" y="174">dinheiro</text><text x="346" y="174">código</text></g><g font-size="17" font-weight="700" text-anchor="middle"><text x="54" y="220" fill="#6aaeff" font-family="monospace">int</text><text x="152" y="220" fill="#34d399" font-family="monospace">float</text><text x="248" y="214" fill="#facc15" font-size="16">centavos</text><text x="248" y="234" fill="#facc15" font-size="15">ou Decimal</text><text x="346" y="220" fill="#fb8b8b" font-size="16">texto " "</text></g><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M200 54V76H54V96"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M200 54V76H346V96"/></circle></svg>
```

1. **O que é?** Quantidade contada, medida, dinheiro ou código?
2. **De quê?** Qual é a unidade, e ela está no nome da variável?
3. **Cabe no mundo?** Quanto deveria dar, mais ou menos, antes de rodar?

## Com um assistente de IA
Um assistente pode ajudar com esse trabalho, e o risco é o mesmo da planilha: ele escolhe uma leitura e segue. Então peça que ele mostre a leitura **antes** da soma. Um pedido que funciona melhor do que "some estes pesos":

"Estes comprovantes são do Brasil, em quilos. O ponto separa milhares. Escreva um programa em Python que guarde cada carga como inteiro. Antes do total, mostre uma linha por carga com o valor que você leu. Se algum valor puder ser lido de duas formas, pare e me pergunte."

Para conferir, compare cada linha com o comprovante e o total com a sua estimativa. Há uma coisa que vale não entregar à máquina agora: a previsão do tipo. Diga em voz alta `int` ou `float` antes de rodar. É um treino de poucos segundos, e é ele que deixa você perceber quando a resposta pronta está errada.

## Exercícios
::: exercicio Quatro valores, quatro tipos
Que tipo você usaria para: a quantidade de cadeiras de uma sala; a temperatura do forno; o número do apartamento 07; a altura de uma porta?
:::
::: solucao
Cadeiras: `int`, porque se contam. Temperatura e altura: `float`, porque se medem. Apartamento: texto, `"07"`, porque é um nome e o zero faz parte dele. Se o prédio inteiro usa números sem zero e alguém quer saber qual é o andar mais alto, a resposta pode mudar. Lembre do bilhete 126: a pergunta também conta.
:::

::: exercicio Prever sem rodar
Escreva o valor e o tipo de cada conta: `4 + 4.0`, `9 / 3`, `9 - 3`, `1_000 * 2`, `3 * 0.5`.
:::
::: solucao
`8.0` (`float`), `3.0` (`float`), `6` (`int`), `2000` (`int`), `1.5` (`float`).

```python rodar
print(4 + 4.0)
print(9 / 3)
print(9 - 3)
print(1_000 * 2)
print(3 * 0.5)
```
:::

::: exercicio A mureta que cresceu
Um programa de obra tem `altura = 1,10` e depois `print(altura * 2)`. A tela mostra `(1, 10, 1, 10)`. Explique a uma pessoa que não programa o que houve, em duas frases, e conserte.
:::
::: solucao
"O Python usa ponto para os decimais, e a vírgula serve para separar coisas. Ele guardou dois números, o 1 e o 10, e repetiu os dois." O conserto é `altura = 1.10`, e a tela passa a mostrar 2.2. Se você explicou sem usar a palavra "tupla", melhor ainda: a pessoa não precisava dela.
:::

::: exercicio Estimar antes
Cinco sacos pesam `2.300`, `1.900`, `850`, `1.050` e `2.000` gramas em comprovantes brasileiros. Diga primeiro quanto deve dar, mais ou menos. Depois diga o que o Python mostraria se alguém copiasse os números como estão. Qual é a pista de que algo deu errado?
:::
::: solucao
Estimativa: 2.000 + 2.000 + 1.000 + 1.000 + 2.000, uns 8.000 gramas. A soma certa é 8.100. Copiando como está:

```python rodar
print(2.300 + 1.900 + 850 + 1.050 + 2.000)
print(2300 + 1900 + 850 + 1050 + 2000)
```

A pista é dupla. O total está perto de um único saco, o de 850, e apareceu um ponto em uma soma que devia ser de inteiros.
:::

::: exercicio Achar onde o tipo mudou
Um programa conta caixas: `caixas = 48`, `caixas = caixas / 2`, `caixas = caixas + 6`, `print(caixas)`. A tela mostra `30.0`, e a pessoa do estoque pergunta o que é meia caixa. Em que linha o tipo mudou? Dê dois consertos e diga quando cada um serve.
:::
::: solucao
Mudou na segunda linha, por causa do `/`. Primeiro conserto: `caixas // 2`, que fica com a parte inteira. Serve quando meia caixa não existe e a sobra pode ser vista em outra conta. Segundo: `int(caixas)` na hora de mostrar. Serve quando você já sabe que a divisão é exata. Com 49 caixas, os dois mostram 30 e escondem uma caixa. A aula [aula:contas] mostra como não perder essa sobra.
:::

::: exercicio Escrever o aviso
Você publicou, no mural de um clube, que a piscina recebeu 12.5 pessoas por dia. O certo era 125 pessoas: você dividiu por 10 sem querer. A folha ficou dois dias lá. Escreva o aviso em até quatro frases.
:::
::: solucao
Uma versão: "A folha de terça estava errada. A piscina recebeu 125 pessoas por dia, e não 12,5. Eu dividi por 10 sem querer. O horário dos salva-vidas não muda, porque foi feito com o número certo."

**Correção, de 0 a 5.** Diz que havia um erro, sem rodeio (1). Dá o número certo e o antigo, lado a lado (1). Diz a causa em palavras comuns (1). Diz quem é afetado, ou que ninguém foi (1). Não culpa o programa nem outra pessoa (1). Pedir desculpas pode; três linhas de desculpas escondem o número.
:::

::: exercicio Até onde a mala alcança
O teorema fala de inteiros até $2^{53}$. Prove que, entre $2^{53}$ e $2^{54}$, só os inteiros pares têm um `float` igual a eles.
:::
::: solucao
Seja $n$ um inteiro entre $2^{53}$ e $2^{54}$, sem contar as pontas.

Se $n$ é par, escreva $n = 2k$. Então $k$ é menor que $2^{53}$, e podemos usar $m = k$ e $e = 1$. O `float` existe.

Se $n$ é ímpar, repita a segunda parte da demonstração. Com $e$ de 1 para cima, $m \times 2^{e}$ seria par. Com $e$ de 0 para baixo, $m$ teria de ser pelo menos $n$, que é maior que $2^{53}$. Nenhum dos dois pode.

Por isso o degrau nessa faixa mede 2, como o programa mostrou. As pontas são pares e também cabem.
:::

# lembrar
## O que está firme e o que não está
**Firme.** As regras de tipo do Python estão na documentação, e você pode conferir cada uma na sua máquina. O limite de $2^{53}$ está provado acima. As planilhas suspeitas de genes foram abertas e conferidas pelos autores dos dois estudos antes de entrar na conta.

**Menos firme.** Não encontramos, nesta busca, um estudo que meça com que frequência quem começa troca ponto por vírgula em Python. O catálogo da USP vem de uma turma pequena, em outra linguagem. A cena da cooperativa é inventada: ela mostra um mecanismo, e não uma estatística.

**Opinião com bons argumentos.** Contar é `int` e medir é `float`: uma regra prática, com exceções. Guardar identificação como texto é um costume bem apoiado, e há sistemas que usam inteiros sem problema porque nunca passam por `float`.

## Um degrau acima
O que cresce em você nesta aula é **técnica** e **rumo**. Técnica, porque você passa a dizer o tipo antes de rodar. Rumo, porque passa a perguntar quem vai ler o número e o que vai fazer com ele.

Quem está um degrau acima leria a cena do portão de outro jeito. Não perguntaria só por que Nilza errou. Perguntaria por que uma folha sai da impressora para o portão sem que ninguém que conhece caminhão olhe para ela. E quem dirige a cooperativa notaria outra coisa: foi a pressa dele com o pagamento que tirou esses cinco minutos do caminho.

## Na próxima semana
- **Segunda, 10 minutos.** Abra um programa seu e ponha a unidade no nome de três variáveis.
- **Quarta, 5 minutos.** Antes de rodar uma conta, escreva o tipo e o valor aproximado. Compare.
- **Sexta, 10 minutos.** Mostre um total seu a alguém que conhece o assunto e não programa. Pergunte: "Esse número faz sentido para você?".

Antes de fechar a página, responda de cabeça: por que `1.250` é mais perigoso do que um erro na tela?
