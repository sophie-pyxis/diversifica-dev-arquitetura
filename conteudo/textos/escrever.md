# ideia
## O documento é definido pelo que o leitor pode fazer depois
A primeira passada separou três papéis: o que pede decisão, o que pede comentário e o que guarda. A separação parece uma questão de modelo, de quais títulos pôr na página. Olhe outra vez para o texto de Saulo. Ele tinha contexto, proposta e data. Os títulos estavam certos. O que faltava era saber **o que Marlene podia mudar**.

Aprovar, opinar e cumprir são três poderes diferentes. Um texto que não diz qual deles entrega deixa cada pessoa escolher. Ivone escolheu cumprir, Gil escolheu desconfiar e quatro padarias escolheram esperar. Nenhuma leu errado.

::: definicao Documento de decisão, estado e pedido, nesta aula
Um **documento de decisão** é um texto que muda o que alguém pode ou deve fazer em relação a uma escolha. O seu **estado** diz em que ponto a escolha está: aberta, decidida, em vigor ou substituída. O seu **pedido** diz o que se espera do leitor naquele estado, até quando, e o que acontece se ele não fizer nada.
:::

A última parte da definição é a que quase ninguém escreve. "O que acontece se você não responder" é uma informação que o autor tem e o leitor não. Ela volta em toda a aula.

| Texto | A escolha está | O leitor pode | Se ele calar |
|---|---|---|---|
| Pedido de informação | Ainda sem proposta | Contar o que sabe | Falta um fato |
| RFC | Aberta, com proposta | Mudar a proposta | Depende do combinado |
| Memorando de decisão | Aberta, com recomendação | Dizer sim, não ou "volte com isto" | A escolha não anda |
| Comunicado | Decidida | Cumprir, ou contestar pelo caminho próprio | Vale do mesmo jeito |
| Registro | Em vigor | Entender, e propor de novo se algo mudou | Nada |
| Registro antigo | Substituída | Saber por que saiu | Nada |

A primeira passada tratou da segunda, da terceira e da quinta linhas. As outras três evitam misturas comuns. O **pedido de informação** vem antes do RFC, quando você ainda não tem o que propor. O **comunicado** é o texto honesto para algo já resolvido: a primeira versão de Saulo era um comunicado com um pedido de opinião colado no fim.

## O nome RFC nasceu do medo de parecer uma ordem
Em abril de 1969, um grupo pequeno de estudantes e pesquisadores tentava fazer computadores de universidades diferentes conversarem. Ninguém os havia nomeado para isso. A nota de número 3 combinou como seriam as notas do grupo. Qualquer pessoa, de qualquer lugar, podia escrever uma. O tamanho mínimo era de uma frase. Valiam sugestões sem introdução e até perguntas sem tentativa de resposta [@rfc3].

A nota dá dois motivos para regras tão frouxas, e os dois continuam atuais. O primeiro: existe uma tendência de tratar um texto escrito como **se já tivesse autoridade**, e o grupo queria discutir ideias que não tinham nenhuma. O segundo: as pessoas hesitam em publicar algo sem acabamento, e o grupo queria diminuir essa hesitação [@rfc3].

Quem escreveu a nota contou, anos depois, que passou uma noite sem dormir com receio de que as notas parecessem reivindicar uma autoridade que ele não tinha. O nome "pedido de comentários" foi escolhido para reforçar que nada ali era oficial [@rfc8700, seção 3.1].

Guarde a ideia, porque ela explica o problema de Saulo melhor do que qualquer modelo de documento: **escrever já soa como decidir**. Quem quer comentários precisa trabalhar contra o próprio papel.

## E o nome deixou de funcionar
A história tem uma segunda metade, menos contada. Vinte e seis anos depois, a mesma série precisou publicar um texto com o título "Nem todos os RFCs são padrões". O nome tinha ganhado tanto prestígio que muita gente tomava a simples publicação como um selo de reconhecimento. O texto lembra que cada um traz o seu estado na primeira página, e que esse estado costuma sumir quando alguém cita [@rfc1796].

A inversão se completou. Em um texto publicado em 2019, o mesmo autor da nota de 1969 escreveu que os RFCs são reservados para especificações revisadas e aprovadas, e que **comentários a eles não são pedidos**. A discussão aberta passou para outro tipo de documento, o rascunho [@rfc8700, seção 3.1]. A sigla que significa "pedido de comentários" é, no lugar em que nasceu, o nome do texto que já não os pede.

Duas lições saem daí, e são da aula. **O nome do documento não segura o significado.** Na sua empresa, "RFC" vai querer dizer o que as últimas cinco pessoas fizeram com ele. E **o estado precisa estar escrito na primeira linha**, porque é a única parte que ainda informa quando o nome se gastou.

```svg alt="Uma linha do tempo com três momentos do nome RFC: 1969, qualquer pessoa escreve e nada é oficial; 1995, é preciso avisar que nem todo RFC é padrão; 2019, comentários não são pedidos" legenda="O nome ficou igual e o pedido ao leitor virou do avesso. Leia de cima para baixo. Na sua equipe a mesma troca pode levar poucos meses."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><path d="M84 36V214" stroke="#64748b" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M84 36V214"/></circle><circle cx="84" cy="36" r="9" fill="#34d399"/><text x="66" y="42" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">1969</text><text x="106" y="38" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Comentem tudo</text><text x="106" y="60" font-size="15" fill="#a9b7c6" text-anchor="start">qualquer pessoa escreve</text><circle cx="84" cy="120" r="9" fill="#facc15"/><text x="66" y="126" font-size="16" fill="#facc15" text-anchor="end" font-weight="700">1995</text><text x="106" y="122" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Nem todo RFC é padrão</text><text x="106" y="144" font-size="15" fill="#a9b7c6" text-anchor="start">o nome já parece ordem</text><circle cx="84" cy="204" r="9" fill="#fb8b8b"/><text x="66" y="210" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">2019</text><text x="106" y="206" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Comentários não são pedidos</text><text x="106" y="228" font-size="15" fill="#a9b7c6" text-anchor="start">só entra o que foi aprovado</text></svg>
```

## Três tradições chegaram à mesma sequência
Pedir comentários, decidir e guardar não é invenção de empresa de software. Três mundos chegaram a essa ordem por caminhos separados.

**Comunidades técnicas.** Grupos sem chefe comum e sem sala precisam decidir por escrito. O IETF, que cuida dos protocolos da internet, a linguagem Go, a linguagem Rust e a fundação Apache têm processos públicos.

**O Estado.** Quem vai ser atingido por uma regra tem direito de falar antes. No Brasil, a lei das agências reguladoras obriga a consulta pública antes da decisão sobre normas de interesse geral, por no mínimo 45 dias, e obriga a agência a publicar a sua posição sobre as contribuições em até 30 dias úteis depois de decidir [@lei13848, art. 9º].

**O gabinete.** Quem decide sozinho pede a outra pessoa um texto com recomendação. É a tradição do memorando, que a aula [aula:umapagina] segue de perto.

As três juntas mostram quanto varia uma coisa que cada equipe acha evidente.

| Quem | Última chamada | Silêncio quer dizer | Quem decide |
|---|---|---|---|
| Apache, no modo mais leve | Em geral 72 horas | Consentimento [@apache] | Quem propôs segue em frente |
| Go | Uma semana depois do aviso "provável aceite" ou "provável recusa" | Que a tendência se confirma [@goproposta] | Um grupo que se reúne toda semana |
| Rust | 10 dias, na descrição de 2018 | Que não há impedimento novo [@pep8002] | O time responsável |
| IETF | No mínimo duas semanas | Pouco: apatia não é consenso [@rfc2026, seção 6.1.2; @rfc7282, seção 2] | Quem coordena, julgando as objeções |
| Agência reguladora brasileira | No mínimo 45 dias | A lei não diz [@lei13848, art. 9º] | A diretoria |

Leia a terceira coluna de cima a baixo. **Na Apache, calar é concordar. No IETF, uma solução sem objeção e sem ninguém interessado não tem consenso útil.** As duas são comunidades técnicas, abertas e bem-sucedidas. As duas têm razão, em condições diferentes, e "Veja acontecer" mostra quais são.

## O documento combina com um jeito de decidir
A quarta coluna da tabela esconde outra confusão. As pessoas comentam conforme imaginam que a decisão será tomada. Se ninguém disser, cada uma imagina um jeito.

| Jeito de decidir | O que um comentário faz | O que escrever no topo |
|---|---|---|
| Uma pessoa decide, depois de ouvir | Informa quem decide | "Dora decide até dia 20. Os comentários informam, e não votam" |
| Consentimento | Uma objeção com motivo segura a proposta | "Seguimos se ninguém trouxer um motivo para parar" |
| Votação | Conta um | "Cada loja tem um voto. Maioria simples" |
| Unanimidade | Um não impede | "Só mudamos se as seis aceitarem" |

As comunidades técnicas misturam os jeitos e avisam qual vale. A Apache prefere não votar e reserva a votação para poucos casos. Para mudanças no código, um voto contrário veta, e um **veto sem justificativa técnica não vale** [@apachevoto]. O IETF se recusa a contar: cem pessoas a favor e cinco contra podem não formar consenso, se a objeção das cinco não foi respondida [@rfc7282, seção 6].

Na maior parte das empresas vale a primeira linha, e quase nenhum RFC diz isso. O resultado é previsível. Quem comentou acha que votou, conta os comentários iguais ao seu e se sente traído quando a decisão vai para o outro lado. Uma frase evita a cena: **quem decide, e o que ela fará com o que ler**.

## Onde esta aula fica
O que vai dentro de cada texto tem aula própria: a página para uma pessoa que decide em [aula:umapagina], o registro em [aula:adr] e [aula:adrmodelo], a proposta técnica longa em [aula:docdesenho]. O resumo da reunião é de [aula:resumoreuniao], e o do acordo depois de uma conversa difícil, de [aula:acordoescrito]. A ordem das ideias está em [aula:piramide], e a escolha do que dizer a cada público, em [aula:audiencia].

Aqui fica o que acontece **entre** os documentos: qual escolher, quando abrir, por quanto tempo, como ler quem não respondeu, como responder a quem respondeu e o que passa de um papel para o outro.

# imagine
## O que os bilhetes acertam e o que eles escondem
**Onde acertam.** Cada bilhete tem um verbo diferente para a vizinha: responda, opine, saiba. O papel, a letra e a mesa são os mesmos. O verbo é o que muda.

**Onde enganam.** A vizinha é uma pessoa só, gosta de você e mora ao lado. Se o bilhete ficar confuso, ela toca a campainha. Seis padarias não tocam. Cada uma resolve a dúvida sozinha, do jeito que pode, e você só descobre depois que as respostas não combinam.

**O que escondem.** Falta o quarto bilhete, o que mais aparece no trabalho: "Mudei o vaso de lugar. O que acha?". Ele tem cara de pergunta e o vaso já está na sombra. A vizinha percebe. Na próxima vez em que você perguntar de verdade, ela vai olhar para o vaso antes de responder.

**Quem não aparece.** A planta também é do seu irmão, que não estava em casa quando você deixou os bilhetes.

# preveja
## Prevemos que mais prazo traz mais resposta
"Vamos dar um mês, assim todo mundo consegue." Parece generoso. Stephen Knowles, Maroš Servátka, Trudy Sullivan e Murat Genç testaram a ideia com 3.276 cartas enviadas a pessoas da lista de eleitores da Nova Zelândia. A carta pedia cinco minutos para uma pesquisa, e cada resposta rendia uma doação a uma instituição. Por sorteio, umas pessoas tinham uma semana, outras um mês e outras nenhum prazo [@knowles2021, p. 2 e 10 do texto para discussão].

| Prazo na carta | Responderam |
|---|---|
| Uma semana | 6,6% |
| Um mês | 5,5% |
| Nenhum | 8,3% |

O mês foi o pior dos três [@knowles2021, p. 11]. Nos três primeiros dias, chegaram 34 respostas no grupo de uma semana e 21 no de um mês [@knowles2021, p. 17]. A interpretação de quem fez o estudo é que um mês parece dar **permissão para deixar para depois**, e quem deixa para depois esquece.

O "nenhum prazo" ganhou, e isso pede cuidado. Os mesmos autores lembram um estudo mais antigo em que aconteceu o contrário: com pagamento para a própria pessoa, 60% devolveram um questionário com cinco dias de prazo, 42% com três semanas e 25% sem prazo nenhum [@knowles2021, p. 7]. Os dois estudos concordam em uma coisa e discordam em outra. Concordam que **o prazo médio, folgado e esquecível, perde para o curto**. Discordam sobre não ter prazo.

Um RFC sem data tem um problema que nenhum dos dois mediu: ninguém sabe quando a escolha fecha. Fique com o que os dois sustentam. Prazo curto, data escrita e um lembrete.

## Prevemos que quem foi ouvido aceita melhor
Essa previsão está certa, e o tamanho do acerto surpreende. Allan Lind, Ruth Kanfer e Christopher Earley deram uma tarefa com meta a 179 estudantes. Uns puderam opinar antes de a meta ser definida. Outros só depois. Outros não puderam. Quem opinou antes achou o procedimento mais justo. Quem opinou **depois**, quando já não mudava nada, ainda o achou mais justo do que quem não falou [@lind1990].

O resultado é bom e perigoso. Ele diz que ser escutado tem valor próprio, além de mudar o resultado. E entrega a receita da consulta de fachada: abra os comentários depois de decidir, e as pessoas ficarão um pouco mais satisfeitas.

A receita tem prazo de validade. Gerdien de Vries, Karen Jehn e Bart Terwel estudaram o que chamam de **pseudovoz**: a oportunidade de opinar oferecida por quem não pretende considerar a opinião. Em uma organização de saúde holandesa, com 137 empregados e 14 gestores, quem percebia a pseudovoz passava a falar menos, e falar menos vinha acompanhado de mais conflito dentro do grupo [@devries2011].

Leia os dois estudos em sequência, porque eles contam a história de Gil. Na primeira vez, opinar depois de decidido até conforta. Quando a pessoa entende o jogo, ela para de falar, e a briga muda de lugar. "Se já está decidido, para que perguntar?" é uma pergunta de quem já entendeu.

::: limite O que esses estudos não medem
O primeiro é um laboratório com estudantes e uma tarefa sem consequência. O segundo é um questionário em uma organização, e um questionário mostra que as coisas andam juntas, e não qual causa qual. Lemos os dois só em resumo. A ligação entre eles é da aula.
:::

## Prevemos que a lista de comentários mostra o que as pessoas pensam
Ela mostra o que elas pensaram **depois de ler os comentários anteriores**. Lev Muchnik, Sinan Aral e Sean Taylor fizeram um experimento em um site de notícias em que se vota nos comentários. Em mais de 100 mil publicações, a equipe do site deu, ao acaso, um primeiro voto positivo, um negativo ou nenhum. O positivo falso inflou a nota que veio depois. O negativo falso teve pouco efeito duradouro [@muchnik2013].

Em um documento compartilhado, a primeira pessoa a comentar faz o papel desse voto. Se for a diretora, com um "gostei", você acabou de comprar uma fila de concordâncias.

Há uma segunda distorção, mais antiga. Li Lu, Connie Yuan e Poppy McLeod reuniram 65 estudos sobre grupos em que cada pessoa sabe algo que as outras não sabem. Os grupos falam muito mais do que **todos já sabem** do que do que só uma pessoa sabe. Quando a boa resposta depende dessas informações separadas, eles a encontram com frequência oito vezes menor do que grupos em que todos sabem tudo [@lu2011].

Seria bom dizer que escrever resolve. A mesma revisão não deixa: conversar por computador ou cara a cara **não mudou** nem a quantidade de informação exclusiva que apareceu nem a qualidade da decisão [@lu2011]. O papel, sozinho, não puxa o que só Marlene sabe. A pergunta puxa: "o que acontece com a encomenda da madrugada na sua loja?".

Duas providências saem daí. Peça as respostas **antes de mostrar as dos outros**, ao menos na primeira rodada. E faça a cada pessoa a pergunta que só ela responde.

## Prevemos que o campo preenchido foi pensado
A parte "Quebre de propósito" da primeira passada mostrou o registro com a decisão "a definir". É a previsão mais comum de quem cria um modelo: se o campo existe, alguém pensará nele. A aula [aula:adr] traz a medida disso no governo brasileiro, com análises em que todas as alternativas estavam presentes e quase nenhuma tinha o risco avaliado. Aqui interessa a versão do RFC: **o campo "dúvidas" preenchido com "nenhuma"**. Quem escreve "nenhuma" está dizendo, sem querer, que o texto é um comunicado.

# rodar
## O que o silêncio quer dizer depende de quem calou
No fim do prazo, quatro padarias responderam e duas não. O que as duas pensam? A resposta honesta é uma conta com três perguntas: a pessoa **viu** o texto e teve tempo, ela **falaria** se discordasse, ela **falaria** se concordasse.

O programa faz a conta para três situações. Os números são inventados. Em todas, antes de abrir o RFC, você estima que 40% das pessoas discordariam da proposta. Depois a pessoa cala. Quanto você deve estimar agora?

```python rodar
def discorda(antes, viu, contra, favor):
    calado_contra = antes * (1 - viu * contra)
    calado_favor = (1 - antes) * (1 - viu * favor)
    return calado_contra / (calado_contra + calado_favor)


casos = [
    ("lista técnica", 0.95, 0.90, 0.30),
    ("padaria das 4h", 0.40, 0.50, 0.20),
    ("a chefe escreveu", 0.90, 0.15, 0.50),
]
print("antes de abrir: 40% discordam")
for nome, viu, contra, favor in casos:
    p = discorda(0.40, viu, contra, favor)
    print(f"{nome:17} calou: {p:3.0%} discordam")
```

**Na lista técnica**, quase todo mundo lê e quem discorda fala. O silêncio derruba a chance de discordância de 40% para 12%. É o mundo da Apache, em que calar é consentir.

**Na padaria que abre às 4h**, a pessoa talvez nem tenha visto. O silêncio quase não ensina nada: de 40% para 37%. Quem lê "não respondeu, então concorda" está inventando a informação.

**Quando a chefe escreveu**, todo mundo viu, quem gostou elogiou e quem não gostou engoliu. A chance de discordância **sobe**, de 40% para 51%. Ali o silêncio é um aviso.

```svg alt="Três barras. Antes, todas em 40 por cento de discordância. Depois do silêncio: lista técnica 12, padaria das quatro da manhã 37, texto da chefe 51" legenda="A linha tracejada é o que você achava antes de abrir. A barra é o que o silêncio deveria fazer você achar. A mesma falta de resposta baixa, mantém ou sobe a dúvida."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="20" y="46" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">lista técnica</text><rect x="20" y="56" width="64.80000000000001" height="26" rx="4" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="92.80000000000001" y="75" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">12%</text><text x="20" y="112" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">padaria das 4h</text><rect x="20" y="122" width="199.8" height="26" rx="4" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="243.8" y="141" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">37%</text><text x="20" y="178" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">a chefe escreveu</text><rect x="20" y="188" width="275.40000000000003" height="26" rx="4" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="303.40000000000003" y="207" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">51%</text><path d="M236.0 34V222" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="236.0" y="24" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">antes: 40%</text><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">discordam, depois do silêncio</text></svg>
```

::: teorema Quando calar é sinal de discordância
Seja $c$ a chance de a pessoa discordar antes de ler, com $0 < c < 1$. Seja $v$ a chance de ela ver o texto a tempo, $d$ a de responder se viu e discorda, e $e$ a de responder se viu e concorda, com $v > 0$ e $vd$, $ve$ menores que 1. O silêncio diminui a chance de discordância se $d > e$, não a altera se $d = e$ e a aumenta se $d < e$.
:::

::: demonstracao
Quem discorda cala com chance $1 - vd$. Quem concorda cala com chance $1 - ve$. As duas são positivas. Pela regra de Bayes, a razão entre as chances de discordar e de concordar, depois do silêncio, é
$$ \frac{c}{1-c} \cdot \frac{1 - vd}{1 - ve} $$
O primeiro fator é a razão de antes. A mudança está toda no segundo. Ele é menor que 1 quando $1 - vd < 1 - ve$, ou seja, quando $vd > ve$. Como $v > 0$, isso equivale a $d > e$. Os outros dois casos saem do mesmo modo. A chance cresce junto com a razão, o que completa a prova.
:::

O teorema tira o silêncio do terreno da opinião. **Calar só é concordar quando quem discorda fala mais do que quem concorda.** E quando $v$ é pequeno, os dois termos ficam perto de 1, e o silêncio não diz quase nada em direção nenhuma.

Ele também explica as duas tradições da tabela da primeira parte. A Apache pode tratar silêncio como consentimento porque fala com colaboradores que acompanham a lista, em um lugar em que discordar é esperado. A regra dela vem com uma condição: quem propôs precisa estar pronto para ouvir se alguém se opuser [@apache]. O IETF pergunta de outro modo. Em vez de "todos concordam?", sugere "alguém não consegue conviver com isto?" [@rfc7282, seção 2]. É um jeito de aumentar $d$: a pergunta procura quem discorda.

O direito brasileiro escolheu um meio-termo parecido. No Código Civil, o silêncio vale como concordância **quando as circunstâncias ou os usos o autorizam** e a lei não exige declaração expressa [@codigocivil, art. 111]. Sem um costume combinado, calar não é assinar.

Na segunda-feira, isso vira uma linha no topo do RFC. Escolha uma e escreva:

- "Quem não responder até 14 de maio está de acordo." Use com quem você sabe que leu.
- "Preciso de um sim ou de um não de cada loja." Use quando a falta de resposta não informa.
- "Silêncio não conta como acordo. Vou ligar para quem não responder." Use com quem tem menos tempo ou menos poder.

## Uma semana com lembrete ganha de um mês sem
O experimento da Nova Zelândia mostrou que a atenção cai depressa. Um modelo pequeno diz o que fazer com isso. A pessoa recebe o RFC e, no primeiro dia, responde com chance de 10%. A cada dia a atenção cai para três quartos da do dia anterior. Um lembrete devolve a atenção ao começo. Os números são inventados.

```python rodar
def responde(dias, aviso=None, chance=0.10, resta=0.75):
    falta, atencao = 1.0, 1.0
    for dia in range(1, dias + 1):
        if dia == aviso:
            atencao = 1.0
        falta *= 1 - chance * atencao
        atencao *= resta
    return 1 - falta


print(f" 7 dias, sem aviso        {responde(7):4.0%}")
print(f"14 dias, sem aviso        {responde(14):4.0%}")
print(f"45 dias, sem aviso        {responde(45):4.0%}")
print(f" 7 dias, aviso no dia 5   {responde(7, 5):4.0%}")
print(f"14 dias, aviso no dia 11  {responde(14, 11):4.0%}")
```

Passar de 7 para 45 dias rende 4 pontos. Um lembrete no quinto dia rende 11. **O tempo a mais compra pouco; a segunda mensagem compra muito.**

::: teorema Prazo infinito não garante resposta
Se a chance de responder no dia $t$ é $p\,r^{t-1}$, com $0 < p < 1$ e $0 < r < 1$, então a chance de responder algum dia, por maior que seja o prazo, não passa de $p/(1-r)$.
:::

::: demonstracao
A chance de responder em algum dos dias é no máximo a soma das chances de cada dia, porque a chance de uma união não supera a soma. A soma $p + pr + pr^2 + \cdots$ é geométrica e vale $p/(1-r)$. Um prazo finito soma menos termos, todos positivos, e fica abaixo do mesmo valor.
:::

Com $p = 0{,}10$ e $r = 0{,}75$, o teto é 40%. O modelo chega a 34% e para. Quem precisa de mais do que isso tem de mexer em $p$, com uma pergunta mais direta, ou em $r$, com um lembrete.

A lei das agências pede no mínimo 45 dias [@lei13848, art. 9º, § 2º]. A conta acima não diz que a lei errou. Quem responde a uma consulta pública às vezes precisa contratar um estudo, reunir associados e escrever dez páginas. O modelo vale para respostas de cinco minutos. **O prazo deve caber no trabalho que a resposta dá**, e não no quanto o assunto é importante para você.

::: limite O que o modelo deixa de fora
Pessoas marcam a data na agenda, respondem no último dia e conversam entre si. No experimento, houve um pequeno aumento de respostas perto do fim do prazo de um mês [@knowles2021, p. 16]. O programa ignora tudo isso. Ele serve para comparar "mais dias" com "mais um aviso".
:::

## Cedo demais mata a proposta, tarde demais mata o comentário
Quando abrir o RFC? Há um estudo brasileiro que olhou para isso com paciência. Leandro Carneiro analisou mais de vinte anos de consultas públicas da Anatel, a agência das telecomunicações, comparando o texto que foi para consulta com o texto aprovado no fim. São 1.436 consultas e 77.301 contribuições [@carneiro2024, p. 121 e 122].

Ele encontrou uma tensão que qualquer equipe reconhece.

**Aberta cedo**, a proposta imatura corre o risco de morrer. Muitas das consultas arquivadas traziam textos ainda crus ou uma mudança brusca de rumo, usadas como teste de uma ideia [@carneiro2024, p. 189]. A média anual de consultas que não deram em nada foi de 10,3% entre 1999 e 2013 e de 1,5% entre 2014 e 2020 [@carneiro2024, p. 141].

**Aberta tarde**, a proposta madura quase não muda. A cada rodada de debate, há mais esforço acumulado e fica mais caro voltar atrás. Com o passar dos anos, o texto aprovado foi ficando mais parecido com o texto que tinha ido para consulta [@carneiro2024, p. 189].

A agência respondeu à tensão criando uma etapa anterior: a **tomada de subsídios**, em que se pergunta sobre o problema antes de existir uma minuta. É a primeira linha da tabela de documentos desta aula. O autor registra o preço: duas rodadas demoram mais, e a segunda encontra um texto mais resistente [@carneiro2024, p. 145].

```svg alt="Uma régua de cru a pronto. À esquerda, perguntas sem proposta. No meio, o RFC com proposta e dúvidas. À direita, o comunicado. Uma faixa verde marca o meio como lugar do RFC" legenda="Quanto mais à direita, mais caro mudar o texto. Antes da faixa verde, pergunte sobre o problema. Depois dela, avise. O RFC mora no meio, onde já há o que discutir e ainda dá para mudar."
<svg viewBox="0 0 400 208" font-family="system-ui"><rect width="400" height="208" fill="#0f1419"/><rect x="136" y="20" width="128" height="146" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="70" y="50" font-size="18" fill="#6aaeff" text-anchor="middle" font-weight="700">pergunte</text><text x="70" y="78" font-size="15" fill="#e6edf3" text-anchor="middle">sem proposta</text><text x="70" y="98" font-size="15" fill="#e6edf3" text-anchor="middle">pode morrer</text><circle cx="70" cy="136" r="9" fill="#6aaeff"/><text x="200" y="50" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">RFC</text><text x="200" y="78" font-size="15" fill="#e6edf3" text-anchor="middle">há proposta</text><text x="200" y="98" font-size="15" fill="#e6edf3" text-anchor="middle">e dúvidas</text><circle cx="200" cy="136" r="9" fill="#34d399"/><text x="330" y="50" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">avise</text><text x="330" y="78" font-size="15" fill="#e6edf3" text-anchor="middle">está pronto</text><text x="330" y="98" font-size="15" fill="#e6edf3" text-anchor="middle">não muda mais</text><circle cx="330" cy="136" r="9" fill="#fb8b8b"/><path d="M20 136H376" stroke="#a9b7c6" stroke-width="3"/><path d="M388 136l-13 -7v14z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M20 136H376"/></circle><text x="20" y="192" font-size="15" fill="#a9b7c6" text-anchor="start">cru</text><text x="380" y="192" font-size="15" fill="#a9b7c6" text-anchor="end">pronto</text><text x="200" y="192" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">ainda dá para mudar</text></svg>
```

Daí sai um teste de duas perguntas, que é da aula. **Já tenho uma proposta que alguém consiga recusar?** Se não, mande um pedido de informação. **Existe um comentário que me faria mudar?** Se não, mande um comunicado. Quando as duas respostas são sim, é hora do RFC.

::: limite O que uma agência não prova
A melhora depois de 2013 coincide com uma grande reorganização interna, e o próprio autor discute as duas causas [@carneiro2024, p. 141-142]. O estudo compara textos por programa de computador, e a semelhança de palavras não é igual à semelhança de sentido. A passagem da agência para a sua equipe é da aula.
:::

## Quantos papéis a escolha merece
Os três documentos custam dias. A primeira passada disse para usá-los quando a escolha é cara de desfazer. Dá para ser mais exato com quatro números, que você estima em um minuto:

- $h$, a chance de existir um problema que você não vê e alguém de fora vê;
- $a$, a chance de esse alguém falar, se você perguntar;
- $D$, o custo de descobrir o problema depois;
- $C$, o custo de perguntar, somando a escrita, a leitura de todos e a espera.

Perguntar compensa quando $h \cdot a \cdot D > C$. A tabela usa horas de trabalho e números inventados.

| Escolha | $h$ | $a$ | $D$ | Ganho esperado | $C$ | O que fazer |
|---|---|---|---|---|---|---|
| Formato único para seis lojas | 50% | 60% | 200 | 60 | 25 | RFC, memorando e registro |
| Trocar o fornecedor de embalagem | 30% | 60% | 60 | 11 | 25 | Memorando e registro |
| Nome dos arquivos de uma equipe | 20% | 80% | 5 | 1 | 8 | Registro de duas linhas |
| Formato único, com a loja calada por medo | 50% | 10% | 200 | 10 | 25 | Conserte o medo antes |

A última linha é a que ensina. O problema tem o mesmo tamanho da primeira, e o RFC deixa de valer a pena porque **ninguém vai falar**. A conclusão não é decidir sozinho. É trocar o canal: ligar, visitar a loja às 5h, pedir a alguém de confiança.

A conta esquece o que não cabe em horas. Uma pessoa afetada tem motivo para ser ouvida mesmo que não acrescente informação. O tribunal que examinou o caso de Londres, contado em "Quebre de propósito", separa as duas razões: a consulta melhora a decisão e evita o sentimento de injustiça de quem vai sofrê-la [@moseley2014, § 24]. A fórmula só enxerga a primeira.

## Duas semanas, dia a dia
O calendário é sugestão da aula. Ele junta o prazo curto, o lembrete, a tendência anunciada e a tabela de respostas.

| Dia | O que acontece | Quem faz |
|---|---|---|
| 1 | O RFC sai com estado, motivo, opções deixadas de lado, dúvidas e data | Quem escreve |
| 1 | Uma pergunta particular a cada pessoa que sabe algo só dela | Quem escreve |
| 2 a 4 | Respostas chegam **só para quem escreve**, para ninguém copiar ninguém | Quem comenta |
| 5 | Todas são publicadas juntas. Segue o lembrete | Quem escreve |
| 5 a 8 | Conversa aberta sobre o que já está publicado | Todos |
| 9 | Ligação para quem não respondeu | Quem escreve |
| 10 | "A tendência é esta. Quem vê motivo contra?" | Quem escreve |
| 13 | Memorando para quem decide, com a objeção sem solução | Quem escreve |
| 15 | Decisão, registro e tabela de respostas saem **no mesmo dia** | Quem decide e quem escreve |

São cerca de três horas de escrita para quem propõe e meia hora para cada pessoa que comenta. Se isso parecer muito, volte à tabela anterior: talvez a escolha peça só um registro.

## O que acontece com mil propostas de verdade
A linguagem de programação Go recebe propostas em público e guarda todas. Masanari Kondo e colegas estudaram 1.091 delas. No momento da coleta, 448 tinham sido recusadas e 337 aceitas; as demais esperavam ou estavam em discussão [@kondo2025, p. 1 e 3].

Três números ajudam a calibrar a sua expectativa.

- **Recusar é normal.** Houve mais recusas do que aceites. Um processo em que tudo passa está decidindo em outro lugar.
- **Um mês é o meio.** Metade das recusas saiu em até 31 dias, e metade dos aceites, em até 37. Um quarto levou mais de três meses [@kondo2025, p. 4].
- **O impasse é raro.** "Não houve consenso" explicou 5,8% das recusas. As razões mais comuns foram proposta inviável, com 22,8%, e proposta superada por outra ou parada, com 18,1%. Outras 10,3% já tinham alternativa, e 8,7% eram repetidas [@kondo2025, p. 5].

O último item é um elogio ao arquivo. Quase uma em cada cinco recusas aconteceu porque a resposta **já existia** em algum lugar. O documento do processo põe entre os seus objetivos tornar as propostas antigas fáceis de achar, para não repetir trabalho [@goproposta].

O processo do Go tem ainda uma peça que vale copiar. Antes da decisão, o grupo muda o estado para "provável aceite" ou "provável recusa" e avisa. Começa então uma semana para alguém trazer algo novo. Se nada muda, a decisão sai [@goproposta]. A pessoa que ia discordar descobre a tendência **enquanto ainda pode falar**. É a mesma ideia do aviso de fim de acordo que a aula [aula:expectativa2] encontrou no Banco Central.

Para Saulo, caberia assim em 14 de maio: "Os comentários acabaram. A tendência é adotar o formato, com um campo novo para encomenda de festa. Quem vê um motivo para não fazer isso, me diga até dia 18".

# linhas
## Quatro condições para um pedido de comentários ser de verdade
Em 1985, um advogado inglês defendeu diante de um juiz que uma consulta só tem conteúdo se cumprir quatro condições. O caso era o fechamento de duas escolas. O juiz aceitou. Vinte e nove anos depois, a Suprema Corte do Reino Unido endossou as quatro, com a observação de que é difícil ver como melhorar qualquer uma delas [@moseley2014, § 25].

São quatro linhas, e servem de régua para as três do RFC de Saulo.

| Condição | O que ela protege | No RFC das padarias |
|---|---|---|
| A proposta ainda está em formação | Falar antes de estar resolvido | "Proposta", e não "a partir de junho será assim" |
| Há motivo suficiente para responder com inteligência | Entender o que está em jogo | O motivo e o que foi deixado de lado: **faltam** |
| O tempo é adequado | Conseguir responder | 14 de maio, para lojas que abrem às 4h |
| As respostas são levadas em conta com seriedade | Não falar para as paredes | A lista de respostas: **falta** |

O texto recebido na primeira passada tinha proposta, dúvidas e data. Passa na primeira condição e talvez na terceira. As outras duas dependem de linhas que ele não tem: **por que isto, e não outra coisa** e **o que farei com o que você disser**.

O tribunal acrescentou duas observações que valem para qualquer equipe. O nível de detalhe depende de quem é consultado: uma prefeitura entende um texto mais seco do que moradores em dificuldade econômica. E a exigência é maior quando se vai **tirar** algo que a pessoa já tem do que quando se vai deixar de dar algo novo [@moseley2014, § 26]. Marlene perde o jeito de pedir que conhece. Ela merece mais explicação do que alguém que vai ganhar uma tela.

## A primeira frase carrega o pedido
Cinco aberturas para o mesmo assunto. Leia só a primeira coluna e tente dizer o que o leitor faz.

| Abertura confusa | O que ela quer ser | Abertura refeita |
|---|---|---|
| "Segue material sobre pedidos." | Pedido de informação | "Quero entender como a sua loja recebe pedidos hoje. Três perguntas, até sexta." |
| "Compartilho proposta para alinhamento." | RFC | "Isto ainda pode mudar. Preciso das suas objeções até 14 de maio, em especial sobre encomendas." |
| "Conforme conversado, segue para ciência." | Memorando | "Peço que você aprove até dia 20 o formato único de pedido. Custa 40 horas de trabalho." |
| "Gostaríamos de contar com a colaboração de todos." | Comunicado | "Está decidido: a partir de 1º de junho os pedidos chegam no formato único. O que muda para você está abaixo." |
| "Ata da definição sobre pedidos." | Registro | "Em 20 de maio decidimos usar um formato único, porque três formatos geravam erro de entrega." |

As aberturas da esquerda têm um ponto em comum: são **educadas e não pedem nada**. "Alinhamento", "ciência" e "colaboração" evitam o verbo. Quem lê precisa adivinhar, e adivinhar dá trabalho e risco.

As da direita dizem três coisas: o estado, o pedido e a data. O comunicado parece mais seco. É também o mais respeitoso dos cinco, porque não finge uma escolha que não existe.

## Responda a cada comentário em uma tabela pública
A quarta condição pede que as respostas sejam consideradas com seriedade. Como alguém de fora sabe que foram? A lei das agências criou uma prova visível: a posição sobre as contribuições é publicada [@lei13848, art. 9º, § 5º]. Uma equipe pode fazer o mesmo com cinco colunas.

| Quem | O que disse | Resposta | Motivo | Onde mudou |
|---|---|---|---|---|
| Loja 2, balcão | Não cabe encomenda de festa | Aceita | É um terço dos pedidos de sábado | Campo "data do evento" |
| Marlene, lojas 3 e 4 | Converte os pedidos antigos, se alguém mostrar uma vez | Aceita | Resolve a dúvida 1 | Seção "conversão" |
| Gil, loja 2 | Já não estava decidido? | Explicada | A primeira versão dizia que sim. Foi erro meu | Aviso no topo |
| Ivone, loja 1 | Já começou a mudar | Explicada | Pode manter; o formato final sai dia 20 | Nenhum lugar |
| Loja 6 | Encomenda da madrugada fecha antes do sistema abrir | Aceita em parte | O horário do sistema não muda agora; o papel vale até as 6h | Seção "exceções" |
| Loja 4, caixa | Queria usar a planilha antiga | Recusada | Saiu no registro 3, por erro de versão | Nenhum lugar |

Quatro respostas bastam para quase tudo: **aceita**, **aceita em parte**, **recusada** e **explicada**. Cada uma leva um motivo. A coluna "onde mudou" impede a resposta mais covarde, "obrigada, vamos considerar".

A regra do IETF ajuda na linha mais difícil, a da recusa. Um problema levantado precisa ser **tratado**, e tratar não obriga a acomodar. O grupo pode reconhecer que a falha existe, concluir que consertá-la não vale o preço e seguir. O que não pode é seguir sem ter respondido [@rfc7282, seção 3]. A mesma norma avisa que "esqueçam, façam o que quiserem" não é acordo: a pessoa desistiu, e a objeção continua sem resposta [@rfc7282, seção 2].

## A folha de quem comenta
Metade do trabalho é de quem lê, e ninguém ensina essa metade. Um comentário útil diz de que tipo ele é, porque cada tipo pede uma resposta diferente.

| Tipo | Exemplo | O que o autor deve fazer |
|---|---|---|
| Fato que faltava | "Fechamos o caixa às 20h, e a encomenda chega às 21h" | Corrigir o texto |
| Objeção com motivo | "Isso dobra o trabalho da madrugada, porque o papel será digitado depois" | Mudar, ou explicar por que não |
| Preferência | "Eu gostava mais da planilha" | Registrar; não precisa mudar |
| Pergunta | "Quem me ensina a usar?" | Responder no texto, para todos |
| Apoio | "Na minha loja resolve" | Agradecer, e perguntar se há um porém |

Três hábitos ajudam quem comenta.

1. **Diga se dá para conviver.** "Não gosto, mas funciona aqui" e "não consigo operar assim" soam parecidos em um texto e pedem coisas opostas. A pergunta do IETF, sobre o que alguém não consegue aceitar, serve também a quem escreve o comentário [@rfc7282, seção 2].
2. **Traga o caso, e não a regra.** "Sábado passado, às 5h10, a dona Cida encomendou dois bolos" vale mais do que "o processo é inadequado".
3. **Fale do que só você vê.** Dizer o que os outros já disseram soma uma voz, e a vigésima voz ensina pouco.

Quem propõe pode mandar a tabela junto com o RFC. Ela diminui a hesitação que a nota de 1969 já temia: quem tem um fato pequeno descobre que fato pequeno conta.

## Quanto o texto pode mudar antes de precisar perguntar de novo
Os comentários funcionaram e a proposta mudou. As padarias opinaram sobre um texto e vão receber outro. É preciso reabrir?

Reabrir sempre nunca termina. Não reabrir nunca permite trocar tudo depois que as pessoas saíram da sala. Uma regra em três perguntas, que é da aula:

1. **Alguém que ficou calado teria falado, se tivesse visto esta versão?** O papel até as 6h só afeta a loja que o pediu. Não reabra; avise.
2. **A mudança tira algo de alguém que a versão anterior preservava?** Se o novo texto acaba com a entrega aos domingos, reabra para quem entrega aos domingos.
3. **O motivo mudou?** Se a proposta era para reduzir erro e agora é para reduzir custo, é outra proposta.

Quando uma resposta é "sim", reabra **só para a parte nova e só para quem ela atinge**, com prazo curto. Quando as três são "não", mande a versão final com a lista do que mudou.

A Suprema Corte britânica decidiu um ponto vizinho no mesmo caso. Durante a consulta, o governo central anunciou uma verba que mudava um pouco as contas, a menos de cinco semanas do fim. A prefeitura não avisou os moradores. O tribunal considerou que ela não era obrigada a reabrir por isso, porque a novidade não acrescentava uma possibilidade substancialmente diferente das que já deveriam estar no texto [@moseley2014, § 32]. A pergunta do tribunal é boa para um RFC: **a novidade abre um caminho que ninguém tinha visto, ou muda o preço de um caminho conhecido?**

## O que passa de um papel para o outro
Os três documentos contam a mesma escolha em momentos diferentes, e a tentação é copiar. Cada passagem deixa algo para trás e exige algo novo.

| Passagem | Leve | Deixe para trás | Acrescente |
|---|---|---|---|
| RFC para memorando | A proposta final, a objeção mais forte sem solução, quem não foi ouvido | A conversa, os comentários aceitos | Recomendação, preço e prazo da decisão |
| Memorando para registro | A escolha, o motivo, a opção recusada | A argumentação para convencer | Data, quem decidiu, consequência aceita, quando rever |
| Registro para o próximo RFC | O motivo antigo, com data | A certeza de que ele ainda vale | O que mudou desde então |

A célula mais importante está na primeira linha: **a objeção mais forte sem solução**. É o que quem decide mais precisa saber e o que quem escreve menos quer contar. Um memorando que diz "as padarias foram consultadas" esconde a informação que a consulta custou duas semanas para produzir.

A segunda célula que costuma faltar é "quem não foi ouvido". A loja que não atendeu o telefone precisa aparecer no texto que vai para a direção. Quem decide pode achar que não importa. Só não pode ficar sem saber.

## Os três textos, inteiros
O caso é fictício e os números são inventados. Note como o tamanho cai e o verbo muda.

::: exemplo RFC, versão 2, de 5 de maio
**Estado: aberto. Ainda pode mudar. Comentários até 14 de maio.**

**Proposta.** Um formato único de pedido para as seis padarias, dentro do sistema do caixa.

**Por que agora.** O registro 9 mandou usar o sistema do caixa, e cada loja o preenche de um jeito. Hoje são três formatos. Em abril, 23 entregas saíram erradas, e 15 delas vieram de pedidos copiados de um formato para outro.

**O que deixamos de lado.** Ficar como está: o erro continua. Planilha única: já tentamos, e saiu no registro 3 porque cada loja usava uma versão. Contratar uma pessoa para copiar: custa mais do que os erros.

**Dúvidas.** Quem converte os pedidos antigos? O que falta no formato para a sua loja? O que acontece com encomendas feitas fora do horário?

**O que farei com a sua resposta.** Publico todas nesta página até dia 16, com o que mudou e o que não mudou, e por quê. Silêncio não conta como acordo: ligo para quem não responder.

**Quem decide.** Dora, da direção, até 20 de maio.
:::

::: exemplo Memorando, de 17 de maio
**Para Dora. Peço a sua decisão até 20 de maio.**

Recomendo adotar o formato único a partir de 1º de junho. Custa 40 horas de trabalho, a maior parte para converter pedidos antigos. Se ele evitar os erros de cópia, são cerca de 15 entregas erradas a menos por mês.

**A objeção que não resolvi.** Duas lojas recebem encomendas antes de o sistema abrir. Proponho aceitar papel até as 6h, o que mantém uma parte do problema.

**Quem não foi ouvido.** A loja 5. Liguei duas vezes e ninguém atendeu. Ela também abre às 4h.

**Se você disser não**, seguimos como hoje e volto em agosto com a contagem de erros.
:::

::: exemplo Registro 10, de 20 de maio
**Estado: em vigor. Substitui o registro 9.**

**Contexto.** O registro 9 escolheu o sistema do caixa sem fixar o formato, e surgiram três. 15 das 23 entregas erradas de abril vieram de cópia entre eles.

**Decisão.** Formato único, no sistema do caixa, a partir de 1º de junho. Papel aceito até as 6h.

**Recusado.** Planilha única, pelo motivo do registro 3. Ficar como está.

**Consequências.** 40 horas de conversão. O pedido em papel continua sendo copiado à mão.

**Rever se** as entregas erradas por cópia passarem de 5 em um mês, ou se o sistema passar a abrir às 4h. Decidido por Dora. Discussão no RFC de 5 de maio.
:::

O registro tem menos da metade do tamanho do RFC. Em troca, tem duas linhas que nenhum dos outros tinha: o que ele substitui e o que o faria mudar.

## Os dois textos que faltavam: antes da proposta e depois da decisão
A sequência completa tem cinco papéis, e o primeiro e o último costumam ser esquecidos.

::: exemplo Pedido de informação, de 22 de abril
**Estado: ainda não há proposta.** Quero entender por que 23 entregas saíram erradas neste mês. Três perguntas, cinco minutos, até sexta.

1. Conte o último pedido que deu errado na sua loja. O que aconteceu, passo a passo?
2. Em que horário os pedidos chegam, e por onde?
3. O que eu deveria perguntar e não perguntei?

Não decidi nada. Se daí sair uma proposta, você a recebe para comentar.
:::

A pergunta 1 pede um caso, e não uma opinião. A pergunta 3 é a mais curta e a que mais rende: foi assim que apareceria a encomenda da madrugada, três semanas antes. E a última frase separa este papel do seguinte, para ninguém achar que o assunto já anda sozinho.

::: exemplo Comunicado, de 20 de maio
**Estado: decidido.** A partir de 1º de junho, os pedidos chegam no formato único, no sistema do caixa.

**O que muda para você.** Um campo novo para a data do evento. Pedidos antigos serão convertidos até 28 de maio pela Marlene e por mim.

**O que não muda.** Pedido em papel continua valendo até as 6h.

**Por quê.** Quinze das 23 entregas erradas de abril vieram de cópia entre formatos. A discussão e as respostas a cada comentário estão no RFC de 5 de maio.

**Se der errado na sua loja**, me ligue no mesmo dia. Em 1º de julho publico a contagem de erros.
:::

O comunicado não pede opinião, e mesmo assim dá à pessoa duas coisas: um canal para o problema e uma data em que o resultado será mostrado. **Assumir que está decidido não é o mesmo que fechar os ouvidos.**

## Quando reabrir uma decisão registrada
A primeira passada terminou com alguém querendo voltar à planilha. A resposta foi: se o motivo não existe mais, escreva um RFC. A regra tem uma formulação clássica. John Ousterhout, professor que fundou duas empresas, propõe não reconsiderar uma decisão **a menos que haja informação nova importante**. Sem ela, a nova discussão deve chegar ao mesmo lugar e gastar o tempo de todo mundo [@ousterhout]. O processo do Go adota a mesma regra para propostas já decididas [@goproposta].

Ele insiste também no outro lado. Decisões feitas com pouca informação às vezes saem erradas, e a que ninguém corrige pode ser catastrófica [@ousterhout]. A regra não protege a decisão. Protege o motivo.

O que acontece com quem volta sem novidade? Entre as propostas recusadas do Go, 14,7% reapareceram. Das que reapareceram, mais da metade foi recusada outra vez, e cerca de um quarto foi aceita [@kondo2025, p. 4]. Voltar vale a pena para uma em cada quatro. A pesquisa não separou quem trouxe informação nova. Seria a primeira coisa a conferir.

Por isso o "rever se" do registro 10 tem número e fato. Ele diz de antemão **que informação reabre a conversa**. Quem quiser a planilha de volta sabe o que precisa mostrar.

# quebre
## A consulta que escondeu a escolha
Em 2012, o governo britânico passou às prefeituras a tarefa de criar o próprio desconto de imposto local para famílias pobres, e cortou em cerca de 10% o dinheiro que pagava por ele. Haringey, em Londres, propôs repassar a conta a quem recebia o desconto. A lei mandava consultar os interessados antes.

A prefeitura fez muita coisa certa. Entregou o documento em mão nas 36 mil casas que recebiam o benefício. Pôs um questionário e um envelope já pago. Deu de 29 de agosto a 19 de novembro. O folheto dizia: "seja ouvido, dê a sua opinião" [@moseley2014, § 10, 12, 16 e 17].

O problema estava em duas palavras da carta: **"isso significa"**. O governo cortou o dinheiro, e isso significa que o seu desconto vai diminuir. Não significava. A prefeitura podia aumentar o imposto, cortar serviços ou usar as reservas. Um relatório interno mencionava a saída de absorver o corte e a recusava. O documento da consulta não dizia que existiam outras saídas, nem por que tinham sido deixadas de lado [@moseley2014, § 9, 17 e 19].

As perguntas do questionário seguiam a mesma linha. Perguntavam **como** dividir a perda entre os pobres, e não **se** a perda deveria ficar com eles [@moseley2014, § 21].

Voltaram 1.251 questionários e 36 cartas e mensagens. Na primeira pergunta, 43% concordaram e 44% discordaram. Algumas pessoas sugeriram as saídas escondidas: ao menos dez falaram em cortar serviços e ao menos onze em aumentar o imposto [@moseley2014, § 22]. Um militante contra a pobreza escreveu perguntando por que não absorver o corte, como outras cidades faziam. A resposta da prefeitura foi perguntar que grupo ele queria proteger, e com o dinheiro de quem [@moseley2014, § 22].

Em 2014, a Suprema Corte considerou a consulta ilegal, por unanimidade. A justiça pedia uma referência breve às outras saídas e ao motivo de cada recusa. Birmingham, com uma proposta parecida, tinha feito isso em poucas linhas, e o tribunal citou o texto dela como justo [@moseley2014, § 29 a 31].

O que se leva para qualquer RFC:

- **Procure o "isso significa" do seu texto.** Quase sempre há uma escolha sua escondida ali. "O fornecedor encerrou o suporte, o que significa que vamos migrar em junho" pula três perguntas.
- **Um prazo longo e uma entrega em mão não consertam uma pergunta estreita.** Das quatro condições, falhou a segunda, e foi o suficiente.
- **Conte o que recusou, em uma linha por opção.** O custo é pequeno. O tribunal disse isso com todas as letras: não teria sido oneroso [@moseley2014, § 30].

```svg alt="Dois caminhos a partir do corte de verba. No folheto, uma seta só leva à perda do desconto. Nas saídas que o tribunal listou, quatro setas: reduzir o desconto, aumentar o imposto, cortar serviços e usar reservas" legenda="À esquerda, o que os moradores leram. À direita, as saídas que o tribunal listou. As caixas tracejadas são as saídas que ficaram fora da carta."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="100" y="24" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">na carta</text><text x="300" y="24" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">o que existia</text><rect x="16" y="38" width="168" height="36" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="100" y="61" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">corte de verba</text><rect x="216" y="38" width="168" height="36" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="300" y="61" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">corte de verba</text><path d="M100 74V116" stroke="#a9b7c6" stroke-width="3"/><path d="M100 126l-7 -12h14z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M100 74V120"/></circle><text x="110" y="102" font-size="15" fill="#fb8b8b" text-anchor="start">"significa"</text><rect x="16" y="128" width="168" height="36" rx="6" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="100" y="151" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">menos desconto</text><path d="M222 74V246" stroke="#a9b7c6" stroke-width="2.5"/><path d="M222 108H232" stroke="#a9b7c6" stroke-width="2.5"/><rect x="232" y="90" width="152" height="36" rx="6" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="308" y="113" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">menos desconto</text><path d="M222 154H232" stroke="#a9b7c6" stroke-width="2.5"/><rect x="232" y="136" width="152" height="36" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="308" y="159" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">mais imposto</text><path d="M222 200H232" stroke="#a9b7c6" stroke-width="2.5"/><rect x="232" y="182" width="152" height="36" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="308" y="205" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">cortar serviços</text><path d="M222 246H232" stroke="#a9b7c6" stroke-width="2.5"/><rect x="232" y="228" width="152" height="36" rx="6" fill="#173a30" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="308" y="251" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">usar reservas</text></svg>
```

::: limite O que o caso não prova
O tribunal julgou se a consulta foi legal, e não se a decisão era boa. Também recusou mandar repetir a consulta dois anos depois [@moseley2014, § 33]. Um dos juízes ressalvou que não existe um dever geral de consultar, e que as exigências mudam com a lei e o contexto [@moseley2014, § 35 e 36]. Uma empresa privada não está sob essa regra. Usamos o caso como régua de honestidade, e não como norma.
:::

## Muitos comentários iguais pesam pouco, e isso é defensável
Se comentário fosse voto, bastaria organizar uma campanha. Steven Balla e colegas examinaram o que aconteceu com mais de mil campanhas de mensagens iguais enviadas à agência ambiental dos Estados Unidos entre 2012 e 2016 [@balla].

A agência respondia: 81% das campanhas analisadas em detalhe aparecem nos documentos de resposta, quase o mesmo que os 79% dos comentários de organizações. Mudava pouco. Medindo em quantos pontos a regra final se moveu na direção pedida, a média foi de 0,42 para as organizações e 0,26 para as campanhas, uma diferença que não se manteve em todas as contas do estudo [@balla, p. 13-15 do texto para discussão]. E o **tamanho** da campanha não fez diferença nenhuma: mil ou cem mil mensagens tiveram a mesma sorte [@balla, p. 17].

A explicação dos autores é que as campanhas trazem sentimento e pouca informação técnica ou jurídica nova [@balla, p. 19]. Há duas leituras, e as duas merecem espaço.

**A favor da agência.** Dez mil pessoas que mandam a mesma frase trazem um fato: muita gente se importa. O fato não diz se o limite de emissão deveria ser 5 ou 7.

**Contra ela.** Se só conta o que vem em linguagem técnica, só é ouvido quem pode pagar por ela. O Brasil tem números sobre isso. Na agência dos seguros, entre 2019 e 2023, foram aceitas 37% das contribuições de empresas reguladas e 18,3% das de pessoas interessadas [@mdic2025, p. 84]. O mesmo relatório cita uma pesquisa sobre a Anatel em que contribuições escritas com vocabulário parecido com o da própria agência tinham mais chance de serem aceitas [@mdic2025, p. 83].

O segundo achado incomoda mais do que o primeiro. **A forma de escrever funciona como crachá.** No RFC das padarias, "o turno da madrugada não consegue" vale tanto quanto "há incompatibilidade de janela operacional". Quem recebe precisa traduzir o que chegou, em vez de esperar que chegue traduzido.

## Dezoito milhões de comentários que ninguém fez
Em 2017, a agência de comunicações dos Estados Unidos propôs revogar as regras de neutralidade da rede e abriu a proposta a comentários. Chegaram mais de 22 milhões. Uma investigação da procuradoria do estado de Nova York concluiu que quase **18 milhões eram falsos** [@nyag2021, p. 3].

Os falsos vinham dos dois lados. Empresas de banda larga pagaram 4,2 milhões de dólares por uma campanha a favor da revogação. As contratadas usaram nomes e endereços de pessoas que nunca tinham sido perguntadas, em mais de 8,5 milhões de mensagens. A procuradoria não encontrou prova de que as empresas soubessem da fraude, e disse que elas ignoraram sinais de alerta. Do outro lado, um estudante de 19 anos enviou sozinho mais de 7,7 milhões, com identidades geradas por um programa [@nyag2021, p. 4 a 6].

O objetivo da campanha paga está escrito em um documento interno: dar **cobertura** à decisão [@nyag2021, p. 4]. É uma frase para guardar. Um processo que conta comentários cria um mercado de comentários. Um processo que responde a motivos dá pouco lucro a quem fabrica nomes, porque mil cópias de um motivo recebem uma resposta.

Na sua equipe ninguém vai comprar oito milhões de nomes. A versão pequena existe: três colegas combinados que escrevem "concordo" na primeira hora. A defesa é a mesma. Leia motivos, e não placares.

## Responder virou lei, e a rotina mudou
O que faz uma organização responder a quem comentou? Boa vontade explica uma parte. Carneiro contou: das 77.301 contribuições recebidas pela Anatel no período que estudou, 47,6% tiveram resposta. A lei que obriga a responder é de 2019, e as consultas analisadas começam vinte anos antes [@carneiro2024, p. 121 e 122]. A resposta variava muito conforme a área: em algumas unidades, menos de 15% [@carneiro2024, p. 124].

No setor elétrico, Marcos Tomazini examinou 1.077 audiências e consultas da Aneel. Entre as 189 consultas, 71 não tiveram nem análise das contribuições nem norma publicada: 37,6%. Entre as 888 audiências, a proporção foi de 9,5% [@tomazini2021, p. 53].

Um diagnóstico encomendado pelo governo federal e pelo BID ouviu quem trabalha nas agências. Um servidor da Anatel contou que o sistema sempre teve um campo para responder, e que muitas consultas acabavam sem resposta porque não havia obrigação. Quando veio a lei, responder entrou em uma **lista de verificação** que se percorre toda vez que uma norma é aprovada [@mdic2025, p. 24].

A lição é modesta e boa para uma equipe. O campo existia e ninguém o preenchia. O que mudou foi um passo com data, ligado a um evento que já acontecia. Se você quer respostas aos comentários, ponha "publicar a tabela de respostas" na mesma lista de "anunciar a decisão", e não em um lembrete solto.

::: limite Números que contam atos, e não qualidade
Uma resposta de uma linha conta como resposta. Os três trabalhos medem se houve retorno, e não se ele foi bom. A dissertação sobre a Aneel usa dados da própria agência, e o que ela chama de falta de análise pode incluir processos que ainda corriam.
:::

## Quando a decisão grande não passa pelo papel
O erro contrário ao documento demais é a decisão que ninguém escreveu. Em 2004, uma comissão britânica examinou o uso de informações de inteligência antes da guerra do Iraque. Uma das suas conclusões tratou do modo de decidir: a **informalidade** e o caráter restrito dos procedimentos arriscavam diminuir o espaço para um julgamento político coletivo e informado. O risco era maior, dizia, em um assunto em que os fatos são difíceis de obter [@reinounido2005, p. 10 e 11].

A resposta do governo é quase uma aula de documentos. Em casos futuros, um grupo pequeno assim funcionaria como comitê formal. E a função da secretaria inclui preparar **papéis e atas**, garantir que as opiniões de quem deve opinar sejam consideradas e que as discussões sejam registradas e distribuídas a quem precisa agir [@reinounido2005, p. 11].

Repare em quando o papel faz falta. Se os fatos são claros, uma conversa resolve. Quando são incertos, o texto obriga a separar o que se sabe do que se supõe, e dá a alguém fora da sala a chance de dizer "isto não está certo". Quanto mais incerta a decisão, mais ela precisa de um documento, e mais gente dirá que não há tempo.

::: limite A leitura vem de um lado
Lemos a conclusão da comissão dentro do documento em que o governo responde a ela, e não o relatório completo. O documento conta o que o governo prometeu, e não se cumpriu.
:::

## Seis jeitos de o processo virar enfeite
Os nomes são da aula.

- **O RFC de despedida.** O programa já está pronto, e o texto sai para cumprir a regra. Teste: se todos discordassem, algo mudaria?
- **O RFC eterno.** Sem data e sem dono, ele recebe comentários durante meses. Ninguém decide, e a versão que vale é a que alguém implementou.
- **O memorando em cópia.** Vai para onze pessoas, "para decisão". Cada uma acha que outra vai responder. Um memorando tem **uma** destinatária.
- **O registro de vitória.** Conta por que a escolha era evidente e não cita quem discordou. Daqui a um ano, quem discordou vai recontar a história de outro modo.
- **O pedágio.** Toda mudança exige os três papéis, da troca de banco de dados à cor do botão. As pessoas aprendem a não chamar as coisas de mudança.
- **A resposta de carimbo.** "Agradecemos a contribuição, que será considerada" em todas as linhas da tabela. É pior do que o silêncio, porque alguém gastou tempo para fingir.

O pedágio pede um contrapeso. O processo do Go lista casos que **dispensam** proposta, como mudanças internas que ninguém de fora enxerga [@goproposta]. Escreva a sua lista de dispensas antes de escrever o modelo.

## Quem o texto deixa do lado de fora
**Quem não tem hora para ler.** As duas lojas que abrem às 4h não são desinteressadas. O horário do pedido foi escolhido por quem trabalha das 9h às 18h.

**Quem escreve com dificuldade.** Um processo só por escrito mede a escrita junto com a ideia. Ofereça outro caminho, como uma ligação ou um áudio, e **transcreva** a resposta na tabela, com o nome, se a pessoa quiser.

**Quem lê em outra língua.** Quem chegou ao país há pouco, ou trabalha em uma filial de fora, responde menos e mais curto. Isso não mede o quanto se importa.

**Quem tem medo.** Discordar por escrito deixa rastro. Diga quem lê, por quanto tempo o texto fica guardado, e aceite objeção sem nome, entregue por outra pessoa.

**Quem nem está na lista.** O cliente que encomenda o bolo de festa não vai comentar o RFC das padarias. Alguém precisa escrever a linha dele. A aula [aula:audiencia] trata de quem fica fora da lista de envio.

## Uma máquina pode dizer que a sua proposta vai ser recusada
Kondo e colegas fizeram outra pergunta às propostas do Go: um modelo de linguagem consegue prever a recusa? Lendo a proposta e a discussão, ele chegou a uma medida de acerto de 0,88, em uma escala em que 1 é perfeito. Lendo só a proposta, antes de qualquer comentário, caiu para 0,67 [@kondo2025, p. 2].

Os autores veem ali uma ajuda para a triagem. Há um uso melhor e um pior. O melhor é antes de enviar: peça à máquina os motivos de recusa mais prováveis e responda a eles no texto. O pior é deixar que ela decida o que merece ser lido. O modelo aprendeu com o que **já foi recusado**. A proposta que muda o rumo de um projeto tende a se parecer com as que ele nunca aceitou.

A diferença entre 0,67 e 0,88 traz uma boa notícia para quem escreve RFC. O que mais ajuda a prever o fim é a conversa, e a conversa só existe se alguém perguntar.

# agora
## Exercícios, da primeira linha à demonstração
::: exercicio 1. Que documento é este?
Diga o estado da escolha e o que o leitor pode fazer. (a) "Informamos que o refeitório passa a fechar às 14h." (b) "Estamos tentando entender por que as entregas de segunda atrasam. O que você vê daí?" (c) "Proponho trocar a escala de plantão. Mudo o que for preciso até sexta." (d) "Escolhemos a escala de 12 horas porque a de 8 deixava a madrugada descoberta." (e) "Proponho a escala de 12 horas, que começa segunda. Sugestões são bem-vindas."
:::
::: solucao
(a) Decidida; comunicado. O leitor cumpre ou contesta. (b) Sem proposta; pedido de informação. Conta o que sabe. (c) Aberta; RFC. Pode mudar a proposta até sexta. (d) Em vigor; registro. Entende o motivo. (e) O impostor: a escolha está decidida, e o texto finge que está aberta. Conserte de um dos dois jeitos. Ou "começa segunda, e em um mês revemos com vocês", ou "proponho começar no dia 1º; objeções até quinta".
:::

::: exercicio 2. Reescreva a abertura
"Prezados, conforme alinhamento prévio, encaminho em anexo a proposta de revisão do processo de compras, para apreciação e eventuais considerações." O texto vai para quatro pessoas. Uma delas decide. As outras três usam o processo. O prazo real é dia 12.
:::
::: solucao
São dois textos. Para as três que usam: "O processo de compras ainda pode mudar. Preciso das suas objeções até dia 8, principalmente sobre compras urgentes". Para quem decide, depois do dia 8: "Peço que você aprove até dia 12 a revisão do processo de compras. Recomendo a opção de um só aprovador. Uma objeção ficou sem solução, na página 1". Critério: cada abertura precisa ter estado, verbo e data, e quem decide não pode receber o mesmo pedido de quem comenta.
:::

::: exercicio 3. O que este silêncio informa?
Você enviou um RFC a 12 pessoas e 5 não responderam. Antes, estimava que 30% discordariam. Entre as 5, a chance de terem visto é de 50%; quem discorda responde com chance de 60%, e quem concorda, com 40%. (a) Que chance de discordância você atribui a cada uma das 5? (b) E se a chance de terem visto fosse 100%? (c) O que vale mais a pena: melhorar a visibilidade ou ligar para as 5?
:::
::: solucao
(a) Quem discorda cala com chance $1 - 0{,}5 \times 0{,}6 = 0{,}70$. Quem concorda, com $1 - 0{,}5 \times 0{,}4 = 0{,}80$. A discordância depois do silêncio é $0{,}3 \times 0{,}70 / (0{,}3 \times 0{,}70 + 0{,}7 \times 0{,}80) = 0{,}21/0{,}77 = 27\%$. Quase nada mudou. (b) As chances de calar passam a 0,40 e 0,60: $0{,}12/(0{,}12 + 0{,}42) = 22\%$. Mesmo com todos lendo, o silêncio informa pouco, porque quem concorda também costuma calar. (c) Ligar. A visibilidade perfeita leva de 27% para 22%; uma ligação dá a resposta.
:::

::: exercicio 4. Ache o "isso significa"
Um RFC diz: "O contrato do sistema de ponto termina em agosto. Com isso, todas as unidades passarão a usar o aplicativo no celular a partir de julho. Gostaríamos de ouvir sugestões sobre o treinamento". Aponte a escolha escondida, compare com o caso de Londres e reescreva em até cinco linhas.
:::
::: solucao
O fim do contrato obriga a fazer algo, e não a adotar o aplicativo. Outras saídas: renovar por um ano, trocar de fornecedor, manter um relógio nas unidades sem sinal de celular. O pedido de sugestões sobre treinamento é a pergunta estreita de Haringey: como, e não se. Uma reescrita: "O contrato do ponto termina em agosto. Proponho o aplicativo no celular. Deixei de lado renovar, porque o preço subiu 40%, e outro relógio, pela obra nas unidades. Ainda pode mudar. O que impede o aplicativo na sua unidade? Até dia 10". Note que o preço de 40% é um dado do exercício: no texto real, ponha a fonte.
:::

::: exercicio 5. Reabrir ou avisar?
O RFC da escala recebeu comentários, e o texto final traz três mudanças: (a) o intervalo passou de 15 para 20 minutos; (b) a folga de domingo passou a ser por sorteio, e antes seguia a antiguidade; (c) o texto agora diz que a escala serve para reduzir horas extras, e antes dizia que era para cobrir a madrugada. O que você faz com cada uma?
:::
::: solucao
(a) Avise. Ninguém perde, e é difícil imaginar alguém que ficaria calado antes e falaria agora. (b) Reabra para quem tem mais tempo de casa, com prazo curto: a mudança tira algo que a versão anterior preservava, e esse grupo não tinha motivo para comentar. (c) É outra proposta. O motivo novo muda o critério de sucesso: uma escala que cobre a madrugada pode aumentar horas extras. Volte ao início, ou restaure o motivo antigo. Erro comum: tratar (c) como detalhe de redação.
:::

::: exercicio 6. Um teto para o lembrete
No modelo da atenção, a chance de responder no dia $t$ é $p\,r^{t-1}$. Um lembrete no dia $k+1$ faz a atenção voltar ao começo. (a) Mostre que, com um lembrete, a chance de responder algum dia não passa de $2p/(1-r)$. (b) Por que esse teto pode ser inútil quando $p = 0{,}3$ e $r = 0{,}5$? (c) Na prática, por que dez lembretes não multiplicam a resposta por dez?
:::
::: solucao
(a) Até o dia $k$, a soma das chances é no máximo $p/(1-r)$. Do dia $k+1$ em diante, a sequência recomeça e a soma outra vez não passa de $p/(1-r)$. Somando as duas, a chance da união é no máximo $2p/(1-r)$. (b) O teto vale $0{,}6/0{,}5 = 1{,}2$, maior que 1. Uma chance nunca passa de 1, então a conta não informa nada. Tetos por soma só são úteis quando as chances são pequenas. (c) Porque o modelo supõe que cada lembrete devolve a atenção inteira. Na vida, o quinto aviso da mesma pessoa é ignorado, e os próximos RFCs dela também.
:::

::: exercicio 7. Quem fica de fora quando se responde primeiro em particular?
O calendário da aula recolhe as respostas em particular e as publica juntas no quinto dia. Dê um argumento contra, vindo de uma pessoa com pouco poder, e proponha um ajuste.
:::
::: solucao
Um argumento: "sozinha, eu não sei se a minha objeção é boba. Se visse outra pessoa dizendo o mesmo, eu falaria". O experimento de Muchnik mostra que ver a opinião alheia infla a concordância; ele não mostra que isso só faz mal. Para quem tem medo, ver companhia dá coragem. Um ajuste: manter a primeira rodada em particular e deixar claro que a segunda existe para quem mudar de ideia depois de ler; ou permitir que um grupo responda junto. Critério de correção: a resposta precisa reconhecer que as duas distorções existem e dizer qual pesa mais naquele grupo.
:::

## Um caso de qualificação: a escala do hospital Boa Vereda
::: exercicio O caso
O hospital fictício Boa Vereda tem 340 profissionais de enfermagem. A direção quer trocar os plantões de 12 por plantões de 8 horas. Você recebe a pasta com quatro papéis. Os números são inventados.

1. **Um "RFC", de 2 de março**: "Em razão da nova meta de horas extras, a jornada passará a 8 horas em junho. Comentários até 1º de abril sobre a ordem de implantação das alas."
2. **A planilha de comentários**: 61 respostas. Destas, 38 são o mesmo texto contra a mudança, enviado pelo sindicato. 15 falam da ordem das alas. 8 dizem que o último ônibus passa às 22h40, e o novo turno termina às 23h.
3. **Um memorando, de 5 de abril**: "A equipe foi consultada. Houve 61 contribuições, a maioria padronizada. Recomendamos aprovar."
4. **Um registro de dois anos atrás**: "Plantão de 12 horas. Escolhido porque o de 8 exigia três trocas por dia, e os erros de medicação se concentravam nas trocas. Rever se a taxa de erro cair com o sistema novo."

O sistema novo de medicação foi instalado há um ano. Ninguém mediu a taxa de erro depois disso. Do turno da noite, com 90 pessoas, vieram 2 respostas.

Escreva: (a) o que há de errado em cada papel; (b) o novo memorando, em até uma página, que você mandaria hoje; (c) o que você faz com os 38 textos iguais; (d) o que faria a direção poder decidir com honestidade em 30 dias.
:::
::: solucao Um caminho defensável
**Os papéis.** O primeiro é um comunicado com uma pergunta estreita: a meta de horas extras não obriga à jornada de 8 horas, e outras saídas não aparecem. O segundo é uma planilha sem respostas. O terceiro esconde três coisas: os 8 comentários do ônibus, o silêncio da noite e o conteúdo da maioria. O quarto é o melhor da pasta, e ninguém o leu: ele diz por que o plantão é de 12 horas e **que medida** autoriza rever.

**O memorando de hoje.** "Peço que você **adie** a decisão da jornada por 30 dias. O motivo do plantão de 12 horas, no registro anterior, era o erro de medicação nas trocas. A condição para rever era essa taxa cair, e ela não foi medida depois do sistema novo. Também não sabemos como 90 pessoas da noite voltariam para casa: o último ônibus sai antes do fim do turno. Em 30 dias trago a taxa de erro por horário, a resposta do turno da noite e três opções para as horas extras, inclusive manter as 12 horas. Se a meta não puder esperar, a saída de menor risco é começar por uma ala, com medição."

**Os 38 textos.** Eles contam como **um argumento e um fato**. O argumento recebe uma resposta por escrito, uma vez, enviada aos 38. O fato, de que muita gente se mobilizou, vai para o memorando com o número. Não descarte por serem iguais, nem some como 38 votos.

**Os 30 dias.** Um novo texto que diga o que está aberto; a medida do erro; conversas às 6h e às 18h30, nas trocas de turno, com uma pergunta sobre a volta para casa; a tabela de respostas publicada antes da decisão.

**Outra resposta que também merece nota alta.** Recomendar já a volta do RFC ao início, sem memorando, por considerar a consulta viciada desde a primeira frase. É mais dura e mais limpa. Precisa explicar o que a direção faz com a meta enquanto isso.
:::
::: exemplo Critérios de correção
**Aprova:** nota que o RFC já trazia a decisão; usa o registro antigo e a medida que falta; leva os 8 comentários do ônibus a quem decide; trata o silêncio da noite como ausência de informação; responde ao sindicato pelo conteúdo.

**Reprova:** conta 38 a 23; propõe apenas um texto mais bem escrito; aceita "foi consultada" como verdade; ignora o registro.

**Distinção:** percebe que o registro definiu de antemão o que reabriria a decisão, e que por isso a primeira tarefa é **medir**, e não convencer. Ou aponta que a pergunta sobre a ordem das alas repete, linha por linha, o defeito do caso de Londres.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Mostrar as opções recusadas em um RFC muda a quantidade e o tipo de comentário?

**Método.** Uma organização ou comunidade com pelo menos 40 RFCs por semestre. Por sorteio, metade sai com uma seção de três linhas, "o que deixamos de lado e por quê". A outra metade usa o modelo atual.

**Medida.** Número de pessoas que comentam; proporção de comentários que discutem **se**, e não só **como**; mudanças no texto final; e, três meses depois, quantas decisões foram contestadas ou desfeitas. Duas pessoas classificam os comentários sem saber de que grupo vieram.

**Ameaças à validade.** Quem escreve a seção pensa melhor, e o efeito pode vir daí, e não da leitura: peça a seção a todos e a **esconda** de metade dos leitores. Assuntos polêmicos recebem mais comentários: sorteie dentro de cada tipo de assunto. Uma comunidade só não representa as outras.

**Ética.** Esconder a seção tem custo para quem lê. Publique-a para todos antes de a decisão fechar, e informe que há um estudo em curso.

# lembrar
## O que está firme, o que é razoável e o que é aposta
**Firme.** Prazo intermediário e esquecível rende menos do que prazo curto, em dois estudos com métodos parecidos [@knowles2021, p. 7 e 11]. Quem opina antes da decisão a considera mais justa do que quem não opina [@lind1990]. O primeiro sinal visível muda os seguintes [@muchnik2013].

**Razoável.** Dizer o que foi recusado melhora a resposta. É a posição de um tribunal, com um bom argumento, e não um experimento [@moseley2014, § 27 a 30]. Perguntar cedo, antes da proposta, reduz a chance de ela morrer na consulta, no caso de uma agência [@carneiro2024, p. 189].

**Aposta da aula.** A tabela de respostas, o calendário de duas semanas e as três perguntas para reabrir. São montagens coerentes com o que lemos, e não encontramos nesta busca um teste de nenhuma delas em equipes de tecnologia.

## Discussões que continuam
**Silêncio é acordo?** A Apache diz que sim, com prazo e com escuta. O IETF diz que apatia não vale. O teorema desta aula mostra que a pergunta está mal feita: depende de quem fala quando discorda. A discussão de verdade é outra, sobre **quem deve provar**. Quem propõe precisa mostrar que os calados concordam, ou eles precisam se manifestar?

**Escrever inclui ou exclui?** O texto dá tempo a quem pensa devagar, a quem está longe e a quem não consegue interromper uma reunião. Também cobra de quem escreve com dificuldade. A revisão de Lu e colegas não achou diferença entre os meios na partilha de informação [@lu2011]. As duas perdas são reais, e a escolha depende de quem está no grupo. Ofereça as duas portas.

**Mais participação melhora a decisão ou só a torna aceitável?** O tribunal britânico listou três finalidades: decidir melhor, evitar o sentimento de injustiça e um princípio democrático [@moseley2014, § 24]. A pesquisa que lemos mede bem a segunda e mal a primeira. Seja honesta sobre qual das três você busca. Um RFC feito para acalmar as pessoas precisa ao menos poder mudar alguma coisa.

## Perguntas em aberto e como investigar
::: aberto Quem volta com informação nova convence?
O estudo do Go conta quantas propostas voltaram e quantas passaram, e recomenda mais apoio a quem reapresenta [@kondo2025, p. 4 e 5]. Falta separar quem trouxe algo novo. **Como investigar:** ler as propostas reapresentadas e marcar o que mudou em cada uma, sem olhar o resultado. **Ameaça:** quem tem mais prestígio volta mais e também convence mais.
:::

::: aberto Responder a todos aumenta a participação seguinte?
O diagnóstico brasileiro afirma que publicar as respostas eleva o engajamento [@mdic2025, p. 101]. O que lemos nele se apoia em entrevistas e em literatura, e não em uma comparação antes e depois. **Como investigar:** acompanhar as mesmas pessoas ao longo de várias consultas, comparando quem recebeu resposta com quem não recebeu. **Ameaça:** áreas que respondem mais também tratam de assuntos que atraem gente mais organizada [@carneiro2024, p. 122 e 123].
:::

::: aberto Uma máquina que resume os comentários apaga alguém?
Resumir 60 respostas em cinco linhas é um uso natural de um modelo de linguagem. Os 8 comentários do ônibus, no caso do hospital, são o tipo de coisa que um resumo perde. **Como investigar:** plantar objeções raras e importantes em conjuntos de comentários e medir quantas sobrevivem ao resumo, feito por pessoas e por máquinas. **Ameaça:** o que é "importante" precisa ser decidido antes, por quem conhece o assunto.
:::

## O que faria a aula mudar de conclusão
- Um experimento em que RFCs com prazo de um mês, em trabalho pago e com tarefa longa, recebam comentários melhores do que os de uma semana. O conselho do prazo curto valeria só para respostas de cinco minutos.
- Evidência de que publicar as opções recusadas prende a discussão a elas e impede ideias novas. A seção deveria ir para o fim, ou sair depois da primeira rodada.
- Dados em que equipes que só usam registros, sem RFC, desfazem tão poucas decisões quanto as que usam os três. O RFC seria um custo sem retorno naquele contexto.

## Para a segunda-feira
1. Abra o último texto que você mandou "para alinhamento". Escreva em cima dele, em uma linha: estado, pedido, data.
2. Procure nele um "isso significa", "com isso" ou "portanto". Se houver uma escolha escondida ali, conte-a.
3. No próximo RFC, escreva o que o silêncio vai querer dizer.
4. Escolha a pessoa que sabe algo que ninguém mais sabe e faça a ela uma pergunta só dela.
5. Ponha "publicar as respostas" na lista de "anunciar a decisão".
6. No próximo registro, escreva "rever se", com um número.

## Quando não usar nada disso
**Quando a escolha é sua e se desfaz em uma hora.** Faça, e deixe uma linha explicando. **Quando há perigo agora.** Aja, avise e registre no mesmo dia; a ordem dos papéis pode esperar, e as pessoas, não. **Quando a decisão já existe.** Mande o comunicado e assuma. Dói menos do que uma consulta falsa. **Quando o assunto é uma pessoa.** Desempenho, conflito e saúde não vão para um RFC. Vão para uma conversa, com privacidade.
