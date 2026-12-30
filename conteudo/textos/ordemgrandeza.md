# ideia
## Uma estimativa é um modelo pequeno com erro declarado
A conta de guardanapo parece um atalho para quem não tem tempo. Na literatura ela é tratada como outra coisa: um modelo explícito, com poucas variáveis, em que cada número pode ser contestado. A tese de Praveen Paritosh, defendida na Northwestern em 2007, separa o processo em duas partes que costumam andar misturadas: montar o modelo (quais quantidades se multiplicam ou se somam) e obter um valor para cada quantidade [@paritosh2007, p. 28]. A aritmética vem por último e é a parte menos interessante.

Essa separação muda a forma de discutir uma estimativa em uma reunião. Quando alguém diz "acho que é muito", a pergunta útil é: você discorda do modelo ou de um valor? Faltou uma parcela, ou os 2.000 bytes estão errados?

::: definicao Estimativa de ordem de grandeza
Seja $X$ uma quantidade desconhecida e positiva. Uma estimativa é um par $(m, f)$ com $m > 0$ e $f > 1$, lido assim: "acredito, com 90% de confiança, que $X$ está entre $m/f$ e $m \cdot f$". O número $m$ é o valor central e $f$ é o **fator de erro**. Dizer que $X$ foi estimado "em uma ordem de grandeza" corresponde a $f = 10$.
:::

A definição usa um fator, e não uma soma, por um motivo prático. O erro de quem estima costuma ser proporcional: quem chuta o tamanho de um registro erra "pela metade" ou "pelo dobro", raramente "por 300 bytes para qualquer tamanho". Em escala logarítmica, o fator vira distância: $m/f$ e $m \cdot f$ ficam igualmente longe de $m$.

$$ \left| \ln X - \ln m \right| \le \ln f $$

A definição é desta aula. Ela junta duas ideias que existem separadas: o intervalo de 90% da pesquisa sobre julgamento e a escala de razões usada em estimativas físicas.

## Autores discordam sobre quanta precisão pedir
A expressão "ordem de grandeza" é usada com rigores diferentes, e vale saber com quem você está falando.

| Fonte | O que conta como boa resposta |
|---|---|
| Competição escolar canadense usada por Paritosh | acertar o expoente de 10, com pontos parciais para quem chega perto [@paritosh2007, p. 109] |
| Paritosh, sobre as colunas de física e de geologia | ficar dentro de um fator de 2, mais fino que a ordem de grandeza [@paritosh2007, p. 28] |
| Livro de confiabilidade do Google | mostrar premissas e raciocínio sólidos; o valor final importa menos [@google2018] |
| Guia internacional de metrologia | dar o valor com a incerteza-padrão, esta com no máximo dois algarismos na maioria dos casos [@jcgm2008, 7.2.6] |

Os quatro têm razão em contextos diferentes. O expoente serve para decidir se um problema existe. O fator de 2 serve para escolher entre produtos. O raciocínio serve para uma equipe revisar o desenho junto. A incerteza formal serve quando o número vai ser usado por alguém que não participou da conta. O erro de método é misturar: tirar um expoente de cabeça e depois comprar discos como se ele fosse uma medição.

## De Fermi às regras de bolso dos bancos de dados
O nome mais ligado a esse tipo de pergunta é o do físico Enrico Fermi, e o exemplo mais repetido é quantos afinadores de piano existem em Chicago. Uma dissertação brasileira de 2023, da Universidade Regional de Blumenau, refaz a conta passo a passo e chega a 225 afinadores; a fonte que ela usa informa cerca de 290 [@santosjunior2023, p. 23-24]. O fator de erro é $290/225 \approx \text{1,3}$, obtido com seis suposições grosseiras. Guarde esse caso: mais adiante a aula explica por que seis chutes ruins podem dar um produto bom, e quando isso deixa de acontecer.

Em computação, a tradição tomou outra forma. Em vez de resolver cada pergunta do zero, pesquisadores de bancos de dados publicaram **regras de bolso**: razões estáveis entre capacidade, velocidade e preço. O relatório de Jim Gray e Prashant Shenoy, de 2000, numera mais de vinte dessas regras e avisa logo na introdução que muitas são folclore e precisam ser reavaliadas com frequência [@gray2000, p. 1]. Uma palestra muito citada de Jeff Dean, engenheiro do Google, fez o mesmo papel para sistemas distribuídos: uma tabela de latências, do acesso ao cache do processador à volta ao mundo, seguida de contas curtas para comparar desenhos antes de escrever código [@dean].

As duas tradições se completam. A de Fermi ensina a decompor. A de Gray e Dean fornece os números que entram na decomposição e lembra que eles envelhecem.

## Sete maneiras de chegar a um número que ninguém informou
Decompor é o conselho; falta dizer *como*. Paritosh propõe sete caminhos, que ele chama de heurísticas [@paritosh2007, p. 1]. A coluna da direita é tradução desta aula para sistemas, com números inventados.

| Caminho | Pergunta que ele faz | Exemplo em sistemas |
|---|---|---|
| Partes | de que pedaços isto é feito? | registro = campos + índice + cabeçalho da página |
| Analogia | com o que já medido isto se parece? | o serviço de boletos grava 1.800 bytes por item |
| Classe | que valor vale para todo o tipo? | log em texto costuma ocupar mais que o formato binário |
| Densidade | qual é a taxa por unidade? | 0,3 comprovante por cliente por dia |
| Leis do domínio | que fórmula liga as quantidades? | banda = taxa × tamanho × 8 |
| Equilíbrio | o que entra iguala o que sai? | gravado por dia = apagado por dia, depois da retenção |
| Mudança de escala | o que um caso menor diz sobre o maior? | uma tabela com 1 milhão de linhas ocupa 4 GB |

A lista serve quando você trava. Se não sabe o tamanho do registro pelas partes, tente a analogia; se não há serviço parecido, tente a escala. Serve também para conferir: dois caminhos diferentes até o mesmo número são melhores que o mesmo caminho percorrido duas vezes.

## O que não é estimativa de ordem de grandeza
Três vizinhos são confundidos com ela.

- **Previsão** diz o que vai acontecer com a demanda. A estimativa diz o que decorre *se* a demanda for aquela. Um erro de previsão não se corrige refazendo a multiplicação.
- **Medição de capacidade** observa um sistema que existe. A estimativa serve antes de ele existir, ou para saber qual medição vale a pena.
- **Estimativa de esforço**, em dias ou pontos, trata de trabalho humano, com compromisso e negociação no meio. O nível 18 cuida dela.

# imagine
## A panela acerta na decisão e esconde a forma do erro
A cozinheira escolhe entre duas panelas. A imagem acerta no essencial: a qualidade da conta se mede pela decisão que ela sustenta. Com a panela da escola em 40 quilos, errar entre 22 e 28 não muda nada.

A imagem engana em um ponto. O arroz é um produto de dois fatores, pessoas e punhado, e a cozinheira conhece bem os dois. Um sistema costuma ter de quatro a oito fatores, e alguns nunca foram vistos por quem estima. O erro de cada um se multiplica com o dos outros. Ela também esconde o tempo: o arroz acaba no fim do almoço, enquanto o comprovante fica guardado por cinco anos e se soma ao de amanhã.

# preveja
## A intuição falha mais no intervalo do que no valor
Quando a aula pergunta qual recurso pede mais atenção, muita gente responde "os pedidos por segundo". Não conheço um estudo que tenha medido esse erro específico, então trate a frase como observação da aula. O que a pesquisa mediu bem é outro erro, que atinge também os experientes: **dar um intervalo estreito demais**.

Craig McKenzie, Michael Liersch e Ilan Yaniv pediram intervalos de 90% de confiança a 43 profissionais de tecnologia da informação e a 92 estudantes. As perguntas eram sobre a indústria de TI e sobre a universidade dos estudantes, de modo que cada grupo era especialista em um tema e novato no outro. Os intervalos deveriam conter o valor verdadeiro em 90% das vezes. Contiveram em 41% nas perguntas de porcentagem e em 39% nas de quantidade [@mckenzie2008, p. 184].

O resultado sobre especialistas é o mais útil para quem projeta sistemas. Eles chegaram mais perto do valor certo, mas também deram intervalos mais estreitos, e um efeito cancelou o outro na taxa de acerto [@mckenzie2008, p. 179]. A experiência melhorou o centro e não melhorou a honestidade da faixa. O estudo tem limites claros: perguntas de conhecimento geral sobre um setor, participantes voluntários e um só grupo de profissionais. Ele não mediu estimativas de capacidade.

::: exemplo Quanto alargar um intervalo que acerta 40%
Suponha que seus erros, em escala logarítmica, sigam uma curva normal centrada no valor certo. Você declara um fator $f = 2$ com 90% de confiança, mas acerta em 40% das vezes. O intervalo de 90% de uma normal vai até 1,645 desvio-padrão, e o de 40% vai até 0,524. Logo, seu desvio real é $\text{1,645} / \text{0,524} \approx \text{3,14}$ vezes o que você imaginava. O fator honesto é $2^{\text{3,14}} \approx \text{8,8}$.

"Erro no máximo pelo dobro" vira, com essa taxa de acerto, "erro por quase nove vezes". A conta é da aula e depende da suposição de normalidade; a taxa de 40% é a ordem do que o estudo observou.
:::

## Decompor ajuda quando a resposta direta é muito incerta
Quebrar a pergunta em partes é o conselho universal, e ele também foi testado. Donald MacGregor e J. Scott Armstrong fizeram experimentos com 280 pessoas e compararam o palpite direto com a multiplicação de partes. A decomposição melhorou a precisão quando a quantidade era extrema e muito incerta. Nos outros casos, muitas vezes piorou [@macgregor1994].

A explicação cabe em uma desigualdade, provada na parte das linhas de código. Por ora, a consequência: se você já sabe por medição que um comprovante tem 2.000 bytes, não o decomponha em campos para "estimar melhor". Você trocaria uma quantidade conhecida por várias desconhecidas.

## A familiaridade com a unidade decide o tamanho do erro
Paritosh relata um experimento da tese de Benjamin Linder com estudantes do último ano de engenharia mecânica. Ao estimar as dimensões de uma barra de alumínio, todos acertaram a ordem de grandeza. Ao estimar a energia guardada em uma bateria de 9 volts, mais de 90% erraram a ordem de grandeza, e as respostas se espalharam por nove ordens, já sem os valores mais extremos [@paritosh2007, p. 138].

As mesmas pessoas, a mesma formação, resultados opostos. Comprimento é algo que se vê todo dia; energia em joules, não. Para quem projeta software, a tradução é direta: você tem intuição de quantas pessoas usam o serviço, e provavelmente não tem de quantos bytes ocupa um registro com índices. **Desconfie primeiro da grandeza que você nunca viu em um painel.**

## Modelos de linguagem repetem o mesmo vício
Muita gente hoje pede a conta a um modelo de linguagem. Em 2021, um grupo do Allen Institute reuniu mil problemas de Fermi reais e mostrou que os modelos da época, mesmo ajustados para a tarefa, erravam em média por duas ordens de grandeza [@kalyan2021]. Os modelos melhoraram muito desde então no valor central. No intervalo, um estudo de 2025 encontrou um padrão parecido com o humano: intervalos declarados com 99% de confiança continham a resposta em cerca de 65% das vezes, em média [@epstein2025, p. 1]. O teste usou modelos pequenos e perguntas de olimpíada, em que a resposta é um expoente. Não dá para estender o número a qualquer modelo, mas dá para tirar a regra de uso: peça as premissas e recalcule a faixa você mesma.

# rodar
## O erro de um produto cresce com a raiz da soma dos quadrados
O programa da aula multiplica valores únicos. O que acontece quando cada fator é uma faixa? Há uma resposta fechada, e ela é a ferramenta mais valiosa desta aula.

::: teorema Fator de erro de um produto
Sejam $X_1, \dots, X_n$ quantidades positivas e independentes, em que $\ln X_i$ segue uma normal com mediana $\ln m_i$, e em que o intervalo de 90% de $X_i$ é $[m_i / f_i,\; m_i f_i]$. Então $P = X_1 X_2 \cdots X_n$ tem mediana $m = m_1 \cdots m_n$ e intervalo de 90% igual a $[m/F,\; mF]$, com
$$ \ln F = \sqrt{(\ln f_1)^2 + \cdots + (\ln f_n)^2} $$
:::
::: demonstracao
O logaritmo do produto é a soma $\ln P = \sum \ln X_i$. A soma de normais independentes é normal, com média igual à soma das médias, $\sum \ln m_i = \ln m$, e variância igual à soma das variâncias. Seja $z = \text{1,645}$ o ponto que deixa 5% em cada cauda da normal padrão. O intervalo de 90% de $\ln X_i$ tem meia largura $z s_i = \ln f_i$, logo $s_i = \ln f_i / z$. A variância de $\ln P$ é $\sum (\ln f_i)^2 / z^2$, e a meia largura do seu intervalo de 90% é $z$ vezes a raiz disso, ou seja, $\sqrt{\sum (\ln f_i)^2} = \ln F$. Como a exponencial é crescente, os limites de $\ln P$ viram os limites de $P$. A mediana também passa pela exponencial sem mudar de posição. $\blacksquare$
:::

O guia internacional de incerteza chega à mesma soma de quadrados por outro caminho, com variâncias relativas e uma aproximação de primeira ordem, e observa que o logaritmo torna a relação exatamente linear [@jcgm2008, 5.1.6]. A versão com normais no logaritmo vale para fatores grandes, que é o nosso caso.

A consequência surpreende. Quatro fatores, cada um com erro de até 2 vezes, não dão um erro de 16. Dão $2^{\sqrt{4}} = 4$. Alguns erros vão para cima, outros para baixo, e parte se cancela. É por isso que a conta dos afinadores funcionou.

## Refaça a conta do banco com faixas
As faixas abaixo são inventadas para a aula, como o resto do caso. Duas quantidades novas entram: o fator de cópias, que na prática passa um pouco de 3, e a sobra de espaço que todo banco de dados ocupa além do dado.

```python rodar
from math import exp, log
from random import Random

faixas = {
    "por dia": (6e6, 11e6),
    "bytes": (1_000, 6_000),
    "cópias": (3.0, 3.6),
    "sobra": (1.1, 2.0),
}
Z = 1.645
sorteio = Random(7)


def sortear(baixo, alto):
    centro = (log(baixo) + log(alto)) / 2
    desvio = (log(alto) - log(baixo)) / (2 * Z)
    return exp(sorteio.gauss(centro, desvio))


def simular(vezes):
    totais = []
    for _ in range(vezes):
        produto = 5 * 365 / 1e12
        for baixo, alto in faixas.values():
            produto *= sortear(baixo, alto)
        totais.append(produto)
    return sorted(totais)


totais = simular(100_000)
print(f"mediana {totais[50_000]:.0f} TB")
print(f"90% entre {totais[5_000]:.0f} e {totais[95_000]:.0f} TB")

quadrados = {n: (log(b / a) / 2) ** 2 for n, (a, b) in faixas.items()}
print(f"fator pela fórmula: {exp(sum(quadrados.values()) ** 0.5):.2f}")
for nome, q in quadrados.items():
    print(f"{nome}: {q / sum(quadrados.values()):.0%} da incerteza")
```

A fórmula prevê mediana de 177 TB e fator de 2,71, isto é, de 65 a 479 TB. O sorteio repete isso com pequenas diferenças de amostragem.

Três leituras saem daqui.

1. **O valor central dobrou** em relação aos 87,6 TB da primeira conta. Parte vem do centro da faixa de tamanho, que é 2.449 e não 2.000. O resto vem das sobras que a conta curta deixou de fora. Um valor único bem multiplicado continua errado se faltar um fator.
2. **Multiplicar todos os piores casos exagera.** O produto dos mínimos dá 36 TB e o dos máximos dá 867 TB. Esse intervalo cobre muito mais que 90%, porque exige que tudo dê errado ao mesmo tempo.
3. **O tamanho do registro responde por 81% da incerteza.** Se você tiver uma hora para melhorar a estimativa, gaste-a medindo bytes. Refinar o número de cópias, que responde por menos de 1%, não muda nada.

## Duas estimativas independentes valem mais que uma refinada
Suponha que alguém carregue uma amostra em um banco de teste e meça 3.000 bytes por comprovante, já com índices e sobra. Multiplicando por 14,6 bilhões de comprovantes e 3 cópias, dá 131 TB, com fator de erro que a pessoa avalia em 1,5. Você já tinha 177 TB com fator 2,71. Qual usar?

::: teorema Combinação de estimativas
Sejam $(m_1, f_1)$ e $(m_2, f_2)$ duas estimativas da mesma quantidade, com erros em logaritmo independentes, normais e centrados em zero. Entre as médias ponderadas dos logaritmos, a de menor variância usa pesos proporcionais a $1/(\ln f_i)^2$, e o seu fator de erro $F$ satisfaz
$$ \frac{1}{(\ln F)^2} = \frac{1}{(\ln f_1)^2} + \frac{1}{(\ln f_2)^2} $$
:::
::: demonstracao
Seja $v_i$ a variância do erro de $\ln m_i$, proporcional a $(\ln f_i)^2$. A média com pesos $w$ e $1-w$ tem variância $V(w) = w^2 v_1 + (1-w)^2 v_2$. A derivada é $2 w v_1 - 2(1-w) v_2$, que se anula em $w = v_2/(v_1+v_2)$, isto é, $w$ proporcional a $1/v_1$. A segunda derivada, $2(v_1+v_2)$, é positiva, logo é um mínimo. Substituindo, $V = v_1 v_2 / (v_1 + v_2)$, ou $1/V = 1/v_1 + 1/v_2$. $\blacksquare$
:::

No caso, a combinação dá 137 TB com fator 1,46. A estimativa melhor pesa seis vezes mais, e a pior ainda ajuda um pouco.

Antes de combinar, confira se as duas se contradizem. A distância entre elas é $\ln(177/131) \approx \text{0,30}$. O esperado, se ambas forem honestas, fica dentro de $\sqrt{(\ln \text{2,71})^2 + (\ln \text{1,5})^2} \approx \text{1,08}$ em 90% das vezes. Elas concordam. Se a diferença passasse disso, tirar a média seria o erro: haveria um fator esquecido ou uma unidade trocada em um dos lados, e a discrepância seria a informação mais valiosa da reunião.

## O pico depende do tamanho da janela
A aula multiplica a média por 5 e segue. De onde sai um número desses? O pico não é uma propriedade só do serviço: é do serviço **e da janela em que se mede**.

O experimento cria um dia com uma curva de uso inventada, mais fraca de madrugada e mais forte ao meio-dia, e distribui os pedidos ao acaso dentro de cada hora. Depois mede o maior valor por segundo, por minuto e por hora, sempre dividido pela média.

```python rodar
from random import Random

curva = [1, 1, 1, 1, 1, 2, 4, 6, 8, 9, 10, 11, 12, 11, 10, 9, 9, 10, 10, 8, 6, 4, 3, 2]
sorteio = Random(11)


def simular_dia(media):
    segundos = [0] * 86_400
    for hora, peso in enumerate(curva):
        for _ in range(round(media * 86_400 * peso / sum(curva))):
            segundos[hora * 3600 + sorteio.randrange(3600)] += 1
    return segundos


def pico(dia, janela):
    return max(sum(dia[i : i + janela]) for i in range(0, 86_400, janela)) / janela


for media in (1, 10):
    dia = simular_dia(media)
    for nome, janela in (("segundo", 1), ("minuto", 60), ("hora", 3600)):
        print(f"média {media:>2}/s, pico por {nome}: {pico(dia, janela) / media:.1f} vezes a média")
```

Com a mesma curva, o serviço de 1 pedido por segundo tem pico de 9 vezes quando se olha segundo a segundo e de 1,9 quando se olha hora a hora. O serviço dez vezes maior tem pico de 3,6 por segundo. A hora cheia é igual nos dois; muda o ruído. Em chegadas independentes, o desvio-padrão da contagem em uma janela que espera $\mu$ pedidos é $\sqrt{\mu}$, e o desvio relativo é $1/\sqrt{\mu}$. Com 463 por segundo ele fica perto de 5%. Com 5 por segundo, perto de 45%.

```svg alt="Barras com o pico dividido pela média em três janelas. Para média de 1 pedido por segundo: 9,0 por segundo, 2,5 por minuto e 1,9 por hora. Para média de 10: 3,6, 2,1 e 1,9." legenda="Leia da esquerda para a direita, da janela curta para a longa. As barras azuis são o serviço pequeno e as amarelas, o serviço dez vezes maior. Na janela de uma hora os dois empatam: sobra a curva do dia."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M30 200H385" stroke="#94a3b8" stroke-width="2" fill="none"/><rect x="45" y="47" width="40" height="153" rx="3" fill="#6aaeff"/><rect x="90" y="139" width="40" height="61" rx="3" fill="#facc15"/><rect x="165" y="157" width="40" height="43" rx="3" fill="#6aaeff"/><rect x="210" y="164" width="40" height="36" rx="3" fill="#facc15"/><rect x="285" y="168" width="40" height="32" rx="3" fill="#6aaeff"/><rect x="330" y="168" width="40" height="32" rx="3" fill="#facc15"/><g font-size="16" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="65" y="40">9,0</text><text x="110" y="132">3,6</text><text x="185" y="150">2,5</text><text x="230" y="157">2,1</text><text x="305" y="161">1,9</text><text x="350" y="161">1,9</text></g><g font-size="15" fill="#a9b7c6" text-anchor="middle"><text x="87" y="222">segundo</text><text x="207" y="222">minuto</text><text x="327" y="222">hora</text></g><rect x="165" y="16" width="14" height="14" fill="#6aaeff"/><text x="185" y="29" font-size="15" fill="#e6edf3">média 1 por segundo</text><rect x="165" y="40" width="14" height="14" fill="#facc15"/><text x="185" y="53" font-size="15" fill="#e6edf3">média 10 por segundo</text><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">pico dividido pela média</text></svg>
```

O sorteio supõe pedidos independentes, e a vida real é pior. No estudo de 153 grupos de servidores de cache do Twitter, a taxa seguia o ritmo do dia, mas saltos repentinos também eram muito comuns, causados por novas tentativas de clientes, eventos externos, varreduras e tarefas periódicas [@yang2020, p. 194]. Por outro lado, o ritmo do dia pode ser mais suave do que se imagina: na plataforma de funções da Azure, cerca de metade das chamadas formava uma base constante, sem variação diária [@shahrad2020, p. 208].

A regra prática que tiro disso: declare o pico junto com a janela. "Cinco vezes a média, por segundo" é uma premissa que se pode conferir. "Pico de cinco vezes" não é.

## Tempos em fila se somam; tempos em paralelo seguem o mais lento
A mesma técnica compara desenhos pelo tempo de resposta, com outra aritmética. Dean usa o exemplo de uma página de resultados com 30 miniaturas, geradas a partir de imagens de 256 KB guardadas em disco. Cada leitura custa 10 ms para posicionar o disco, mais a transferência a 30 MB/s [@dean].

- **Ler uma depois da outra:** $30 \times 10 + 30 \times 256/30 \approx 560$ ms.
- **Ler todas ao mesmo tempo, em discos diferentes:** $10 + 256/30 \approx 18$ ms.

A diferença de trinta vezes apareceu antes de existir uma linha de código. O próprio slide avisa que a segunda conta ignora a variação e que o valor real ficaria mais perto de 30 a 60 ms. O motivo é o tema da aula sobre a cauda: em paralelo, quem manda é a leitura mais lenta das trinta. Repare também no que a conta não precisou: nenhum produto, nenhuma marca, nenhuma versão.

# linhas
## Linha 6: 86.400 quase é 100.000
Um dia tem 86.400 segundos. Trocar por 100.000 facilita a divisão de cabeça e erra 13,6% para baixo na taxa. Dentro de uma estimativa com fator 2,7, esse erro some. O livro do Google faz a troca contrária: mantém $\text{8,64} \times 10^4$ e escreve tudo em notação científica, para que as unidades apareçam na conta e não se percam [@google2018]. As duas escolhas são defensáveis. A que não é: arredondar três fatores para o mesmo lado e chamar o resultado de conservador sem avisar.

## Linha 8: o disco é uma taxa vezes um tempo
A linha 8 multiplica cinco números. Agrupados, eles contam uma história mais curta:

$$ D = \underbrace{\lambda}_{\text{chegada}} \times \underbrace{R}_{\text{tempo guardado}} \times \underbrace{b\,c}_{\text{bytes por item}} $$

O produto $\lambda R$ é a quantidade de comprovantes guardados ao mesmo tempo: $8 \text{ milhões} \times 1.825 = \text{14,6}$ bilhões. É uma taxa de chegada multiplicada pelo tempo que cada item permanece. A aula seguinte dá nome a essa relação, a lei de Little, e mostra que ela vale para conexões abertas do mesmo jeito que para arquivos guardados.

Disso saem duas consequências que a multiplicação esconde. Primeira: com chegada constante, o disco **para de crescer** depois de cinco anos, quando o que vence iguala o que entra. Quem projeta "17,5 TB por ano para sempre" esqueceu o descarte. Segunda: se o descarte não existir de verdade, $R$ é infinito e não há estado estável. A rotina que apaga faz parte da estimativa.

## O recurso que limita sai de uma razão, e o volume some dela
A aula conclui que o disco decide o desenho e os pedidos não. Esse argumento pode ficar mais forte. Um disco oferece duas coisas em um pacote só: espaço e operações por segundo. Qual das duas acaba primeiro?

::: teorema Densidade de acesso
Considere um conjunto de dados com chegada média $\lambda$, pico $p$, $c$ cópias, $b$ bytes por item, retenção $R$ e uma operação de disco por gravação de cópia. A necessidade de operações por segundo para cada byte guardado é
$$ \frac{\lambda\, p\, c}{\lambda\, R\, b\, c} = \frac{p}{R\, b} $$
Se o disco oferece $q$ operações por segundo por byte, o conjunto é limitado por **espaço** quando $p/(Rb) < q$ e por **acesso** quando $p/(Rb) > q$.
:::
::: demonstracao
O número de discos exigido pelo acesso é $\lambda p c$ dividido pelas operações de um disco. O exigido pelo espaço é $\lambda R b c$ dividido pela capacidade de um disco. A razão entre os dois é $\frac{p}{Rb} \cdot \frac{1}{q}$, em que $q$ é a razão entre operações e capacidade do disco. Ela é maior que 1 exatamente quando $p/(Rb) > q$. $\blacksquare$
:::

O volume $\lambda$ e o número de cópias $c$ **desaparecem**. Um banco dez vezes maior precisa de dez vezes mais discos, mas o recurso que limita é o mesmo. Quem decide é o pico, a retenção e o tamanho do item.

Aplique ao caso. A equipe que construiu o armazenamento morno do Facebook contava com 80 operações por segundo em um disco de 4 TB, para manter a latência baixa, ou 20 por terabyte [@muralidhar2014, p. 385]. O capítulo do Google usa 200 operações para um disco também de 4 TB, ou 50 por terabyte [@google2018]. O arquivo de cinco anos pede

$$ \frac{5}{(1.825 \times 86.400) \times (2 \times 10^{-9}\ \text{TB})} \approx \text{15,9} \text{ operações por segundo por TB} $$

O espaço limita, como a aula diz. Pelo número mais cauteloso, a margem é estreita: 15,9 contra 20. Agora olhe o que a decisão de arquitetura fez. Ela separou os últimos 90 dias. Nesse pedaço a retenção cai para 90 dias e a densidade sobe para **322 operações por segundo por TB**, dezesseis vezes o que aquele disco rígido entrega. A camada recente é limitada por acesso. Ela pede SSD, ou gravação em lotes, embora tenha só 4,3 TB.

```svg alt="Régua em escala logarítmica de operações por segundo por terabyte, de 1 a 1.000. O arquivo de 5 anos está em 16, o limite de um disco rígido em 20 e a camada de 90 dias em 322." legenda="Cada marca maior vale dez vezes a anterior. À esquerda da linha tracejada, o espaço acaba primeiro. À direita, acabam as operações. Separar os 90 dias levou o dado recente para o outro lado."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><rect x="30" y="60" width="150" height="90" fill="#16273d"/><rect x="180" y="60" width="195" height="90" fill="#3a1f2b"/><path d="M30 150H375" stroke="#94a3b8" stroke-width="2"/><path d="M30 145V157M145 145V157M260 145V157M375 145V157" stroke="#94a3b8" stroke-width="2"/><g font-size="15" fill="#a9b7c6" text-anchor="middle"><text x="34" y="175">1</text><text x="145" y="175">10</text><text x="260" y="175">100</text><text x="368" y="175">1.000</text></g><path d="M180 40V150" stroke="#facc15" stroke-width="3" stroke-dasharray="6 5"/><text x="180" y="30" font-size="15" fill="#facc15" text-anchor="middle">disco rígido: 20</text><circle cx="168" cy="150" r="8" fill="#6aaeff"/><circle cx="318" cy="150" r="8" fill="#f472b6"/><text x="160" y="132" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">5 anos: 16</text><text x="318" y="132" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">90 dias: 322</text><text x="40" y="82" font-size="15" fill="#6aaeff">falta espaço</text><text x="278" y="82" font-size="15" fill="#f472b6" text-anchor="middle">faltam operações</text><text x="200" y="208" font-size="15" fill="#a9b7c6" text-anchor="middle">operações por segundo por TB guardado</text></svg>
```

O teorema simplifica: conta uma operação por gravação, ignora leituras e supõe discos do mesmo tipo. Índices aumentam as operações; lotes diminuem. O capítulo do Google mostra os dois lados: 500 mil registros por segundo exigiriam 2.500 discos só para dar conta das gravações, e agrupar dez a dez ainda deixaria algumas centenas [@google2018]. Lá o volume de um dia é de uns 100 TB e o acesso limita. Aqui o volume é parecido, e quem limita é o espaço. O tamanho em terabytes, sozinho, não diz qual dos dois casos é o seu.

## Linha 5: três cópias raramente custam três vezes
A linha 5 supõe que cada byte ocupa três. É o ponto de partida mais comum, e erra para os dois lados.

Para cima: o sistema de fotos do Facebook guardava três cópias sobre discos que já tinham sua própria redundância de 1,2, com fator efetivo de $3 \times \text{1,2} = \text{3,6}$ [@muralidhar2014, p. 388]. Para baixo: em vez de copiar, dá para guardar pedaços de verificação que permitem reconstruir o que se perdeu. O mesmo sistema baixou o fator para 2,8 e depois 2,1 nos dados pouco acessados [@muralidhar2014, p. 383]. No armazenamento da Azure, um código desse tipo chegou a 1,33 com durabilidade calculada maior que a de três cópias [@huang2012].

O preço está na leitura de recuperação. Com cópias, um pedaço perdido se lê inteiro de outro lugar. Com códigos, é preciso ler vários pedaços para refazer um. Por isso a técnica aparece no dado frio. A decisão da aula, de mover o que tem mais de 90 dias, abre essa porta: com fator 1,33 no lugar de 3, os 83,2 TB antigos cairiam para uns 37 TB.

## Quanto comprar não é o mesmo que quanto se espera
Suponha a mediana de 177 TB com fator 2,71. Comprar 177 TB significa ficar sem espaço em metade dos cenários. Quanto pedir depende de quanto custa errar para cada lado.

::: teorema Quantidade que minimiza o custo esperado
Seja $X$ a necessidade, com distribuição contínua $G$. Cada unidade que falta custa $u$, e cada unidade que sobra custa $o$. A quantidade $Q$ que minimiza o custo esperado satisfaz $G(Q) = \dfrac{u}{u + o}$.
:::
::: demonstracao
O custo esperado é $C(Q) = u\, E[(X-Q)^+] + o\, E[(Q-X)^+]$. Aumentar $Q$ um pouco reduz a falta nos cenários em que $X > Q$ e aumenta a sobra nos cenários em que $X \le Q$, logo $C'(Q) = -u\,(1 - G(Q)) + o\, G(Q) = (u+o)\,G(Q) - u$. A derivada é crescente em $Q$, porque $G$ é crescente, então o ponto em que ela se anula é o mínimo. $\blacksquare$
:::

O problema vem da teoria de estoques e foi tratado, entre outros, por Arrow, Harris e Marschak [@arrow1951]. Se faltar espaço custa quatro vezes o que custa sobrar, peça o ponto que cobre 80% dos cenários: 295 TB. Se custa nove vezes, o de 90%: 385 TB. Se dá para comprar mais em uma tarde, como em boa parte dos serviços de nuvem, a falta custa pouco e o pedido inicial encolhe. A mesma estimativa leva a compras diferentes, e a diferença está no custo de errar, não na conta.

## O número dito na audiência perdeu a faixa no caminho
Até aqui, a faixa acompanhou a conta. Fora da sala de quem estima, ela costuma cair, e ninguém precisa mentir para isso. A cena é composta e fictícia, com números inventados.

Um arquivo público vai digitalizar jornais do século XIX. Na audiência que decide a verba, um deputado pergunta quanto espaço isso ocupa. Berenice, a engenheira, responde de cabeça: "são 900 mil páginas, uns 45 megabytes cada, duas cópias. Uns 80 terabytes". Ariovaldo, que dirige o arquivo, repete no microfone: "80 terabytes". Isaura, que monta o orçamento, tem na planilha um campo que aceita um número só. Digita 80. A R$ 1.500 por terabyte, são R$ 120 mil.

Em uma semana, o palpite virou verba, e a verba virou meta. O "uns" ficou na sala.

Berenice refaz a conta com faixas: de 800 mil a 1,05 milhão de páginas, de 25 a 100 MB por página. A mediana dá 92 TB, com fator 2,03, isto é, de 45 a 186. A chance de 80 não ser suficiente é de 62%. A conta dela na audiência estava dentro da faixa. O problema é que ninguém ouviu que havia uma.

### O que cada um tinha em jogo
Ariovaldo esperou quatro anos por aquela audiência. Uma resposta como "entre 45 e 186" poderia soar como falta de preparo, e a verba iria para outro projeto. Ele simplificou para proteger o arquivo.

Isaura presta contas de cada linha. Um intervalo não cabe no sistema dela, e um pedido de reforço em outubro pesa na avaliação da área inteira. Ela precisa de um valor que não volte.

Berenice quis ajudar, e responder na hora parecia ajudar. Agora teme corrigir o próprio chefe. Também sabe que, se ficar calada, a frase de novembro será "a engenharia errou".

### O "mais ou menos" que vira compromisso
Patrícia Matsubara e colegas acompanharam estimativas de prazo em cinco empresas, quatro delas brasileiras, com 38 dias de observação e entrevistas com 12 pessoas. Um líder contou que, se diz ao cliente "em torno de quinze dias", o cliente ouve quinze. Outro percebeu que números redondos despertam a suspeita de folga escondida, e por isso troca 15 por 17 [@matsubara2021, p. 5]. O mesmo estudo mostra uma saída: um líder passou a detalhar os itens da estimativa, e o cliente passou a aceitar melhor os prazos.

Há um aviso no mesmo texto. A busca por um número "defensável" também empurrou quem estimava para valores mais otimistas [@matsubara2021, p. 4 e 5]. São relatos de poucas equipes, sobre prazo e não sobre disco. A ponte é desta aula: **o número viaja melhor quando leva junto as parcelas, e a parcela fraca precisa ir com nome.**

### Três jeitos de corrigir
| Caminho | Ganha | Custa |
|---|---|---|
| Ficar em 80 e pedir reforço se faltar | ninguém se desmente agora | 62% de chance de faltar, no meio da digitalização |
| Pedir 186, o teto da faixa | quase certeza de caber | R$ 279 mil, mais que o dobro, e a confiança de Isaura no próximo pedido |
| Medir 200 páginas antes de assinar | uma faixa menor | dois dias, volumes frágeis manuseados mais uma vez, e uma correção em público |

Eles escolhem a terceira. A amostra dá 68 MB por página, com fator de erro 1,2, porque as folhas mais antigas são maiores do que se pensava. A nova conta é de 125 TB, de 99 a 156. Berenice recomenda 140, que cobre 80% dos cenários: R$ 210 mil.

O preço aparece na reunião seguinte. Ariovaldo precisa dizer "o número que eu dei estava baixo" a quem já tinha feito o elogio público. Dois exemplares raros ficam sem digitalizar neste ano, para caber no reforço. E a amostra poderia ter confirmado os 80: nesse caso, os dois dias pareceriam perdidos.

Isaura também muda uma coisa. A planilha ganha duas colunas ao lado do valor: "de onde veio" e "o que faria mudar". O campo continua aceitando um número só. Agora ele aponta para a conta.

::: exercicio Corrija o número que já saiu
Sua diretora repetiu em público uma estimativa sua, sem a faixa, e o número já está em um documento. Você descobriu que ele provavelmente é baixo. Escreva a mensagem a ela, em até seis frases.
:::
::: solucao
Uma versão: "Ariovaldo, os 80 TB saíram de uma conta minha feita na hora, e eu não disse que havia uma faixa. Refiz com calma: o provável é 92, e pode ir de 45 a 186. O que mais pesa é o tamanho das páginas antigas, que nunca medimos. Proponho medir 200 páginas até quinta, antes de a Isaura fechar o valor. Se você preferir manter 80, a chance de faltar espaço é de cerca de 60%. Posso escrever com você a frase da correção?"

**Correção, de 0 a 5.** Assume a própria parte, sem acusar quem repetiu (1). Dá a faixa e diz qual parcela pesa mais (2). Propõe um passo barato, com data anterior à decisão (1). Diz o que acontece se nada mudar (1). Perde ponto quem esconde a correção em um anexo.
:::

**Um degrau acima.** Uma principal não solta número sem o par: "uns 80, e pode dobrar; o que decide é o tamanho da página". Se só houver tempo para uma parte, ela diz a segunda. Uma diretora reconhece a própria mão na cena. Foi ela quem perguntou "quanto?" diante de todos, elogiou a resposta rápida e nunca perguntou "de quanto a quanto?". Enquanto a resposta curta for a premiada, a faixa vai continuar ficando na sala.

## O fator que não está em nenhuma linha
Um banco de dados não ocupa o tamanho dos dados. Engenheiros do Facebook relatam que as páginas de árvores B, a estrutura usada pela maioria dos bancos transacionais, ficavam entre metade e dois terços cheias na produção deles, o que por si leva a ocupar mais de 1,5 vez o dado [@dong2017, p. 3]. Em estruturas de registros em níveis, com níveis dez vezes maiores que o anterior, o pior caso teórico de dado vencido ainda não apagado fica em torno de 1,11 [@dong2017, p. 3].

Foi esse o motivo de incluir "sobra" entre 1,1 e 2,0 no experimento. O número certo depende do produto, da carga e da compressão, e só uma tabela de teste com dados parecidos responde.

## Linha 9: a banda também tem cópias e tem conserto
Os 7,4 Mbit/s são o que chega dos clientes. Dentro do sistema circulam mais coisas. Se a máquina que recebe manda duas cópias para as vizinhas, são mais 14,8 Mbit/s no pico. Continua pouco.

O número que a linha 9 deixa de mostrar é o do dia ruim. **Quanto tempo leva para mover tudo?** Uma cópia dos dados completos tem 29,2 TB. Em um link de 1 Gbit/s usado por inteiro, a transferência leva 2,7 dias. A mesma conta para os 90 dias recentes, 1,44 TB, dá 3,2 horas. O tamanho entra no desenho por três portas: o preço do disco, a densidade de acesso e o tempo de restauração. A terceira costuma ser a que convence quem aprova o projeto.

## O nome da variável avisa a pessoa; o tipo avisa a máquina
A tese de Andrew Kennedy, apresentada em Cambridge em 1995, abre com uma comparação: dimensões estão para a ciência como tipos estão para a programação [@kennedy1996, p. 1]. As linguagens tratam `15` e `100` como números puros. Kennedy construiu um sistema de tipos em que somar metros com segundos é recusado antes de o programa rodar, e provou que um programa aceito não comete erro de dimensão durante a execução.

A tese distingue dois conceitos que esta aula precisa separar. **Dimensão** é a classe de tudo o que se mede do mesmo jeito: comprimento, tempo, quantidade de informação. **Unidade** é a régua escolhida dentro da classe. Megabyte e megabit têm a *mesma dimensão*. Um verificador que olhasse só dimensões aceitaria a comparação que quebrou o link da aula. A proteção vem de guardar tudo em uma unidade única e converter na entrada:

```python rodar falha
class Bits:
    """Quantidade de informação, sempre guardada em bits."""

    def __init__(self, bits):
        self.bits = bits

    @classmethod
    def de_bytes(cls, n):
        return cls(n * 8)

    def __le__(self, outro):
        if not isinstance(outro, Bits):
            raise TypeError("compare Bits com Bits, nunca com um número solto")
        return self.bits <= outro.bits


uso = Bits.de_bytes(50 * 300_000)
print("cabe" if uso <= Bits(100_000_000) else "não cabe")
print("cabe" if uso <= 100 else "não cabe")
```

A primeira comparação dá a resposta certa. A segunda, com o `100` solto, para o programa em vez de mentir.

## Quando decompor melhora a estimativa
::: teorema Condição para decompor
Sob as suposições do teorema do fator de erro, trocar um palpite direto com fator $f_0$ por um produto de $n$ partes com fatores $f_1, \dots, f_n$ reduz o fator de erro se, e somente se,
$$ (\ln f_1)^2 + \cdots + (\ln f_n)^2 < (\ln f_0)^2 $$
:::
::: demonstracao
Pelo teorema anterior, o produto tem $\ln F = \sqrt{\sum (\ln f_i)^2}$. Como $\ln F$ e $\ln f_0$ são positivos e a função quadrado é crescente nos positivos, $F < f_0$ equivale à desigualdade. $\blacksquare$
:::

Com $f_0 = 10$ no palpite direto e quatro partes com fator 2, a soma é $4 \times \text{0,48} = \text{1,92}$, menor que $\text{5,30}$: decompor compensa. Com $f_0 = 2$ e as mesmas quatro partes, a soma é maior que $\text{0,48}$ e a decomposição piora tudo. É a forma quantitativa do que MacGregor e Armstrong observaram: ajuda no que é extremo e incerto, atrapalha no que já se conhece [@macgregor1994]. A ligação entre o teorema e o experimento é interpretação desta aula.

# quebre
## Uma nave perdida por um fator de 4,45
O erro da aula, comparar megabytes com megabits, tem um parente famoso. Em setembro de 1999 a NASA perdeu a sonda Mars Climate Orbiter. A comissão de investigação apontou a causa raiz: um programa em solo entregava o impulso dos propulsores em libras-força vezes segundo, e o programa de navegação lia o arquivo como se fosse em newtons vezes segundo. O efeito dos propulsores foi subestimado por um fator de 4,45 [@mco1999, p. 16].

Dois detalhes valem mais que a anedota. O primeiro: existia um documento de interface que exigia a unidade métrica, e ele não foi seguido [@mco1999, p. 16]. Escrever a unidade em um documento não protege; verificar no ponto de troca, sim. O segundo: a comissão listou também causas contribuintes, além da raiz [@mco1999, p. 6]. Um fator de 4,45 é grande o bastante para ser notado por quem compara a estimativa com a observação. Uma conta de ordem de grandeza independente serve para isso: ela é um detector de erro de unidade.

## Prefixos que parecem iguais
A diferença entre TB e TiB cresce a cada degrau: 2,4% no quilo, 4,9% no mega, 7,4% no giga, 10,0% no tera e 12,6% no peta. Os prefixos binários foram padronizados em dezembro de 1998 para que kibi, mebi e gibi deixassem os prefixos decimais em paz [@nist]. Perto de um fator de erro de 2,7, dez por cento é ruído. Em uma fatura, ou em um disco que precisa caber, não é. **Unidade é a parte da estimativa que não tem direito a erro.**

## Valores únicos multiplicados podem inventar uma certeza
Anders Sandberg, Eric Drexler e Toby Ord analisaram a equação de Drake, que multiplica sete fatores para estimar quantas civilizações existem na galáxia. O argumento deles serve para qualquer produto de chutes: usar um valor único para cada fator equivale a declarar certeza completa sobre todos [@sandberg2018, p. 3].

O exemplo didático do artigo cabe em poucas linhas. São nove fatores, cada um em qualquer ponto entre 0 e 0,2. Com o valor médio de cada um, 0,1, o produto é um em um bilhão. Em uma galáxia com 100 bilhões de estrelas, seriam esperadas 100 com vida, e a chance de nenhuma seria praticamente zero.

```python rodar
from math import exp, prod
from random import Random

ESTRELAS = 1e11


def chance_de_vazia(rodadas):
    sorteio = Random(1)
    soma = 0.0
    for _ in range(rodadas):
        chance = prod(sorteio.uniform(0, 0.2) for _ in range(9))
        soma += exp(-ESTRELAS * chance)
    return soma / rodadas


print(f"valor único: chance de galáxia vazia = {exp(-ESTRELAS * 0.1**9):.1e}")
print(f"com a faixa inteira: {chance_de_vazia(200_000):.0%}")
```

Os autores relatam 21,45% [@sandberg2018, p. 4], e a simulação acima chega a 21%. A média do produto é a mesma nos dois casos. O que mudou foi a pergunta: "quanto se espera?" tem uma resposta, e "qual a chance de ficar abaixo de um limite?" tem outra. Decisão de capacidade é quase sempre do segundo tipo.

## A independência é a suposição mais frágil
O teorema do fator de erro supõe erros independentes. Se todos os seus chutes vieram da mesma pessoa otimista, ou da mesma apresentação comercial, eles erram juntos. Com $n$ fatores de mesmo erro $f$ e correlação $\rho$ entre cada par, a variância da soma ganha os termos cruzados e

$$ \ln F = \ln f \cdot \sqrt{n\,(1 + (n-1)\rho)} $$

| Correlação entre os erros | Fator total com 4 partes de fator 2 |
|---|---|
| 0 | 4,0 |
| 0,2 | 5,8 |
| 0,5 | 9,0 |
| 1 | 16,0 |

Com correlação 1 volta o produto dos piores casos. O remédio não é estatístico: é buscar cada número em uma fonte diferente. Volume com o negócio, tamanho em uma amostra, retenção com o jurídico, cópias no contrato do serviço.

## A mediana engana quem precisa de uma soma
No banco de grafos do Facebook, os valores de um dos conjuntos de dados tinham média de cerca de 1 KB e mediana de cerca de 235 bytes [@cao2020, p. 215]. Quem abrisse "um registro típico" e multiplicasse pelo total erraria o disco por mais de quatro vezes. Para somar bytes, o número certo é a **média**, mesmo que nenhum registro se pareça com ela. Para dimensionar o tempo de resposta de um pedido comum, a mediana informa mais. No Twitter, a média de tamanho de valor por grupo de servidores ia de 10 bytes a 10 KB, com mediana perto de 230 bytes, e mudava ao longo do dia [@yang2020, p. 197].

O mesmo estudo do Facebook traz um aviso para quem confia em teste sintético: um gerador de carga conhecido, ajustado para ter a mesma quantidade de consultas, o mesmo tamanho médio e a mesma popularidade, ainda produzia estatísticas de disco bem diferentes das reais [@cao2020, p. 218]. Acertar as médias da entrada não garante acertar o recurso consumido.

## Regras de bolso têm prazo de validade
Em 1987 Jim Gray e Franco Putzolu calcularam que valia manter em memória uma página de disco de 1 KB relida a cada cinco minutos. A conta equilibra o preço da memória com o preço de um acesso, e páginas maiores encurtam o prazo. Repetida com preços e discos de cada época, ela mudou muito.

| Ano dos preços | Ponto de equilíbrio entre memória e disco rígido, páginas de 4 KB |
|---|---|
| 1987 | 100 segundos |
| 1997 | 9 minutos |
| 2007 | 1,5 hora |
| 2018 | 4 horas |

Os valores são da revisão de 2019, que também encontrou cinco minutos entre memória e SSD [@appuswamy2019, p. 116-117]. A **fórmula** resistiu trinta anos; o **número** que virou nome da regra, não. A tabela de latências de Dean tem o mesmo destino: ela lista 10 milissegundos para posicionar um disco e 150 milissegundos para ir da Califórnia à Holanda e voltar [@dean]. O segundo número é preso à velocidade da luz e ao caminho dos cabos. O primeiro não descreve um SSD. Ao usar uma tabela dessas, pergunte de cada linha se ela é física ou é preço.

## A conta certa para a pergunta errada
Frank McSherry, Michael Isard e Derek Murray compararam sistemas de processamento distribuído com um programa cuidadoso de uma só linha de execução, em um laptop. Muitos dos sistemas publicados não ganhavam do laptop em **nenhuma** configuração testada, para os problemas em que foram avaliados [@mcsherry2015, p. 1]. O estudo é de 2015, cobre só processamento de grafos e não condena sistemas distribuídos em geral. A lição para a estimativa é de ordem: antes de perguntar quantas máquinas o desenho pede, calcule o que uma máquina bem usada faz. O roteiro do Google começa por aí, com a versão de uma máquina só, antes de distribuir [@google2018].

::: limite Onde a conta de guardanapo deixa de valer
Ela descreve médias e totais. Não descreve filas perto da saturação, em que dobrar a carga multiplica a espera; não descreve interferência entre inquilinos; não descreve a cauda dos tempos de resposta. As três aulas seguintes tratam disso. Também não serve quando dois lados da decisão ficam dentro da faixa: nesse caso, a resposta correta da estimativa é "meça".
:::

# agora
## Uma régua para decidir se a estimativa já serve
A solução curta olha três cenários e pergunta se a decisão muda. Dá para dizer com que confiança.

::: teorema Margem da decisão
Seja $X$ com mediana $m$ e fator de erro $f$ a 90%, normal em logaritmo, e seja $T$ um limite que separa duas decisões. Então
$$ \Pr[X > T] = 1 - \Phi\!\left( \text{1,645} \cdot \frac{\ln (T/m)}{\ln f} \right) $$
em que $\Phi$ é a distribuição acumulada da normal padrão.
:::
::: demonstracao
O desvio-padrão de $\ln X$ é $s = \ln f / \text{1,645}$. O evento $X > T$ equivale a $\ln X > \ln T$, isto é, $(\ln X - \ln m)/s > \ln(T/m)/s$. O lado esquerdo é uma normal padrão, e o direito é a expressão dentro de $\Phi$. $\blacksquare$
:::

A leitura é uma razão entre duas distâncias: quão longe o limite está do seu palpite, dividido por quão mal você palpita. Se o limite está a mais de um fator $f$, sobra menos de 5% de chance de a decisão estar errada. Se está perto, nenhuma aritmética resolve.

::: exercicio Aquecimento
Um serviço recebe 40 milhões de mensagens por dia, com 500 bytes cada, guarda duas cópias por um ano. Calcule a média por segundo, de cabeça e com exatidão, e o disco.
:::
::: solucao
De cabeça: $4 \times 10^7 / 10^5 = 400$ por segundo. Com 86.400 segundos dá 463, e o atalho errou 13,6% para baixo. O disco é $4 \times 10^7 \times 365 \times 500 \times 2 = \text{1,46} \times 10^{13}$ bytes, ou 14,6 TB. Falta a sobra do banco de dados: diga que é um piso.
:::

::: exercicio Unidade
O fornecedor vende volumes de 1 TiB. Quantos são necessários para 87,6 TB? Que erro comete quem responde 88?
:::
::: solucao
$\text{87,6} \times 10^{12} / 2^{40} = \text{79,7}$, logo 80 volumes. Quem responde 88 tratou TiB como TB e pediria 10% a mais. O erro inverso, pedir 80 volumes de 1 TB, deixaria 7,6 TB sem lugar.
:::

::: exercicio Crescimento e descarte
O número de comprovantes cresce 20% ao ano, em degraus anuais, a partir de 8 milhões por dia. A retenção é de cinco anos. Quanto disco há no fim do quinto ano? E no fim do décimo?
:::
::: solucao
O primeiro ano grava $8 \times 10^6 \times 365 \times 2.000 \times 3 = \text{17,52}$ TB. Cinco anos somam $\text{17,52} \times (1 + \text{1,2} + \text{1,2}^2 + \text{1,2}^3 + \text{1,2}^4)$. A soma é $(\text{1,2}^5 - 1)/\text{0,2} = \text{7,44}$, e o total é 130 TB, contra 87,6 sem crescimento. No fim do décimo ano, com o descarte funcionando, restam os anos 6 a 10, cada um $\text{1,2}^5 = \text{2,49}$ vezes maior que o correspondente anterior: 324 TB. Com crescimento, a retenção não estabiliza o disco; ela faz o disco crescer no ritmo da demanda.
:::

::: exercicio Vale a pena medir?
Use a estimativa com faixas: mediana de 177 TB e fator 2,71. O orçamento cobre 250 TB. Qual a chance de estourar? Depois, uma amostra de comprovantes reais mostra média de 1.200 bytes, com fator de erro de 1,1. Qual é a nova chance?
:::
::: solucao
```python rodar
from math import exp, log
from statistics import NormalDist

Z = 1.645
normal = NormalDist()


def chance_de_passar(limite, mediana, fator):
    return 1 - normal.cdf(Z * log(limite / mediana) / log(fator))


print(f"antes: {chance_de_passar(250, 177, 2.71):.0%}")

resto = sum((log(b / a) / 2) ** 2 for a, b in ((6e6, 11e6), (3.0, 3.6), (1.1, 2.0)))
fator = exp((resto + log(1.1) ** 2) ** 0.5)
mediana = 177 * 1_200 / 2_449
print(f"depois: mediana {mediana:.0f} TB, fator {fator:.2f}")
print(f"chance de passar de 250 TB: {chance_de_passar(250, mediana, fator):.3%}")
```
A chance cai de 28% para bem menos de 1%. Uma tarde medindo tamanhos trocou uma aposta por uma decisão. Repare que a medição não eliminou a incerteza: o fator ainda é 1,56. Eliminou a parte que importava para *este* limite.
:::

::: exercicio Mudar o recurso que limita
Na camada de 90 dias, a densidade de acesso é de 322 operações por segundo por TB. (a) Com o disco de 20 operações por TB, qual retenção deixaria a camada no equilíbrio? (b) Mantendo os 90 dias, quantas gravações é preciso juntar em cada operação para que o mesmo disco sirva? (c) O que a opção (b) custa?
:::
::: solucao
(a) No equilíbrio, $p/(Rb) = q$, logo $R = p/(bq) = 5 / (2 \times 10^{-9} \times 20) = \text{1,25} \times 10^8$ segundos, ou 1.447 dias, quase quatro anos. A camada "quente" deixaria de ser quente. (b) Juntar $k$ gravações divide as operações por $k$: $322/k \le 20$ dá $k \ge \text{16,1}$, ou 17. (c) Juntar gravações significa esperar para gravar. A 463 por segundo, 17 registros chegam em 37 milissegundos no pico, e em 184 milissegundos na média. Quem confirma ao cliente antes de gravar o lote aceita perder o lote em uma queda; quem confirma depois aceita a espera. Bancos transacionais atacam o mesmo custo gravando antes um registro sequencial das mudanças, o que troca gravações espalhadas por gravações em fila [@gray2000, p. 2].
:::

::: exercicio Nível de qualificação
Uma equipe apresenta o intervalo formado pelo produto dos mínimos e pelo produto dos máximos de $n$ fatores, cada um com intervalo de 90% e o mesmo fator $f$, e diz que ele tem "90% de confiança". Sob normalidade em logaritmo e correlação $\rho \ge 0$ entre cada par, derive a cobertura real. Avalie para $n = 4$ com $\rho = 0$ e $\rho = \text{0,5}$, e diga em que caso a equipe tem razão.
:::
::: solucao
Seja $s = \ln f / z$ o desvio de cada logaritmo, com $z = \text{1,645}$. A meia largura do intervalo apresentado, em logaritmo, é $n \ln f = n z s$. O desvio-padrão da soma é $s\sqrt{n + n(n-1)\rho} = s\sqrt{n(1+(n-1)\rho)}$. A meia largura medida em desvios-padrão é
$$ k = \frac{n z}{\sqrt{n(1+(n-1)\rho)}} = z \sqrt{\frac{n}{1+(n-1)\rho}} $$
e a cobertura é $2\Phi(k) - 1$. Com $n=4$ e $\rho = 0$, $k = \text{3,29}$ e a cobertura é 99,9%. Com $\rho = \text{0,5}$, $k = \text{2,08}$ e a cobertura é 96,2%. Como $\rho \le 1$ implica $1 + (n-1)\rho \le n$, vale $k \ge z$: a cobertura nunca fica abaixo de 90%, e a igualdade só ocorre com $\rho = 1$. A equipe tem razão apenas se todos os erros andarem juntos. Nos outros casos, o intervalo é seguro e largo demais, e pode levar a comprar o que não precisa. A conclusão depende de cada intervalo de 90% ser honesto. Se os intervalos individuais acertam 40%, a segurança desaparece.
:::

## Um roteiro de pesquisa que cabe em um trimestre
**Pergunta.** As faixas de 90% que uma equipe declara para capacidade contêm o valor medido em 90% das vezes? E a taxa melhora se a pessoa distribuir probabilidade por todos os valores possíveis, em vez de dar dois extremos?

**Base.** Uriel Haran, Don Moore e Carey Morewedge mostraram, em três experimentos, que obrigar a pessoa a considerar a faixa inteira de resultados reduz o excesso de precisão [@haran2010]. O primeiro usou previsão de temperatura com 103 moradores de Pittsburgh [@haran2010, p. 469]. Não encontrei a técnica testada com capacidade de sistemas, o que não prova que ninguém testou.

**Método.** Escolha 40 quantidades que o seu painel consegue responder: linhas por dia, bytes por linha, pico por minuto, tamanho de índice. Antes de olhar, cada participante responde metade no formato de dois extremos e metade no formato distribuído, com sorteio de qual vai em qual. Compare as taxas de acerto por participante.

**Análise.** Com 40 respostas e acerto verdadeiro de 90%, o erro-padrão da taxa é de $\sqrt{\text{0,9} \times \text{0,1} / 40} \approx \text{4,7}$ pontos. É pouco para separar 90% de 85%, e suficiente para separar 90% de 50%.

**Ameaças.** As quantidades do mesmo sistema são correlacionadas, então 40 perguntas valem menos que 40 observações independentes. Quem participa pode já ter visto o painel. E a equipe que aceita ser medida talvez não represente as outras.

# lembrar
## O que está assentado e o que se discute
Está provado, sob suposições explícitas, que erros independentes se somam em quadrado e que correlação positiva piora o resultado. Foi medido várias vezes que pessoas dão intervalos estreitos demais, inclusive no próprio campo. O que segue em discussão é o que fazer com isso no trabalho.

::: debate Valor único ou distribuição?
O capítulo do Google trabalha com valores únicos, arredonda para cima de propósito e defende que premissas claras valem mais que o resultado [@google2018]. Sandberg e colegas defendem que o valor único esconde a ignorância e pode inverter a conclusão [@sandberg2018, p. 3].

Leio os dois como respostas a perguntas diferentes. Quando o limite de decisão está longe, a folga absorve a incerteza, e a distribuição só acrescenta trabalho. Quando a pergunta é a chance de ficar de um lado de um limite, ou quando algum fator cobre várias ordens de grandeza, o valor único engana. O teorema da margem dá o critério: compare $\ln(T/m)$ com $\ln f$ antes de escolher o método.
:::

::: debate Regra de bolso ou primeira conta?
Gray e Shenoy publicaram regras numeradas porque projetar para o futuro exige tendências, e pediram revisão constante [@gray2000, p. 1]. Appuswamy e colegas mostraram que revisar significa refazer a fórmula com preços novos, e não corrigir o número antigo [@appuswamy2019]. Paritosh sustenta que sete maneiras de decompor e transferir conhecimento cobrem 94% das transformações nas soluções de 44 problemas de física de um livro [@paritosh2007, p. 50]. A evidência dele vem de um livro e de um autor só, classificados por ele mesmo.

Há acordo por trás da diferença: uma razão com unidades sobrevive ao tempo, e um número solto não.
:::

## Problemas em aberto
::: aberto Uma regra de cinco minutos para a nuvem
Na nuvem, o preço depende do volume, da frequência e do tamanho das leituras, da proporção entre leitura e escrita, do tempo de guarda e do provedor. Os autores da revisão de 2019 dizem que calcular o ponto de equilíbrio nesse cenário é complicado e o deixam como trabalho futuro [@appuswamy2019, p. 120]. *Como investigar:* escreva o custo mensal por objeto como função da idade e da taxa de leitura, com a tabela pública de um provedor em uma data fixa; ache a idade em que cada camada passa a valer; repita com três datas de preço. *Ameaça à validade:* descontos negociados mudam a resposta e não são públicos. *O que mudaria a conclusão:* um ponto de equilíbrio estável entre provedores e datas indicaria que existe regra; pontos dispersos indicariam que só existe a fórmula.
:::

::: aberto Calibrar quem estima com ajuda de um modelo
O estudo de 2025 corrige os intervalos de modelos de linguagem com um conjunto de perguntas já respondidas, o que recupera a cobertura prometida quando as perguntas novas se parecem com as antigas [@epstein2025, p. 2]. Estimativas de capacidade de uma empresa não se parecem com perguntas de olimpíada. *Como investigar:* monte um conjunto de estimativas de projetos encerrados com o valor medido depois, calibre com metade e teste na outra metade, separando por sistema. *Ameaça à validade:* projetos cancelados não têm valor medido, e são justamente os que podem ter errado mais.
:::

## O que levar para uma banca
Diga o modelo antes dos números. Dê unidade a cada um. Informe o pico com a janela. Mostre a faixa, e diga qual fator responde pela maior parte dela. Nomeie o recurso que limita e o que faria outro recurso limitar. Termine com o limite de decisão e a distância até ele. Se alguém contestar um número, refaça a conta em voz alta com o número da pessoa: quando a decisão resiste, isso convence mais que defender o seu valor.
