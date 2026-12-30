# ideia
## Mostrar é um efeito: o programa continua igual depois do print
Você já sabe o que aparece quando o Python encontra um `print`. Falta dizer o que acontece com o programa. A resposta é: nada. O `print` manda uma cópia do texto para fora, e tudo o que o programa sabia antes ele continua sabendo depois. Quem muda é a tela.

Em computação, uma ação que altera algo fora da conta em andamento se chama **efeito**. Mostrar na tela é um efeito. Gravar um arquivo ou enviar uma mensagem também. Já `2 + 3` produz um **valor**, o 5, e esse valor pode entrar em outra conta. Guarde a diferença entre efeito e valor. Ela volta em quase todos os assuntos deste curso.

::: definicao print
`print` é uma função pronta do Python, isto é, uma ordem com nome que já vem instalada. Ela recebe zero ou mais itens, transforma cada um em texto, põe um separador entre eles, põe um final e entrega o resultado a um destino. Se você não disser nada, o separador é um espaço, o final é uma quebra de linha e o destino é a saída padrão do programa [@pyprint].
:::

`print()` sem nada dentro mostra uma linha vazia, e agora dá para dizer por quê: sem itens, sobra o final. A definição também explica por que `print("2 + 3 =", 2 + 3)` mostra `2 + 3 = 5`, com um espaço antes do 5 que ninguém digitou. É o separador.

A **saída padrão** é o canal por onde um programa fala, por costume, com quem o chamou. Muitas vezes esse canal termina em uma tela. Ele também pode terminar em um arquivo ou em outro programa. O `print` não sabe onde o canal termina, e isso vai explicar mais adiante um comportamento que confunde até gente experiente.

## O primeiro "hello, world" precisou ser cortado em três
A tradição de começar mostrando uma saudação tem documento e data. Em janeiro de 1973, os Laboratórios Bell publicaram um relatório sobre a linguagem B, com um tutorial de Brian Kernighan [@johnson1973]. Nele, o primeiro programa que mostra texto escreve `hi!`. Logo depois vem um que escreve `hello, world!`, e ele guarda a frase em três pedaços: `hell`, `o, w` e `orld` [@kernighan1973, seções 6 e 7].

O motivo é concreto. Naquela linguagem, uma constante de caractere tinha de um a quatro caracteres [@kernighan1973, seção 6]. A frase não cabia, então foi repartida em três nomes. O exemplo nem estava ali para dar boas-vindas: a seção ensinava variáveis externas, um recurso para partilhar valores entre partes do programa.

No tutorial de Kernighan sobre a linguagem C, de 1974, a frase já aparece inteira, entre aspas duplas, e ocupa o primeiro programa do texto [@kernighan1974]. É essa a posição que ficou famosa. Repare no que mudou em dois documentos: em um, a saudação ilustra um recurso avançado; no outro, ela abre a porta.

Os dois textos também mostram que a quebra de linha é uma escolha de quem desenha a linguagem. O tutorial de C avisa que nenhuma quebra de linha sai se você não pedir [@kernighan1974]. O Python escolheu o contrário: põe a quebra no fim, e quem não a quer é que precisa avisar [@pyprint].

## O próprio print do Python mudou, e textos antigos ainda circulam
Até o Python 2, `print` não era função. Era um comando com regras só dele, e se escrevia sem parênteses: `print "Oi"`. A proposta que o transformou em função é de 2006 e valeu a partir do Python 3.0. Um dos argumentos era que uma função pode ser trocada por outra com muito menos esforço, sem inventar regras novas para cada opção [@pep3105].

Para você, a consequência é prática. Se um livro ou uma página mostrar `print` sem parênteses, o texto foi escrito para o Python 2. No Python atual, aquela linha é um erro de escrita.

## Mostrar, guardar e devolver são três coisas
Quem começa costuma juntar em uma só ideia três ações que a máquina separa. Você ainda não estudou as duas últimas. A tabela serve de mapa para quando chegar lá.

| Ação | Quem percebe | O valor pode ser usado depois? | Onde o curso trata |
|---|---|---|---|
| mostrar (`print`) | a pessoa diante da tela | não: o que saiu, saiu | nesta aula |
| guardar (variável) | o programa | sim, pelo nome | na aula sobre variáveis |
| devolver (função) | a parte do programa que pediu | sim, no lugar do pedido | na aula sobre funções |

Uma linha estranha mostra a separação. Leia de dentro para fora: o `print` de dentro mostra `Oi`; o de fora mostra o que o de dentro devolveu.

```python rodar
print(print("Oi"))
```

`None` é a palavra do Python para "nenhum valor". O `print` de dentro fez o seu trabalho na tela e não devolveu nada que se pudesse usar.

# imagine
## O letreiro acerta na plateia e esconde o caminho
A analogia do ônibus acerta no principal: existe quem escreve a ordem e existe quem só vê o resultado. Ela engana em três pontos.

- Um letreiro troca o texto e o anterior some. O terminal, que é a janela de texto onde o programa roda, acumula: cada linha nova entra abaixo das antigas.
- O letreiro está sempre ligado ao painel. A saída de um programa pode ser desviada para um arquivo, e aí não há tela nenhuma.
- Entre o painel e o letreiro parece não haver nada. Entre o `print` e a tela há uma tradução para números, uma fila e outro programa, que desenha as letras.

Uma explicação simplificada do computador, feita de propósito para ensinar, tem nome na pesquisa: **máquina nocional**. Um grupo internacional que revisou o tema a descreve como um recurso de ensino que põe em foco um aspecto escondido dos programas. Ele também notou que só cerca de metade dos artigos revisados dizia o que entendia pelo termo [@fincher2020, seção 3.4]. O letreiro é uma máquina nocional. Ela é boa enquanto você lembra o que ela deixa de fora.

# preveja
## As aspas são um tropeço medido, inclusive no Brasil
Se você errou a pergunta sobre as aspas, está em companhia numerosa. Na tese de doutorado de Yorah Bosse, na Universidade de São Paulo, foram examinados programas de estudantes de disciplinas introdutórias. Esquecer as aspas na função que mostra texto aparece no catálogo de erros recorrentes tanto em C quanto em Python. Em Python foram cinco casos registrados, todos corrigidos, com média de 1,8 envio até o conserto [@bosse2020, p. 80]. O número de casos é pequeno. Ele prova que o erro existe e se repete, não que ele seja o mais comum.

Tobias Kohn, em tese na ETH de Zurique, manteve por quatro anos um diário dos erros de turmas de ensino médio que aprendiam Python. Ele relata que separar um nome de um texto entre aspas foi surpreendentemente difícil no começo. Uma pessoa chegou a pôr entre aspas o nome de uma função que estava criando [@kohn2017, p. 69]. O autor avisa que buscou variedade de erros, e não frequência [@kohn2017, p. 67].

A linguagem Hedy, criada para ensinar programação aos poucos, levou essa dificuldade a sério. No primeiro nível, escreve-se `print` e o texto, sem aspas nem parênteses. As aspas entram só no terceiro nível da versão de 2020, quando já existem variáveis e é preciso distinguir nome de texto. Os parênteses ficam para o nível 11 [@hermans2020, seção 3.2].

O adiamento ajudou, mas não dissolveu o problema. Em um estudo com 39 crianças holandesas, com média de 12,8 anos, não se viu frustração com a rigidez da linguagem nos primeiros níveis. Ela apareceu no nível das aspas. Algumas crianças queriam voltar ao nível anterior e não se convenceram de que as aspas valiam o esforço [@gilsing2021]. O estudo não tem grupo de comparação, então ele descreve a reação daquelas turmas e não mede se a linguagem ensina melhor que outra.

## Por que as aspas parecem inúteis até o dia em que fazem falta
As crianças do estudo tinham um bom argumento. Quando só existe texto, as aspas não distinguem nada. Elas passam a trabalhar quando a mesma palavra pode ser duas coisas.

Compare `print("Destino")` com `print(Destino)`. Na primeira linha, `Destino` é o próprio texto. Na segunda, é um nome, e o Python vai procurar o que foi guardado com ele. Como ainda não guardamos nada, a segunda linha falha:

```python rodar falha
print("Destino")
print(Destino)
```

Observe também o que **não** falhou: `Destino` apareceu na tela antes da mensagem. Esse erro é diferente do erro de escrita da primeira passada. Aqui a frase está bem escrita, o programa começou e só parou ao procurar um nome que não existe.

## Quatro previsões erradas e a regra que cada uma ignora
| Previsão comum | O que acontece | Regra ignorada |
|---|---|---|
| `print("2 + 3")` mostra 5 | mostra `2 + 3` | dentro das aspas nada é calculado |
| `print("2" + "3")` mostra 5 | mostra `23` | com textos, `+` junta |
| `2 + 3` sozinho em um arquivo mostra 5 | não mostra nada | um arquivo só mostra o que você manda mostrar |
| a tela mostra as aspas | mostra só o conteúdo | as aspas marcam os limites do texto |

A terceira linha tem registro de pesquisa. Nos diários de estudo analisados por Bosse, alguns estudantes achavam que quem usa o programa veria os resultados sem que fosse preciso mandar mostrar [@bosse2020, p. 58]. Kohn dá uma pista da origem. Muitas pessoas experimentam o Python em um **console interativo**, uma janela que responde a cada linha digitada. Ali, `2*3` e `print` de `2*3` produzem a mesma tela. No arquivo, só o segundo mostra algo [@kohn2017, p. 11 e 12]. O ambiente que ajuda no primeiro dia esconde uma regra que faz falta no segundo.
# rodar
## Entre a aspa e a tela há seis paradas
O passo a passo acima mostra a linha acontecendo de uma vez. Por dentro, o texto muda de forma várias vezes.

```svg alt="Seis caixas numeradas ligadas por setas em ziguezague: arquivo com a frase Linha 408, Python que separa as peças, caracteres L i n h a, bytes 4c 69 6e, fila que espera, e terminal que desenha as letras" legenda="Siga os números. Até a parada 3 o texto é feito de caracteres. Da parada 4 em diante, só de números. As letras voltam a existir na parada 6, desenhadas por outro programa."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><g fill="#17202c" stroke-width="2.5"><rect x="14" y="16" width="162" height="80" rx="10" stroke="#6aaeff"/><rect x="224" y="16" width="162" height="80" rx="10" stroke="#6aaeff"/><rect x="224" y="124" width="162" height="80" rx="10" stroke="#facc15"/><rect x="14" y="124" width="162" height="80" rx="10" stroke="#f472b6"/><rect x="14" y="232" width="162" height="80" rx="10" stroke="#f472b6"/><rect x="224" y="232" width="162" height="80" rx="10" stroke="#34d399"/></g><g fill="#e6edf3" font-size="17" font-weight="700"><text x="28" y="46">1. Arquivo</text><text x="238" y="46">2. Python lê</text><text x="238" y="154">3. Caracteres</text><text x="28" y="154">4. Bytes</text><text x="28" y="262">5. Fila</text><text x="238" y="262">6. Terminal</text></g><g fill="#a9b7c6" font-size="15"><text x="28" y="76" font-family="monospace">"Linha 408"</text><text x="238" y="76">separa as peças</text><text x="238" y="184" font-family="monospace">L i n h a</text><text x="28" y="184" font-family="monospace">4c 69 6e 68 …</text><text x="28" y="292">espera a hora de ir</text><text x="238" y="292">desenha as letras</text></g><g stroke="#a9b7c6" stroke-width="2.5" fill="none"><path d="M178 56H216M305 98V116M222 164H184M95 206V224M178 272H216"/></g><g fill="#a9b7c6"><path d="M214 50l10 6-10 6zM299 114l6 10 6-10zM186 158l-10 6 10 6zM89 222l6 10 6-10zM214 266l10 6-10 6z"/></g><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M95 56H305V164H95V272H305"/></circle></svg>
```

Você já conhece a parada 1. A parada 2 fica para a parte das linhas. Aqui vamos da 3 à 6.

## Cada caractere tem um número combinado no mundo todo
O computador guarda números, e não letras. Para guardar texto, alguém precisa combinar qual número vale por qual letra. Em 1969, um documento da rede que deu origem à internet propôs usar o código ASCII, de 7 bits, para a troca de texto entre máquinas diferentes [@rfc20]. **Bit** é a menor unidade, um 0 ou um 1. Com 7 bits há 128 combinações. É o bastante para o alfabeto inglês, os algarismos e a pontuação, e não sobra lugar para o `á`.

O padrão **Unicode** resolve isso com uma lista muito maior. Cada caractere recebe um número chamado **ponto de código**. O padrão reserva espaço de 0 a 1.114.111, e descreve caracteres, não desenhos: o `A` é um só, em qualquer fonte de letra [@unicode2, seção 2.2.3]. Costuma-se escrever o número com `U+` na frente e na base 16, em que os algarismos vão de 0 a 9 e depois de a até f. O `á` é `U+00E1`, que na base 10 é 225.

::: definicao Cadeia de caracteres
Texto, no Python, é uma sequência de pontos de código, em ordem. O nome técnico é **cadeia de caracteres**, em inglês *string*. As aspas não fazem parte da sequência: elas são a marca, no programa, de onde ela começa e termina.
:::

## UTF-8 transforma cada número em um a quatro bytes
Os canais do computador transportam **bytes**, grupos de 8 bits. Um byte vai de 0 a 255, e 225 caberia em um só. Mas `U+1F68C`, o ônibus 🚌, é o número 128.652, e não cabe. É preciso uma regra que transforme números de qualquer tamanho em bytes. Essa regra é uma **codificação**. A que o Python supõe ao ler o arquivo do seu programa se chama **UTF-8** [@pylex].

| Ponto de código | Bytes | Formato, em bits | Bits livres |
|---|---|---|---|
| 0 a 127 | 1 | `0xxxxxxx` | 7 |
| 128 a 2.047 | 2 | `110xxxxx 10xxxxxx` | 11 |
| 2.048 a 65.535 | 3 | `1110xxxx 10xxxxxx 10xxxxxx` | 16 |
| 65.536 a 1.114.111 | 4 | `11110xxx 10xxxxxx 10xxxxxx 10xxxxxx` | 21 |

Os `x` recebem o número em base 2 [@rfc3629, seção 3]. Os limites da primeira coluna saem da última: com 7 bits livres se chega a 127, com 11 a 2.047, com 16 a 65.535. Com 21 bits daria para passar de 1.114.111, mas o padrão para ali. A faixa de `D800` a `DFFF` também fica de fora, porque foi reservada para outra codificação [@unicode3, definições D76 e D92].

::: exemplo O á, passo a passo
O número 225 em base 2 é `11100001`, com 8 algarismos. Não cabe nos 7 bits do primeiro formato, então vai para o segundo, que tem 11. Completamos com zeros à esquerda: `00011100001`. Cortamos em 5 e 6: `00011` e `100001`. Encaixamos nos formatos: `110` + `00011` e `10` + `100001`. Os dois bytes são `11000011` e `10100001`, que na base 16 são `c3` e `a1`.
:::

```svg alt="O número 225 escrito em onze bits, 00011 100001. Os cinco primeiros descem para um byte que começa com 110 e os seis últimos para um byte que começa com 10. Os bytes resultantes são c3 e a1" legenda="As cifras coloridas são o número da letra. As cinzas são a embalagem: 110 avisa que são dois bytes, e 10 avisa que este é uma continuação."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="200" y="36" text-anchor="middle" fill="#e6edf3" font-size="19" font-weight="700">á = 225 = 00011100001</text><g font-family="monospace" font-size="21" font-weight="700"><text x="62" y="92" fill="#facc15">00011</text><text x="262" y="92" fill="#34d399">100001</text></g><g fill="none" stroke-width="2.5"><path d="M93 102V130" stroke="#facc15"/><path d="M300 102V130" stroke="#34d399"/></g><rect x="22" y="138" width="166" height="50" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><rect x="212" y="138" width="166" height="50" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><g font-family="monospace" font-size="21" font-weight="700"><text x="44" y="170" fill="#a9b7c6">110</text><text x="86" y="170" fill="#facc15">00011</text><text x="240" y="170" fill="#a9b7c6">10</text><text x="268" y="170" fill="#34d399">100001</text></g><g fill="#e6edf3" font-size="17" text-anchor="middle"><text x="105" y="222">primeiro byte: c3</text><text x="295" y="222">segundo byte: a1</text></g></svg>
```

O programa abaixo confere a tabela com um caractere de cada tamanho. Ele usa recursos que você ainda não viu. Leia como quem lê uma legenda: cada linha da saída traz o caractere, o ponto de código, quantos bytes ele ocupa e quais são.

```python rodar
for letra in "Aá€🚌":
    b = letra.encode("utf-8")
    print(letra, f"U+{ord(letra):04X}", len(b), b.hex(" "))
```

Uma consequência aparece cedo na vida de quem escreve em português. `Sábado` tem 6 caracteres e ocupa 7 bytes. Quando um sistema limita um campo a 20 bytes, "20 letras" pode não caber. A aula sobre acentos e codificação volta a isso com arquivos.

## O print entrega o texto em pedaços
O destino do `print` pode ser qualquer coisa que saiba receber texto [@pyprint]. Isso permite pôr um observador no lugar da tela. O programa seguinte cria um "caderno" que anota cada pedaço recebido. O que importa está na última linha da saída.

```python rodar
class Caderno:
    def __init__(self):
        self.pedacos = []

    def write(self, texto):
        self.pedacos.append(texto)


caderno = Caderno()
print("Linha", 408, file=caderno)
print(file=caderno)
print(caderno.pedacos)
```

O primeiro `print` entregou quatro pedaços: o texto, o separador, o número já convertido em texto e o final. O segundo entregou só o final. `\n` é o modo de escrever, no código, o caractere de quebra de linha. A divisão em pedaços é o que esta versão do Python faz. A documentação garante o resultado, e não quantas entregas ele exige.

## Uma fila evita uma viagem por palavra
Um programa comum não escreve na tela com as próprias mãos. Ele pede ao **sistema operacional**, o programa que administra a máquina, por meio de uma **chamada de sistema**. Em sistemas da família Unix, como Linux e macOS, a chamada se chama `write`: ela recebe um destino, um lugar da memória e uma quantidade de bytes, e tenta escrevê-los [@posixwrite].

Cada pedido tem um custo fixo, qualquer que seja o tamanho do texto. Por isso o Python junta os bytes em uma área da memória e faz um pedido só quando vale a pena. Essa área é o **buffer**; aqui vamos chamá-la também de fila.

Quando vale a pena? Depende de quem está do outro lado. Se a saída está ligada a um terminal, a fila é despachada a cada linha. Se está ligada a um arquivo ou a outro programa, ela só é despachada quando enche ou quando o programa termina [@pysys]. Faz sentido: diante de uma pessoa, a demora incomoda; diante de um arquivo, ninguém está esperando.

::: experimento A ordem que muda sem ninguém mexer nas linhas
O programa `ordem.py` usa dois caminhos. As linhas 1 e 3 usam `print`, que passa pela fila. A linha 2 usa `os.write`, que faz o pedido direto ao sistema. Quem o executa aqui é outro programa, então a saída não está ligada a um terminal.

```shell rodar
cat > ordem.py <<'FIM'
import os
print("1. pela fila")
os.write(1, "2. direto\n".encode())
print("3. pela fila")
FIM
echo "Como está:"
python3 ordem.py
echo "Sem fila:"
python3 -u ordem.py
```

Na primeira execução, a linha 2 passa na frente: as outras duas ainda estavam na fila quando ela saiu. Com `-u`, que desliga a fila, a ordem do código e a da tela voltam a coincidir. Se você rodar `python3 ordem.py` direto no terminal, também verá a ordem certa, porque ali a fila é despachada a cada linha.
:::

```svg alt="À esquerda, três linhas de código numeradas. As linhas 1 e 3 entram em uma caixa chamada fila. A linha 2 segue por um caminho direto até a saída. À direita, a saída mostra a ordem 2, 1, 3" legenda="O caminho de cima é direto e chega primeiro. O de baixo passa pela fila, que só parte quando o programa termina. A ordem do código continua a mesma; a de chegada muda."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><g fill="#a9b7c6" font-size="15"><text x="16" y="28">código</text><text x="190" y="118">fila</text><text x="326" y="28">saída</text></g><g fill="#17202c" stroke-width="2.5"><rect x="14" y="40" width="84" height="42" rx="8" stroke="#6aaeff"/><rect x="14" y="98" width="84" height="42" rx="8" stroke="#facc15"/><rect x="14" y="156" width="84" height="42" rx="8" stroke="#6aaeff"/><rect x="156" y="128" width="100" height="70" rx="10" stroke="#f472b6" stroke-dasharray="7 5"/><rect x="318" y="40" width="68" height="158" rx="10" stroke="#34d399"/></g><g font-size="17" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="56" y="67">1 print</text><text x="56" y="125">2 direto</text><text x="56" y="183">3 print</text><text x="206" y="170">1 e 3</text><text x="352" y="76">2</text><text x="352" y="126">1</text><text x="352" y="176">3</text></g><g fill="none" stroke-width="2.5"><path d="M98 119H130V68H310" stroke="#facc15"/><path d="M98 61H116V148H150M98 177H150" stroke="#6aaeff"/><path d="M256 163H310" stroke="#f472b6"/></g><path d="M308 62l10 6-10 6z" fill="#facc15"/><path d="M148 142l10 6-10 6zM148 171l10 6-10 6z" fill="#6aaeff"/><path d="M308 157l10 6-10 6z" fill="#f472b6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M98 119H130V68H310"/></circle></svg>
```

### Quantos pedidos a fila economiza
Dá para prever o ganho com uma conta. Suponha $n$ recados de $m$ bytes cada um e uma fila com espaço para $B$ bytes, com $B \ge m$. Cabem $\lfloor B/m \rfloor$ recados inteiros por viagem, em que $\lfloor\ \rfloor$ quer dizer "arredonde para baixo". O número de pedidos é

$$ P = \left\lceil \frac{n}{\lfloor B/m \rfloor} \right\rceil $$

em que $\lceil\ \rceil$ quer dizer "arredonde para cima", porque a última viagem pode ir meio vazia. Se cada pedido custa $c$ e cada byte custa $d$, o custo total é $c \cdot P + d \cdot n \cdot m$. A fila só mexe na primeira parcela. Por isso ela ajuda muito com textos curtos e pouco com um texto enorme.

O programa abaixo troca a tela por um contador de pedidos e compara a contagem com a fórmula, para mil recados de 10 bytes. É o tamanho de `Linha 408` com a quebra de linha. As colunas são: espaço da fila, pedidos contados, pedidos previstos.

```python rodar
import io, math


class Contador(io.RawIOBase):
    pedidos = 0

    def writable(self):
        return True

    def write(self, dados):
        self.pedidos += 1
        return len(dados)


def contar(espaco, recados, tamanho):
    saida = Contador()
    fila = io.BufferedWriter(saida, espaco)
    for _ in range(recados):
        fila.write(b"x" * tamanho)
    fila.flush()
    return saida.pedidos


for espaco in (10, 64, 256, 1024, 8192):
    print(espaco, contar(espaco, 1000, 10), math.ceil(1000 / (espaco // 10)))
```

De mil pedidos para dois. O preço é o atraso: enquanto a fila não parte, ninguém vê nada. Se você precisa que o texto saia já, `print("Oi", flush=True)` despacha a fila na hora [@pyprint]. O modelo conta pedidos, e não segundos. O valor de $c$ depende da máquina e não foi medido aqui.

## O terminal é outro programa, e é ele que desenha
Quando os bytes chegam ao terminal, o trabalho do seu programa acabou. O terminal decodifica os bytes, encontra os caracteres e procura, na fonte de letra instalada, o desenho de cada um. Se a fonte não tiver aquele desenho, aparece um quadradinho ou nada, embora o texto esteja correto.

Alguns caracteres não têm desenho. São ordens. O ASCII já reservava lugares para avançar a linha, voltar ao começo e até tocar uma campainha [@rfc20]. A norma ECMA-48 define dezenas de outras, como mudar cor e mover o cursor [@ecma48]. Quando um programa mostra texto colorido no terminal, a ordem de mudar a cor viaja assim, misturada ao texto.
# linhas
## O Python corta a linha em peças antes de agir
O Python lê o programa inteiro antes de executar a primeira linha. Nessa leitura, uma parte chamada **analisador léxico** decodifica o arquivo e corta o texto em peças, e outra parte confere se as peças formam frases válidas [@pylex]. Dá para ver o corte com uma ferramenta que vem com o Python. Leia só a saída:

```python rodar
import io, tokenize

linha = 'print("Boa viagem!")\n'
for peca in tokenize.generate_tokens(io.StringIO(linha).readline):
    print(tokenize.tok_name[peca.type], repr(peca.string))
```

São quatro peças que você reconhece: um nome, um parêntese, um texto e outro parêntese. As duas últimas são marcas de fim de linha e de fim do programa. Repare que `"Boa viagem!"`, com o espaço no meio, é **uma** peça só. É esse o trabalho das aspas: dizer ao analisador que ali dentro o espaço, a pontuação e até a palavra `print` não têm significado especial.

Isso também explica por que faltar uma aspa derruba o programa todo. O analisador abre um texto, procura a aspa que fecha e chega ao fim da linha sem encontrar. Sem aquela peça não há frase, e sem todas as frases não há execução. Kohn observa que nem a máquina consegue saber com certeza onde a aspa deveria estar. Por outro lado, quem começa aprende depressa a consertar, com a ajuda das cores do editor [@kohn2017, p. 85].

## A quebra de linha é um caractere que ninguém vê
`print` não "desce uma linha". Ele envia um caractere, o de número 10, e quem desce é o terminal. O programa abaixo mostra os bytes que saem de um `print`, na base 16.

```shell rodar
python3 -c 'print("Linha 408")' | od -An -tx1 | xargs
```

Os nove primeiros são as letras, o espaço e os algarismos. O último, `0a`, é o 10 na base 16: a quebra de linha.

A história desse caractere ainda aparece nos padrões. Nas máquinas que imprimiam em papel, avançar o papel e voltar o carro ao começo da linha eram dois movimentos. O ASCII tem um código para cada um [@rfc20], e a ECMA-48 define o avanço como ir para a posição **correspondente** da linha seguinte, isto é, descer sem voltar [@ecma48, seção 8.3.74]. Então por que o segundo `print` começa na margem esquerda? Porque, em sistemas Unix, a parte do sistema que cuida do terminal pode ser configurada para trocar a quebra por dois códigos: voltar e descer [@posixterm]. Você pede uma coisa, e uma camada do caminho completa o gesto.

## Os bytes de um texto só podem ser cortados de um jeito
O UTF-8 mistura caracteres de um, dois, três e quatro bytes sem pôr separador nenhum. Como quem lê sabe onde acaba um e começa o outro? A resposta é uma pequena prova, e ela só usa a tabela dos formatos.

::: teorema Leitura única
Uma sequência de bytes que veio de um texto em UTF-8 corresponde a um único texto.
:::

::: demonstracao
Olhe para o começo de cada byte da tabela. O primeiro byte de um caractere começa com `0`, `110`, `1110` ou `11110`. Todo byte que não é o primeiro começa com `10`. Nenhum primeiro byte começa com `10`. Logo, sem saber mais nada, dá para marcar todos os começos: são os bytes que não começam com `10`.

Os começos cortam a sequência em grupos, e esse corte depende só dos bytes. Não há escolha. Dentro de cada grupo, o começo do primeiro byte diz qual linha da tabela foi usada. Retirando os prefixos fixos, sobram os bits do número, na ordem. Um conjunto de bits na base 2 vale um só número, e cada número é um só ponto de código. Portanto cada grupo dá um caractere, e a sequência dá um texto. $\blacksquare$
:::

### Por que uma letra acentuada nunca é confundida com uma aspa
A propriedade é conhecida e faz parte das que motivaram o desenho: é possível achar o limite dos caracteres a partir de qualquer ponto da sequência [@rfc3629, seção 1]. A demonstração acima foi escrita para esta aula.

Ela tem uma consequência para as aspas. A aspa dupla é o caractere 34, menor que 128, e ocupa um byte que começa com `0`. Dentro de um `á`, de um `ç` ou de um ônibus, todos os bytes começam com `1`. Então um programa que procura a aspa byte a byte nunca se engana com um pedaço de letra acentuada. Ken Thompson criou o UTF-8 em setembro de 1992, a partir de critérios de Rob Pike, para entrar em um sistema já existente sem quebrar o que funcionava [@rfc3629, seção 1].

# quebre
## O mesmo engano com aspas produz mensagens diferentes
Cada linha da tabela é um arquivo de uma linha só, executado no Python 3.13. A mensagem está em inglês, como aparece. A última coluna traduz a causa.

| Você escreveu | O Python respondeu | O que houve |
|---|---|---|
| `print("Oi)` | `unterminated string literal` | a aspa abriu e não fechou |
| `print('Oi")` | `unterminated string literal` | abriu com um tipo e tentou fechar com outro |
| `print(Oi)` | `name 'Oi' is not defined` | sem aspas, virou nome |
| `print(Boa viagem!)` | `invalid syntax. Perhaps you forgot a comma?` | sem aspas, duas palavras seguidas não formam frase |
| `print(“Oi”)` | `invalid character '“' (U+201C)` | aspas curvas, comuns em editor de texto e celular |
| `print "Oi"` | `Missing parentheses in call to 'print'` | escrita do Python 2 |
| `Print("Oi")` | `name 'Print' is not defined` | maiúscula muda o nome |

A quarta linha merece cuidado. A mensagem sugere uma vírgula, e o conserto certo são as aspas. O Python aponta o lugar em que a leitura falhou e arrisca um palpite. O lugar costuma ajudar; o palpite pode errar.

A mensagem também traz uma dificuldade de leitura. No estudo com Hedy, as crianças leram mensagens de erro em voz alta, e muitas pularam os sinais de pontuação citados nelas, como uma vírgula entre aspas. A frase perdia o sentido [@gilsing2021]. Vale o conselho: ao ler uma mensagem de erro, diga o nome dos sinais. "Aspa", "parêntese", "vírgula".

## O erro mais frequente não é o mais grave
A fonte científica da primeira passada analisou um ano de programas em Java de mais de 250 mil estudantes. A categoria que junta parênteses, chaves, colchetes e aspas sem par foi a mais comum entre as 18 procuradas: 793.232 casos, de 119.407 pessoas. O tempo mediano até o conserto foi de 17 segundos. **Mediano** quer dizer que metade levou menos que isso. Já trocar `=` por `==`, que também é erro de escrita, levou 111 segundos [@altadmri2015, tabela 1].

Os autores concluem que essa categoria é frequente e relativamente pouco preocupante, e que os erros de significado, em que o programa roda e faz outra coisa, pesam mais [@altadmri2015].

::: limite O que esses números não dizem
Os dados são de Java, e a categoria não separa aspas de parênteses. O tempo vai do aparecimento do erro ao conserto, sem saber se a pessoa estava pensando ou tomando café, e é cortado em mil segundos. Quem desistiu do curso sai da conta. O estudo descreve muita gente de longe, e as teses de Bosse e Kohn descrevem pouca gente de perto. As duas distâncias mostram aspas e pares trocados no começo do aprendizado, e nenhuma delas mede quanto isso pesa na decisão de continuar.
:::

## Bytes certos com a tabela errada viram "SÃ¡bado"
Se quem escreve usa uma codificação e quem lê usa outra, nenhum byte se perde e o texto sai estragado. O programa grava em UTF-8 e lê como Latin-1, uma tabela antiga em que cada byte é um caractere:

```python rodar
print("Sábado".encode("utf-8").decode("latin-1"))
```

Agora você sabe ler o estrago. O `á` virou dois bytes, `c3` e `a1`, e cada um foi lido como uma letra. Dois caracteres estranhos no lugar de um acento são o sinal típico de UTF-8 lido por engano.

O outro defeito é a saída não ter como representar a letra. Aqui obrigamos o Python a usar ASCII na saída:

```shell rodar falha
PYTHONIOENCODING=ascii python3 -c 'print("Sábado")'
```

A mensagem diz que o caractere na posição 1 (contando do zero) não cabe na tabela, que vai até 127. Ela o chama de `\xe1`: é o nosso 225, escrito na base 16. A linha do programa está perfeita. O defeito está no ambiente. Esse tipo de problema diminuiu: desde a versão 3.15 o Python usa UTF-8 por padrão em todos os sistemas, uma mudança que afeta sobretudo o Windows [@pep686].

## O erro saiu no painel, na frente de todo mundo
Tainá está na segunda semana em um cinema de bairro. O cinema, as pessoas e os números desta cena são fictícios. Ela escreveu o programa que põe os horários no painel da entrada. No computador dela, a frase saiu perfeita. Às 18h40, o painel mostrava isto:

```python rodar
print("Sessão das 19h".encode("utf-8").decode("latin-1"))
```

Gil, da bilheteria, tirou uma foto e mandou no grupo das catorze pessoas da casa, com uma carinha rindo. Tainá sentiu o rosto esquentar e escreveu: "no meu computador funciona".

A frase é verdadeira. A foto também. Você já sabe o motivo: os bytes saíram certos, e o painel usou outra tabela para ler. Ninguém mentiu, e mesmo assim a conversa começou torta. "No meu funciona" responde a uma acusação que ninguém fez. O que faltava era uma informação: **em qual das telas** deu errado.

Olhe o que cada um queria naquela hora. Gil tem uma fila na frente dele e achou a palavra engraçada. Ele nem sabia quem tinha escrito o programa. Otávio cuida dos equipamentos, conhece o painel e tem dez minutos antes de ligar o projetor. Tainá quer consertar, e quer que ninguém pense que contrataram a pessoa errada.

Ela tinha três saídas:

| Saída | O que ganha | O que custa |
|---|---|---|
| Tirar os acentos do texto | o painel fica legível em um minuto | "Sessao" passa a ser o jeito da casa, o filme "Avó" vira "Avo", e a causa continua lá |
| Consertar sozinha, calada | ninguém a vê perguntar | ela não conhece o painel, e pode gastar a noite nisso |
| Avisar no grupo e perguntar a Otávio | a resposta vem de quem sabe | ela pergunta diante de quem acabou de rir, e o painel espera |

Tainá escolheu a terceira. No grupo, escreveu uma linha: "Fui eu que fiz. Vou acertar com o Otávio, e a sessão das 19h está confirmada". Repare na segunda metade. Quem está na fila não precisa saber de bytes. Precisa saber se tem filme.

Para Otávio, mandou outra: "O texto está certo no meu computador e errado no painel. Lá aparece `SessÃ£o` no lugar de `Sessão`. Que tabela de letras o painel usa?"

Ele respondeu depressa: "Latin-1, é antigo. Troca o encoding na saída". Ela não entendeu, e disse: "Não entendi a segunda parte. O que eu mudo, e em que lugar?". Isso custou quarenta segundos a Otávio. Fingir que entendeu custaria a noite de Tainá, e talvez outra mensagem às 22h.

A escolha teve preço. O painel ficou errado até as 19h10, e quem chegou para a primeira sessão viu. Tirar os acentos teria sido mais rápido. Em um aviso de segurança, como "saída de emergência", legível e feio agora vale mais do que bonito daqui a meia hora.

### Quanta gente reparou, de verdade
Naquela noite, Tainá achou que as catorze pessoas falavam dela. Thomas Gilovich, Victoria Medvec e Kenneth Savitsky estudaram essa sensação. Pediram a pessoas que vestissem uma camiseta com uma estampa que podia dar vergonha e entrassem em uma sala. Elas acharam que mais gente lembraria da estampa do que de fato lembrou. O mesmo aconteceu com o que cada um disse em uma discussão em grupo [@gilovich2000]. Parece que há um holofote em cima da gente, e ele é mais fraco do que se sente.

Há um resultado que puxa para o outro lado. Quando a pessoa **não percebe** algo em si, ela erra ao contrário e acha que ninguém notou. Ceylan Ozdem-Mertens e colegas viram isso com cheiros. Quem foi avisado antes de que podia haver algo que não percebia errou menos [@ozdem2022]. É um trabalho ainda sem revisão por pares.

Lemos o resumo dos dois. Nenhum trata de trabalho nem de programação, e a ligação é nossa. Juntos, eles sugerem dois cuidados. Se você já viu o seu erro, ele provavelmente ocupa mais espaço na sua cabeça do que na dos outros. E, se o erro está em uma tela que você não vê, peça uma foto. A foto de Gil, com carinha e tudo, foi o que mostrou o defeito.

Se a risada se repetir e virar apelido, a conversa é outra. Diga a Gil, só a ele, que prefere receber a foto direto. Se continuar, fale com quem coordena a equipe.

::: exercicio Peça ajuda a quem tem dez minutos
O seu programa mostra `Pão de queijo` na sua tela e `PÃ£o de queijo` no visor de uma lanchonete. Rosa cuida do visor e está saindo para o almoço. Escreva a ela em até quatro frases.
:::
::: solucao
Uma versão: "Rosa, no visor aparece `PÃ£o de queijo` no lugar de `Pão de queijo`. Na minha tela, o mesmo programa mostra certo, então acho que o visor lê com outra tabela de letras. Você sabe qual é a dele? Pode responder depois do almoço: até lá, ponho um cartaz com o preço."

**Correção, de 0 a 5.** Mostra o que apareceu e o que devia aparecer (2). Diz onde está certo e onde está errado (1). Faz uma pergunta que se responde em uma linha (1). Diz se há pressa, e o que você faz enquanto espera (1). "Não funciona, me ajuda?" ganha zero, mesmo sendo educado: Rosa teria de fazer todas as perguntas por você.
:::

**Um degrau acima.** Quem é principal nota que o programa nunca tinha sido visto no painel antes de valer, e pede uma linha de teste com todos os acentos, na tela de verdade. Quem dirige olha para a foto. Se o primeiro erro de quem chega vira piada, o segundo será escondido, e um painel errado que ninguém conta custa mais do que uma risada.

## O texto que o print escreveu e ninguém viu
Se a fila só parte no fim, o que acontece quando não há fim? O programa abaixo é encerrado à força, sem direito a despedida:

```shell rodar
cat > corta.py <<'FIM'
import os
print("Cheguei até aqui")
os._exit(0)
FIM
echo "Sem flush:"
python3 corta.py
echo "Com flush:"
sed 's/aqui")/aqui", flush=True)/' corta.py > corta2.py
python3 corta2.py
```

No primeiro caso o texto ficou na fila e sumiu com ela. Isso tem consequência séria para quem investiga defeitos. É comum espalhar `print` no programa para descobrir até onde ele chegou. Quando a saída vai para um arquivo e o programa morre de repente, a falta da frase **não prova** que a linha deixou de ser executada. Na dúvida, use `flush=True`.

## Duas palavras iguais na tela podem ser textos diferentes
O `é` pode ser um caractere só ou a letra `e` seguida de um acento que se combina com ela. O Unicode aceita as duas formas e as declara equivalentes [@unicode2, seção 2.2.8]. O Python, ao comparar, olha os pontos de código:

```python rodar
junto = "Café"
separado = "Cafe\u0301"
print(junto, separado)
print(junto == separado)
print(len(junto), len(separado))
```

A tela mostra o mesmo desenho, e o programa diz que são textos diferentes, com 4 e 5 caracteres. A tela não é prova do que está guardado.

O mesmo vão entre desenho e conteúdo já serviu de ataque. Nicholas Boucher e Ross Anderson mostraram, em 2021, que caracteres invisíveis, criados para misturar escritas da esquerda para a direita com escritas da direita para a esquerda, podem reordenar na tela o código de um programa. Quem revisa lê uma coisa, e a máquina executa outra. Eles deram exemplos que funcionavam em doze linguagens, Python entre elas [@boucher2021].

## "Olá, mundo" também já foi acusado de atrapalhar
Em 2001, Ralph Westfall publicou um artigo de opinião cujo título já é a tese: "Hello, world" considerado prejudicial [@westfall2001]. Em 2003, Mahesh Dodani criticou, na formação de profissionais, os exercícios curtos e sem contexto. Ele admite que são bons para o primeiro contato e defende exercícios ligados a um caso realista para construir habilidade de trabalho [@dodani2003]. Os dois textos são opinião de especialista. Nenhum mede turmas.

::: debate Começar pelo print é uma boa escolha?
**A favor.** A primeira ordem deve trazer pouca escrita nova e um resultado visível. Hermans parte da ideia de um curso em espiral, proposta por Shneiderman em 1977: começar por entrada e saída e acrescentar pouco de cada vez. O primeiro nível da Hedy é justamente `print` [@hermans2020, seções 2.4 e 3.2].

**Contra.** Quando tudo o que se vê é o que foi mostrado, fica difícil perceber o que foi calculado. Kohn relata que estudantes tinham dificuldade para separar mostrar de devolver, e por isso criou no seu ambiente uma janela só para a saída do `print` [@kohn2017, p. 11 e 12].

**O que os dados permitem dizer.** Que a primeira linha é um bom teste do ambiente e que a confusão existe. Não encontramos, nesta pesquisa, um experimento que compare turmas que começaram pelo `print` com turmas que começaram de outro modo e siga as duas por meses. Quem afirma que uma ordem é melhor está além da evidência reunida aqui.
:::
# agora
## Exercícios, do primeiro dia à prova de fôlego
Tente responder antes de abrir a solução. Os três primeiros usam só a primeira passada. Os seguintes usam o texto longo.

::: exercicio Contar linhas
Quantas linhas a tela ocupa, do primeiro ao último texto?

```python
print("Feira de sábado")
print()
print()
print("Até logo")
```

::: solucao
Quatro. A primeira e a última têm texto, e cada `print()` vazio contribui com uma linha vazia.

```python rodar
print("Feira de sábado")
print()
print()
print("Até logo")
```
:::
:::

::: exercicio Achar a aspa que fecha
A linha `print('Copo d'água')` dá erro de texto sem fim, e a setinha aponta para a **última** aspa, não para a primeira. Por quê? Conserte.

::: solucao
A segunda aspa simples, a do `d'`, fechou o texto. O Python leu a peça `'Copo d'`, depois a palavra `água`, e então encontrou uma aspa nova, que abre um segundo texto e nunca fecha. É dessa aspa que ele reclama. O conserto é usar aspas duplas por fora:

```python rodar
print("Copo d'água")
```
:::
:::

::: exercicio Prever o separador
O que muda na tela entre `print("Rua", "Sete")` e `print("Rua" + "Sete")`?

::: solucao
O primeiro recebe dois itens, e o `print` põe um espaço entre eles. O segundo recebe um item, já grudado pelo `+`.

```python rodar
print("Rua", "Sete")
print("Rua" + "Sete")
```
:::
:::

::: exercicio Contar bytes
Quantos caracteres e quantos bytes em UTF-8 tem `Pão de açúcar`? Faça a conta antes de rodar.

::: solucao
São 13 caracteres, com os dois espaços. Dez deles são menores que 128 e ocupam 1 byte. `ã`, `ç` e `ú` ficam na segunda faixa e ocupam 2. O total é $10 + 3 \times 2 = 16$.

```python rodar
texto = "Pão de açúcar"
print(len(texto), len(texto.encode("utf-8")))
```
:::
:::

::: exercicio Decodificar à mão
Que letra está nos bytes `c3 a9`?

::: solucao
Na base 2, `c3` é `11000011` e `a9` é `10101001`. O primeiro começa com `110`, então são dois bytes. Retiramos os prefixos: sobram `00011` e `101001`. Juntos, `00011101001`, que é $128 + 64 + 32 + 8 + 1 = 233$, ou `U+00E9`: a letra `é`.

```python rodar
print(bytes([0xC3, 0xA9]).decode("utf-8"), ord("é"))
```
:::
:::

::: exercicio Dimensionar a fila
Um programa escreve 5.000 recados de 40 bytes em um arquivo, com uma fila de 4.096 bytes. Quantos pedidos ao sistema o modelo prevê? E se cada recado exigir `flush=True`?

::: solucao
Cabem $\lfloor 4096/40 \rfloor = 102$ recados por viagem. São $\lceil 5000/102 \rceil = 50$ pedidos, porque 49 viagens levam 4.998 recados e faltam 2. Com `flush=True` em todos, cada recado parte sozinho: 5.000 pedidos, cem vezes mais. É o preço de garantir que nada se perca na fila.
:::
:::

::: exercicio Perder um byte no caminho
Um byte de um texto em UTF-8 se perde na transmissão. Prove que, no máximo, um caractere fica danificado. Depois mostre que uma codificação em que todo caractere ocupa dois bytes, sem marcas, não tem essa garantia.

::: solucao
Há três casos. Seja $c$ o caractere a que o byte pertencia.

1. $c$ tinha um byte só. Ele some, e os vizinhos ficam intactos, porque os bytes deles continuam juntos e em ordem.
2. O byte perdido era o primeiro de $c$. Sobram bytes que começam com `10`. O caractere anterior já tem a quantidade que o seu primeiro byte anunciou, então quem lê sabe que os restantes não pertencem a ele e os marca como inválidos. O seguinte tem o próprio primeiro byte e é lido normalmente.
3. O byte perdido era uma continuação de $c$. Quem lê espera mais um byte com `10` e encontra um começo, ou o fim do texto. Marca $c$ como inválido e recomeça ali.

Em todos os casos só $c$ é afetado. Na codificação de dois bytes sem marcas, os pares são formados por contagem. Se some o primeiro byte, todos os pares seguintes ficam deslocados, e o texto inteiro muda. O programa mostra as duas situações com `Sábado`. O losango é o sinal de "caractere inválido". Na segunda linha contamos quantas letras sobreviveram no lugar certo.

```python rodar
palavra = "Sábado"
oito = palavra.encode("utf-8")
print((oito[:1] + oito[2:]).decode("utf-8", "replace"))
dezesseis = palavra.encode("utf-16-be")
lida = dezesseis[1:].decode("utf-16-be", "replace")
print(sum(a == b for a, b in zip(palavra, lida)), "letras certas de", len(palavra))
```
:::
:::

## Um roteiro de pesquisa que cabe em um semestre
A pergunta: prever a saída antes de rodar melhora o acerto com aspas uma semana depois?

1. **Participantes.** Pessoas que nunca programaram, com consentimento por escrito e a liberdade de sair a qualquer momento.
2. **Grupos.** Sorteio em dois. Os dois recebem os mesmos oito trechos com `print`. Um grupo escreve a previsão antes de rodar. O outro roda e depois explica por escrito o que viu, para que o tempo de estudo seja parecido.
3. **Medida.** Sete dias depois, doze trechos novos: dizer a saída ou dizer que há erro. Quem corrige não sabe o grupo de cada folha.
4. **Análise.** Diferença entre as médias, com o intervalo de confiança, isto é, a faixa de valores compatível com os dados. O critério é escrito antes da coleta.

Quantas pessoas? Para enxergar uma diferença de meio desvio padrão, com 5% de risco de alarme falso e 80% de chance de perceber o efeito se ele existir, a conta usual dá

$$ n = \frac{2\,(1{,}96 + 0{,}84)^2}{0{,}5^2} \approx 63 \text{ por grupo} $$

O desvio padrão mede o quanto as notas se espalham em torno da média. Com 20 pessoas por grupo, uma diferença desse tamanho passaria muitas vezes despercebida. A principal ameaça é o contato entre os grupos durante a semana. A segunda é a prova ficar fácil demais e todo mundo acertar.

# lembrar
## Ler antes de escrever é uma boa aposta com prova incompleta
Este curso pede que você preveja antes de rodar e leia antes de escrever. A ideia tem apoio na pesquisa, e convém saber de que tamanho ele é.

O método PRIMM organiza a aula em prever, rodar, investigar, modificar e criar. Foi avaliado em 13 escolas com 493 estudantes de 11 a 14 anos e um grupo de comparação, por 8 a 12 semanas. As turmas que usaram o método foram melhor no teste final [@sentance2019]. A estrutura das aulas daqui é parente dessa.

Benjamin Xie e colegas propuseram ensinar quatro habilidades em sequência: ler o que o código faz, escrever a forma correta, reconhecer modelos prontos e usar modelos para resolver problemas. O teste teve nove pessoas, cinco em um grupo e quatro no outro. O grupo da sequência completou mais exercícios, mas a diferença na prova final não foi estatisticamente significativa, e os autores dizem que a amostra não permite conclusões quantitativas. Um detalhe toca esta aula: na unidade sobre `print`, os dois grupos foram bem. A distância só abriu depois [@xie2019].

Max Fowler e colegas repetiram, com mais de 600 estudantes, um estudo que tinha 38 e que sustentava uma escada de habilidades. A escada original não ficou entre os melhores modelos, embora outras parecidas ficassem. O mais importante é o alerta que fazem ao próprio trabalho e aos anteriores: provas aplicadas em um só momento mostram que as habilidades andam juntas, e não em que ordem ensiná-las [@fowler2022].

::: debate O que cada estudo sustenta
Sentance, Waite e Kallia comparam grupos e veem ganho, mas de um pacote inteiro. Não dá para saber quanto vem de prever, de conversar ou de modificar. Xie testa a ordem, com poucas pessoas. Fowler tem muita gente e nenhuma comparação entre ordens. Juntos, eles tornam razoável ler antes de escrever. Nenhum prova que essa seja a melhor ordem para você. Esta síntese é da aula, e não dos autores.
:::

## Quando uma máquina escreve o código, a leitura pesa mais
Um estudo de 2025 pediu a 32 estudantes que tinham concluído uma disciplina introdutória de Python que lessem funções geradas por um modelo de linguagem e dissessem a saída. O acerto por tarefa foi de 32,5%. Com a descrição do problema em inglês, no lugar do código, foi de 59,4% [@zi2025]. Todos vinham de uma só universidade, e os autores reconhecem que acertar a saída pode não ser o mesmo que entender.

No Brasil, Valéria Cavalcanti e Wilkerson Andrade propuseram em 2026 um modelo para diagnosticar a compreensão de código em três dimensões. O argumento é que notas e respostas certas, sozinhas, escondem a dificuldade de cada pessoa. Os resultados ainda são preliminares [@cavalcanti2026].

Para quem está na primeira linha, a leitura desta aula é a seguinte: prever o que `print("2 + 3")` mostra é um treino pequeno da habilidade que falta quando o código já vem pronto.

## Aprender com palavras de outra língua tem custo, e a medida dele varia
`print` é uma palavra inglesa que hoje não imprime nada em papel. Isso atrapalha quem fala português? Três estudos respondem a perguntas diferentes.

- Philip Guo reuniu 840 respostas de pessoas em 86 países, com 74 línguas maternas. Quem não tinha o inglês como língua materna relatou barreiras para ler material, conversar sobre programação, ler e escrever código [@guo2018].
- Vilma Lappi e colegas repetiram um experimento sobre quais palavras parecem intuitivas em uma linguagem. Entre pessoas com bom inglês, a língua materna fez pouca diferença [@lappi2023].
- No estudo dos 32 estudantes, quem não falava inglês na infância entendeu pior as descrições dos problemas. Para a leitura do código, não foi possível concluir o mesmo [@zi2025].

Os três podem estar certos ao mesmo tempo. O peso parece estar menos em meia dúzia de palavras como `print` e mais em tudo o que as cerca: explicações, mensagens de erro, conversas. Essa conciliação é uma hipótese da aula. Se for verdadeira, traduzir mensagens e material ajudaria mais do que traduzir a linguagem.

## Três perguntas que continuam abertas
::: aberto Em que ordem ensinar
Fowler e colegas dizem que falta o experimento que compare ordens de ensino [@fowler2022, seção 6.2]. **Método:** sortear turmas ou pessoas para sequências diferentes e acompanhar ao longo do curso. **Dado:** o desempenho em cada habilidade, medido várias vezes. **Ameaça:** só quatro habilidades já dão 24 ordens, e testar todas exige muita gente. **O que mudaria a conclusão:** se escrever primeiro empatasse com ler primeiro meses depois, a estrutura desta página perderia parte da justificativa.
:::

::: aberto Quando apresentar as aspas
Gilsing e Hermans viram a frustração surgir no nível em que as aspas passam a ser obrigatórias e sugerem um nível intermediário, em que seriam permitidas sem ser exigidas [@gilsing2021]. **Método:** duas versões da linguagem, com e sem o degrau. **Dado:** erros por programa e retenção semanas depois. **Ameaça:** a novidade da ferramenta e o entusiasmo de quem ensina. **O que mudaria a conclusão:** um degrau que reduzisse a frustração e aumentasse os erros mais tarde seria um mau negócio.
:::

::: aberto Como medir se a pessoa entendeu
Acertar a saída de um `print` pode vir de entendimento ou de um palpite bom. Zi e colegas tratam isso como ameaça ao próprio estudo [@zi2025], e a proposta de Cavalcanti e Andrade nasce desse problema [@cavalcanti2026]. **Método:** combinar previsão, explicação com as próprias palavras e conserto de erro, com as mesmas pessoas. **Dado:** quantas acertam a saída e erram a explicação. **Ameaça:** explicar por escrito mede também a facilidade com a escrita.
:::

## O que levar desta página para as próximas aulas
Você escreveu uma linha e atravessou, sem ver, um corte em peças, uma tabela mundial de caracteres, uma codificação de 1992, uma fila e um segundo programa que desenha letras. Nada disso é necessário para usar `print` amanhã. Fica disponível para o dia em que o acento sair errado, a ordem das linhas parecer impossível ou a frase não aparecer. Nesse dia, pergunte em qual das seis paradas o texto se perdeu.
