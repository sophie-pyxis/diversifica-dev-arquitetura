# ideia
## Três promessas, e a palavra "serverless" não garante as três juntas
O nome diz o que falta e não diz o que existe. Há servidores, e muitos. O que muda é quem decide sobre eles e como a conta chega. O relatório de Berkeley de 2019 usa dois critérios: para ser chamado de serverless, um serviço precisa crescer e encolher sozinho, sem que alguém reserve capacidade, e precisa cobrar pelo uso [@jonas2019, p. 4]. Vale separar os critérios em três, porque os produtos de hoje cumprem uns e não outros.

::: definicao Três promessas de um serviço serverless
Seja $x(t)$ o trabalho que chega no instante $t$ e $C$ a conta do mês.

- **Capacidade sem reserva.** A equipe não informa quantas máquinas quer. A plataforma decide a partir de $x(t)$.
- **Conta pelo uso.** $C$ cresce com o trabalho feito, e não com o tempo em que algo ficou ligado.
- **Escala a zero.** Se $x(t) = 0$ durante o mês inteiro, a parte de execução de $C$ é zero.
:::

A divisão em três é da aula. Ela serve para ler um anúncio com calma. Uma função comum do observatório cumpre as três. A mesma função com ambientes mantidos ligados de propósito perde a terceira: há conta no silêncio. Um serviço de contêineres com número mínimo de instâncias também. Um banco vendido como serverless que cobra um mínimo por hora cumpre a primeira e falha na terceira. Quando alguém disser "é serverless", a pergunta útil é: **qual das três você está comprando?**

A terceira promessa é a que mais gente devolve. Em um registro público da IBM com 1,9 bilhão de chamadas, pelo menos metade dos programas estava configurada para manter pelo menos uma instância sempre ligada [@akbari2026, p. 3, 10]. Quem escolheu a plataforma que desliga escolheu também não desligar.

## Quatro autores, quatro coisas que saem das suas mãos
**Gojko Adzic e Robert Chatley**, em 2017, puseram o foco no processo que fica escutando a rede. Em um sistema comum, um programa seu recebe os pedidos e os distribui. Em serverless, esse programa deixa de ser seu, e daí viria o nome [@adzic2017, p. 1-2]. A consequência que eles destacam é econômica: o tempo parado deixa de custar.

**Eric Jonas e colegas**, em Berkeley, compararam a mudança à passagem da linguagem de máquina para as linguagens de alto nível. Em uma, quem programa escolhe registradores. Na outra, não precisa saber que eles existem [@jonas2019, p. 5]. A computação serverless seria a soma de funções com serviços prontos, como armazenamento, fila e banco.

**Joseph Hellerstein e colegas**, também em Berkeley e quase no mesmo mês, olharam para a mesma tecnologia e viram um passo à frente e dois atrás. O passo à frente é a escala automática. Os dois atrás são a dificuldade de trabalhar perto dos dados e a de fazer programas conversarem entre si [@hellerstein2019, p. 2].

**Simon Eismann e colegas** foram contar. Reuniram 89 aplicações descritas em projetos abertos, na indústria e na ciência. Entre as que declaravam o motivo, 47% queriam reduzir custo, 34% queriam deixar de operar máquinas e 34% queriam a escala pronta. Em 84% o uso vinha em rajadas [@eismann2021, p. 3].

| Quem | O que sai das suas mãos | O que preocupa |
|---|---|---|
| Adzic e Chatley | o processo que escuta a rede | conta por recurso reservado |
| Jonas e colegas | a escolha e o cuidado da máquina | trabalho de administrar |
| Hellerstein e colegas | a máquina, e junto o controle sobre o dado | limites para inventar sistemas novos |
| Eismann e colegas | depende do caso | falta de evidência sobre quem usa e por quê |

Os dois grupos de Berkeley não discordam sobre os fatos. Discordam sobre o que fazer com eles. Um lista os limites de 2019 como problemas de pesquisa que serão resolvidos. O outro os lê como consequência do desenho, com um aviso incômodo: a plataforma também serve para prender quem usa aos serviços do fornecedor [@hellerstein2019, p. 3-4]. Sete anos depois, dá para conferir quem acertou em quê. A última parte da aula faz essa conta.

## O que sai da lista, o que muda de forma e o que aparece de novo
O relatório de Berkeley enumera oito cuidados de quem mantém um sistema na nuvem: redundância, cópias em lugares diferentes, distribuição dos pedidos, escala, acompanhamento, registros, atualizações e migração para máquinas novas [@jonas2019, p. 4]. A promessa é que todos passem ao fornecedor. A tabela confere a promessa no observatório. A leitura das colunas é da aula.

| Cuidado | O que acontece com ele |
|---|---|
| Trocar máquina quebrada, distribuir pedidos | sai da lista |
| Atualizar o sistema operacional | sai da lista |
| Atualizar a linguagem | muda: o fornecedor marca a data, e a equipe corre |
| Escalar | muda: a pergunta deixa de ser "quantas máquinas?" e vira "qual é o teto?" |
| Acompanhar e registrar | muda: há mais peças para juntar em uma história só |
| Cópias em outra região | continua sendo decisão da equipe |
| Partida a frio, teto de tempo, teto de gasto | aparecem de novo |

A linha da linguagem surpreende quem achou que não haveria mais atualização. A AWS publica a data em que cada versão deixa de receber suporte e, algumas semanas depois, a data em que a função não pode mais ser alterada. Para o Python 3.11, por exemplo, as datas previstas em 29/12/2026 eram 30 de junho e 31 de agosto de 2027. Mudar para uma versão nova é tarefa de quem escreveu a função [@lambdaruntimes]. Uma função esquecida por três anos funciona até o dia em que alguém precisa consertá-la com pressa.

Sandro queria não acordar para religar máquina. Isso ele ganhou. O que ele não perdeu foi a responsabilidade pelo resultado: foto repetida, foto perdida, conta alta e dado pessoal em registro continuam sendo do observatório.

## Uma ideia mais velha do que o nome
A novidade é menor do que parece, e saber disso ajuda a prever o futuro dela. Nos anos 1990, a hospedagem compartilhada já rodava um programa a cada pedido, sem que a pessoa cuidasse da máquina. O próprio relatório de Berkeley reconhece esse parentesco, e também o do Google App Engine, uma plataforma que escalava sozinha e teve pouca procura no começo [@jonas2019, p. 7]. O que o Lambda trouxe, segundo os autores, foi acompanhar a demanda de perto, descer até zero e cobrar pelo tempo de execução em fatias pequenas.

A última mudança tem um efeito que costuma passar despercebido. Quando o cliente paga por hora reservada, máquina ociosa é receita para o fornecedor. Quando paga pelo tempo de execução, máquina ociosa é **prejuízo do fornecedor**. Ele passa a ter interesse direto em ligar rápido e desligar cedo. Boa parte do que esta aula descreve por dentro, da partida a frio ao teto de tempo, é consequência desse interesse.

As fontes não concordam nem sobre o aniversário. O artigo de Adzic e Chatley situa o anúncio no fim de 2014 [@adzic2017, p. 1]. O da equipe do próprio Lambda fala em lançamento em 2015 [@brooker2023, p. 315]. Anúncio e abertura ao público são datas diferentes, e textos sobre tecnologia trocam uma pela outra o tempo todo.

## O que fica nas aulas vizinhas
| Pergunta | Aula |
|---|---|
| Máquina, contêiner ou função, em geral? | [aula:computar] |
| Quais produtos a AWS tem para cada caso? | [aula:awscomp] |
| Quanto trabalho cabe ao mesmo tempo? | [aula:little] |
| Por que a chamada mais lenta decide? | [aula:cauda] |
| Quantas conexões o banco aguenta? | [aula:pool] |
| O que fazer com a foto que sempre falha? | [aula:dlq] |
| Como gravar uma vez só? | [aula:idem] |
| Avisar, levar o dado ou pedir? | [aula:eventos] |
| Quanto custa ficar preso a um fornecedor? | [aula:lockin] |
| Como sair? | [aula:saida] |
| Dividir ou não em serviços? | [aula:micro] |

Esta aula fica com o que é próprio do estilo: a escala a zero, os tetos e a dependência.

# imagine
## A sala por hora acerta na conta e esconde o vizinho
A sala de ensaio acerta em três pontos: há tempo de montagem, há limite por reserva, e a banda que ensaia o dia todo faz outra conta. Ela também acerta em um quarto ponto, menos visível. Se três bandas chegam ao mesmo tempo, são três salas, com três montagens. A pressa de uma não aproveita o equipamento montado da outra.

A imagem esconde três coisas.

**O vizinho.** Na sala por hora, você vê quem sai quando chega. Na plataforma, programas de clientes que não se conhecem dividem a mesma máquina ao mesmo tempo. A parede entre eles é um problema de engenharia, e parte do tempo de montagem é o preço dela.

**O armário.** Em uma sala de verdade, a banda esquece um cabo e o encontra na semana seguinte. No ambiente de uma função, o que ficou guardado **pode** estar lá na próxima vez. Pode também ter sumido, porque a sala era outra. Quem conta com o armário descobre isso no pior dia.

**O porteiro.** Se a casa fecha por falta de energia, nenhuma banda ensaia, e não há o que consertar do lado de fora. Ter a própria sala não evita a falta de luz. Muda quem decide o que ligar primeiro quando ela volta.

# preveja
## A média de fotos por hora não responde à pergunta
Quem errou a previsão da folha costuma ter contado fotos. O que decide é a **pausa** antes de cada uma. Seis fotos em 90 minutos dão uma média de quatro por hora, e essa média é compatível com uma partida a frio (todas juntas, em fila) ou com seis (uma a cada 18 minutos). O número de chegadas é igual. A resposta muda seis vezes.

Três previsões vêm logo depois, e as três têm defeito.

**"Partida a frio é rara, menos de 1%."** A documentação da AWS diz isso, com o cuidado de escrever "tipicamente" [@lambdaciclo]. A frase é verdadeira e pode ser inútil para o observatório. O programa mostra como. Os números são inventados.

```python rodar
funcoes = [("busca", 1, 2_000_000, 200)]
funcoes += [("relatório raro", 99, 20, 17)]

pedidos = frias = soma_taxas = quantas = 0
for nome, copias, por_mes, frias_mes in funcoes:
    taxa = frias_mes / por_mes
    print(f"{nome}: {taxa:.2%} dos pedidos dela")
    pedidos += copias * por_mes
    frias += copias * frias_mes
    soma_taxas += copias * taxa
    quantas += copias

print(f"média por pedido: {frias / pedidos:.2%}")
print(f"média por função: {soma_taxas / quantas:.0%}")
```

Há uma busca muito usada e 99 relatórios que quase ninguém pede. De cada mil pedidos, menos de um espera. De cada cem **funções**, 84 fazem esperar quase sempre. As duas frases descrevem o mesmo sistema. A primeira fala do pedido típico. A segunda fala da função típica.

O exemplo exagera pouco. Em um mês de registros da Huawei analisados por um grupo de Berlim, a partida a frio atingia cerca de 0,02% dos pedidos e mais de 80% das funções, em média [@akbari2026, p. 6]. No Azure, em 2019, 81% das aplicações eram chamadas no máximo uma vez por minuto, em média, e respondiam juntas por 0,4% das chamadas [@shahrad2020, p. 4].

```svg alt="Duas barras horizontais na mesma escala, de zero a cem por cento. A de pedidos é quase invisível, com 0,02%. A de funções passa de 80%" legenda="A mesma plataforma, o mesmo mês. A barra de cima responde quantos pedidos esperam. A de baixo, quantos por cento das chamadas de uma função qualquer esperam, em média. O observatório está na barra de baixo."
<svg viewBox="0 0 400 214" font-family="system-ui"><rect width="400" height="214" fill="#0f1419"/><text x="20" y="32" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">pedidos que esperam</text><rect x="20" y="44" width="360" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="20" y="44" width="3" height="30" fill="#6aaeff"/><text x="36" y="65" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">0,02%</text><text x="20" y="112" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">funções: taxa média de espera</text><rect x="20" y="124" width="360" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><rect x="20" y="124" width="295" height="30" rx="5" fill="#facc15"/><text x="168" y="145" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">mais de 80%</text><text x="20" y="178" font-size="15" fill="#a9b7c6" text-anchor="start">0%</text><text x="380" y="178" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><text x="200" y="202" font-size="15" fill="#a9b7c6" text-anchor="middle">mesma plataforma, mesmo mês</text></svg>
```

A pergunta a fazer a quem mostra uma taxa: **média de quê?** O observatório é uma função pouco chamada. A taxa que interessa a Iracema é a dela.

**"Então a linguagem resolve."** Trocar de linguagem ajuda menos do que se conta, e varia com a plataforma. No registro da Alibaba, de 2021, funções em Java tinham partida mediana perto de 15 segundos. No da Huawei, mais novo, ficavam abaixo de 1 segundo, porque a plataforma mantinha ambientes de Java meio prontos [@akbari2026, p. 7]. O atraso que parecia da linguagem era, em parte, da casa.

**"Em produção isso some."** Some para quem tem volume. Volume é o que falta nas madrugadas do observatório, e nas partes menos usadas de qualquer sistema grande: o estorno raro, o relatório anual, a consulta em outra língua. A espera cai justamente sobre quem usa o que é pouco usado.

# rodar
## Quanto a pausa custa em espera
A história da foto de Iracema cabe em duas letras. A plataforma guarda o ambiente ligado por um tempo $g$ depois do último uso. As fotos chegam, em média, a cada $\tau$ minutos.

::: teorema Chance de partida a frio com chegadas ao acaso
Suponha chegadas em um processo de Poisson com intervalo médio $\tau$, execução muito mais curta que $\tau$ e tempo de guarda fixo $g$. A chance de uma chegada encontrar tudo desligado é
$$ p = e^{-g/\tau} $$
:::

::: demonstracao
Em um processo de Poisson, o intervalo $X$ entre duas chegadas tem distribuição exponencial: $\Pr[X > t] = e^{-t/\tau}$. Como a execução é curta, a pausa entre o fim de uma e o começo da próxima é praticamente $X$. O ambiente foi desligado exatamente quando $X > g$. Logo, $p = \Pr[X > g] = e^{-g/\tau}$.
:::

O programa compara a fórmula com um sorteio, para os 15 minutos inventados da folha.

```python rodar
import math
import random


def simular(intervalo, guarda, sorteio, pedidos=20_000):
    frias = 0
    for _ in range(pedidos):
        frias += sorteio.expovariate(1 / intervalo) > guarda
    return frias / pedidos


guarda = 15
sorteio = random.Random(3)
print("intervalo   fórmula   sorteio")
for intervalo in [1, 5, 15, 60, 240]:
    conta = math.exp(-guarda / intervalo)
    medida = simular(intervalo, guarda, sorteio)
    print(f"{intervalo:5} min {conta:9.1%} {medida:9.1%}")
```

Com uma foto a cada 5 minutos, 5% esperam. Com uma a cada 15, mais de um terço. Com uma por hora, quase quatro em cinco. A curva é íngreme no meio: perto de $\tau = g$, uma pequena queda no movimento muda muito a experiência. Um domingo de chuva não reduz só o número de fotos. Aumenta a fração delas que espera.

::: limite Quase ninguém chega ao acaso
O modelo supõe chegadas sem memória. No Azure, só uma pequena parte das aplicações se parecia com isso. Cerca de 20% tinham ritmo quase de relógio, e 40% tinham rajadas mais irregulares que o acaso [@shahrad2020, p. 5-6]. Rajada e ritmo fogem da fórmula em direções opostas. Use-a para entender a forma da curva, e meça a sua taxa.
:::

## O relógio que sempre chega um segundo tarde
O caso do ritmo merece uma conta, porque é o mais comum em empresa: a rotina que roda de tempos em tempos. Suponha uma verificação a cada $P$ minutos, sempre igual. Se $P$ é menor que $g$, nunca há partida a frio depois da primeira. Se é maior, **todas** são frias. Não há meio-termo.

A Huawei guarda o ambiente por um minuto [@joosen2024, p. 3]. Kunal Dhanda, em um manuscrito de dezembro de 2026, examinou um dia inteiro de uma região dessa plataforma. Encontrou 71 funções com ritmo quase constante, de 1, 3, 10 e 30 minutos. Elas respondiam por 45,5% das partidas a frio registradas [@dhanda2026, p. 3 do manuscrito]. Uma função chamada a cada três minutos esperava praticamente todas as vezes.

Há uma lição de projeto aí. Rotina marcada não tem ninguém esperando na tela, então a partida a frio dela costuma ser só custo. Aumentar a frequência para "manter quente" troca uma espera que ninguém sente por uma conta que alguém paga. Antes de aquecer uma função, pergunte quem está do outro lado.

## Quanto tempo vale a pena guardar
Até aqui, $g$ foi um dado. Troque de lugar e pense como a plataforma. Guardar um ambiente parado custa memória. Desligar cedo demais custa uma partida. Quanto guardar, sem saber quando vem a próxima foto?

O problema tem nome antigo, o do aluguel de esquis. Quem esquia pode alugar por dia ou comprar, e não sabe quantos dias de neve ainda terá. Rohan Kodialam usa exatamente a escolha entre servidor próprio e nuvem sob demanda como exemplo prático [@kodialam2019, p. 1]. Meça o custo de tal modo que um minuto parado custe 1 e uma partida custe $B$.

::: teorema Guardar até empatar nunca custa mais que o dobro
Compare uma regra de guarda fixa $g$ com alguém que conhece o futuro. Se $g = B$, o custo da regra é, em qualquer pausa, no máximo 2 vezes o de quem conhece o futuro. Nenhuma outra guarda fixa garante um número menor que 2.
:::

::: demonstracao
Seja $x$ a pausa. Quem conhece o futuro paga $\min(x, B)$: guarda se a pausa for curta e desliga na hora se for longa. A regra paga $x$ se $x \le g$, e $g + B$ se $x > g$.

*Com $g = B$.* Se $x \le B$, os dois pagam $x$, e a razão é 1. Se $x > B$, a regra paga $2B$ e quem conhece o futuro paga $B$. A razão é 2.

*Com qualquer $g > 0$.* Escolha uma pausa um instante maior que $g$. A regra paga $g + B$. Quem conhece o futuro paga cerca de $\min(g, B)$. Se $g \le B$, a razão é perto de $(g + B)/g = 1 + B/g \ge 2$. Se $g > B$, é $(g + B)/B = 1 + g/B > 2$. Em nenhum caso fica abaixo de 2. Com $g = 0$ é pior: em uma pausa minúscula, a regra paga $B$ e quem conhece o futuro paga quase nada.
:::

```python rodar
def pagar(pausa, guarda, partida):
    if pausa <= guarda:
        return pausa
    return guarda + partida


def otimo(pausa, partida):
    return min(pausa, partida)


def pior_razao(guarda, partida):
    pausas = [n / 10 for n in range(1, 1001)] + [guarda + 0.001]
    return max(pagar(p, guarda, partida) / otimo(p, partida) for p in pausas)


partida = 10
print("guarda  pior caso contra quem sabe o futuro")
for guarda in [1, 5, 10, 20, 40]:
    print(f"{guarda:6}  {pior_razao(guarda, partida):.1f} vezes")
```

Com uma partida que custa 10, guardar 10 dá a melhor garantia. Guardar 1 parece econômico e pode sair 11 vezes mais caro que o ideal. O resultado vale para o pior caso e para guarda fixa. Quem conhece o padrão das chegadas faz melhor, e foi essa a proposta da equipe do Azure: aprender o histograma de pausas de cada aplicação. Na simulação deles, a guarda fixa de 10 minutos tinha cerca de 2,5 vezes mais partidas a frio que a regra aprendida, com o mesmo gasto de memória, para a aplicação que está no terceiro quartil [@shahrad2020, p. 10]. Guarde esse número. Ele volta, contestado, na parte "Quebre de propósito".

A conta também explica por que a plataforma não promete um valor. Ela ajusta $g$ ao próprio custo, que muda com a hora do dia e com a memória livre. O que é ótimo para quem paga a memória não é o que Iracema escolheria.

## A partida também entra na conta
"Não pagamos pelo silêncio", disse Paloma. É verdade. Ela paga por acordar. Desde 1º de agosto de 2025, a AWS cobra o tempo de preparação também nas funções comuns, que antes não o pagavam [@lambdainit].

Refaça a manhã da folha com os tempos do desenho: 2 segundos de trabalho por foto e 4 de partida. São $6 \times 2 = 12$ segundos de trabalho e $3 \times 4 = 12$ de partida. **Metade da conta é acordar.** Em um sistema movimentado, a parcela some, e a própria AWS diz que a maioria sentiria pouco. Em um sistema silencioso, ela pesa. O conserto é o mesmo que reduz a espera: carregar menos coisas ao ligar.

Os valores absolutos acalmam. Com 200 fotos por dia, 2 segundos e 1 GB de memória, são 12 mil GB-segundos por mês. Pelo preço de lista, 0,0000166667 dólar por GB-segundo, dá 20 centavos de dólar. E cabe na franquia gratuita, de 400 mil [@lambdalista]. O observatório pode parar de discutir preço. Um sistema mil vezes maior, não.

## Quando a função custa menos: compare o pico com a média
A primeira passada achou o empate em 3 milhões de execuções, com preços inventados. A conta tem uma forma geral que não depende do volume.

Capacidade fixa precisa aguentar o **pico**. A função cobra pela **média**. Meça o trabalho em execuções ao mesmo tempo. Seja $P$ o pico, $A$ a média do mês, $c$ o preço de manter ligada por uma hora a capacidade de uma execução, e $\varphi$ quantas vezes a mesma hora custa mais na função.

::: teorema A função vence quando o pico é mais alto que o ágio
Com capacidade fixa dimensionada para o pico, a função custa menos exatamente quando
$$ \frac{P}{A} > \varphi $$
:::

::: demonstracao
A capacidade fixa custa $cP$ por hora, usada ou não. A função custa $\varphi c$ por hora de execução, e há $A$ execuções em média: $\varphi c A$. A segunda é menor que a primeira quando $\varphi c A < cP$. Dividindo os dois lados por $cA$, que é positivo, chega-se a $P/A > \varphi$.
:::

Em palavras: **quantas vezes o seu pico é maior que a sua média?** Se for mais do que o ágio da função, pague pelo uso. O volume não aparece. Um sistema enorme e irregular pode ficar em funções, e um pequeno e constante pode não ficar.

O programa põe preço de verdade em $\varphi$. Compara a função de 1.769 MB, que a AWS diz equivaler a um processador virtual [@lambdacotas], com um contêiner de um processador e 2 GB no Fargate. São preços de lista em dólares, publicados em 10/12/2026 e lidos em 29/12/2026 [@lambdalista; @ecslista].

```python rodar
memoria = 1769 / 1024
gb_segundo = 0.0000166667
fixo = {
    "Norte da Virgínia": 0.04048 + 2 * 0.004445,
    "São Paulo": 0.0696 + 2 * 0.0076,
}

funcao_hora = memoria * gb_segundo * 3600
print(f"função ocupada por 1 hora: {funcao_hora:.4f}")
for regiao, hora in fixo.items():
    premio = funcao_hora / hora
    print(f"{regiao}: contêiner por 1 hora: {hora:.4f}")
    print(f"  a mesma hora na função: {premio:.2f} vezes")
    for pico, media in [(2, 1.5), (10, 1.5), (10, 0.02)]:
        vence = "função" if pico / media > premio else "fixo"
        print(f"  pico {pico:2}, média {media:4}: {vence}")
```

Na Virgínia, a função custa 2,10 vezes a mesma hora de contêiner. Em São Paulo, 1,22. O motivo está nas listas: o preço por segundo da função é igual nas duas regiões, e o do contêiner é 72% mais alto no Brasil. Uma dissertação da Unesp, de 2024, encontrou a mesma diferença de 72% no contêiner [@canhizares2024, p. 82].

Olhe a linha com pico 2 e média 1,5. **O mesmo sistema, com a mesma carga, deveria ser contêiner na Virgínia e função em São Paulo.** Quem copia de um artigo americano a frase "com uso constante, contêiner é mais barato" pode estar copiando o preço de outra cidade.

```svg alt="Um dia de uso desenhado como curva, com um pico alto e longos trechos baixos. Uma linha tracejada no topo marca a capacidade fixa. A área sob a curva é o que a função cobra" legenda="O contêiner paga o retângulo inteiro, até a linha tracejada. A função paga a área azul, a um preço maior por pedaço. Quanto mais fino o pico, mais retângulo vazio."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="44" y="46" width="336" height="150" fill="#3a3216"/><path d="M44 196L44 188L80 190L112 184L140 178L160 150L176 60L186 46L196 58L212 140L236 172L262 176L290 168L306 130L318 118L330 134L346 176L380 188L380 196Z" fill="#1b4a78" stroke="#6aaeff" stroke-width="2.5"/><path d="M44 46H380" stroke="#facc15" stroke-width="3" stroke-dasharray="9 5"/><path d="M44 30V196H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="380" y="34" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">capacidade fixa: paga até aqui</text><text x="100" y="112" font-size="15" fill="#e6cf7a" text-anchor="middle">pago e</text><text x="100" y="132" font-size="15" fill="#e6cf7a" text-anchor="middle">não usado</text><text x="44" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">0h</text><text x="186" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">10h</text><text x="374" y="218" font-size="15" fill="#a9b7c6" text-anchor="middle">24h</text><text x="212" y="246" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">em azul, o que a função cobra</text></svg>
```

::: limite O que o teorema simplifica
Capacidade fixa também pode crescer e encolher, em minutos em vez de segundos, e isso reduz o retângulo vazio. Um contêiner pode atender vários pedidos ao mesmo tempo. Se cada execução passa a maior parte do tempo esperando um banco, um processador serve a $k$ delas, e o ágio efetivo vira $\varphi k$. **A função comum cobra a espera**, e o contêiner a aproveita. (Existe hoje na AWS outra modalidade, a de funções web, que cobra o processador só enquanto ele trabalha e a memória enquanto o ambiente existe [@lambdapreco]. A conta dela é outra.) Ficam fora também o preço por pedido, a rede, a segunda cópia para o caso de queda e as horas de quem cuida. Para o observatório, a última parcela sozinha decide.
:::

## O ágio é um seguro, e seguro se compra com motivo
Pagar 2,10 vezes mais por hora parece mau negócio. Olhe de outro jeito, que é da aula: o ágio compra três coberturas em uma parcela só. Cobre o **pico** que você não previu, a **máquina que quebra** e a **madrugada vazia**. Quem compra capacidade fixa assume os três riscos e recebe um desconto por isso.

A pergunta passa a ser a de qualquer seguro. O risco existe aqui? Um sistema interno com 40 pessoas, sempre as mesmas, em horário comercial, não tem pico surpresa. Está pagando cobertura contra um evento que não acontece. O observatório, no dia em que um jornal publicar a foto rara de alguém, tem.

Há também o que o seguro não cobre, e a apólice não avisa na capa. O banco atrás da função continua com 100 conexões. A região continua podendo cair. O programa com defeito continua com defeito, e agora em mil cópias.

## Pagar para não esperar tem preço de cidade
Se a espera virou problema, a primeira passada sugeriu pagar por ambientes já ligados. A AWS cobra por isso em duas partes: um preço por GB-segundo reservado e outro, menor que o comum, pelo tempo em execução. Dá para perguntar em que ocupação a reserva se paga sozinha.

Seja $r$ o preço da reserva, $d$ o da execução com reserva e $o$ o comum. Com ocupação $u$, a reserva custa $r + du$ e o comum custa $ou$. A reserva sai mais barata quando $u > r/(o - d)$.

| Dólares por GB-segundo | Virgínia | São Paulo |
|---|---|---|
| Comum, $o$ | 0,0000166667 | 0,0000166667 |
| Reserva, $r$ | 0,0000041667 | 0,0000066372 |
| Execução com reserva, $d$ | 0,0000097222 | 0,0000154867 |
| Ocupação em que empata | 60% | não empata |

Na Virgínia, quem mantém os ambientes ocupados mais de 60% do tempo **economiza** com a reserva, além de não esperar. Em São Paulo, a conta dá mais de 100%, o que não existe: mesmo com ocupação total, a reserva custa 33% a mais que o preço comum. A tabela usa a mesma lista de preços do programa. Em uma cidade, evitar a espera pode sair de graça. Na outra, é sempre um gasto, e precisa ser defendido como tal.

## Uma função fria no caminho atrasa todas
A foto de Iracema passa por uma função. Um pedido real passa por várias. Se cada uma tem 1% de chance de estar fria, e são cinco em sequência, a chance de o pedido encontrar ao menos uma fria é $1 - 0{,}99^5 \approx 4{,}9\%$. A independência é uma suposição: depois de uma noite parada, estão todas frias juntas, e a chance real é maior justamente nessa hora.

O efeito sobre a cauda é mais duro. Quem promete que 99% dos pedidos respondem em 300 milissegundos não pode ter mais de 1% passando por uma partida de um segundo. Acima disso, **a meta vira a duração da partida a frio**, e melhorar o código do caminho rápido não muda nada. A razão está em [aula:cauda]. Juntar cinco funções em uma, quando elas sempre andam juntas, costuma render mais do que otimizar cada uma.

# linhas
## Linha 1: grupos e silêncios têm forma conhecida
"Minutos 0, 2, 3, 40, 41 e 90" é um caso pequeno de um padrão grande. O grupo de Berlim comparou oito registros públicos, de Azure, Alibaba, Huawei, IBM e de uma plataforma científica. Três coisas se repetiram em quase todos [@akbari2026, p. 5].

- **Concentração.** Poucas funções recebem quase tudo. Na Huawei, 1% das funções respondia por mais de 99% das chamadas.
- **Ritmo de gente.** O movimento cai à noite e no fim de semana. Na IBM, a queda do pico do dia para a madrugada passava de 68%.
- **Rajada desigual.** Em alguns registros o pico não chegava ao dobro da média. Em outro, chegava a 25 vezes. Na plataforma científica, a 310.

Leve esses números ao teorema do pico e da média. Eles são da plataforma inteira, que soma milhares de clientes e por isso é mais lisa que cada um. O seu sistema quase certamente é mais irregular que o total. Meça o seu, por hora, durante um mês que inclua um dia ruim.

Os autores avisam que cada registro mistura o comportamento de quem usa com as regras da casa, e que não dá para separar um do outro só olhando [@akbari2026, p. 15]. É uma limitação séria: uma taxa baixa de partida a frio pode vir de clientes movimentados ou de uma plataforma generosa.

## Linha 2: o que acontece nos segundos em que a foto espera
"A plataforma liga um ambiente" resume quatro trabalhos. O registro da Huawei mede cada um [@akbari2026, p. 7].

```svg alt="Quatro barras horizontais com o tempo médio de cada etapa: rede, rota e agenda 1,17 segundo; dependências 0,95; reservar o ambiente 0,66; código 0,43" legenda="Média de cada etapa de uma partida a frio na Huawei, em segundos. O código que a equipe escreveu, embaixo, é a parte menor. As bibliotecas que ele carrega pesam o dobro."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="20" y="30" font-size="15" fill="#e6edf3" text-anchor="start">rede, rota e agenda</text><rect x="20" y="38" width="281" height="22" rx="4" fill="#6aaeff"/><text x="309" y="55" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">1,17 s</text><text x="20" y="86" font-size="15" fill="#e6edf3" text-anchor="start">dependências</text><rect x="20" y="94" width="228" height="22" rx="4" fill="#facc15"/><text x="256" y="111" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">0,95 s</text><text x="20" y="142" font-size="15" fill="#e6edf3" text-anchor="start">reservar o ambiente</text><rect x="20" y="150" width="158" height="22" rx="4" fill="#c084fc"/><text x="186" y="167" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">0,66 s</text><text x="20" y="198" font-size="15" fill="#e6edf3" text-anchor="start">código da equipe</text><rect x="20" y="206" width="103" height="22" rx="4" fill="#34d399"/><text x="131" y="223" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">0,43 s</text><text x="200" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">média, em segundos</text></svg>
```

A soma dá cerca de 3,2 segundos. A mediana é bem menor, 1,29, e uma em cada cem partidas passa de 36 segundos [@akbari2026, p. 6]. Uma média esconde as duas pontas.

**Reservar um ambiente** é construir a parede entre vizinhos. A equipe da AWS descreve o dilema: contêineres comuns dividem o mesmo núcleo do sistema operacional e são leves; máquinas virtuais isolam melhor e eram pesadas. A saída foi escrever uma máquina virtual mínima, o Firecracker, que começa a rodar o programa em menos de 125 milissegundos e gasta menos de 5 MB de memória a mais por ambiente [@agache2020, p. 420]. Eles fizeram isso porque um só servidor pode abrigar milhares de funções de clientes diferentes.

A Cloudflare escolheu outra parede. Em vez de uma máquina por função, separa programas dentro do mesmo processo, com o isolamento do motor de JavaScript. Em 2020, a empresa dizia carregar um programa em 5 milissegundos e esconder esse tempo dentro da abertura da conexão segura [@cloudflare2020]. É o relato de quem vende. A troca é real: parede mais fina, partida quase invisível, e menos liberdade sobre o que o programa pode usar. O texto da AWS avalia essa família de soluções e decide contra ela, porque precisava aceitar qualquer programa de Linux [@agache2020, p. 421-422].

**Trazer o código** parece questão de tamanho. A mesma AWS mostrou que não é bem assim. Quando passou a aceitar pacotes de até 10 GB, não podia baixar tudo a cada partida. Dividiu o pacote em pedaços e só busca os que o programa pede ao ligar. O artigo cita um estudo em que, em média, 6,4% dos dados eram necessários no começo, e relata que 67% dos pedaços já estavam na própria máquina [@brooker2023, p. 315, 320]. O que atrasa não é ter muita coisa no pacote. É **usar** muita coisa ao ligar.

**As dependências** são onde a equipe manda. Uma função que carrega uma biblioteca inteira para usar uma conta de data paga por isso em cada partida, em tempo e em dinheiro. Abra a lista do que o programa importa e pergunte, item por item, se a primeira foto precisa dele.

Há ainda um atalho, a **fotografia da memória**: ligar uma vez, guardar o estado e copiar esse estado nas próximas. Paulo Silva e Thiago Pereira, da UFCG, compararam duas técnicas desse tipo. Em resultados que eles chamam de preliminares, uma delas ligou uma função mínima 33% mais rápido e atendeu o primeiro pedido de outra em tempo 69% menor [@silva2021, p. 1]. A comparação útil é a segunda: ligar rápido e responder rápido não são a mesma medida.

Uma revisão de 2024 reuniu mais de cem materiais sobre o tema e ficou com 25 diretamente ligados a soluções. A conclusão dela é que o problema continua aberto [@golec2024, p. 1, 15].

## Linha 3: o que sobra ligado, e o que ninguém promete
"A foto é tratada na hora" porque algo sobrou da vez anterior: o programa carregado, a conexão aberta, os arquivos temporários. A documentação da AWS recomenda aproveitar a conexão com o banco e avisa que o ambiente não vai durar para sempre. Mesmo funções chamadas sem parar têm o ambiente trocado a cada poucas horas [@lambdaciclo].

Daí saem duas regras e uma armadilha.

1. **Guarde o que é igual para todas as fotos.** Conexão, configuração, modelo carregado.
2. **Trate o que sobrou como sorte.** Se está lá, use. Se não está, refaça. Nunca suponha.

A armadilha é guardar o que é de **uma** foto em um lugar que sobrevive. Se o nome da voluntária fica em uma variável global, a próxima foto pode sair assinada por ela. O teste comum não pega, porque liga um ambiente novo a cada vez. A mesma página descreve outro efeito: um trabalho em segundo plano que não terminou é congelado com o ambiente e **continua na chamada seguinte**, de outra pessoa. Se o assunto é dado pessoal, isso é um vazamento entre clientes do mesmo sistema.

## Linha 4: o relógio que cada pesquisa encontrou diferente
"Mais de 15 minutos" foi inventado para a folha. Veja o que mediram ou declararam, em ordem de data.

| Quem e quando | Plataforma | Tempo parado até desligar |
|---|---|---|
| Wang e colegas, 2018, com sondas | AWS | no máximo 27 minutos, em geral [@wang2018, p. 140] |
| Shahrad e colegas, 2020, citando outros | AWS e Azure | 10 e 20 minutos [@shahrad2020, p. 2] |
| Joosen e colegas, 2024, a própria empresa | Huawei | 1 minuto por padrão [@joosen2024, p. 3] |
| Canhizares Filho, 2024, com testes | AWS | 5 a 7 minutos, em média [@canhizares2024, p. 65] |
| Knative, lido em 29/12/2026 | instalada por você | configurável; zero minuto a mais por padrão [@knative] |

Três números para a mesma AWS, e nenhum está na documentação dela, que fala em "um período". O valor mudou, ou depende de condições que cada pesquisa pegou de um jeito. **Um projeto que só funciona com 15 minutos de guarda está apoiado em um boato.**

A última linha mostra uma saída. Quem precisa controlar esse relógio pode usar uma plataforma aberta e escolher o número. Em troca, volta a cuidar de máquinas, que é o que Sandro não queria. Antonio Sousa, em dissertação na UFS, avaliou combinações de sistema e contêiner para rodar o Knative, com até mil usuários simulados [@sousa2025]. É o tipo de trabalho que a escolha traz de volta.

## Linha 5: uma foto por vez é uma regra de alguns, não de todos
A folha simplificou: cada foto termina antes da próxima. Quando chegam juntas, a resposta depende da plataforma. No modelo comum do Lambda, cada ambiente cuida de um pedido por vez, e dez fotos juntas pedem dez ambientes, com dez partidas [@lambdaconc]. No Cloud Run, do Google, um ambiente aceita até 80 pedidos juntos por padrão em um processador, e até 1.000 se a equipe pedir [@cloudrunconc].

A diferença muda três coisas.

- **A espera.** Com muitos pedidos por ambiente, a rajada encontra lugar em um que já está ligado.
- **A conta.** Tempo de espera por banco é dividido entre vários pedidos.
- **O programa.** Dois pedidos no mesmo processo podem mexer na mesma variável. O código que era seguro com um por vez pode deixar de ser. A própria página do Google sugere limitar a um quando o programa não foi feito para isso.

Quantos ambientes, então? A AWS dá a conta: chegadas por segundo vezes a duração em segundos [@lambdaconc]. É a lei de [aula:little]. Cem fotos por segundo, com 2 segundos cada, pedem 200 ambientes.

## O vizinho barulhento pode ser você
A parede entre clientes recebe toda a atenção. Uma pesquisa de 2018 achou um problema do lado de dentro. Liang Wang e colegas ligaram muitas funções de uma mesma conta e mediram a rede de cada uma. Na AWS daquele ano, quando 20 funções dividiam a mesma máquina, cada uma ficava com 19 vezes menos rede do que sozinha [@wang2018, p. 142]. (O artigo escreve o valor em megabytes por segundo, e o texto de Hellerstein repete os mesmos algarismos em megabits [@hellerstein2019, p. 3]. A razão de 19 não depende da unidade, e por isso ficamos com ela.) A plataforma juntava as funções do mesmo cliente para aproveitar melhor o espaço.

A página de cotas de hoje declara um valor por ambiente, 625 megabits por segundo, e permite pedir mais [@lambdacotas]. O número de 2018 não serve mais. A pergunta que ele ensina, sim: **o que cada cópia recebe quando há mil cópias?** Um teste com uma foto mede a função sozinha. A migração mede a função acompanhada. Antes de confiar em "2 segundos por foto", meça com 80 ao mesmo tempo, que é como ela vai trabalhar.

## Os tetos envelhecem, e a decisão envelhece com eles
A primeira passada avisou que os números mudam. Dá para mostrar quanto. A coluna do meio é o retrato de 2019 no relatório de Berkeley [@jonas2019, p. 5]. A da direita é a página de cotas, lida em 29/12/2026 [@lambdacotas], e a de preços [@lambdapreco].

| Lambda | 2019 | 29/12/2026 |
|---|---|---|
| Tempo máximo por execução | 15 minutos | 30 minutos |
| Memória máxima | 3 GB | 10 GB |
| Menor fatia cobrada | 100 milissegundos | 1 milissegundo |
| Preparação cobrada | em parte dos casos, até 2025 | sempre |

A quarta linha vem do aviso de 2025 [@lambdainit]. As três primeiras melhoraram para quem usa. A quarta piorou. Um registro de decisão que diz "não cabe em função" precisa dizer **qual número** não coube e em que data, para alguém poder reabri-lo. É o assunto de [aula:adrvivo].

Os outros fornecedores têm tetos em lugares diferentes. No Azure, o plano atual não impõe tempo máximo, mas uma resposta por HTTP tem de sair em 230 segundos [@azurefunc]. No Cloud Run, cada pedido pode durar até 60 minutos [@cloudruncotas]. "Serverless tem limite de 15 minutos" era uma frase sobre um produto, em um ano.

## Quando uma função chama outra e fica esperando
Sandro pensa em dividir: uma função recebe a foto e chama outra, que reconhece a ave. A primeira espera 5 segundos pela segunda. As duas estão em execução, e **as duas são cobradas**. O programa de cada uma está certo. A conta dobrou na emenda.

Ioana Baldini e colegas mostraram que isso não é descuido. Eles listam três desejos: tratar cada função como caixa fechada, poder usar uma composição de funções como se fosse uma função, e não pagar duas vezes. Em uma plataforma que só reage a eventos, os três não cabem juntos. Uma das três coisas cede [@baldini2017]. Lemos o resumo, e não a prova.

A saída mais comum é tirar a espera do programa: a primeira função deixa um aviso na fila e termina. A segunda começa depois. Não há cobrança dobrada, e em troca ninguém enxerga o caminho inteiro em um só lugar. Quem conduz e quem acompanha é o tema de [aula:sagatempo].

## A dependência mora nos serviços em volta
Paloma leu "código que conversa com serviços de um fornecedor" e perguntou quanto disso é problema. A função em si é um programa pequeno. Na amostra de Eismann, 82% das aplicações tinham no máximo cinco funções, e só 12% não usavam nenhum serviço pronto em volta [@eismann2021, p. 6]. Entrevistas e questionários de Philipp Leitner e colegas chegam ao mesmo retrato: a função funciona como **cola** entre serviços que já existem [@leitner2019].

```svg alt="Quatro camadas empilhadas, da que muda menos à que muda mais ao trocar de fornecedor: regra das aves, formato do evento, fila e arquivos, permissões e implantação" legenda="Leia de cima para baixo. Em cima, o que vai junto na mudança. Embaixo, o que precisa ser refeito. A regra que reconhece a ave é da equipe; as permissões são da casa."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="14" y="14" width="372" height="50" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><text x="28" y="35" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">a regra que reconhece a ave</text><text x="28" y="55" font-size="15" fill="#34d399" text-anchor="start">vai junto</text><rect x="14" y="72" width="372" height="50" rx="9" fill="#16283d" stroke="#6aaeff" stroke-width="2.5"/><text x="28" y="93" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">o formato do evento</text><text x="28" y="113" font-size="15" fill="#6aaeff" text-anchor="start">adapta</text><rect x="14" y="130" width="372" height="50" rx="9" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="28" y="151" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">fila, arquivos e banco</text><text x="28" y="171" font-size="15" fill="#facc15" text-anchor="start">troca e testa</text><rect x="14" y="188" width="372" height="50" rx="9" fill="#3a1c1f" stroke="#fb8b8b" stroke-width="2.5"/><text x="28" y="209" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">permissões e implantação</text><text x="28" y="229" font-size="15" fill="#fb8b8b" text-anchor="start">refaz</text></svg>
```

Vladimir Yussupov e colegas testaram na prática. Levaram quatro casos simples, de propósito, de um fornecedor para outro, entre três. Mesmo assim, tropeçaram em vários tipos de amarra [@yussupov2019]. Depois propuseram um modo de avaliar a portabilidade antes da mudança: listar cada serviço usado, dar uma nota de equivalência no destino e somar com pesos [@yussupov2020, p. 462].

Uma tentativa de conserto é escrever contra uma biblioteca que esconde o fornecedor. Di Mo e colegas mediram isso com armazenamento de arquivos, em sete funções, e com turmas de estudantes [@mo2023]. Vimos só o resumo, que não traz os resultados. Vale a pergunta que ele deixa: a camada extra também precisa ser carregada em cada partida.

A recomendação da aula é modesta. Não esconda o fornecedor inteiro. **Separe a regra da emenda.** A função que reconhece a ave recebe uma imagem e devolve um nome, e não sabe o que é fila. Outra, de dez linhas, lê o evento da casa e chama a primeira. Trocar de casa é reescrever a segunda. É a mesma separação de [aula:hexagonal], e ela rende também no teste, que passa a rodar no computador de Sandro, sem conta em nuvem. O resto da discussão está em [aula:lockin].

# quebre
## O teto tem três endereços, e cada um protege uma coisa
A primeira passada pôs um limite de 80 funções e salvou o banco. Falta dizer **onde** esse número mora, porque há três lugares na AWS e eles falham de modos diferentes.

| Onde | O que protege | O que deixa passar |
|---|---|---|
| Na conta, 1.000 por região no padrão | a plataforma | uma função sua consome a vaga das outras |
| Na função, a concorrência reservada | o banco, e a própria função | a reserva sai do que as outras podem usar |
| Na fila, a concorrência máxima | o banco, de uma origem só | outra origem chama a mesma função por fora |

O segundo não tem custo extra e faz duas coisas de uma vez: garante até 80 vagas e proíbe a 81ª [@lambdaconc]. O terceiro aceita de 2 a 1.000, e a documentação pede que ele nunca passe do segundo, para a fila não entregar o que a função vai recusar [@lambdasqs].

O primeiro produz um acidente que ninguém associa à migração. O observatório tem outra função, que avisa a prefeitura quando alguém fotografa uma ave ferida. No dia das 5.000 fotos, a migração ocupou as 1.000 vagas da conta. O aviso da ave ferida foi recusado. Nada no código dele mudou, e nada no painel dele explica. **Um teto na função barulhenta protege todas as outras.** A ideia é a do compartimento de navio, em [aula:breaker].

Há também um detalhe que a primeira passada simplificou. Com uma fila da AWS na frente, as funções não saltam de zero a 1.000. Começam com 5 leituras ao mesmo tempo e crescem até 300 por minuto, com teto de 1.250 [@lambdasqs]. O banco de 100 conexões cai mesmo assim, só que por volta do 19º segundo, porque $5 + 300 \times 19/60 = 100$. Um teste de dez segundos teria passado.

O preço do teto é tempo. Com 2 segundos por foto, 63 rodadas levam 126 segundos: a última voluntária espera cerca de dois minutos. Com teto de 40, espera mais de quatro. Quem escolhe o número está escolhendo essa espera, e vale mostrar as duas colunas a Paloma antes de decidir.

## O teto também é o freio da carteira
Um limite de execuções costuma ser discutido como proteção do banco. Ele é também o único freio que age **na hora** sobre a conta. Uma função de 1 GB custa cerca de 0,06 dólar por hora ligada, pelo preço de lista. Então:

- com o teto da conta, 1.000 ao mesmo tempo, o gasto máximo com execução é de 60 dólares por hora, 1.440 por dia;
- com o teto de 80, é de 4,80 por hora, cerca de 115 por dia.

Um alerta de orçamento avisa. O teto **impede**. A conta deixa de fora pedidos, registros, rede e os outros serviços, e por isso o número real é maior.

Isso ganha importância quando o gasto é provocado. Daniel Kelly e colegas, na Irlanda, deram nome ao ataque que não derruba nada e esgota o dinheiro: **negação de carteira**. Em um serviço que cresce sem limite, o excesso de pedidos não tira o site do ar. Vira fatura [@kelly2021, p. 4-5].

O exemplo deles é quase o do observatório: uma função que faz miniaturas de fotos enviadas pelo público. Aumentar a imagem de 1.080 para 8.640 pontos de lado levou o tempo médio de 0,38 para 9,9 segundos [@kelly2021, p. 20]. Quem envia escolhe quanto você paga. Os autores calculam que mil máquinas, cada uma com 2.000 pedidos por hora, custariam cerca de 40 mil dólares em um mês [@kelly2021, p. 20]. Refizemos a conta com o preço atual e chegamos a uns 36 mil.

Duas ressalvas. Em 2021, eles não conheciam nenhum ataque público desse tipo, e o cálculo é uma simulação. E o remédio tem um lado ruim que o próprio artigo aponta: ao pôr limite, a negação de carteira volta a ser negação de serviço. **Você escolhe qual das duas prefere sofrer.** Para o observatório, parar de aceitar fotos por uma tarde é melhor que uma conta de 36 mil. Para um hospital, talvez não.

A conta por uso também foge sem ataque nenhum. No começo de 2022, um especialista em segurança contou como pagou mais de 11 mil dólares australianos além do normal em cerca de um mês. Um arquivo dele passou de 15 GB, o limite do serviço que o copiava pelo mundo, e cada download passou a sair direto da nuvem [@cdncusto2022]. Não era uma função. O mecanismo é o mesmo: preço por uso, um limite que ninguém lembrava e nenhum aviso. O primeiro conserto dele foi um alerta no volume, e não no dinheiro, porque o volume muda antes.

Limite o tamanho da foto antes de a função começar. É a defesa mais barata, e falta em muita configuração.

## A função que acorda a si mesma
Sandro pede uma miniatura de cada foto. A função lê a foto da pasta, grava a miniatura **na mesma pasta** e termina. A pasta avisa que chegou um arquivo. A função acorda para fazer a miniatura da miniatura.

Se cada execução grava um arquivo, a corrente cresce um elo por vez. Se grava dois, a miniatura e uma cópia com marca-d'água, ela dobra a cada volta. A AWS vigia correntes assim e corta por volta da 16ª execução [@lambdarecursao]. Com duas gravações, isso dá, por foto, pela conta da aula,
$$ 1 + 2 + 4 + \dots + 2^{15} = 2^{16} - 1 = 65.535 \text{ execuções.} $$

Uma foto de teste custa uns 2 dólares e parece um susto pequeno. As 5.000 da migração dão 327 milhões de execuções e perto de 11 mil dólares, se nada mais as segurar. Com 1.000 ao mesmo tempo e 2 segundos cada, seriam mais de sete dias. O teto da seção anterior, de novo, compra tempo para alguém ver.

A proteção automática tem três buracos escritos na própria documentação. Só enxerga alguns serviços: se um banco DynamoDB estiver no meio do círculo, ela não corta. Depende da versão da biblioteca usada na função. E o aviso por e-mail pode demorar até três horas e meia [@lambdarecursao]. O conserto de projeto é mais velho que a nuvem: **entrada e saída em lugares diferentes**.

## A queda que não era sua, e a fila que ficou para o fim
Em 13 de junho de 2023, o Lambda falhou em uma parte da região da Virgínia. A causa foi um defeito que só aparecia quando a frota da entrada passava de um tamanho nunca alcançado antes. Os pedidos com alguém esperando voltaram ao normal em quase duas horas. A fila acumulada levou quase mais duas para esvaziar [@aws2023]. O login, o console e o atendimento da própria AWS também tropeçaram, porque usavam Lambda por dentro.

Em 19 e 20 de outubro de 2025, a origem foi outra. Duas automações que atualizavam endereços se atrapalharam, e o endereço de um banco da região ficou vazio. O banco voltou em menos de três horas. O Lambda teve problemas, com intervalos de melhora, entre 23h51 e 14h15 do dia seguinte, no horário do Pacífico: uma janela de **14 horas e 24 minutos** [@aws2025]. Os dois relatos são da própria empresa.

O segundo tem uma frase que muda o projeto do observatório. Com pouca capacidade, a AWS **reduziu de propósito** as leituras de fila e as chamadas sem espera, para dar prioridade a quem tinha uma pessoa aguardando na tela. O desenho com fila, elogiado nesta aula, foi mandado para o fim. É uma escolha razoável do fornecedor, e quem usa fila precisa saber dela.

Daí saem três perguntas com número.

1. **A fila guarda por quanto tempo?** Se for menos de 15 horas, aquele dia perderia fotos.
2. **Quantas fotos se acumulam, e quanto leva para esvaziar com o teto de 80?** Voltar de uma queda é o maior pico do ano.
3. **O que ainda vale depois de 14 horas?** A miniatura vale. O aviso da ave ferida, não.

Uma máquina própria na mesma região também sofreria: naquele dia, ligar máquinas novas falhou por horas, embora as que já estavam ligadas tenham continuado [@aws2025]. Essa diferença favorece quem deixa algo ligado. A escala a zero depende de conseguir **ligar**, e ligar é justamente o que costuma faltar em um dia ruim.

## Economia de 95%, economia de 90%, e as duas em direções opostas
Quem pesquisa preço encontra casos famosos dos dois lados. Vale lê-los pelo interesse de quem conta.

| Caso | O que diz | Quem conta |
|---|---|---|
| MindMup, 2016 a 2017 | ida para funções; custo por usuário cerca de 66% menor [@adzic2017, p. 4] | um dos autores trabalha na empresa |
| Yubl, 2016 | ida para funções; economia estimada acima de 95% [@adzic2017, p. 4] | a equipe que fez; a empresa fechou no mesmo ano |
| Vigilância de vídeo do Prime Video, 2023 | saída das funções; infraestrutura mais de 90% mais barata [@su2023, p. 3] | a própria equipe, citada em revisão |
| Unkey, 2025 | saída das funções; resposta 6 vezes mais rápida [@unkey2025] | a empresa, que hoje vende hospedagem |

Os quatro podem ser verdade ao mesmo tempo. O teorema do pico e da média explica o contraste. A Yubl tinha picos de até 70 vezes o normal e mantinha máquinas sobrando para eles [@adzic2017, p. 4]. O sistema de vídeo processava sem parar, passava imagens de peça em peça por um depósito cobrado por acesso e travou em cerca de 5% da carga esperada, por causa do serviço que coordenava os passos [@su2023, p. 3]. A Unkey confere chaves em todo pedido dos clientes, o que é volume alto, constante e com milissegundos contados.

Cuidado com o caso do vídeo. O texto original não abre mais no endereço antigo, e o que temos é uma revisão que o resume. E ela trata a mudança como volta de microsserviços para um programa só. O que ficou caro ali foi a **emenda**, tanto quanto a função.

A Unkey conta o que sentiu falta, e a lista ensina: memória que sobrevive entre pedidos, e juntar muitos registros antes de enviar. Sem isso, montou peças em volta para compensar. O mesmo texto diz que a versão antiga, em funções, segue no ar enquanto o uso cai, porque quase não custa. **A empresa que saiu de serverless usa serverless para se despedir.**

::: debate Serverless sai mais barato?
**Sai**, dizem Adzic e Chatley, porque o tempo parado deixa de custar. Berkeley acrescenta que comparar só o preço por minuto é um erro. Em 2019, uma função custava 7,5 vezes a menor máquina equivalente, mas incluía cópia de reserva, escala e acompanhamento [@jonas2019, p. 20].

**Não sai**, dizem Hellerstein e colegas, quando o trabalho é pesado em dados. Eles treinaram o mesmo modelo dos dois jeitos: em funções, levou 21 vezes mais tempo e custou 7,3 vezes mais [@hellerstein2019, p. 4]. A máquina usada tinha o dado ao lado, e a função o buscava de longe a cada volta.

**A dissertação da Unesp** põe os dois em uma tabela: 10 milhões de execuções de uma função pequena custaram menos em funções do que em contêiner nos três fornecedores e nas duas regiões testadas [@canhizares2024, p. 81-82]. É uma carga curta, com 512 MB, o caso em que a função costuma ganhar.

**Na leitura da aula**, nenhum deles mediu a mesma coisa. A resposta depende de três números seus: pico dividido por média, quanto tempo a execução passa esperando e quantas horas de gente a máquina pede.
:::

## O simulador que errava por mais de três vezes
Muitas pesquisas sobre partida a frio usam um simulador: pegam um registro de chamadas, aplicam uma regra de guarda e contam quantas partidas haveria. A premissa costuma ser guarda de 10 minutos e um pedido por ambiente. Alguém comparou isso com o que aconteceu?

Dhanda comparou, em um dia de uma região da Huawei. O modelo comum previu 7.113 partidas. A plataforma registrou 24.205. Pior: quase não havia relação entre as funções que o modelo achava frias e as que foram. Trocar 10 minutos por 61 segundos corrigiu a maior parte do erro [@dhanda2026, p. 3 do manuscrito].

E a regra aprendida do Azure, que parecia tão melhor? Nesse registro, a vantagem sobre os 10 minutos dependia de **um único cliente**. Sem ele, a regra ficava pior [@dhanda2026, p. 6 do manuscrito]. O autor conclui que aquele dado não decide a questão.

Trate o achado com o mesmo rigor. É um manuscrito sem revisão por pares, publicado dias antes desta leitura, sobre um dia de uma região de um fornecedor. O próprio autor declara que uma ferramenta de IA escreveu o código, inclusive o das verificações. O que ele demonstra bem é mais geral: **um simulador precisa ser comparado com o mundo antes de escolher uma regra por você**. A planilha de custo da sua equipe é um simulador. Alguém já a comparou com a fatura?

## Uma conta que o orçamento anual não entende
Paloma precisa escrever um número para o ano que vem. Com uma máquina, o número é 12 vezes a mensalidade. Com funções, depende de quantas fotos chegarem. O relatório de Berkeley já apontava esse incômodo: organizações aprovam orçamento uma vez por ano, e pagar pelo uso briga com esse costume [@jonas2019, p. 20]. No Brasil soma-se o câmbio, porque o preço de lista é em dólar.

A saída não é prometer um valor. É entregar três.

| Linha | Como se calcula | Observatório, por mês |
|---|---|---|
| Esperado | volume médio vezes duração e preço | 20 centavos de dólar, coberto pela franquia |
| Ruim, e possível | o maior dia do ano, repetido por um mês | cerca de 5 dólares, com 5.000 fotos por dia |
| Impossível de passar | teto de execuções, 24 horas por dia | cerca de 3.500 dólares |

A terceira linha é a que tranquiliza ou assusta. Se 3.500 é inaceitável, o teto está alto demais para o dinheiro, mesmo que o banco aguente. Um teto de 5 baixaria a linha para uns 216 dólares e deixaria a migração levar meia hora. Quem aprova o orçamento entende essa troca melhor do que qualquer explicação sobre partida a frio. A tabela só conta execução; registros, rede e armazenamento ganham as próprias linhas. O resto da prática está em [aula:finops].

## A casa pouparia 157 mil, e duas áreas foram contra
Um instituto aplica provas de idioma. Quatro vezes por ano, dezenas de milhares de pessoas entram no mesmo minuto; no resto do tempo, quase ninguém. É o caso que o teorema do pico e da média descreve. O instituto, as pessoas e os números desta cena são fictícios, em milhares de reais por ano.

| Bolso | Servidores fixos | Funções | Diferença |
|---|---|---|---|
| Infraestrutura (Dagmar) | 420 | 60 | −360 |
| Produto Provas (Hermes) | 0 | 150 | +150 |
| Horas do time de Hermes para operar | 0 | 52,8 | +52,8 |
| **Instituto** | **420** | **262,8** | **−157,2** |

Edite, a arquiteta, levou a última linha para a reunião. Esperava aplausos. Dagmar perguntou se a segurança tinha sido ouvida. Hermes achou que era cedo. As duas objeções eram técnicas, e nenhuma falava do que preocupava quem as fez.

Edite leu a tabela de novo, uma linha por vez, com a pergunta que faltava: o que acontece com **esta** pessoa em janeiro?

- **Dagmar** perde 360 do orçamento. No instituto, o tamanho do orçamento define quantas pessoas a área pode ter. Dois dos cinco cargos dela entrariam em revisão. A economia foi construída com a ajuda dela, e a recompensa seria demitir.
- **Hermes** tem um limite de 1.100, e o bônus do time depende de não passar dele. A conta nova estoura o limite em quase 14%. Ele seria punido por aceitar o projeto que poupa dinheiro à casa.
- **O time de Hermes** ganha 40 horas por mês de tarefas que ninguém chamou de trabalho.
- **Edite** é avaliada pela economia total. Era a única da sala para quem a tabela só tinha boas notícias.

### O bolso errado tem nome
Na saúde pública, chama-se **problema do bolso errado**. J. Mac McCullough o descreve assim: uma entidade paga por uma iniciativa, e o benefício aparece no orçamento de outra. O departamento que evita um caso de sarampo não recebe o que o seguro de saúde deixou de gastar. Por isso programas que rendem à sociedade perdem verba [@mccullough2019].

O texto é um artigo de opinião, e não uma medida. O autor lista saídas, como dividir o custo com quem se beneficia ou juntar os orçamentos, e avisa que talvez nenhuma sirva para todos os casos. A passagem para dentro de uma empresa é nossa, e tem uma vantagem: aqui os dois bolsos têm a mesma chefe. O remédio que governos não conseguem aplicar cabe em uma reunião de uma hora.

### Mover o dinheiro junto com a conta
Edite voltou com três opções.

A primeira era aprovar por ordem da direção. Rápida, e ensinaria a Dagmar que ajudar a economizar custa cargos. A segunda, manter a conta em Infraestrutura. Ninguém perderia nada, e quem escreve o código não veria o gasto que provoca. O teto e o tamanho da foto, assuntos desta aula, voltariam a ser problema de outro.

A terceira transfere a verba com a despesa: no primeiro ano, 202,8 saem do orçamento de Dagmar e entram no de Hermes, incluídas as horas. Sobram 157,2. Metade volta ao instituto. A outra metade, 78,6, fica com Dagmar por um ano, para trocar a rede das salas de prova, que ela pedia havia três.

Foi a escolhida, e tem perdas reais. A diretora Hilda anunciou ao conselho metade da economia que poderia anunciar. No segundo ano, os dois cargos voltam à pauta: a proposta comprou tempo e uma conversa às claras, e não uma garantia. Edite teve de dizer isso a Dagmar com todas as letras. Se houvesse decisão de demitir, quem conduz é a direção, com a área de pessoas e o jurídico.

A pergunta sobre a segurança continuava na mesa. Edite a tratou como o que também era, uma boa pergunta: duas permissões estavam largas demais.

**Um degrau acima.** Uma principal nunca leva só o total: leva a tabela por bolso, e conversa com cada dono antes da reunião. Uma diretora reconhece na recusa dos dois a regra que ela assinou. Orçamento que encolhe para quem economiza e bônus que pune quem recebe a despesa formam um sistema muito eficiente, e o que ele produz é gente defendendo servidores ligados à toa.

::: exercicio Antes de mostrar o total
Uma livraria vai trocar um servidor da área técnica por funções pagas pelo marketing. A casa poupa 30 mil por ano; o marketing passa a gastar 20 mil. Escreva a conversa que você teria **com a chefe do marketing**, em até seis frases, antes da reunião geral.
:::
::: solucao
Uma versão: "Na quinta vou propor uma mudança que poupa 30 mil à livraria e põe 20 mil na sua conta. Vim contar antes, porque, do jeito que está, você paga por uma economia que aparece em outro lugar. Vou pedir que a verba venha junto, da área técnica para a sua, no primeiro ano. No mês da feira, o gasto pode dobrar, e quem decide o teto é você. Isso atrapalha alguma meta sua que eu não conheço? Se a verba não vier, eu mesma recomendo esperar."

**Correção, de 0 a 5.** Diz o que cai na conta dela, com valor (1). Separa o ganho da casa do efeito na área (1). Propõe que a verba acompanhe a despesa (1). Mostra o mês ruim e quem controla o teto (1). Pergunta, e diz o que fará se a condição falhar (1).
:::

## Cinco testes que rodam sem conta em nuvem
A queixa sobre ferramentas de teste aparece nas entrevistas com quem usa funções [@leitner2019]. Boa parte do que esta aula contou, porém, se testa no computador de Sandro, porque os defeitos estão no programa e nas premissas dele.

| Teste | Como fazer | O que revela |
|---|---|---|
| Duas vezes a mesma foto | chamar a função duas vezes com o mesmo número | relatório contando duas aves |
| Duas pessoas, um ambiente | chamar com Iracema e depois com Rui, sem reiniciar o programa | nome que ficou guardado da foto anterior |
| Morte no meio | interromper logo depois de gravar e antes de avisar | trabalho repetido ou perdido |
| Oitenta juntas | rodar 80 processos contra um banco local com 100 conexões | conexão que não é devolvida |
| O arquivo enorme | enviar uma imagem dez vezes maior | duração e memória que ninguém tinha previsto |

O segundo é o que quase ninguém escreve, porque a ferramenta de teste reinicia tudo a cada vez, por higiene. Aqui a higiene esconde o defeito. O que não dá para testar em casa é a plataforma: a partida real, a guarda e a rede. Para isso existe o primeiro mês em produção, com teto baixo e alguém olhando.

## Quem fica com o que saiu da conta
A escala a zero tira a conta do silêncio de quem usa. O silêncio continua custando a alguém. O fornecedor mantém ambientes meio prontos, e a energia deles existe. Rohan Basu Roy e colegas mostram que o carbono atribuído a uma função muda conforme o método de contar esse tempo parado, e pedem um padrão [@roy2024]. Lemos o resumo. A consequência é direta: "serverless é mais verde" ainda não tem uma medida combinada que o sustente.

Há outra transferência, dentro da empresa. Antes, quem operava máquinas era uma equipe com nome. Com funções, a pessoa que escreve o código passa a responder por tetos, permissões, filas de falha e fatura, muitas vezes sem que ninguém tenha dito isso em voz alta. As entrevistas de Leitner já registravam a queixa sobre ferramentas de teste e implantação [@leitner2019]. "Não há ninguém para operar" foi o motivo da escolha no observatório. A frase honesta é: **quem opera agora é Sandro, em doses menores**. Escreva isso no plano de trabalho dele.

::: limite Quando não usar
**A pessoa espera, e cada milissegundo conta.** Autorização de pagamento é o exemplo da entrevista. Se usar, pague pela reserva e meça a cauda.

**O trabalho é constante e o pico é baixo.** O teorema já respondeu.

**O programa precisa de memória que dure ou de muita conversa entre partes.** É o território das críticas de Hellerstein.

**A equipe não consegue explicar o próprio sistema.** Quarenta funções coladas por eventos escondem o fluxo mais do que um programa só. Considere [aula:monolito] primeiro.
:::

# agora
## Da folha de fotos à banca
Nenhum destes exercícios pede conta em nuvem. Papel, calculadora ou um Python no seu computador resolvem todos.

::: exercicio Conte de novo, com outra guarda
Use as chegadas da folha, minutos 0, 2, 3, 40, 41 e 90. (a) Quantas partidas a frio há com guarda de 5 minutos? E de 45? E de 60? (b) Agora suponha que as fotos dos minutos 40 e 41 chegam **juntas**, no minuto 40, e que cada ambiente trata uma por vez. Quantas partidas há com guarda de 15?
:::

::: solucao
(a) As pausas são 2, 1, 37, 1 e 49 minutos, e a primeira foto sempre é fria. Com 5, as pausas de 37 e 49 passam: 3 partidas. Com 45, só a de 49 passa: 2. Com 60, nenhuma: 1. De 5 para 15 não mudou nada, e de 45 para 60 mudou. **O ganho de guardar mais depende de haver pausas naquela faixa.**

(b) Duas fotos juntas pedem dois ambientes, e os dois estão desligados: 2 partidas no minuto 40, mais a do minuto 0 e a do 90. São 4. O total de fotos é o mesmo.
:::

::: exercicio A rotina de meia em meia hora
Uma função de verificação roda a cada 30 minutos. A plataforma guarda por 6. A partida leva 3 segundos, e o trabalho, 1. (a) Que fração da conta de execução é partida? (b) Alguém propõe chamá-la a cada 5 minutos para "manter quente". A conta sobe ou desce? (c) O que você recomenda?
:::

::: solucao
(a) Trinta é maior que 6, então toda chamada é fria. São 3 segundos de 4: **75%**.

(b) Hoje são 48 chamadas por dia, com 4 segundos cada: 192 segundos. A cada 5 minutos são 288 chamadas, quentes, com 1 segundo: 288 segundos. **Sobe 50%.** E há seis vezes mais pedidos a quem ela verifica.

(c) Ninguém espera por essa rotina, então a partida é só custo, e o custo é pequeno. Deixe como está, ou reduza os 3 segundos carregando menos coisas. Aquecer seria pagar mais para melhorar um número que ninguém sente.
:::

::: exercicio O empate na sua região
Use os preços do programa. Um serviço tem média de 1,2 execução ao mesmo tempo e pico de 2. (a) O que custa menos na Virgínia e em São Paulo, pela regra do pico e da média? (b) E se cada execução passa 80% do tempo esperando o banco, e o contêiner consegue aproveitar essa espera por inteiro?
:::

::: solucao
(a) $P/A = 2/1{,}2 \approx 1{,}67$. Na Virgínia o ágio é 2,10, e 1,67 é menor: contêiner. Em São Paulo é 1,22, e 1,67 é maior: função.

(b) Se 80% é espera, um processador ocupado por inteiro serve a $k = 1/0{,}2 = 5$ execuções. O ágio efetivo em São Paulo vira $1{,}22 \times 5 = 6{,}1$. Como 1,67 é menor, o contêiner vence também ali. A palavra "consegue" carrega a conta: um programa que trata um pedido por vez não aproveita espera nenhuma. E o teorema supõe capacidade divisível. Com pico 2 e $k = 5$, um contêiner só bastaria, e o segundo existiria para o caso de queda.
:::

::: exercicio Prove que a reserva pode nunca compensar
Com $r$, $d$ e $o$ da seção sobre reserva, dê a condição para que **nenhuma** ocupação $u \le 1$ torne a reserva mais barata. Confira em São Paulo.
:::

::: solucao
A reserva é mais barata quando $r + du < ou$, isto é, $(o - d)u > r$. Se $o \le d$, o lado esquerdo não é positivo e nunca supera $r > 0$. Se $o > d$, o lado esquerdo cresce com $u$, e o maior valor é em $u = 1$: $o - d$. Então nenhuma ocupação serve exatamente quando $o - d \le r$, ou $r + d \ge o$. Em São Paulo, $0{,}0000066372 + 0{,}0000154867 = 0{,}0000221239$, maior que $0{,}0000166667$. A condição vale, e a reserva só se justifica pela espera que evita.
:::

::: exercicio A fila aguenta a queda?
O observatório recebe 200 fotos por dia, com metade delas entre 6h e 9h. As funções ficam paradas por 14 horas e meia, começando às 5h. A fila guarda por 12 horas. Cada foto leva 2 segundos, e o teto é 80. (a) Quais fotos se perdem? (b) Quanto leva para esvaziar? (c) O que muda no projeto?
:::

::: solucao
(a) A volta é às 19h30. Uma foto enviada antes das 7h30 já passou de 12 horas na fila e sumiu. Se as 100 fotos da manhã chegam por igual entre 6h e 9h, perdem-se as de 6h a 7h30: cerca de 50, mais as poucas entre 5h e 6h. São as de Iracema, que envia cedo.

(b) Restam no máximo 150 fotos, que cabem em duas rodadas de 80: **4 segundos**, mais as partidas. O gargalo era guardar, e não processar.

(c) Aumentar o tempo de guarda da fila, que custa quase nada nesse volume, e avisar quando a foto mais antiga passar de uma hora. O segundo item é o que faz alguém descobrir por volta das 7h, e não às 19h30.
:::

::: exercicio Desenhe o círculo
Uma função é acionada por arquivos na pasta "fotos". Ela grava a miniatura na pasta "fotos", um registro na pasta "logs" e, se houver erro, a foto original na pasta "fotos" de novo. Quais círculos existem? Qual deles um teste com uma foto boa **não** mostra?
:::

::: solucao
Há dois. O da miniatura aparece em qualquer teste. O do erro só aparece quando uma foto falha, e então repete para sempre, ou até a proteção da plataforma cortar. A pasta "logs" não aciona nada. O segundo círculo é o perigoso: passa em todos os testes de caminho feliz e estreia em produção, com a primeira foto corrompida. Conserto: miniaturas em outra pasta, e falhas em uma fila separada com dono, como em [aula:dlq].
:::

## Questão de qualificação: o laudo que não pode esperar
::: exercicio A cooperativa de laboratórios Serra Clara
Uma cooperativa fictícia reúne 14 laboratórios. Um sistema recebe imagens de exames, extrai medidas e devolve um pré-laudo. Hoje roda em contêineres sempre ligados, em São Paulo. A diretoria financeira quer "ir para serverless e pagar só o que usar". Dados do último trimestre, inventados:

| Fato | Valor |
|---|---|
| Imagens por mês | 90 mil |
| Tempo de processamento | 12 segundos, 9 deles de cálculo |
| Execuções ao mesmo tempo, média e pico | 0,4 e 22 |
| Memória por execução | 3,5 GB |
| Partida a frio medida em teste | 11 segundos na mediana, 38 no pior de cada cem |
| Exames marcados como urgentes | 4%; prometidos em 60 segundos |
| Conexões que o banco aceita | 60, com 35 usadas por outros sistemas |
| Quedas do fornecedor no ano, na região | 2, a maior de 6 horas |
| Pessoas que cuidam da operação | meia jornada de uma |

A coordenação médica teme a partida a frio. A equipe técnica teme "ficar presa". A financeira cita uma empresa que economizou 95%. Dê uma recomendação em até uma página e meia, com o que faltou medir.
:::

::: solucao
**Mais de uma resposta se defende.** O que separa uma resposta forte é usar os números certos para cada medo.

*Confira a tabela primeiro.* Noventa mil imagens de 12 segundos são 1,08 milhão de segundos. Um mês de 30 dias tem 2,592 milhões. A média é $1{,}08/2{,}592 \approx 0{,}42$. A tabela é coerente.

*O preço.* $P/A = 22/0{,}4 = 55$. O ágio em São Paulo é 1,22 para execuções que usam o processador. Mesmo com espera de 25%, que daria $k \approx 1{,}33$ e ágio perto de 1,6, o pico é muito maior. **A função ganha com folga**, se os contêineres atuais estiverem dimensionados para o pico. Se já crescem e encolhem, a folga é menor, e a resposta precisa perguntar isso.

*O medo da coordenação.* Um exame urgente frio leva, no pior de cada cem, $38 + 12 = 50$ segundos. Cabe em 60, com 10 de margem, **se não houver fila**. A fila é o problema real: o banco tem 25 conexões livres e o pico é 22. Cabem, por três. Um teto de 20 protege o banco e cria espera no pico, e os urgentes esperam junto com os outros.

*Uma recomendação defensável.* Funções para os 96% comuns, com fila e teto de 15. Para os urgentes, entrada separada, teto próprio de 5 e um ou dois ambientes reservados, assumidos como gasto, porque em São Paulo a reserva não se paga. Guarda da fila de pelo menos 24 horas. Plano manual para urgentes durante uma queda, porque 6 horas não cabem em 60 segundos em desenho nenhum que dependa da mesma região.

*Outra, também defensável.* Manter dois contêineres ligados para urgentes e para a carga comum, e usar funções só no que passar disso. Custa mais no silêncio e conserva um caminho que não depende de ligar nada em um dia ruim.

*O que não se sustenta.* Citar os 95% de economia como previsão: aquele caso tinha picos de 70 vezes e outra carga. Recusar por "ficar preso" sem dizer a quais serviços: o cálculo das medidas é um programa da cooperativa e sai junto. Prometer 60 segundos sem separar os urgentes.

*O que faltou medir.* Quanto custa hoje, incluindo a meia jornada. Se os contêineres atuais escalam. Quantos urgentes chegam no mesmo minuto do pico. O que ocupa os 11 segundos da partida. Se imagem de exame pode sair da infraestrutura atual, pergunta para quem responde pela proteção de dados.

**Critérios de correção (10 pontos).** Compara pico e média com o ágio da região: 2. Separa urgentes de comuns com teto próprio: 2. Soma partida e trabalho contra a promessa e trata a fila como risco: 2. Respeita as 25 conexões: 1. Diz o que acontece na queda: 1. Lista o que faltou medir e o que mudaria a decisão: 2. Resposta que só discute "gosto ou não gosto de serverless" fica em até 3.
:::

## Um roteiro de pesquisa que cabe em um semestre
**Pergunta.** A planilha que justificou a adoção de funções acertou a fatura um ano depois?

**Por que vale.** Os casos publicados são contados por quem adotou ou por quem saiu. Não encontramos, nesta busca, um estudo que compare a previsão com a conta em várias organizações.

**Método.** Procurar de 8 a 12 organizações, com pelo menos três públicas, que tenham o documento de decisão e a fatura de 12 meses. Para cada uma, registrar o pico, a média, a duração e o preço supostos, e os medidos. Refazer a previsão com os valores medidos, um por vez, para achar qual suposição mais errou.

**Medidas.** Razão entre conta real e prevista. Parcela da fatura que vem de execução, de pedidos, de registros e de rede. Horas de pessoas declaradas antes e depois.

**Ameaças.** Quem aceita participar tende a ter uma história boa. O sistema mudou no meio do ano. Horas de gente são lembradas, e não medidas. O preço mudou, e é preciso refazer a conta com o da época.

# lembrar
## Sete anos depois, conferindo as apostas de Berkeley
Os dois grupos de 2019 fizeram apostas. Dá para conferir algumas com o que esta aula leu.

| Aposta | O que se vê no fim de 2026 |
|---|---|
| A computação serverless será o padrão da nuvem [@jonas2019, p. 22] | Não aparece nos dados daqui: em uma plataforma, pelo menos metade dos programas mantém algo ligado |
| Quase todo programa custará o mesmo ou menos [@jonas2019, p. 22] | Depende da região e do pico, como o teorema mostrou |
| O tempo curto e a memória pequena limitam demais [@hellerstein2019, p. 3-4] | Os tetos subiram; a distância entre função e dado continua no desenho |
| O caminho leva aos serviços do fornecedor [@hellerstein2019, p. 3-4] | Sim: só 12% das aplicações estudadas não usavam nenhum |

A leitura da coluna da direita é da aula, e cada linha se apoia em uma ou duas fontes. Ela aponta uma tendência: as fronteiras se mexeram. O grupo de Berlim fala em "Serverless 2.0", com contêineres que vivem dias, atendem muitos pedidos juntos e só usam a plataforma pela implantação simples e pela capacidade de crescer [@akbari2026, p. 10]. As páginas de preço e de cotas da AWS já separam as funções comuns de outras que rodam em máquinas da própria conta ou atendem páginas web [@lambdacotas; @lambdapreco].

Quem decide hoje não escolhe mais entre "função" e "servidor". Escolhe um ponto em uma régua, e as três promessas do começo da aula são as marcas dela.

## A ficha de uma função, para usar na segunda-feira
Escolha a função que mais preocupa e preencha com quem escreveu e com quem paga. Uma linha vazia é o assunto da conversa.

| Campo | Exemplo do observatório |
|---|---|
| Quem espera na outra ponta? | Voluntária, sem pressa |
| Pico dividido pela média | Mais de 50; medido por hora, em um mês |
| Ágio na nossa região, e data do preço | 1,22 em São Paulo; lista de 10/12/2026 |
| Partida a frio **desta** função | Cerca de metade das fotos; 4 segundos |
| Teto de execuções, e o que ele protege | 80; o banco, que aceita 100 |
| Gasto máximo por dia com esse teto | Cerca de 115 dólares |
| Tamanho máximo do que entra | 15 MB; recusado antes de a função ligar |
| A fila guarda por quanto tempo? | 4 dias; a maior queda que vimos durou 14 horas |
| Entrada e saída em lugares diferentes? | Sim, duas pastas |
| Falhou três vezes: para onde vai, e quem olha? | Fila separada; Sandro, às segundas |
| O que roda no computador, sem nuvem | A regra que reconhece a ave |
| Até quando a linguagem tem suporte | Data na página do fornecedor; lembrete seis meses antes |

A ficha não foi testada em um estudo. Cada linha responde a uma falha que esta aula contou. Os valores são do observatório fictício, menos o preço e a duração da queda.

## Três sinais de que a escolha envelheceu
- **Alguém criou uma rotina para manter a função quente.** A espera virou problema, e a equipe está pagando por baixo do pano. Compare com a reserva, às claras.
- **O teto subiu três vezes no ano sem uma conta nova.** O pico virou rotina, e a média se aproximou dele. Refaça a divisão.
- **A função só funciona junto com outras quatro.** Elas nunca escalam separadas nem mudam separadas. São um programa só, pago em cinco partidas.

## Mudar de ponto na régua sem reescrever tudo
Se a conta virou, o caminho mais curto passa pela separação entre a regra e a emenda.

1. **Isole a regra.** O programa que reconhece a ave não importa nada do fornecedor. Teste no computador.
2. **Escreva a segunda emenda.** Dez linhas que leem da mesma fila dentro de um contêiner.
3. **Rode as duas com a mesma fila** por uma semana, com a gravação repetível de [aula:idem]. A que terminar primeiro grava.
4. **Compare com a fatura, e não com a planilha.**
5. **Deixe a função pronta e parada.** Ela não custa execução enquanto dorme, e é a volta mais barata que existe.

O quinto passo é o que a Unkey fez sem planejar. A escala a zero é um bom lugar para guardar um plano B.

## Problemas em aberto
::: aberto Quanto tempo guardar, de verdade
Dhanda mostra que as regras de guarda foram comparadas com premissas que não batem com a plataforma que ele observou [@dhanda2026]. *Pergunta:* as regras continuam melhores quando o simulador é calibrado, em outros fornecedores? *Dado:* o registro da IBM, que tem horários em detalhe. *Ameaça:* o registro que falta é justamente o de partidas a frio, que só o fornecedor vê.
:::

::: aberto Prever a conta antes de publicar
Leonardo Rebouças de Carvalho, em tese de 2026 na UnB, treinou redes neurais para prever tempo e custo de funções em vários fornecedores. Ele mostra que a concorrência e as particularidades de cada casa mudam muito o resultado [@carvalho2026, p. 146]. *Pergunta:* a previsão se mantém seis meses depois, quando a casa muda por dentro sem avisar? *Ameaça:* o modelo aprende o comportamento de um período, e o período passa.
:::

::: aberto A quem pertence o carbono do silêncio
Roy e colegas pedem um método comum para atribuir a energia do tempo de guarda [@roy2024]. *Pergunta:* a função pouco usada deveria carregar o custo de estar pronta, ou ele é da plataforma? A resposta não é técnica. Ela decide quem tem incentivo para mudar.
:::

## O que faria esta aula mudar de ideia
A aula defende que a escolha sai de uma razão, pico sobre média, corrigida pela espera e pelas horas de gente. Dois resultados a derrubariam. O primeiro: organizações cujas faturas reais fugissem dessa conta de modo sistemático, porque registros, rede e serviços em volta dominam a execução. É plausível, e os casos do vídeo e da Unkey apontam para lá. O segundo: medidas mostrando que as horas de gente não caem, só mudam de equipe. Nos dois casos, a pergunta "função ou contêiner?" seria a pergunta errada, e a certa seria **quantas peças o sistema tem**.
