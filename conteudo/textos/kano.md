# ideia
## O artigo de 1984 separou duas perguntas que pareciam uma
Antes de Noriaki Kano, quase toda pesquisa de qualidade usava uma régua com duas pontas: satisfação de um lado, insatisfação do outro. Melhorar um item levava a pessoa de uma ponta à outra, sempre no mesmo passo. O artigo que Kano publicou com Nobuhiko Seraku, Fumio Takahashi e Shinichi Tsuji propôs separar o que o item **é** do que a pessoa **sente** diante dele, e testou a separação com televisores e relógios de mesa [@kano1984].

A inspiração veio de longe da engenharia. Frederick Herzberg havia dito, sobre o trabalho, que o que satisfaz e o que incomoda são fatores diferentes. Chris Chapman e Mario Callegaro, pesquisadores de levantamentos no Google, leem o artigo de 1984 como a transposição dessa ideia para produtos, e consideram que as duas dimensões são a contribuição que ficou de pé [@chapman2022, p. 25]. Os mesmos autores observam um detalhe que quase todo guia omite: o texto original discute dois exemplos e não afirma que as perguntas ou a tabela sejam corretas em geral [@chapman2022, p. 28].

Guarde essa diferença de tamanho. Uma ideia sobre sentimentos, com dois exemplos, virou em quatro décadas um procedimento com nome, tabela, coeficientes e modelo de planilha. A revisão de Lars Witell, Martin Löfgren e Jens Dahlgaard contou 147 artigos entre 1984 e 2012 e dividiu a história em três fases: surgimento, exploração e explosão. A fase que os autores pediam em seguida se chama explicação [@witell2013].

## Quatro coisas usam o mesmo nome
Quando alguém diz "fizemos um Kano", pode estar falando de quatro objetos. Eles têm qualidades diferentes, e uma crítica a um deles não atinge os outros.

1. A **teoria**: a satisfação responde à entrega de formas diferentes conforme o item. É a figura das curvas.
2. O **questionário**: duas perguntas por item, com cinco respostas fechadas em cada uma.
3. A **tabela**: a regra que transforma um par de respostas em uma classe.
4. A **conta**: o que se faz com muitas classes, da classe mais comum aos coeficientes de ganho e perda.

A teoria pode estar certa e o questionário medir mal. O questionário pode medir bem e a conta jogar fora o que ele achou. A maior parte da discussão técnica desta aula cabe em descobrir qual das quatro peças falhou.

::: definicao Os dois sinais de uma resposta
Para uma pessoa e um item, chame de **gosto** o sinal que vale 1 quando ela responde "gosto" à pergunta com o item, e 0 caso contrário. Chame de **falta** o sinal que vale 1 quando ela responde "não gosto" à pergunta sem o item, e 0 caso contrário. Depois de retirar as respostas contraditórias e as de quem prefere o item ausente, a classe é: encanta se (1, 0), proporcional se (1, 1), obrigatório se (0, 1) e indiferente se (0, 0).
:::

A definição é uma reescrita da tabela completa, que a seção sobre o funcionamento por dentro confere célula por célula. Ela traz uma surpresa: "obrigatório" **não** quer dizer que a pessoa respondeu "tem que ter". Quem respondeu "tanto faz" à presença e "não gosto" à falta também cai em obrigatório. A tabela trata "tem que ter", "tanto faz" e "tolero" como a mesma resposta.

## Cinco autores, cinco Kanos
Os livros costumam apresentar o método como um só. Os artigos discordam em pontos que mudam a decisão.

| Quem | O que entende por classificar | O que muda para você |
|---|---|---|
| Kano e colegas, 1984 | Separar qualidade obrigatória, unidimensional e atrativa pela reação [@kano1984] | Sai uma classe por item |
| Sauerwein e colegas, 1996 | Contar respostas, separar públicos e desempatar pela ordem obrigatório, proporcional, encanta, indiferente [@sauerwein1996, p. 9] | O que incomoda vem primeiro |
| Tontini e Sant'Ana, 2008 | Medir a distância entre a satisfação de hoje e a imaginada com e sem o item [@tontini2008, p. 116-117] | Entra o desempenho atual, que a tabela ignora |
| Mikulić e Prebežac, 2011 | Distinguir a classe do item antes de existir do efeito dele depois de pronto [@mikulic2011] | Um item atrativo pode vir a causar insatisfação |
| Nayebi e Ruhe, 2019 | Dar graus a cada classe e otimizar satisfação e insatisfação como dois objetivos [@nayebi2019, p. 1] | Some a classe única; sobra uma troca |

A quarta linha pede cuidado. Josip Mikulić e Darko Prebežac avaliaram cinco técnicas e concluíram que só duas servem na fase de projeto, quando o item ainda não existe: o questionário de Kano e a classificação direta, em que se explica a classe e a pessoa escolhe. As técnicas que calculam o efeito de um atributo sobre a satisfação geral respondem a outra pergunta, porque exigem que alguém já tenha usado o serviço [@mikulic2011]. Comparar os dois resultados e estranhar a diferença é comparar uma expectativa com uma experiência.

## Vizinhos que se confundem com a classe
**Importância** é quanto a pessoa diz que algo pesa. **Classe** é a forma da reação. Uma saída de emergência é importantíssima e ninguém a elogia. Emmanuel Mkpojiogu e Nor Laily Hashim compararam as duas medidas com 50 pessoas de uma universidade da Malásia que avaliaram um sistema de informação sobre ebola. A importância declarada andou junto com o índice de satisfação ($r = 0{,}91$), e a relação com o índice de insatisfação não alcançou significância no teste bilateral [@mkpojiogu2016]. A amostra é pequena, mas o sinal interessa: quem pergunta "é importante?" tende a ouvir o que agrada.

**Obrigação legal** vem de fora da pesquisa. Uma regra sanitária vale mesmo que nenhuma pessoa entrevistada sinta a falta dela. Mais adiante há um caso brasileiro em que essa diferença some da planilha.

**Prioridade** é uma decisão com custo, prazo e risco. A classe não tem nenhum dos três. A escolha do método pela pergunta é assunto de [aula:metodosprio], a comparação entre rendimento e trabalho fica em [aula:rice], e o preço da espera, em [aula:atrasocusto].

**Qualidade que a pessoa não consegue ver** é o vizinho mais traiçoeiro. Só dá para sentir falta do que se percebe. A água quente some, e o corpo avisa. Uma cópia de segurança que não roda há seis meses não avisa ninguém. O questionário de Kano mede reações a ausências **percebidas**, e fica mudo diante das outras.

A economia tem um nome para isso. **Bens de confiança** são aqueles em que quem compra não sabe avaliar a qualidade nem depois de usar, como o conserto do carro, a consulta médica ou o trabalho de informática. Loukas Balafoutas e Rudolf Kerschbamer, da Universidade de Innsbruck, revisaram quinze anos dessa literatura. Dois mecanismos reaparecem como proteção de quem não consegue conferir: a **responsabilidade**, quando a lei impede entregar menos que o necessário, e a **verificabilidade**, quando dá para provar o que foi feito [@balafoutas2020, p. 2-3].

O paralelo com esta aula é nosso, e é direto. Para um bem de confiança, a pesquisa de satisfação não descobre o obrigatório, porque a pessoa não percebe a falta. O que descobre é a norma, o registro e a auditoria. Quando você ouvir "ninguém reclamou disso", pergunte se alguém teria como reclamar.

# imagine
## O que a pousada mostra e o que ela esconde
A analogia acerta no essencial. A água quente e o bilhete são itens de naturezas diferentes, e nenhum aumento no número de bilhetes compensa um banho gelado. Ela acerta também no silêncio: o elogio que não vem é informação.

Ela engana em três pontos. **O chuveiro é visível.** A falha aparece em segundos, para qualquer hóspede. Boa parte do que sustenta um serviço falha em silêncio, e a pessoa só descobre depois, ou nunca. **O chuveiro é igual para todos.** Um corrimão, uma legenda ou uma rampa são indispensáveis para algumas pessoas e invisíveis para as outras. **O bilhete é gratuito.** Na vida real, o que encanta disputa as mesmas semanas com a revisão do aquecedor.

A analogia também esconde quem não está na pousada. As pessoas que desistiram de reservar porque não havia rampa não responderam à pesquisa. Toda classificação de Kano descreve **quem chegou até o formulário**.

# preveja
## Quem constrói tende a exagerar o quanto vai agradar
Uma fabricante de fornos de micro-ondas emprestou aparelhos novos a 30 clientes por uma semana e pediu ideias. Vieram 108. A empresa escolheu 21, e 87 pessoas responderam ao questionário de Kano sobre elas. O resultado: 8 encantavam, 2 eram proporcionais, 5 indiferentes e 6 ficaram sem classe clara [@witell2008, p. 574-576]. A equipe da fábrica também deu notas de valor para o cliente, e em geral **acreditou mais nas ideias do que os clientes** [@witell2008, p. 578].

Repare no funil. As 21 ideias já eram as melhores aos olhos de especialistas, e mais da metade não encantou ninguém de forma clara. Se a sua equipe prevê que uma lista de dez itens tem oito encantadores, desconfie da previsão antes de desconfiar do questionário.

## Quem pesquisa também erra a própria hipótese
Chapman e Callegaro escolheram três recursos de celular para testar o método, cada um como exemplo de livro: tela de toque, obrigatória; carregar sem cabo pela luz do ambiente, atraente; câmera melhor, proporcional. As duas primeiras deram certo. A câmera, não. Sua classe mais comum foi "encanta", com 30,5% das respostas, e só 22,7% a viram como proporcional [@chapman2022, p. 35]. Dois especialistas em pesquisa, com um item que parecia óbvio, erraram a classe.

A lição não é que a intuição não serve. É que ela precisa ser **escrita antes**. Sem o palpite registrado, o resultado sempre parece natural: "claro, câmera encanta". A mesma frase teria sido dita para qualquer outra classe.

## Três leituras apressadas do resultado
**"Encanta" quer dizer "faça primeiro".** A classe diz como as pessoas reagem, e não quanto vale, quanto custa ou o que quebra sem aquilo.

**"Obrigatório" quer dizer "melhore sem parar".** A teoria diz o contrário: acima de um nível adequado, o retorno em satisfação é pequeno. A confusão nasce da palavra, que soa como urgência.

**"Indiferente" quer dizer "corte".** Uma classe indiferente pode significar que ninguém liga, que ninguém entendeu, que a descrição estava ruim ou que duas opiniões fortes se anularam na soma. A quarta possibilidade é a do berço da pousada, e as outras três se investigam com conversa.

::: exemplo O palpite que cabe em um cartão
Antes de abrir as respostas, cada pessoa da equipe escreve, por item: a classe esperada, a porcentagem que ela terá e **o que faria a pessoa mudar de ideia**. Na Pousada Maré, Beto teria escrito "água: obrigatória, 9 de 10". Rosana, "água: indiferente, 7 de 10". O valor do cartão aparece na conversa entre os dois, e ela acontece mesmo que a pesquisa nunca saia.
:::

# rodar
## A folha da pousada, relida com dúvida
Oito de dez hóspedes puseram a água quente em obrigatório, e dois em proporcional. Parece uma vitória folgada. Faça a pergunta desconfiada: se no público inteiro as duas classes estivessem empatadas, com que frequência dez pessoas dariam 8 a 2, ou mais, para algum lado?

$$ \Pr = 2 \cdot \frac{\binom{10}{8} + \binom{10}{9} + \binom{10}{10}}{2^{10}} = 2 \cdot \frac{45 + 10 + 1}{1024} \approx 0{,}109 $$

Uma vez em cada nove. Dez pessoas dão uma boa conversa e uma prova fraca. A decisão da pousada continua boa por outro motivo: **obrigatório e proporcional concordam sobre a falta**. Os dez não gostam de ficar sem água, e esse sinal não depende de separar as duas classes. Quando a dúvida está entre duas classes que pedem a mesma ação, ela pode ficar sem resposta.

## Os coeficientes contam dois sinais, um de cada vez
Quando as respostas se espalham, a classe mais comum joga fora quase tudo. A saída clássica são dois coeficientes. Com $A$ para encanta, $O$ para proporcional, $M$ para obrigatório e $I$ para indiferente [@sauerwein1996, p. 10]:

$$ \text{ganho} = \frac{A + O}{A + O + M + I} \qquad \text{perda} = \frac{O + M}{A + O + M + I} $$

O estudo dos esquis, com mais de 1.500 entrevistas, mostra o uso. A aderência em neve dura teve 49,3% de respostas "obrigatório" [@sauerwein1996, p. 9], com ganho de 0,40 e perda de 0,83. O serviço gratuito de manutenção teve ganho de 0,89 e perda de 0,25 [@sauerwein1996, p. 11]. O primeiro evita dano, e o segundo cria alegria. Na fonte, a perda aparece com sinal negativo; aqui ela fica positiva, para comparar tamanhos.

::: teorema Ganho e perda são as frequências dos dois sinais
Entre as respostas válidas, o ganho é a proporção de pessoas com o sinal **gosto** igual a 1, e a perda é a proporção com o sinal **falta** igual a 1.
:::

::: demonstracao
Pela definição dos sinais, $A$ conta os pares (1, 0) e $O$ conta os pares (1, 1). Juntos, são todas as pessoas com gosto igual a 1, e o denominador conta todas as respostas válidas. A primeira parte está provada. $O$ conta (1, 1) e $M$ conta (0, 1). Juntos, são todas as pessoas com falta igual a 1. ∎
:::

A prova é curta, e a consequência é grande. Os coeficientes dizem quantas pessoas gostam e quantas sentem falta, e **não dizem se são as mesmas**.

::: teorema O mesmo ponto no gráfico serve para públicos opostos
Fixados o ganho $g$ e a perda $p$, a proporção $o$ de respostas proporcionais pode ser qualquer valor entre $\max(0,\ g + p - 1)$ e $\min(g,\ p)$. A classe mais comum pode mudar dentro desse intervalo.
:::

::: demonstracao
Fixados $g$ e $p$, as outras proporções ficam determinadas: $a = g - o$, $m = p - o$ e $i = 1 - g - p + o$. Nenhuma pode ser negativa. De $a \ge 0$ e $m \ge 0$ vem $o \le \min(g, p)$. De $i \ge 0$ e $o \ge 0$ vem $o \ge \max(0, g + p - 1)$. Todo valor entre os dois limites serve. Para ver a classe mudar, tome $g = p = 0{,}5$. Com $o = 0$, metade do público encanta-se e a outra metade acha obrigatório. Com $o = 0{,}5$, metade acha proporcional e a outra metade não liga. ∎
:::

```svg alt="Três barras. A primeira é metade encanta e metade obrigatório; a segunda tem um quarto de cada classe; a terceira é metade proporcional e metade não liga" legenda="Três públicos bem diferentes caem no mesmo ponto do gráfico de ganho e perda. Os dois coeficientes não dizem quem é quem."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="20" y="34" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Público 1</text><rect x="20" y="42" width="176.0" height="30" rx="5" fill="#34d399" stroke="none" stroke-width="2" opacity="1"/><text x="108.0" y="63" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">encanta</text><rect x="200.0" y="42" width="176.0" height="30" rx="5" fill="#fb8b8b" stroke="none" stroke-width="2" opacity="1"/><text x="288.0" y="63" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">obrigatório</text><text x="20" y="102" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Público 2</text><rect x="20" y="110" width="86.0" height="30" rx="5" fill="#34d399" stroke="none" stroke-width="2" opacity="1"/><text x="63.0" y="131" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">E</text><rect x="110.0" y="110" width="86.0" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="2" opacity="1"/><text x="153.0" y="131" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">P</text><rect x="200.0" y="110" width="86.0" height="30" rx="5" fill="#fb8b8b" stroke="none" stroke-width="2" opacity="1"/><text x="243.0" y="131" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">O</text><rect x="290.0" y="110" width="86.0" height="30" rx="5" fill="#94a3b8" stroke="none" stroke-width="2" opacity="1"/><text x="333.0" y="131" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">I</text><text x="20" y="170" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Público 3</text><rect x="20" y="178" width="176.0" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="2" opacity="1"/><text x="108.0" y="199" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">proporcional</text><rect x="200.0" y="178" width="176.0" height="30" rx="5" fill="#94a3b8" stroke="none" stroke-width="2" opacity="1"/><text x="288.0" y="199" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">não liga</text><text x="200" y="232" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">nos três: ganho 0,50 e perda 0,50</text><text x="200" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">público 2: um quarto em cada classe</text></svg>
```

Há um caso em que o gráfico sozinho revela a classe: quando gostar e sentir falta são independentes, sabido um, o outro não muda. Aí $o = gp$, e a classe mais comum é a do quadrante, com as linhas em 0,5. Confira uma comparação: proporcional vence encanta se $gp > g(1-p)$, ou seja, se $p > 0{,}5$. As outras saem do mesmo jeito. Fora da independência, o quadrante é um palpite. Por isso publique as **quatro contagens** ao lado do ponto.

## Os mesmos 22 formulários deram duas classificações
O teorema tem um exemplo brasileiro. Em dissertação na Universidade Federal de São Carlos, Thiago Karaski estudou embalagens de peças de reposição de uma montadora, com 22 representantes das concessionárias. Ele classificou dez atributos de dois jeitos: pela classe mais comum e pela posição no gráfico de ganho e perda. **Quatro mudaram de classe e dois mudaram em parte** [@karaski2024, p. 100-103].

Veja "cabe no espaço de armazenagem". Foram 10 respostas proporcionais, 7 obrigatórias, 5 indiferentes e nenhuma de encanto. Pela contagem, é proporcional. Pelo gráfico, com ganho de 0,45 e perda de 0,77, cai no quadrante do obrigatório. Os dois cálculos estão certos. O quadrante supõe que gostar e sentir falta sejam independentes, e aqui não são: **todas** as dez pessoas que gostam também sentem falta. Se fossem independentes, esperaríamos oito proporcionais, e o obrigatório venceria.

Repare também em quem respondeu. O pesquisador não teve acesso direto às concessionárias, e representantes falaram por elas [@karaski2024, p. 111]. É a situação mais comum nas empresas: a equipe de vendas responde pelo cliente. O resultado passa a medir **o que a intermediária acha que a cliente sente**. Vale como hipótese, e a ficha do estudo precisa dizer isso na primeira linha. Este trabalho disse.

Por fim, "proteção e preservação" recebeu 11 votos em obrigatório e 11 em proporcional. Um empate exato entre duas classes que concordam sobre a falta: os 22 se incomodam se a peça chega estragada. A decisão está tomada, e a classe pode continuar empatada.

## Um serviço público com 648 respostas e quase nenhum vencedor
Yang Zhu e colegas estudaram 29 demandas do aplicativo de serviços públicos de Pequim, com 648 questionários válidos. É uma amostra que muita empresa invejaria. O programa refaz a conta de quatro demandas a partir das contagens publicadas [@zhu2025]. A última coluna divide a distância entre a classe vencedora e a segunda pelo erro de amostragem dessa distância; perto de zero, a vitória é ruído.

```python rodar
from math import sqrt

# encanta, proporcional, obrigatório, indiferente,
# reverso, questionável
PEQUIM = {
    "navegação inteligente": (145, 158, 147, 149, 24, 25),
    "atendimento humano": (140, 129, 154, 160, 38, 27),
    "privacidade": (159, 253, 97, 73, 36, 30),
    "segurança dos dados": (62, 87, 253, 174, 41, 31),
}


def resumo(contas):
    a, o, m, i, r, q = contas
    base, todos = a + o + m + i, sum(contas)
    alto, vice = sorted(contas, reverse=True)[:2]
    p1, p2 = alto / todos, vice / todos
    erro = sqrt((p1 + p2 - (p1 - p2) ** 2) / todos)
    return (a + o) / base, (o + m) / base, p1, (p1 - p2) / erro


print(f"{'':<23}ganho perda maior  sinal/ruído")
for nome, contas in PEQUIM.items():
    g, p, maior, z = resumo(contas)
    print(f"{nome:<23}{g:.2f}  {p:.2f}  {maior:>4.0%}  {z:>6.1f}")
```

A **navegação inteligente** recebeu 145 respostas "encanta", 158 "proporcional", 147 "obrigatório" e 149 "indiferente". O estudo a registra como proporcional. É o centro exato do gráfico, com as quatro classes quase iguais: três em cada quatro pessoas deram outra resposta. O teste usual de igualdade entre as quatro contagens dá $\chi^2 = 0{,}66$ com 3 graus de liberdade, e uma diferença desse tamanho ou maior apareceria por acaso quase nove vezes em dez.

O **atendimento humano** é mais sério. Saiu "indiferente" por 160 a 154 sobre "obrigatório". Seis pessoas em 648 separam "ninguém liga" de "não pode faltar". Os autores perceberam o problema, aplicaram outras duas contas e avisam que o atendimento humano pode importar para grupos como o de pessoas idosas [@zhu2025]. Quem recebesse só a coluna da classe vencedora poderia fechar o balcão.

A **privacidade** e a **segurança dos dados** têm vencedor de verdade: a distância passa de três vezes o erro. Ainda assim, a classe vencedora fica com 39% das pessoas.

## Quantas pessoas bastam depende da distância, e não do costume
Dá para calcular quantas respostas são necessárias. Se as duas classes mais comuns têm proporções $p_1 > p_2$ no público, a diferença observada tem erro padrão $\sqrt{(p_1 + p_2 - (p_1 - p_2)^2)/n}$. Para acertar a ordem entre as duas com 95% de chance:

$$ n \approx 1{,}645^2 \cdot \frac{p_1 + p_2 - (p_1 - p_2)^2}{(p_1 - p_2)^2} $$

| Primeira e segunda classe | Pessoas necessárias |
|---|---|
| 50% e 20% | cerca de 20 |
| 45% e 25% | cerca de 45 |
| 40% e 30% | cerca de 190 |
| 35% e 30% | cerca de 700 |

A conta é da aula, compara duas classes de cada vez e supõe respostas de uma amostra ao acaso. O número certo de pessoas **não existe antes do resultado**: um item claro se resolve com vinte, e um item dividido não se resolve com duzentas.

Chapman e Callegaro chegaram a isso pela experiência. De 7.624 respostas, sortearam mil amostras de cada tamanho e viram quantas repetiam a classe do conjunto. A tela de toque acertou 94% das vezes com dez pessoas. A câmera acertou metade das vezes com dez, 65% com cinquenta e 85% com duzentas [@chapman2022, p. 38]. Os autores recomendam duzentas pessoas como piso, e avisam que o piso sobe com mais itens ou itens menos claros [@chapman2022, p. 39]. O manual público do GitLab, empresa de software, sugere de 50 a 80 [@gitlab2026]. A recomendação serve para a tela de toque e falha com a câmera.

O programa refaz o sorteio só com as proporções publicadas, sem os dados originais. O padrão reaparece.

```python rodar
import random
from collections import Counter

CLASSES = ["encanta", "indiferente", "obrigatório", "proporcional", "questionável", "reverso"]
CAMERA = [0.305, 0.244, 0.159, 0.227, 0.057, 0.008]
TOQUE = [0.054, 0.111, 0.599, 0.194, 0.036, 0.006]


def acerto(pesos, pessoas, rodadas=400):
    certa = CLASSES[pesos.index(max(pesos))]
    soma = 0
    for _ in range(rodadas):
        votos = Counter(random.choices(CLASSES, pesos, k=pessoas))
        topo = max(votos.values())
        empate = [c for c in votos if votos[c] == topo]
        soma += (certa in empate) / len(empate)
    return soma / rodadas


random.seed(18)
print("pessoas   tela de toque   câmera melhor")
for n in (10, 50, 200, 500):
    tq, cam = acerto(TOQUE, n), acerto(CAMERA, n)
    print(f"{n:>7}{tq:>14.0%}{cam:>16.0%}")
```

```svg alt="Gráfico de linhas. A tela de toque repete a classe em 94% das amostras de dez pessoas e chega a 100%; a câmera começa em 50% e só passa de 80% com 200 pessoas" legenda="A altura é a chance de a amostra repetir a classe do conjunto. Dados de Chapman e Callegaro. O item claro se resolve com dez pessoas; o dividido precisa de duzentas para cruzar a linha de 80%."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><path d="M50 200H384" stroke="#334155" stroke-width="1.5"/><text x="44" y="205.0" font-size="15" text-anchor="end" fill="#a9b7c6">40%</text><path d="M50 147H384" stroke="#334155" stroke-width="1.5"/><text x="44" y="151.66666666666669" font-size="15" text-anchor="end" fill="#a9b7c6">60%</text><path d="M50 93H384" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="44" y="98.33333333333331" font-size="15" text-anchor="end" fill="#facc15">80%</text><path d="M50 40H384" stroke="#334155" stroke-width="1.5"/><text x="44" y="45.0" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><path d="M58 55.2L120 43.5L182 40.0L244 40.0L306 40.0L368 40.0" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><circle cx="58" cy="55.2" r="5" fill="#fb8b8b"/><circle cx="120" cy="43.5" r="5" fill="#fb8b8b"/><circle cx="182" cy="40.0" r="5" fill="#fb8b8b"/><circle cx="244" cy="40.0" r="5" fill="#fb8b8b"/><circle cx="306" cy="40.0" r="5" fill="#fb8b8b"/><circle cx="368" cy="40.0" r="5" fill="#fb8b8b"/><path d="M58 173.1L120 161.1L182 132.5L244 102.1L306 78.9L368 49.1" fill="none" stroke="#34d399" stroke-width="3.5"/><circle cx="58" cy="173.1" r="5" fill="#34d399"/><circle cx="120" cy="161.1" r="5" fill="#34d399"/><circle cx="182" cy="132.5" r="5" fill="#34d399"/><circle cx="244" cy="102.1" r="5" fill="#34d399"/><circle cx="306" cy="78.9" r="5" fill="#34d399"/><circle cx="368" cy="49.1" r="5" fill="#34d399"/><text x="58" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="120" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="182" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">50</text><text x="244" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><text x="306" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">200</text><text x="368" y="222" font-size="15" text-anchor="middle" fill="#a9b7c6">500</text><text x="216" y="246" font-size="15" text-anchor="middle" fill="#a9b7c6">pessoas na amostra</text><text x="160" y="30" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">tela de toque</text><text x="226" y="178" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">câmera melhor</text></svg>
```

::: experimento Meça a firmeza da sua própria pesquisa
Escreva as contagens de um item seu no lugar de `CAMERA`, com as proporções somando 1. Rode com o número de pessoas que você entrevistou. Se o acerto ficar abaixo de 80%, não publique uma classe: publique a distribuição. O programa supõe que as proporções observadas são as verdadeiras, o que é otimista, porque elas também têm erro.
:::

## O campo, em sete movimentos
Uma pesquisa pequena e honesta cabe em duas semanas. A sequência abaixo junta o que os estudos desta aula ensinam.

1. **Separe o que não se vota.** Liste lei, segurança, acessibilidade e falha silenciosa. Esses itens saem do questionário.
2. **Escolha de cinco a oito itens.** Cada item custa duas perguntas, e o cansaço cresce com a lista. Descreva o benefício, e não a tecnologia.
3. **Converse com cinco pessoas** pensando em voz alta. O alvo é o texto: o que elas entenderam por "tem que ser assim"?
4. **Defina os públicos antes de coletar.** Escolha a divisão pela necessidade, com um motivo escrito. Dividir depois de ver os números sempre encontra algum grupo diferente, por acaso.
5. **Colete com a ordem sorteada**, as duas perguntas de cada item juntas e uma pergunta aberta no fim: "o que faltou perguntar?".
6. **Repita dois itens** com uma parte das pessoas, no fim da entrevista. É a medida da oscilação no seu público.
7. **Publique a ficha**, com contagens, quem ficou fora e a regra de ordem.

O movimento 6 é o que quase ninguém faz e o que mais muda a confiança no resultado. Custa um minuto por pessoa.

# linhas
## A tabela inteira, célula por célula
A aula curta mostrou uma versão reduzida. A completa cruza cinco respostas à pergunta com o item e cinco à pergunta sem ele, como reproduzem Sauerwein e colegas [@sauerwein1996, p. 6]. As vinte e cinco células viram seis classes: as quatro já vistas, mais **reverso**, de quem prefere que o item não exista, e **questionável**, de quem deu duas respostas que não combinam.

```svg alt="Tabela de cinco por cinco. A primeira linha tem questionável, três encanta e um proporcional; as três linhas do meio têm reverso, três indiferentes e um obrigatório; a última tem quatro reversos e um questionável" legenda="As linhas são a resposta com o item, e as colunas, sem ele. Veja as três linhas do meio: são idênticas. Só importam a primeira linha e a última coluna."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><text x="240" y="22" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">sem o item</text><text x="144" y="48" font-size="15" text-anchor="middle" fill="#a9b7c6">gosto</text><text x="198" y="66" font-size="15" text-anchor="middle" fill="#a9b7c6">tem que ter</text><text x="252" y="48" font-size="15" text-anchor="middle" fill="#a9b7c6">neutro</text><text x="306" y="66" font-size="15" text-anchor="middle" fill="#a9b7c6">tolero</text><text x="360" y="48" font-size="15" text-anchor="middle" fill="#a9b7c6">não gosto</text><text x="108" y="98" font-size="15" text-anchor="end" fill="#a9b7c6">gosto</text><rect x="118" y="76" width="50" height="32" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" opacity="1"/><text x="143" y="98" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">?</text><rect x="172" y="76" width="50" height="32" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2" opacity="1"/><text x="197" y="98" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">E</text><rect x="226" y="76" width="50" height="32" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2" opacity="1"/><text x="251" y="98" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">E</text><rect x="280" y="76" width="50" height="32" rx="4" fill="#12302a" stroke="#34d399" stroke-width="2" opacity="1"/><text x="305" y="98" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">E</text><rect x="334" y="76" width="50" height="32" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2" opacity="1"/><text x="359" y="98" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">P</text><text x="108" y="134" font-size="15" text-anchor="end" fill="#a9b7c6">tem que ter</text><rect x="118" y="112" width="50" height="32" rx="4" fill="#241c33" stroke="#c084fc" stroke-width="2" opacity="1"/><text x="143" y="134" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">r</text><rect x="172" y="112" width="50" height="32" rx="4" fill="#1c2632" stroke="#94a3b8" stroke-width="2" opacity="1"/><text x="197" y="134" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">I</text><rect x="226" y="112" width="50" height="32" rx="4" fill="#1c2632" stroke="#94a3b8" stroke-width="2" opacity="1"/><text x="251" y="134" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">I</text><rect x="280" y="112" width="50" height="32" rx="4" fill="#1c2632" stroke="#94a3b8" stroke-width="2" opacity="1"/><text x="305" y="134" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">I</text><rect x="334" y="112" width="50" height="32" rx="4" fill="#3b2020" stroke="#fb8b8b" stroke-width="2" opacity="1"/><text x="359" y="134" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">O</text><text x="108" y="170" font-size="15" text-anchor="end" fill="#a9b7c6">neutro</text><rect x="118" y="148" width="50" height="32" rx="4" fill="#241c33" stroke="#c084fc" stroke-width="2" opacity="1"/><text x="143" y="170" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">r</text><rect x="172" y="148" width="50" height="32" rx="4" fill="#1c2632" stroke="#94a3b8" stroke-width="2" opacity="1"/><text x="197" y="170" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">I</text><rect x="226" y="148" width="50" height="32" rx="4" fill="#1c2632" stroke="#94a3b8" stroke-width="2" opacity="1"/><text x="251" y="170" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">I</text><rect x="280" y="148" width="50" height="32" rx="4" fill="#1c2632" stroke="#94a3b8" stroke-width="2" opacity="1"/><text x="305" y="170" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">I</text><rect x="334" y="148" width="50" height="32" rx="4" fill="#3b2020" stroke="#fb8b8b" stroke-width="2" opacity="1"/><text x="359" y="170" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">O</text><text x="108" y="206" font-size="15" text-anchor="end" fill="#a9b7c6">tolero</text><rect x="118" y="184" width="50" height="32" rx="4" fill="#241c33" stroke="#c084fc" stroke-width="2" opacity="1"/><text x="143" y="206" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">r</text><rect x="172" y="184" width="50" height="32" rx="4" fill="#1c2632" stroke="#94a3b8" stroke-width="2" opacity="1"/><text x="197" y="206" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">I</text><rect x="226" y="184" width="50" height="32" rx="4" fill="#1c2632" stroke="#94a3b8" stroke-width="2" opacity="1"/><text x="251" y="206" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">I</text><rect x="280" y="184" width="50" height="32" rx="4" fill="#1c2632" stroke="#94a3b8" stroke-width="2" opacity="1"/><text x="305" y="206" font-size="16" text-anchor="middle" fill="#94a3b8" font-weight="700">I</text><rect x="334" y="184" width="50" height="32" rx="4" fill="#3b2020" stroke="#fb8b8b" stroke-width="2" opacity="1"/><text x="359" y="206" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">O</text><text x="108" y="242" font-size="15" text-anchor="end" fill="#a9b7c6">não gosto</text><rect x="118" y="220" width="50" height="32" rx="4" fill="#241c33" stroke="#c084fc" stroke-width="2" opacity="1"/><text x="143" y="242" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">r</text><rect x="172" y="220" width="50" height="32" rx="4" fill="#241c33" stroke="#c084fc" stroke-width="2" opacity="1"/><text x="197" y="242" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">r</text><rect x="226" y="220" width="50" height="32" rx="4" fill="#241c33" stroke="#c084fc" stroke-width="2" opacity="1"/><text x="251" y="242" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">r</text><rect x="280" y="220" width="50" height="32" rx="4" fill="#241c33" stroke="#c084fc" stroke-width="2" opacity="1"/><text x="305" y="242" font-size="16" text-anchor="middle" fill="#c084fc" font-weight="700">r</text><rect x="334" y="220" width="50" height="32" rx="4" fill="#332c12" stroke="#facc15" stroke-width="2" opacity="1"/><text x="359" y="242" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">?</text><text x="16" y="66" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">com o item</text><text x="20" y="282" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">E</text><text x="38" y="282" font-size="15" text-anchor="start" fill="#a9b7c6">encanta</text><text x="108" y="282" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">P</text><text x="126" y="282" font-size="15" text-anchor="start" fill="#a9b7c6">proporcional</text><text x="230" y="282" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">O</text><text x="248" y="282" font-size="15" text-anchor="start" fill="#a9b7c6">obrigatório</text><text x="20" y="306" font-size="16" text-anchor="start" fill="#94a3b8" font-weight="700">I</text><text x="38" y="306" font-size="15" text-anchor="start" fill="#a9b7c6">indiferente</text><text x="140" y="306" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">r</text><text x="158" y="306" font-size="15" text-anchor="start" fill="#a9b7c6">reverso</text><text x="236" y="306" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">?</text><text x="254" y="306" font-size="15" text-anchor="start" fill="#a9b7c6">questionável</text></svg>
```

O programa escreve a regra com os dois sinais e conta as células.

```python rodar
from collections import Counter

NOTAS = ["gosto", "tem que ter", "neutro", "tolero", "não gosto"]


def classe(com, sem):
    if com == sem and com in ("gosto", "não gosto"):
        return "questionável"
    if com == "não gosto" or sem == "gosto":
        return "reverso"
    gosta = com == "gosto"
    sente = sem == "não gosto"
    return {
        (True, False): "encanta",
        (True, True): "proporcional",
        (False, True): "obrigatório",
        (False, False): "indiferente",
    }[gosta, sente]


pares = Counter(classe(c, s) for c in NOTAS for s in NOTAS)
print("Pares da tabela em cada classe:")
for nome, n in pares.most_common():
    print(f"  {nome:<13}{n:>2} de 25 = {n / 25:.0%}")
```

Três fatos saem daí, e nenhum costuma aparecer nos guias.

**O miolo é um bloco só.** As respostas "tem que ter", "neutro" e "tolero" ocupam posições diferentes na folha e recebem o mesmo tratamento. A pessoa que escreve "tem que ter, é um absurdo não ter" e a que escreve "tanto faz" ficam na mesma linha da tabela. O que as separa é só a segunda resposta.

**As classes têm tamanhos diferentes.** Alguém que marque ao acaso cai em indiferente 36% das vezes, em reverso 28% e em proporcional 4%. Uma pesquisa cheia de respostas distraídas ganha indiferentes e reversos. Se essas duas classes crescem juntas no fim do formulário, a causa provável é cansaço, e não opinião. A inferência é da aula; o remédio é sortear a ordem dos itens e comparar o começo com o fim.

**A fronteira é fina.** Se uma pessoa trocar "tem que ter" por "gosto" na primeira pergunta, a resposta dela passa de obrigatório a proporcional. O sentimento pode ser o mesmo: gosto e conto com isso. A seção sobre falhas mostra com que frequência essa troca acontece.

## As duas perguntas, escritas para uma pessoa e não para um manual
O artigo de Innsbruck traz um conselho que envelheceu bem: descreva o **problema resolvido**, e não a solução técnica. A pessoa não tem opinião sobre a borda trapezoidal do esqui; ela sabe o que é escorregar no gelo [@sauerwein1996, p. 5-6]. O mesmo grupo prefere a entrevista oral padronizada, porque o formato é estranho e costuma precisar de explicação [@sauerwein1996, p. 8].

A segunda pergunta é a mais difícil. Imaginar a ausência de algo que nunca se teve é um exercício de ficção, e perguntas no negativo tendem a ser menos confiáveis [@chapman2022, p. 27]. Uma saída é descrever a cena, sem "não":

| Item | Redação de manual | Redação de cena |
|---|---|---|
| Água quente | Como você se sente se a pousada **não** tiver água quente? | Você abre o chuveiro à noite e a água continua fria. Como fica? |
| Aviso de atraso | Como você se sente se o aplicativo **não** avisar o atraso? | O ônibus atrasa vinte minutos e você descobre no ponto. Como fica? |
| Exportar dados | Como você se sente se **não** houver exportação? | Você vai trocar de sistema e precisa copiar tudo à mão. Como fica? |

A saída tem custo, e há evidência brasileira contra ela. Segundo o relato de Andrine Felipe, Tontini e Theiss testaram em 2005 a redação da pergunta negativa e a ordem das duas perguntas. Com a palavra "não", houve menos problema de interpretação, porque a descrição da falta sem ela fica aberta a leituras diferentes; e as duas perguntas em sequência foram mais bem entendidas do que embaralhadas [@felipe2024, p. 61]. A cena também é **mais forte**: ela carrega a emoção da falta, e um item descrito com mais drama que o vizinho ganha uma classe que é do texto.

O que fazer com a discordância? Mantenha as duas perguntas do mesmo item juntas. Teste as duas redações com cinco pessoas pensando em voz alta. Use o mesmo grau de drama em todos os itens. E guarde a redação junto do resultado, porque sem ela ninguém consegue repetir a pesquisa.

## O nome das respostas vale mais que o desenho da escala
"It must be that way" não tem tradução única. "Tem que ser assim", "espero que tenha", "é o mínimo" e "conto com isso" pedem coisas diferentes de quem lê. A opção também mistura uma expectativa sobre o mundo com um julgamento sobre o que é devido. Chapman e Callegaro mostram que alguém pode, com toda a razão, marcar as cinco respostas ao mesmo item: gosto porque é rápido, espero porque a marca sempre faz isso, tanto faz porque há prós e contras, tolero porque posso comprar outro cabo e não gosto porque preferia não trocar [@chapman2022, p. 27].

A alternativa deles é separar as dimensões. Pergunte quanto a pessoa se interessa pelo benefício e, em outra escala, quanto se preocupa com o problema. O gráfico continua com dois eixos, e cada eixo mede uma coisa [@chapman2022, p. 40]. Perde-se o nome das classes. Ganha-se saber o que foi perguntado.

## Cinco instrumentos, cinco perguntas
O questionário é um entre vários modos de descobrir o que pesa para as pessoas. A tabela junta a comparação de Mikulić e Prebežac [@mikulic2011], a experiência de Esperidião com técnicas estatísticas [@esperidiao2025, p. 93-96] e a proposta de Chapman e Callegaro [@chapman2022, p. 40-42]. A última coluna é julgamento da aula.

| Instrumento | Responde a | Exige | Falha quando |
|---|---|---|---|
| Entrevista sobre episódios marcantes | O que já encantou ou enfureceu? | Memória de uso real | O básico funcionou sempre e ninguém o lembra |
| Questionário de Kano | Como você reagiria com e sem isto? | Imaginação da falta | O item é novo demais ou invisível |
| Classificação direta | Em qual destas classes você poria isto? | Explicar as classes a cada pessoa | A explicação puxa a resposta |
| Escolha do melhor e do pior | O que pesa mais que o quê? | Várias rodadas de escolha | Você quer saber a forma da reação, e não o peso |
| Regressão de penalidade e recompensa | Quanto a nota geral cai ou sobe com cada item? | Muita gente que já usa | A amostra é pequena para tantos itens |

Repare que nenhuma linha serve para tudo. A primeira é a mais barata e a mais esquecida: pedir que a pessoa conte a última vez em que ficou furiosa revela básicos que nenhuma lista previu. A última olha o que as pessoas viveram, e por isso não serve para o que ainda não existe. Foi nela que a amostra de 283 pessoas se mostrou curta para 50 variáveis.

A combinação que cabe na maioria das equipes tem dois passos. Entreviste para **descobrir itens**, com perguntas sobre episódios. Depois use as duas perguntas de Kano para **medir reações** a uma lista curta. Fazer só o segundo passo mede com cuidado uma lista que pode estar incompleta.

## O que fazer com a lista classificada: duas regras que se contradizem
Classificar não ordena. Mesmo assim, quem publica um Kano costuma terminar com uma fila, e aí mora uma discordância que quase nunca é declarada.

Sauerwein e colegas põem primeiro o que causa insatisfação: obrigatório, proporcional, encanta, indiferente [@sauerwein1996, p. 9]. Zhu e colegas, com o mesmo método e a mesma tabela, usam proporcional, encanta, obrigatório, indiferente. O efeito é visível. Na fila final das 29 demandas do governo de Pequim, a segurança de rede ficou em 21º lugar e a segurança dos dados em 24º, atrás de onze itens que encantam, como o assistente robô e a avaliação no balcão [@zhu2025].

Nenhuma das duas ordens saiu dos dados. Cada uma é um **juízo de valor aplicado depois** da pesquisa. A primeira supõe que evitar dano vem antes de criar alegria. A segunda supõe que o básico já está garantido e que falta crescer. As duas podem ser razoáveis, em situações diferentes. O erro é entregar a fila sem dizer qual suposição a produziu.

::: exemplo A linha que falta no slide
"Ordenamos por perda, porque duas falhas do aquecedor nos custaram hóspedes neste ano. Se o básico estivesse firme há um ano, ordenaríamos por ganho." Quem lê sabe o que foi medido, o que foi escolhido e o que faria a ordem mudar.
:::

## "Obrigatório primeiro" também é uma regra, e ela também falha
Seria cômodo terminar com uma ordem fixa. O próprio estudo brasileiro da próxima seção impede. Ele publicou a equação que liga quatro itens de uma videolocadora à satisfação, em uma escala de −5 a 5, com dois obrigatórios (cortesia e variedade) e dois que encantam (fidelidade e caixa de devolução) [@tontini2008, p. 120]. O programa usa essa equação, acrescenta um **custo inventado** em semanas e procura o melhor plano para cada prazo.

```python rodar
from itertools import product

SEMANAS = {"variedade": 5, "cortesia": 4, "fidelidade": 2, "caixa": 2}


def satisfacao(v, c, f, k):
    soma = -3.733 + 1.974 * v + 2.649 * c
    soma += 0.775 * f + 0.922 * k
    return soma + c * v * (0.836 * f + 0.444 * k)


def melhor(limite):
    planos = []
    for escolha in product((0, 1), repeat=4):
        custos = SEMANAS.values()
        gasto = sum(e * s for e, s in zip(escolha, custos))
        if gasto <= limite:
            planos.append((satisfacao(*escolha), escolha))
    nota, escolha = max(planos)
    return nota, [n for n, e in zip(SEMANAS, escolha) if e]


for limite in (4, 6, 8, 9, 11, 13):
    nota, itens = melhor(limite)
    lista = " + ".join(itens)
    print(f"{limite:>2} semanas {nota:>6.2f}  {lista}")
```

Leia o prazo de 8 semanas. O melhor plano leva a cortesia e **os dois itens que encantam**, e deixa a variedade de fora. A regra "todos os obrigatórios antes" gastaria 4 semanas em cortesia e ficaria parada, porque a variedade custa 5 e só restam 4. Com 9 semanas, a ordem se inverte: os dois obrigatórios juntos passam à frente. Com 11, entra a fidelidade.

Três coisas se aprendem com a conta. O plano ótimo **muda de composição** quando o prazo muda, de modo que cortar uma fila no meio não produz o melhor plano menor. Um dos obrigatórios nunca sai, o de maior peso. E a surpresa vale mais depois que os dois básicos estão de pé, por causa do termo que multiplica.

O exercício tem limites sérios. Os coeficientes vêm de 152 estudantes que avaliaram combinações imaginadas, os custos são nossos, e a satisfação média não diz quem ficou de fora. Serve para testar uma regra, e não para planejar uma locadora. Quando as entregas disputam a mesma capacidade, a conta de conjunto é assunto de [aula:portfolio].

## Uma ficha que se defende sozinha
Um resultado de Kano sai da sala sem a pessoa que o explicaria. A ficha abaixo leva a explicação junto. Os dados são inventados.

| Campo | Internet rápida, Pousada Maré |
|---|---|
| Público e recrutamento | 60 hóspedes de abril, convidados no café da manhã |
| Quem ficou fora | Quem saiu antes das 7h, quem não lê português, quem desistiu da reserva |
| Redação usada | "Você tenta uma chamada de vídeo à noite e ela trava. Como fica?" |
| Contagens | Encanta 9, proporcional 27, obrigatório 19, indiferente 5 |
| Ganho e perda | 0,60 e 0,77 |
| Firmeza | Proporcional contra obrigatório: distância de 13 pontos, 1,2 vez o erro; as duas pedem conserto |
| Por público | Quem trabalha à noite: obrigatório em 14 de 20 |
| Regra de ordem | Perda primeiro, por decisão da dona |
| Obrigação externa | Nenhuma encontrada para este item |
| Data e validade | Abril; repetir antes da próxima temporada |

As linhas que mais mudam decisões são as duas que quase ninguém preenche: quem ficou fora e a obrigação externa.

# quebre
## A mesma pessoa muda de resposta em alguns segundos
Chapman e Callegaro fizeram o que quase ninguém faz com um questionário de Kano: repetiram a pergunta. Dentro da mesma pesquisa, com 1.501 pessoas nessa versão, um item apareceu duas vezes, com segundos de intervalo. Quem havia respondido "gosto" repetiu em 91% dos casos. Quem havia respondido "espero que tenha" repetiu em **39%**, e 41% trocaram para "gosto" [@chapman2022, p. 29-30].

Leia essa troca com a tabela na mão. Se a segunda resposta for "não gosto", "espero" leva a obrigatório e "gosto" leva a proporcional. A fronteira que o método mais valoriza passa no ponto em que as pessoas mais oscilam. A correlação entre as duas passagens ficou em 0,735, na parte baixa do que os autores chamam de confiabilidade marginal [@chapman2022, p. 31].

::: limite O que esse estudo não prova
São três recursos de um produto só, o celular, e a repetição foi feita com **um** deles, que ainda não existe. A oscilação pode ser menor com água quente do que com carregador sem cabo. Os autores trabalhavam no Google e defendem um conjunto de técnicas alternativas. O resultado pede que você meça a oscilação no seu caso, e não autoriza dizer que todo Kano erra nessa proporção.
:::

O outro lado existe. O trabalho de Innsbruck com esquis relata que nenhum item passou de 2% de respostas questionáveis [@sauerwein1996, p. 7]. Mikulić e Prebežac, depois de comparar cinco técnicas, mantiveram o questionário entre as duas aceitáveis para a fase de projeto [@mikulic2011]. A leitura desta aula: as pessoas respondem de forma coerente **dentro** de uma passagem, e a passagem seguinte pode trazer outra resposta coerente. Coerência e estabilidade são qualidades distintas.

## Um erro de resposta que só anda para um lado muda o vencedor
Se as pessoas trocassem de resposta em todas as direções, os erros se compensariam em parte. A repetição mostrou outra coisa: de "espero" para "gosto" a passagem foi de 41%, e de "gosto" para "espero", de 2% [@chapman2022, p. 30]. O erro tem direção, e dá para calcular o que ele faz.

Suponha um público em que a proporção verdadeira de obrigatório é $M$ e a de proporcional é $O$. Uma fração $e$ de quem está em obrigatório responde "gosto" por engano e aparece como proporcional. Uma fração $d$ de quem está em proporcional faz o caminho inverso. A folha mostra:

$$ M' = (1 - e)\,M + d\,O \qquad O' = (1 - d)\,O + e\,M $$

Tome $M = 0{,}60$ e $O = 0{,}20$: três obrigatórios para cada proporcional. Com $e = 0{,}40$ e $d = 0{,}02$, a folha mostra $M' = 0{,}364$ e $O' = 0{,}436$. **O proporcional vence**, e nenhuma pessoa a mais na amostra conserta isso, porque o erro não é de sorteio. Com $e = 0{,}15$ e $d = 0{,}05$, a ordem certa sobrevive, com 0,52 contra 0,28.

O vencedor se inverte quando $M(1 - 2e) < O(1 - 2d)$, o que se obtém subtraindo as duas equações. Conhecendo $e$ e $d$, dá para voltar da folha ao público, com $T = M' + O'$:

$$ M = \frac{M' - d\,T}{1 - e - d} $$

As taxas saem de uma repetição do item com vinte ou trinta pessoas do seu público. A conta trata a segunda resposta como a verdadeira, o que é otimista, porque ela também oscila. Mesmo assim, o exercício separa dois problemas que costumam ser confundidos: **mais gente** reduz o erro de sorteio, e só **perguntas melhores** reduzem o erro de resposta.

## A troca da escala fez o obrigatório sumir
Este é o caso brasileiro prometido. Uma dissertação da Universidade Federal do Ceará avaliou o centro de esterilização do curso de Odontologia em Sobral. É ali que os instrumentos usados em pacientes são recebidos, limpos e esterilizados. Noventa e nove estudantes classificaram 29 atributos [@felipe2024, p. 70-71].

O resultado: 22 atributos encantam, 7 são proporcionais e **nenhum é obrigatório**. "Prestação do serviço de maneira correta da primeira vez" foi o campeão dos que encantam, com 70,7%. "Manutenção dos registros sem erros" também encanta. A leitura registrada no trabalho é que a ausência de um atributo assim não gera insatisfação e oferece uma margem de segurança [@felipe2024, p. 71-72].

Pare e pense no que está sendo dito: em um serviço que esteriliza instrumentos cirúrgicos, fazer certo da primeira vez seria uma surpresa agradável. Ninguém acredita nisso. A própria autora dedica páginas ao risco de infecção e, ao explicar o método, usa a **limpeza de um ambiente** como exemplo de atributo obrigatório [@felipe2024, p. 40]. Nos resultados, a limpeza e a organização dos ambientes saíram como atributo que encanta. O que aconteceu, então?

A pista está no questionário. As cinco respostas clássicas foram trocadas por uma escala de satisfação: muito satisfeito, satisfeito, nem satisfeito nem insatisfeito, insatisfeito, muito insatisfeito [@felipe2024, p. 58, 61]. A tabela continuou a mesma [@felipe2024, p. 59]. Com essa troca, "muito satisfeito" ocupou o lugar de "gosto", e **sumiu a opção "tem que ser assim"**. Para um atributo ser obrigatório, a pessoa precisa dizer que ficaria menos que muito satisfeita com o serviço correto e muito insatisfeita com o incorreto. Quase ninguém responde assim, porque é educado e verdadeiro dizer que um serviço bem feito deixa muito satisfeito.

A interpretação é desta aula, e não da dissertação. Há uma ponta solta: o termo de consentimento do mesmo estudo descreve outras cinco opções, entre elas "desejo que seja assim" [@felipe2024, p. 133]. Tomamos como aplicada a escala do exemplo de questão e da seção de coleta. A explicação tem um teste: aplicar as duas escalas a duas metades sorteadas da mesma turma e comparar as classes. Se a explicação estiver certa, o obrigatório reaparece na metade que lê a escala original.

O trabalho também oferece o antídoto. As perguntas abertas trouxeram o que a classificação não mostrou, como o pedido de mais servidores [@felipe2024, p. 97]. Na tabela, o número de servidores tinha saído como atributo que encanta.

## A lei não pergunta se a falta incomoda
A norma sanitária brasileira para esses centros exige um sistema de registro das etapas de limpeza e esterilização, com arquivo que permita rastrear cada etapa por, no mínimo, cinco anos quando não houver prazo específico [@rdc15, art. 26]. O registro sem erros, que encantava os estudantes, é **obrigação**. Nenhuma pesquisa de opinião muda isso.

Dá para generalizar. Existem três fontes de "obrigatório", e o questionário alcança só a primeira:

- **O sentimento.** A pessoa percebe a falta e se incomoda. É o que o Kano mede.
- **O direito.** Uma lei ou um contrato exige, mesmo que ninguém note. No serviço público brasileiro, a lei garante ao usuário acessibilidade, igualdade de tratamento, cumprimento de prazos e proteção de informações pessoais [@lei13460, art. 5º e 6º]. Para sítios da internet de empresas com sede ou representação no país, a acessibilidade é obrigatória [@lbi2015, art. 63].
- **O dano invisível.** A falta machuca sem avisar. Cópia de segurança, controle de acesso, dose correta, freio.

Monte a lista das duas últimas **antes** da pesquisa, com quem entende de lei, segurança e operação. Esses itens não entram no questionário para serem classificados. Se entrarem, é para descobrir se as pessoas sabem que existem.

A mesma lei dos usuários de serviço público manda avaliar a satisfação ao menos uma vez por ano, ou por outro meio que garanta significância estatística, e publicar o resultado [@lei13460, art. 23]. Uma prefeitura que faça um Kano com vinte pessoas na fila cumpre pouco dessa exigência.

## A medicina já discutiu se satisfação enxerga qualidade
Hospitais perguntam aos pacientes se gostaram do atendimento, e a pergunta "isso mede qualidade?" foi testada. O resultado é um desacordo instrutivo.

**Não enxerga a parte técnica.** John Chang e colegas compararam a nota geral de 236 pessoas idosas em situação vulnerável com 207 indicadores técnicos do cuidado que receberam. A boa comunicação andou junto com a nota. A qualidade técnica, não [@chang2006].

**Pode até apontar para o lado errado.** Joshua Fenton e colegas acompanharam 51.946 adultos dos Estados Unidos. O quarto mais satisfeito teve mais internações, gastou 8,8% a mais e teve mortalidade **maior** que o quarto menos satisfeito, com razão de risco ajustada de 1,26 e intervalo de 1,05 a 1,53 [@fenton2012]. É uma associação observada: não prova que a satisfação causou dano.

**Enxerga, sim, na maior parte dos estudos.** Cathal Doyle, Laura Lennox e Derek Bell reuniram 55 estudos sobre experiência do paciente, segurança e efetividade. As associações positivas superaram as ausentes por 429 a 127, e as negativas foram raras. No recorte da qualidade técnica, os próprios autores chamam a evidência de mista [@doyle2013].

Os três cabem juntos se você separar o que cada pessoa pode observar. Ser ouvido, entender o tratamento e saber a quem recorrer são coisas que o paciente vê, e elas ajudam a cuidar. A dose certa e o instrumento esterilizado ficam fora da vista dele. A nota mede bem o primeiro grupo e quase não toca no segundo. Um Kano de aplicativo tem o mesmo ponto cego: a pessoa avalia a tela, e não o que acontece com o dado depois do botão.

## A amostra que satisfaz a lei ainda pode esconder um grupo
Volte à exigência de significância estatística na avaliação anual dos serviços públicos. Uma leitura comum é entrevistar perto de 385 pessoas, número que dá margem de cinco pontos para uma proporção, com 95% de confiança, em uma amostra ao acaso:

$$ n = \frac{1{,}96^2 \cdot 0{,}5 \cdot 0{,}5}{0{,}05^2} \approx 385 $$

A conta vale para o conjunto da população. Se 4% das pessoas têm uma deficiência física, como na amostra de Pequim, em que eram 26 de 648 [@zhu2025], as 385 entrevistas trazem cerca de quinze delas. Com quinze pessoas, a margem passa de vinte e cinco pontos. O relatório sai significativo para a cidade e **mudo para quem mais depende do serviço**.

A saída tem nome na estatística: amostra estratificada com reforço. Entreviste mais pessoas do grupo pequeno do que a proporção dele pediria, publique o resultado dele em separado e pondere só quando somar. O que a lei pede como avaliação e o que a justiça pede como atenção são tamanhos de amostra diferentes. Como aplicar a exigência a um órgão específico é pergunta para a área jurídica dele.

## Encantar sobre um básico quebrado rende pela metade
Gérson Tontini e André Sant'Ana, da Universidade Regional de Blumenau, testaram a frase mais repetida do assunto. Usaram videolocadoras, com dois itens que encantam, caixa para devolver filmes fora do horário e programa de fidelidade, e dois obrigatórios, atendimento cortês e variedade. Montaram as 16 combinações, e 152 estudantes deram uma nota de satisfação a cada uma [@tontini2008, p. 115].

Com os obrigatórios em falta, a caixa de devolução acrescentava 0,59 ponto. Com eles presentes, acrescentava 1,38. O programa de fidelidade foi de 0,85 para 1,47 [@tontini2008, p. 118]. Na equação ajustada, variedade, fidelidade e caixa juntas, **sem cortesia**, deixavam a satisfação em −0,06, em uma escala de −5 a 5. Só com os dois obrigatórios, ela ficava em 0,89 [@tontini2008, p. 121-122].

```svg alt="Barras em pares. A caixa de devolução acrescenta 0,59 sem os básicos e 1,38 com eles; o programa de fidelidade, 0,85 e 1,47" legenda="Quanto cada item que encanta acrescenta à satisfação, em uma escala de −5 a 5. A barra de baixo de cada par é o mesmo item com atendimento cortês e variedade garantidos. Dados de Tontini e Sant’Ana."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="20" y="30" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">caixa de devolução</text><rect x="150" y="42" width="76.7" height="24" rx="4" fill="#94a3b8" stroke="none" stroke-width="2" opacity="1"/><text x="234.7" y="60" font-size="16" text-anchor="start" fill="#94a3b8" font-weight="700">+0,59</text><text x="142" y="60" font-size="15" text-anchor="end" fill="#a9b7c6">básico falta</text><rect x="150" y="74" width="179.39999999999998" height="24" rx="4" fill="#34d399" stroke="none" stroke-width="2" opacity="1"/><text x="337.4" y="92" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">+1,38</text><text x="142" y="92" font-size="15" text-anchor="end" fill="#a9b7c6">básico firme</text><text x="20" y="134" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">programa de fidelidade</text><rect x="150" y="146" width="110.5" height="24" rx="4" fill="#94a3b8" stroke="none" stroke-width="2" opacity="1"/><text x="268.5" y="164" font-size="16" text-anchor="start" fill="#94a3b8" font-weight="700">+0,85</text><text x="142" y="164" font-size="15" text-anchor="end" fill="#a9b7c6">básico falta</text><rect x="150" y="178" width="191.1" height="24" rx="4" fill="#34d399" stroke="none" stroke-width="2" opacity="1"/><text x="349.1" y="196" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">+1,47</text><text x="142" y="196" font-size="15" text-anchor="end" fill="#a9b7c6">básico firme</text><text x="200" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">pontos de satisfação acrescentados</text></svg>
```

O achado corrige a leitura aditiva, em que cada item soma os seus pontos e a ordem não importa. O obrigatório age como porta: fechado, reduz o valor de tudo o que está atrás dele. É a justificativa quantitativa para revisar o aquecedor antes de escrever bilhetes.

Os limites são declarados. A amostra é de estudantes noturnos de um só curso, presentes no dia. As respostas são sobre situações imaginadas. Os autores dizem que o resultado não se generaliza para outros atributos nem para outros serviços [@tontini2008, p. 115, 123]. Há ainda uma divergência interna: no cálculo direto, a interação entre os dois obrigatórios apareceu; na regressão, desapareceu [@tontini2008, p. 119-120].

## O tempo move as classes, e não em linha reta
A história que todo mundo conta é a do controle remoto. Pesquisas de Kano em 1983, 1989 e 1998 teriam mostrado o mesmo item passando de atrativo a unidimensional e daí a obrigatório, segundo o relato que a dissertação de Thiago Karaski recupera [@karaski2024]. É um caso, e um caso escolhido porque funciona.

O que há além dele?

**A favor.** Lars Nilsson-Witell e Anders Fundin estudaram um serviço eletrônico que nasceu indiferente. Na época da pesquisa, o mercado o via como atrativo, enquanto quem adotou cedo já o tratava como proporcional ou obrigatório [@nilssonwitell2005]. As classes conviviam **no mesmo mês**, em pessoas com tempos de uso diferentes. O relógio que importa pode ser o da experiência, e não o do calendário.

**Com ressalvas.** Martin Löfgren e colegas perguntaram sobre 24 atributos de embalagem a 708 pessoas em 2003 e a outras 748 em 2009. Acharam três trajetórias: a do atributo bem-sucedido, a da moda passageira e a do que não se move. Acharam também **recuos**, em que um atributo dá um passo para trás depois de uma mudança de desenho, por exemplo [@lofgren2011].

**Com pouca força.** Yuri Borgianni juntou 176 pares de resultados publicados sobre o mesmo item em datas diferentes, com quatro anos de distância em média. A trajetória prevista foi confirmada em parte. O tempo e a classe inicial, juntos, explicam perto de 10% do que se observa, pelo pseudo-$R^2$ de 0,099 [@borgianni2018, p. 574-579]. Os pares vêm de países e públicos distintos, e o autor registra que não encontrou estudo que tivesse voltado às **mesmas pessoas**.

A regra "todo encanto vira obrigação" é, portanto, uma tendência fraca com exceções documentadas. Para a pousada, isso muda o calendário: repita a pesquisa quando algo mudar, como uma concorrente nova, uma reforma ou um público novo, em vez de confiar em um prazo.

## Encantar tem um preço que chega depois
Se a surpresa de hoje é a expectativa de amanhã, vale a pena surpreender? O argumento contra o encanto é conhecido: quem se encantou volta esperando mais, e fica mais difícil de satisfazer. É uma hipótese razoável, e o caso do serviço eletrônico, em que os primeiros usuários já o tratavam como obrigação, combina com ela.

Uma metanálise recente mexe em uma peça desse raciocínio. Com 150 registros e 58.597 pessoas, ela encontrou associação **positiva** entre expectativa e satisfação ($r = 0{,}29$, intervalo de 0,24 a 0,34) e nenhum sinal de efeito de contraste, em que a expectativa alta estragaria a experiência. A associação foi mais fraca nos estudos longitudinais e experimentais do que nos de um momento só [@schiebler2025]. A metanálise reúne estudos sobre expectativa em geral, e não sobre quem volta a uma empresa que o surpreendeu. A hipótese e o dado ficam compatíveis se a expectativa ajudar a gostar da visita de hoje e, ao mesmo tempo, subir o piso da próxima.

O que tem apoio mais firme é a **assimetria**. Vikas Mittal, William Ross e Patrick Baldasare analisaram um serviço de saúde, com 4.517 respostas, e automóveis, com 9.359 e 13.759. O desempenho ruim em um atributo pesou mais na satisfação geral e na intenção de recompra do que o desempenho bom no mesmo atributo, e a satisfação mostrou sensibilidade decrescente [@mittal1998]. Perder dói mais do que ganhar alegra, e isso favorece cuidar das faltas primeiro, sem precisar de tabela nenhuma.

## Três explicações para a mesma curva
Por que a falta de um básico incomoda tanto e a presença dele alegra tão pouco? Há pelo menos três respostas, e elas preveem coisas diferentes.

**Dois fatores.** Satisfação e insatisfação seriam escalas separadas, movidas por itens de tipos distintos. É a leitura herdada de Herzberg. Ela prevê que o item **tem** um tipo, estável entre pessoas parecidas.

**Expectativa.** A reação dependeria da distância entre o esperado e o recebido. O mesmo item seria básico onde todos o oferecem e encantador onde é raro. Ela prevê que a classe muda quando muda o **entorno**, mesmo que o item continue igual.

**Perda contra ganho.** O mesmo atributo pesaria mais quando vai mal do que quando vai bem. Ela prevê assimetria em **todos** os itens, inclusive nos que encantam, e dispensa os tipos.

Os dados desta aula não escolhem uma vencedora. A assimetria aparece com amostras grandes [@mittal1998], o que favorece a terceira. Pessoas com mais experiência de uso classificam o mesmo serviço de outro jeito [@nilssonwitell2005], o que favorece a segunda. A primeira explica bem a água quente e o bilhete, e explica mal a câmera do celular, que se espalhou por quatro classes [@chapman2022, p. 35].

A escolha tem consequência prática. Quem acredita em tipos classifica uma vez e guarda. Quem acredita em expectativa vigia a concorrência. Quem acredita em perda conserta o que vai mal, qualquer que seja a classe. Se a sua equipe não sabe em qual das três acredita, a terceira é a aposta de menor arrependimento, porque depende de menos suposições. Esse julgamento é da aula.

## A máquina que lê avaliações herda a dúvida das pessoas
Entrevistar custa caro, e as lojas de aplicativos têm milhões de comentários. Michelle Binder e colegas treinaram classificadores para achar as classes de Kano em avaliações. Dentro do mesmo conjunto de dados, o melhor acertou 92,8%. Em avaliações de outra época e de outros aplicativos, o melhor acertou **72,5%** [@binder2023, p. 1, 10]. Os erros se concentravam onde as próprias pessoas que rotularam discordavam: 77,5% de acerto nas avaliações com acordo e 43,7% nas sem acordo [@binder2023, p. 12].

Há um problema anterior ao acerto. Uma avaliação é escrita por quem ficou encantado ou furioso. O obrigatório que funciona não gera comentário, e quem nunca conseguiu usar o aplicativo não escreve. Ler avaliações é ótimo para achar **o que perguntar**, e ruim para contar quantas pessoas pensam assim.

A tentação seguinte é perguntar a um modelo de linguagem como as pessoas responderiam. James Bisbee e colegas fizeram isso com opinião política: as médias saíram próximas das de uma pesquisa nacional dos Estados Unidos, mas com **menos variação** do que a real, com relações entre variáveis muitas vezes diferentes e com resultados que mudavam com a redação e em três meses [@bisbee2024, p. 401]. O estudo não testou Kano. A ameaça se transporta por um motivo simples de enunciar: o método vive da discordância entre pessoas, e é a discordância que some.

::: debate O questionário de Kano ainda merece ser usado?
**Não, dizem Chapman e Callegaro.** As perguntas são hipotéticas, as respostas misturam dimensões, e o resultado conta uma história convincente que ninguém consegue verificar. Prefira escalas separadas ou uma tarefa de escolha do melhor e do pior [@chapman2022, p. 25, 40-42].

**Sim, com as condições de Mikulić e Prebežac.** Para algo que ainda não existe, só o questionário e a classificação direta conseguem classificar. As alternativas estatísticas exigem experiência de uso [@mikulic2011].

**Sim, como começo de conversa, dizem as pessoas que gerenciam.** No estudo de Nayebi e Ruhe, os seis gerentes da empresa deram notas 4 ou 5, em 5, à utilidade do método [@nayebi2019, p. 13]. É opinião de seis pessoas sobre um projeto do qual participaram.

A posição desta aula: a **segunda pergunta** vale sozinha, e vale muito. A classe única vale pouco. Use a primeira, publique a distribuição e não compre a tabela inteira por causa do nome.
:::

## O ótimo que se confirma sozinho
O estudo de Nayebi e Ruhe merece uma leitura atenta por outra razão. O programa deles montou planos de entrega para 36 recursos de um serviço de vídeo e superou os planos feitos à mão por seis gerentes: na média, 59,2% melhor em satisfação e 83,4% em insatisfação evitada [@nayebi2019, p. 12].

Impressiona até você perguntar **quem mediu**. A satisfação dos dois lados foi calculada com as mesmas notas de Kano que o programa recebeu para otimizar. Um método que maximiza uma nota ganha, nessa nota, de quem usou outros critérios. As notas vieram de 24 estudantes de pós-graduação. O resultado prova que a otimização funciona, e não que o público ficaria mais satisfeito. Guarde a pergunta para qualquer ferramenta de priorização: **a medida de sucesso é independente da medida que ela otimizou?**

## Quem desaparece quando a maioria vota
A classe mais comum é uma eleição, e minorias perdem eleições. Um recurso de leitura de tela é indispensável para uma parte pequena das pessoas e indiferente para as demais. Em uma amostra comum, ele sai indiferente **todas as vezes**, com qualquer tamanho. Aumentar a amostra só deixa a injustiça mais precisa.

Aline Esperidião, em tese de engenharia civil na Universidade Tecnológica Federal do Paraná, mostra o mesmo efeito com renda. Entre 283 moradores de cidades do Paraná, o que é básico no bairro mudou com o grupo: para a baixa renda, comércio, supermercado e escola; para a alta renda, ausência de crime e vandalismo. Comércio e supermercado, básicos para o primeiro grupo, eram **atrativos** para o segundo [@esperidiao2025, p. 2]. O mesmo mercado de esquina sustenta uma vida e enfeita outra. A tese também mostra o preço de ir mais fundo: uma das técnicas testadas deu resultado sem confiança estatística, que a autora atribui à amostra pequena para 50 variáveis [@esperidiao2025, p. 94-95].

Três proteções cabem em qualquer pesquisa. **Separe os públicos por necessidade**, e não só por idade ou renda. **Dê poder de veto à falta grave**: se alguém fica impedido de usar o serviço, o item sai da votação e entra na lista de obrigações. **Vá atrás de quem não respondeu**, porque a ausência no formulário pode ser o próprio defeito.

Existe também o uso de má-fé. Quem conhece a forma da reação pode usá-la contra a pessoa: encantar na chegada para que ela não note a cláusula, ou degradar um básico até que a versão paga pareça uma surpresa boa. O método não distingue encanto de isca. A distinção é de quem decide, e uma pergunta ajuda: **a pessoa continuaria encantada se soubesse por que fizemos isto?**

# agora
## Exercícios, do reconhecimento à decisão
::: exercicio 1. Seis pessoas e uma classe
Seis pessoas avaliam o item "lista de presença automática" em uma escola. Os pares (com o item, sem o item) são: (gosto, neutro), (neutro, não gosto), (tem que ter, não gosto), (gosto, não gosto), (tolero, tolero), (gosto, gosto). Classifique cada pessoa e calcule ganho e perda.
:::

::: solucao
Encanta, obrigatório, obrigatório, proporcional, indiferente, questionável. A última sai da conta. Restam cinco respostas válidas: $A = 1$, $O = 1$, $M = 2$, $I = 1$.

Ganho: $(1 + 1)/5 = 0{,}40$. Perda: $(1 + 2)/5 = 0{,}60$. Repare na segunda pessoa: ela disse "neutro" à presença e caiu em obrigatório. A classe veio da resposta à falta.
:::

::: exercicio 2. Dois gráficos iguais
Dois recursos têm ganho 0,60 e perda 0,60. No recurso X, a proporção de respostas "proporcional" é 0,60. No recurso Y, é 0,20. Calcule as quatro proporções de cada um. O que você faria de diferente?
:::

::: solucao
Recurso X: $a = 0$, $o = 0{,}60$, $m = 0$, $i = 0{,}40$. Recurso Y: $a = 0{,}40$, $o = 0{,}20$, $m = 0{,}40$, $i = 0$. Os dois respeitam o intervalo permitido, de 0,20 a 0,60.

Em X há um grupo para quem o recurso é importante nos dois sentidos e outro que não liga. Investigue quem são os 60%. Em Y todos reagem, e metade reage de um jeito e metade de outro: há dois públicos com expectativas opostas. Em Y, cortar o recurso machuca 60%, e anunciar o recurso agrada 60%, mas são em boa parte **pessoas diferentes**. O gráfico de ganho e perda mostra um ponto só para os dois casos.
:::

::: exercicio 3. A pesquisa que não decide
Em 90 respostas válidas sobre um recurso, 34 foram "encanta" e 28 "obrigatório". A equipe quer anunciar que ele encanta. Calcule a distância entre as duas classes, o erro padrão e quantas pessoas seriam necessárias para acertar a ordem com 95% de chance, se as proporções fossem essas.
:::

::: solucao
As proporções são $p_1 = 0{,}378$ e $p_2 = 0{,}311$, com distância de 0,067. O erro padrão é $\sqrt{(0{,}689 - 0{,}0044)/90} \approx 0{,}087$. A distância é menor que um erro padrão: a ordem não está estabelecida.

Para 95%: $n \approx 2{,}706 \times 0{,}684/0{,}00444 \approx 417$ pessoas. Antes de quadruplicar a pesquisa, pergunte se a dúvida importa. Se for "encanta", dá para adiar. Se for "obrigatório", 28 pessoas ficam na mão. As duas respostas pedem ações diferentes, e a mais barata costuma ser separar os públicos e conversar com cinco pessoas de cada lado.
:::

::: exercicio 4. A escala do vizinho
Uma clínica usa a escala "muito satisfeito, satisfeito, tanto faz, insatisfeito, muito insatisfeito" com a tabela original e conclui que "prontuário correto" encanta. Explique em termos dos dois sinais por que o obrigatório ficou quase impossível, e proponha um conserto que aproveite os dados já colhidos.
:::

::: solucao
O sinal **gosto** passa a valer 1 para quem marca "muito satisfeito" com o prontuário correto, e quase todos marcam, por educação e por verdade. Com esse sinal em 1, só restam duas classes: encanta e proporcional. O obrigatório exige o sinal em 0.

O conserto parcial é abandonar a classe e publicar o segundo sinal: quantas pessoas ficariam muito insatisfeitas com o prontuário errado. Essa contagem continua com sentido, porque a pergunta da falta não perdeu nada com a troca. O conserto completo é repetir com a escala original em uma parte sorteada do público. E há um terceiro passo, que independe de pesquisa: verificar qual norma obriga o prontuário correto.
:::

::: exercicio 5. A média de dois grupos
Em uma rede de bibliotecas, 15% das pessoas leem com ampliador de tela. Para elas, "texto que se ajusta ao tamanho" é obrigatório em 80% dos casos e indiferente em 20%. Para as demais, é indiferente em 75%, encanta em 20% e obrigatório em 5%. Que classe vence na rede inteira? A partir de que participação do primeiro grupo o obrigatório venceria?
:::

::: solucao
Na rede: obrigatório $= 0{,}15 \times 0{,}80 + 0{,}85 \times 0{,}05 = 0{,}1625$. Indiferente $= 0{,}15 \times 0{,}20 + 0{,}85 \times 0{,}75 = 0{,}6675$. Vence indiferente, com folga.

Com participação $s$, o obrigatório vence quando $0{,}80s + 0{,}05(1 - s) > 0{,}20s + 0{,}75(1 - s)$. Isso dá $0{,}75s + 0{,}05 > 0{,}75 - 0{,}55s$, ou $1{,}30s > 0{,}70$, e $s > 0{,}538$. Mais da metade do público teria de usar ampliador para o método, lido pela maioria, enxergar a necessidade. É a demonstração de que o item precisa sair da votação, e não de que falta amostra.
:::

## Um caso de qualificação: o aplicativo do posto de saúde
::: exercicio 6. Quatro informações que não combinam
O caso é fictício, com números inventados. A prefeitura de Lagoa Clara tem um aplicativo de marcação de consultas e verba para **duas** entregas neste semestre. As candidatas:

- **Lembrete** da consulta por mensagem.
- **Fila ao vivo**, que mostra quantas pessoas estão na frente.
- **Marcação por telefone**, com uma pessoa atendendo.
- **Registro de acesso**, que guarda quem abriu cada prontuário.

Chegam à sua mesa quatro informações.

1. Uma pesquisa de Kano feita **dentro do aplicativo**, com 212 respostas válidas. Lembrete: encanta 60, proporcional 74, obrigatório 41, indiferente 37. Fila ao vivo: encanta 118, proporcional 30, obrigatório 12, indiferente 52. Telefone: encanta 22, proporcional 18, obrigatório 47, indiferente 125. Registro de acesso: encanta 15, proporcional 20, obrigatório 33, indiferente 144.
2. As agentes comunitárias contam que cerca de um terço das famílias visitadas não usa o aplicativo, e quem mais falta às consultas está nesse grupo.
3. A área jurídica afirma que o controle de acesso ao prontuário é exigência legal, e que hoje ele é feito em papel, com falhas.
4. A secretária quer a fila ao vivo, porque "foi a que mais encantou".

Recomende duas entregas em até uma página. Diga o que cada informação sustenta, o que ela não sustenta e o que mudaria a sua recomendação.
:::

::: solucao Uma resposta defensável, comentada
**Recomendação: registro de acesso e marcação por telefone, com o lembrete como a próxima.**

**O que a pesquisa sustenta.** Entre quem já usa o aplicativo, a fila ao vivo encanta com clareza: 118 contra 52 da segunda classe. O lembrete não tem classe firme: proporcional 74 contra encanta 60, com distância de 6,6 pontos para um erro de 5,4. Ganho e perda ajudam mais. O lembrete tem ganho de 0,63 e perda de 0,54; a fila ao vivo, ganho de 0,70 e perda de 0,20. O lembrete é útil nos dois sentidos, e a fila só alegra.

**O que a pesquisa não sustenta.** Ela não diz nada sobre quem não usa o aplicativo, porque essas pessoas não poderiam responder. O "indiferente" do telefone, com 125 de 212, é a resposta de quem já resolve pelo celular. Usar esse número contra o telefone é perguntar aos convidados se a porta deveria ser mais larga.

**O registro de acesso sai da votação.** A obrigação não depende de as pessoas sentirem a falta. Só um quarto percebeu que ela existe, o que é informação para a comunicação, e não para a prioridade. Antes de gastar a verba, peça à área jurídica a norma e o prazo por escrito: se um conserto do processo em papel resolver por seis meses, a segunda vaga se abre.

**Outra resposta defensável** é registro de acesso e lembrete. Ela se apoia em faltas a consultas, que o lembrete pode reduzir. Fica mais forte se houver dado de que as faltas também acontecem entre usuárias do aplicativo, e se a mensagem puder sair para quem não o instalou. **Uma resposta fraca** é a fila ao vivo por ser a mais votada, ou qualquer par que não mencione quem ficou fora.

**O que mudaria a recomendação.** Uma contagem mostrando que o telefone atual já atende bem; um custo do telefone que consuma a verba inteira; uma pesquisa curta com famílias visitadas em que o telefone também saia indiferente.
:::

| Critério de correção | Peso |
|---|---|
| Percebe que a amostra exclui justamente o público do telefone | 30% |
| Retira a obrigação legal da votação e pede a norma | 20% |
| Lê distribuição e erro, e não só a classe vencedora | 20% |
| Declara a regra de ordem que usou e por quê | 15% |
| Diz o que mudaria a recomendação | 15% |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Trocar "tem que ser assim" por uma escala de satisfação reduz a proporção de respostas obrigatórias?

**Por que vale.** A troca é comum em trabalhos aplicados, e o caso do centro de esterilização sugere um efeito grande. Não encontramos, nesta busca, um experimento em português sobre isso.

**Método.** Um experimento com sorteio. Oito itens de um serviço que os participantes usam toda semana, quatro com expectativa clara de serem obrigatórios. Metade recebe a escala original traduzida e testada; metade, a de satisfação. A tabela é a mesma. O plano de análise é registrado antes: a medida principal é a diferença na proporção de respostas obrigatórias nos quatro itens básicos.

**Tamanho.** Para distinguir 30% de 10% com 80% de chance de detectar e 5% de alarme falso, são necessárias cerca de 60 pessoas por grupo, em um item. Como cada pessoa responde a vários, use um modelo que reconheça respostas repetidas.

**Ameaças à validade.** A tradução pode explicar o efeito, e por isso duas traduções seriam melhores que uma. Os itens escolhidos podem ser básicos demais. Estudantes de um só curso não são o público de um serviço.

**O que cada resultado significaria.** Se a diferença for grande, resultados publicados com a escala de satisfação precisam ser relidos pelo segundo sinal. Se for pequena, a explicação dada nesta aula para o caso do Ceará está errada, e a causa deve ser procurada no serviço ou no público.

# lembrar
## O que está em disputa hoje
**A classe existe na pessoa ou na folha?** Uma parte dos trabalhos trata obrigatório e encantador como propriedades do item, a descobrir. Outra parte os vê como efeito da pergunta. Quem revisou o campo reclama da mesma falta. Witell e colegas pedem uma fase de explicação [@witell2013]. Chapman e Callegaro, ao reler quatro revisões, encontram discordância sobre a teoria, as perguntas, a escala e a conta, e sugerem tratar "Kano" como uma família de práticas, e não como um método [@chapman2022, p. 28-29].

**O que fazer com o indiferente?** O estudo de Pequim o trata como fraqueza a transformar em encanto [@zhu2025]. A leitura mais comum em equipes é cortar. As duas pulam uma etapa, que é descobrir **por que** saiu indiferente: desinteresse, texto confuso, item invisível ou dois públicos que se anulam. Cada causa pede uma ação diferente, e a tabela dá a todas o mesmo nome.

**Vale dar números às classes?** Os coeficientes facilitam a conta e escondem a mistura. A demonstração desta aula mostra que dois públicos opostos cabem no mesmo ponto. O debate útil é sobre o que publicar ao lado do ponto.

## Três perguntas abertas e como investigar cada uma
::: aberto As mesmas pessoas mudam de classe com o tempo de uso?
O que existe compara grupos diferentes em datas diferentes. Borgianni afirma não ter encontrado estudo com medidas repetidas nas mesmas pessoas [@borgianni2018, p. 573].

**Método.** Um painel: as mesmas 150 pessoas respondem na primeira semana de uso, aos três meses e aos doze. Compare com um grupo que responde uma vez só, para separar costume de cansaço com o questionário. **Dado.** Classe, tempo e frequência de uso reais. **Ameaça.** Quem abandona o serviço sai do painel, e a saída pode ser causada pela falta de um básico. Registre o motivo de cada saída.
:::

::: aberto A classe prevê o que as pessoas fazem?
Quase tudo o que foi lido para esta aula para na satisfação declarada. Falta ligar a classe a comportamento: ficar, voltar, reclamar, recomendar.

**Método.** Classifique dez itens antes de mudar o serviço. Depois retire ou melhore alguns deles por sorteio, em unidades diferentes, e meça reclamações e retorno. **Previsão que pode falhar.** Retirar um obrigatório aumenta reclamações mais do que retirar um que encanta, para o mesmo ganho declarado. **Limite ético.** Nunca retire um item de segurança, de acessibilidade ou exigido por lei. Prefira testar a **melhora** à retirada.
:::

::: aberto Quantos "obrigatórios" ninguém percebe?
O questionário não alcança a falha silenciosa. Quanto do que sustenta um serviço está nessa zona?

**Método.** Em um serviço, liste os incidentes graves dos últimos dois anos e o item cuja falta causou cada um. Depois peça a usuários e à equipe de operação que classifiquem esses itens. **Medida.** A proporção de incidentes causados por itens que os usuários chamam de indiferentes. **Ameaça.** Incidente registrado é o que alguém notou, de modo que a conta subestima o problema.
:::

## O que faria esta aula mudar de conclusão
Três resultados mudariam o que foi dito aqui. Um teste de repetição com itens conhecidos, em vários produtos, com concordância acima de 90% nas cinco respostas, reabilitaria a classe individual. Um painel com as mesmas pessoas mostrando a passagem de encanto a obrigação na maioria dos itens tornaria a regra do tempo confiável. E um experimento em que a ordem por ganho superasse a ordem por perda em retorno e reclamação, com o básico instável, derrubaria a preferência desta aula por cuidar da falta primeiro.

## Como defender um investimento que ninguém vai elogiar
A dona da pousada gastou três semanas no aquecedor, e a temporada passou sem um comentário. Na reunião seguinte, alguém pergunta o que aquilo rendeu. Quem cuida do obrigatório vive essa cena, e a pior hora para explicar é depois.

Combine **antes** três frases, por escrito, com quem decide. A primeira diz o que será protegido: "nenhum hóspede fica sem água quente na temporada". A segunda diz qual sinal observar, e ele mede falha, e não elogio: "quantas noites o aquecedor parou, e em quanto tempo voltou". A terceira diz o que a ausência de notícia significa: "se ninguém falar da água, deu certo".

Com isso, o silêncio vira resultado. Em serviços digitais, o sinal de falha costuma ter meta e dono, assunto de [aula:slxkpi]. O cuidado está na escolha do que vigiar: vigie o obrigatório pela **falha**, o proporcional pelo **nível** e o que encanta pela **lembrança espontânea** das pessoas. Um painel com uma medida só para os três repete, em outro lugar, a pesquisa de uma pergunta só.

Há um efeito colateral conhecido em equipes. Quem mantém o que não aparece recebe menos crédito do que quem lança novidade. Se a avaliação das pessoas usa só elogios de clientes, ela castiga justamente quem sustenta a casa. O remédio é gerencial e barato: ponha o obrigatório bem mantido na lista de resultados do trimestre, com o nome de quem o manteve.

## Leve isto para a segunda-feira
1. **Acrescente a segunda pergunta** a uma pesquisa que já existe. "E se isto não estivesse aqui, como você ficaria?" cabe em qualquer conversa e não exige método nenhum.
2. **Escreva a lista do que não se vota**: lei, segurança, acessibilidade e o que falha em silêncio. Faça isso antes da pesquisa, com quem entende de cada assunto.
3. **Anote o palpite** de cada pessoa da equipe antes de abrir os resultados.
4. **Publique as quatro contagens**, o público e quem ficou fora. A classe vencedora vai depois, se a distância passar de duas vezes o erro.
5. **Declare a regra de ordem** em uma frase, com o que faria você trocá-la.

## Quando não usar
Não use para decidir segurança, direito ou saúde. Não use com menos de vinte pessoas para anunciar classes; com esse número, converse. Não use para itens que ninguém do público consegue imaginar: mostre um protótipo primeiro. E não use para encerrar uma discussão. O melhor resultado que esta aula viu o método produzir foi uma dona de pousada que parou de perguntar só do que as pessoas gostam.
