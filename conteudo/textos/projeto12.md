# ideia
## Um agente bem preso ainda pode estar errado
A primeira passada construiu os controles: o agente lê e propõe, uma pessoa decide, a ferramenta perigosa não existe, e cada passo fica no registro. Os testes dela provam que ele não consegue **fazer** o que não deve. Falta a outra metade: a proposta dele presta? E quem está autorizado a dizer que sim?

::: definicao Prontidão de um fluxo com IA
Um fluxo está **pronto para uma etapa** quando três coisas existem ao mesmo tempo: uma medida do erro que mais importa, feita em condições parecidas com as do uso; uma meta escrita **antes** da medida; e uma pessoa com autoridade que aceita, por escrito, o erro que sobra. Falta qualquer uma, e a resposta é "ainda não".
:::

Repare na expressão "para uma etapa". Pronto não é uma qualidade do modelo. O mesmo modelo pode estar pronto para trabalhar em silêncio e longe de estar pronto para decidir sozinho.

O quadro de gestão de risco de IA do NIST, o instituto de padrões dos Estados Unidos, tem peças para as três. Pede desempenho demonstrado em condições semelhantes às de uso, com medidas documentadas [@nist1001, p. 29]. Pede que alguém determine se o sistema cumpre o que se propôs e se o uso deve seguir [@nist1001, p. 32]. E diz que a liderança executiva assume a responsabilidade pelas decisões sobre os riscos [@nist1001, p. 23]. O que ele não dá é o número: avisa que não prescreve a tolerância ao risco [@nist1001, p. 7]. Quem escreve o número é a sua empresa. É aí que a técnica encontra a política.

## O caso: a mensagem que não podia esperar
Saia do banco. A Águas da Serra Clara é uma empresa fictícia de abastecimento, e todos os números dela são inventados. Chegam 300 mensagens por dia. Vinte e duas pessoas leem cada uma e escolhem a fila: conta, falta de água, vazamento comum ou **risco**. Risco é a água perto da eletricidade, o esgoto dentro de casa, a água com cheiro de produto químico. São perto de 2% das mensagens, umas seis por dia. Uma mensagem de risco na fila comum espera até o dia seguinte.

A proposta é um agente igual ao da primeira passada: lê a mensagem, consulta o guia, propõe a fila. Quatro pessoas têm algo a ganhar ou a perder.

- **Helena** dirige o atendimento. Viu a demonstração, gostou e contou ao conselho que o sistema estaria no ar em março.
- **Cecília** responde pelo fluxo. É ela quem vai dizer se está pronto.
- **Josué** coordena as 22 pessoas do atendimento.
- **Rosana** atende há onze anos. É quem os colegas procuram quando a mensagem é estranha.

O teste usou 120 mensagens antigas, escolhidas com mais casos de risco do que a fila costuma ter. O modelo acertou a fila em 106, ou **88%**. Das 14 de risco, achou **9**.

Helena leu a primeira frase. Rosana, a segunda.

```svg alt="Quatro blocos empilhados: régua na base, depois medida, etapas e assinatura no topo, cada um com uma frase" legenda="Cada bloco se apoia no de baixo. Uma assinatura sobre uma medida errada, ou uma medida sobre rótulos errados, cai com o que está embaixo."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="80" y="14" width="240" height="58" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="200" y="39" font-size="18" fill="#f472b6" text-anchor="middle" font-weight="700">assinatura</text><text x="200" y="60" font-size="15" fill="#e6edf3" text-anchor="middle">quem aceita o que sobra</text><rect x="60" y="81" width="280" height="58" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="200" y="106" font-size="18" fill="#c084fc" text-anchor="middle" font-weight="700">etapas</text><text x="200" y="127" font-size="15" fill="#e6edf3" text-anchor="middle">uma porta entre elas</text><rect x="40" y="148" width="320" height="58" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="173" font-size="18" fill="#6aaeff" text-anchor="middle" font-weight="700">medida</text><text x="200" y="194" font-size="15" fill="#e6edf3" text-anchor="middle">o erro caro, com faixa</text><rect x="20" y="215" width="360" height="58" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200" y="240" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">régua</text><text x="200" y="261" font-size="15" fill="#e6edf3" text-anchor="middle">rótulos e regra conferidos</text></svg>
```

O resto da aula percorre a figura de baixo para cima: primeiro a régua, depois a medida, depois as etapas, e no topo a assinatura. As aulas [aula:confusao], [aula:limiar] e [aula:golden] tratam de cada peça sozinha. Aqui elas têm de caber em uma decisão, com data.

# imagine
A etiqueta com ponto de interrogação acerta no principal: uma proposta não é uma entrega. Acerta também em quem responde. Se o guarda-chuva for parar com a pessoa errada, a supervisora não diz que foi a etiqueta.

Ela engana em um ponto que esta aula persegue. No balcão, a supervisora vê o objeto **e** a etiqueta, e tem tempo para os dois. Depois de duzentas etiquetas certas, ela começa a ler só a etiqueta. O segundo par de olhos continua ali, e já não olha.

Há ainda o que a analogia não mostra. Quem escreveu as etiquetas antigas, com que o atendente novo aprendeu, foi alguém. Se uma parte delas estava errada, ele aprendeu o erro com perfeição. E ninguém perguntou a essa pessoa o que ela acha de ensinar quem talvez fique com o lugar dela.

# preveja
## Quatorze em quatorze ainda não prova
A meta para mensagens de risco é achar 90%. Preveja o que cada resultado permite dizer: 9 em 14; 14 em 14; 35 em 35; 71 em 73. Qual aprova, qual reprova e qual deixa a pergunta aberta?

```python rodar
from math import sqrt


def wilson(certos, casos, z=1.96):
    p, z2 = certos / casos, z * z
    centro = p + z2 / (2 * casos)
    folga = z * sqrt(p * (1 - p) / casos + z2 / (4 * casos**2))
    base = 1 + z2 / casos
    return (centro - folga) / base, (centro + folga) / base


def veredito(certos, casos, meta):
    baixo, alto = wilson(certos, casos)
    if alto < meta:
        return "reprova"
    return "passa" if baixo >= meta else "falta prova"


medidas = [
    ("acerto geral", 106, 120, 0.80),
    ("risco achado", 9, 14, 0.90),
    ("risco, corrigido", 14, 14, 0.90),
    ("risco, mais casos", 35, 35, 0.90),
    ("risco, mais casos", 71, 73, 0.90),
]
for nome, certos, casos, meta in medidas:
    baixo, alto = wilson(certos, casos)
    print(
        f"{nome:18} {certos:3}/{casos:<3} "
        f"{baixo:4.0%} a {alto:4.0%}  meta {meta:.0%}: "
        f"{veredito(certos, casos, meta)}"
    )
```

O programa usa o **intervalo de Wilson**, a faixa de taxas compatíveis com o que se viu. Lawrence Brown, Tony Cai e Anirban DasGupta recomendam esse intervalo, entre outros, para amostras pequenas, no lugar do que os livros introdutórios ensinam [@brown2001]. A regra compara a faixa inteira com a meta. Se até o lado alto fica abaixo, reprova. Se até o lado baixo alcança, passa. No meio, falta prova.

Três surpresas saem da tabela.

**Nove em quatorze já reprova.** A faixa vai de 39% a 84%. É larguíssima, e mesmo assim cabe inteira abaixo de 90%. Um conjunto pequeno consegue dizer não.

**Quatorze em quatorze não aprova.** Depois do conserto, o modelo pode achar as 14 e continuar compatível com uma taxa real de 78%. A equipe que comemora aqui está comemorando 14 mensagens.

**Trinta e cinco sem erro aprovam por pouco, e 71 em 73 também passam.** Com mais casos, a prova aguenta dois erros. Quem exige perfeição em amostra pequena compra menos segurança do que quem aceita dois erros em uma amostra maior.

## A conta que diz quantos casos faltam
A resposta "precisamos de mais casos" irrita quem tem data, e com razão, se vier sem número. O número existe.

::: teorema O mínimo de casos sem erro
Se nenhuma falha apareceu em $n$ casos, o limite superior de Wilson para a taxa de falha é $\dfrac{z^2}{n+z^2}$. Logo, para afirmar que a taxa fica abaixo de $\varepsilon$, são precisos pelo menos $n \ge z^2\,\dfrac{1-\varepsilon}{\varepsilon}$ casos, mesmo que o modelo não erre nunca.
:::

::: demonstracao
O limite superior de Wilson, para proporção observada $\hat p$, é
$$ \frac{\hat p + \frac{z^2}{2n} + z\sqrt{\frac{\hat p(1-\hat p)}{n} + \frac{z^2}{4n^2}}}{1 + \frac{z^2}{n}}. $$
Com $\hat p = 0$, a raiz vale $\frac{z}{2n}$. O numerador vira $\frac{z^2}{2n} + \frac{z^2}{2n} = \frac{z^2}{n}$. Dividindo por $1 + \frac{z^2}{n}$ e multiplicando em cima e embaixo por $n$, sobra $\frac{z^2}{n+z^2}$. Exigir $\frac{z^2}{n+z^2} \le \varepsilon$ equivale a $z^2 \le \varepsilon n + \varepsilon z^2$, isto é, $n \ge z^2\frac{1-\varepsilon}{\varepsilon}$.
:::

Com $z = 1{,}96$, são 35 casos para afirmar menos de 10% de perda, 73 para menos de 5% e 189 para menos de 2%. Outra conta conhecida, a exata para um lado só, pede 59 casos para 5%. As duas são honestas e respondem a perguntas um pouco diferentes. **Escolha a conta antes de ver os dados**, porque depois você escolherá a que aprova.

::: limite O que o intervalo não sabe
Ele supõe casos independentes e parecidos com os que virão. Se dez das 35 mensagens falam do mesmo cano estourado, valem quase como uma. Evan Miller mostra, em avaliações de modelos de linguagem, que o erro calculado com grupos de perguntas ligadas pode ser mais de três vezes o que a conta ingênua dá [@miller2024, p. 4]. E nenhuma conta corrige uma amostra tirada do ano passado para um sistema que atenderá no ano que vem.
:::

## A previsão que gente séria erra: "tem uma pessoa olhando"
Ben Green examinou 41 políticas que exigem supervisão humana sobre algoritmos do governo. Concluiu que elas se apoiam em uma suposição que quase ninguém testou, a de que as pessoas conseguem supervisionar bem. A pesquisa que ele reuniu aponta que, em geral, não conseguem. Daí vem uma segunda falha: a exigência dá legitimidade a sistemas ruins e deixa quem compra e quem vende fugir da responsabilidade [@green2022, p. 1, 2].

A seção "Linha a linha" põe essa suposição em uma tabela. Antes, arrisque um palpite: se o modelo acha 90% dos riscos e a pessoa sozinha acha 94%, os dois juntos acham mais do que 94%?

# rodar
## Antes de culpar o modelo, confira a régua
Cecília não abre uma discussão sobre trocar de modelo. Ela pega as 120 mensagens e pede a duas pessoas que as classifiquem de novo, sem ver o rótulo antigo e sem conversar. Uma delas é Rosana.

Aparecem quatro coisas: rótulos errados, mensagens repetidas, casos em que as duas discordam e casos em que o guia não ajuda. Na prática da autora, essa revisão vem **antes** de qualquer conserto. A conta é refeita de três jeitos, e a pergunta é se o veredito muda.

```python rodar
# rótulo antigo, rótulo revisto, modelo, repetida?, quantas
GRUPOS = [
    ("risco", "risco", "risco", False, 7),
    ("risco", "risco", "risco", True, 2),
    ("risco", "risco", "comum", False, 3),
    ("risco", "comum", "comum", False, 2),
    ("comum", "comum", "comum", False, 95),
    ("comum", "risco", "comum", False, 2),
    ("comum", "comum", "risco", False, 4),
    ("comum", "risco", "risco", False, 1),
    ("comum", "comum", "fila errada", False, 4),
]


def medir(coluna, com_repetidas):
    casos = certos = riscos = achados = 0
    for grupo in GRUPOS:
        rotulo, modelo, repetida, n = grupo[coluna], *grupo[2:]
        if repetida and not com_repetidas:
            continue
        casos += n
        certos += n * (rotulo == modelo)
        riscos += n * (rotulo == "risco")
        achados += n * (rotulo == modelo == "risco")
    return (
        f"geral {certos}/{casos} = {certos / casos:.0%}, "
        f"risco {achados}/{riscos} = {achados / riscos:.0%}"
    )


print("rótulos antigos: ", medir(0, True))
print("rótulos revistos:", medir(1, True))
print("sem repetidas:   ", medir(1, False))
```

O detalhe mudou bastante. Dois "riscos" antigos não eram risco, três mensagens comuns eram, e uma mensagem aparecia três vezes. O acerto geral mal se mexeu. O risco achado ficou entre 62% e 67%. **O veredito aguenta**: nos três cálculos, até o lado alto da faixa fica abaixo de 90%. Agora Cecília pode dizer "reprova" sem que alguém responda "seus rótulos estão errados".

O problema é geral. Curtis Northcutt, Anish Athalye e Jonas Mueller estimaram ao menos 3,3% de rótulos errados, em média, nos conjuntos de teste de dez bases muito usadas. Em alguns casos, corrigir os rótulos inverte qual modelo parece melhor [@northcutt2021, p. 1]. Aqui foram cinco em 120, ou 4%.

Quando duas pessoas discordam de um rótulo, a tentação é medir a concordância e seguir. Ron Artstein e Massimo Poesio avisam que, com casos raros, o índice corrigido pelo acaso pode ficar baixo mesmo com quase todos os itens iguais [@artstein2008, p. 573]. Em 2% de risco, isso acontece. Olhe a lista das discordâncias, e não só o índice. [aula:operacional] mostra como ele é calculado.

## Duas regras para o mesmo trabalho
Com a régua conferida, Cecília põe lado a lado dois textos que ninguém tinha lido juntos: a instrução dada ao modelo e o guia das atendentes.

| situação | instrução do modelo | guia das atendentes |
|---|---|---|
| mensagem com dois assuntos | "classifique pelo assunto principal" | "vale o pior fato, mesmo que venha no fim" |
| o que é risco | "acidentes" | lista: eletricidade, esgoto dentro de casa, cheiro químico |
| na dúvida | nada | "pergunte ao colega do lado" |

Das cinco mensagens de risco perdidas, três começavam pela conta de água e terminavam em uma tomada molhada. O modelo obedeceu. **Faltava a regra, e não a inteligência.** A terceira linha é a mais interessante: o guia supõe alguém ao lado. O modelo não tem ninguém ao lado, e a instrução não previa a resposta "não sei".

Cada erro recebe uma causa só, entre quatro: instrução, rótulo, caso de fronteira ou modelo. Três foram da instrução. As outras duas eram frases que nenhuma regra previa, como "o quadro de luz está pingando".

## A segunda-feira em que 88% parecia pronto
A reunião é com Helena. Ela abre: "88%. O pessoal novo não faz isso no primeiro mês. Por que não está no ar?".

A frase dela tem uma parte certa. A comparação justa é com as pessoas que fazem o trabalho hoje, e não com a perfeição. O NIST também trata disso: gerir o risco de uma IA que ajuda ou substitui atividade humana pede uma medida de base das pessoas, e o guia reconhece que isso é difícil [@nist1001, p. 6]. Cecília não tinha essa medida. Foi buscar: em um mês de mensagens reclassificadas, a equipe deixou passar 6% dos riscos. O modelo deixava 36%.

Há também o que o entusiasmo não vê. Inioluwa Deborah Raji, Elizabeth Kumar, Aaron Horowitz e Andrew Selbst reuniram casos de sistemas que não faziam o que prometiam. Eles chamam de falácia supor que a IA funciona e discutir só o resto [@raji2022, p. 1, 2]. E o perfil do NIST para IA generativa recomenda não extrapolar desempenho a partir de avaliações estreitas, pouco sistemáticas ou de casos soltos [@nist6001, p. 31]. Uma demonstração é exatamente isso.

### Os interesses, ditos com generosidade
**Helena** não é ingênua. O atendimento tem fila, o orçamento não cresce, e ela levou uma solução ao conselho quando os outros levaram problemas. Se voltar atrás, perde crédito que usaria para contratar gente.

**Cecília** será a pessoa procurada se uma família tomar um choque. Também sabe que "ainda não", repetido, vira "nunca", e que a chamarão de freio.

**Josué** quer menos fila e ninguém demitido. Teme que só a primeira parte seja anotada.

| resposta | a favor | o que se perde |
|---|---|---|
| ligar para todas as mensagens em março | a promessa, e alívio na fila | um risco perdido em cada três, sem ninguém olhando |
| recusar até o modelo ser melhor | nenhum risco novo | meses, o crédito de Helena e a chance de aprender com mensagens de verdade |
| ligar **em silêncio** em março e abrir cada etapa com uma porta | algo está no ar em março, e a prova se acumula | a economia do primeiro trimestre; e Helena precisa explicar ao conselho o que "no ar" quer dizer |

A segunda resposta é defensável se o erro for irreversível e não houver como observar sem agir. Aqui há. Cecília propõe a terceira.

```svg alt="Quatro etapas de cima para baixo: silêncio, sugestão, automático no comum e ampliar, com uma porta escrita em vermelho entre cada uma" legenda="Leia de cima para baixo. O texto em vermelho é a prova que a etapa de cima precisa produzir para a de baixo abrir."
<svg viewBox="0 0 400 420" font-family="system-ui"><rect width="400" height="420" fill="#0f1419"/><rect x="24" y="12" width="352" height="60" rx="10" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="40" y="37" font-size="17" fill="#a9b7c6" text-anchor="start" font-weight="700">1. silêncio</text><text x="40" y="59" font-size="15" fill="#e6edf3" text-anchor="start">pessoas decidem; ele só anota</text><path d="M60 74V110" stroke="#a9b7c6" stroke-width="2.5"/><path d="M53 107h14l-7 11z" fill="#a9b7c6"/><text x="80" y="102" font-size="15" fill="#fb8b8b" text-anchor="start">porta: risco achado acima da meta</text><rect x="24" y="120" width="352" height="60" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="40" y="145" font-size="17" fill="#6aaeff" text-anchor="start" font-weight="700">2. sugestão</text><text x="40" y="167" font-size="15" fill="#e6edf3" text-anchor="start">pessoa decide vendo a proposta</text><path d="M60 182V218" stroke="#a9b7c6" stroke-width="2.5"/><path d="M53 215h14l-7 11z" fill="#a9b7c6"/><text x="80" y="210" font-size="15" fill="#fb8b8b" text-anchor="start">porta: a dupla ganha da pessoa</text><rect x="24" y="228" width="352" height="60" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="40" y="253" font-size="17" fill="#facc15" text-anchor="start" font-weight="700">3. automático no comum</text><text x="40" y="275" font-size="15" fill="#e6edf3" text-anchor="start">amostra conferida todo dia</text><path d="M60 290V326" stroke="#a9b7c6" stroke-width="2.5"/><path d="M53 323h14l-7 11z" fill="#a9b7c6"/><text x="80" y="318" font-size="15" fill="#fb8b8b" text-anchor="start">porta: quase nenhum risco escondido</text><rect x="24" y="336" width="352" height="60" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="40" y="361" font-size="17" fill="#34d399" text-anchor="start" font-weight="700">4. ampliar</text><text x="40" y="383" font-size="15" fill="#e6edf3" text-anchor="start">assunto por assunto</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M60 74V384"/></circle></svg>
```

A frase que ela diz não começa por não: "Em março ele entra e lê tudo. Durante três semanas, ninguém vê a proposta dele, e comparamos com o que a equipe decidiu. São uns 126 casos de risco, nove vezes o que temos hoje. O que eu não consigo é prometer hoje o que essa prova vai dizer".

Helena pergunta: "e o que eu digo ao conselho?". A pergunta é boa, e Cecília traz a resposta escrita: "O sistema entra em março em observação. Em abril trago o número de riscos achados e a decisão da etapa seguinte. Na primeira versão, ele perdia um risco em cada três; o motivo foi achado, e o conserto está em teste". Helena corta a última frase. Cecília pede que fique: "se aparecer depois, por outra pessoa, custa mais caro a você". Fica.

# linhas
## Pergunte ao modelo pelo comportamento, e não só pela nota
Uma nota média diz quantas ele acertou. Ela não diz **o que** ele sabe. Marco Tulio Ribeiro e colegas propuseram testar um modelo de linguagem como se testa um programa, com três tipos de caso [@ribeiro2020, p. 4904]:

- **mínimo**: um caso curto que ninguém deveria errar;
- **invariância**: mudar algo que não importa, como a ordem das frases, e exigir a mesma resposta;
- **direção**: acrescentar algo que importa, como uma faísca, e exigir que a resposta vá para o lado certo.

O programa compara as duas instruções da tabela anterior, em miniatura. Os dois "modelos" são regras de mentira. Eles imitam obedecer a "assunto principal" e a "pior fato".

```python rodar
SINAIS = {"tomada": "risco", "faísca": "risco", "conta": "conta", "seca": "falta"}
ORDEM = ["risco", "falta", "conta"]


def primeiro_assunto(texto):
    vistos = [(texto.lower().find(s), fila) for s, fila in SINAIS.items() if s in texto.lower()]
    return min(vistos)[1] if vistos else "outros"


def pior_fato(texto):
    filas = {f for s, f in SINAIS.items() if s in texto.lower()}
    return next((f for f in ORDEM if f in filas), "outros")


base = [
    "A conta veio alta. A torneira está seca.",
    "A torneira está seca.",
    "A conta veio alta. Sai água da tomada.",
    "O quadro de luz está pingando.",
]


def inverter(texto):
    partes = texto.replace(". ", ".|").split("|")
    return " ".join(reversed(partes))


def testar(modelo):
    ordem = [t for t in base if modelo(inverter(t)) != modelo(t)]
    tom = [t for t in base if modelo(t.upper()) != modelo(t)]
    grave = [t for t in base if modelo(t + " Deu faísca.") != "risco"]
    minimo = [t for t in base[2:] if modelo(t) != "risco"]
    return ordem, tom, grave, minimo


for modelo in (primeiro_assunto, pior_fato):
    print(modelo.__name__)
    nomes = ("inverter a ordem", "gritar", "somar fato grave", "risco evidente")
    for nome, falhas in zip(nomes, testar(modelo)):
        print(f"  {nome:17} falhas: {len(falhas)}", *falhas[-1:])
```

A troca da regra zera três das quatro linhas, e a última continua com uma falha: "o quadro de luz está pingando" não tem nenhuma palavra conhecida. **O teste de comportamento acha o que você soube imaginar.** Essa frase veio de uma mensagem real que Rosana lembrou, e por isso está na lista.

No artigo, a equipe responsável por um sistema comercial de análise de sentimentos, já muito testado, achou defeitos novos com o método. Em um estudo com 18 participantes, quem usou a lista criou mais testes e achou quase três vezes mais defeitos do que quem não usou [@ribeiro2020, p. 4902, 4909]. São 18 pessoas e duas horas. É um bom motivo para tentar, e não uma garantia.

Um modelo de verdade traz mais uma complicação: a mesma pergunta pode receber respostas diferentes. Rode cada caso várias vezes e registre quantas vezes ele acertou, e não só a última. Miller mostra que repetir ajuda até certo ponto: a partir dali, o que falta são casos diferentes, e não mais repetições [@miller2024, p. 5].

## Dois pares de olhos podem ver menos do que um
Volte ao palpite da seção "Preveja". A pessoa sozinha perde 6% dos riscos. Com a sugestão certa na tela, ela perde a metade disso. Com a sugestão errada, às vezes ela a segue.

```python rodar
SOZINHA = 0.06  # a pessoa perde, sem sugestão nenhuma
COM_AJUDA = 0.03  # perde, quando a sugestão está certa


def dupla(modelo_perde, segue_o_erro):
    errada = segue_o_erro + (1 - segue_o_erro) * SOZINHA
    return modelo_perde * errada + (1 - modelo_perde) * COM_AJUDA


print("modelo perde   segue 20%   segue 50%   segue 80%")
for perde in (0.36, 0.10, 0.03):
    linha = [dupla(perde, s) for s in (0.2, 0.5, 0.8)]
    print(f"{perde:12.0%}" + "".join(f"{v:12.1%}" for v in linha))
print(f"pessoa sozinha: {SOZINHA:.1%}")
```

Leia a linha do meio. O modelo acha 90% dos riscos, e cumpre a meta. Se a pessoa seguir metade das sugestões erradas, a dupla perde **8%**, mais do que os 6% da pessoa sozinha. A meta foi cumprida, há alguém olhando, e o serviço piorou.

```svg alt="Gráfico com a perda da dupla subindo conforme a pessoa segue mais erros do modelo; a linha do modelo que perde 10 por cento cruza a linha da pessoa sozinha em 29 por cento" legenda="À direita do ponto amarelo, ter a sugestão é pior do que não ter. Com um modelo que perde 3%, a linha azul fica abaixo da verde o tempo todo. Números inventados."
<svg viewBox="0 0 400 372" font-family="system-ui"><rect width="400" height="372" fill="#0f1419"/><text x="200" y="26" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Riscos perdidos pela dupla</text><path d="M64 45H98" stroke="#fb8b8b" stroke-width="3"/><text x="108" y="50" font-size="15" fill="#fb8b8b" text-anchor="start">com modelo que perde 10%</text><path d="M64 66H98" stroke="#6aaeff" stroke-width="3"/><text x="108" y="71" font-size="15" fill="#6aaeff" text-anchor="start">com modelo que perde 3%</text><path d="M64 87H98" stroke="#34d399" stroke-width="3" stroke-dasharray="7 5"/><text x="108" y="92" font-size="15" fill="#34d399" text-anchor="start">pessoa sozinha: 6%</text><path d="M60 112V308H372" stroke="#a9b7c6" stroke-width="2" fill="none"/><text x="52" y="313" font-size="15" fill="#a9b7c6" text-anchor="end">0%</text><text x="52" y="253.0" font-size="15" fill="#a9b7c6" text-anchor="end">4%</text><text x="52" y="193.0" font-size="15" fill="#a9b7c6" text-anchor="end">8%</text><text x="52" y="133.0" font-size="15" fill="#a9b7c6" text-anchor="end">12%</text><text x="60" y="329" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="210.0" y="329" font-size="15" fill="#a9b7c6" text-anchor="middle">50%</text><text x="360" y="329" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="210" y="358" font-size="15" fill="#a9b7c6" text-anchor="middle">parte dos erros do modelo que a pessoa segue</text><path d="M60 218H360" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M60 258L360 118" stroke="#fb8b8b" stroke-width="3"/><path d="M60 262L360 219" stroke="#6aaeff" stroke-width="3"/><circle cx="146" cy="218" r="7" fill="#facc15"/><text x="140.1" y="204.0" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">29%</text></svg>
```

O ponto de virada sai da mesma conta. Com $m$ a perda do modelo, $h$ a da pessoa, $c$ a da pessoa ajudada e $s$ a parte dos erros que ela segue, a dupla só ganha quando
$$ m\,[\,s + (1-s)\,h\,] + (1-m)\,c \;<\; h. $$
Com $m = 10\%$, isso dá $s < 29\%$. Os valores são inventados; a desigualdade não é. Ela diz que falta medir uma coisa que nenhum relatório de modelo traz: **com que frequência a pessoa discorda quando deve**.

A pesquisa vai na mesma direção. Michelle Vaccaro, Abdullah Almaatouq e Thomas Malone reuniram 106 experimentos. Em média, a combinação de pessoas e IA ficou **abaixo** do melhor dos dois sozinho. A perda se concentrou em tarefas de decidir entre opções, que é o caso de uma fila. Quando a pessoa era melhor do que a IA, a combinação ajudou [@vaccaro2024, p. 1, 3]. São médias de estudos muito diferentes entre si, e os autores avisam que resultados sem efeito podem não ter sido publicados.

Como medir $s$? Esperar o modelo errar demora, porque são poucos os erros. A saída é plantar algumas sugestões erradas, em mensagens que uma segunda pessoa já conferiu, e contar quantas são corrigidas. Faça isso **com a equipe sabendo** que haverá casos plantados, sem dizer quais, e com o resultado por turno, e não por pessoa. Feito em segredo, vira armadilha, e a próxima avaliação medirá medo.

## Cada etapa produz a prova que a seguinte exige
| etapa | quem decide | o que precisa estar provado para entrar | o que a faz parar |
|---|---|---|---|
| 1. silêncio | só pessoas | controles da primeira passada, com os testes verdes | registro sem funcionar |
| 2. sugestão | pessoa, com a proposta na tela | risco achado com faixa inteira acima de 90%; nenhum teste mínimo falhando | a dupla perde mais do que a pessoa sozinha |
| 3. automático no comum | modelo, só no que ele tem por claro | conferência de mensagens automáticas quase sem risco escondido | um risco achado fora do prazo |
| 4. ampliar | o mesmo, com outros assuntos | tudo de novo, por assunto e por tipo de escrita | queda em qualquer grupo |

Na etapa 1, a prova sai quase de graça: a equipe já classifica tudo, e o modelo classifica ao lado. Com 126 riscos em três semanas, achar 121 deixa a faixa inteira acima de 90%. Achar 120, por um fio, não.

Na etapa 2, metade das mensagens, por sorteio, aparece sem sugestão. Sem essa metade, ninguém saberá se a ajuda ajudou.

A etapa 3 tem uma armadilha que o nome esconde. "Automático só para o comum" parece seguro. Mas **um risco perdido é justamente uma mensagem que o modelo achou comum**. Os dois erros moram no mesmo lugar. A saída é conferir uma parte do que passou sozinho. Pela conta da seção "Preveja", para afirmar que menos de 0,5% dessas mensagens esconde risco, é preciso conferir 765 sem encontrar nenhum. São pessoas lendo o que se prometeu que ninguém leria. Ponha esse trabalho no plano, ou a economia da etapa 3 será falsa.

Existe um ramo de pesquisa sobre modelos que podem dizer "não sei". Yonatan Geifman e Ran El-Yaniv mostram como escolher, a partir de um modelo treinado, uma regra de recusa que garante um nível de erro com alta probabilidade, em troca de responder a menos casos [@geifman2017, p. 1]. A garantia vale para casos da mesma origem que os do ajuste. Em janeiro chove, e as mensagens mudam.

**Dois sistemas publicados subiram por etapas.** O da Microsoft para encaminhar incidentes do Azure recomenda até cinco equipes à pessoa de plantão. Mais tarde, algumas equipes o ligaram ao fluxo automático: regras escritas por elas decidem primeiro, e a recomendação do modelo entra quando nenhuma regra serve [@deeptriage2020, p. 7, 8]. O da Uber sugere três opções a quem atende. Um teste com sorteio de milhares de atendentes mediu 10% menos tempo por caso, sem piora na satisfação [@cota2018, p. 8]. Os dois relatos são das empresas que construíram os sistemas. Nenhum mede o erro raro e grave, que é o nosso.

## A folha de prontidão, preenchida
Este é um modelo da autora, com dez linhas. Cabe em uma página, e cada linha tem dono.

| linha | na Águas da Serra Clara |
|---|---|
| 1. Uso | propõe a fila; quem sofre com o erro é quem mora na casa |
| 2. Erros, do mais caro ao mais barato | risco em fila comum; fila comum em risco; fila trocada. Dona da ordem: Helena |
| 3. Metas, escritas em 12 de fevereiro | risco achado: faixa inteira a partir de 90%. Guarda: no máximo 5% de comum marcado como risco. Por grupo: a mesma meta para mensagens com muitos erros de escrita |
| 4. Régua | duas pessoas revisaram 120 rótulos; 5 corrigidos, 2 repetidas fora |
| 5. Incerteza | faixa ao lado de cada número; faltam no mínimo 35 casos de risco **novos** |
| 6. Comportamento | ordem, tom e fato grave: sem falha; mínimo: uma falha conhecida |
| 7. Causas | 3 instrução, 2 fronteira, 0 modelo |
| 8. Repetição | cada caso rodado cinco vezes |
| 9. Etapa pedida | silêncio, de 3 a 24 de março |
| 10. Limites | não diz nada sobre dia de enchente, mensagem por voz ou outra língua |

A linha 5 diz "novos" porque as 14 mensagens de antes já serviram para consertar a instrução. Não podem servir também para aprová-la. A linha 10 é a que mais se corta, "para não assustar". É também a única que protege Helena de prometer por engano.

# quebre
## Quatro jeitos honestos de aprovar o que não está pronto
Ninguém nestes exemplos mente. Cada um faz uma coisa razoável, na ordem errada.

1. **A meta escrita depois.** O resultado foi 86%, e alguém lembra que "o combinado era uns 85%". Por isso a folha tem data na linha 3.
2. **O conjunto que virou treino.** A instrução foi corrigida olhando as 14 mensagens de risco. Achar as 14 agora prova que o conserto serve para elas. A prova precisa de mensagens que ninguém usou para consertar.
3. **A média que esconde o grupo.** 91% no geral, e 70% em mensagens escritas com muitos erros. Quem escreve assim já é menos ouvido.
4. **A rodada boa.** Rodaram três vezes e mostraram a melhor. O registro da primeira passada resolve isso, se alguém o abrir.

## "Isso é para nos substituir?"
No treinamento da etapa 1, Rosana levanta a mão. Vinte e duas pessoas esperam. Josué não sabe a resposta, porque ninguém decidiu.

Olhe o que se pede a ela. Os rótulos que consertaram a régua são dela. A frase do quadro de luz é dela. **O projeto depende do cuidado de quem tem mais a temer dele.** Se ela rotular com pressa, ou calar a frase que só ela conhece, nenhum teste vai acusar.

O medo tem base e tem limite. O estudo mais citado sobre atendimento com IA generativa acompanhou 5.172 atendentes de uma empresa. Com o assistente, as pessoas resolveram 15% mais casos por hora, em média. Quase todo o ganho foi de quem tinha menos experiência; entre os mais experientes, o ganho de velocidade foi pequeno, e a qualidade caiu um pouco [@brynjolfsson2023, p. 1]. Os autores avisam que o estudo não mostra o efeito sobre emprego e salário, e dizem que uma empresa pode reagir contratando mais ou buscando sistemas que substituam o trabalho [@brynjolfsson2023, p. 3]. Eles também perguntam se quem produz os exemplos de que o modelo aprende deveria ser pago por isso [@brynjolfsson2023, p. 4].

Há ainda um estudo menor, com 120 pessoas. Quem sentia mais que o próprio trabalho poderia ser trocado por tecnologia tinha menos compromisso com a organização e mais intenção de sair [@brougham2017]. É uma associação, em um só momento; lemos o resumo. Mas dá para tirar uma pergunta prática: se as pessoas mais experientes saírem durante o projeto, quem vai conferir o modelo?

| resposta de Josué | a favor | o que se perde |
|---|---|---|
| "Ninguém vai ser demitido, podem ficar tranquilos" | alívio na sala | ele não pode garantir; se for falso, perde a palavra para sempre |
| "Vamos focar no treinamento" | a reunião termina na hora | a sala entende que sim, e a informação circula sem ele |
| "Não está decidido. O que sei, o que não sei, quem decide e quando" | respeita quem perguntou | a sala sai preocupada, e Helena precisa mesmo decidir até a data |

Ele escolhe a terceira: "Rosana, eu não sei, e não vou inventar. O que está decidido: até junho, toda mensagem continua passando por uma pessoa, e não há corte no plano deste semestre. O que não está: o que se faz com o tempo que sobrar, se sobrar. Quem decide é a Helena, e pedi que ela venha aqui no dia 20 responder. O que eu proponho: as horas de rotular contam como trabalho, com nome de quem fez, e duas pessoas daqui entram no grupo que decide as portas".

Depois ele liga para Helena, **antes** que ela saiba por outra pessoa. Ela não gosta da data. Vai.

Note os dois limites. Josué só disse "não há corte no semestre" porque conferiu. E participar do grupo não pode ser enfeite: se as duas atendentes nunca puderem parar uma porta, a sala vai perceber em um mês. Mudança de função, jornada ou corte de vagas envolve lei, contrato e, em muitos casos, sindicato: é conversa com a área de pessoas e com quem advoga, antes de qualquer anúncio.

## Quem assina
Três semanas depois, o modelo achou 121 de 126 riscos, e a frase do quadro de luz já não falha no teste mínimo. Passou. Na reunião, Helena se vira: "Cecília, se você aprova, vamos".

Parece confiança. Repare no que a frase faz. Cecília sabe medir a taxa. O que ela não tem é autoridade para decidir que a empresa convive com os riscos que sobram, nem orçamento para reduzi-los. Se assinar sozinha, ela guarda a culpa, e a decisão fica com outra pessoa.

O NIST separa as duas coisas. Medir e documentar é um trabalho; decidir se o sistema segue é outro; e o risco que sobra, depois de tratado, deve ser documentado, porque atinge diretamente quem usa e quem é afetado [@nist1001, p. 8, 32]. Aceitar o risco está entre as respostas possíveis, ao lado de reduzir, transferir e evitar [@nist1001, p. 32]. Aceitar é uma decisão, com autora. Esquecer não é.

Cecília responde: "Eu assino a medida. A aceitação é sua, e trouxe em cinco linhas para você ver o que está aceitando".

- **O que sobra:** de cada cem mensagens de risco, o modelo perde cerca de quatro, com a prova indo até nove. Quem confere pega parte delas.
- **Quem sofre:** moradores, sobretudo quem escreve pouco ou com pressa.
- **O que já fizemos para reduzir:** instrução nova, lista de risco com Rosana, telefone de emergência no topo da tela.
- **Vale para:** sugestão na tela, até 30 de abril. Não vale para resposta automática.
- **Para se:** a dupla perder mais que 6%, ou um caso de risco esperar mais de duas horas.

Helena lê "perde cerca de quatro" e fica quieta. Depois diz: "não gostei de ver isso escrito". Assina e acrescenta uma linha: um plantonista a mais nos dias de chuva forte. **O papel fez o que a porcentagem não fazia.** Pôs a pessoa com orçamento diante do erro que só o orçamento reduz.

A assinatura tem um defeito conhecido, e convém dizê-lo. Ela pode virar rito, um nome no fim de um documento que ninguém leu. Dois sinais ajudam a ver: a aceitação tem prazo, e alguém já recusou uma.

## Quando o "ainda não" é que está errado
Cecília também tem interesses. Um erro do modelo terá o nome dela perto; a demora terá o nome de ninguém. Enquanto o modelo fica em silêncio, a equipe continua a perder 6% dos riscos, e talvez a dupla perdesse menos. **Esperar também tem vítimas, e elas não aparecem no relatório.**

Por isso o "ainda não" dela obedece a três regras: diz o que falta, com número; diz até quando; e diz o que fará mudar para "sim" sem nova discussão. Sem as três, é uma recusa que não teve coragem de se apresentar.

Bogdana Rakova e colegas entrevistaram 26 pessoas que cuidam de IA responsável em 19 organizações. O retrato mais comum: a empresa reage quando vem pressão de fora, faltam medidas que mostrem o valor do trabalho, e o esforço recai sobre o indivíduo. Entre as recomendações está dar poder de veto a pessoas de vários níveis, porque às vezes a pergunta certa é se deveria haver um sistema [@rakova2021, p. 6, 10, 12, 17]. São relatos de quem faz esse trabalho, e não uma medida de resultado. O desenho das portas é uma forma de ter esse veto sem depender de uma pessoa valente: quem diz não é uma regra que todos escreveram antes.

::: limite O que esta avaliação não consegue dizer
Ela não prevê a mensagem que nunca apareceu, nem o dia em que cinquenta bairros escrevem ao mesmo tempo. Não mede o que acontece com a habilidade da equipe depois de um ano aceitando sugestões. E não responde se o melhor investimento era um modelo ou um botão "há perigo agora" no começo da tela. Essa última pergunta custa menos que todas as outras. Faça-a antes.
:::

# agora
## Exercícios
::: exercicio 1. Leia três resultados
A meta é achar 90% dos casos graves. Sem rodar, diga se cada resultado reprova, aprova ou deixa em aberto, e depois confira com o programa da seção "Preveja": (a) 17 em 20; (b) 45 em 50; (c) 30 em 30.
:::
::: solucao
(a) A faixa vai de 64% a 95%: **em aberto**. (b) De 79% a 96%: **em aberto**, embora 45 em 50 seja exatamente 90%. Acertar a meta na amostra nunca a prova. (c) De 89% a 100%: **em aberto**, por muito pouco. Faltaram cinco casos. Quem respondeu "aprova" em (c) aprendeu a parte mais útil da aula: zero erro também tem uma faixa.
:::

::: exercicio 2. Uma causa para cada erro
Classifique a causa principal como instrução, rótulo, fronteira ou modelo: (a) o guia diz que cheiro de cloro é normal, a instrução diz "qualquer cheiro é risco", e o modelo marcou risco; (b) duas pessoas experientes discordam se "a rua está afundando" é vazamento ou risco; (c) a mensagem diz "há fio na água", a instrução cita eletricidade, e o modelo respondeu "conta"; (d) o rótulo antigo diz "conta", e a mensagem inteira fala de esgoto na cozinha.
:::
::: solucao
(a) **Instrução**: ela contradiz o guia. (b) **Fronteira**: falta uma regra, e quem deve escrevê-la é a dona do guia, e não quem cuida do modelo. (c) **Modelo**: a regra estava lá e não foi seguida. (d) **Rótulo**. Só (c) melhora trocando de modelo. É comum gastar meses nessa troca com três das quatro causas intactas.
:::

::: exercicio 3. Três rodadas
Um caso grave é reconhecido em cada rodada com chance de 70%. Uma mensagem comum é marcada como grave, por engano, com chance de 4%. A equipe quer rodar três vezes e considerar grave se **qualquer uma** disser que é. (a) Calcule as duas novas taxas, supondo rodadas independentes. (b) Com 300 mensagens por dia e 2% graves, quantos alarmes falsos aparecem por dia, antes e depois? (c) Que suposição é a mais frágil?
:::
::: solucao
(a) $1 - 0{,}3^3 = 97{,}3\%$ dos graves, e $1 - 0{,}96^3 \approx 11{,}5\%$ das comuns. (b) São 294 comuns: de 12 alarmes falsos por dia para 34. (c) A independência. Rodadas do mesmo modelo, com a mesma instrução, erram **juntas** nos casos difíceis: se a palavra "pingando" não lhe diz nada, não dirá na terceira vez. O ganho real será menor, e o custo em alarmes, quase inteiro. Meça os dois antes de prometer 97%.
:::

::: exercicio 4. O ponto de virada
Use $m[s + (1-s)h] + (1-m)c < h$, com $h = 6\%$ e $c = 3\%$. (a) Se o modelo perde 3%, existe algum $s$ que torne a dupla pior? (b) Se perde 36%, até quanto a pessoa pode seguir os erros? (c) O que isso diz sobre a ordem do trabalho?
:::
::: solucao
(a) O valor de virada passa de 100%: mesmo quem segue todos os erros fica em 5,9%, abaixo de 6%. A sugestão ajuda sempre, mas por muito pouco no pior caso. (b) Até perto de 6%: a ajuda só compensa se a pessoa quase nunca se deixar levar, o que é pouco realista. (c) Com um modelo ruim, treinar a pessoa para desconfiar não salva o desenho. Primeiro melhore $m$ em silêncio, e só depois mostre a sugestão. Repare também em $c$: se a pessoa ajudada não melhora quando a sugestão está certa, não há ganho nenhum a proteger.
:::

::: exercicio 5. Escreva o "ainda não" (resposta escrita)
Um vice-presidente anunciou um assistente que responde sozinho a dúvidas sobre remédios em uma rede de farmácias, para o mês que vem. O teste mostrou 92% de respostas corretas em 50 perguntas. Seis perguntas tratavam de mistura perigosa de remédios, e uma foi respondida errado. Escreva a ele, em até 130 palavras.
:::
::: solucao
Uma versão: "Dá para ter o assistente no mês que vem, com uma mudança: ele escreve, e a farmacêutica envia. Resposta sem ninguém no meio, ainda não. Motivo: das seis perguntas sobre mistura perigosa, uma saiu errada. Com seis casos, a taxa real de acerto pode estar perto de 44% ou de 97%, e não sei dizer qual. Peço duas semanas e as perguntas reais do balcão, para chegar a pelo menos 73 casos desses sem erro. Até lá, toda pergunta que cite dois remédios vai direto para uma pessoa. O senhor pode anunciar: 'respostas mais rápidas, conferidas por farmacêuticas'. Posso levar a página de números amanhã às 10h? Quem deve decidir a etapa seguinte com a gente é a farmacêutica responsável."

**Correção, de 0 a 5.** Começa pelo que é possível (1). Põe o erro caro à frente da média, com a contagem (1). Diz o que falta em número e em prazo (1). Oferece uma frase que ele possa usar em público sem mentir (1). Diz quem precisa participar da decisão e protege quem usa enquanto isso (1). Zera quem promete a data sem condição, e perde dois pontos quem ensina estatística ao vice-presidente.
:::

::: exercicio 6. Responda à Rosana (resposta falada)
Você é Josué. Grave até um minuto. Uma atendente pergunta na frente de todos: "se eu ensinar bem essa máquina, eu perco o emprego?". Você não sabe. Ninguém acima de você decidiu.
:::
::: solucao
Um caminho: "Obrigado por perguntar aqui, e não no corredor. Eu não sei, e quem poderia saber ainda não decidiu. O que é certo hoje: até junho, uma pessoa lê cada mensagem. O que está em aberto é o que se faz com o tempo que sobrar. Vou pedir que a Helena responda aqui, no dia 20; se ela não puder, eu volto com o que tiver, no mesmo dia. Enquanto isso, rotular é trabalho, entra no horário e leva o seu nome. E se você preferir não rotular agora, isso não conta contra você."

**Correção, de 0 a 5.** Diz "não sei" sem rodeio (1). Separa o decidido do não decidido (1). Dá data e quem responde (1). Reconhece o valor do trabalho dela com algo concreto (1). Não promete o que não controla, nem pede entusiasmo (1). A última frase da versão só vale se ele a combinou antes com a chefia: prometer proteção que não existe tira dois pontos.
:::

::: exercicio 7. Aprova, reprova ou espera? (nível de qualificação)
Uma cidade quer um agente que leia pedidos de poda de árvore e proponha a prioridade. "Alta" é árvore com risco de cair sobre gente. Os fatos: em 400 pedidos de teste, 88% de acerto; 40 eram altos, e o agente achou 37. Os rótulos vieram de uma só engenheira, a mesma que escreveu a instrução. O teste é todo de meses secos. Hoje, as pessoas acham 85% dos altos, e a fila está com nove semanas de atraso. A secretária quer ligar antes das chuvas, com o agente ordenando a fila sozinho. O sindicato dos servidores pergunta quem responde se uma árvore cair. Escreva a recomendação, em até uma página.
:::
::: solucao
**O que os números dizem.** 37 em 40 dá uma faixa de 80% a 97%. Não prova 90%, e também não prova que é melhor que os 85% das pessoas, que ficam dentro da faixa. Os 88% gerais não ajudam a decidir.

**O que os números escondem.** A mesma pessoa fez a regra e a régua: concordar com ela não é acertar. Meses secos não ensinam o que é uma árvore depois de três dias de chuva.

**O que pesa do outro lado.** Nove semanas de fila são um risco de verdade. Uma árvore alta esquecida na semana sete cai do mesmo jeito. Esperar a prova perfeita também escolhe quem sofre.

**Uma recomendação defensável.** Ligar já, para **reordenar** a fila, sem retirar ninguém dela: o que o agente chama de alto é visto em dois dias por uma pessoa; o que ele chama de comum continua na ordem de chegada, com uma amostra diária conferida. Assim o erro dele não piora a espera de ninguém além do que já é, exceto pelo tempo que os falsos altos ocupam; meça isso. Duas pessoas de fora refazem 100 rótulos na primeira semana. Data de revisão: três semanas depois da primeira chuva forte.

**Outra resposta defensável.** Duas semanas em silêncio primeiro, se não houver gente para as vistorias em dois dias. Ordenar melhor uma fila que não anda não protege ninguém.

**Quem responde.** A secretária aceita, por escrito e com prazo, o risco que sobra. A engenheira responde pelo guia. Quem opera responde pela medida. A resposta ao sindicato é essa folha, e não a frase "o sistema é só um apoio".

**Correção.** Calcula a faixa e a compara com as pessoas de hoje, e não só com a meta (2). Aponta que regra e rótulo vieram da mesma mão (1) e que falta a estação das chuvas (1). Trata a fila como risco, e não como pressa política (2). Propõe um uso em que o erro novo não piora a situação de quem já espera, ou explica por que não dá (2). Diz quem aceita o quê, até quando (1). Responde ao sindicato com nomes de papéis (1).
:::

## Um estudo pequeno que cabe em seis semanas
**Pergunta.** Mostrar ao lado da sugestão a frase da mensagem que a motivou diminui a parte dos erros do modelo que a pessoa segue?

**Método.** Junte 300 mensagens inventadas, com rótulo combinado por três pessoas. Prepare sugestões com 10% de erro plantado. Convide 20 a 30 pessoas que façam trabalho parecido. Cada uma vê metade com a frase e metade sem, em ordem sorteada. Todas sabem que há erros plantados. Meça a parte dos erros seguida, a parte dos acertos recusada e o tempo.

**O que registrar antes.** A medida principal, o tamanho da diferença que importaria e o que será feito se der "nenhuma diferença".

**Ameaças.** Mensagem inventada é mais limpa que a real. Saber que há erros plantados aumenta a atenção: o efeito no trabalho de verdade tende a ser menor. E trinta pessoas detectam uma diferença grande, e não uma modesta. Vaccaro e colegas observaram que mostrar explicações ou a confiança do modelo não mudou de forma clara o desempenho da dupla [@vaccaro2024, p. 2]: comece esperando pouco.

# lembrar
## Discussões que continuam
::: debate A pessoa no fim do caminho protege quem?
**De um lado**, a lei brasileira dá a quem é afetado o direito de pedir revisão de decisões tomadas só por tratamento automatizado, como mostrou a primeira passada. Uma tese da UERJ, de Maria Regina Korkmaz, investiga se essa revisão, como está na lei, é uma proteção de verdade ou só de forma [@korkmaz2022]. **De outro**, Green sustenta que exigir uma pessoa no fim costuma dar aparência de segurança e propõe inverter a ordem: primeiro a instituição justifica o uso, com evidência de que a supervisão funciona, e só depois usa [@green2022, p. 1, 3]. As posições se somam mais do que se opõem. O direito à revisão é de quem foi atingido, e continua valendo. Ele não substitui a porta que deveria ter barrado o erro antes.
:::

::: debate Comparar com a meta ou com as pessoas?
Uma meta absoluta, como 90%, protege quem é atingido e pode barrar um sistema melhor do que o trabalho atual. A comparação com as pessoas permite melhorar logo e pode acomodar todos em um padrão ruim. A folha usa as duas: a meta para entrar, a comparação para continuar. Quando divergirem, a pergunta passa a ser quem escolheu a meta, e com quem conversou.
:::

::: aberto O que a sugestão faz com a habilidade, ao longo de um ano
A revisão de Vaccaro junta experimentos, e não anos de trabalho. O estudo de Brynjolfsson traz um sinal animador: durante quedas do sistema, quem já o tinha usado manteve parte do ganho [@brynjolfsson2023, p. 3]. É uma empresa e uma tarefa em que o erro raramente fere. *Como investigar:* um dia por mês sem sugestão, por sorteio, em equipes com e sem o sistema, durante um ano. *Ameaça:* quem sai no meio do ano não é igual a quem fica. *O que mudaria esta aula:* habilidade em queda mesmo onde a dupla vai bem.
:::

::: aberto Qual aceitação de risco muda alguma coisa
Os guias pedem que o risco que sobra seja documentado. Não encontramos, nesta busca, um estudo que compare projetos com aceitação assinada e com prazo a projetos sem ela. *Como investigar:* reunir as folhas de uma organização grande e ver quantas foram recusadas, quantas venceram sem revisão e o que mudou depois de cada incidente. *Ameaça:* organizações que guardam essas folhas já são mais cuidadosas.
:::

## Um degrau acima
**Quem é principal** não pergunta se o modelo é bom. Pergunta que decisão ele muda, quem fica com o erro e em que data a permissão vence. E leva para as outras equipes a mesma folha de dez linhas, para que a próxima diretora encantada com uma demonstração encontre um caminho, e não um muro.

**Quem dirige** olha para a frase "se você aprova, vamos" e vê um desenho de cargos. Helena ganhava com a data. Cecília perdia com o erro. Rosana ensinava sem saber para quê. Enquanto for assim, o entusiasmo sempre vai chegar antes da prova, e a culpa sempre vai descer. Três decisões mudam isso, e só quem dirige pode tomá-las: anunciar etapas, e não datas de chegada; pôr a mesma pessoa diante do ganho e do risco que sobra; e responder à pergunta do emprego antes de pedir a primeira hora de ajuda.

## Para a segunda-feira
1. Escolha um fluxo com IA que já esteja em uso. Escreva o erro mais caro e quantos casos dele existem no teste. Se forem menos de 35, você ainda não sabe.
2. Ponha a data ao lado de cada meta. Se a meta for mais nova que o resultado, comece de novo.
3. Leia a instrução do modelo e o guia das pessoas lado a lado, em voz alta, com quem atende.
4. Pergunte quantas vezes, neste mês, alguém discordou da sugestão. "Nenhuma" é um alarme.
5. Procure a aceitação do risco que sobra. Tem nome, prazo e condição de parada?
6. Pergunte a quem rotula o que essa pessoa acha que vai acontecer com o trabalho dela. Leve a resposta a quem pode decidir.

## O que dizer na apresentação do projeto
"O agente não tem a ferramenta perigosa, e eu testo isso a cada mudança. Isso prova que ele está preso, e não que está certo. Sobre estar certo: em três semanas de silêncio, ele achou 121 de 126 casos graves; a faixa vai de 91% a 98%, acima da meta escrita um mês antes. A pessoa que recebe a sugestão segue parte dos erros dele, e eu meço quanto. O risco que sobra foi aceito pela diretora, até 30 de abril. O que não sei é como ele se comporta em uma enchente." Quem entrevista costuma apertar na última frase. É por isso que ela está ali.
