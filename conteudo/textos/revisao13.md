# ideia
## Reconhecer o problema é uma habilidade à parte
Em cada aula deste nível, o título já dizia qual ideia usar. Quem fez o exercício de portas sabia que a resposta tinha uma porta. O trabalho real tira essa pista. A primeira pergunta deixa de ser "como se faz?" e passa a ser "do que se trata?".

::: definicao Três competências que a revisão separa
Diante de um trecho de código e de uma mudança que alguém quer fazer:
- **reconhecer** é dizer qual ideia está em jogo, e também quando nenhuma está;
- **resolver** é executar a técnica que a ideia pede;
- **justificar** é ligar as duas a um custo: que mudança fica mais barata, e o que se paga por isso.
:::

A divisão é desta aula. Ela serve para interpretar erros. Quem reconhece e não resolve precisa refazer o exercício daquela aula. Quem resolve sem ter reconhecido, porque alguém deu a dica, precisa de casos misturados. Quem faz os dois e não justifica vai perder a discussão na revisão de código, mesmo tendo razão.

O calendário das revisões, ou seja, quando voltar e com que intervalo, é a ciência de [aula:revisao14]. Aqui a pergunta é outra: *o que* muda na cabeça de quem aprende desenho de código, e como saber se mudou.

## O que uma pessoa experiente sabe e não percebe que sabe
Em 1984, Elliot Soloway e Kate Ehrlich deram nome a duas coisas que programadores experientes têm e iniciantes ainda não [@soloway1984, p. 595].

- **Planos.** Trechos típicos com um propósito, como somar em um laço ou procurar um item. Quem tem o plano lê seis linhas como uma palavra.
- **Regras do discurso.** Convenções que ninguém executa e todo mundo espera: o nome da variável diz o que ela guarda; se há um teste, a condição pode mesmo acontecer; nada está ali sem efeito.

As regras do discurso fazem o papel que a etiqueta faz em uma conversa. Um programa pode estar certo e ser difícil de ler porque desrespeita uma delas [@soloway1984, p. 595].

As ideias deste nível são os dois tipos de conhecimento, em escala maior. "Porta e adaptador" é um plano: quem o conhece vê duas classes com os mesmos métodos e já sabe qual pergunta fazer. "Um método chamado `todas` devolve objetos do domínio" é uma regra do discurso, e foi ela que o adaptador do prédio quebrou nesta aula.

## O que as pessoas chamam de código bom
Se desenho é julgamento, vale saber o que os juízes olham. Börstler e colegas entrevistaram 34 profissionais, docentes e estudantes da Europa e dos Estados Unidos, e pediram que cada um levasse um exemplo de código bom e um de ruim. Legibilidade e estrutura foram as propriedades mais citadas. A meta que mais aparecia no fim das frases era a compreensão: o código é bom *porque* se entende [@borstler2023, p. 1].

A experiência muda a lista. Entre quem não tinha experiência profissional, três categorias concentravam 82% das justificativas. Com alguma experiência, 70,5%. Com muita, 57,9% [@borstler2023, p. 17]. O olhar se alarga. O grupo mais experiente também foi quem ligou legibilidade a manutenção; nos outros, essa ligação quase não apareceu [@borstler2023, p. 17].

São poucas pessoas por grupo, e os autores alertam que algumas das propriedades mais importantes continuam sem definição clara [@borstler2023, p. 1]. Para a sua revisão, sobra uma pergunta útil. Depois de dizer "não gostei", complete a frase: *porque isso atrapalha tal mudança*. Se só saem palavras como "limpo" e "bonito", a competência que falta é a terceira.

## Saber a teoria muda pouco o que se valoriza
Seria natural esperar que os anos de estudo ajustassem os critérios. Um estudo com mais de 300 participantes de 21 instituições em quatro países comparou estudantes no começo do curso, estudantes no fim e docentes. Com a formação, os desenhos ficaram mais gráficos e padronizados, e as pessoas passaram a notar melhor a ambiguidade do enunciado. A importância dada a cada critério de desenho quase não mudou [@tenenberg2005, p. 143].

A educação em qualidade de código também é jovem. Keuning, Jeuring e Heeren acharam 195 publicações entre 1976 e 2022, com interesse claramente crescente na última década [@keuning2023, p. 1 e 3]. Muito do que se recomenda em sala, e nesta aula, ainda se apoia em estudos pequenos. A parte "Quebre de propósito" diz onde.

# imagine
A geladeira de domingo acerta no essencial: nenhum ingrediente vem com o nome da receita, e a pessoa precisa reconhecer o que cada coisa permite fazer.

Ela engana em um ponto. Na cozinha, o erro aparece no jantar. No desenho de código, a conta chega meses depois, para outra pessoa, quando alguém pede uma mudança. Sem essa resposta rápida, a experiência pode se acumular sem ensinar. É por isso que a aula pede que você escreva a previsão e só depois confira.

E ela esconde quem prova a comida. Duas pessoas à mesa podem discordar do sal, e as duas têm paladar. Com desenho acontece igual, e a parte "Veja rodar" mostra quantas pessoas à mesa são necessárias para confiar no veredito.

# preveja
## O nome convence antes da linha
Leia uma vez, no ritmo normal, e diga o que sai na tela.

```python rodar
def mais_barato(precos):
    escolhido = precos[0]
    for preco in precos:
        if preco > escolhido:
            escolhido = preco
    return escolhido


print(mais_barato([30, 90, 50]))
```

Quem respondeu 30 está em boa companhia. O nome da função e o formato do laço anunciam um plano conhecido, e o olho completa o resto. O sinal `>` está escrito com todas as letras, e é justamente ele que passa.

Foi esse o experimento de Soloway e Ehrlich. Eles fizeram pares de programas que diferiam em uma convenção. Eram quatro tipos de par. Em um deles, o nome combinava com o que o laço fazia em uma versão, e na outra um `Max` guardava o mínimo. A tarefa era completar uma linha em branco [@soloway1984, p. 598]. Com a convenção respeitada, 88% de acerto. Com a convenção quebrada, 31% [@soloway1984, p. 603].

```svg alt="Duas barras: 88% de acerto quando o programa segue as convenções e 31% quando quebra uma delas" legenda="Em cada par, os programas têm quase o mesmo tamanho e a mesma forma. Muda uma convenção, como o nome. Dados de Soloway e Ehrlich, 1984."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="20" y="28" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Acertos ao completar uma linha</text><rect x="70" y="66.8" width="100" height="123.2" rx="4" fill="#34d399" fill-opacity=".85"/><text x="120" y="57.8" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">88%</text><text x="120" y="212" font-size="15" fill="#e6edf3" text-anchor="middle">convenção mantida</text><text x="120" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">ex.: Max = máximo</text><rect x="230" y="146.6" width="100" height="43.4" rx="4" fill="#fb8b8b" fill-opacity=".85"/><text x="280" y="137.6" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">31%</text><text x="280" y="212" font-size="15" fill="#e6edf3" text-anchor="middle">convenção quebrada</text><text x="280" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">ex.: Max = mínimo</text><path d="M40 50V190H370" fill="none" stroke="#a9b7c6" stroke-width="2"/></svg>
```

O resultado que mais importa vem depois. Estudantes avançados foram melhores do que iniciantes nos programas convencionais. Nos outros, a vantagem desapareceu: não houve diferença significativa entre os dois grupos [@soloway1984, p. 603]. E os erros não eram aleatórios. Dois terços deles, 257 em 390, eram exatamente a resposta que estaria certa se o programa seguisse a convenção [@soloway1984, p. 603].

A experiência, portanto, não é uma lente que melhora tudo. Ela é uma aposta no costume. Paga muito quando o código segue o costume e cobra quando não segue. É a mesma armadilha de `AgendaDoPredio`: os nomes certos fizeram o leitor conferir menos.

Um cuidado: "avançados" ali eram estudantes de programação com mais formação, e os programas cabiam em uma tela, em Pascal. O efeito é grande. Transportá-lo para um sistema de 200 mil linhas é inferência.

## Quatro previsões que costumam falhar

| Previsão comum | O que os estudos mostram |
|---|---|
| "Quem é experiente lê de cima para baixo, com calma" | em um estudo, iniciantes seguiram a ordem do texto em 70% dos movimentos dos olhos ao ler código, e profissionais em 60% [@busjahn2015, p. 2] |
| "A ordem de leitura vem da pessoa" | em uma repetição com 31 participantes, a organização do código pesou mais do que a experiência [@peitek2020, p. 1] |
| "Um desenho bom é bom para todo mundo" | o desenho com responsabilidade distribuída ajudou consultores seniores e atrapalhou juniores e estudantes [@arisholm2004] |
| "Se está legível, foi entendido" | legibilidade e compreensão nem sempre andam juntas [@wyrich2023, p. 4] |

A terceira linha merece atenção de quem lidera. Arisholm e Sjøberg contrataram 99 consultores por um dia e incluíram 59 estudantes. Todos fizeram as mesmas mudanças em duas versões do mesmo sistema. Em uma, uma classe central mandava nas outras. Na outra, o controle era distribuído, como recomendam os livros. As pessoas mais hábeis gastaram menos tempo na versão distribuída; as menos experientes tiveram sérias dificuldades nela e foram muito melhor na centralizada [@arisholm2004].

A pergunta "qual desenho é melhor?" ficou incompleta. Melhor para a equipe que vai mantê-lo, e com que plano para ensiná-la?

# rodar
## O seu caderno de erros já contém o diagnóstico
Faça a revisão misturada e anote, para cada caso, qual ideia estava em jogo e qual você disse. A nota final é o dado menos interessante. O programa mostra o que mais se tira das mesmas anotações.

```python rodar
from collections import Counter

caderno = [
    ("coesão", "coesão"),
    ("camadas", "porta"),
    ("agregado", "agregado"),
    ("porta", "porta"),
    ("camadas", "porta"),
    ("contexto", "agregado"),
    ("coesão", "camadas"),
    ("porta", "porta"),
    ("camadas", "camadas"),
    ("contexto", "contexto"),
    ("agregado", "agregado"),
    ("camadas", "porta"),
]

certas = sum(era == disse for era, disse in caderno)
print(f"acertos: {certas} de {len(caderno)}")
trocas = Counter((era, disse) for era, disse in caderno if era != disse)
for (era, disse), vezes in trocas.most_common():
    print(f"{vezes}x era {era}, e você disse {disse}")
total = Counter(era for era, _ in caderno)
certo = Counter(era for era, disse in caderno if era == disse)
for ideia in sorted(total):
    print(f"{ideia:9} {certo[ideia]} de {total[ideia]}")
```

Sete de doze parece "preciso rever tudo". As trocas dizem outra coisa. Três dos cinco erros são o mesmo: diante de um problema de camada, a pessoa respondeu porta. Ela não esqueceu cinco assuntos. Ela tem uma fronteira mal desenhada entre dois.

O remédio muda. Reler a aula de camadas e depois a de portas separa de novo o que já estava separado. O que ataca a troca é pôr dois casos lado a lado e procurar a diferença que decide. Para este par: *a mudança pedida é trocar a técnica de um lugar só, ou proteger a regra de uma técnica que pode ser trocada inteira?* A primeira pede uma camada, [aula:camadas]; a segunda, uma porta, [aula:hexagonal].

A ideia de comparar casos tem apoio amplo fora da programação. Uma síntese de 57 experimentos encontrou vantagem média para quem aprende comparando casos, com muita variação entre os estudos, e resultado melhor quando o princípio é apresentado *depois* da comparação, e não antes [@alfieri2013]. Por isso, nesta revisão, tente nomear a diferença antes de abrir a aula que a explica.

## Achar tudo não é o mesmo que distinguir
Três pessoas revisaram os mesmos 40 trechos, metade com um problema de acoplamento. Ana achou 18 dos 20. Bia, 12. Quem tem o melhor olho?

Falta metade da informação: quantos trechos sem problema cada uma acusou. A **teoria da detecção de sinais**, que nasceu para separar o que a pessoa percebe da facilidade com que ela diz "sim", dá dois números. Sejam $H$ a proporção de problemas achados, $F$ a de alarmes falsos e $z$ a função que transforma uma proporção na posição correspondente da curva normal:

$$ d' = z(H) - z(F), \qquad c = -\tfrac{1}{2}\,\bigl(z(H) + z(F)\bigr) $$

O primeiro mede a **separação** entre os dois tipos de trecho. O segundo, o **limiar**: negativo em quem acusa por qualquer coisa, positivo em quem só fala com certeza.

```python rodar
from statistics import NormalDist

z = NormalDist().inv_cdf


def medir(achou, com_problema, alarmes, sem_problema):
    acerto = (achou + 0.5) / (com_problema + 1)
    falso = (alarmes + 0.5) / (sem_problema + 1)
    return z(acerto) - z(falso), -(z(acerto) + z(falso)) / 2


for nome, conta in {
    "Ana ": (18, 20, 16, 20),
    "Bia ": (12, 20, 2, 20),
    "Caio": (18, 20, 6, 20),
}.items():
    separa, limiar = medir(*conta)
    print(
        f"{nome} achou {conta[0]} de 20, alarmes falsos {conta[2]:2}"
        f" | separação {separa:.2f} | limiar {limiar:+.2f}"
    )
```

```svg alt="Gráfico com alarmes falsos no eixo horizontal e problemas achados no vertical. Ana está perto da diagonal, no alto à direita; Bia e Caio estão longe da diagonal, à esquerda" legenda="Quanto mais longe da linha tracejada, melhor a pessoa separa. Andar pela curva verde muda só a facilidade de acusar, sem melhorar o olho."
<svg viewBox="0 0 400 285" font-family="system-ui"><rect width="400" height="285" fill="#0f1419"/><path d="M70 30V220H362" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M70 220L350 40" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><path d="M70 220L76 156L81 135L87 121L92 111L98 102L104 95L109 89L115 84L120 80L126 76L132 73L137 70L143 67L148 65L154 62L160 60L165 58L171 57L176 55L182 54L188 53L193 51L199 50L204 49L210 48L216 48L221 47L227 46L232 45L238 45L244 44L249 44L255 43L260 43L266 42L272 42L277 42L283 42L288 41L294 41L300 41L305 41L311 41L316 40L322 40L328 40L333 40L339 40L344 40L350 40" fill="none" stroke="#34d399" stroke-width="2" stroke-opacity=".6"/><circle cx="294" cy="58" r="7" fill="#fb8b8b"/><text x="280" y="64" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">Ana</text><circle cx="98" cy="112" r="7" fill="#6aaeff"/><text x="110" y="118" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Bia</text><circle cx="154" cy="58" r="7" fill="#34d399"/><text x="164" y="80" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">Caio</text><text x="222" y="190" font-size="15" fill="#a9b7c6" text-anchor="start">quem chuta fica aqui</text><text x="210" y="250" font-size="15" fill="#e6edf3" text-anchor="middle">alarmes falsos</text><text x="210" y="272" font-size="15" fill="#a9b7c6" text-anchor="middle">cada ponto, uma pessoa</text><text x="20" y="22" font-size="15" fill="#e6edf3" text-anchor="start">problemas achados</text></svg>
```

Ana acha quase tudo porque acusa quase tudo: a separação dela é a menor das três. Bia deixa passar 8, e mesmo assim distingue muito melhor. Caio tem os dois lados. As contas somam meio ponto a cada contagem para que 0 ou 20 em 20 não gerem infinito.

Isso corrige um vício de revisão. Quem acabou de aprender uma ideia passa a vê-la em toda parte, e os acertos sobem junto com os alarmes. A pessoa sente que melhorou, e só o limiar mudou. Para medir separação, a sua lista de casos precisa ter trechos em que a resposta certa é **nenhuma**. O desafio desta aula tem um: não havia porta a criar.

## Quantas pessoas para confiar em uma nota de desenho
Chame de **confiabilidade** $r$ a correlação esperada entre as notas de duas pessoas que avaliam os mesmos projetos. Se uma sozinha tem $r = 0{,}4$, a média de várias é mais firme. Quanto?

```python rodar
import math
import random


def previsto(r, k):
    return k * r / (1 + (k - 1) * r)


def correlacao(a, b):
    n, ma, mb = len(a), sum(a) / len(a), sum(b) / len(b)
    cov = sum((x - ma) * (y - mb) for x, y in zip(a, b)) / n
    return cov / math.sqrt(sum((x - ma) ** 2 for x in a) / n * sum((y - mb) ** 2 for y in b) / n)


def simular(r, k, projetos=20_000):
    sorteio = random.Random(13)
    ruido = math.sqrt((1 - r) / r)

    def painel(verdade):
        return sum(verdade + sorteio.gauss(0, ruido) for _ in range(k)) / k

    verdades = [sorteio.gauss(0, 1) for _ in range(projetos)]
    return correlacao([painel(v) for v in verdades], [painel(v) for v in verdades])


for k in [1, 2, 4, 6, 10]:
    print(f"{k:2} pessoas: fórmula {previsto(0.4, k):.2f}, simulação {simular(0.4, k):.2f}")
```

A fórmula está provada na parte seguinte, e a simulação serve de conferência. Com confiabilidade individual de 0,4, valor inventado e plausível para "dê uma nota ao desenho", são necessárias seis pessoas para chegar a 0,8. O ganho de cada pessoa a mais encolhe.

Há dado real sobre o tamanho do problema. Setenta profissionais avaliaram a facilidade de manutenção de arquivos Java, ao menos três por arquivo. Em 17% dos arquivos, a discordância foi substancial [@borg2024, p. 3]. Uma pessoa só, ainda que ótima, é um termômetro com folga.

## Comparar dois é mais robusto do que dar nota a um
Parte da discordância não é sobre o projeto. É sobre a régua: uma pessoa rigorosa dá 6 ao que outra dá 8. Se cada uma avalia só alguns projetos, quem caiu com a rigorosa sai perdendo.

O **julgamento comparativo** contorna isso. Em vez de dar nota, a pessoa vê dois trabalhos e diz qual é melhor. Muitas comparações, de várias pessoas, são combinadas por um modelo que estima uma posição para cada trabalho [@verhavert2017]. O programa compara os dois métodos com o mesmo número de decisões por pessoa. Cada pessoa vê 6 dos 12 projetos, e o que varia é a diferença de rigor entre elas.

```python rodar
import random


def ordem_certa(notas, verdade):
    pares = [(i, j) for i in range(len(verdade)) for j in range(i)]
    pontos = sum(
        1
        if (notas[i] - notas[j]) * (verdade[i] - verdade[j]) > 0
        else 0.5
        if notas[i] == notas[j]
        else 0
        for i, j in pares
    )
    return pontos / len(pares)


def bradley_terry(vitorias, n, voltas=60):
    forca = [1.0] * n
    for _ in range(voltas):
        nova = []
        for i in range(n):
            venceu = 0.5 + sum(vitorias[i][j] for j in range(n))
            peso = 1 / (forca[i] + 1) + sum(
                (vitorias[i][j] + vitorias[j][i]) / (forca[i] + forca[j]) for j in range(n)
            )
            nova.append(venceu / peso)
        forca = nova
    return forca


def rodada(severidade, sorteio, n=12, juizes=12, vistos=6):
    verdade = [sorteio.gauss(0, 1) for _ in range(n)]
    notas, vitorias = [[] for _ in range(n)], [[0] * n for _ in range(n)]
    for _ in range(juizes):
        rigor = sorteio.gauss(0, severidade)
        lote = sorteio.sample(range(n), vistos)
        for i in lote:
            notas[i].append(verdade[i] - rigor + sorteio.gauss(0, 1))
        for _ in range(vistos):
            i, j = sorteio.sample(lote, 2)
            melhor = verdade[i] + sorteio.gauss(0, 1) > verdade[j] + sorteio.gauss(0, 1)
            vitorias[i if melhor else j][j if melhor else i] += 1
    medias = [sum(x) / len(x) if x else 0 for x in notas]
    return ordem_certa(medias, verdade), ordem_certa(bradley_terry(vitorias, n), verdade)


def media(severidade, vezes=200):
    sorteio = random.Random(13)
    juntos = [rodada(severidade, sorteio) for _ in range(vezes)]
    return [sum(coluna) / vezes for coluna in zip(*juntos)]


for severidade in [0, 1, 2]:
    nota, par = media(severidade)
    print(f"rigor varia {severidade}: nota acerta {nota:.0%} da ordem, pares acertam {par:.0%}")
```

```svg alt="Duas linhas. A da nota cai de 86% para 78% quando a diferença de rigor cresce; a da comparação em pares fica em 83%" legenda="À esquerda, a nota ganha. À direita, perde. A linha dos pares não se mexe porque o rigor de cada pessoa pesa igual nos dois lados da comparação. Mundo inventado."
<svg viewBox="0 0 400 275" font-family="system-ui"><rect width="400" height="275" fill="#0f1419"/><path d="M60 40V210H360" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M90 82L200 98L310 146" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="none"/><circle cx="90" cy="82" r="6" fill="#fb8b8b"/><circle cx="200" cy="98" r="6" fill="#fb8b8b"/><circle cx="310" cy="146" r="6" fill="#fb8b8b"/><text x="90" y="69" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">86%</text><text x="310" y="171" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">78%</text><path d="M90 106L200 106L310 106" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="8 5"/><circle cx="90" cy="106" r="6" fill="#34d399"/><circle cx="200" cy="106" r="6" fill="#34d399"/><circle cx="310" cy="106" r="6" fill="#34d399"/><text x="310" y="93" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">83%</text><text x="84" y="186" font-size="15" fill="#fb8b8b" text-anchor="start">nota de 1 a 10</text><text x="84" y="164" font-size="15" fill="#34d399" text-anchor="start">qual dos dois é melhor</text><text x="90" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">nenhuma</text><text x="200" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">média</text><text x="310" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">grande</text><text x="210" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">diferença de rigor entre as pessoas</text><text x="20" y="24" font-size="15" fill="#e6edf3" text-anchor="start">ordem dos projetos acertada</text></svg>
```

Leia as três linhas, e não só a última. Quando todo mundo usa a mesma régua, a nota ganha: ela carrega mais informação do que um "este é melhor". Quando o rigor varia muito, a nota piora e o par fica onde estava, porque o rigor de quem julga se cancela dentro de cada comparação. Os números dependem do que foi inventado aqui. O cancelamento, não.

Em avaliações educacionais reais, 27 conjuntos de trabalhos julgados assim tiveram confiabilidade média de 0,80, com cerca de 27 comparações por trabalho [@verhavert2017]. É esse o preço: muitas decisões pequenas. Não encontramos, nesta busca, um estudo que aplicasse o método a desenho de software.

# linhas
## Como uma pessoa experiente percorre estas vinte linhas
A explicação linha a linha da aula segue a ordem do arquivo. É uma boa ordem para explicar e uma ordem rara para entender.

Burkhardt, Détienne e Wiedenbeck observaram 28 especialistas e 21 iniciantes em orientação a objetos lendo um programa de tamanho realista [@burkhardt1998, p. 2]. Os dois grupos abriam quase os mesmos arquivos. O caminho é que diferia. Especialistas partiam de uma hipótese sobre o que o programa fazia e desciam para confirmá-la, guiados por várias pistas ao mesmo tempo. Iniciantes seguiam mais a execução, passo a passo [@burkhardt1998, p. 1].

Aplicado ao código da aula, o caminho de quem tem experiência seria perto disto:
1. A última linha: o que o programa promete mostrar.
2. `reservar`: a decisão. Duas perguntas sobem: o que é "estar" em `todas()`, e quem garante o `guardar`?
3. `Reserva`, por causa do `in`: a igualdade é por conteúdo? O `frozen=True` responde.
4. `AgendaNaMemoria`, só para conferir se cumpre o que a regra supôs.

Repare que as perguntas vêm antes das linhas. Você pode treinar isso: tape o corpo das funções, escreva o que espera encontrar e descubra. O que surpreender é o que a sua leitura estava completando sozinha.

Na revisão de código, o quadro é parecido. Dez pessoas experientes foram acompanhadas em 25 revisões reais. Elas começam montando contexto, montam na cabeça uma versão esperada ou ideal da solução e comparam a mudança com ela [@goncalves2025, p. 1]. Daí uma consequência: quem não tem uma solução alternativa na cabeça só consegue revisar a superfície.

## O que o cérebro faz quando lê código
Há um debate simpático sobre programar ser "uma língua". Ivanova e colegas mediram a atividade cerebral de pessoas lendo pequenos programas em Python e em uma linguagem gráfica infantil, e compararam com problemas de mesmo conteúdo escritos em frases. A rede usada em lógica, matemática e tarefas exigentes respondeu forte ao código. A rede da linguagem respondeu pouco ou nada [@ivanova2020].

O estudo teve 24 e 19 participantes e trechos curtos, sem funções nem objetos, e os autores avisam que programas maiores podem recrutar outras áreas [@ivanova2020]. Ele não diz como ensinar. Diz que ler código gasta a mesma atenção disputada por qualquer outro raciocínio difícil. Convenções e nomes bons servem para poupá-la.

## Por que a média de várias pessoas é mais confiável
A fórmula usada em "Veja rodar" é conhecida como Spearman-Brown, e cabe em poucas linhas.

::: teorema Confiabilidade da média de $k$ avaliações
Suponha que a nota da pessoa $j$ para o projeto $i$ seja $x_{ij} = t_i + e_{ij}$, em que $t_i$ é a qualidade do projeto, com variância $\sigma_t^2$, e os erros $e_{ij}$ são independentes entre si e de $t_i$, com média zero e variância $\sigma_e^2$. Seja $r$ a correlação entre as notas de duas pessoas. Então a correlação entre as médias de dois grupos de $k$ pessoas é
$$ r_k = \frac{k\,r}{1 + (k-1)\,r} $$
:::

::: demonstracao
Duas pessoas compartilham só o termo $t_i$. A covariância das notas é $\sigma_t^2$ e a variância de cada uma é $\sigma_t^2 + \sigma_e^2$, então $r = \sigma_t^2 / (\sigma_t^2 + \sigma_e^2)$.
A média de $k$ notas é $t_i$ mais a média de $k$ erros independentes, cuja variância é $\sigma_e^2 / k$. Pelo mesmo argumento, $r_k = \sigma_t^2 / (\sigma_t^2 + \sigma_e^2/k)$.
Da primeira igualdade, $\sigma_e^2 = \sigma_t^2 (1-r)/r$. Substituindo e cancelando $\sigma_t^2$:
$$ r_k = \frac{1}{1 + \frac{1-r}{k\,r}} = \frac{k\,r}{k\,r + 1 - r} = \frac{k\,r}{1 + (k-1)\,r} $$
:::

A hipótese frágil é a independência dos erros. Se as seis pessoas do time aprenderam com o mesmo livro, elas erram juntas, e a média repete o erro com mais confiança. A fórmula mede concordância consigo mesma, e não verdade. Seis pessoas que odeiam herança darão notas baixas, estáveis e talvez injustas.

## Uma régua que alguém consegue usar
Discordância também se reduz com critérios escritos. Stegeman, Barendsen e Smetsers construíram uma **rubrica** de qualidade de código para disciplinas iniciais: uma tabela com critérios nas linhas e níveis nas colunas, cada nível descrito em palavras. Foram três rodadas de teste com trabalhos reais, e as correções contam o que atrapalha. Palavras vagas como "confuso" saíram. O que um nível exigia precisou aparecer também nos seguintes [@stegeman2016, p. 3-4]. Os próprios autores avisam que ainda falta mostrar que as notas representam bem a habilidade de quem programa [@stegeman2016, p. 4].

A tabela abaixo é uma rubrica desta aula para as cinco ideias da revisão. Ela segue essas duas lições e não foi testada com ninguém além de você.

| Ideia | Ainda não | Reconhece | Justifica |
|---|---|---|---|
| Coesão | não diz por que as linhas estão juntas | aponta quem pediria cada mudança | mostra uma mudança real e quantos arquivos ela toca |
| Decisão escondida | o detalhe aparece em quem usa | nomeia o que está escondido | diz que troca ficou possível sem avisar ninguém |
| Camada | regra e técnica na mesma função | separa as duas | diz qual troca de técnica a camada contém, e qual não |
| Porta | a regra cita a tecnologia | a regra fala com operações do domínio | explica qual pressão pediu a porta, ou por que não criou |
| Valor e agregado | compara por posição ou por campo solto | escolhe igualdade por conteúdo ou por identidade | diz que regra ficaria quebrada se duas gravações se cruzassem |

A última coluna pede um fato sobre mudanças. É ela que separa quem decorou o padrão de quem sabe quando dispensá-lo.

## Duas pessoas experientes, dois vereditos, e alguém no meio
A fórmula trata a discordância como erro que a média apaga. Na revisão de código não há média: há uma pessoa esperando para saber o que fazer. A cena é composta e fictícia, com números inventados.

Um centro de meteorologia agrícola avisa produtores quando vai gear. Noel, há cinco meses na equipe, escreve a regra em 14 linhas: busca a temperatura na estação, compara com 3 graus, manda a mensagem. Dois comentários chegam na mesma tarde.

**Sílvio:** "A regra está falando com a estação. Isto pede uma porta."

**Marta:** "Por favor, sem porta para uma estação só. Deixe junto."

Noel cria a porta. Marta reprova. Noel junta. Sílvio reprova. Na terceira versão, ele põe a porta em um arquivo à parte, com um texto de meia página para agradar aos dois, e os dois comentam o texto. Passaram-se 11 dias. A primeira frente fria está prevista para daqui a 9. São 23 comentários, e em nenhum deles Sílvio e Marta falaram um com o outro.

### Cada veredito tem uma história
Sílvio passou quatro meses, em outro projeto, trocando de fornecedor de estações com a regra espalhada pelo código. Marta herdou um sistema em que somar chuva exigia abrir oito classes. Os dois acertam a coluna "Reconhece" da rubrica. Nenhum preencheu a última, a que pede **uma mudança real e quem a pediria**.

Noel, por sua vez, pensa que os dois discordam porque **ele** ainda não entendeu. É a leitura mais natural de quem chegou há pouco, e está errada. Ele também não perguntou, e tem razão de achar difícil: pedir que duas referências se entendam parece dizer que uma delas está atrapalhando.

### O que se viu em revisões divididas
Toshiki Hirao e colegas examinaram 49.694 revisões em duas comunidades de software aberto. Entre as versões que receberam mais de uma nota, de 15% a 37% tiveram notas contrárias. Quando as duas tinham a mesma força, 71% das mudanças acabaram entrando. Em 70% dos casos divididos, a nota negativa veio **depois** da positiva [@hirao2022, p. 1 e 2]. E em mais da metade das mudanças com notas fortes e opostas que entraram, a objeção se resolveu sem alterar o código: alguém convenceu alguém, ou bastou esperar a data certa [@hirao2022, p. 8].

O artigo abre com o outro final. Dois revisores discutiram por cinco dias o tamanho de uma mudança e não chegaram a acordo. Quem a tinha escrito não participou da conversa. Um mês depois desistiu, e nunca mais enviou nada àquele projeto [@hirao2022, p. 1]. É um caso, e o estudo não prova por que a pessoa saiu. São comunidades abertas, onde ir embora custa pouco. Em uma empresa, quem desiste costuma continuar na cadeira.

Juntos, os números tiram um peso de Noel. Divergir é comum, e boa parte se resolve **entre quem diverge**, e não com uma quarta versão.

### Uma conversa de quinze minutos, e o que ela tira
No décimo segundo dia, Noel escreve aos dois na mesma mensagem: "tenho dois pedidos contrários e consigo atender qualquer um. Que mudança cada um de vocês está tentando baratear? Podem me responder juntos até amanhã?".

Sílvio e Marta falam por telefone. Ele conta que há uma segunda fornecedora em teste para agosto, o que Marta não sabia. Ela conta que o limite de 3 graus já mudou três vezes neste ano, conforme a cultura, o que Sílvio não sabia. As duas mudanças existem. A resposta volta com uma assinatura só: uma função que recebe a temperatura e o limite, e um único ponto que fala com a estação. São 17 linhas. Pela rubrica, isso é uma porta. Pelo tamanho, é o que Marta queria.

A equipe tira dali três combinados. Todo comentário começa por **trava**, **sugestão** ou **gosto**, e só o primeiro segura a mudança. Trava traz a mudança real que ela protege. E, quando duas travas se contradizem, quem as escreveu tem um dia para se acertar, e quem escreveu o código espera sentado.

Custa algo. Parte do que se aprendia lendo a discussão em público agora acontece ao telefone, e por isso os dois passam a deixar um resumo de três linhas. Sílvio sente falta de "ganhar" discussões na frente da equipe, e reconhece isso rindo, uma semana depois. E a frase "é gosto" às vezes vai diminuir uma objeção que era boa.

::: exercicio Você é a segunda a comentar
Uma colega já escreveu na mudança de Noel: "extraia uma classe para o envio". Você discorda: o envio tem uma linha e não muda há dois anos. Escreva o seu comentário, em até quatro frases, sabendo que Noel vai ler os dois.
:::
::: solucao
Uma versão: "Noel, aguarde um pouco antes de mexer nisto. Renata, eu manteria o envio na função: é uma linha, e pelo histórico não muda há dois anos. Você está vendo alguma mudança chegando que eu não conheço? Se estiver, fico com a sua proposta; combinamos até amanhã às 12h e uma de nós escreve aqui a decisão."

**Correção, de 0 a 5.** Fala com quem discorda, e não por cima de quem espera (1). Diz a Noel o que fazer agora (1). Traz um fato que dá para conferir (1). Pergunta pela mudança real e aceita perder (1). Marca prazo e quem escreve a decisão (1).
:::

**Um degrau acima.** Uma principal conta quantas mudanças ficaram paradas entre duas aprovações contrárias, e trata esse número como defeito do processo, e não de quem envia. A diretora do centro nomeou Sílvio e Marta "referências" no mesmo dia, com a mesma palavra, e não disse quem fecha a questão quando os dois discordam. Noel descobriu essa lacuna sozinho, com uma geada chegando.

## Reconhecer não é consertar, e o retorno precisa chegar na hora
Keuning, Heeren e Jeuring registraram o que 133 estudantes fizeram em um tutor que pede para melhorar código já correto, dá dicas em camadas e confere cada passo. Quem já programava resolveu em média 92% dos problemas presentes [@keuning2020, p. 1]. A dificuldade ficou concentrada em simplificar decisões encadeadas [@keuning2020, p. 1]. E apareceu um custo: mesmo partindo de código que funcionava, erros de compilação e testes falhando continuaram comuns no caminho [@keuning2020, p. 9]. Reconhecer o problema não protege da quebra ao consertá-lo. Por isso o desafio desta aula manda fotografar as respostas antes.

O retorno sobre a *forma* também pode ser automático. Na dissertação de Caio Batista Oliveira, na UFCG, um teste não pergunta o que o programa responde, e sim como ele foi montado, por exemplo se usa uma função proibida. A ferramenta foi aplicada a 1.714 programas de estudantes para detectar algoritmos de ordenação [@oliveira2021]. Dá para fazer o mesmo com as ideias do nível: um teste que falha se `reservar` citar `sqlite3` responde em um segundo ao que uma colega responderia amanhã. Ele cobre a primeira coluna da rubrica. As outras duas pedem conversa, porque nenhum teste lê uma justificativa.

# quebre
## O adaptador do prédio como exemplo errado
A parte curta mostrou um código que roda, não reclama e está errado. Aulas assim usam um **exemplo errado**: a solução com defeito, para a pessoa achar e explicar. O recurso é popular. A evidência é menos animada do que a fama.

Comece pelo parente mais estudado, o **exemplo trabalhado**: ler uma solução passo a passo, em vez de tentar resolver do zero. Uma síntese em matemática encontrou efeito médio positivo, de 0,48 desvio-padrão. Os estudos que usaram só exemplos corretos tiveram efeito *maior* do que os que incluíram errados. E pedir explicações junto com o exemplo reduziu o ganho, ao contrário do que se costuma recomendar [@barbieri2023].

Em programação, Beege e colegas testaram 128 estudantes com exemplos de código que continham erros de sintaxe, de significado, os dois ou nenhum. Os de sintaxe ajudaram, quando a pessoa conseguia corrigi-los. Os de significado não mudaram o aprendizado: eram difíceis demais de achar e de corrigir para quem começava [@beege2021].

O erro do adaptador é de significado. Pelo estudo, ele seria a pior escolha para quem está no primeiro mês. Então por que a aula o usa? Porque você chegou ao nível 13, e porque o texto diz que há um erro, mostra a saída e o explica logo abaixo. A leitura desta aula, que não foi testada pelo estudo, é que a condição decisiva é conseguir *encontrar* o erro. Um exemplo errado que ninguém detecta ensina o erro.

::: debate O exemplo errado ajuda ou atrapalha?
Uma revisão brasileira sobre ensino de engenharia de software com exemplos, das universidades de Maringá e do Pampa, relata um estudo em que os errados funcionaram melhor do que os certos, talvez por exigirem mais processamento [@bonetti2025, p. 4]. A síntese de matemática aponta o contrário [@barbieri2023]. As duas coisas podem valer. Quem ainda não tem o plano correto gasta a atenção tentando descobrir se algo está errado. Quem já o tem usa o erro para afiar a fronteira.
A regra prática que concilia os dados: primeiro o certo, depois o errado **ao lado** do certo, e por fim o errado sozinho, sem aviso.
:::

A mesma revisão brasileira lista o que trava o uso em sala: esforço de quem prepara, falta de material de apoio e tempo para montar diagramas com defeito [@bonetti2025, p. 1]. A tese de Ghadah Almutairy, na Virginia Tech, que reúne estudos sobre exemplos trabalhados em programação, descreve o caminho recomendado entre ler e fazer: retirar passos aos poucos, deixando que a pessoa complete o que falta [@almutairy2022, p. 45]. Os exercícios da próxima parte seguem essa escada.

## Refatorar para facilitar a leitura às vezes funciona, e depende do caso
Se desenho bom facilita a compreensão, extrair um método deveria ajudar quem lê. José Aldo da Costa mediu isso em sua tese na UFCG, com rastreamento dos olhos de 32 iniciantes em Java. Em duas tarefas, a versão com o método extraído reduziu o tempo de 70% a 78,8%. Em três, melhorou a proporção de acertos [@costa2022]. O resumo da tese lista as tarefas em que houve ganho, o que indica que não foi em todas.

Junte com o estudo dos consultores. Extrair um método com bom nome cria um plano legível. Distribuir a decisão por oito classes cria uma viagem. As duas coisas aparecem em livros como "dividir". Para quem lê, são opostas.

## A assistente que resolve no lugar de quem aprende
Um experimento de 2026 sorteou 52 pessoas que programam para aprender uma biblioteca nova, com ou sem assistente de inteligência artificial. As que usaram a assistente foram 15,4% piores na prova de compreensão, sem ganho significativo de tempo [@shen2026, p. 2 e 9-10]. O modo de usar parece fazer diferença: quem delegou tudo aprendeu menos, e quem fez perguntas sobre conceitos preservou o aprendizado [@shen2026, p. 1 e 3]. Essa parte é mais fraca do que o sorteio, porque cada pessoa escolheu o próprio modo, e um dos grupos tinha só duas pessoas [@shen2026, p. 13].

O estudo mede uma tarefa, uma biblioteca e uma prova logo em seguida, e os autores apontam esses limites [@shen2026, p. 19]. Para esta revisão, a regra que sai daí é modesta: responda antes de perguntar à assistente, e pergunte a ela *por que*, e não *qual é*.

## O que é frágil em quase tudo isso
Uma revisão de 95 experimentos sobre compreensão de código, publicados entre 1979 e 2019, descreve o terreno em que esta aula pisa [@wyrich2023, p. 1]. Em 53,7% deles, todas as pessoas eram estudantes. Só 9,5% usaram apenas profissionais. Nas conferências, a mediana foi de 26 participantes [@wyrich2023, p. 17]. Cada equipe mede "compreender" de um jeito, com tempo, acerto, opinião ou sinais do corpo, e os resultados não se somam bem [@wyrich2023, p. 2].

Feitelson acrescenta os enganos de execução. O maior é o código que confunde sem querer: a pessoa erra por causa de uma armadilha que não era o assunto do estudo [@feitelson2021, p. 3]. E contar anos de experiência é uma medida fraca de habilidade; ele sugere avaliar a proficiência diretamente [@feitelson2021, p. 10].

| Estudo citado aqui | Quem participou | O que não autoriza |
|---|---|---|
| Convenções quebradas, 1984 | estudantes iniciantes e avançados | falar de profissionais em sistemas grandes |
| Movimento dos olhos, 2015 | 14 iniciantes e 6 profissionais | uma porcentagem para "especialistas" |
| Controle distribuído, 2004 | 99 consultores e 59 estudantes | dizer que vale depois de meses no mesmo sistema |
| Exemplos com erro, 2021 | 128 estudantes, começo do aprendizado | dizer que errado nunca ensina |
| Assistente, 2026 | 52 pessoas, uma sessão | prever o efeito de um ano de uso |

## Quando a ferramenta julga melhor do que a pessoa
Modelos treinados sobre as avaliações daqueles 70 profissionais acertam mais do que a pessoa média, e uma ferramenta comercial chegou ao mesmo nível [@borg2024, p. 1]. Leia a frase com a parte anterior na mão. A "verdade" usada para dar nota é a opinião da maioria das pessoas [@borg2024, p. 3]. Superar a pessoa média quer dizer concordar com o grupo mais do que uma pessoa sozinha concorda, e a fórmula de Spearman-Brown já previa que o grupo é mais estável. A ferramenta pode ser útil para apontar onde olhar. Ela não descobriu uma qualidade que as pessoas não viam. Parte da equipe do estudo trabalha na empresa que faz a ferramenta [@borg2024, p. 1].

# agora
## Exercícios, do reconhecimento à banca
Responda cada um por escrito antes de abrir a solução. Nos dois primeiros, anote o par "era, eu disse" para alimentar o seu caderno de confusões.

::: exercicio 1. Oito situações sem etiqueta
Diga qual ideia do nível está em jogo em cada uma, ou se nenhuma está.
1. Para mudar o valor da multa, alguém editou a tela, o relatório e o e-mail.
2. O teste da regra de desconto só roda com o banco ligado.
3. "Cliente" é quem compra, para vendas, e quem abre chamado, para suporte. A classe `Cliente` tem 60 campos.
4. Dois atendentes venderam o último ingresso no mesmo minuto.
5. Um script de 30 linhas, rodado uma vez por ano, lê um arquivo e imprime uma soma.
6. Trocaram a lista por um dicionário dentro da agenda, e doze arquivos pararam de funcionar.
7. O adaptador novo devolve `None` onde o antigo lançava um erro.
8. Quando o pedido é pago, o código do pedido chama estoque, e-mail e pontos, um por um.
:::
::: solucao
1. Coesão: a mesma decisão está em três lugares, [aula:coesao]. 2. Porta: a regra depende da técnica, [aula:hexagonal]. 3. Contexto: a mesma palavra com dois sentidos, [aula:contexto2]. 4. Agregado: falta um limite para a transação, [aula:agregado]. 5. Nenhuma. Separar em camadas custaria mais do que qualquer mudança provável. 6. Decisão escondida: quem usa conhecia o detalhe, [aula:ocultar]. 7. Combinado entre versões, [aula:substituir]. 8. Evento de domínio, se quem reage muda com frequência, [aula:eventodominio]; se são sempre os três e a ordem importa, as chamadas diretas podem ser a melhor resposta.
Os casos 2 e 7 costumam ser trocados. No 2, a porta não existe. No 7, ela existe e não diz tudo.
:::

::: exercicio 2. Complete o que falta
Uma solução parcial para o caso 6 já esconde a lista: a classe `Agenda` tem `_itens`. Faltam duas coisas: o nome da operação que os doze arquivos realmente precisam e o que ela devolve. Que informação você precisa buscar antes de decidir?
:::
::: solucao
Como cada um dos doze usa a lista. Se todos procuram uma reserva por dia, a operação é `do_dia(dia)` e devolve uma tupla de reservas. Se alguns contam e outros percorrem, são duas operações. O erro comum é criar `get_itens()`, que devolve a própria lista: o nome mudou, e o detalhe continua do lado de fora. O exercício retira um passo de um exemplo resolvido, em vez de pedir tudo de uma vez.
:::

::: exercicio 3. O revisor que acusa tudo
Em 50 trechos, 10 têm um problema de camada. Rui apontou 9 dos 10 e mais 27 dos 40 sem problema. Lina apontou 6 dos 10 e 2 dos 40. Sem calcular $d'$, qual proporção dos avisos de cada um está certa? Quem você poria para revisar, e em que situação escolheria o outro?
:::
::: solucao
Rui: 9 avisos certos em 36, 25%. Lina: 6 em 8, 75%. Para a revisão do dia a dia, Lina, porque três quartos do que ela diz merece ação. Rui seria útil em uma varredura antes de uma mudança perigosa, em que deixar passar custa muito e há tempo para descartar 27 alarmes. Os dois podem melhorar de formas diferentes. Rui precisa treinar com casos em que a resposta é "nenhuma". Lina precisa ver mais variações do problema que deixa escapar.
:::

::: exercicio 4. Quantas pessoas na banca
Duas pessoas avaliaram os mesmos projetos, e a correlação entre as notas foi 0,5. Quantas são necessárias para uma confiabilidade de 0,9? Vale a pena?
:::
::: solucao
Isole $k$ na fórmula: $k = r_k(1-r) / (r(1-r_k))$. Com $r = 0{,}5$ e $r_k = 0{,}9$, $k = 0{,}45/0{,}05 = 9$. Nove pessoas por projeto raramente se justificam. Vale mais elevar $r$: combinar critérios com exemplos de cada nível, treinar com três projetos já discutidos e trocar a nota geral por perguntas menores. Com $r = 0{,}7$, quatro pessoas já dão $2{,}8/3{,}1 \approx 0{,}90$.
:::

::: exercicio 5. Construa um par que ensina
Escolha a troca mais frequente do seu caderno. Escreva dois trechos de até dez linhas, iguais em tudo menos naquilo que decide entre as duas ideias. Peça a alguém que diga a diferença antes de você explicar.
:::
::: solucao
Um par para camada e porta. Primeiro trecho: uma função `relatorio(banco)` monta a frase e faz a consulta. Segundo: a função `relatorio(vendas)` só monta a frase, e outra faz a consulta. A diferença é *onde está a consulta*, e o assunto é camada. Para virar um caso de porta, o segundo trecho precisa de uma pressão: dois lugares de onde as vendas podem vir, com a regra pedindo `vendas.do_mes()`. Se a pessoa apontou outra diferença, como um nome ou o tamanho, o par tem mais de uma variação e ensina a coisa errada. Refaça.
:::

::: exercicio 6. Questão de qualificação
Um artigo fictício anuncia: "desenvolvedores experientes preferem arquitetura hexagonal". Trinta voluntários de uma comunidade sobre o tema leram dois programas, um hexagonal e um em camadas, e deram nota de 1 a 10. A média foi 8,1 contra 6,9, com $p = 0{,}01$. Liste quatro ameaças à conclusão e redesenhe o estudo.
:::
::: solucao
**Ameaças.** (1) Seleção: voluntários de uma comunidade sobre o padrão já gostam dele. (2) Construto: nota de preferência não é facilidade de manutenção, e legibilidade percebida pode não acompanhar a compreensão. (3) Material: um programa de cada tipo; a diferença pode vir do nome das variáveis, do tamanho ou do domínio. (4) Experiência tratada como rótulo, sem medir habilidade nem comparar com iniciantes, embora o título fale de experientes. Também conta a ordem de leitura, se todos leram o hexagonal primeiro.
**Novo desenho.** Recrutar em várias empresas e medir a habilidade com um teste curto e independente. Preparar quatro sistemas, cada um nas duas versões, com o mesmo comportamento e revisão cega dos nomes. Cada pessoa trabalha em dois sistemas, um de cada versão, em ordem sorteada, e faz uma *mudança*, não uma leitura. Medir tempo até passar nos testes e defeitos introduzidos. Registrar antes a hipótese e a análise, incluindo a interação entre habilidade e versão, que é onde um estudo anterior encontrou o efeito [@arisholm2004]. O resultado vale para uma primeira mudança em sistema desconhecido; o efeito de meses de convivência pede outro estudo.
:::

## Um roteiro de pesquisa que cabe em um semestre
**Pergunta.** Em uma turma ou equipe, praticar com pares de casos lado a lado melhora o reconhecimento de ideias de desenho mais do que praticar com os mesmos casos, um de cada vez?

**Pessoas.** De 40 a 60, sorteadas para dois grupos, com o mesmo tempo de estudo.

**Material.** Vinte e quatro trechos curtos: seis de coesão, seis de camada, seis de porta e seis sem problema. Duas pessoas de fora classificam todos antes; os trechos em que discordam saem.

**Medida.** Um teste com trechos novos, no fim e duas semanas depois. Calcular a separação $d'$ por ideia, e não só acertos. Guardar a tabela de confusões.

**Ameaças.** Quem elabora os pares pode ensinar demais no enunciado; use o mesmo texto nos dois grupos. O teste mede reconhecimento em trechos, e não desenho em projetos. A diferença entre grupos pode ser pequena, e 50 pessoas podem ser poucas para vê-la: publique o intervalo, além do sim ou não.

# lembrar
## O que está firme e o que é aposta

| Afirmação | Situação |
|---|---|
| Quebrar uma convenção derruba até quem tem experiência | medido, com efeito grande, em programas curtos e com estudantes |
| A média de várias avaliações independentes é mais confiável | provado, sob a hipótese de erros independentes |
| O melhor desenho depende de quem vai mantê-lo | medido em um experimento com profissionais, em um sistema |
| Exemplos trabalhados ajudam quem começa | medido com folga em matemática; em desenho de software, poucos estudos |
| Exemplos errados ajudam mais do que os certos | resultados divergentes |
| Comparar casos lado a lado ensina a distinguir | medido em várias áreas; para desenho de código, é transferência desta aula |

## O debate de hoje
::: debate Existe "o" bom desenho?
**Há propriedades medíveis.** Quem constrói ferramentas mostra que um índice automático concorda com o consenso de profissionais tanto quanto os melhores modelos treinados [@borg2024, p. 1].
**Depende de quem lê.** O experimento dos consultores mostra o mesmo código sendo melhor para uns e pior para outros [@arisholm2004], e as entrevistas mostram critérios que mudam com a experiência [@borstler2023, p. 17].
**Onde cada um tem razão.** Para achar os piores arquivos de um sistema, o consenso é alto e a ferramenta serve de primeira peneira. Para escolher entre dois desenhos razoáveis, a resposta depende da equipe e das mudanças previstas, e nenhuma das medidas citadas recebe essas duas informações. A conciliação é desta aula.
:::

Uma notícia animadora vem da UFCG. José Raul Andrade perguntou se estudantes conseguem avaliar a qualidade do código de colegas. A maioria produziu dicas úteis e parecidas com as de docentes, embora sem chegar ao ideal, e o código melhorou depois das dicas [@andrade2018]. Também pesaram a prática em dar retorno e a motivação. Você não precisa esperar anos para revisar código dos outros. Precisa revisar e conferir.

## Problemas em aberto
::: aberto Ensinar desenho com exemplos, e não só programação
A revisão das universidades de Maringá e do Pampa conclui que os exemplos trabalhados prometem para a engenharia de software e que faltam estudos para cobrir as lacunas que ela encontrou [@bonetti2025, p. 1].
**Pergunta.** A partir de que ponto da formação o exemplo errado passa a ajudar em decisões de desenho?
**Método.** Medir antes quem reconhece a versão correta; depois sortear exemplo certo ou errado dentro de cada faixa de conhecimento.
**Dado.** Reconhecimento e justificativa em casos novos, semanas depois.
**Ameaça.** Erros de desenho não têm uma resposta única. Só entram casos em que avaliadores independentes concordam.
:::

::: aberto Medir compreensão de um jeito comparável
Os 95 experimentos revisados por Wyrich e colegas usam tarefas e medidas tão variadas que é difícil comparar resultados, e falta pesquisa básica sobre o efeito dessas escolhas [@wyrich2023, p. 1]. Um caminho é repetir um mesmo estudo com três medidas diferentes, tempo, acerto e mudança bem-sucedida, e verificar se a conclusão se mantém. Se não se mantiver, parte da literatura discorda por causa da régua.
:::

::: aberto Aprender desenho quando a máquina escreve o código
O experimento com a assistente durou uma sessão e mediu uma biblioteca [@shen2026, p. 19]. Não se sabe o que acontece com o julgamento de desenho ao longo de anos em que a pessoa revisa mais do que escreve. A pergunta é urgente, porque revisar bem exige uma solução esperada na cabeça [@goncalves2025, p. 1], e é possível que ela se forme escrevendo.
:::

## Como usar esta revisão
1. Faça os casos sem consulta e escreva a resposta **e** o motivo.
2. Registre "era, eu disse". Olhe as trocas, e não a nota.
3. Para a troca mais comum, monte um par e nomeie a diferença antes de reler.
4. Inclua sempre casos em que a resposta é "nenhuma".
5. Revise código de outra pessoa com a rubrica, peça que ela revise o seu e discuta só os pontos de discordância.
6. Marque a próxima volta. Os intervalos estão em [aula:revisao14]; a construção que usa tudo junto, em [aula:projeto13].

O que mudaria esta aula: um estudo com profissionais mostrando que o treino de reconhecimento em trechos curtos não melhora as decisões em projetos. Nesse caso, a revisão deveria sair do caderno e acontecer só dentro de projetos reais, com alguém ao lado.
