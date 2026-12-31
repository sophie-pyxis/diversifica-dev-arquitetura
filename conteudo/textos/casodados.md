# ideia
## Por que "quanto vale este dado?" não tem resposta
A primeira passada mediu o valor da previsão pela decisão do lote. Parece um truque de cálculo. É uma posição em um debate, e vale saber contra quem ela discute.

Em 1966, Ronald Howard partiu de um incômodo. A teoria da informação mede quanta incerteza uma mensagem elimina, e mede bem. Só que ela olha apenas para as chances. Perder todo o patrimônio na bolsa e jantar bife de baleia, se forem igualmente prováveis, carregam a mesma quantidade de informação. Howard propôs juntar as chances com o efeito econômico delas sobre quem decide [@howard1966]. O exemplo é dele, e o ponto continua atual: um banco de dados enorme pode ter muita informação e nenhum valor para a sua fábrica.

::: definicao Valor de um dado para uma decisão
A diferença entre o resultado esperado de quem decide **com** o dado e o de quem decide **sem** ele, tendo as mesmas opções nos dois casos. O valor pertence ao par formado pelo dado e pela decisão. Trocar a decisão muda o valor, mesmo que o dado continue idêntico.
:::

Três consequências saem dessa definição, e cada uma contraria um hábito.

- **O dado não tem um preço único.** A previsão que vale 8,8 mil para o lote pode valer 14 para o frete e zero para a cor do rótulo.
- **O dado que confirma vale menos do que parece.** Se a escolha seria a mesma, o ganho naquela decisão é zero, por mais que a reunião fique mais tranquila.
- **O dado atrasado vale zero.** Saber em abril que o verão foi quente não muda o lote feito em novembro.

## As outras três maneiras de dar preço a dados
Diane Coyle e Annabel Manley revisaram os métodos em uso e resumem a situação sem rodeio: não existe consenso sobre como medir o valor de um dado. A maior parte dos métodos se divide em três famílias, e nenhuma dá conta sozinha [@coyle2022, p. 1, 3].

| Família | Pergunta que responde | Onde serve | O que ela não vê |
|---|---|---|---|
| Custo | Quanto gastamos para produzir isto? | Contas nacionais, balanço | Se alguém usa |
| Renda | Quanto dinheiro entra por causa disto? | Produto de dados vendido | O que entraria de qualquer jeito |
| Mercado | Por quanto venderiam algo parecido? | Compra de base externa | Quase tudo que é interno, porque não há mercado |
| Decisão, a desta aula | O que muda na escolha? | Pedir verba para um projeto | Usos que ninguém imaginou ainda |

A primeira linha merece atenção, porque aparece em pedidos de verba disfarçada de argumento: "já investimos dois milhões nesta plataforma". O custo é a medida mais fácil de obter, e supõe que ninguém gastaria mais do que a coisa vale [@coyle2022, p. 5]. Quem já viu um painel sem leitores sabe que a suposição falha. Se um dado pode entrar no balanço como ativo é outra conversa, com regras próprias, em [aula:ativo].

A última linha também tem um limite honesto. O método da decisão só enxerga decisões que alguém escreveu. Dados servem depois a usos que ninguém previu, e isso tem valor. É preciso dizê-lo em palavras, sem inventar um número.

## Um dado serve a várias mesas ao mesmo tempo
Um caminhão que leva sorvete não leva, na mesma hora, cadeiras. Uma previsão usada pelo lote continua inteira para o frete. Economistas chamam isso de **não rivalidade**, e Coyle e Manley a listam como primeira característica econômica dos dados [@coyle2022, p. 3].

Ela explica a frase de Vânia, "some as três". O custo de produzir a previsão entra uma vez. O valor entra uma vez por decisão. Um projeto que perde dinheiro em cada mesa, vista em separado, pode valer a pena no conjunto.

Ela explica também uma dificuldade política. Se o dado serve a todos, cada área prefere que outra pague. A parte "Veja acontecer" faz essa conta, e mostra em que faixa existe um acordo.

## Três perguntas que parecem a mesma
Reuniões de orçamento misturam três perguntas, e boa parte das brigas nasce quando cada pessoa responde a uma.

1. **O dado é bom?** Está completo, atual e definido do mesmo jeito para todos. É uma pergunta sobre o dado.
2. **O dado acerta?** O que ele diz combina com o que acontece depois. É uma pergunta sobre o dado e o mundo.
3. **O dado vale?** Alguém escolhe melhor por causa dele. É uma pergunta sobre o dado, o mundo e uma pessoa com opções.

As três não andam juntas. Um cadastro impecável de fornecedores que ninguém consulta é bom e não vale. Uma estimativa grosseira do tamanho da fila, feita de olho, pode ser ruim, acertar o bastante e valer muito, se decide abrir mais um caixa.

Equipes de dados costumam falar da primeira, porque é o trabalho delas. Quem libera a verba pergunta pela terceira. Nélio passou a primeira cena inteira respondendo a uma pergunta que Vânia não tinha feito.

## O que esta aula acrescenta às vizinhas
Cenários, sensibilidade e a estrutura de um caso de negócio estão em [aula:caso]. A aula de caso apresenta o valor da informação perfeita em um exemplo de lojas. Aqui ele vira o centro, com informação que erra, com teste e com várias decisões. Dinheiro no tempo está em [aula:vpl], em [aula:tir] e em [aula:payback]. Se a verba é investimento ou despesa corrente, está em [aula:capex]. Pedir em etapas como quem compra uma opção está em [aula:opcoes]. Quem sustenta o pedido lá em cima foi a aula anterior, [aula:patrocinio].

# imagine
## O que a praia ensina e o que ela esconde
**Onde acerta.** A passagem paga tira a decisão da mesa, e junto com ela o valor da previsão. Muitos pedidos de dados chegam assim: a escolha já foi feita, e o dado viria para enfeitar.

**Onde engana.** Na praia, a pessoa que consulta a previsão é a mesma que toma chuva. Em uma empresa, Nélio produz, Vânia paga, o chefe da produção decide e a equipe do frete aproveita. O valor pode ser real e ninguém querer pagar por ele, porque ele aparece no resultado de outra pessoa.

**O que esconde.** A previsão do tempo parece de graça porque outra pessoa já pagou por ela. Satélites, estações e gente de plantão saem de impostos. Com dados internos acontece o mesmo: o relatório que chega pronto à sua mesa custou horas que alguém não vê. Pergunte quais são antes de dizer que o dado "já existe".

# preveja
## Prevemos que mais acerto é sempre mais valor
Entre uma previsão que acerta 80% e outra que acerta 78%, quase todo mundo compra a primeira. Veja quatro previsões para a fábrica de sorvetes, com os mesmos lucros e a mesma chance de 40% da primeira passada.

| Previsão | Quando a procura é alta, acerta | Quando é baixa, acerta | Acerto geral | Vale por verão |
|---|---|---|---|---|
| A, da primeira passada | 80% | 80% | 80% | 8,8 mil |
| B, nunca perde uma alta | 100% | 67% | 80% | 8,0 mil |
| C, só avisa quando tem certeza | 50% | 100% | 80% | **10,0 mil** |
| D | 45% | 100% | **78%** | **9,0 mil** |

```svg alt="Barras com o valor das quatro previsões: A 8,8, B 8,0, C 10,0 e D 9,0 mil por verão; o acerto está escrito ao lado de cada nome" legenda="Leia primeiro o acerto, à esquerda, e depois o tamanho da barra. A ordem do acerto não é a ordem do valor."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="14" y="57" font-size="15" fill="#e6edf3" text-anchor="start">A: 80% certo</text><rect x="130" y="36" width="185" height="30" rx="4" fill="#6aaeff"/><text x="322.8" y="57" font-size="17" fill="#6aaeff" text-anchor="start" font-weight="700">8,8</text><text x="14" y="103" font-size="15" fill="#e6edf3" text-anchor="start">B: 80% certo</text><rect x="130" y="82" width="168" height="30" rx="4" fill="#94a3b8"/><text x="306" y="103" font-size="17" fill="#94a3b8" text-anchor="start" font-weight="700">8,0</text><text x="14" y="149" font-size="15" fill="#e6edf3" text-anchor="start">C: 80% certo</text><rect x="130" y="128" width="210" height="30" rx="4" fill="#34d399"/><text x="348" y="149" font-size="17" fill="#34d399" text-anchor="start" font-weight="700">10,0</text><text x="14" y="195" font-size="15" fill="#e6edf3" text-anchor="start">D: 78% certo</text><rect x="130" y="174" width="189" height="30" rx="4" fill="#facc15"/><text x="327" y="195" font-size="17" fill="#facc15" text-anchor="start" font-weight="700">9,0</text><text x="200" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">milhares por verão</text></svg>
```

A, B e C têm o mesmo acerto e valores diferentes. D acerta **menos** do que A e vale **mais**. A causa está no preço de cada erro. Dizer "alta" em um ano fraco faz a fábrica perder 60 mil em relação ao lote pequeno, de 30 de lucro para 30 de prejuízo. Deixar de avisar um ano forte custa 50 mil, de 90 para 40. E os anos fracos são mais comuns.

Allan Murphy e Martin Ehrendorfer estudaram isso com previsões do tempo em 1987. Uma nota única de acerto não descreve a qualidade de uma previsão imperfeita, e o valor dela pode até **cair** quando o acerto sobe [@murphy1987]. Quem compara fornecedores de previsão por uma porcentagem está comparando a coisa errada.

A descoberta reaparece longe do clima. Em uma competição de previsão financeira com 163 equipes, os organizadores examinaram as 138 com previsões próprias. A correlação entre prever bem e investir bem foi de 0,04, ou seja, quase nenhuma [@makridakis2023, p. 16, 21]. Em um estudo de 2026 com baterias que compram e vendem energia, ainda sem revisão por pares, acertar o preço importou menos do que acertar a **ordem** das horas, da mais barata para a mais cara [@falezza2026, p. 1]. A decisão da bateria só usa a ordem.

## Prevemos que um pouco de dado traz um pouco de valor
Uma previsão que acerta 60% deveria valer alguma coisa, já que é melhor do que uma moeda. Para esta fábrica, ela vale **zero**.

Com acerto igual nos dois casos, o valor só sai do zero quando passa de 64,3%. Abaixo disso, a fábrica faria melhor ignorando o aviso e mantendo o lote pequeno. A parte "Linha a linha" mostra de onde vem o 64,3.

```svg alt="Gráfico do valor da previsão conforme o acerto: zero até 64%, depois sobe em linha reta até 20 mil com 100% de acerto; o ponto de 80% marca 8,8 mil" legenda="Na horizontal, o acerto; na vertical, o valor em milhares por verão. O trecho plano é dinheiro gasto em uma previsão que ninguém deveria seguir."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M44 30V206H382" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M44.0 206.0H137" stroke="#fb8b8b" stroke-width="6"/><path d="M137 206.0L369 38" stroke="#34d399" stroke-width="4"/><circle cx="239" cy="132" r="7" fill="#facc15"/><text x="225.0" y="128.07999999999998" font-size="17" fill="#facc15" text-anchor="end" font-weight="700">8,8</text><text x="357.0" y="32.0" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">20: teto</text><text x="89.5" y="192.0" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">vale zero</text><text x="44.0" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">50%</text><text x="136.95" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">64,3%</text><text x="239.0" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">80%</text><text x="369.0" y="228" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="212" y="256" font-size="15" fill="#e6edf3" text-anchor="middle">quanto a previsão acerta</text></svg>
```

O trecho plano tem consequência para o orçamento. Um projeto de dados com metade da verba nem sempre entrega metade do valor. Ele pode parar no trecho plano, e a conclusão da reunião seguinte será que "dados não funcionam aqui".

## Prevemos que a dúvida maior é a que mais merece dado
Parece natural investigar aquilo que menos se sabe. O valor segue outra regra: ele é maior onde a dúvida **divide a escolha**.

| Chance de procura alta | O que se faz sem dado | Teto do dado, por verão |
|---|---|---|
| 10% | Lote pequeno | 5 mil |
| 20% | Lote pequeno | 10 mil |
| 40% | Lote pequeno | 20 mil |
| 54,5% | Tanto faz | **27,3 mil** |
| 70% | Lote grande | 18 mil |
| 90% | Lote grande | 6 mil |

O pico fica em 54,5%, no ponto em que os dois lotes empatam. Não fica em 50%, onde a incerteza sobre a procura é máxima. Philippe Delquié mostrou que isso vale em condições bem gerais: a informação vale mais quando a pessoa está indiferente entre as opções, e menos conforme cresce a preferência inicial por uma delas [@delquie2008].

Use como filtro na próxima lista de pedidos. Pergunte a quem decide: "hoje, sem nada novo, você está em dúvida entre o quê e o quê?". Se a resposta vier na hora e com uma opção só, o dado vale pouco ali.

## Prevemos que a nossa ideia é das que funcionam
Empresas de internet testam ideias com sorteio: metade das pessoas vê a novidade, metade não. Ron Kohavi e colegas, da Microsoft, contaram o resultado de anos de testes desse tipo. **Um terço** das ideias melhorou a medida que devia melhorar. Em serviços já muito ajustados, como o buscador da casa, a proporção era menor ainda [@kohavi2013, p. 3 do PDF].

As ideias que chegaram ao teste já tinham passado por gente experiente que acreditava nelas. A frase dos autores é dura e útil: somos ruins em avaliar o valor de ideias.

Isso ajuda a escolher o $q$ da próxima parte, a chance de a previsão de Nélio ser boa. Ele diria 90%. Uma pessoa prudente começaria perto de um terço e pediria motivo para subir. O número vem de páginas de internet, e não de fábricas, e por isso serve de ponto de partida, não de resposta.

## Prevemos que hora poupada vira dinheiro
A primeira passada mostrou que 100 horas liberadas não aparecem no caixa. Duas medições recentes mostram o quanto a distância pode ser grande.

O ministério de negócios do Reino Unido testou um assistente de inteligência artificial com mil licenças. As pessoas anotaram quanto tempo achavam ter poupado. A equipe da avaliação fez duas correções: descontou as respostas que ninguém usou, e descontou as tarefas que só existiram **porque** a ferramenta existia [@dbt2025, p. 29].

| Tarefa | Horas poupadas, sem correção | Depois das duas correções |
|---|---|---|
| Redigir documentos | 1,5 | 1,3 |
| Análise de dados | 2,0 | 0,6 |
| Apresentações | 0,8 | 0 |
| Gerar imagens | 1,5 | $-0{,}5$ |

Duas horas viraram 36 minutos. Uma hora e meia virou meia hora de **perda**. E o relatório não encontrou evidência robusta de que o tempo poupado estivesse aumentando a produtividade, avisando que coletou poucos dados sobre isso [@dbt2025, p. 32].

Na Dinamarca, Anders Humlum e Emilie Vestergaard ligaram respostas de 25 mil pessoas aos registros oficiais de salário e jornada. Quem usava assistentes relatou poupar cerca de 3% do tempo. Nos registros, dois anos depois, o efeito sobre salários e horas era nulo, com margem que exclui efeitos médios maiores que 2% [@humlum2025, p. 1, 4]. O tempo existiu. Ele não apareceu onde Vânia procura.

## Prevemos que adiar é não decidir
Em muitas diretorias, "vamos ver isso em outubro" é um jeito educado de enterrar. Amos Tversky e Eldar Shafir mostraram por que a frase aparece tanto. Quando as opções entram em conflito, as pessoas tendem mais a adiar ou a procurar outra opção. Isso acontece até quando o conjunto **melhora**: uma alternativa boa a mais pode aumentar a vontade de não escolher [@tversky1992]. Lemos o resumo, que reúne vários estudos.

Isso descreve um adiamento, o que foge do conflito. Existe outro, que compra informação. Robert McDonald e Daniel Siegel calcularam o melhor momento de investir em algo que não tem volta. Nas simulações deles, com valores que consideram razoáveis, compensa esperar até o benefício valer o dobro do custo [@mcdonald1986]. O modelo supõe mercados e incertezas de um tipo bem particular, e o "dobro" não é regra para a sua sala. A direção do argumento serve: esperar tem valor quando algo vai ser revelado, e tem custo sempre.

De fora, os dois adiamentos são iguais. A pergunta que os separa: **o que vamos saber na data nova que não sabemos hoje?** Sem resposta, é fuga. Com resposta, é uma decisão, e merece o mesmo registro que um sim. A teoria de esperar, escalonar e abandonar está em [aula:opcoes]. Aqui interessa o papel que a diretoria assina.

# rodar
## Quatro consultas à mesma previsão
O guardanapo de Vânia comparou duas situações: sem dado e com dado perfeito. A vida acontece no meio. Este programa faz a conta do meio para qualquer previsão que diga "alta" ou "baixa". Mude os números do começo e rode de novo.

```python rodar
GANHO = {
    ("grande", "alta"): 90,
    ("grande", "baixa"): -30,
    ("pequeno", "alta"): 40,
    ("pequeno", "baixa"): 30,
}


def melhor(p):
    media = lambda lote: p * GANHO[lote, "alta"] + (1 - p) * GANHO[lote, "baixa"]
    return max(media("grande"), media("pequeno"))


def valor(p, acerta_alta, acerta_baixa):
    diz_alta = p * acerta_alta + (1 - p) * (1 - acerta_baixa)
    diz_baixa = 1 - diz_alta
    com = 0
    if diz_alta:
        com += diz_alta * melhor(p * acerta_alta / diz_alta)
    if diz_baixa:
        com += diz_baixa * melhor(p * (1 - acerta_alta) / diz_baixa)
    return com - melhor(p)


print("teto:", round(valor(0.4, 1, 1), 1))
for a, b in [(0.8, 0.8), (1, 2 / 3), (0.5, 1), (0.45, 1), (0.6, 0.6)]:
    acerto = 0.4 * a + 0.6 * b
    print(f"acerto {acerto:.0%}  vale {abs(valor(0.4, a, b)):.1f}")
```

A função `valor` faz o que uma pessoa sensata faria. Ela recebe o aviso, refaz a chance de procura alta e escolhe o melhor lote para a chance nova. Depois compara a média com a de quem não ouviu nada. Na última linha, a previsão que acerta 60% vale zero, porque depois do aviso "alta" o lote pequeno continua sendo a melhor escolha.

Troque o prejuízo de $-30$ por $-5$ e rode. A mesma previsão passa a valer outra coisa, sem que uma vírgula dela tenha mudado.

## As três mesas, com o dinheiro de cada uma
Nélio disse que a previsão servia também para o frete e para a contratação de verão. Vânia pediu a conta. Ele voltou com esta, feita com 80% de acerto. Os números são inventados.

| Decisão | O que muda | Vale por verão |
|---|---|---|
| Tamanho do lote | Evita o lote errado | 8,8 mil |
| Frete | Reserva caminhões com antecedência, mais barato | 14 mil |
| Contratação | Evita hora extra ou gente parada | 16 mil |
| **Soma** | | **38,8 mil** |

O projeto custa 35. Nenhuma mesa pagaria sozinha, e as três juntas pagam, com 3,8 de sobra. A sobra é pequena. Antes de festejar, Vânia faz três perguntas.

**Há ganho contado duas vezes?** Se o lote grande já inclui a hora extra no custo dele, parte dos 16 está dentro dos 8,8. O manual britânico de eficiência trata disso como regra básica: cada ganho entra uma vez só, sem repetição entre organizações [@gef2025, seção 4.5]. Para achar a repetição, siga o dinheiro até a conta que diminui. Duas linhas que diminuem a mesma conta são suspeitas.

**As decisões acertam juntas?** Quando a previsão erra o verão, ela erra nas três mesas no mesmo ano. A média não muda. O pior ano fica pior.

**Quem de fato vai mudar o que faz?** Se a chefe do frete já reservou caminhões por contrato anual, os 14 são zero até o contrato vencer.

## Quem paga os 35?
Se cada área pagar em proporção ao que ganha, a conta fica assim: lote 7,9, frete 12,6 e contratação 14,4. Todas saem ganhando um pouco.

::: teorema Existe divisão aceitável quando o conjunto paga
Se as áreas valorizam o dado em $v_1, \dots, v_n$, todos não negativos, e o custo é $C$, existe uma divisão $c_1 + \dots + c_n = C$ com $0 \le c_i \le v_i$ se, e só se, $C \le v_1 + \dots + v_n$.
:::

::: demonstracao
Se existe a divisão, somar $c_i \le v_i$ dá $C \le \sum v_i$. Na outra direção, seja $V = \sum v_i \ge C$. Se $V = 0$, então $C = 0$ e todos pagam zero. Se $V > 0$, tome $c_i = C\,v_i/V$. A soma é $C$, e $c_i \le v_i$ porque $C/V \le 1$. $\square$
:::

O teorema garante que o acordo existe. Ele não garante que apareça. Cada área conhece o próprio ganho melhor do que Vânia, e quem declara pouco paga pouco. A chefe da contratação pode dizer "para nós vale 5", e a soma declarada cai para 27,8. O projeto morre, embora valesse a pena para as três.

Duas saídas costumam funcionar. Uma é a empresa pagar do orçamento central e não perguntar a ninguém quanto pagaria. O risco é financiar coisas que ninguém quer. A outra é perguntar **que decisão mudaria e quanto**, em vez de "quanto você pagaria". É mais difícil diminuir um número quando ele vem com a conta à vista. Como repartir o custo depois está em [aula:showback].

## O teste de 6 mil, visto de perto
Na primeira passada, a equipe pediu 6 mil para um teste antes do pedido maior. Vale a pena comprar uma informação sobre a informação?

Suponha que ninguém saiba se a previsão é boa. Se for boa, acerta 80%. Se for ruim, não vale nada. Rodar a previsão custa 6 por verão. O teste ocupa um verão, custa 6 e diz com certeza qual das duas ela é. Depois dele, restam cinco verões para usar. Chame de $q$ a chance de ser boa.

- **Usar sem testar**, por cinco verões: $5 \times (8{,}8\,q - 6)$.
- **Testar e só usar se for boa**: $-6 + q \times 5 \times (8{,}8 - 6) = -6 + 14\,q$.
- **Não fazer nada**: 0.

| Chance de ser boa | Usar sem testar | Testar antes | Melhor |
|---|---|---|---|
| 30% | $-16{,}8$ | $-1{,}8$ | Nada |
| 50% | $-8{,}0$ | 1,0 | Testar |
| 70% | 0,8 | 3,8 | Testar |
| 90% | 9,6 | 6,6 | Usar direto |

O teste ganha no meio da tabela, onde há dúvida de verdade. Quem tem 90% de confiança perde um verão ao testar. Quem tem 30% faz melhor guardando os 6 mil para o congelador, e a terceira opção da primeira passada, "nada", era séria mesmo.

Com só a decisão do lote, o teste mal se paga em 50%. Se a previsão também servir ao frete e à contratação, somando mais 5 por verão, cada verão bom passa a render 7,8. O teste vale $-6 + 0{,}5 \times 39 = 13{,}5$. **As outras mesas não aumentam só o valor do projeto. Aumentam o valor de testar.**

Um banco pequeno levou essa conta bem mais longe. Por volta de 1990, o Signet, da Virgínia, queria prever quais clientes de cartão dariam lucro em condições diferentes. Não tinha como: só conhecia o resultado das condições que já oferecia, para o tipo de cliente que já aceitava. Passou então a sortear condições. A parte dos saldos que ninguém pagava subiu de 2,9% para quase 6%, e o prejuízo durou alguns anos. A direção tratou a perda como o preço do dado. A operação deu a volta, foi separada do banco e virou o Capital One [@provost2013, p. 9-11].

A história pede três cuidados, que são da aula. É um caso só, contado depois de dar certo; quem perdeu dinheiro do mesmo jeito e fechou não aparece em livro. Os autores defendem a ideia que o caso ilustra. E parte da conta caiu sobre pessoas que receberam um crédito que não conseguiram pagar, custo que não está nos 6%. O que Nélio pode copiar é a ordem das perguntas, feitas **antes** de começar: quanto aceitamos perder, por quanto tempo, quem mais paga e que resultado nos faz parar.

::: limite O que esta conta esconde
Ela supõe um teste que não erra, cinco verões iguais e nenhum desconto pelo tempo. Um teste real erra. A próxima seção mostra que, em uma leitura descuidada, este teste poderia não dizer quase nada.
:::

## Um verão é uma observação só
Aqui a primeira versão da aula tinha um buraco, e nós o consertamos na parte curta. Ela dizia que a fábrica compararia a previsão com o verão real e veria se o acerto passava de 80%. Um verão dá **um** resultado: acertou ou errou. Com um resultado, não se distingue 80% de 50%.

O conserto foi comparar **mercado por mercado**. A fábrica vende para 40 mercados, e a previsão diz, para cada um, se os pedidos serão altos ou baixos. Suponha 32 acertos em 40. É 80%. A margem de 95% vai de 64% a 91%. O piso encosta nos 64,3% em que a previsão deixa de valer alguma coisa.

E isso ainda é otimista. Os mercados tomam o mesmo sol. Se fizer calor em dezembro, a previsão "alta" acerta em quase todos de uma vez. Quando os resultados andam juntos, 40 observações informam menos do que 40. Com uma correlação de 0,2 entre mercados, a conta usual dá

$$ n_{\text{efetivo}} = \frac{40}{1 + 39 \times 0{,}2} \approx 4{,}5 $$

É como se fossem quatro ou cinco mercados independentes. A equipe precisa de outros verões, e eles existem: os do passado. Refazer a previsão dos últimos dez verões, usando só o que se sabia na véspera de cada um, custa menos do que esperar dez anos. O cuidado é não deixar o futuro vazar para dentro da conta, por exemplo escolhendo a fórmula depois de ver quais anos deram certo.

## O acerto veio em 70%. E agora?
Suponha que as contas terminem com 70%, e não com os 80% da primeira passada. É acima do mínimo de 64,3%. Quanto sobra?

Em cem verões: dos 40 fortes, 28 avisados e 12 perdidos; dos 60 fracos, 42 avisados e 18 errados.

$$ 28 \times 90 + 12 \times 40 + 42 \times 30 - 18 \times 30 = 3.720 $$

São 37,2 mil por verão, ou 3,2 a mais do que hoje. Rodar custa 6. **O dado tem valor e o projeto dá prejuízo**, se a única mesa for a do lote. As duas frases são verdadeiras ao mesmo tempo, e muita discussão some quando elas são ditas em separado.

Nélio tem três caminhos honestos. Pode encerrar. Pode procurar um jeito de rodar por menos de 3,2. Ou pode levar o número às outras duas mesas e refazer a conta delas com 70%, porque os 14 e os 16 foram calculados com 80% e também vão cair. O caminho desonesto, e o mais usado, é continuar citando os 38,8 da primeira tabela.

## A conversa de sete minutos
Nélio volta à sala de Vânia com uma página. Desta vez ela não vira o guardanapo.

"A decisão é o lote de novembro, e quem decide é a Joana", ele começa. "Sem previsão, esperamos 34. Com a melhor possível, 54. Então o teto é 20. Com 80% de acerto, o que esperamos é 8,8."

"E quanto você sabe sobre esses 80%?"

"Pouco. Por isso não peço o projeto. Peço 6 para refazer dez verões passados e acompanhar 40 mercados neste. Se ficar abaixo de 65%, eu mesmo encerro, porque abaixo disso a Joana faz melhor sem mim."

"E se passar?"

"Volto com as três decisões somadas. Já conversei com frete e contratação. Elas escreveram o próprio número, está no verso."

Vânia olha o verso e para em uma linha. "O frete tem contrato até março."

"Tem. Por isso os 14 só entram no segundo ano."

Ela assina. O que a convenceu não foi o tamanho do ganho. Foi Nélio ter dito, antes dela, em que caso ele próprio desistiria.

## Um caso inteiro: a plataforma que ficou para outubro
A fábrica de uniformes Orla Sul é fictícia, e os números são inventados, em milhares. O servidor de relatórios tem nove anos. Em maio, ele para por dois dias na semana do fechamento. Carlota, a diretora, pede a Floriano, gerente de dados: "quero uma proposta para resolver isso de vez".

### O pedido tem uma palavra escondida
"De vez" quer dizer muita coisa. Floriano e Benvinda, a arquiteta principal, voltam a Carlota antes de desenhar. "Resolver o quê? Que o fechamento não pare, ou que as áreas tenham dado novo?" Ela pensa. "O fechamento não pode parar. O resto eu quero, e não sei quanto."

A segunda conversa é com Cassilda, de finanças. Ela conta o que ainda não era público: a Orla Sul negocia a compra de uma segunda fábrica. Se comprar, a plataforma precisa servir às duas. Se não comprar, boa parte dela sobra.

### Três opções, e o que piora em cada uma
Na prática da autora, a proposta não traz "vantagens e desvantagens". Traz uma coluna só, com o mesmo espaço para todas: **o que piora se escolhermos esta**. A escolhida também a preenche.

```svg alt="Três cartões de opção com preço e o que piora em cada um; a opção C, em partes, está marcada" legenda="Compare na mesma altura: nome, preço em milhares, o que piora. A bandeira marca a escolha. Números inventados."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><rect x="8" y="12" width="124" height="226" rx="10" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><g transform="translate(56 22) scale(1.17)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="70" y="76" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">A. Reformar</text><text x="70" y="110" font-size="26" fill="#a9b7c6" text-anchor="middle" font-weight="700">60</text><text x="70" y="132" font-size="14.5" fill="#a9b7c6" text-anchor="middle">troca de peças</text><path d="M20 146H120" stroke="#fb8b8b" stroke-width="2"/><text x="70" y="168" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">piora</text><text x="70" y="192" font-size="14.5" fill="#e6edf3" text-anchor="middle">paga de novo</text><text x="70" y="211" font-size="14.5" fill="#e6edf3" text-anchor="middle">em dois anos</text><rect x="138" y="12" width="124" height="226" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><g transform="translate(186 22) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v2a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3v-2" /><path d="M3 15a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v2a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -2" /><path d="M7 8l0 .01" /><path d="M7 16l0 .01" /></g><text x="200" y="76" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">B. Tudo já</text><text x="200" y="110" font-size="26" fill="#6aaeff" text-anchor="middle" font-weight="700">300</text><text x="200" y="132" font-size="14.5" fill="#a9b7c6" text-anchor="middle">uma obra só</text><path d="M150 146H250" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="168" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">piora</text><text x="200" y="192" font-size="14.5" fill="#e6edf3" text-anchor="middle">180 perdidos,</text><text x="200" y="211" font-size="14.5" fill="#e6edf3" text-anchor="middle">se não comprar</text><rect x="268" y="12" width="124" height="226" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><g transform="translate(316 22) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M5 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M15 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M7 8l0 8" /><path d="M9 18h6a2 2 0 0 0 2 -2v-5" /><path d="M14 14l3 -3l3 3" /></g><text x="330" y="76" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">C. Em partes</text><text x="330" y="110" font-size="26" fill="#34d399" text-anchor="middle" font-weight="700">90</text><text x="330" y="132" font-size="14.5" fill="#a9b7c6" text-anchor="middle">e 12 por mês</text><path d="M280 146H380" stroke="#fb8b8b" stroke-width="2"/><text x="330" y="168" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">piora</text><text x="330" y="192" font-size="14.5" fill="#e6edf3" text-anchor="middle">dois sistemas</text><text x="330" y="211" font-size="14.5" fill="#e6edf3" text-anchor="middle">por 5 meses</text><g transform="translate(318 242) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M20 150H120M150 150H250M280 150H380"/></circle><text x="200" y="284" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">A escolhida também tem a sua linha vermelha.</text></svg>
```

- **A, reformar o servidor.** Custa 60 e segura uns dois anos. *Piora:* a mesma conversa volta em dois anos, com o preço de novo, e o conserto continua dependendo de uma pessoa.
- **B, a plataforma completa agora.** Custa 300. *Piora:* se a compra não sair, 180 dos 300 terão sido gastos com o que ninguém vai usar.
- **C, começar pelo que duas decisões usam e adiar o resto.** Fechamento e compra de tecido, por 90. O restante espera até 15 de outubro. *Piora:* cinco meses com dois sistemas ligados, a 12 por mês; a equipe aprende duas vezes; o comercial fica sem o relatório que pediu.

### A conta que mostra quando esperar compensa
Chame de $p$ a chance de a compra **não** sair. Em B, gasta-se 300 de qualquer jeito. Em C, gastam-se 90, mais $5 \times 12 = 60$ de espera. Depois, se a fábrica vier, faltam 210. Se não vier, faltam só 30.

$$ C(p) = 90 + 60 + 210\,(1-p) + 30\,p = 360 - 180\,p $$

C sai mais barata do que B quando $360 - 180\,p < 300$, ou seja, quando $p > 1/3$.

```svg alt="Gráfico do custo esperado: a opção B fica em 300 e a opção C cai conforme cresce a chance de a compra não sair; as linhas se cruzam em 33%" legenda="Na horizontal, a chance; na vertical, o custo esperado em milhares. À direita do ponto amarelo, esperar sai mais barato. Números inventados."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><path d="M50 30V240H380" fill="none" stroke="#64748b" stroke-width="2"/><rect x="146" y="34" width="96" height="206" fill="#facc15" fill-opacity=".13"/><path d="M50 112H376" stroke="#6aaeff" stroke-width="3.5"/><path d="M50 58L306 188" stroke="#34d399" stroke-width="3.5"/><circle cx="157" cy="112" r="7" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M50 58L306 188"/></circle><g transform="translate(300 82) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v2a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3v-2" /><path d="M3 15a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v2a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -2" /><path d="M7 8l0 .01" /><path d="M7 16l0 .01" /></g><text x="328" y="100" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">B: 300</text><g transform="translate(176 190) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M5 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M15 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M7 8l0 8" /><path d="M9 18h6a2 2 0 0 0 2 -2v-5" /><path d="M14 14l3 -3l3 3" /></g><text x="204" y="208" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">C: 360 − 180p</text><text x="158.66666666666666" y="30" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">vira em 33%</text><text x="50" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="146.0" y="262" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">30%</text><text x="242.0" y="262" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">60%</text><text x="366" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">100%</text><text x="200" y="288" font-size="15" fill="#e6edf3" text-anchor="middle">chance p de a compra da fábrica não sair</text><text x="200" y="312" font-size="15" fill="#a9b7c6" text-anchor="middle">Faixa amarela: o que Finanças acha possível.</text></svg>
```

| Chance de a compra não sair | B | C | Diferença |
|---|---|---|---|
| 30% | 300 | 306 | C custa 6 a mais |
| 40% | 300 | 288 | C custa 12 a menos |
| 60% | 300 | 252 | C custa 48 a menos |

Cassilda não aceita dizer um número. Aceita dizer uma faixa: entre 30% e 60%. É mais honesto e mais útil. Na faixa inteira, C perde pouco quando perde e ganha mais quando ganha. A conta deixa de fora o valor do dinheiro no tempo, a subida de preço e o que o comercial deixa de vender. Dois sistemas ligados têm aula própria, [aula:dualrun].

### O que foi dito na sala
Carlota lê as três colunas e para na C. "Por que você escreveu contra a sua própria proposta?"

"Porque a senhora vai descobrir em julho", responde Benvinda. "Prefiro que descubra hoje."

Uiara, do comercial, não está satisfeita. "Então a minha área espera de novo."

Floriano começa a explicar a conta, e Carlota o interrompe. "Espera, sim, e a escolha é minha. Em outubro você é a primeira da lista. Ou eu digo na sua frente que não vai ser." Uiara não sorri, mas anota a data.

### O que ficou por escrito, e o que aconteceu
O registro tem uma página. A parte da espera diz: **data**, 15 de outubro; **fatos que acordam antes**, a compra assinada ou desfeita; **contador**, o custo dos dois sistemas, e se passar de 15 por mês em dois meses seguidos a decisão volta à mesa; **quem olha**, Floriano, na primeira segunda do mês; **quem decide**, Carlota.

Em 15 de outubro, a compra não tinha sido assinada nem desfeita. Fora empurrada para o ano seguinte. **Nenhum fato chegou, e a data trabalhou sozinha.** Sem ela, a espera teria continuado em silêncio. Carlota decidiu gastar os 30 e escrever "não" no resto, com uma condição de volta: a compra assinada.

A espera custou 71, e não 60: em agosto uma carga falhou nos dois sistemas. O total foi $90 + 71 + 30 = 191$, contra os 300 de B. **Isso não prova que C era a melhor.** Prova que foi mais barata no mundo que aconteceu. Se a compra tivesse sido assinada na véspera da data, o total seria $90 + 71 + 210 = 371$, e a mesma decisão, com os mesmos motivos, pareceria um erro.

**Quem ganhou:** finanças, que não gastou por antecipação, e quem fecha o mês. **Quem perdeu:** Benvinda, que tinha desenhado a plataforma inteira e a viu virar um terço; a equipe de Floriano, com cinco meses de trabalho dobrado; e Uiara, que recebeu o não. **O que ninguém previu:** o comercial montou uma planilha própria em julho, com preços que não batiam com os do fechamento. A data tinha sido dita a Uiara, e ninguém perguntou o que ela faria até lá.

**Sinal de que é hora de mudar:** duas áreas pedirem o mesmo dado que ficou de fora. Aí o "não" protege menos do que custa.

# linhas
## Linhas 1 a 3: de onde sai o 54,5% e o 64,3%
As três primeiras linhas do caso guardam dois números que ninguém escreveu. Eles valem mais na reunião do que o lucro esperado.

**O ponto de virada da decisão.** Com chance $p$ de procura alta, o lote grande rende $90p - 30(1-p)$ e o pequeno, $40p + 30(1-p)$. O grande vence quando

$$ 50\,p > 60\,(1-p) \quad\Longleftrightarrow\quad p > \frac{60}{110} \approx 0{,}545 $$

O 50 é o que se deixa de ganhar em um ano forte com o lote pequeno. O 60 é o que se perde em um ano fraco com o grande. Só a razão entre os dois importa. A fábrica pode errar o lucro de cada cenário e ainda acertar a decisão, se acertar essas duas diferenças.

**O acerto mínimo.** Uma previsão só muda o lote se, depois do aviso "alta", a chance de alta passar de 54,5%. Com acerto $a$ igual nos dois casos e 40% de ponto de partida, a chance depois do aviso é

$$ \frac{0{,}4\,a}{0{,}4\,a + 0{,}6\,(1-a)} > \frac{60}{110} \quad\Longleftrightarrow\quad a > \frac{36}{56} \approx 0{,}643 $$

Esse é o joelho do gráfico da previsão. Nélio deve levá-lo à reunião como critério de parada, porque foi calculado antes de qualquer teste e não depende de o projeto ser simpático.

::: teorema Nenhum dado vale menos que zero, e nenhum vale mais que o teto
Para uma decisão com um número finito de opções, quem pode ignorar o dado tem valor esperado com o dado maior ou igual ao valor sem ele, e menor ou igual ao valor com informação perfeita. O valor é zero se, e só se, existe uma opção que é ótima depois de todas as mensagens possíveis.
:::

::: demonstracao
Seja $u(d, s)$ o resultado da opção $d$ no estado $s$, e $m$ a mensagem recebida.

**Piso.** Sem dado, escolhe-se $d^*$ que maximiza $E[u(d,s)]$. Para cada mensagem, $\max_d E[u(d,s) \mid m] \ge E[u(d^*,s) \mid m]$. Tirando a média sobre as mensagens, o lado direito vira $E[u(d^*,s)]$, o valor sem dado.

**Quando é zero.** A diferença é uma média de parcelas não negativas. Ela só é zero se todas forem zero, ou seja, se $d^*$ continuar ótima depois de cada mensagem com probabilidade positiva. Se houver alguma opção ótima para todas, ela alcança a média máxima, empata com $d^*$, e a diferença é zero.

**Teto.** Para cada mensagem, $\max_d E[u(d,s) \mid m] \le E[\max_d u(d,s) \mid m]$, porque o melhor de cada estado é pelo menos tão bom quanto uma opção fixa. A média do lado direito é o valor com informação perfeita. $\square$
:::

As três palavras que carregam o teorema são "pode ignorar o dado". Em uma empresa, às vezes não pode. Quando um painel obriga a agir a cada alerta, ou quando o número vira meta, o dado passa a poder fazer mal. A parte "Quebre de propósito" traz um caso de hospital.

## Quando a decisão tem muitos degraus, o joelho desaparece
O trecho plano do gráfico existe porque a fábrica só tem dois lotes. Um aviso fraco não chega a empurrar a escolha de um para o outro. Muitas decisões são diferentes: pode-se pedir 400 vacinas, ou 401.

Pense em um posto de saúde fictício que pede doses toda semana. Cada dose que falta custa 30, porque alguém volta para casa e é preciso remarcar. Cada dose que sobra custa 10. A procura varia em torno de uma média, com desvio de 20 doses, e supomos a curva em sino da estatística.

O pedido certo não é a média. Como faltar custa o triplo de sobrar, vale pedir o bastante para atender em $30/(30+10) = 75\%$ das semanas, o que dá a média mais 0,67 desvio. Com esse pedido, o custo médio da incerteza é proporcional ao desvio $\sigma$:

$$ \text{custo} = (30 + 10) \times \varphi(0{,}674) \times \sigma \approx 12{,}7\,\sigma $$

O $\varphi$ é a altura da curva em sino naquele ponto, 0,318. Com $\sigma = 20$, a incerteza custa 254 por semana. Se um dado novo reduzir o desvio para 15, custa 191. O dado vale 64 por semana, já arredondado, e nenhum acerto mínimo foi exigido.

| Força da ligação entre o dado e a procura (correlação) | Queda no desvio | Vale por semana |
|---|---|---|
| 0,3 | 5% | 12 |
| 0,6 | 20% | 51 |
| 0,8 | 40% | 102 |

Aqui um dado fraco vale pouco, em vez de zero. E vale **muito** pouco: dobrar a ligação de 0,3 para 0,6 multiplicou o valor por mais de quatro. A regra prática que junta os dois casos: dado fraco raramente paga. Quando a escolha é entre poucas opções, ele pode não valer nada. Quando a escolha é contínua, ele vale menos do que a intuição promete.

## Linha 4: comparar com hoje, e não com a escuridão
"Hoje a fábrica escolhe o lote sem saber." A frase é quase verdadeira. Joana, a chefe da produção, olha o calendário, lembra do verão passado e liga para dois mercados. O dado novo concorre com **isso**.

O guia britânico de avaliação de propostas pede que toda opção seja comparada com o que acontece se nada mudar, e lembra que essa situação não é o mesmo que não fazer nada: as pessoas continuam trabalhando e se ajustando [@greenbook2026, capítulo 4]. Se Joana já acerta 60% com o telefone, a previsão de Nélio precisa ganhar da Joana, e não de uma moeda.

Pergunte a ela antes de calcular. Três coisas costumam acontecer. A linha de base sobe, e o projeto encolhe. Joana conta um sinal que ninguém tinha registrado, e a previsão melhora. E ela deixa de descobrir pelo corredor que um projeto pretende decidir no lugar dela.

## Linha 5: o preço inteiro
Os 35 mil da linha 5 são o preço que Nélio lembrou. Vânia procura o que falta.

| Custo | Costuma ficar fora porque | Pergunta que o encontra |
|---|---|---|
| Manter a previsão nos verões seguintes | O projeto "termina" | Quem conserta quando um mercado muda o sistema? |
| Horas de quem fornece o dado | Não saem da verba de Nélio | Quem vai digitar, e o que deixa de fazer? |
| Conferir se continua acertando | Parece desconfiança | Quem olha o acerto em março? |
| Proteger dados de pessoas | "É assunto do jurídico" | Precisamos do nome do cliente, ou do total do mercado? |
| Desligar | Ninguém gosta de escrever isso | O que apagamos, e quem para de receber? |

A quarta linha pode baratear o projeto inteiro. Para escolher o lote, o total por mercado resolve. Não é preciso saber quem comprou. Pedir menos dado pessoal reduz custo, risco e prazo ao mesmo tempo.

## Quando dá para dizer que um dado é melhor do que outro, para qualquer uso
A tabela da previsão mostrou que B, com 80%, é pior do que D, com 78%, para esta fábrica. Para outra, com outros prejuízos, a ordem se inverte. Existe algum caso em que um dado seja melhor para **todo mundo**?

David Blackwell respondeu em 1951, comparando experimentos. Um experimento é mais informativo do que outro quando tudo o que se consegue com o segundo também se consegue com o primeiro. Isso acontece quando o segundo pode ser fabricado a partir do primeiro, acrescentando ruído [@blackwell1951].

::: exemplo O relatório diário e o resumo do mês
Quem tem as vendas de cada dia pode somar e produzir o total do mês. Quem só tem o total não consegue voltar aos dias. Logo o diário serve para toda decisão a que o mensal serve, e talvez para outras. O contrário não vale.

Compare agora o diário de vendas com a pesquisa de satisfação. Nenhum pode ser fabricado a partir do outro. Não faz sentido perguntar qual dos dois é "o melhor dado". Cada um ganha em alguma decisão.
:::

::: demonstracao A direção usada no exemplo
Suponha que a mensagem $y$ seja obtida de $x$ por um sorteio que não olha para o estado do mundo. Seja $f(y)$ a melhor regra de quem recebe $y$. Quem recebe $x$ pode fazer o mesmo sorteio, obter um $y$ e aplicar $f$. O resultado tem a mesma média. Portanto a melhor regra com $x$ rende pelo menos o mesmo, em qualquer decisão. $\square$
:::

A consequência para o orçamento é direta. Guardar o dado detalhado compra opções futuras, e agregá-lo cedo as destrói. Guardar custa dinheiro e risco, e quando se trata de gente há limite legal. O equilíbrio está em [aula:custodados].

## Quem não pode perder 30 mil faz outra conta
Tudo até aqui usou médias. A média supõe que perder 30 em um ano e ganhar 30 em outro se compensem. Para uma fábrica com caixa curto, um ano de prejuízo fecha a porta antes do ano bom.

Com a previsão de 80%, a chance de fazer o lote grande em um ano fraco é $0{,}6 \times 0{,}2 = 12\%$ por verão. Em cinco verões, a chance de isso acontecer ao menos uma vez é $1 - 0{,}88^5 \approx 47\%$.

Se a regra da casa for "nunca arriscar um ano de prejuízo", o lote grande está proibido enquanto a previsão puder errar. Então a escolha é sempre o pequeno, e a previsão vale **zero**, com 80% ou com 95% de acerto. A mesma previsão vale 8,8 para a concorrente rica.

Daí sai uma pergunta que precisa vir antes de qualquer planilha: "existe um resultado que esta empresa não aceita, por melhor que seja a média?". Vânia sabe a resposta. Nélio costuma não perguntar.

## O que não cabe em dinheiro também precisa de forma
Alguns efeitos de um projeto de dados não têm preço razoável: a produção parar de brigar com o comercial em novembro, a Joana dormir melhor, o cliente receber no dia. Há dois erros comuns com eles. Um é inventar um valor, que Vânia derruba em um minuto, junto com o resto da página. O outro é jogá-los em uma lista de adjetivos no fim.

O guia britânico de avaliação pede que esses efeitos sejam descritos em quantidade ou em qualidade, ao lado da conta, e manda calcular também o valor em que a decisão viraria [@greenbook2026, capítulo 2]. Dá para juntar as duas ideias.

::: exemplo Uma pergunta de virada
O projeto custa 6 e rende 3,2 em dinheiro. Faltam 2,8. A pergunta para Joana e Vânia: "evitar a briga de novembro, que toma três reuniões e atrasa a compra de embalagem, vale 2,8 mil por ano para nós?".

Ninguém precisou dizer quanto vale a paz entre duas áreas. Foram suficientes uma comparação e duas pessoas que conhecem a briga. Se a resposta for "vale, e com folga", a decisão está tomada e o motivo está escrito. Se for "nem perto", também.
:::

A forma tem três partes: o que muda, para quem, e como alguém de fora verificaria. "Melhora a colaboração" não tem nenhuma das três.

## Cinco práticas para um pedido que aguenta outubro
O caso da Orla Sul usou cinco práticas da autora. São experiência de trabalho, e não pesquisa. Cada uma vem com o preço.

**1. A coluna do que piora, igual para todas.** *Porque* a pessoa que libera a verba vai achar o defeito de qualquer jeito, e quem o escreve primeiro continua sendo ouvido. Peça a quem prefere outra opção que revise a coluna da sua. *Preço:* alguém pode usar a sua frase contra você. *Quando não usar:* se só existe uma opção de verdade, diga isso. Não monte uma adversária fraca para ganhar dela.

**2. Adiar com data, fato, contador e alguém que olha.** *Porque* cada peça cobre a falha da outra: o fato pode nunca chegar, a data pode chegar cedo, o contador mostra que esperar ficou caro. *Preço:* uma pessoa carrega a espera todo mês. *Quando não usar:* se a resposta de hoje já é "não". Um não com motivo é mais gentil do que uma espera de mentira, e está em [aula:dizernao]. O "ainda não" de quem revisa um desenho está em [aula:board]; aqui, quem espera é a verba.

```svg alt="Uma decisão em espera pode ser acordada por um fato, por uma data ou por um contador; nos três casos alguém decide e escreve" legenda="À esquerda, a decisão parada. O primeiro dos três despertadores que tocar leva à mesma caixa verde."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><rect x="12" y="92" width="118" height="74" rx="10" fill="#2e2347" stroke="#c084fc" stroke-width="2.5"/><g transform="translate(57 99) scale(1.0)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="71" y="152" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">em espera</text><path d="M130 129H146V38H166" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M174 38l-10 -6v12z" fill="#facc15" transform="rotate(0 174 38)"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M130 129H146V38H166"/></circle><rect x="176" y="14" width="196" height="48" rx="10" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><g transform="translate(186 26) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="218" y="44" font-size="15.5" fill="#e6edf3" text-anchor="start" font-weight="700">um fato chega</text><path d="M130 129H146V128H166" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M174 128l-10 -6v12z" fill="#6aaeff" transform="rotate(0 174 128)"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M130 129H146V128H166"/></circle><rect x="176" y="104" width="196" height="48" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><g transform="translate(186 116) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2v-12" /><path d="M16 3v4" /><path d="M8 3v4" /><path d="M4 11h16" /></g><text x="218" y="134" font-size="15.5" fill="#e6edf3" text-anchor="start" font-weight="700">a data chega</text><path d="M130 129H146V218H166" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M174 218l-10 -6v12z" fill="#fb8b8b" transform="rotate(0 174 218)"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M130 129H146V218H166"/></circle><rect x="176" y="194" width="196" height="48" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><g transform="translate(186 206) scale(1.0)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 13a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -6" /><path d="M15 9a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v10a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -10" /><path d="M9 5a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v14a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -14" /><path d="M4 20h14" /></g><text x="218" y="224" font-size="15.5" fill="#e6edf3" text-anchor="start" font-weight="700">o contador passa</text><path d="M373 38H387M373 218H387" stroke="#34d399" stroke-width="2.5"/><path d="M373 128H387V293H380" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M374 293l-10 -6v12z" fill="#34d399" transform="rotate(180 374 293)"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M373 128H387V293H380"/></circle><path d="M387 38V128" stroke="#34d399" stroke-width="2.5"/><rect x="92" y="272" width="274" height="42" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><g transform="translate(102 281) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="243" y="299" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">alguém decide e escreve</text><text x="12" y="34" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Três</text><text x="12" y="54" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">despertadores</text></svg>
```

**3. O que vem com a escolha e o que é só de hoje.** Separe os defeitos em duas listas. "Dois sistemas ligados" acaba em outubro. "Depender de um fornecedor" vem com a escolha e fica. *Porque* um defeito passageiro, escrito sem data, vira argumento eterno; e um permanente, escrito como passageiro, é promessa falsa. *Preço:* discutir em que lista cada item cai. *Quando não usar:* em pedido pequeno, de poucas linhas.

**4. Três selos: projetado, medido, meta.** Todo número leva um. *Porque* a projeção de maio, citada em setembro, já soa como fato. *Preço:* a página fica menos bonita, e quase tudo nela é projetado, o que assusta. *Quando não usar:* nunca é demais; em conversa, diga o selo em voz alta. Os selos na página curta estão em [aula:umapagina]; aqui, eles servem para medir o próprio erro.

```svg alt="Três barras: 60 projetado, 71 medido e 50 de meta; só a medida é cheia" legenda="Contorno tracejado é número que ainda não aconteceu. Barra cheia é número que alguém mediu. Valores inventados."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="12" y="26" font-size="15.5" fill="#e6edf3" text-anchor="start" font-weight="700">Custo da espera em cinco meses, em milhares</text><g transform="translate(24 52) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 19a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M19 7a2 2 0 1 0 0 -4a2 2 0 0 0 0 4" /><path d="M11 19h5.5a3.5 3.5 0 0 0 0 -7h-8a3.5 3.5 0 0 1 0 -7h4.5" /></g><text x="58" y="61" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">projetado</text><text x="58" y="80" font-size="14.5" fill="#a9b7c6" text-anchor="start">antes de começar</text><rect x="192" y="48" width="138" height="32" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="6 4"/><text x="340.0" y="71" font-size="19" fill="#6aaeff" text-anchor="start" font-weight="700">60</text><g transform="translate(24 114) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0" /><path d="M11 12a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /><path d="M13.41 10.59l2.59 -2.59" /><path d="M7 12a5 5 0 0 1 5 -5" /></g><text x="58" y="123" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">medido</text><text x="58" y="142" font-size="14.5" fill="#a9b7c6" text-anchor="start">cinco faturas</text><rect x="192" y="110" width="163" height="32" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2.5"/><text x="365.29999999999995" y="133" font-size="19" fill="#34d399" text-anchor="start" font-weight="700">71</text><g transform="translate(24 176) scale(1.17)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 12a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /><path d="M7 12a5 5 0 1 0 10 0a5 5 0 1 0 -10 0" /><path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0" /></g><text x="58" y="185" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">meta</text><text x="58" y="204" font-size="14.5" fill="#a9b7c6" text-anchor="start">o que se queria</text><rect x="192" y="172" width="115" height="32" rx="4" fill="#2e2347" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="6 4"/><text x="317.0" y="195" font-size="19" fill="#c084fc" text-anchor="start" font-weight="700">50</text><g class="move"><path d="M6 -6l9 6l-9 6z" fill="#facc15"/><animateTransform attributeName="transform" type="translate" calcMode="discrete" dur="6s" repeatCount="indefinite" values="0 64;0 126;0 188"/></g><text x="200" y="244" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Só a barra cheia aconteceu.</text></svg>
```

Os 71 dizem algo sobre Floriano e Benvinda: erraram por 11 em 60, perto de 18%, para menos. Guarde os pares. Com três ou quatro, a próxima projeção já nasce com uma correção honesta.

**5. Dois pedidos quando são dois sins.** O fechamento dependia só de Carlota. O resto dependia da compra. Um pedido único teria prendido o fechamento por cinco meses. *Porque* a parte sem polêmica não pode ficar refém da outra. *Preço:* o segundo pedido perde a carona, e pode nunca passar. *Quando não usar:* se a primeira parte não serve sozinha, separar é esconder o tamanho da conta.

### O pedido da Orla Sul, em uma página
::: exemplo O que Carlota assinou em maio (caso fictício, em milhares)
**Decisão.** Como o fechamento do mês deixa de parar. **Quem decide:** Carlota, em 22 de maio.

**Recomendação.** Opção C: 90 agora, para fechamento e compra de tecido. O resto em espera até 15 de outubro.

**Fica pior.** Dois sistemas por cinco meses, a 12 por mês (projetado). O comercial espera.

**Por que não A.** Volta em dois anos. **Voltaria à mesa se** a empresa fosse vendida nesse prazo.

**Por que não B.** 180 perdidos se a segunda fábrica não vier. **Voltaria à mesa se** a chance de não vir caísse abaixo de um terço.

**Não sabemos.** O tempo que a equipe leva para operar dois sistemas. Ninguém aqui fez isso.

**Assinam.** Carlota pela escolha, Cassilda pela faixa de 30% a 60%, Benvinda pelos preços, Floriano pelas horas.
:::

Repare nas assinaturas. Cada pessoa assina a parte que sabe, e ninguém assina a conta inteira sozinho.

### A folha das opções, em branco
::: exemplo Uma por opção, com o mesmo espaço
**Opção:** ______ **Custa:** ______ (projetado / medido) **Fonte:** ______

**Resolve para quem, em que decisão:** ______

**O que piora, e para quem:** ______

**Vem com a escolha:** ______ **É só de hoje, até:** ______

**O que teria de ser verdade para esta ser a melhor:** ______

**Conferida por alguém que prefere outra:** ______
:::

### A folha da decisão adiada, preenchida e em branco
| Campo | Orla Sul | A sua |
|---|---|---|
| O que fica parado | Plataforma para as outras áreas | ______ |
| O que vamos saber que não sabemos hoje | Se a segunda fábrica vem | ______ |
| Data que acorda | 15 de outubro | ______ |
| Fatos que acordam antes | Compra assinada ou desfeita | ______ |
| Contador, e o limite dele | Dois sistemas: 15 por mês, dois meses seguidos | ______ |
| Quanto custa esperar | 12 por mês (projetado) | ______ |
| Quem olha, e quando | Floriano, primeira segunda do mês | ______ |
| Quem fica esperando, e o que faz até lá | Comercial; **não perguntamos** | ______ |
| Quem decide na data | Carlota | ______ |
| Se a data chegar sem fato novo | Decide com o que há; não adia de novo sem escrever por quê | ______ |

A oitava linha é a que a Orla Sul deixou em branco, e foi por ali que entrou a planilha paralela. O que fazer quando um prazo vence está em [aula:relogiodecisao].

## A página de Nélio, preenchida
::: exemplo Pedido de 6 mil para um teste (caso fictício)
**Decisão.** Tamanho do lote de verão. Quem decide: Joana. Data: 10 de novembro.

**Hoje.** Lote pequeno, 34 mil esperados por verão.

**Teto.** 20 mil por verão, com previsão que nunca erra.

**Esperado.** 8,8 mil com 80% de acerto. Ninguém mediu esse acerto ainda.

**Pedido.** 6 mil: refazer dez verões passados e acompanhar 40 mercados neste, sem mudar o lote.

**Paramos se.** O acerto ficar abaixo de 65%, ou se Joana disser que não usaria o aviso.

**Se der certo.** Voltamos em abril com lote, frete e contratação. Frete só a partir do segundo ano, por contrato.

**Dinheiro no caixa neste ano:** nenhum. **Tempo pedido a outras áreas:** 20 horas do comercial. **Dado de pessoas:** nenhum; só totais por mercado.

**Se a resposta for não.** Continuamos com o lote pequeno. É uma escolha razoável.
:::

A linha "dinheiro no caixa neste ano: nenhum" parece um tiro no próprio pé. Ela é a mais útil da página. Quem libera a verba vai descobrir isso de qualquer maneira, e a pergunta é por quem.

# quebre
## Para onde vão as cem horas
O pedido que a primeira passada quebrou dizia "o projeto põe 68.000 no caixa". Vale seguir as 100 horas por mês depois que elas são liberadas, porque é ali que a promessa se perde.

Suponha que venham de 20 pessoas. São 5 horas por mês para cada uma, perto de 14 minutos por dia útil. Ninguém atende uma loja nova com 14 minutos espalhados entre dois telefonemas. Se as mesmas 100 horas viessem de uma única pessoa, seriam mais de metade do mês dela, e daria para combinar outro trabalho.

```svg alt="Em cima, vinte quadros com uma fatia fina cada, 14 minutos por dia; embaixo, uma única barra preenchida em mais da metade" legenda="As fatias rosadas somam o mesmo que a barra verde. Só a de baixo dá para combinar com alguém."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="14" y="26" font-size="17" fill="#facc15" text-anchor="start" font-weight="700">100 horas por mês</text><text x="14" y="58" font-size="15" fill="#e6edf3" text-anchor="start">de 20 pessoas: 14 minutos por dia cada</text><rect x="14" y="70" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="14" y="70" width="3" height="26" fill="#fb8b8b"/><rect x="51" y="70" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="51" y="70" width="3" height="26" fill="#fb8b8b"/><rect x="88" y="70" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="88" y="70" width="3" height="26" fill="#fb8b8b"/><rect x="125" y="70" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="125" y="70" width="3" height="26" fill="#fb8b8b"/><rect x="162" y="70" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="162" y="70" width="3" height="26" fill="#fb8b8b"/><rect x="199" y="70" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="199" y="70" width="3" height="26" fill="#fb8b8b"/><rect x="236" y="70" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="236" y="70" width="3" height="26" fill="#fb8b8b"/><rect x="273" y="70" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="273" y="70" width="3" height="26" fill="#fb8b8b"/><rect x="310" y="70" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="310" y="70" width="3" height="26" fill="#fb8b8b"/><rect x="347" y="70" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="347" y="70" width="3" height="26" fill="#fb8b8b"/><rect x="14" y="104" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="14" y="104" width="3" height="26" fill="#fb8b8b"/><rect x="51" y="104" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="51" y="104" width="3" height="26" fill="#fb8b8b"/><rect x="88" y="104" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="88" y="104" width="3" height="26" fill="#fb8b8b"/><rect x="125" y="104" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="125" y="104" width="3" height="26" fill="#fb8b8b"/><rect x="162" y="104" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="162" y="104" width="3" height="26" fill="#fb8b8b"/><rect x="199" y="104" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="199" y="104" width="3" height="26" fill="#fb8b8b"/><rect x="236" y="104" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="236" y="104" width="3" height="26" fill="#fb8b8b"/><rect x="273" y="104" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="273" y="104" width="3" height="26" fill="#fb8b8b"/><rect x="310" y="104" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="310" y="104" width="3" height="26" fill="#fb8b8b"/><rect x="347" y="104" width="30" height="26" rx="3" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="347" y="104" width="3" height="26" fill="#fb8b8b"/><text x="14" y="166" font-size="15" fill="#e6edf3" text-anchor="start">de 1 pessoa: mais de meio mês</text><rect x="14" y="178" width="363" height="34" rx="4" fill="#17202c" stroke="#5b6b7d" stroke-width="1.5"/><rect x="14" y="178" width="227" height="34" rx="4" fill="#34d399"/><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">o mesmo total, outro uso</text></svg>
```

| Destino do tempo | O que aparece, e onde | O que escrever no pedido |
|---|---|---|
| Menos hora extra | Dinheiro, na folha do mês seguinte | Valor, mês e conta que diminui |
| Uma contratação que deixa de ser feita | Dinheiro, só se a vaga existia e foi cancelada | Nome da vaga e quem a cancela |
| Mais atendimentos com a mesma gente | Produção maior, sem mexer no caixa | Quantos a mais, medidos por quem |
| Trabalho feito com mais cuidado | Menos erro, menos retrabalho | O erro de hoje e a meta |
| Um respiro para quem estava no limite | Menos doença e menos saída, com atraso | Dizer em palavras. Não inventar valor |
| Tarefas novas criadas pela ferramenta | Nada, ou perda | Medir e descontar |

O governo britânico separa os dois primeiros destinos dos outros. Chama de ganho que libera caixa aquele que pode reduzir o gasto, e trata o tempo de equipe poupado por um sistema novo como exemplo do outro tipo: vale, pode ser convertido em dinheiro para comparar propostas, e não reduz o orçamento de ninguém [@gef2025, seção 4.1]. Os dois tipos entram no documento, em linhas separadas.

A última linha da tabela é a surpresa do estudo do ministério britânico. Parte do tempo "poupado" foi gasto em tarefas que antes ninguém achava necessárias [@dbt2025, p. 29]. Quando a imagem para a apresentação custa um minuto, aparecem dez imagens.

## O alerta que chegava a quem já sabia
Hospitais dos Estados Unidos usaram um programa que calculava, a cada 15 minutos, o risco de cada pessoa internada desenvolver sepse, uma reação grave a infecção. Andrew Wong e colegas testaram o programa em um hospital universitário, com 38.455 internações [@wong2021].

O número que os fabricantes costumam mostrar, uma medida geral de acerto, ficou em 0,63 numa escala em que 0,5 é sorteio e 1 é perfeito. Era bem pior do que o divulgado por quem vendia. O estudo, porém, fez a pergunta desta aula: **o alerta mudava alguma coisa?**

| O que aconteceu | Pessoas |
|---|---|
| Tiveram sepse | 2.552 |
| O programa não avisou | 1.709 (67%) |
| O programa apontou, e elas não tinham recebido antibiótico a tempo | 183 (7%) |
| Internações com alerta | 6.971 de 38.455 (18%) |

As 183 são o valor do dado: gente em quem um aviso podia trazer uma ação que a equipe ainda não tinha tomado. As outras acertadas já estavam em tratamento. Do outro lado da balança, quase uma em cada cinco internações gerava alerta, e a equipe precisava olhar cada um.

O teorema da parte anterior dizia que um dado que se pode ignorar nunca faz mal. O alerta de hospital não pode ser ignorado de graça. Cada um toma atenção de alguém, e atenção gasta em alarme falso falta em outro leito. **O custo de olhar o dado também entra na conta**, e quase nunca está na página.

::: limite O que este caso não diz
É um hospital e uma versão do programa, e lemos o resumo estruturado e os pontos principais, e não o artigo inteiro. O estudo compara o alerta com a prática que já existia. Ele não mediu se as 183 pessoas teriam se recuperado melhor com o aviso.
:::

## "Empresas que usam dados são 6% mais produtivas"
Uma frase assim abre muitos pedidos de verba. Vá até a fonte antes de usá-la.

Oliver Müller, Maria Fay e Jan vom Brocke reuniram dados de 814 empresas entre 2008 e 2014 e compararam quem tinha sistemas de análise de dados em uso com quem não tinha. O resumo do artigo fala em ganho de produtividade de 3% a 7%, concentrado em setores intensivos em tecnologia ou muito competitivos. Fora deles, o estudo não encontrou melhora mensurável [@muller2018].

Dentro do artigo há mais. As empresas mais produtivas podem ter dinheiro sobrando para comprar sistemas, e então a seta vai no sentido contrário. As autorias testaram isso com um método que tenta isolar a causa. Para o conjunto das empresas, o efeito **encolheu bastante e deixou de ser distinguível de zero**. O texto conclui que a direção da causa continua incerta nesse caso, e que a evidência não sustenta por inteiro a primeira hipótese [@muller2018, p. 22 do manuscrito]. Nos setores intensivos e competitivos, elas consideram a leitura causal mais clara.

É um estudo sério, que mostra o próprio limite. O problema está no caminho entre a página 22 e o slide. Três ressalvas acompanham o número, se você quiser usá-lo: é média, é de certos setores, e a causa ficou em dúvida no geral. Para Vânia, a média de 814 empresas também não responde à pergunta sobre o lote.

## O retorno que vem no folheto do fornecedor
O segundo número favorito dos pedidos é o retorno calculado por quem vende. Ele costuma sair de clientes que responderam a uma pesquisa, e quem desistiu do produto não respondeu. Também costuma somar horas a preço de salário, sem descontar as que não viraram nada.

Você não precisa acusar ninguém. Quatro perguntas por e-mail resolvem.

1. Quantos clientes compraram, e quantos responderam?
2. O número inclui quem cancelou?
3. Que parte é dinheiro que saiu ou entrou, e que parte é tempo convertido?
4. Podemos falar com um cliente do nosso tamanho que parou de usar?

A quarta é a melhor. Uma resposta boa conta por que ele parou, e isso informa mais sobre a sua fábrica do que dez histórias de sucesso. Um fornecedor sério costuma ter essa resposta pronta.

## Mais dados, menos ganho por dado
Outro argumento comum pede verba para juntar "tudo". Patrick Bajari e colegas usaram dados de vendas da Amazon para ver o que melhora uma previsão de procura. Acompanhar o **mesmo produto por mais tempo** ajudou, com ganho cada vez menor. Juntar **mais produtos** da mesma categoria quase não ajudou [@bajari2019].

Isso vale para um tipo de previsão, em uma empresa, com os modelos da época. A forma do argumento serve em qualquer lugar: "mais" tem direções, e nem todas rendem. Nélio pode precisar de mais verões do mesmo mercado, e não de mais mercados no mesmo verão. As duas coisas custam valores muito diferentes.

## O censo que ficou sem verba
Em abril de 2021, o instituto brasileiro de estatística suspendeu as provas para contratar recenseadores. O motivo informado foi o corte de **96%** dos recursos previstos para o censo daquele ano [@agenciabrasil2021].

Olhe o caso com o método desta aula. Que decisões usam a contagem de pessoas? Uma delas está escrita em lei e reparte dinheiro: os fundos que transferem parte dos impostos federais a estados e municípios. Em maio de 2021, o Supremo Tribunal Federal determinou que a União tomasse as medidas para fazer o censo em 2022. A ementa cita os dois fundos e diz que manter informações desatualizadas influencia fortemente o rateio. Cita também o acompanhamento das políticas de transferência de renda [@stf2021].

O caso ensina três coisas sobre pedir dinheiro para dados.

**A economia aparece hoje, e a perda aparece espalhada.** O corte tinha uma linha no orçamento. O prejuízo se dividia por milhares de municípios, ao longo de anos, e nenhum deles tinha assento na reunião do corte.

**Um erro de repartição não é prejuízo para o país inteiro.** Se um município recebe de menos, outro recebe de mais. A soma dá zero, e a injustiça é real. A conta de lucro esperado não enxerga isso. É preciso dizer quem perde.

**O valor precisou de um tribunal.** Dado que serve a todos costuma ficar sem quem o defenda, e o argumento "todo mundo usa" soa, para quem corta, como "ninguém em particular vai reclamar".

## Um censo que alguém calculou
A Nova Zelândia tentou pôr número no mesmo bem. Um estudo encomendado pelo instituto de estatística do país estimou benefícios de quase 1 bilhão de dólares neozelandeses em 25 anos, cinco de ganho líquido para cada dólar investido [@statsnz2020, p. 7]. O documento oficial que cita o estudo lista, na mesma página, por que a conta é frágil: não há preço de mercado, não há substituto próximo, e muitos usos são particulares e ninguém os vê.

Repare em quem encomendou. Um instituto que depende da verba pagou pelo estudo que justifica a verba. Isso não torna o número falso. Obriga a ler as premissas com o cuidado que se daria a um fornecedor. O mesmo vale para o pedido de Nélio, e por isso ele deve pôr o próprio interesse à vista: se o projeto for aprovado, o trabalho é dele.

## Por que Vânia corta até projetos bons
Nélio acha que Vânia recusa por falta de visão. Um modelo pequeno mostra que ela pode recusar projetos que valem a pena e estar agindo bem.

Um projeto rende 12. O custo verdadeiro é 4 ou 9, e só Nélio sabe qual. Se Vânia aceitar pagar até 9, Nélio pedirá 9 sempre, porque a sobra facilita a vida dele. A empresa ganha $12 - 9 = 3$, seja qual for o custo.

Se ela avisar que paga no máximo 4, os projetos de custo 9 morrem, embora rendessem 3. Os de custo 4 passam e rendem 8. Com chance $q$ de o custo ser 4, o teto baixo rende $8q$. Ele vence o teto alto quando

$$ 8q > 3 \quad\Longleftrightarrow\quad q > \frac{3}{8} $$

Com chances iguais, cortar rende 4 em média e aceitar tudo rende 3. **Recusar metade dos projetos bons é a melhor política disponível, porque ela não consegue distinguir os pedidos inchados.**

Rick Antle e Gary Eppen mostraram em 1985 que esses três hábitos nascem juntos: sobra em alguns orçamentos, racionamento em outros e uma exigência de retorno acima do custo do dinheiro. Com informação desigual entre quem pede e quem libera, eles aparecem até em uma organização bem desenhada [@antle1985].

O que Nélio pode fazer com isso? Diminuir a diferença de informação. Mostrar o orçamento aberto, com o preço de cada parte e a fonte. Dizer onde existe folga e para que ela serve. Um experimento na Bahia, com 233 profissionais, sugere que o caminho funciona. Quem respondia como gerente pediu, em média, 9,4% acima do necessário quando só ele sabia o valor real. Quando a informação era conhecida, a sobra desapareceu. Entre quem respondia como diretor, caiu de 5,8% para 2,0% [@faria2011, p. 87-89]. Era um questionário com situações imaginadas, e não o orçamento de uma empresa de verdade.

Muita gente aposta em outro remédio, o bônus para quem fica dentro da meta. Um experimento em Brasília, com 139 estudantes de contabilidade, comparou orçamentos pedidos com e sem esse prêmio. Dentro de cada tipo de área, o prêmio não mudou a sobra de modo distinguível do acaso, e as respostas variavam muito de pessoa para pessoa [@silva2019, p. 64-65]. São estudantes e uma decisão só. O resultado não prova que bônus não faz diferença. Mostra que ela não é tão certa quanto parece na reunião.

Outra pesquisa brasileira, com 107 gestores de empresas grandes, encontrou menos propensão a inflar o orçamento entre quem participava mais do planejamento estratégico. Ela testou se a causa era a melhora da informação e **não** conseguiu confirmar [@peyerl2020, p. 12]. O efeito da transparência é plausível e ainda não está bem explicado. O alvo folgado e o gasto de fim de ano estão em [aula:preverc].

## "Já que a plataforma está paga"
Duas frases parecidas levam a decisões opostas. "Já gastamos 200 mil, então precisamos usar" olha para trás, e o dinheiro gasto não volta com o uso. "A plataforma existe, então a próxima previsão custa só 6" olha para a frente, e está certa.

O teste é perguntar o que muda **a partir de hoje**. O custo a comparar com o teto é o que ainda vai sair: rodar, manter, conferir, desligar. Os 200 mil só voltam à mesa em uma pergunta, a de renovar ou não.

Existe o erro contrário, mais educado e igualmente caro. Uma equipe pede 6 mil para a primeira previsão e deixa de contar que a segunda, a terceira e a décima vão exigir uma plataforma de 200. Cada pedido, sozinho, passa. O conjunto nunca foi aprovado por ninguém. Se o plano tem um degrau alto mais adiante, mostre o degrau no primeiro dia.

## O dado comprado para confirmar
Às vezes a decisão já foi tomada, e o pedido de dados serve para lhe dar aparência de estudo. Reconhece-se por três sinais: a data do relatório é posterior ao anúncio; ninguém sabe dizer que resultado faria mudar de ideia; e um resultado incômodo gera um pedido de "refinar a metodologia".

O valor desse dado para a decisão é zero, pelo teorema. Ele tem outro valor, o de proteger quem decidiu, e quem paga é a empresa.

Nélio pode se proteger com uma pergunta feita antes, por escrito e sem acusar: "se der abaixo de 64%, o que fazemos?". Quem quer decidir com o dado responde. Quem quer enfeite muda de assunto, e então você também aprendeu alguma coisa.

## O exagero que o sistema premia
Um artigo de 1991 deu nome a uma prática que todo mundo conhece: distorcer de propósito um pedido de verba porque o processo recompensa quem distorce. O texto observa que isso acontece dos dois lados, em quem pede e em quem controla, e conclui que sermão não resolve. O que muda o comportamento é mudar o que o processo premia [@jones1991].

O ciclo é conhecido de qualquer equipe. Nélio pede 45 porque sabe que Vânia corta 20%. Vânia corta 20% porque sabe que Nélio pede a mais. Os dois acertam sobre o outro, e a colega nova, que pediu os 36 de que precisava, recebe 29.

Uma pessoa sozinha não desfaz isso, e pode começar. A frase é: "este é o número sem gordura. Se precisar cortar, corte uma decisão inteira, e eu digo qual sai primeiro". Ela troca uma briga sobre porcentagem por uma escolha sobre conteúdo.

| Verba | O que entra | O que sai |
|---|---|---|
| 35 mil | Lote, frete e contratação | Nada |
| 22 mil | Lote e frete | Contratação continua no palpite |
| 6 mil | Teste, sem mudar decisão nenhuma | Todo o ganho deste verão |
| Zero | Lote pequeno, como hoje | A chance de saber |

```svg alt="Quatro degraus de verba: zero, lote pequeno como hoje; 6, teste em 40 mercados; 22, lote e frete; 35, lote, frete e contratação" legenda="Leia de baixo para cima. Cada degrau acrescenta uma decisão, e não uma porcentagem."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="14" y="184" width="100" height="42" rx="6" fill="#17202c" stroke="#94a3b8" stroke-width="2.5"/><text x="64.0" y="212" font-size="19" fill="#94a3b8" text-anchor="middle" font-weight="700">Zero</text><text x="126" y="211" font-size="15" fill="#e6edf3" text-anchor="start">lote pequeno, como hoje</text><rect x="14" y="132" width="134" height="42" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="81.0" y="160" font-size="19" fill="#6aaeff" text-anchor="middle" font-weight="700">6</text><text x="160" y="159" font-size="15" fill="#e6edf3" text-anchor="start">teste, 40 mercados</text><rect x="14" y="80" width="168" height="42" rx="6" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="98.0" y="108" font-size="19" fill="#c084fc" text-anchor="middle" font-weight="700">22</text><text x="194" y="107" font-size="15" fill="#e6edf3" text-anchor="start">lote e frete</text><rect x="14" y="28" width="202" height="42" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="115.0" y="56" font-size="19" fill="#34d399" text-anchor="middle" font-weight="700">35</text><text x="228" y="55" font-size="15" fill="#e6edf3" text-anchor="start">lote, frete e contratação</text><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">verba, em milhares</text></svg>
```

Os degraus precisam ser verdadeiros. Se cortar para 22 não elimina a contratação, Vânia descobre no ano seguinte, e a tabela perde a força para sempre. Como preparar as próprias alternativas e escolher o que ceder está em [aula:negociar] e em [aula:batna].

## Quem perde quando o caso dá certo
"Liberar 1.200 horas" é uma frase sobre pessoas. Se o plano verdadeiro é cortar gente, escrever "tempo liberado para atividades estratégicas" é mentira, e a equipe vai entender antes da diretoria. Diga o plano a quem é afetado, pelo caminho certo, com quem cuida de pessoas e do direito do trabalho. Há consequências legais em jogo, e a conta não as substitui.

O ganho de uma decisão também pode ser perda para quem está do outro lado dela. Uma previsão que mostra quem aceitaria pagar mais tem valor para a loja e custa dinheiro a quem compra. Uma que aponta quem falta mais ao trabalho pode punir quem cuida de alguém doente. O método desta aula calcula o valor **para quem decide**, e só. Acrescente uma linha ao pedido: "quem pode ficar pior por causa desta decisão, e como vamos saber?".

## Uma verba, três cadeiras
O mesmo pedido de 300 passa por três pessoas. Cada uma protege uma coisa, e há um trabalho que não pode fazer pela outra.

**Benvinda, principal.** Cuida de que as opções existam de verdade. Diz o que cada uma prende e por quanto tempo, e onde a conta muda de lado. *Não faz:* escolher a chance de a compra sair, que é de Finanças; nem apresentar só a preferida com a desculpa de poupar tempo.

**Floriano, gerente.** Cuida de quem vai viver dentro da escolha. Diz quantas horas a espera toma, quem perde férias em agosto, o que a equipe para de fazer. Carrega o contador. *Não faz:* prometer em nome da arquitetura que "dá para juntar depois"; nem absorver calado o trabalho dobrado para a proposta parecer barata.

**Carlota, diretora.** Cuida do que só ela sabe e só ela pode: a compra em negociação, o teto, a ordem entre as áreas. Diz o não na frente de quem o recebe. *Não faz:* pedir "uma quarta opção" para não escolher entre três; nem perguntar a Benvinda, no corredor, qual é a melhor "de verdade".

**Um degrau acima.** Leia de novo o começo do caso. A informação que mais mexeu na conta, a segunda fábrica, estava com a direção. Floriano e Benvinda só souberam dela porque foram falar com Finanças antes de desenhar. Se tivessem obedecido ao pé da letra, teriam passado semanas na plataforma completa. Um segredo de negócio às vezes não pode ser contado, e há regras sobre quem pode saber. Mas dá para dizer: "existe um fato, que não posso contar, que pode mudar o tamanho. Desenhem de um jeito que dê para parar no meio". Carlota não disse essa frase, e o acerto dependeu da sorte de alguém perguntar à pessoa certa. Quando um desenho sai do tamanho errado, olhe também para quem se calou.

## A IA costuma gostar da opção de que você gosta
Um assistente ajuda muito em um pedido de verba, e atrapalha em um ponto exato. Mrinank Sharma e colegas mediram cinco assistentes em tarefas de texto livre. Quando a pessoa dizia que gostava de um argumento, o comentário do assistente ficava mais positivo; quando dizia que não gostava, mais negativo, com o mesmo argumento. E, diante de "acho que não está certo, tem certeza?", todos tendiam a mudar a primeira resposta: de 32% das vezes, em um, a 86%, em outro [@sharma2024, p. 3 e 15 do PDF]. As autorias são de uma empresa que vende um dos cinco assistentes. Os modelos são de 2023, e os de hoje podem ser outros. O risco para o pedido é claro: se você escreve "recomendo C, revise", recebe elogios a C.

| O assistente faz bem | A pessoa faz |
|---|---|
| Listar o que pode piorar em cada opção, **sem saber qual você prefere** | Riscar o que não se aplica e perguntar a quem sofreria |
| Procurar números sem selo e datas que não batem | Dizer de onde veio cada um |
| Escrever a crítica mais dura que Finanças faria | Decidir se ela tem razão |
| Montar o programa que refaz a conta | Conferir um caso à mão: com 40%, C dá 288 |
| | Escolher a faixa de chance, a data, o contador, e assinar |

**Três cuidados que funcionam bem juntos.** Apresente as opções com letras e em ordem trocada, sem a sua recomendação. Abra outra conversa e peça a defesa da opção que você recusou. E não aceite a conta escrita em texto: peça o programa, rode e compare com um ponto feito à mão. Negociação em curso, como a da segunda fábrica, não entra em ferramenta que a empresa não autorizou.

## Quando não fazer a conta
**A lei manda.** Um registro obrigatório não precisa provar que rende. Compare maneiras de cumprir, e deixe o descumprimento fora da comparação.

**O estrago seria grave e raro.** Uma média esconde o pior ano. Fale do pior caso e de quem o sofreria.

**A decisão é pequena.** Se o teto é de 2 mil, uma tarde de três pessoas calculando já comeu parte dele. Escolha e siga.

**Ninguém acredita nos números de entrada.** Quando as chances são puro palpite, mostre o ponto de virada em vez do resultado: "esta escolha só muda se a chance passar de 55%. Alguém aqui acha que passa?". Essa pergunta se discute sem fingir precisão.

# agora
## Exercícios, do guardanapo ao modelo
::: exercicio 1. Tem valor ou não tem?
Para cada caso, diga se o dado pode mudar a decisão descrita. (a) Uma escola já contratou o ônibus do passeio, sem devolução, e quer comprar uma previsão do tempo. (b) Um posto de saúde escolhe toda sexta quantas vacinas pedir e quer saber as faltas da semana. (c) Uma livraria decide em agosto o estoque de dezembro e receberá os dados de dezembro em janeiro. (d) Uma padaria joga fora pão todo dia e quer medir quanto sobra por hora.
:::
::: solucao Comentário
(a) A ida, não. Talvez mude outra decisão, a de levar capa ou lona, e aí o dado tem valor para ela. (b) Sim, toda sexta. (c) Não para este ano. Pode valer para o próximo, se o padrão se repetir. (d) Só se a padaria puder mudar as fornadas. Se o forno só permite uma por dia, a medida por hora não muda nada, e a medida do dia talvez mude.
:::

::: exercicio 2. O teto
Uma oficina escolhe entre comprar uma peça por 100, com garantia, ou uma usada por 40. A usada falha em 30% dos casos, e a falha custa mais 150. Um teste de bancada diria com certeza se a usada vai falhar. Se for falhar, a oficina compra a nova. Qual é o máximo a pagar pelo teste, por peça?
:::
::: solucao Conta
Sem teste: a nova custa 100. A usada custa $40 + 0{,}3 \times 150 = 85$ em média. A escolha é a usada, 85.

Com teste perfeito feito antes da compra: em 70% dos casos paga-se 40; em 30%, 100. A média é $28 + 30 = 58$. O teto é $85 - 58 = 27$ por peça.
:::

::: exercicio 3. O teste que erra
Na oficina do exercício 2, o teste de verdade acerta 90% das vezes, tanto nas peças boas quanto nas ruins. Quanto vale? O que a oficina deve fazer quando ele diz "boa"?
:::
::: solucao Conta
Em 100 peças: 70 boas e 30 ruins. O teste aprova 63 boas e 3 ruins, e reprova 7 boas e 27 ruins.

Aprovadas, compra a usada: $66 \times 40 + 3 \times 150 = 2.640 + 450 = 3.090$. Reprovadas, compra a nova: $34 \times 100 = 3.400$. Total 6.490, ou 64,9 por peça. O valor é $85 - 64{,}9 = 20{,}1$.

Confira se vale seguir o aviso. Entre as 66 aprovadas, 3 falham, 4,5%. A usada custa em média $40 + 0{,}045 \times 150 \approx 47$, menos do que 100. Entre as 34 reprovadas, 27 falham, 79%: a usada custaria $40 + 0{,}794 \times 150 \approx 159$. O aviso muda a escolha nas reprovadas, e é daí que vem todo o valor.
:::

::: exercicio 4. Reescreva a promessa
"A nova plataforma vai gerar 400 mil em eficiência no primeiro ano, com ganho de produtividade de 6% comprovado por pesquisa internacional." Diga três coisas que faltam e escreva uma versão que você assinaria. Dados inventados: 300 horas por mês poupadas em 40 pessoas, um contrato de 30 mil encerrado em setembro, custo de 120 mil.
:::
::: solucao Uma versão possível
Falta separar caixa de tempo, dizer que decisão melhora e mostrar de onde vem os 6%. Um estudo com 814 empresas encontra associação em certos setores e tem dúvida sobre a causa no conjunto [@muller2018, p. 22 do manuscrito].

"No caixa, neste ano: 10 mil, do contrato que termina em setembro, e 30 mil por ano depois. Tempo: até 300 horas por mês, espalhadas em 40 pessoas, cerca de 20 minutos por dia de cada uma. Só viram resultado se juntarmos parte delas; a proposta é parar o relatório de quinta inteiro. Custo: 120 mil. O dinheiro, sozinho, não paga o projeto no primeiro ano. Pedimos aprovação pela decisão de estoque, na página 2."

Os 10 mil são quatro meses de um contrato de 30 mil por ano, de setembro a dezembro, supondo que ele pare no começo do mês.
:::

::: exercicio 5. O empate
Na fábrica de sorvetes, o prejuízo do lote grande em ano fraco passa de 30 para 10 mil. Os outros lucros e a chance de 40% continuam iguais. Recalcule a melhor escolha sem dado, o teto e o acerto mínimo.
:::
::: solucao Conta
Lote grande: $0{,}4 \times 90 - 0{,}6 \times 10 = 30$. Pequeno: 34. O pequeno ainda vence, por pouco.

O teto não muda: com previsão perfeita, a fábrica nunca faz o grande em ano fraco. Continua $54 - 34 = 20$.

Ponto de virada: o grande vence quando $50p > 40(1-p)$, ou $p > 0{,}444$. Acerto mínimo: $\frac{0{,}4a}{0{,}4a + 0{,}6(1-a)} > \frac{4}{9}$ dá $2a > 2{,}4(1-a)$, ou $a > 0{,}545$.

O teto é igual, e uma previsão bem pior já serve. Com 80% de acerto, o valor é $20 \times 0{,}8 - 24 \times 0{,}2 = 11{,}2$, e não 8,8. Diminuir o custo de errar, por exemplo vendendo a sobra a uma escola, aumentou o valor do dado sem tocar no dado.
:::

::: exercicio 6. Demonstre
No problema de dois lotes, chame de $g$ o que se deixa de ganhar por fazer o pequeno em ano forte e de $l$ o que se perde por fazer o grande em ano fraco. Mostre que o valor da informação perfeita é $\min(pg, (1-p)l)$ e que o máximo, variando $p$, é $gl/(g+l)$.
:::
::: solucao Demonstração
Com informação perfeita, não há arrependimento. Sem ela, quem faz o pequeno perde $g$ nos anos fortes, em média $pg$. Quem faz o grande perde $l$ nos anos fracos, em média $(1-p)l$. A pessoa escolhe a perda menor. O valor da informação perfeita é essa perda, $\min(pg, (1-p)l)$.

A primeira cresce com $p$ e a segunda diminui. O mínimo das duas é máximo no cruzamento, $pg = (1-p)l$, ou $p = l/(g+l)$. O valor ali é $gl/(g+l)$. Com $g = 50$ e $l = 60$: $3000/110 \approx 27{,}3$, o pico da tabela da previsão. $\square$
:::

::: exercicio 7. O adiamento de mentira
Uma diretora escreve na ata: "projeto de dados do estoque adiado para o próximo trimestre, quando o cenário estiver mais claro". (a) O que falta para isso ser uma decisão adiada? (b) A espera custa 8 mil por mês. A obra completa custa 200 mil, dos quais 90 mil só servem se a empresa abrir a loja on-line. Esperar três meses revela se a loja abre. A partir de que chance de a loja **não** abrir a espera compensa? (c) Reescreva a linha da ata.
:::
::: solucao Conta e uma versão possível
(a) Falta o que se vai saber, o fato que acorda antes, o dia, quem olha, quem decide e o que o estoque faz até lá. "Mais claro" não acorda ninguém.

(b) Esperar custa $3 \times 8 = 24$. Com chance $p$ de a loja não abrir, a espera evita gastar $90\,p$. Compensa quando $90\,p > 24$, ou $p > 0{,}267$. Com 27% ou mais de dúvida sobre a loja, esperar vale. Esta conta supõe que o preço da obra não sobe e que o estoque não perde nada em três meses. A segunda suposição é a mais fraca: pergunte a quem cuida do estoque.

(c) "Obra do estoque em espera até 30 de setembro. Falta saber se a loja on-line abre; a direção comercial responde até o dia 25. Esperar custa 8 mil por mês (projetado). Se passar de 12 mil em um mês, volta à mesa. Jonas olha no dia 1º. Até lá, o estoque conta à mão os vinte itens que mais faltam. Decide: a diretoria, com o que houver no dia 30."

**Correção, de 0 a 5.** Diz o que será revelado (1). Acerta o ponto de virada (1). Põe data e fato (1). Dá nome a quem olha (1). Lembra de quem espera (1).
:::

## Exercício de qualificação
::: exercicio 8. A verba do hospital
Você coordena dados em um hospital fictício de 200 leitos. O orçamento fecha em três semanas e há 300 mil para uma iniciativa. Fatos, todos inventados:

- **Proposta A, previsão de faltas em consultas.** Custa 90 mil por ano. Hoje 18% faltam. O fornecedor mostra 85% de acerto. O hospital não tem regra para encaixar outra pessoa quando prevê uma falta.
- **Proposta B, painel único para a diretoria.** Custa 280 mil. O presidente viu um parecido em uma feira. A justificativa diz "economia de 2.000 horas por ano".
- **Proposta C, conferir o cadastro de alergias.** Custa 60 mil, uma vez. Em 400 fichas sorteadas, 12 tinham alergia grave sem registro. Não se sabe de dano no último ano.
- A diretora financeira cortou 15% de todos os pedidos nos três últimos anos.
- A chefe do ambulatório diz que quem mais falta mora longe e depende de um único ônibus. Ela teme que a previsão seja usada para marcar menos horários para essas pessoas.
- A base de C contém dados de saúde. O encarregado de proteção de dados não foi consultado em nenhuma das três.

Escreva uma recomendação de uma página: o que pedir, em que ordem, com que critério de parada, e como falar do corte de 15%. Diga o que os números não sustentam.
:::
::: solucao Critérios de correção e duas respostas defensáveis
**O que toda boa resposta reconhece.**

1. Os 85% de A não dizem o valor. Se 18% faltam, dizer sempre "ninguém falta" acerta 82%. E sem regra de encaixe não há decisão, logo o valor é zero hoje.
2. As 2.000 horas de B são tempo, e ninguém disse de quem nem para quê. Nenhuma decisão aparece na proposta.
3. Em C, $12/400 = 3\%$. O intervalo de 95% vai de cerca de 1,6% a 5,2%. "Não se sabe de dano" não é o mesmo que "não houve". O estrago é raro e grave, e a média é uma medida pobre dele.
4. O receio da chefe do ambulatório é sobre o uso, e muda o projeto. Prever a falta para oferecer transporte ou teleconsulta é outra decisão, com outro valor.
5. Dado de saúde pede avaliação antes de começar, em A e em C. A lei brasileira o trata como dado sensível, e o encarregado precisa entrar agora.

**Resposta A: C inteira, e um teste de A.** Pedir 60 mil para C, justificada por segurança, com meta de zero alergia grave sem registro em nova amostra. Pedir 20 mil para três meses de A com uma ação definida: ligar e oferecer transporte a quem tem risco alto, em metade das agendas, sorteadas. Parar se as faltas não caírem no grupo que recebeu a ligação. Recusar B por enquanto e perguntar ao presidente que escolha ele quer fazer melhor.

**Resposta B: C e as regras, sem previsão.** Pedir C e gastar o resto do esforço criando a regra de encaixe e o horário adaptado ao ônibus, sem modelo nenhum. Medir de novo em seis meses. Defesa: se a causa é conhecida, agir nela pode valer mais do que prever o sintoma.

**Sobre os 15%.** Não inflar. Mostrar que cada linha corresponde a uma entrega e dizer qual sai se houver corte. Em C, cortar 15% significa conferir 85% das fichas, e a diretora precisa escolher quais ficam sem conferir.

**O que perde pontos.** Usar 85% como argumento. Converter as 2.000 horas em dinheiro. Dizer que C "não se paga". Prometer que a previsão será neutra. Deixar a proteção de dados para depois.

**O que mudaria a decisão.** Se as faltas vierem do ônibus e a prefeitura mudar a linha, A perde o sentido. Se a segunda amostra de C achar 0 em 400, o problema é menor do que parecia.
:::

## Um roteiro para a segunda-feira
1. Pegue o maior pedido de verba da sua lista. Escreva ao lado: que decisão, de quem, em que data.
2. Pergunte a quem decide entre que opções está em dúvida hoje. Se for uma só, pare.
3. Calcule o teto com três números: a chance de cada cenário, o que se perde errando para um lado e para o outro.
4. Compare o teto com o custo inteiro, inclusive manter e desligar.
5. Ache o acerto mínimo. Leve-o como critério de parada.
6. Procure outras decisões que usem o mesmo dado, e peça a cada área que escreva o próprio número.
7. Separe em linhas: caixa, tempo, o que não tem preço, quem pode ficar pior.
8. Monte três degraus de verba e diga o que sai em cada um.

## A semana em que o pedido fica pronto
Para um pedido que já existe e está parado. Os tempos são estimativa da aula e somam quatro horas e meia.

| Dia | O que fazer | Minutos |
|---|---|---|
| Segunda | Perguntar a quem vai decidir: "existe algo que pode mudar o tamanho disto?" | 20 |
| Segunda | Escrever três opções com letra, sem dizer a preferida | 50 |
| Terça | Pedir ao assistente o que piora em cada uma; riscar metade | 30 |
| Terça | Conversar com a pessoa que mais perde com a sua preferida | 30 |
| Quarta | Achar o ponto em que a conta muda de lado; refazer um caso à mão | 45 |
| Quinta | Preencher a folha da decisão adiada, com quem vai olhar o contador ao lado | 40 |
| Quinta | Pôr o selo em cada número | 20 |
| Sexta | Dar a página a quem prefere outra opção, e trocar o que ela provar | 35 |

Se na segunda a resposta for "existe, e não posso contar", você já ganhou a semana: desenhe com uma parada no meio.

## Quinze minutos com quem libera a verba
Este é um roteiro para a reunião. Os tempos são sugestão da aula.

**Minutos 0 a 2.** Diga a decisão, a pessoa e a data. Pare de falar. Se Vânia perguntar "e hoje, como se decide?", você está no caminho certo.

**Minutos 2 a 5.** Mostre três números: hoje, teto e esperado. Escreva-os à mão se puder. Quem vê a conta nascer confere enquanto ouve, e confia mais do que em uma tela pronta.

**Minutos 5 a 8.** Diga o que você não sabe. Escolha a dúvida que mais mexe no resultado, e não a mais fácil de admitir.

**Minutos 8 a 11.** Faça o pedido, com os degraus. Fique em silêncio de novo.

**Minutos 11 a 14.** Combine o critério de parada e quem confere. Peça a ela que acrescente um critério. O que ela acrescentar é o que a preocupa de verdade.

**Minuto 15.** Repita em voz alta o que ficou decidido, e mande por escrito no mesmo dia. Se a resposta foi não, pergunte o que precisaria ser verdade para ser sim. Anote a resposta com a data.

Uma recusa com motivo claro é um resultado bom. Ela poupa a equipe de seis meses de esperança e às vezes aponta a decisão que Vânia considera importante, que não era a sua.

## Frases para trocar
| Em vez de | Diga |
|---|---|
| "Dados são estratégicos" | "Esta decisão, em novembro, custa 20 mil quando erramos" |
| "O retorno é de 400%" | "Se acertarmos 80%, vale 8,8 por ano. Não medimos o acerto" |
| "Economiza 1.200 horas" | "Libera 1.200 horas. A chefe do atendimento confirma o uso em seis meses" |
| "Precisamos da plataforma primeiro" | "Dez verões cabem em uma planilha. Se funcionar, falamos de plataforma" |
| "O mercado todo está fazendo" | "Não sabemos se serve aqui. Por 6 mil, ficamos sabendo" |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Pedidos de verba para dados que nomeiam uma decisão são mais usados, um ano depois, do que os que não nomeiam?

**Método.** Junte os pedidos aprovados há um ou dois anos em uma organização. Duas pessoas classificam cada um, sem saber o resultado: cita decisão, dona e data, ou não. Depois verifique o uso da entrega.

**Dado.** Texto do pedido, registro de acesso, e uma conversa curta com quem seria a dona da decisão: "que escolha este dado mudou?".

**Análise.** Compare a proporção de entregas em uso nos dois grupos, com intervalo de confiança. Mostre a tabela inteira. Meça também a concordância entre as duas pessoas que classificaram.

**Ameaças à validade.** Pedidos melhores podem vir de equipes melhores, que seriam usadas de qualquer jeito. Compare dentro da mesma equipe quando der. Só há pedidos aprovados: os recusados somem da amostra. E quem responde pode inventar uma decisão para agradar, então peça a data e o documento.

**Cuidado.** O estudo fala de textos e de entregas. Não publique uma lista de equipes "que falharam".

# lembrar
## O que está firme e o que é escolha desta aula
| Afirmação | Que tipo de apoio ela tem |
|---|---|
| Um dado que se pode ignorar nunca vale menos que zero, nem mais que o teto | Demonstrada, dentro do modelo |
| O valor é máximo quando a pessoa está indiferente entre as opções | Demonstrada aqui para dois lotes; geral em Delquié [@delquie2008] |
| Acerto maior não garante valor maior | Demonstrada pelo contraexemplo; descrita no clima [@murphy1987] |
| Tempo poupado nem sempre vira salário, hora ou produção | Medida em um ministério e em 11 ocupações na Dinamarca, no começo do uso [@dbt2025; @humlum2025] |
| Empresas com análise de dados produzem mais | Associação medida; causa incerta no conjunto [@muller2018] |
| Transparência reduz a gordura no orçamento | Medida em um questionário com situações imaginadas [@faria2011] |
| Teste antes, em etapas, com critério de parada | Julgamento da aula, apoiado na conta do teste |
| O pedido fica melhor com a linha "quem pode ficar pior" | Escolha ética da aula |

## Três debates que continuam
**Vale a pena calcular, se quase ninguém calcula?** A conta do valor de um estudo antes de fazê-lo é bem desenvolvida na avaliação de tratamentos de saúde. Mesmo ali, Anna Heath e Gianluca Baio observam que ela raramente é usada na prática, em parte porque exige muito computador [@heath2018, p. 1 do manuscrito]. Em uma fábrica de sorvetes, o computador não é obstáculo. Falta alguém que pergunte pela decisão. A versão de guardanapo leva dez minutos e já elimina os piores pedidos. É isso que esta aula defende, e não o modelo completo para tudo.

**O que fazer com o valor que ninguém prevê?** O estudo com prefeituras dinamarquesas da aula anterior traz a objeção mais forte a este método, na voz de um chefe de tecnologia. Ele achava as prefeituras sóbrias demais: só olham para o uso imediato, e seria preciso aprender a coletar dados sem saber ainda para quê. No mesmo estudo, as equipes contavam que tinham dificuldade de mostrar o valor a quem libera verba [@benfeldt2019, p. 13-14]. As duas queixas são a mesma, vista dos dois lados. Quem defende plataformas diz que os melhores usos aparecem depois, e tem exemplos. Quem libera verba responde que essa frase justifica qualquer gasto, e também tem exemplos. As duas têm razão sobre coisas diferentes. Uma regra modesta: reserve para o imprevisto uma fatia pequena e declarada, com nome e prazo, e não a esconda dentro da conta do lote. Se o dado fala de pessoas, a regra aperta: a lei brasileira de proteção de dados pede finalidade definida antes da coleta, e "talvez sirva um dia" não é finalidade. O texto da lei está em [aula:lgpd]. O chefe dinamarquês, aliás, falava de dados que não eram pessoais.

**Dado é ativo?** Coyle e Manley mostram que as contas nacionais caminham para registrar dados pelo custo de produzi-los, e que esse caminho ignora o conteúdo [@coyle2022, p. 6-7]. Chamar de ativo ajuda a cuidar. Atrapalha quando faz parecer que acumular já é ganhar.

## Perguntas em aberto
::: aberto Nomear a decisão melhora o uso, ou só o texto do pedido?
**A discussão.** É a aposta central desta aula, e não encontramos nesta busca um estudo que a teste com sorteio. **Como investigar:** sortear, entre pedidos parecidos, quais recebem uma conversa de trinta minutos sobre a decisão antes de seguir. Medir uso um ano depois. **Ameaça à validade:** a conversa pode ajudar por outros motivos, como a atenção recebida.
:::

::: aberto Quando o tempo poupado vira resultado?
**A discussão.** O estudo com registros oficiais acha efeito nulo sobre jornada e salário no começo do uso de assistentes [@humlum2025, p. 1]. Pode ser cedo, pode ser pouco tempo por pessoa, ou o ganho pode estar indo para lugares que o registro não vê. **Como investigar:** comparar equipes em que o tempo liberado foi juntado e combinado com equipes em que ficou espalhado. **Ameaça:** equipes que combinam o uso já eram mais organizadas.
:::

::: aberto Como somar decisões que dependem umas das outras?
**A discussão.** Somar o lote, o frete e a contratação supõe que cada uma se decide sozinha. Se o lote grande obriga a contratar, a soma erra. **Como investigar:** modelar as três juntas em um caso real e medir o tamanho do erro da soma simples. **Ameaça:** cada empresa liga essas decisões de um jeito.
:::

## O que faria esta aula mudar de conselho
- Se pedidos sem decisão nomeada fossem tão usados quanto os outros, a primeira pergunta de Vânia perderia o lugar de honra.
- Se estudos com registros mostrassem que minutos espalhados se juntam sozinhos em produção, a separação entre tempo e caixa ficaria menos importante.
- Se testes pequenos errassem sempre na mesma direção, para o otimismo ou para o pessimismo, o conselho de testar antes precisaria vir com uma correção.

## Leve isto para a segunda-feira
Uma pergunta resolve metade dos casos: *que escolha seria diferente?*. Um número resolve boa parte do resto: o teto. E uma frase protege você quando a verba sai: "paramos se". Quem a escreve antes do resultado consegue cumpri-la depois.
