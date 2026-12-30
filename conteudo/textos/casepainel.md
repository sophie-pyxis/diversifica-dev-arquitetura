# ideia
## "Não confio nos painéis" são quatro queixas com a mesma frase
Na primeira passada, Quitéria achou a palavra com duas fórmulas e muita gente olhando. O caso parecia pedir isso desde o começo. Na sala, com o relógio andando, ele chega como uma frase só: "são 180 painéis e ninguém confia em nenhum". Quem corre para consertar a confiança ainda não sabe o que quebrou.

Diane Strong, Yang Lee e Richard Wang estudaram 42 projetos de qualidade de dados em três organizações: uma companhia aérea, um hospital e uma operadora de planos de saúde. Definiram dado bom como dado que **serve a quem usa** e separaram quatro famílias de defeito: no próprio dado, no acesso, no contexto da tarefa e na forma como ele é apresentado [@strong1997, p. 104]. A mesma reclamação, "esse número não presta", podia nascer em qualquer uma.

| O que a pessoa diz | O que pode estar errado | O que resolveria |
|---|---|---|
| "Os dois painéis dão números diferentes" | Duas regras, dois horários, duas fontes ou dois recortes | Achar qual dos quatro, e dizer |
| "Não sei o que esse número conta" | A conta está certa e ninguém a escreveu | Uma ficha ao lado do número |
| "Peço o dado e ele chega na semana seguinte" | Acesso, fila, permissão | Mexer na fila, e não na conta |
| "Esse painel é do pessoal de lá" | A pessoa não confia em quem fez | Conversa, autoria, revisão em conjunto |

As duas colunas da direita são desta aula. Repare no preço de confundir as linhas. Cinco métricas bem definidas não ajudam quem espera uma semana pelo dado. Uma ferramenta nova não ajuda quem desconfia da equipe que a configurou.

Uma pesquisa mais recente chega a uma lista parecida, desta vez olhando para painéis. Nicole Sultanum, Dennis Bromley e Michael Correll entrevistaram oito pessoas que fazem painéis e dez que os usam. As barreiras incluem definição ambígua, falta de conhecimento do assunto, mudanças no caminho do dado e a constatação de que a confiança se apoia em **relações entre pessoas** [@sultanum2024, p. 2-3]. Uma participante contou que confia em um painel quando sabe quem o certificou. São dezoito pessoas, e o trabalho foi feito dentro de uma empresa que vende ferramenta de painel. Vale como mapa de perguntas, e não como medida de quantas empresas são assim.

::: definicao Desconfiança com endereço
Uma queixa sobre dados tem **endereço** quando se sabe quatro coisas: que número, em que dois lugares, em que data, e que decisão ficou parada por causa disso. Sem endereço, ela descreve um humor. Com endereço, dá para investigar.
:::

A primeira pergunta de Quitéria ("quais eram os dois números?") fez exatamente isso. Ela não discordou de Anselmo. Pediu o endereço.

## A confiança cai em cadeia, e o último elo é o silêncio
O achado mais útil do estudo de Strong e colegas para este caso é uma sequência. Começa com valores que não batem entre duas fontes. No início, as pessoas sabem que há conflito e não sabem de quem é a culpa. Com o tempo, uma das fontes ganha má fama. Depois ela deixa de ser usada [@strong1997, p. 105].

```svg alt="Quatro caixas de cima para baixo: dois números não batem, procura-se o culpado, uma fonte ganha má fama, ninguém mais abre" legenda="Leia de cima para baixo. O conserto custa menos na primeira caixa; na última, já não há quem conte o problema."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><rect x="40" y="12" width="320" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="34" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Dois números não batem</text><text x="200" y="54" font-size="15" text-anchor="middle" fill="#e6edf3">há conflito, sem culpado</text><path d="M200 64V76" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 86l-6 -11h12z" fill="#94a3b8"/><rect x="50" y="86" width="300" height="52" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="108" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">Procura-se o culpado</text><text x="200" y="128" font-size="15" text-anchor="middle" fill="#e6edf3">cada lado tem um palpite</text><path d="M200 138V150" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 160l-6 -11h12z" fill="#94a3b8"/><rect x="60" y="160" width="280" height="52" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="200" y="182" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">Uma fonte ganha má fama</text><text x="200" y="202" font-size="15" text-anchor="middle" fill="#e6edf3">às vezes sem apuração</text><path d="M200 212V224" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 234l-6 -11h12z" fill="#94a3b8"/><rect x="70" y="234" width="260" height="52" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="256" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">Ninguém mais abre</text><text x="200" y="276" font-size="15" text-anchor="middle" fill="#e6edf3">e ninguém mais reclama</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M200 64V236"/></circle></svg>
```

Dois detalhes mudam a condução do caso.

**A fama pode se formar sem apuração.** As autoras e o autor observam que uma reputação ruim também cresce com pouca base em fatos. Na operadora de saúde, a equipe supunha que o erro vinha dos hospitais. Quando alguém analisou, havia problema nos dois lados [@strong1997, p. 106-107]. Em uma entrevista, isso vira uma frase: "antes de dizer qual painel está errado, eu verificaria se algum está".

**O último elo não reclama.** Quem parou de usar um painel não abre chamado. O registro de acesso cai, e a queda parece desinteresse. Por isso, "ninguém mais se queixa" pode ser a pior notícia do caso.

A sequência foi montada a partir de projetos que as três organizações já tinham reconhecido como problema. Ela descreve um caminho frequente ali, e não uma lei.

## Quatro causas para dois números que não batem
Quando a queixa é a primeira da tabela, e no caso da Jatobá é, ainda faltam quatro suspeitas. Elas se parecem na tela e pedem consertos diferentes.

| Causa | Como aparece | O conserto | O que não adianta |
|---|---|---|---|
| **Definição** | Duas fórmulas para o mesmo nome | Escolher, ou dar dois nomes | Carregar o dado mais vezes |
| **Horário** | Uma tela fechou às 9h, a outra às 18h | Mostrar a hora, combinar o fechamento | Discutir a fórmula |
| **Origem** | Dois sistemas registram o mesmo fato | Escolher a origem de cada campo e conciliar | Trocar a ferramenta |
| **Recorte** | Um conta todas as lojas, o outro só as próprias | Escrever quem entra e quem fica fora | Culpar quem digitou |

O caso do horário merece um exemplo real, porque nele **os dois números estavam certos**. No hospital estudado, dois sistemas informavam a ocupação diária de leitos. Um deles congelava o dia: depois do fechamento, nada mudava, como em um livro contábil. O outro aceitava correções posteriores. O primeiro era estável no tempo; o segundo, mais exato. Ficou com boa fama o que se corrigia, e o congelado passou a ser visto como suspeito [@strong1997, p. 106-107].

Pense na pergunta que resolveria aquela briga: "você precisa do número que foi comunicado naquele dia, ou do melhor número que temos hoje sobre aquele dia?". As duas necessidades existem. Um painel que não diz a qual delas responde vai ser acusado de errar nas duas.

A técnica de separar uma diferença em parcelas, até sobrar um resto que ninguém explica, está em [aula:conflitonumero]. Aqui, o trabalho é anterior: decidir **qual das quatro** investigar primeiro, com quinze minutos e sem acesso a sistema nenhum.

## Por que ninguém definiu isso antes?
A resposta mais comum é desleixo. Há outra, em que todo mundo age com juízo e o resultado é ruim. Ela cabe em um jogo pequeno, com números inventados.

As lojas e o financeiro ganham se usarem **a mesma** receita. Cada lado prefere a sua. Se os dois adotam a receita com frete, as lojas ganham 3 e o financeiro 1. Se adotam a sem frete, é o contrário. Se cada um fica com a sua, ninguém ganha nada.

| | Financeiro usa com frete | Financeiro usa sem frete |
|---|---|---|
| **Lojas usam com frete** | 3 e 1 | 0 e 0 |
| **Lojas usam sem frete** | 0 e 0 | 1 e 3 |

Sem ninguém para decidir, cada lado insiste na sua com alguma chance. O equilíbrio desse tipo de jogo tem uma conta curta. As lojas insistem com chance $p$ tal que o financeiro fique indiferente entre as duas escolhas: $1 \cdot p = 3(1-p)$, logo $p = 3/4$. Por simetria, o financeiro também insiste com chance 3/4. Eles só se encontram quando um insiste e o outro cede:

$$ \frac34 \cdot \frac14 + \frac14 \cdot \frac34 = \frac38 $$

Em 62,5% das vezes, há dois números. E cada lado recebe, em média, 0,75, **menos** do que receberia se cedesse sempre, que é 1. Brigar custa mais do que perder.

O jogo explica duas coisas do caso. A divergência não precisa de ninguém incompetente. E o que falta não é informação: é alguém que possa escolher, ou uma terceira saída em que os dois números existam com nomes diferentes. O modelo ignora que as áreas conversam, e é por isso que, na vida real, muitas chegam a um acordo sem a diretoria.

## O remédio veio antes da doença, e isso tem nome
"Compre uma boa e jogue o resto fora" é uma solução. Anselmo a apresentou no lugar do problema. Markus Baer, Kurt Dirks e Jackson Nickerson construíram uma teoria sobre por que grupos de pessoas com formações e interesses diferentes formulam mal um problema complexo. Os obstáculos que eles descrevem estreitam a formulação, e com ela a busca de saídas [@baer2012]. Lemos o resumo.

Em [aula:decodificar] há um método para transformar solução pronta em pergunta. O que este caso acrescenta é uma exigência: **a investigação precisa poder terminar na ferramenta.** Se você anuncia que vai investigar e já sabe que a resposta será "definição", Anselmo percebe, e com razão. Investigar quer dizer que existe um resultado que faria você dizer "o senhor estava certo".

Combine esse resultado em voz alta: "se eu encontrar a mesma fórmula nos dois lados e a diferença aparecer no caminho entre as três ferramentas, a compra sobe para o primeiro lugar da lista".

## O que a tese contrária tem a seu favor
Seria cômodo concluir que ferramenta nunca é o problema. Há evidência no outro sentido, e quem a conhece responde melhor.

**Quando não havia nada integrado, a ferramenta fez parte do remédio.** Thais Emmerick, em dissertação na Universidade Federal de Santa Catarina, descreve a Polícia Civil do Paraná antes de um painel único: dados espalhados em sistemas e planilhas que não conversavam, o que dificultava produzir relatórios confiáveis [@emmerick2026, p. 64]. O painel integrado foi feito com licenças que a instituição já tinha e sem consultoria externa [@emmerick2026, p. 65]. Gestores que responderam ao questionário associaram a novidade a dados consistentes e atualizados. Há dois limites sérios: a pesquisadora é também quem desenvolveu os painéis, e as respostas são de percepção, sem grupo de comparação. Mesmo assim, o caso lembra que "ferramenta" e "integração" costumam chegar juntas, e que a segunda pode valer muito.

**Uma empresa de tecnologia tratou definição e ferramenta como uma peça só.** Em uma apresentação pública, engenheiros do Airbnb contam que, por volta de 2015, equipes diferentes informavam números diferentes, e a confiança de quem decidia tinha caído. A resposta foi um sistema em que cada métrica é definida uma vez e usada em todo lugar [@minerva2022, slides 4 e 9]. É relato de quem construiu, sem medida independente. Repare no que ele combina: o sistema serve porque **obriga** a definição.

**Unificar também custa.** Dale Goodhue, Michael Wybo e Laurie Kirsch questionaram, já em 1992, a crença de que integrar dados sempre compensa. O modelo deles põe de um lado a coordenação entre as áreas e do outro a perda de autonomia e de flexibilidade local. Concluem que o benefício supera o custo só em certas situações, e provavelmente não para todos os dados [@goodhue1992]. Lemos o resumo. É um bom motivo para falar em **cinco** números, e não em 180.

Juntando os três: a ferramenta entra quando ela **sustenta** uma definição que alguém já teve a coragem de escolher.

## O que fica com as aulas vizinhas
- Dividir os 30 minutos e pontuar qualquer caso: [aula:cases30].
- Escrever a definição, suas exceções e a versão: [aula:glossario]. Escolher quem responde: [aula:donos].
- Conciliar duas medidas até o resto: [aula:conflitonumero].
- Aposentar painéis e montar o aviso: [aula:vaidade]. Desenhar a tela da diretoria: [aula:execpainel].
- Calcular quanto vale uma pergunta antes de fazê-la: [aula:abrircaso].
- O outro caso clássico, em que o pedido vem antes do dado: [aula:caseia].

# imagine
## A feira acerta na pergunta e esconde quem perde com a resposta
**Onde acerta.** Três pesos para o mesmo saco, e nenhuma balança quebrada. A pergunta "o que você está pesando?" resolve o mistério sem ofender ninguém. E ela mostra por que a balança moderna falharia: o defeito mora no combinado, e a balança obedece.

**Onde engana.** Na feira, todo mundo vê a caixa, a sacola e os tomates. Em um painel, a caixa é invisível. Quem lê 1.240 não tem como saber que há frete ali dentro. A diferença só aparece quando dois números se encontram na mesma mesa, o que pode levar anos.

**O que esconde.** A barraca que inclui a caixa vende mais caro. Quando a feira combinar "só tomate", ela vai perder dinheiro, e vai dizer que a nova regra é confusa. Não é má vontade: a regra antiga fazia parte da conta com que ela paga as contas. A parte "Veja acontecer" acompanha essa barraca, que na Jatobá se chama Gislene.

# preveja
## "Cento e oitenta é demais" soa como diagnóstico
O número assusta, e por isso toma conta da conversa. Ele quase não informa. Uma rede com 180 painéis pode ter 180 perguntas diferentes, feitas por 40 lojas.

O que se vê com mais frequência é outra coisa: painéis que não dizem o que são. Damir Ivanković, Erica Barbazza e colegas avaliaram 158 painéis públicos sobre a covid-19, de 53 países. Só 20 informavam **para que serviam e para quem**. E 63, cerca de 40%, traziam a explicação de como o indicador era calculado [@ivankovic2021]. Eram painéis abertos ao mundo, vigiados por jornalistas e cientistas, sobre um assunto de vida ou morte. É razoável supor que os de uma rede de livrarias não estejam melhor, e essa suposição é nossa.

Então a pergunta produtiva sobre os 180 não é "quantos podemos apagar?". É "quantos sabem dizer o que contam?".

## Uma hipótese cedo ajuda ou cega?
Quitéria disse logo a sua: "faltam definição e responsável". Muito treino de caso manda fazer assim. Há uma discussão científica real sobre isso, com um experimento curioso no meio.

Itai Yanai e Martin Lercher deram a estudantes um conjunto de dados inventado, com o índice de massa corporal e os passos de 1.786 pessoas em um dia. Um grupo recebeu hipóteses para testar. O outro recebeu a pergunta "o que você conclui?". Quem fizesse um gráfico dos pontos veria o desenho de um **gorila** acenando. Quem não tinha hipótese o encontrou com chance quase cinco vezes maior, em razão de chances: 4,8, com 33 pessoas [@yanai2020]. O título do texto diz que uma hipótese é um passivo.

Teppo Felin e colegas responderam na mesma revista. Para eles, observar sem nenhuma expectativa é impossível: escolher que gráfico fazer já é uma hipótese. E achar um gorila em dados de saúde não se parece com uma descoberta útil [@felin2021].

::: debate Como usar os dois lados em trinta minutos
**A favor de dizer a hipótese cedo.** Ela organiza as perguntas e deixa quem ouve acompanhar o raciocínio. Joshua Klayman e Young-Won Ha mostraram que procurar casos em que a hipótese deveria dar certo é, em condições realistas, uma boa estratégia, embora possa falhar de modo sistemático [@klayman1987].

**Contra.** Ela apaga o que não perguntou. O experimento do gorila é pequeno, com estudantes e dados de brinquedo, e aponta na direção que a experiência conhece.

**A saída desta aula.** Diga a hipótese **e a rival mais forte** na mesma frase: "aposto em definição; a rival é horário de carga, e uma pergunta separa as duas". Depois peça a amostra inteira, e não só as linhas de receita. Foi assim que o giro apareceu.
:::

## O erro mais comum é parar na primeira causa que serve
A medicina estudou o diagnóstico errado com mais cuidado que qualquer outra área. Mark Graber, Nancy Franklin e Ruthanna Gordon analisaram cem casos de erro em medicina interna. A causa isolada mais frequente foi o **fechamento prematuro**: deixar de considerar alternativas depois de chegar a um primeiro diagnóstico. Falta de conhecimento foi rara [@graber2005]. Lemos o resumo. São casos escolhidos porque deram errado, em medicina, e a passagem para painéis é nossa.

A Jatobá foi escrita para provocar esse tropeço. Achar duas fórmulas para receita é tão satisfatório que dá vontade de encerrar. Volte ao exercício da primeira passada: "trocas" tinha **uma fórmula só** e divergia do mesmo jeito, 310 contra 290. Havia uma segunda causa o tempo todo, à vista.

Um teste de dez segundos contra o fechamento prematuro: **"a minha causa explica o tamanho da diferença, ou só a existência dela?"**. A parte "Linha a linha" faz essa conta.

## Uma casa que acerta 95% briga quase todo trimestre
Quantos números errados são precisos para alguém dizer que não confia em nada? Menos do que parece. Suponha que cada métrica da diretoria apareça em dois painéis e que as duas versões concordem em 95% das reuniões. São cinco métricas. Se as falhas forem independentes, a chance de uma reunião inteira sem briga é

$$ 0{,}95^5 \approx 77\% $$

Quase uma reunião em cada quatro terá uma divergência na mesa. Em um ano de reuniões mensais, a chance de nenhuma briga é $0{,}95^{60}$, perto de 5%.

| Concordância de cada métrica | Reunião sem briga | Ano sem briga |
|---|---|---|
| 90% | 59% | 0,2% |
| 95% | 77% | 4,6% |
| 99% | 95% | 55% |

A diretoria que diz "não confio em nada" pode estar olhando para uma operação que acerta quase sempre. As duas percepções são honestas. A equipe conta números; a diretoria conta **reuniões**. A independência é uma simplificação: na vida real, uma carga atrasada derruba várias métricas no mesmo dia, o que junta as brigas em menos reuniões, e piores.

## Usar não quer dizer confiar
Na folha da Jatobá, 140 aberturas parecem 140 votos de confiança. Melanie Tory e colegas entrevistaram 20 pessoas sobre o trabalho com painéis; 13 eram usuárias e 7 faziam análise para outras. A saída mais comum quando o painel não bastava era tirar o dado dali e levar para uma planilha. Havia painéis montados de propósito só para isso [@tory2021, p. 10]. Uma participante do estudo de Sultanum resume o outro lado: confia porque não tem escolha [@sultanum2024, p. 2].

Portanto, pergunte pelo que vem **depois** da abertura: "quando você abre este painel, o que faz em seguida?". Se a resposta for "exporto e refaço", a abertura é um sintoma.

## "Peça desculpas e siga" depende do que quebrou
Alguém vai ter de falar com a diretoria sobre os dois números. Peter Kim e colegas fizeram dois experimentos sobre reparo de confiança. Quando a falha era de **competência**, desculpar-se funcionou melhor. Quando era de **integridade**, negar a culpa funcionou melhor [@kim2004]. Lemos o resumo.

Não leia isso como licença para negar. Leia como aviso: a primeira frase sobre o erro decide em qual das duas gavetas ele cai. "Tínhamos duas contas com o mesmo nome e não avisamos" é uma falha de competência, e tem conserto. "Os painéis estão certos, vocês é que leram errado" convida a sala a mudar o caso de gaveta.

# rodar
## Quatro perguntas, e a favorita da diretoria não informa nada
Quitéria tem quatro suspeitas e alguns minutos. Que pergunta fazer primeiro? Dá para calcular. Os números abaixo são inventados e representam o palpite dela antes de ouvir qualquer coisa: definição 40%, horário 25%, origem 20%, recorte 15%.

Para cada pergunta, ela estima a chance de ouvir "sim" se a causa for cada uma das quatro. "A diferença some quando comparo um mês já fechado?" seria sim quase sempre no caso do horário, e quase nunca nos outros. O programa mede quanta dúvida sobra depois da resposta. A unidade é o **bit**: 2 bits é a dúvida entre quatro causas igualmente prováveis; zero é certeza.

```python rodar
from itertools import combinations
from math import log2

CHUTE = {"definição": 0.40, "horário": 0.25, "origem": 0.20, "recorte": 0.15}
# chance de ouvir "sim", se a causa for esta (nessa ordem)
CHECAGENS = {
    "ferramentas diferentes?": (0.75, 0.75, 0.75, 0.75),
    "some no mês fechado?": (0.05, 0.90, 0.10, 0.05),
    "fórmulas diferentes?": (0.95, 0.10, 0.10, 0.20),
    "um pedido só bate?": (0.10, 0.80, 0.20, 0.90),
}


def duvida(pesos):
    total = sum(pesos)
    return -sum(p / total * log2(p / total) for p in pesos if p)


def sobra(nomes):
    # dúvida média depois das respostas, em bits
    grupos = [list(CHUTE.values())]
    for nome in nomes:
        novos = []
        for g in grupos:
            sim = [p * s for p, s in zip(g, CHECAGENS[nome])]
            novos += [sim, [p - s for p, s in zip(g, sim)]]
        grupos = novos
    return sum(sum(g) * duvida(g) for g in grupos)


print(f"antes de perguntar: {sobra([]):.2f} bits")
for nome in CHECAGENS:
    print(f"{nome:25} {sobra([nome]):.2f}")
par = min(combinations(CHECAGENS, 2), key=sobra)
print("melhor par:", " + ".join(par), f"{sobra(par):.2f}")

pesos = [
    p * s * t
    for p, s, t in zip(
        CHUTE.values(),
        CHECAGENS["fórmulas diferentes?"],
        [1 - x for x in CHECAGENS["some no mês fechado?"]],
    )
]
for causa, p in zip(CHUTE, pesos):
    print(f"  {causa:10} {p / sum(pesos):.0%}")
```

Leia a primeira pergunta. "Os dois painéis estão em ferramentas diferentes?" é a pergunta de Anselmo. Ela deixa **exatamente** a mesma dúvida de antes. A resposta seria sim em três de cada quatro casos, qualquer que fosse a causa. É uma pergunta sobre o cenário, e não sobre o problema.

"As fórmulas escritas são diferentes?" é a que mais corta sozinha. Junto com "some no mês fechado?", a dúvida cai quase pela metade. Se as fórmulas diferem e a diferença não some no mês fechado, a definição passa de 40% para 88%.

::: teorema Uma pergunta com a mesma chance de sim em todas as causas não ensina nada
Se $P(\text{sim} \mid C_i) = s$ para toda causa $C_i$, então a chance de cada causa depois da resposta é igual à de antes.
:::

::: demonstracao
Pela regra de Bayes, $P(C_i \mid \text{sim}) = \dfrac{P(C_i)\, s}{\sum_j P(C_j)\, s}$. O $s$ sai da soma e se cancela, e a soma das chances vale 1. Sobra $P(C_i)$. Para a resposta "não", troque $s$ por $1 - s$: vale o mesmo, desde que $s$ não seja 0 nem 1.
:::

Em voz alta, ninguém fala em bits. A versão falada é: "essa informação eu guardo, mas ela seria igual em qualquer das minhas hipóteses. Posso perguntar uma que separa?".

::: limite De onde vieram os números
Os palpites são de Quitéria, e outra pessoa daria outros. O que resiste à troca é a **estrutura**: pergunta que responde igual em todos os casos vale zero para qualquer palpite. Mude a tabela no programa e veja quando a ordem das outras três se inverte.
:::

## Duas amostras, porque são dois medos
Cento e oitenta painéis, uma equipe pequena. Quitéria pede uma amostra, e a pergunta seguinte de quem conduz costuma ser: "de quantos?". A resposta depende do que ela teme perder.

O uso de painéis costuma ser muito desigual. O programa supõe uma desigualdade forte e conhecida: o segundo painel tem metade das aberturas do primeiro, o terceiro um terço, e assim por diante. Depois faz outra conta, para o medo oposto: um painel raro e perigoso, escondido entre os que quase ninguém abre.

```python rodar
from math import comb

PAINEIS = 180


def fatia(topo):
    # uso muito desigual: o n-ésimo painel tem 1/n do primeiro
    peso = [1 / n for n in range(1, PAINEIS + 1)]
    return sum(peso[:topo]) / sum(peso)


def acha(sorteados, raros, total):
    # chance de o sorteio trazer pelo menos um dos raros
    return 1 - comb(total - raros, sorteados) / comb(total, sorteados)


for topo in (5, 10, 20, 40):
    print(f"{topo:3} mais abertos: {fatia(topo):.0%} das aberturas")
print()
for raros in (2, 5, 10):
    print(
        f"{raros:2} raros entre os outros 160:",
        f"sorteio de 20 acha um em {acha(20, raros, 160):.0%}",
    )
```

Os 20 mais abertos cobrem 62% das aberturas. Dobrar para 40 acrescenta só 12 pontos. Para a briga que a diretoria viu, 20 chegam.

Para o raro, os 20 mais abertos não servem de nada, porque ele não está lá. Um sorteio de 20 entre os outros 160 acha pelo menos um em 24% das vezes, quando há dois. É pouco. **Raro e grave não se procura por sorteio.** Procura-se perguntando: "algum destes números vai para um órgão de fora, para um banco ou para o salário de alguém?". Três telefonemas valem mais que cem painéis abertos.

A resposta falada junta as duas: "olho os vinte mais abertos para achar a briga, sorteio vinte dos outros para calibrar o que não estou vendo, e pergunto a três áreas sobre obrigação externa". A desigualdade do programa é suposta. Troque pela contagem real, se a empresa tiver uma, e lembre que contador de acesso também erra: [aula:vaidade] mostra por onde.

## O dia seguinte: o frete paga o prêmio de alguém
Na primeira passada, o caso terminou com cinco números a definir. Parece o fim da parte difícil. Era o fim da parte técnica.

Na manhã seguinte, Gislene liga para Quitéria. "Se a receita ficar sem o frete, nove das minhas 40 lojas não batem a meta deste ano. A meta foi escrita com o frete dentro. Tem gerente contando com esse dinheiro para a matrícula do filho." Ela não mencionou isso na reunião. Achou que pareceria interesse próprio. E é: interesse próprio, legítimo e de outras pessoas.

```svg alt="Três pessoas na sala, com o que cada uma não contou; fora da sala, Dirce, Olavo e nove gerentes de loja" legenda="Compare os dois quadros. Tudo o que muda a decisão está escrito embaixo dos nomes, e só apareceu fora da reunião."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><rect x="20" y="16" width="360" height="96" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="38" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Na sala</text><text x="80" y="70" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Anselmo</text><text x="80" y="94" font-size="15" text-anchor="middle" fill="#a9b7c6">assinou carta</text><text x="200" y="70" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Gislene</text><text x="200" y="94" font-size="15" text-anchor="middle" fill="#a9b7c6">prêmio</text><text x="320" y="70" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Quitéria</text><text x="320" y="94" font-size="15" text-anchor="middle" fill="#a9b7c6">responde</text><rect x="20" y="128" width="360" height="150" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="7 5"/><text x="200" y="150" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">Fora da sala</text><text x="130" y="182" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">Dirce</text><text x="144" y="182" font-size="15" text-anchor="start" fill="#a9b7c6">manda o número ao banco</text><text x="130" y="218" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">Olavo</text><text x="144" y="218" font-size="15" text-anchor="start" fill="#a9b7c6">fez 61 painéis à noite</text><text x="130" y="254" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">9 gerentes</text><text x="144" y="254" font-size="15" text-anchor="start" fill="#a9b7c6">contam com o prêmio</text></svg>
```

Há mais gente nesta história do que havia na sala.

- **Gislene** defende os gerentes. O que ela diz é "a nova regra é confusa". O que ela teme é quebrar uma promessa que não foi ela quem mudou.
- **Dirce**, do financeiro, manda a receita **sem** frete ao banco todo mês, por contrato. Se o nome mudar de sentido, ela terá de explicar isso a quem emprestou dinheiro.
- **Olavo**, das lojas do sul, construiu sozinho 61 dos 180 painéis, à noite, porque a fila da equipe central levava dois meses. Ninguém lhe contou que os painéis dele estão "na lista".
- **Anselmo** já assinou uma carta de intenção com um fornecedor. Ninguém perguntou, e ele contou só no corredor. Sem compra, ele precisa explicar por que assinou.

Ninguém aqui está escondendo um crime. Cada pessoa sabe uma parte que as outras não perguntaram.

**Três saídas, e o preço de cada uma.**

| Saída | O que ganha | O que custa |
|---|---|---|
| Uma receita só, sem frete, já | Clareza no dia seguinte, e a diretoria satisfeita | Nove lojas perdem um prêmio por causa de uma palavra |
| Uma receita só, a partir do ano que vem | Ninguém perde este ano | Mais oito meses de reunião com dois números, sem explicação |
| Dois nomes: *receita de vendas* e *receita com frete*, cada um com dona; a palavra "receita" sozinha sai das telas | O prêmio cumpre o que foi escrito, o banco recebe o de sempre, e a briga acaba | Anselmo queria um número só, e vai ver dois |

Quitéria propõe a terceira. Dirce responde pela receita de vendas. Gislene responde pela receita com frete. Até dezembro, o prêmio segue a conta em que foi prometido. A meta do ano que vem será escrita com o nome completo do número.

**O preço apareceu na hora.** Anselmo perguntou se aquilo não era "ceder às lojas". Quitéria respondeu: "é manter a palavra da empresa. Quem escreveu a meta com frete foi a diretoria". A sala ficou quieta, e a frase custou a ela um pouco de simpatia. Ela sabia que custaria.

Com Olavo, ela foi sozinha. Levou uma pergunta: "dos seus 61, quais você salvaria?". Ele escolheu 14, e três estavam entre os melhores da rede. Chegar com a lista de cortes teria poupado uma hora e perdido esses três.

### Por que consertar a técnica não acaba com a resistência
Lynne Markus estudou um sistema financeiro novo em uma grande empresa química. Antes, contadores das divisões guardavam os próprios registros e mandavam resumos à sede. Com o sistema, tudo passou a cair em um banco único, e a sede podia olhar por dentro o resultado de cada divisão quando quisesse [@markus1980, p. 12-14]. Uma divisão continuou com os livros antigos em paralelo, com o dobro do trabalho, por **dois anos**. Sempre que havia diferença, dizia que o livro dela estava certo e que o sistema errava. Parou quando alguém levou os livros embora [@markus1980, p. 15].

As queixas eram técnicas: lentidão, quedas, códigos difíceis. Eram verdadeiras. A empresa consertou quase tudo. Um ano depois, a resistência continuava [@markus1980, p. 30]. A explicação da autora é a perda de poder: quem antes decidia o que mostrar passou a ser visto. E ela tira daí uma previsão útil para o caso, a de que a resistência é mais forte quando quem ganha é **um par**, e mais fraca quando é alguém acima na hierarquia [@markus1980, p. 10].

São dois casos em uma pesquisa de 1980, e a própria autora diz que casos assim sugerem, e não provam [@markus1980, p. 25]. Para quem entrevista, leve uma frase: "eu perguntaria quem passa a ser visto com a nova definição, e conversaria com essa pessoa antes da reunião".

::: exercicio Escreva o que Quitéria diz a Gislene
Gislene acabou de contar sobre as nove lojas. Responda em até cinco frases, ao telefone, antes de ter falado com Anselmo.
:::
::: solucao
Uma versão: "Obrigada por contar; isso muda o desenho. Não vou prometer o resultado, porque a decisão não é só minha. O que eu levo hoje é que a meta foi escrita com o frete, e que mudar a palavra no meio do ano muda o combinado. Posso dizer que veio de você, ou prefere que eu diga 'das lojas'? Me manda a meta como foi escrita, com a data?"

**Correção, de 0 a 5.** Agradece sem prometer (1). Separa o que ela decide do que não decide (1). Leva o argumento da promessa, e não o do "coitado do gerente" (1). Pergunta como citar a fonte (1). Pede o documento (1). Perde ponto quem responde "definição é definição": está certo na técnica e fechou a única porta por onde essa informação chegou.
:::

## Uma saída para quem assinou cedo demais
Falta Anselmo. Ele assinou a carta de intenção, e a conclusão de Quitéria deixa a assinatura dele no ar. Se ela apresentar "a ferramenta não era o problema" diante dos pares, estará certa, e ele terá de escolher entre a verdade e a própria palavra. Muita gente, nessa hora, defende a palavra.

O interesse dele é legítimo. Três ferramentas custam três licenças, três treinamentos e três senhas. Ele viu um desperdício e agiu. Errou na ordem.

| O que Quitéria pode fazer | O que ganha | O que custa |
|---|---|---|
| Apresentar o resultado a todos ao mesmo tempo | Transparência, e nenhuma suspeita de acerto prévio | Anselmo descobre na frente dos outros |
| Procurá-lo antes, a sós, com a folha | Ele pode mudar de posição sem plateia | Alguém pode dizer que ela "combinou" com ele |
| Calar sobre a carta e deixar o contrato morrer | Evita a conversa | O fornecedor cobra em março, e a surpresa é dela |

Ela escolhe a segunda, com um limite dito em voz alta: "vim antes para o senhor não ser pego de surpresa, e não para mudar o resultado. A folha que vai à reunião é esta". Leva também uma função honesta para a carta: as cinco definições viram o **teste de aceitação** do fornecedor. Se a ferramenta mostrar a mesma receita de vendas em dois painéis, com a fórmula escrita uma vez, a compra tem um motivo. Se não mostrar, Anselmo tem uma razão técnica para não assinar o resto.

O preço é uma manhã a mais e uma fofoca possível. A regra que separa cortesia de conchavo é curta: **antecipe a notícia, nunca a negocie**. Se ele pedisse para tirar da folha a linha do frete, a resposta seria não, e a conversa a sós teria servido para ouvir isso cedo. Conversar com o fornecedor é assunto de [aula:negociar].

## A mesma cena, uma cadeira acima
Se a vaga é de **principal**, espera-se que você ache as duas palavras, veja o prêmio e proponha os dois nomes. Se a vaga é de **diretoria**, o caso muda de pergunta, mesmo com o enunciado igual.

| O enunciado diz | A principal ouve | A diretora ouve |
|---|---|---|
| "Viu duas receitas na mesma reunião" | Que contas são essas? | Que decisão já tomamos com a errada? A quem mandamos o número? |
| "180 painéis em três ferramentas" | Onde está a briga? | Por que 61 deles foram feitos à noite? O que a fila central diz sobre o que eu financiei? |
| "Não confia em nada" | Qual é o endereço da queixa? | O que a diretoria fez da última vez que alguém trouxe um número ruim? |
| "Compre uma boa" | Que receita ela mostraria? | Quem assinou uma carta sem me contar, e que regra permitiu isso? |

**Um degrau acima.** A fila de dois meses criou os painéis de Olavo. A meta escrita com uma palavra vaga criou a briga do frete. As duas coisas foram decididas em cima, por gente ocupada, em dias normais. Uma diretora que sai desta reunião mandando "padronizar os painéis" conserta o que as lojas fizeram. A que pergunta "que meta minha depende de uma palavra que não definimos?" conserta o que ela mesma fez.

# linhas
## A diferença tem um tamanho, e a causa precisa explicá-lo inteiro
As linhas 1 e 2 da folha dizem que um painel soma o frete e o outro não. Os números da reunião foram 1.240 e 1.180. A diferença é 60. Se a causa for só o frete, o frete daquele período **tem de ser 60**.

É a pergunta que quase ninguém faz em voz alta, e ela muda o caso. Suponha que alguém ligue para o financeiro e ouça: o frete foi 52.

| Parcela | Valor |
|---|---|
| Receita no painel de vendas | 1.240 |
| Frete do período | − 52 |
| O que a causa conhecida explica até aqui | 1.188 |
| Receita no resumo da diretoria | 1.180 |
| **Sem explicação** | **8** |

Sobraram 8. Pode ser um horário: os pedidos cancelados à tarde saem de um painel e ainda não saíram do outro. O frete explica 87% da diferença, e encerrar ali deixaria uma segunda causa viva. Ela voltaria em três meses, com a diretoria convencida de que "definir não resolveu".

Guarde a frase para a entrevista: **"a minha hipótese prevê um número; se o número não vier, há outra causa"**. Os valores 52 e 8 são desta aula, inventados como o resto do caso.

## O frete é de quem? A contabilidade já tinha a pergunta
Gislene diz que o frete entrou no caixa. Dirce diz que o frete é da transportadora. Parece questão de gosto, e a norma brasileira de receita, equivalente à internacional IFRS 15, oferece uma pergunta melhor que as duas frases.

Quando outra empresa participa da entrega, a norma manda decidir se quem vende é **principal** ou **agente** em cada bem ou serviço prometido. É principal quem controla o serviço antes de ele chegar ao cliente. É agente quem só providencia que outro o forneça, e então a receita dele é a taxa ou comissão [@cpc47, itens B34 a B36]. Entre os sinais de que se é principal está a responsabilidade primária pelo cumprimento do que foi prometido [@cpc47, item B37]. A mesma empresa pode ser principal no livro e agente no frete.

Traduzindo para a Jatobá: **se a caixa se perde, quem o cliente procura, e quem paga?** Se é a livraria, o argumento de Gislene ganha força. Se é a transportadora, o de Dirce. O caso que você ouviu não traz essa informação, e perguntá-la mostra que você sabe onde mora a resposta.

Dois cuidados. A decisão contábil é da contabilidade e da auditoria, e não de quem desenha painéis. E ela não encerra a conversa: mesmo que o frete seja receita no balanço, a gerente da loja pode precisar da venda sem frete para decidir a vitrine. A norma resolve **um** dos usos da palavra.

## Mudança de regra, estimativa nova ou erro? Cada uma tem um passado diferente
Alguém vai perguntar o que acontece com os números de janeiro a junho. De novo, a contabilidade pensou nisso antes. A norma sobre o assunto separa três coisas que, em um painel, costumam receber o mesmo nome de "ajuste" [@cpc23, itens 5, 14, 15 e 32 a 34].

| O que houve | Na norma contábil | No painel da Jatobá |
|---|---|---|
| **Mudança de regra** | Só se for exigida ou se der informação mais relevante; em princípio, aplica-se como se sempre tivesse valido | "Receita de vendas" sem frete: refaça a série e mostre as duas até dezembro |
| **Estimativa revista** | Vem de informação nova; não é erro | A previsão de trocas de junho subiu: daqui para a frente, sem mexer no que foi dito |
| **Erro** | Informação que já existia e não foi usada direito | Os 8 dos pedidos cancelados: corrija o passado e avise quem recebeu |

A norma trata de demonstrações contábeis. Aplicá-la a painéis é analogia desta aula, e uma analogia útil, porque cada linha pede uma **frase** diferente à diretoria. "Mudamos a regra" é uma escolha. "Aprendemos mais" é um progresso. "Erramos" é um pedido de desculpas. Chamar as três de ajuste gasta a confiança das duas primeiras para esconder a terceira.

Em uma entrevista, isso cabe em uma pergunta curta: "quando o número mudar, nós vamos dizer que a regra mudou, que soubemos mais ou que erramos?". Pouca gente a faz. Ela interessa especialmente a quem contrata para diretoria, porque é a diretora quem vai pronunciar a frase.

## Linhas 3 a 5: contar fórmulas não mede a confusão
O giro tem três fórmulas. Duas têm as mesmas peças, com a divisão virada. Se um painel dá 4 e o outro dá o inverso, 0,25, qualquer pessoa estranha: ninguém confunde 4 com 0,25. Uma divergência **grande** se denuncia sozinha.

Olhe agora para o exercício da primeira passada. Lá o giro aparece como 4,1 em um painel e 3,2 no outro. Esses dois não são inversos um do outro: o inverso de 4,1 é 0,24. Então as versões que brigam ali são as que dividem vendas **por coisas diferentes**, o estoque e as compras. São parecidas o bastante para passar por iguais e diferentes o bastante para mudar uma compra.

A divergência perigosa é a **média**: 5%, 10%, 20%. Pequena demais para parecer defeito, grande demais para ser ignorada. Na folha, ela merece uma coluna própria.

## Linha 6: uma fórmula só não absolve ninguém
"Trocas" tem uma fórmula e 70 aberturas. Na primeira leitura, está fora da briga. A folha de Quitéria não diz a que horas cada painel recebe os dados, nem de que sistema, nem que lojas entram. Faltam exatamente as colunas das outras três causas.

Eis a folha que ela deveria ter pedido. As colunas novas estão preenchidas para três linhas, com valores fictícios.

| Coluna | Vendas do dia | Resumo da diretoria | Trocas |
|---|---|---|---|
| Nome na tela | Receita | Receita | Trocas |
| Fórmula, em palavras | Vendas mais frete | Vendas sem frete | Pedidos trocados |
| Dados até que hora | 12h de hoje | 23h de ontem | 12h de hoje |
| De que sistema | Loja virtual e caixas | Financeiro | Loja virtual |
| Quem entra | As 40 lojas e o site | As 40 lojas e o site | **Só o site** |
| Vai para fora ou para o salário? | Prêmio dos gerentes | Banco, todo mês | Não |
| O que se faz depois de abrir | Repor estoque | Reunião mensal | Exportar e refazer |
| Quem responde | Ninguém | Dirce | Ninguém |

Oito perguntas, cinco minutos por painel. Vinte painéis dão menos de duas horas de conversa. As duas linhas do meio, "para fora ou para o salário" e "o que se faz depois", quase nunca estão em inventário nenhum. São elas que acham Dirce, os gerentes e a planilha.

## O que se diz em noventa segundos, para uma vaga de principal
O tempo ao lado é aproximado. A ordem importa mais.

1. *(endereço, 10 s)* "Antes de falar dos 180, quero a reunião em que os números não bateram: quais eram, de que painéis, e o que ficou sem decidir."
2. *(hipótese e rival, 15 s)* "Aposto que a mesma palavra tem duas contas. A rival é horário de carga. Se a diferença sumir em um mês fechado, eu estou errada."
3. *(prova barata, 20 s)* "Peço a folha dos vinte mais abertos: fórmula, hora, sistema, quem entra. Sorteio mais vinte. E pergunto a três áreas se algum número vai para fora ou para o salário de alguém."
4. *(proposta, 20 s)* "Se for definição, escolho com a diretoria cinco números, cada um com nome completo e uma pessoa que responde. O resto fica sem selo, e eu digo isso antes que descubram."
5. *(gente, 15 s)* "Antes da reunião, converso com quem perde. Mudar 'receita' pode mudar um prêmio."
6. *(parada, 10 s)* "Em 90 dias conto as divergências. Se não caíram à metade, a minha hipótese estava errada, e a ferramenta volta para a mesa."

## Doze minutos de conversa, com o que cada fala faz
O trecho é fictício. Quem conduz faz o papel de Anselmo.

- **Anselmo:** "Ninguém confia nos painéis. O que você faz?"
- **Você:** "Posso ouvir o último caso? Quais eram os números?" *(Pede endereço. Não corrigiu o "ninguém".)*
- **Anselmo:** "Receita. 1.240 e 1.180. Mas isso é um exemplo, o problema é geral."
- **Você:** "Pode ser geral. Eu uso este para achar o tipo do problema, e depois testo se vale para os outros. Que decisão ficou parada?" *(Aceita a tese dele e mostra como a verificaria.)*
- **Anselmo:** "O orçamento de marketing. Olha, eu já trabalhei com uma ferramenta excelente."
- **Você:** "Anoto o nome. Ela entra se a causa estiver no caminho entre as três de hoje. O senhor sabe se os dois painéis usam a mesma conta?" *(Diz em que condição ele ganha.)*
- **Anselmo:** "Não faço ideia. Isso é com vocês."
- **Você:** "Então é a primeira coisa que eu descubro, hoje. Meu palpite é que são duas contas. Se forem iguais, olho a hora em que cada um fecha." *(Hipótese e rival, com prazo.)*
- **Anselmo:** "E se for só isso, por que ninguém resolveu?"
- **Você:** "Porque alguém perde quando uma das contas some. Quem recebe meta sobre receita?" *(A pergunta que abre a parte política.)*
- **Anselmo**, depois de uma pausa: "Os gerentes de loja."
- **Você:** "Quero falar com quem os representa antes de propor qualquer nome. Isso cabe amanhã?"

Conte as perguntas: seis, em doze minutos. Cinco pedem um **fato**. Nenhuma pede para ele concordar. A pausa de Anselmo vale mais que qualquer resposta: ele acabou de ver o prêmio.

Um erro frequente nesse ponto é explicar a Anselmo por que ele está errado sobre a ferramenta. Você ganharia a discussão e perderia a única pessoa com autoridade para escolher a receita.

## A mesma resposta, para uma vaga de diretoria
1. *(dano, 20 s)* "Primeiro, que decisões tomamos nos últimos doze meses com esse número, e para quem de fora ele foi. Se mandamos algo errado, corrigimos nós, antes que perguntem."
2. *(decisão, 20 s)* "A escolha entre as duas receitas é minha com as áreas, e não da equipe de dados. Trago as duas pessoas que respondem por elas, com o efeito no prêmio e no contrato do banco já calculado."
3. *(dinheiro, 20 s)* "Suspendo a compra por 90 dias e falo eu com o fornecedor. Peço o que a pressa custaria e o que a espera custa. Depois decido com número."
4. *(causa minha, 20 s)* "Olho a fila da equipe central. Se uma loja espera dois meses, vai fazer painel à noite, e mais regra só esconde isso."
5. *(prestação de contas, 10 s)* "Na próxima reunião abro com a lista do que ainda não bate. Quem apresenta sou eu."

```svg alt="Quatro linhas comparam a principal e a diretora: causa e consequência; quem perde e quem recebeu o número; cinco nomes e meta, compra, correção; definição e a regra que ela criou" legenda="Leia linha a linha. O enunciado é o mesmo; muda o que cada cadeira tem o poder, e o dever, de responder."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="100" y="28" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">Principal</text><text x="298" y="28" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">Diretora</text><text x="200" y="56" font-size="15" text-anchor="middle" fill="#a9b7c6">O que procura</text><rect x="10" y="62" width="176" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="200" y="62" width="192" height="34" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 4"/><text x="98" y="84" font-size="15" text-anchor="middle" fill="#e6edf3">a causa</text><text x="296" y="84" font-size="15" text-anchor="middle" fill="#e6edf3">a consequência</text><text x="200" y="118" font-size="15" text-anchor="middle" fill="#a9b7c6">Quem escuta</text><rect x="10" y="124" width="176" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="200" y="124" width="192" height="34" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 4"/><text x="98" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">quem perde</text><text x="296" y="146" font-size="15" text-anchor="middle" fill="#e6edf3">quem recebeu o número</text><text x="200" y="180" font-size="15" text-anchor="middle" fill="#a9b7c6">O que decide</text><rect x="10" y="186" width="176" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="200" y="186" width="192" height="34" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 4"/><text x="98" y="208" font-size="15" text-anchor="middle" fill="#e6edf3">cinco nomes</text><text x="296" y="208" font-size="15" text-anchor="middle" fill="#e6edf3">meta, compra, correção</text><text x="200" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">Onde põe o erro</text><rect x="10" y="248" width="176" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="200" y="248" width="192" height="34" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 4"/><text x="98" y="270" font-size="15" text-anchor="middle" fill="#e6edf3">na definição</text><text x="296" y="270" font-size="15" text-anchor="middle" fill="#e6edf3">na regra que ela criou</text></svg>
```

As duas respostas acertam o mesmo problema. A primeira mostra que você **acha a causa**. A segunda mostra que você **assume a consequência**. Responder como principal em uma vaga de diretoria soa competente e pequeno. O contrário também falha: falar só de prestação de contas em uma vaga de principal parece fuga da folha.

## O que dizer quando você não sabe
Um caso tem buracos de propósito. Estas são frases de ofício, prontas para adaptar. O fundamento delas está em [aula:naosei].

| O que perguntam | Resposta fraca | Resposta que se sustenta |
|---|---|---|
| "Quantos painéis uma empresa desse porte deveria ter?" | "Uns 30." | "Não conheço uma referência séria. Prefiro contar quantos têm responsável e quantos foram abertos no último ano." |
| "Essa ferramenta tem camada de métricas?" | "Tem, claro." | "Não trabalhei com essa versão. O que eu testaria é se a mesma fórmula, escrita uma vez, aparece igual em dois painéis." |
| "E se for origem?" | "Aí é com a engenharia." | "Então a minha proposta muda: escolho a origem de cada campo e concilio. A definição fica para depois." |
| "Quanto custa a divergência?" | "Milhões." | "Ainda não sei. Eu começaria por uma decisão adiada e perguntaria quanto o adiamento custou." |
| "O diretor vai aceitar dois números?" | "Vai, se eu explicar bem." | "Talvez não. Levo o motivo, que é o prêmio já prometido, e a data em que passa a haver um só, se a diretoria quiser." |

## Seis golpes que mudam o caso
Quem conduz costuma trocar uma peça no meio. O exercício é dizer o que muda e o que fica.

1. **"A ferramenta já foi comprada."** Fica a causa. Muda a ordem: as cinco métricas são as primeiras a entrar na ferramenta nova, já com nome. A migração vira o prazo da definição.
2. **"Você tem 15 dias, e não 90."** Fica a receita, sozinha. Saem as outras quatro. Diga qual reunião vai ter o número certo.
3. **"Não existe registro de acesso."** Fica o critério. Muda a fonte: pergunte às áreas que três telas elas abririam em uma segunda-feira ruim, e aceite o viés de quem responde.
4. **"As duas áreas não cedem."** Fica a regra dos dois nomes. Muda quem decide: leve a escolha a quem está acima das duas, com o que cada uma perde.
5. **"Um dos números foi publicado."** Muda tudo. Correção externa passa na frente, com jurídico e financeiro. A arrumação espera.
6. **"É a minha área que está errada."** Quem conduz pode dizer isso para ver a sua reação. Agradeça, peça o mesmo que pediria a qualquer um, e siga.

## Os 90 dias, com quem carrega o quê
"Em 90 dias" soa como promessa. Quem conduz pode pedir que você abra a caixa. Uma versão para a equipe de Quitéria, com quatro pessoas:

| Semanas | O que fica pronto | Quem precisa ceder tempo | O que pode dar errado |
|---|---|---|---|
| 1 e 2 | A folha dos quarenta painéis; os três telefonemas | Áreas, duas horas cada | Ninguém responde; Anselmo pede em nome dele |
| 3 | Os cinco números, escolhidos com a diretoria | Diretoria, uma hora | A lista vira doze; corte pela decisão que cada um move |
| 4 a 6 | Nome, fórmula e responsável das duas receitas | Dirce e Gislene | O prêmio reaparece; leve a conta pronta |
| 7 a 10 | Os outros quatro; selo com data nos painéis que os usam | Olavo, um dia por semana, com a chefia dele de acordo | Olavo vira mão de obra grátis |
| 11 e 12 | Recontagem das divergências, com a mesma régua do início | Equipe de Quitéria | A régua mudou no caminho; guarde a folha original |
| 13 | Decisão sobre a ferramenta, com fatos | Diretoria | Pressa do fornecedor |

A quarta linha esconde uma escolha política. Pedir a Olavo que "ajude" é reconhecer o trabalho dele ou tomá-lo, conforme o que vem junto: tempo liberado, nome na ficha e assento na reunião. Sem os três, ele volta a fazer painéis à noite, e com mais motivo.

# quebre
## A história da empresa química, vista de perto
A primeira passada quebrou o caso com uma faxina apressada. Há outra maneira de quebrar, mais lenta e mais comum: resolver a definição no papel e deixar as pessoas do lado de fora. O caso de Markus permite ver isso em câmera lenta.

| Quando | O que aconteceu | O que a empresa entendeu |
|---|---|---|
| Janeiro de 1975 | O sistema entra na maior divisão | Começou |
| Outubro de 1975 | Um contador escreve que o sistema não ajudou em nada, salvo no detalhe | Há problemas técnicos; cria-se um grupo |
| Até o fim de 1975 | Todas as divisões grandes já usam | Adotado |
| Agosto de 1977 | O mesmo contador escreve de novo: a opinião dele não mudou | Atitude de quem não quer colaborar |
| Dezembro de 1977 | Segundo grupo, agora com gente das divisões | Vamos melhorar a imagem e a técnica |
| Março de 1978 | Consertos prontos; o grupo é dissolvido antes de concluir se o sistema deveria ser trocado | Resolvido |
| Início de 1979 | O sistema é aceito para a contabilidade oficial e recusado como ferramenta de gestão | |

As datas e os fatos estão em [@markus1980, p. 14-15, 30-33]. A terceira coluna é leitura nossa.

Dentro dessa história há um detalhe que parece saído da Jatobá. Os contadores mantinham um sistema próprio de lucro por produto. Uma pessoa explicou à pesquisadora que os dois números deveriam conciliar e nunca conciliavam, e por isso ela fazia "os ajustes necessários" [@markus1980, p. 32]. O segundo número não era teimosia. Era a única conta que respondia à pergunta dela.

**Leve daqui uma pergunta de diagnóstico.** Quando alguém mantém um painel paralelo, pergunte: "o que este responde que o oficial não responde?". Se houver resposta, o paralelo é um requisito escrito por quem precisou. Se não houver, talvez seja proteção, e a conversa é sobre o que a pessoa teme.

A lição tem um limite. Markus escolheu dois casos com resistência visível. Empresas em que a definição nova entrou sem ruído não viram estudo de poder.

## Um cálculo clínico em que "sim" depende de quem programou
A segunda quebra mostra o custo de deixar a definição só em palavras. O governo britânico encomendou a Ben Goldacre e Jessica Morley uma revisão sobre o uso de dados de saúde. Um dos exemplos é um escore que médicos usam para estimar o risco de derrame. Ter pressão alta soma um ponto. E o que é "ter pressão alta" no prontuário? Um diagnóstico de vinte anos atrás conta? Alguns programas consideram que sim se houver duas medidas altas em qualquer época da vida [@goldacre2022, p. 189].

A revisão não diz qual resposta é a certa. Diz que especialistas podem discordar com razão, e que o defeito está em cada lugar decidir sozinho, sem avisar. Critérios oficiais de cuidado descreviam numerador e denominador em texto corrido, e cada analista local traduzia do seu jeito para o próprio painel [@goldacre2022, p. 189]. Uma pessoa entrevistada contou quantas vezes escreveu uma consulta que não batia com a de outra pessoa sobre a mesma base [@goldacre2022, p. 188].

O remédio proposto é comunicar a definição **em código, e não em conversa**. A própria revisão anota por que isso assusta: em conversa, a ambiguidade fica para outra pessoa resolver; em código, a escolha tem autor [@goldacre2022, p. 190]. É a mesma razão pela qual a reunião da Jatobá preferia falar de ferramenta. Falar de ferramenta não exige que ninguém assine.

O problema também existe entre órgãos inteiros. O escritório de auditoria do Reino Unido encontrou **mais de 20 maneiras** de identificar pessoas e empresas em dez departamentos e agências, sem formato padrão para nome, endereço ou data de nascimento [@nao2019, p. 10]. Quem acha que 180 painéis é o fundo do poço pode respirar.

## O selo que envelhece e mente
A proposta da primeira passada dá um selo aos painéis que usam a fórmula combinada. É uma boa ideia, e tem apoio: no exercício de ordenação de Sultanum e colegas, o selo de aprovação ficou entre as quatro primeiras escolhas de nove das dez pessoas que usam painéis [@sultanum2024, p. 4]. Ele é barato, visível e fala a língua de quem tem pressa.

Ele também quebra de três jeitos.

- **Selo sem data.** A fórmula muda em agosto. O selo é de março. A tela continua dizendo "conferido".
- **Selo que vira porteiro.** A equipe que carimba demora três semanas. As lojas voltam a fazer painéis à noite, agora sabendo que são clandestinos.
- **Selo que só cresce.** Os engenheiros do Airbnb descrevem o que houve na primeira versão do sistema deles: métricas e dimensões eram criadas e nunca retiradas, até formar o que chamaram de um pântano de métricas [@minerva2022, slides 14 e 22]. O remédio contra a confusão produziu a sua própria.

Um selo honesto tem quatro campos: quem conferiu, quando, contra que versão da fórmula, e até quando vale. O quarto é o que falta em quase todos.

## Quando investigar é uma maneira de não decidir
O título desta aula no mapa é "investigar antes de propor ferramenta". Levado ao pé da letra, ele dá abrigo a uma fuga elegante. Seis semanas de diagnóstico, uma apresentação de 70 páginas, e a próxima reunião da diretoria com dois números de novo.

Três sinais de que a investigação passou do ponto:

1. **A próxima resposta não muda a proposta.** Se definição, horário e origem levariam às mesmas cinco métricas com responsável, pare de perguntar.
2. **A equipe investiga o que sabe investigar.** Contar painéis é confortável. Perguntar sobre o prêmio não é.
3. **Ninguém disse quando termina.** "Duas semanas, vinte painéis, três telefonemas" é uma investigação. "Um levantamento" é um lugar para se esconder.

E há casos em que a ferramenta vem primeiro, sem culpa:

- **O contrato vence.** Se a licença termina em 60 dias, escolha já, com as cinco definições como primeira carga.
- **Falta segurança.** Se uma das três ferramentas deixa dados de pessoas abertos, sair dela é urgência, e não estética.
- **As regras não cabem.** Se nenhuma das três permite escrever a fórmula uma vez e usá-la em vários painéis, a definição não terá onde morar.

Dizer isso antes que perguntem vale pontos. Mostra que "não comprar agora" foi conclusão, e não reflexo.

## Quem perde quando a definição vence
Uma boa definição faz perdedores, e eles costumam estar fora da reunião.

- **Quem recebia pela conta antiga**: os gerentes das nove lojas.
- **Quem tinha o único número**: Olavo era procurado toda semana. Com o painel oficial, deixa de ser.
- **Quem explicava a diferença**: a analista que passava dois dias por mês montando a ponte entre os dois números. Era trabalho invisível e, para ela, era o emprego.
- **Quem lê a série longa**: a definição nova corta o gráfico em dois pedaços. Quem prometeu "crescer 10% sobre o ano passado" perdeu o ano passado.
- **Quem é contado**: se "cliente ativo" passa a exigir compra em 90 dias, quem compra livro uma vez por ano some da conta e, depois, das promoções.

Nenhuma dessas perdas é motivo para manter duas receitas com o mesmo nome. Todas são motivo para dizer, **antes**, quem perde e o que será feito. Definições decidem gente; [aula:glossario] mostra isso com duas taxas de desemprego para a mesma cidade.

## Cinco respostas que parecem boas
| Resposta | Por que agrada | O que falta |
|---|---|---|
| "Eu criaria um comitê de governança de dados" | Soa maduro | Que número muda até a próxima reunião? |
| "Eu faria um inventário completo" | Soa completo | Trata o de 140 aberturas igual ao de 2 |
| "O problema é cultural" | Soa profundo | Cultura não tem endereço nem prazo |
| "Eu implantaria uma camada semântica" | Soa atual | Quem escolhe o que ela vai dizer? |
| "Eu reuniria todo mundo para alinhar" | Soa gentil | Gislene não falaria do prêmio nessa reunião |

A última linha merece atenção. A reunião aberta é boa para **decidir** e ruim para **descobrir**. O que muda o caso, o prêmio e a carta assinada, apareceu ao telefone e no corredor.

# agora
## Exercícios, da leitura à demonstração

::: exercicio 1. Dê o endereço
Cada frase foi dita em uma reunião. Diga qual das quatro queixas ela é, e escreva a pergunta seguinte. (a) "Eu nem abro mais aquilo." (b) "O número da Bia sempre dá mais alto." (c) "Quando o relatório chega, a semana já acabou." (d) "Diz 12% de conversão. Conversão de quê?"
:::
::: solucao
(a) Pode ser qualquer uma: é o último elo da cadeia. Pergunta: "qual foi a última vez que você abriu, e o que deu errado?". (b) Dois números que não batem, com um nome próprio no meio. Pergunta: "mais alto que qual, em que mês?". A frase também pode carregar desconfiança de Bia, e por isso a pergunta fala do número. (c) Acesso. Pergunta: "em que dia você precisaria dele, para decidir o quê?". (d) Número sem explicação. Pergunta: "o que você faria diferente se fosse 12% dos visitantes ou 12% dos carrinhos?".

**Correção, de 0 a 5.** Classifica (1 por frase, até 3). A pergunta pede um fato, e não uma opinião (1). Não acusa ninguém na (b) (1).
:::

::: exercicio 2. O resto que não fecha
Um painel mostra 840 pedidos trocados; o outro, 795. Alguém explica: "o primeiro inclui as trocas feitas na loja física". O caixa informa 31 trocas na loja física no período. Quanto a explicação cobre? O que você pergunta em seguida?
:::
::: solucao
A diferença é 45. A explicação cobre 31, ou 69%. Sobram 14. Boas perguntas: "a que hora cada painel fechou?" e "troca que virou devolução conta em qual?". Uma resposta ruim é "está quase explicado". Os 14 podem ser a soma de +20 e −6, e um resto pequeno pode esconder duas causas grandes de sinais opostos.
:::

::: exercicio 3. A amostra do seu medo
Uma rede tem 120 painéis. Você teme que alguns mandem dados para um órgão público com fórmula errada. Supõe que sejam 3. Sorteando 15, qual a chance de achar pelo menos um? Vale a pena sortear?
:::
::: solucao
A chance de não achar nenhum é $\binom{117}{15}/\binom{120}{15} = \dfrac{105 \cdot 104 \cdot 103}{120 \cdot 119 \cdot 118} \approx 0{,}668$. A chance de achar é 33%. Dois em cada três sorteios voltariam limpos, e você diria "não encontrei nada" com sinceridade. Não vale. Pergunte ao jurídico e ao financeiro que números saem da empresa: eles sabem, porque assinam.
:::

::: exercicio 4. Quando duas perguntas valem menos que uma
No programa das quatro causas, invente uma pergunta que sozinha informe bastante e que, feita depois de "as fórmulas são diferentes?", não acrescente nada. Explique por que isso acontece.
:::
::: solucao
Serve qualquer pergunta cuja resposta já esteja contida na primeira: "existe um documento que mostre duas fórmulas?". Se $B$ é sempre igual a $A$, então, conhecida a resposta de $A$, a de $B$ tem chance 1 ou 0 em todas as causas que restaram. Pela demonstração da parte "Veja acontecer", uma pergunta com a mesma chance em todas as causas não muda nada.

Na sala, o erro aparece como insistência: três perguntas seguidas sobre fórmula, porque a primeira deu certo. Depois de um "sim", troque de causa.
:::

::: exercicio 5. A frase da correção
A receita de março foi apresentada à diretoria como 1.240. Pela regra nova, é 1.180. Escreva a nota de até quatro frases que vai na abertura da próxima reunião.
:::
::: solucao
"Em março mostramos 1.240, que soma o frete. A partir de hoje, *receita de vendas* quer dizer sem frete, e março fica em 1.180; o outro número continua com o nome *receita com frete*. Ainda há 8 sem explicação, e trazemos a resposta no dia 14. Nenhuma venda sumiu: mudou o que o nome inclui."

**Correção, de 0 a 5.** Diz os dois números (1). Diz o que muda e desde quando (1). Assume "mostramos", sem culpar painel nem pessoa (1). Declara o que ainda não sabe, com data (2). Perde ponto se escreve "ajuste metodológico": a expressão existe para que ninguém pergunte.
:::

::: exercicio 6. Dê a nota
Avalie esta resposta de uma candidata a principal, com a rubrica abaixo: *"Eu entrevistaria as áreas, faria um dicionário de dados, escolheria uma ferramenta única com camada semântica e treinaria todo mundo. Em seis meses a confiança voltaria."*
:::

| Critério | 1 | 3 | 5 |
|---|---|---|---|
| Endereço | Fala dos 180 | Pede exemplos | Pede os dois números, a data e a decisão parada |
| Causa | Uma só, ou nenhuma | Uma, com teste | Duas rivais e a pergunta que as separa |
| Prova | "Entrevistas" | Amostra | Amostra, com o tamanho ligado ao medo |
| Gente | Ausente | Cita as áreas | Diz quem perde e fala com essa pessoa antes |
| Parada | Nenhuma | Prazo | Prazo, medida e o que faria mudar de ideia |

::: solucao
Endereço 1, causa 1, prova 1, gente 2 (treinar não é ouvir), parada 2 (há prazo e nenhuma medida). Soma 7 de 25. Tudo o que ela propõe pode ser bom em alguma empresa. Nada depende do que foi dito nesta. Uma pergunta que ajudaria a candidata: "o que você faria até sexta?". A rubrica é desta aula; a que serve para qualquer caso está em [aula:cases30].
:::

## Um caso de qualificação: os quilos da lavanderia
::: exercicio 7. O caso
A Lavanderia Industrial Alvorada, fictícia, lava roupa de hotéis e de hospitais. Tem 74 painéis em duas ferramentas. Na reunião de julho, três diretorias mostraram os **quilos de junho**: Operação, 412 toneladas; Comercial, 356; Financeiro, 371. O presidente disse: "nem quanto lavamos nós sabemos". Ele quer contratar uma consultoria para "um painel único, com IA".

Você tem 40 minutos para se preparar e recebeu estes fatos:

- A Operação pesa o que **entra nas máquinas**. Roupa manchada volta e é lavada de novo. Em junho, foram 22 toneladas relavadas.
- A roupa suja chega úmida. Entre a coleta e a entrega, junho perdeu 34 toneladas de água e sujeira.
- O Comercial conta o que é **entregue limpo e seco**.
- O Financeiro conta o que foi **cobrado**. Hotéis pagam pelo peso limpo. Os contratos de hospital, mais antigos, cobram pelo peso **sujo**.
- O prêmio da equipe de lavagem é por quilo que entra na máquina.
- Um hospital grande pediu, na semana passada, uma explicação sobre a conta.
- A supervisora Neide disse a uma colega que a mancha aumentou desde a troca do sabão, em maio. Ninguém registrou.
- Há um painel de relavagem. Teve quatro aberturas em três meses, todas de Neide.

Escreva, em até duas páginas: (1) a ponte entre os três números; (2) o que você diz ao presidente em um minuto; (3) quais nomes propõe, com quem responde; (4) quem perde e o que faz a respeito; (5) o que não consegue saber; (6) como a sua resposta mudaria se a vaga fosse de diretoria de operações.
:::
::: solucao Uma resposta defensável, comentada
**(1) A ponte.** Tire a relavagem: $412 - 22 = 390$. São os quilos sujos que chegaram, contados uma vez. Tire a água e a sujeira: $390 - 34 = 356$. É o número do Comercial, exato. O Financeiro cobrou 371, ou seja, 15 a mais que o limpo. Esses 15 são a parte das 34 toneladas de água e sujeira que está nos contratos de hospital, cobrados pelo peso sujo. Os três números batem **sem resto**. Nenhum está errado.

```svg alt="Quatro barras: 412 nas máquinas, 390 sem a relavagem, 356 entregue limpo, 371 cobrado" legenda="O trecho tracejado é o que saiu da conta anterior. Cada passo tem um motivo, e nenhum quilo fica sem explicação."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="20" y="30" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Nas máquinas</text><text x="380" y="30" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">412</text><rect x="20" y="38" width="340.0" height="26" rx="4" fill="#6aaeff"/><text x="20" y="92" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">sem a relavagem</text><text x="380" y="92" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="700">− 22</text><rect x="20" y="100" width="321.84466019417476" height="26" rx="4" fill="#a9b7c6"/><rect x="341.84466019417476" y="100" width="18.155339805825243" height="26" rx="2" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 3"/><text x="20" y="154" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Entregue limpo</text><text x="380" y="154" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">− 34 = 356</text><rect x="20" y="162" width="293.7864077669903" height="26" rx="4" fill="#34d399"/><rect x="313.7864077669903" y="162" width="28.058252427184467" height="26" rx="2" fill="#0f1419" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 3"/><text x="20" y="216" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Cobrado</text><text x="380" y="216" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">+ 15 = 371</text><rect x="20" y="224" width="306.1650485436893" height="26" rx="4" fill="#facc15"/><rect x="326.1650485436893" y="224" width="15.679611650485437" height="26" rx="2" fill="#0f1419" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 3"/><text x="200" y="284" font-size="15" text-anchor="middle" fill="#a9b7c6">toneladas de junho; caso fictício</text></svg>
```

**(2) Ao presidente.** "Os três números estão certos e respondem a perguntas diferentes: quanto as máquinas trabalharam, quanto entregamos e quanto cobramos. A diferença inteira se explica por três coisas: 22 de relavagem, 34 de água e sujeira, e a regra antiga dos hospitais. O que me preocupa é a primeira. Relavar 22 em 390 é quase 6% de retrabalho, e o prêmio de hoje paga por ele. Antes do painel único, eu trataria isso e responderia ao hospital."

**(3) Os nomes.** *Quilos processados* (Operação), *quilos entregues* (Comercial), *quilos cobrados* (Financeiro). A palavra "quilos" sozinha sai das telas. E um quarto, que ninguém pediu: *quilos relavados*, com Neide como responsável, se ela quiser e se o cargo permitir.

**(4) Quem perde.** A equipe de lavagem, se o prêmio mudar para quilo entregue sem relavagem: o ganho cai por causa de um sabão que ela não escolheu. Proposta: manter o valor até o fim do trimestre e mudar a base depois que a causa da mancha for apurada. O Comercial pode perder uma conversa confortável com os hospitais. Neide perde proteção se o nome dela aparecer sem aviso: pergunte antes de citá-la.

**(5) O que não sei.** Se o sabão causou a mancha: há uma data que coincide e uma frase ouvida por terceiros. Se a relavagem de 22 é alta para o setor. Se o hospital está reclamando do peso sujo ou de outra coisa. Se junho é um mês típico. Peço a série de relavagem desde janeiro, que o painel de quatro aberturas deve ter.

**(6) Como diretora.** A primeira frase vira outra: "cobramos hospitais por água, com base em contrato antigo, e um deles já percebeu". Isso é decisão de preço, de relação e talvez de contrato, a tratar com o jurídico esta semana. A segunda é sobre a própria casa: "eu pago prêmio por roupa lavada duas vezes". O painel único cai para terceiro.

**Critérios de correção.** *Excelente:* fecha a ponte sem resto; diz que nenhum número está errado; vê que o prêmio paga o retrabalho; protege Neide; marca o sabão como suspeita; recusa a consultoria por agora, com motivo. *Bom:* fecha a ponte e nomeia os três. *Insuficiente:* escolhe o número "certo"; propõe painel único com IA; ou afirma que o sabão é o culpado. Também é defensável aceitar a consultoria, se o primeiro trabalho dela for a relavagem, e não o painel.
:::

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** Mostrar a diferença **explicada** (a ponte) devolve mais confiança do que mostrar um número único já corrigido?

**Método.** Noventa pessoas que usam painéis no trabalho, sorteadas em três grupos. Todas veem dois números de receita que não batem. Depois, o primeiro grupo vê um número só, com selo. O segundo vê os dois, com nomes completos. O terceiro vê a ponte em parcelas, com um pequeno resto declarado. Em seguida, todas tomam três decisões com base no número.

**Medida.** Uso do número na decisão, tempo gasto conferindo, e confiança declarada antes e depois.

**Ameaças.** Confiança de laboratório se forma em minutos, e a de uma diretoria, em anos. Trinta por grupo só enxergam diferenças grandes. O resto declarado pode ser lido como honestidade ou como incompetência, e essa é justamente a parte interessante: registre as razões por escrito. Não encontramos, nesta busca, um estudo que tenha feito essa comparação com painéis de empresa.

## Para a segunda-feira
1. Escolha **uma** divergência que alguém citou no último mês. Anote número, lugar, data e decisão parada.
2. Pergunte a que horas cada lado fecha. É a pergunta de dez segundos que mais encerra briga.
3. Calcule quanto a causa conhecida explica. Escreva o resto.
4. Pergunte a quem mantém o painel paralelo o que ele responde que o oficial não responde.
5. Pergunte ao financeiro e a pessoal: "algum prêmio, contrato ou relatório externo usa este número?".
6. Só então proponha um nome.

Não use este roteiro quando houver suspeita de fraude ou de número alterado de propósito. Ali, avisar as partes estraga a apuração, e o caminho é o canal de integridade ou a auditoria.

# lembrar
## O que está firme, o que se discute e o que é da aula
**Firme, dentro do que foi estudado.** Valores que não batem entre fontes são uma origem comum de desconfiança, e ela evolui para desuso [@strong1997]. Consertar a técnica não eliminou a resistência nos dois casos de Markus [@markus1980]. A maior parte dos painéis públicos avaliados na pandemia não dizia para quem era [@ivankovic2021].

**Em discussão.** Se dizer uma hipótese cedo ajuda ou cega [@yanai2020; @felin2021]. Quando vale unificar dados [@goodhue1992]. Quanto da melhora vista depois de um painel integrado vem da ferramenta e quanto vem da conversa que ela obrigou a ter.

**Da aula.** A tabela das quatro queixas, as quatro causas, os palpites do programa, os dois nomes de receita, as respostas de noventa segundos e as rubricas. São boas ferramentas de ofício e não foram testadas em experimento.

**Até onde lemos.** Das 19 obras desta aula, cinco foram lidas só no resumo: Baer e colegas, Goodhue e colegas, Graber e colegas, Kim e colegas, Klayman e Ha. A ligação de cada uma com painéis é nossa.

## O debate de fundo: um número ou vários?
Existe um ideal de empresa em que cada palavra tem um só valor. Ele é bonito, e o caso da lavanderia mostra o limite: processado, entregue e cobrado são três fatos. Fundi-los apagaria a relavagem.

Samir Passi e Steven Jackson passaram seis meses dentro de uma equipe de dados de uma empresa e viram algo parecido com modelos preditivos. A confiança no resultado não saía só da medida. Era construída em conversa, com os números interpretados de modos diferentes por quem os fazia e por quem os usava [@passi2018, p. 9-13]. A área de negócio queria entender **como** o número nascia. Uma nota sozinha não bastava.

A posição desta aula é um meio-termo com regra: **um nome por conta, e uma conta por nome**. Pode haver três números. Não pode haver uma palavra para os três.

## Perguntas em aberto
- **Quanto dura a fama ruim?** Strong e colegas mostram como ela se forma. Falta medir quanto tempo um painel consertado leva para voltar a ser usado. Dado: registros de acesso antes e depois de correções anunciadas. Ameaça: quem parou de abrir pode ter mudado de função.
- **O selo ajuda ou adormece?** Pessoas dizem preferi-lo [@sultanum2024]. Se ele diminuir a atenção de quem lê, o erro raro passa mais longe. Um experimento com erros plantados em painéis com e sem selo responderia.
- **O que acontece com quem perdeu a definição?** Os estudos seguem o sistema. Seguir as pessoas, como Gislene e Olavo, pediria anos e permissão.

## O que faria esta aula mudar de conselho
Se um estudo comparasse empresas parecidas e mostrasse que trocar a ferramenta primeiro **antecipa** as definições, porque obriga a escolha, a ordem daqui se inverteria. É possível. A migração tem prazo, e prazo produz decisão. Por enquanto, temos relatos dos dois lados.

## Um degrau acima
Quem é principal leva da reunião uma lista de palavras a definir. Quem é diretora leva uma lista mais incômoda: as metas, os contratos e os discursos que já usaram essas palavras. A desconfiança dos painéis quase nunca começou nos painéis. Começou no dia em que alguém, com pressa, prometeu um prêmio sobre "receita", e ninguém perguntou qual.

## Frases para levar
- "Quais eram os dois números, e que decisão ficou parada?"
- "A minha hipótese prevê um tamanho. Se não vier, há outra causa."
- "Essa informação seria igual em qualquer das minhas hipóteses."
- "O que este painel responde que o oficial não responde?"
- "Quem perde com o nome novo, e quem vai contar a essa pessoa?"
- "Se em 90 dias as divergências não caírem à metade, eu estava errada."
