# ideia
## Camada é uma regra sobre quem pode precisar de quem
Desenhar três caixas empilhadas não cria camada nenhuma. O que cria é uma proibição que alguém consegue conferir. Para falar disso com precisão, trate o programa como um grafo: cada módulo é um ponto, e há uma seta de $a$ para $b$ quando $a$ usa $b$.

::: definicao Programa em camadas
Uma **divisão em camadas** é uma função $h$ que dá a cada módulo um número de 1 (o topo) até $L$ (o fundo), junto com uma regra sobre as setas. Para uma seta de $a$ para $b$:

- se $h(b) < h(a)$, a seta **sobe**, e a regra a proíbe;
- se $h(b) - h(a) \ge 2$, a seta **pula**. A versão *estrita* proíbe; a versão *aberta* aceita;
- se $h(a) = h(b)$, a seta fica dentro da camada, e a regra não diz nada.
:::

Com essa definição, dá para medir. Thakare e Kiwelekar contam as setas que sobem e as que pulam e dividem pelo total de setas. Eles defendem contar *setas*, e não módulos culpados, porque é a relação que precisa ser consertada [@thakare2021, p. 5-9]. Em três bibliotecas Java, com as camadas recuperadas do código por uma ferramenta, encontraram dois retratos bem diferentes: a JCommon tinha três setas que pulavam e nenhuma que subia; a JFreeChart, 51 que pulavam e nenhuma que subia [@thakare2021, p. 16-19]. Pelo critério aberto, as duas estão em ordem. Pelo estrito, a segunda não está. Quem diz "nosso sistema é em camadas" sem dizer *qual das duas regras* ainda não disse o que pode ser violado.

## Três autores, três respostas para "o que fica embaixo?"
A palavra é antiga, e cada autor pôs a mesma pilha a serviço de uma pergunta diferente.

**Dijkstra, 1968: embaixo fica o que os de cima podem esquecer.** O sistema operacional de Eindhoven tinha níveis numerados a partir de zero. O nível 0 distribuía o processador; acima dele, a quantidade de processadores deixava de importar. O nível 1 cuidava da memória em tambor; acima dele, só existiam segmentos de informação, e a página física tinha sumido de vista. O nível 2 dava a cada processo a impressão de ter o próprio console [@dijkstra1968]. Cada degrau retira uma preocupação. O ganho que Dijkstra mais valoriza é o de *verificar*: o nível 0 foi testado inteiro antes de o nível 1 existir, e assim o número de situações relevantes ficou pequeno o bastante para tentar todas. Ele afirma que, sem a separação entre os dois primeiros níveis, esse número teria explodido.

**Parnas, 1979: embaixo fica o que pode ser entregue sozinho.** Ele troca a figura por uma relação: $A$ *usa* $B$ se $A$ precisa de um $B$ correto para cumprir o que promete. Usar não é o mesmo que chamar. Um programa que só tem o dever de avisar outro chama sem usar: fez sua parte mesmo que o avisado falhe. E um programa depende do tratador de interrupções sem nunca chamá-lo [@parnas1979, p. 268]. Se a relação não tem círculos, os níveis saem dela, e cada nível com tudo o que está abaixo forma um subconjunto que funciona. Ele avisa que nível e módulo são coisas distintas: as partes de um mesmo módulo podem morar em níveis diferentes. E vai além: para quem não se importa com subconjuntos, a escolha da hierarquia quase não faz diferença [@parnas1979, p. 275].

**A norma OSI, 1994: embaixo fica o que tem uma fronteira estreita.** O modelo de referência das redes lista princípios para decidir onde cortar. Não crie tantas camadas que integrá-las vire o problema. Corte onde a descrição do serviço é pequena e as interações são poucas. Separe funções manifestamente diferentes no processo ou na tecnologia [@x200, cláusula 6.2]. A própria norma admite, em nota, que pode ser difícil provar que uma divisão é a melhor.

A pilha das aplicações de hoje, tela, regra e dados, vem do terceiro critério: são três tecnologias diferentes. Fowler a defende por um motivo mais modesto do que se costuma citar: ela *reduz o que você precisa ter na cabeça* a cada momento. Trocar o banco ou facilitar o teste são bônus; ele dividiria assim mesmo sem eles [@fowler2015]. Evans acrescenta o que deve ficar protegido: o código que exprime o domínio vai para uma camada só, sem dependência de tela nem de infraestrutura [@evans2015].

| Quem | O que a pilha organiza | Como saber se está certa |
|---|---|---|
| Dijkstra | abstrações de recursos | dá para testar um nível supondo só os de baixo |
| Parnas | quem precisa de quem correto | cada nível, com os de baixo, é um produto útil |
| Norma OSI | serviços entre vizinhos | a descrição da fronteira é curta |
| Fowler | tipos de trabalho | você muda uma parte pensando só nela |

A diferença aparece quando se pergunta onde pôr uma função de formatar datas. Pelo tipo de trabalho, ela é "de tela". Pela relação de uso, ela não usa ninguém e muitos a usam: é nível 0. As duas respostas são legítimas, e um projeto que mistura os critérios sem perceber acaba com uma pasta `comum` que ninguém sabe onde fica. A parte "Quebre de propósito" mostra o estrago que ela faz.

## O que a palavra não quer dizer
**Camada não é máquina.** As três podem rodar em um notebook, ou a tela pode estar em um navegador e a regra em um servidor. Fowler separa os dois termos: camada é lógica, *tier* é física [@fowler2015]. Atravessar uma máquina muda a física da chamada, e [aula:chamardireto] trata disso.

**Camada não é time.** Separar equipes por camada parece natural, porque junta quem usa as mesmas ferramentas. Fowler chama isso de antipadrão: quase toda entrega precisa das três partes, e a fronteira entre times passa a cobrar pedágio em cada uma [@fowler2015].

**Camada não é o contrato entre as partes.** A pilha diz *quem* pode perguntar. O que garante que a troca do fundo não seja notada é a *promessa* feita na fronteira, e esse é o assunto de [aula:ocultar] e de [aula:hexagonal]. O defeito da parte "Quebre de propósito" desta aula tinha todas as setas para baixo e quebrou mesmo assim.

# imagine
A agência acerta no essencial: a bicicleta é notícia só para o transporte porque o balcão nunca prometeu uma caminhonete. A promessa era "chega até sexta". Se o cartaz do balcão dissesse "entregamos volumes de 200 quilos", a troca chegaria à rua no mesmo dia.

Ela engana em um ponto. Na agência, o pacote atravessa as três equipes em fila, e cada uma termina antes de a próxima começar. No código, a camada de cima *espera* a resposta da de baixo. Um transporte lento não atrasa só a entrega: segura o balcão com a cliente na frente.

E ela esconde o custo de existir. Uma agência com sete setores para carimbar a mesma carta seria motivo de riso. No código, sete funções que só repassam a chamada parecem organização.

# preveja
## O palpite certo com um contrato incompleto
Quem respondeu 16 acertou, e pode sair com uma certeza grande demais: "troquei a unidade e nada mudou em cima". Isso valeu porque 3.000 gramas dão 3 quilos exatos. A frase "responde em quilos" não diz o que fazer com 3.001 gramas, e duas pessoas competentes completariam essa frase de modos opostos.

```python rodar
def frete(quilos):
    return 10 + 2 * quilos


def para_baixo(gramas):
    return gramas // 1000


def para_cima(gramas):
    return -(-gramas // 1000)


def discordam(limite):
    return sum(frete(para_baixo(g)) != frete(para_cima(g)) for g in range(1, limite + 1))


for g in [3000, 3001, 3999]:
    print(g, "g:", frete(para_baixo(g)), "ou", frete(para_cima(g)))
print("de 1 a 12000 g, preços diferentes:", discordam(12000))
```

Em 11.988 dos 12.000 pesos possíveis, a escolha do arredondamento muda o preço. As duas versões respeitam a camada, têm o mesmo nome e devolvem o mesmo tipo de valor. Nenhum verificador de setas as distingue. O que faltou foi escrever, na fronteira, "quilos inteiros, arredondados para cima", e decidir quem é o dono dessa frase. Arredondar peso para cobrar é regra de negócio: se a camada de dados arredonda por conta própria, um pedaço da regra desceu sem ninguém ver.

## Três previsões que o dado desmente
**"Quem conhece a regra não a quebra."** Na tese de Monteiro, desenvolvedores de três sistemas explicaram por que certas violações existiam. Foram 137 respostas, classificadas em cinco motivos, e uma resposta podia entrar em mais de um. O mais citado foi a facilidade de fazer daquele jeito, com 68 menções; desconhecer a regra teve 25, e a falta de tempo, 23 [@monteiro2014, p. 67]. Informar o time ajuda, mas não ataca a causa mais citada: o caminho proibido era o mais curto.

**"As violações se espalham pelo sistema todo."** Em quatro projetos abertos, as dez classes com mais violações concentravam, em média, de 40% a 66% do total, e eram quase sempre as mesmas ao longo do tempo [@monteiro2014, p. 41]. Em um deles, a pior era uma classe de tela que já preocupava o time cinco anos antes do período estudado.

**"Todo alarme é um defeito."** Nos três sistemas em que Monteiro examinou a relevância, mais da metade das violações detectadas eram exceções aceitas ou alarmes que ninguém tratou [@monteiro2014, p. 64]. Classes de teste e de registro, por exemplo, precisavam mesmo de um acesso especial. Uma regra de camada escrita sem as exceções legítimas ensina o time a ignorar o alarme.

São poucos sistemas, todos em Java, e parte das respostas vem de entrevistas. Leia os números como retrato desses projetos, e a direção como uma hipótese boa para testar no seu.

# rodar
## A pasta de cima só pode seguir um dos dois cortes
O programa da aula tem um assunto só, o frete. Um sistema real tem vários, e cada assunto precisa de tela, regra e dados. O código forma uma grade.

```svg alt="Grade de três camadas por três assuntos; uma faixa tracejada cobre a linha de dados e uma faixa contínua cobre a coluna postar" legenda="Cada quadrado é um pedaço de código. A faixa tracejada é uma troca de banco; a contínua é a carta registrada. As pastas do projeto só podem seguir uma das duas direções por vez."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="150" y="28" font-size="16" text-anchor="middle" fill="#a9b7c6">cotar</text><text x="242" y="28" font-size="16" text-anchor="middle" fill="#a9b7c6">postar</text><text x="334" y="28" font-size="16" text-anchor="middle" fill="#a9b7c6">rastrear</text><text x="94" y="73" font-size="16" text-anchor="end" fill="#a9b7c6">tela</text><rect x="108" y="46" width="84" height="44" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="200" y="46" width="84" height="44" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="292" y="46" width="84" height="44" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="94" y="129" font-size="16" text-anchor="end" fill="#a9b7c6">regra</text><rect x="108" y="102" width="84" height="44" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="200" y="102" width="84" height="44" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="292" y="102" width="84" height="44" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="94" y="185" font-size="16" text-anchor="end" fill="#a9b7c6">dados</text><rect x="108" y="158" width="84" height="44" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="200" y="158" width="84" height="44" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="292" y="158" width="84" height="44" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="102" y="152" width="280" height="56" rx="10" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><rect x="194" y="38" width="96" height="178" rx="10" fill="none" stroke="#34d399" stroke-width="3"/><text x="200" y="244" font-size="16" text-anchor="middle" fill="#facc15">tracejado: mudou a técnica</text><text x="200" y="268" font-size="16" text-anchor="middle" fill="#34d399">contínuo: mudou o negócio</text></svg>
```

Uma mudança *técnica* percorre uma linha: a leitura de todos os assuntos passa a usar outro banco. Uma mudança *de negócio* percorre uma coluna: a carta registrada aparece na tela, na regra e na tabela de "postar". O número de células tocadas é o mesmo em qualquer organização. O que a organização decide é quantas **pastas** essas células ocupam, ou seja, quantos lugares, donos e revisões a mudança envolve.

::: teorema Ponto de equilíbrio entre os dois cortes
Suponha $L$ camadas e $S$ assuntos, com $L + S > 2$. Uma fração $t$ das mudanças é técnica e toca uma camada em todos os assuntos. O restante é de negócio e toca todas as camadas de um assunto. O corte por camada e o corte por assunto tocam o mesmo número médio de pastas quando
$$ t^{*} = \frac{L - 1}{L + S - 2} $$
Abaixo de $t^{*}$, o corte por assunto toca menos pastas. Acima, o corte por camada.
:::

::: demonstracao
Com pastas por camada, a mudança técnica toca 1 pasta e a de negócio toca $L$. A média é $C(t) = t + (1 - t)L$. Com pastas por assunto, a técnica toca $S$ e a de negócio toca 1. A média é $A(t) = tS + (1 - t)$.

Iguale as duas: $t + L - tL = tS + 1 - t$. Junte os termos em $t$: $L - 1 = t(L + S - 2)$, o que dá o valor do enunciado. Quando $t = 0$, $C = L$ e $A = 1$, portanto o corte por assunto vence no começo. A diferença $C(t) - A(t)$ é uma reta, com inclinação $2 - L - S < 0$, e por isso troca de sinal uma única vez.
:::

```python rodar
from fractions import Fraction as F


def pastas(tecnica, camadas, assuntos):
    por_camada = tecnica * 1 + (1 - tecnica) * camadas
    por_assunto = tecnica * assuntos + (1 - tecnica) * 1
    return por_camada, por_assunto


def equilibrio(camadas, assuntos):
    return F(camadas - 1, camadas + assuntos - 2)


print("3 camadas, 5 assuntos")
for t in [F(1, 10), F(1, 3), F(6, 10)]:
    a, b = pastas(t, 3, 5)
    print(f"técnicas {float(t):4.0%}: por camada {float(a):.2f},", f"por assunto {float(b):.2f}")
for assuntos in [2, 5, 10, 20]:
    print(assuntos, "assuntos, equilíbrio em", f"{float(equilibrio(3, assuntos)):.1%}")
```

```svg alt="Gráfico com duas retas; a do corte por camada desce de 3 para 1 e a do corte por assunto sobe de 1 para 5; elas se cruzam em 33 por cento, na altura de 2,33" legenda="Leia da esquerda para a direita. Com poucas mudanças técnicas, o corte por assunto toca menos pastas. Depois do cruzamento, vence o corte por camada. Vale para 3 camadas e 5 assuntos."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M60 40V210H370" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="48" y="215" font-size="16" text-anchor="end" fill="#a9b7c6">1</text><text x="48" y="135" font-size="16" text-anchor="end" fill="#a9b7c6">3</text><text x="48" y="55" font-size="16" text-anchor="end" fill="#a9b7c6">5</text><text x="60" y="232" font-size="16" text-anchor="middle" fill="#a9b7c6">0%</text><text x="160" y="232" font-size="16" text-anchor="middle" fill="#a9b7c6">33%</text><text x="360" y="232" font-size="16" text-anchor="middle" fill="#a9b7c6">100%</text><path d="M60 130L360 210" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5" fill="none"/><path d="M60 210L360 50" stroke="#34d399" stroke-width="3" fill="none"/><path d="M160 157V210" stroke="#94a3b8" stroke-dasharray="3 4" fill="none"/><circle cx="160" cy="157" r="6" fill="#e6edf3"/><text x="72" y="116" font-size="16" text-anchor="start" fill="#facc15">corte por camada</text><text x="270" y="72" font-size="16" text-anchor="end" fill="#34d399">corte por assunto</text><text x="210" y="258" font-size="16" text-anchor="middle" fill="#e6edf3">mudanças que são técnicas</text><text x="60" y="24" font-size="16" text-anchor="start" fill="#e6edf3">pastas tocadas, em média</text></svg>
```

A última parte da saída traz a consequência que mais interessa. Com dois assuntos, o corte por camada vence quando mais de dois terços das mudanças são técnicas. Com vinte assuntos, vence já a partir de 9,5%. Parece um argumento forte a favor das camadas, e o motivo pede atenção: com vinte assuntos, uma única troca técnica mexe em vinte pastas no corte por assunto, e por isso sai cara. O modelo trata a troca técnica como algo que *obriga* a visitar todos os assuntos. Se a leitura do banco for uma peça comum, usada pelos vinte, a troca toca uma pasta também no corte por assunto, e o equilíbrio desaparece a favor dele. É esse o arranjo que Fowler sugere quando o sistema cresce: módulos por assunto no nível de cima, e camadas dentro de cada um [@fowler2015]. Quem corta por assunto precisa cuidar das peças comuns; [aula:modular] continua daí.

## Quanto código uma coluna nova arrasta
O modelo supõe que mudanças de negócio atravessam. Qiu, Li e Su mediram algo próximo em dez aplicações abertas com banco de dados: quando o esquema muda, quanto código muda na mesma revisão? Para cada mudança elementar, como criar uma coluna, a média por projeto ficou entre 7 e 120 linhas [@qiu2013, tabela 7].

Agora olhe a mediana dos mesmos dados: entre 1 e 9 linhas. A distribuição tem uma cauda longa, em que poucas mudanças arrastam milhares de linhas e a maioria arrasta quase nada. Na amostra que os autores conferiram à mão, cerca de 22% das revisões do banco não exigiam mexer no código [@qiu2013, seção 3.3]. E de 60% a 90% das mudanças caíam em 20% das tabelas.

Dois cuidados. O estudo conta *linhas*, e não camadas, e não diz se as aplicações tinham uma separação declarada. Ele mostra que esquema e código andam juntos; não mostra que as camadas ajudariam nem que atrapalhariam. A leitura útil é outra: a decisão de proteger pode ser local. As poucas tabelas que mudam sempre merecem uma fronteira cuidadosa.

## Quanto uma mudança sobe
Há um segundo modelo, para a mudança que nasce embaixo. Suponha que, em cada fronteira, a chance de a mudança *passar* seja $p$, independente das outras. O número esperado de camadas tocadas é
$$ E = 1 + p + p^2 + \dots + p^{L-1} = \frac{1 - p^{L}}{1 - p} $$
Com três camadas e $p = 0{,}2$, dá 1,24. Com $p = 0{,}8$, dá 2,44. Com $p = 0{,}8$ e cinco camadas, dá 3,36. A conta separa duas coisas que o desenho mistura. O que protege é $p$ pequeno, que vem de um contrato bem escolhido. Aumentar $L$ sem baixar $p$ só acrescenta lugares para a mudança visitar. A independência entre fronteiras é uma simplificação da aula: em projetos reais, a mesma pressa que fura uma costuma furar a seguinte.

# linhas
## Quando é possível empilhar
Nem todo programa aceita uma numeração. A condição é exata, e conhecê-la poupa discussão.

::: teorema Empilhar é o mesmo que não ter círculo [@parnas1979, p. 269]
Um grafo finito de uso aceita uma numeração em que toda seta desce, sem setas dentro do mesmo nível, se e somente se não tem círculo.
:::

::: demonstracao
**Se há numeração, não há círculo.** Ande por um círculo $a_1 \to a_2 \to \dots \to a_k \to a_1$. Cada seta desce ao menos um nível. Ao voltar a $a_1$, você teria de estar abaixo de $a_1$. Contradição.

**Se não há círculo, há numeração.** Todo caminho visita módulos diferentes, porque repetir um fecharia um círculo. Como o grafo é finito, existe um caminho mais longo a partir de cada módulo. Defina $n(a)$ como o número de setas desse caminho. Quem não usa ninguém recebe 0. Se $a$ usa $b$, o caminho mais longo de $b$, precedido da seta de $a$ para $b$, é um caminho que sai de $a$. Então $n(a) \ge n(b) + 1$, e a seta desce.
:::

A prova constrói a numeração de Parnas: nível 0 para quem não usa ninguém, e cada módulo um degrau acima do mais alto que ele usa. Aqui os números crescem para cima, ao contrário da definição do começo da aula; a ordem é a mesma. Repare também no que a prova *não* dá. Ela garante alguma numeração, e não a de tela, regra e dados. Um programa sem círculos em que a regra usa a tela também se empilha, com a tela embaixo. Ausência de círculo é uma propriedade do grafo. Ter as camadas certas é uma decisão sobre o que cada nível significa.

## O que fazer quando duas partes precisam uma da outra
O frete quer consultar o cadastro da cliente, para saber o desconto. O cadastro quer consultar o frete, para mostrar o último valor pago. Há um círculo, e nenhuma das duas partes funciona sem a outra. A saída de Parnas é partir uma delas em duas, de modo que uma fique embaixo e a outra em cima, como um sanduíche [@parnas1979, p. 269].

```svg alt="À esquerda, frete e cadastro se usam um ao outro; à direita, o cadastro foi partido em completo e básico, com o frete no meio e todas as setas para baixo" legenda="À esquerda, nenhuma parte pode ser testada sozinha. À direita, comece por baixo: cada nível se testa com o que já foi testado."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="90" y="28" font-size="16" text-anchor="middle" fill="#a9b7c6">antes</text><text x="290" y="28" font-size="16" text-anchor="middle" fill="#a9b7c6">depois</text><rect x="20" y="60" width="140" height="46" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="90.0" y="88.5" font-size="16" text-anchor="middle" fill="#e6edf3">frete</text><rect x="20" y="164" width="140" height="46" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="90.0" y="192.5" font-size="16" text-anchor="middle" fill="#e6edf3">cadastro</text><path d="M66 106V152M114 164V118" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#fb8b8b" transform="translate(66 152) rotate(90)"/><path d="M0 -6L10 0L0 6z" fill="#fb8b8b" transform="translate(114 118) rotate(-90)"/><rect x="212" y="44" width="156" height="46" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="290.0" y="72.5" font-size="16" text-anchor="middle" fill="#e6edf3">cad. completo</text><rect x="212" y="122" width="156" height="46" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="290.0" y="150.5" font-size="16" text-anchor="middle" fill="#e6edf3">frete</text><rect x="212" y="200" width="156" height="46" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="290.0" y="228.5" font-size="16" text-anchor="middle" fill="#e6edf3">cad. básico</text><path d="M290 90V110M290 168V188M368 67H384V223H380" stroke="#94a3b8" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#94a3b8" transform="translate(290 110) rotate(90)"/><path d="M0 -6L10 0L0 6z" fill="#94a3b8" transform="translate(290 188) rotate(90)"/><path d="M0 -6L10 0L0 6z" fill="#94a3b8" transform="translate(380 223) rotate(180)"/><text x="90" y="240" font-size="16" text-anchor="middle" fill="#fb8b8b">um círculo</text><text x="290" y="272" font-size="16" text-anchor="middle" fill="#34d399">três níveis</text></svg>
```

```python rodar
from graphlib import CycleError, TopologicalSorter


def niveis(usa):
    nivel = {}
    for parte in TopologicalSorter(usa).static_order():
        alvos = usa.get(parte, [])
        nivel[parte] = 1 + max((nivel[a] for a in alvos), default=-1)
    return nivel


def mostrar(nome, usa):
    try:
        print(nome, dict(sorted(niveis(usa).items())))
    except CycleError as erro:
        print(nome, "círculo:", " usa ".join(reversed(erro.args[1])))


mostrar("antes:", {"frete": ["cadastro"], "cadastro": ["frete"]})
mostrar(
    "depois:",
    {
        "cadastro_completo": ["frete", "cadastro_basico"],
        "frete": ["cadastro_basico"],
    },
)
```

A técnica funciona porque "cadastro" era o nome de duas coisas: guardar dados da cliente e montar a ficha completa dela. O círculo denunciou a mistura. Quando a divisão não aparece de modo natural, há outra saída, que é inverter uma das setas com um contrato; ela tem uma aula própria, [aula:inverter].

Parnas dá também um critério para aceitar uma seta de $A$ para $B$. São quatro condições: $A$ fica mais simples por usar $B$; $B$ não fica muito mais complicado por ser proibido de usar $A$; existe um produto útil com $B$ e sem $A$; e não existe produto útil com $A$ e sem $B$ [@parnas1979, p. 269]. Passe o programa da aula por elas. A regra do frete é útil sem o balcão, em um relatório, por exemplo. O balcão sem o frete não serve. A seta está no sentido certo, e agora por um motivo, em vez de por costume.

## Por que testar nível a nível dá conta
Dijkstra disse que, sem níveis, o número de situações a testar explodiria. Dá para ver a explosão em uma conta. Suponha $L$ níveis, cada um com $k$ situações relevantes. Se as situações se combinam livremente, testar o conjunto pede $k^L$ casos. Se cada nível pode ser testado supondo que o de baixo cumpre o prometido, são $k \cdot L$. Com quatro níveis de dez situações, 10.000 casos viram 40.

A economia tem uma condição, e ela é forte: o comportamento do nível de cima só pode depender do que o de baixo *promete*, e nunca de como ele chegou lá. Se a tela se comporta diferente quando a resposta veio de uma cópia guardada, o par "tela e cópia" volta a ser um caso a testar. Cada vazamento devolve uma multiplicação. É uma razão mais precisa para evitar o vazamento do que "fica feio". O modelo é desta aula; Dijkstra dá o argumento em palavras e relata que, na implementação, os testes só encontraram erros triviais de codificação, cerca de um a cada 500 instruções [@dijkstra1968].

## O que sobe sem ser uma seta
Três coisas viajam para cima mesmo em uma pilha correta.

**A resposta.** O valor devolvido sobe sempre. Ele precisa falar a língua de quem perguntou, e foi aí que o defeito da aula entrou.

**O erro.** Se o pacote não existe, a leitura da aula levanta `KeyError`, uma palavra de dicionário. Uma leitura em SQLite devolveria `None`, e outra, por rede, uma falha de conexão. Se a tela trata `KeyError`, ela conhece o dicionário. A camada de dados precisa traduzir a falta para um termo da regra, como `PacoteDesconhecido`, e deixar passar sem tradução só o que ninguém ali sabe tratar. O erro faz parte da promessa tanto quanto a resposta.

**O aviso.** Às vezes o fundo precisa contar que algo aconteceu: o caminhão saiu. Se `dados` importa `tela` para avisar, a seta sobe. Se `tela` entrega uma função e `dados` a chama sem saber de quem é, a seta não existe. Aqui a distinção de Parnas entre usar e chamar trabalha a seu favor: `dados` chama a função e não *usa* a tela, porque cumpre sua tarefa mesmo que a função não faça nada [@parnas1979, p. 268]. Se `dados` depender do que a função devolve, passou a usar, e o círculo voltou, agora invisível para quem só lê `import`. O evento de domínio, em [aula:eventodominio], é a versão organizada dessa ideia.

## Por que conferir só as setas diretas engana
O desafio da aula verifica quem importa quem. Falta um caso: a seta que sobe *passando por fora*. A pasta `comum` abaixo não pertence a camada nenhuma, e por isso escapa da regra direta.

```python rodar
import ast

ORDEM = ["tela", "regra", "dados"]
FONTES = {
    "tela.balcao": "import regra.frete\nimport dados.pacote",
    "regra.frete": "import dados.pacote\nimport comum.texto",
    "dados.pacote": "import comum.datas",
    "comum.texto": "",
    "comum.datas": "import regra.frete",
}


def imports(fonte):
    return [
        a.name for no in ast.walk(ast.parse(fonte)) if isinstance(no, ast.Import) for a in no.names
    ]


GRAFO = {m: imports(f) for m, f in FONTES.items()}


def altura(modulo):
    camada = modulo.split(".")[0]
    return ORDEM.index(camada) if camada in ORDEM else None


def alcanca(modulo, vistos):
    for alvo in GRAFO[modulo]:
        if alvo not in vistos:
            vistos.add(alvo)
            alcanca(alvo, vistos)
    return vistos


def examinar(nome, vizinhos):
    for quem in GRAFO:
        for alvo in sorted(vizinhos(quem)):
            de, para = altura(quem), altura(alvo)
            if None not in (de, para) and para < de:
                print(f"{nome}: {quem} sobe até {alvo}")
            elif None not in (de, para) and para - de > 1:
                print(f"{nome}: {quem} pula até {alvo}")


examinar("direto", lambda m: GRAFO[m])
examinar("com atalhos", lambda m: alcanca(m, set()))
```

No exame direto, só aparece o pulo do balcão. No exame com atalhos, surge o problema grave: `dados.pacote` chega até `regra.frete` por meio de `comum.datas`. Os dados dependem da regra, e a regra depende dos dados. É um círculo de três passos que nenhum arquivo, lido sozinho, revela.

O segundo exame também é o que uma ferramenta real faz. O Import Linter, para Python, lista as camadas de cima para baixo e recusa a importação que sobe, *inclusive a indireta* [@importlinter]. Ele aceita que a de cima importe qualquer uma de baixo: verifica a versão aberta. Quem quer a estrita precisa de outra regra. A configuração abaixo, só para leitura, não foi executada aqui:

```toml
[tool.importlinter]
root_packages = ["tela", "regra", "dados"]

[[tool.importlinter.contracts]]
name = "Camadas da agência"
type = "layers"
layers = ["tela", "regra", "dados"]
```

Em Java, o ArchUnit escreve a mesma ideia como um teste, dizendo quais camadas podem ser acessadas por quais [@archunit]. Ele resolve ainda um problema prático: um sistema antigo pode ter centenas de violações no dia em que a regra nasce. A ferramenta *congela* as existentes em um arquivo e passa a reclamar só das novas. A dívida para de crescer enquanto o time decide o que pagar, assunto de [aula:divida].

**O limite desse exame.** Ele lê `import`. Não vê a consulta escrita como texto, o nome de coluna que atravessou como posição de uma lista, nem duas partes que combinam por meio de um arquivo. No defeito desta aula, todas as setas estavam certas. A verificação de camadas é necessária para a regra valer, e não é suficiente para a mudança parar.

# quebre
## Camada que esconde demais cobra em tempo
O defeito da aula é o vazamento: os dados mostraram demais. O defeito oposto é tão comum quanto. A camada esconde uma informação de que a de cima precisava para trabalhar bem.

O exemplo clássico é a lista feita item por item. A camada de dados oferece `cidade(codigo)`, uma pergunta honesta e bem nomeada. A tela quer cinquenta pacotes com a cidade de cada um.

```python rodar
import sqlite3

banco = sqlite3.connect(":memory:")
banco.executescript("""
create table pacote (codigo text primary key, quilos integer);
create table rota (codigo text primary key, cidade text);
""")
for i in range(50):
    banco.execute("insert into pacote values (?, ?)", (f"P{i}", i % 7))
    banco.execute("insert into rota values (?, ?)", (f"P{i}", "Recife"))
vistas = []
banco.set_trace_callback(vistas.append)


def cidade(codigo):
    return banco.execute("select cidade from rota where codigo = ?", (codigo,)).fetchone()[0]


def lista_um_a_um():
    pacotes = banco.execute("select * from pacote").fetchall()
    return [(c, q, cidade(c)) for c, q in pacotes]


def lista_de_uma_vez():
    return banco.execute("""select codigo, quilos, cidade
        from pacote join rota using (codigo)""").fetchall()


def contar(lista):
    vistas.clear()
    return sorted(lista()), len(vistas)


a, na = contar(lista_um_a_um)
b, nb = contar(lista_de_uma_vez)
print("mesma resposta:", a == b, "| consultas:", na, "e", nb)
```

As duas listas são iguais, e uma custa 51 idas ao banco. Ninguém escreveu código errado: quem fez a tela não *vê* que `cidade` é uma consulta, porque a camada existe para que não veja. Em 12 aplicações Rails, Yang e colegas encontraram esse caso em 15 ações problemáticas e em 9 relatos de desempenho [@yang2018, p. 7]. Eles corrigiram 64 problemas de vários tipos, a maioria com menos de cinco linhas, e a página ficou, na mediana, duas vezes mais rápida. A tese de Chen, sobre a mesma espécie de camada, relata melhora média de 34% ao resolver os padrões ruins que sua análise do código detectou, e de 17% ao remover acessos repetidos [@chen2016].

O conserto não é abolir a camada. É mudar a pergunta: `pacotes_com_cidade()` diz o que a tela precisa e deixa a junção para quem sabe fazê-la. A fronteira continua lá, com um serviço do tamanho do uso.

## A crítica que veio das redes
Quem construiu a internet conhece camadas melhor do que ninguém, e deixou a crítica mais dura a elas.

Clark e Tennenhouse separam duas coisas que andavam juntas: a camada como modo de *descrever* um protocolo e a camada como modo de *executá-lo*. Nada obriga a segunda a copiar a primeira [@clark1990, p. 200]. Eles mediram. Em uma máquina da época, copiar os dados andava a 130 megabits por segundo, e conferir a soma de verificação, a 115. Feitas uma depois da outra, como as camadas sugerem, as duas etapas davam cerca de 60. Feitas em um só laço, 90 [@clark1990, p. 202]. A razão é física: cada passada busca os mesmos dados na memória outra vez.

A RFC 3439 tem uma seção chamada "camadas consideradas nocivas". Os argumentos: uma camada pode repetir o trabalho de outra, como a recuperação de erros; pode precisar de uma informação que mora duas camadas abaixo; e cada nível a mais costuma encarecer a operação [@rfc3439, seção 3]. O texto é informativo, não é um padrão, e fala de redes de grande porte.

Saltzer, Reed e Clark explicam por que a repetição acontece. Certas garantias só ficam completas na ponta, com o conhecimento de quem usa. Fazê-las embaixo ajuda no desempenho e não dispensa fazê-las em cima [@saltzer1984]. No correio: o transporte pode conferir cada malote, e ainda assim só a destinatária sabe se a carta certa chegou.

Isso alcança a sua aplicação em um ponto concreto. A regra "este e-mail é único" verificada na camada do meio não vale quando dois pedidos chegam juntos; ela precisa também do índice do banco. [aula:hexagonal] mostra a conta.

::: debate Camadas ajudam ou atrapalham?
Dijkstra e a norma OSI falam de *compreender e verificar*. Clark e a RFC falam de *executar e operar*. As duas posições convivem, porque respondem a perguntas diferentes. Clark e Tennenhouse dizem isso com todas as letras: a crítica não torna a camada inadequada para projetar; o papel principal dela é isolar significados [@clark1990, p. 207]. O erro é tomar uma vantagem de leitura como se fosse uma obrigação de execução.
:::

## O imposto que se multiplica
Lampson fez a conta para interfaces em geral: com seis níveis, e cada um custando 50% além do razoável, o serviço do topo erra por mais de dez vezes [@lampson1983]. De fato, $1{,}5^6 \approx 11{,}4$. Nenhum nível parece culpado, e é por isso que o problema demora a ser achado.

O imposto também é pago em leitura. Uma camada que só repassa a chamada acrescenta um arquivo a cada mudança e não reduz a chance $p$ de ela passar. O teste é direto: apague a camada em um ramo do projeto e veja o que ficou pior. Se a resposta for "nada", ela era um corredor.

## A camada que existe porque duas equipes não conversam
O teste do corredor supõe que apagar uma camada é uma questão de código. Algumas estão ali por outro motivo, que nenhum desenho mostra. A cena é composta e fictícia, com números inventados.

Em um aeroporto, o sistema de voos é da equipe de Anselmo, e o de bagagem, da equipe de Yasmin. Entre os dois há uma camada chamada `ponte`, com duas pessoas, Ulisses e Cida. Ela recebe 38 campos de cada voo e entrega à bagagem. Agora um voo grande precisa usar duas esteiras. A mudança espera em três filas, uma por equipe, e já leva onze semanas.

Cecília, a arquiteta, faz o teste desta aula: apaga a camada em um ramo. Em 31 campos, nada piora. Os outros sete escondem regras. Uma delas segura por 20 minutos qualquer mudança de portão.

"De quem é essa regra?", ela pergunta. Ulisses ri: "é do feriado".

### O feriado de seis anos atrás
Uma troca de portão mandou 140 malas para a esteira errada. No relatório, cada equipe culpou a outra. O gerente da época cansou da briga e criou um grupo no meio, para que as duas não precisassem se falar. Funcionou: a briga acabou. A conversa também.

Hoje todos têm um motivo para manter a caixa. Anselmo não recebe reclamação da bagagem, porque ela chega a Ulisses. Yasmin não depende da palavra de Anselmo, em quem deixou de confiar. Ulisses e Cida fazem um trabalho difícil e bem-feito, e a camada é o emprego deles. Ninguém mente quando diz "ela dá segurança". Falta dizer segurança contra o quê.

### O que se mede quando a conversa falta
Bilal Gokpinar, Wallace Hopp e Seyed Iravani compararam, em uma grande montadora, as ligações entre peças do carro com as conversas entre as equipes. Onde as peças dependiam uma da outra e as pessoas conversavam menos do que isso pedia, havia mais reparos na garantia [@gokpinar2010]. A `ponte` tem esse desenho: uma dependência forte e nenhuma conversa.

O resultado não manda espelhar o organograma no código. Lyra Colfer e Carliss Baldwin revisaram 142 estudos e acharam a correspondência entre laços e dependências comum nas empresas, e não universal. Nos projetos abertos, a maioria de software, a ideia não se sustentou [@colfer2016]. Lemos os dois resumos. Eles permitem dizer que equipes separadas **podem** acertar uma fronteira com um bom contrato. Não permitem dizer que uma terceira equipe substitui o acordo.

| Caminho | Ganha | Perde |
|---|---|---|
| Manter a `ponte` | ninguém precisa se sentar com ninguém | onze semanas por mudança, e sete regras sem dono |
| Apagar já | duas filas a menos | as sete regras, e a briga volta no primeiro erro |
| Ligar os 31 campos direto, por contrato, e devolver cada regra a uma das equipes | mudança em duas filas, regra com dono | cinco semanas, conversas tensas, e o lugar de Ulisses e Cida |

Cecília recomenda o terceiro e quase erra na ordem. Ela ia apresentar o desenho na reunião geral. Yasmin a interrompe no café: "a Cida sabe que você apagou o trabalho dela em um teste?". Não sabia. Cecília vai falar com os dois antes, com o gerente presente, porque só ele pode dizer onde vão trabalhar depois.

Quatro regras vão para a bagagem e três para voos. A dos 20 minutos dá trabalho: Anselmo a chama de absurda, e Yasmin conta das 140 malas, que ele nunca tinha ouvido **dela**. Fica em 8 minutos, com aviso às duas equipes. Ulisses escreve o contrato, com o nome dele, e conduz as conversas quinzenais por três meses. Depois vai para a equipe de voos. Cida escolhe a de bagagem.

O custo aparece logo. As reclamações que paravam em Ulisses agora tocam no plantão de Anselmo. As duas primeiras conversas terminam sem acordo. E a frase "a culpa foi de vocês" volta, em abril. Dessa vez há um lugar para respondê-la.

::: exercicio Abra a conversa que a camada evitava
Você vai reunir duas equipes que passaram anos falando por meio de uma terceira. Escreva a abertura, em até seis frases, sem decidir quem errou no passado.
:::
::: solucao
Uma versão: "Obrigada por virem. Uma mudança de esteira leva hoje onze semanas, e boa parte é espera entre nós. Temos sete regras no meio do caminho, e nenhuma equipe responde por elas. Hoje queremos sair com o dono de duas, começando pela espera de 20 minutos. Ela nasceu de um dia ruim, e eu gostaria de ouvir de cada equipe o que ela evita, e não de quem foi a culpa. Ulisses, você pode contar como ela funciona?"

**Correção, de 0 a 5.** Diz o custo atual com um número que é das duas (1). Propõe um resultado pequeno para o dia (1). Pergunta o que a regra protege antes de tirá-la (1). Reconhece que houve um episódio, sem julgá-lo (1). Dá voz a quem mantinha o meio (1). Se o destino dessa pessoa ainda não foi conversado com ela, a reunião está cedo demais.
:::

**Um degrau acima.** Uma principal pergunta de cada camada: "que conversa ela substitui?". Às vezes a resposta é boa, e a camada fica. Uma diretora faz a conta que ninguém fez: dois salários por seis anos para não encerrar uma briga de um feriado. Quem pôs uma caixa no meio resolveu o desconforto da diretoria. O problema das malas ficou com quem veio depois.

## Camadas apodrecem, e há medida disso
A divisão desenhada no começo se afasta da que está no código. O nome na literatura é erosão. Li e colegas reuniram 73 estudos e encontraram causas técnicas e não técnicas: a violação da arquitetura aparece como razão em 18 deles, e a perda de conhecimento, em 11 [@li2022, seção 5]. A conclusão pede que as causas não técnicas recebam a mesma atenção.

Consertar custa. Em um dos sistemas de Monteiro, a equipe levou 183 horas para desfazer os acessos que misturavam modelo, ação e dados [@monteiro2014, p. 66]. Parte do conserto também volta: em três dos quatro projetos abertos, de 11% a 23% das violações corrigidas reapareceram em versões seguintes. No quarto foram 94%, porque uma mudança grande foi desfeita [@monteiro2014, p. 43].

Duas teses da UFMG atacam partes diferentes desse custo. Terra sugeriu o conserto junto com o alarme, e as sugestões estavam corretas em 31 de 41 violações de um sistema e em 632 de 787 de outro, segundo o arquiteto [@terra2013]. Maffort procurou violações *sem* pedir uma especificação completa, pelos hábitos do próprio código. A precisão ficou entre 51,2% e 62,7% nos quatro sistemas da avaliação principal [@maffort2014]. A comparação sugere que escrever a regra vale o trabalho: sem ela, a máquina adivinha, e erra perto da metade das vezes.

## Cruzar a fronteira anda junto com defeito
Kouroshfar e colegas testaram, em sete projetos, se importa *onde* caem os arquivos que mudam juntos. A resposta foi sim: mudanças que cruzam módulos se associam a mais defeitos do que mudanças internas. No caso em que havia uma arquitetura confirmada pelos autores do sistema, o Hadoop, o coeficiente das mudanças que cruzam foi 1,80, contra 0,94 das internas, com controle do tamanho do arquivo [@kouroshfar2015, tabela III]. E o tipo da mudança explicou mais do que a quantidade de arquivos.

Leia o estudo com três cuidados. É uma associação: a tarefa difícil pode causar as duas coisas, o cruzamento e o defeito. Nos outros seis projetos, os módulos foram inferidos por ferramentas. E a ordem se inverteu em dois projetos quando os módulos eram as pastas do nível mais alto. Em um deles, quase 65% dos arquivos estavam em uma pasta só [@kouroshfar2015, p. 8]. Uma divisão grossa demais não separa nada.

Junte com o começo da aula. Se a pasta de cima é a camada, *toda* mudança de negócio cruza fronteiras. O estudo não testou camadas, e concluir que elas causam defeitos seria ir além do dado. Ele dá, porém, um motivo medido para contar com que frequência as suas são atravessadas.

# agora
::: exercicio Dar nome às setas
Um sistema tem as camadas tela, regra e dados, nesta ordem. Classifique cada seta como permitida, que sobe, que pula ou interna: (a) `tela.lista` usa `dados.pacote`; (b) `regra.frete` usa `regra.desconto`; (c) `dados.pacote` usa `regra.Peso`, uma classe com a definição de peso; (d) `tela.lista` usa `regra.frete`.
:::
::: solucao
(a) Pula: vai do nível 1 ao 3. A regra aberta aceita; a estrita, não. (b) Interna: a regra de camadas não diz nada sobre ela. (c) Sobe. A intenção é boa, devolver um peso com significado, e a seta continua proibida nesta pilha. Há dois caminhos: descer `Peso` para um nível abaixo dos dois, o que é um sanduíche, ou adotar um desenho em que os dados podem conhecer a regra, como o de [aula:hexagonal]. (d) Permitida nas duas versões.
:::

::: exercicio Quanto está violado
Um módulo de relatórios tem 40 setas no total. Cinco pulam uma camada e duas sobem. As duas que sobem estão no mesmo círculo. Calcule a proporção de setas que pulam e que sobem. Depois diga qual consertar primeiro.
:::
::: solucao
Pulam: $5/40 = 12{,}5\%$. Sobem: $2/40 = 5\%$. A proporção maior não é a mais urgente. As que sobem fecham um círculo, e pelo teorema desta aula nenhuma numeração serve enquanto ele existir: as partes do círculo não podem ser testadas nem entregues em separado. As que pulam mantêm a ordem. Comece pelas duas. É também o que fazem Thakare e Kiwelekar, que cobram em dobro as setas ruins que participam de um círculo [@thakare2021, p. 10].
:::

::: exercicio Onde fica o equilíbrio do seu sistema
Um sistema tem 4 camadas e 8 assuntos. Nos últimos 100 pedidos concluídos, 12 foram técnicos e percorreram todos os assuntos; 88 foram de negócio e percorreram as 4 camadas de um assunto. Qual corte toca menos pastas, e quantas em média? O que mudaria se a parte técnica virasse uma peça comum?
:::
::: solucao
O equilíbrio é $t^{*} = 3/10 = 30\%$, e a fração técnica é 12%. O corte por assunto vence. Por camada: $0{,}12 \times 1 + 0{,}88 \times 4 = 3{,}64$ pastas. Por assunto: $0{,}12 \times 8 + 0{,}88 \times 1 = 1{,}84$.

Com a peça técnica comum, a mudança técnica passa a tocar 1 pasta também no corte por assunto, e a média cai para $0{,}12 + 0{,}88 = 1$. O preço aparece em outro lugar: a peça comum tem oito usuários, e uma mudança no *contrato* dela atinge todos.
:::

::: exercicio Partir para empilhar
`pedido` usa `estoque` para reservar um item. `estoque` usa `pedido` para saber quais reservas venceram. Desenhe uma divisão sem círculo e diga que produto útil cada nível entrega.
:::
::: solucao
Uma divisão: `estoque_basico` (quantidades e reservas com data de validade), `pedido` (usa o básico para reservar) e `estoque_vencidos` (usa `pedido` e o básico para liberar reservas de pedidos abandonados). Níveis: 0, 1 e 2.

O nível 0 sozinho já serve a uma contagem de prateleira. Com o nível 1, a loja vende. Com o 2, ela recupera itens parados. Outra resposta boa: guardar a validade dentro da própria reserva, e então `estoque` não precisa perguntar nada a `pedido`. Essa é melhor quando a regra de vencimento é só uma data, porque elimina a dependência em vez de reorganizá-la.
:::

::: exercicio Prova: quando a versão estrita é possível
A versão estrita exige que toda seta desça exatamente um nível. (a) Mostre um grafo sem círculo que não aceita nenhuma numeração estrita. (b) Prove: em um grafo conexo, existe numeração estrita se e somente se, em todo passeio fechado que ignora o sentido das setas, o número de setas percorridas a favor é igual ao número de setas percorridas contra.
:::
::: solucao
**(a)** $a \to b$, $b \to c$, $a \to c$. Pelas duas primeiras, $c$ está dois níveis abaixo de $a$; pela terceira, um.

**(b) Ida.** Suponha a numeração $h$. Em um passeio, percorrer uma seta a favor soma 1 ao nível, e contra subtrai 1. O passeio volta ao ponto de partida, então a soma é zero e as quantidades são iguais.

**Volta.** Fixe um módulo $r$ com $h(r) = 0$. Para cada módulo $x$, escolha um passeio de $r$ até $x$, que existe porque o grafo é conexo, e defina $h(x)$ como setas a favor menos setas contra. O valor não depende do passeio escolhido: dois passeios até $x$, um seguido do outro ao contrário, formam um passeio fechado. A soma dele é a diferença entre os dois valores e, por hipótese, é zero. Por fim, se $a \to b$, estenda o passeio até $a$ com essa seta: $h(b) = h(a) + 1$. A seta desce exatamente um nível. Some uma constante para que o menor nível seja 1.

**O que isso diz sobre projetos.** Um único atalho legítimo, como uma tela de consulta que lê direto dos dados, já torna a versão estrita impossível para o sistema inteiro, por qualquer numeração. Por isso quase todo sistema real adota a versão aberta ou uma lista de exceções. O defeito está em fazer isso sem escrever qual delas.
:::

::: exercicio Traduzir a falta
A regra do frete recebe `ler`. Hoje ela pode receber uma leitura por dicionário, que levanta `KeyError`, ou uma por SQLite, que devolve `None`. Escreva as duas leituras de modo que a regra só conheça `PacoteDesconhecido`, e mostre que as duas se comportam igual quando o código não existe.
:::
::: solucao
```python rodar
import sqlite3


class PacoteDesconhecido(Exception):
    pass


def frete(codigo, ler):
    return 10 + 2 * ler(codigo)


def ler_dicionario(codigo):
    try:
        return {"A1": 3}[codigo]
    except KeyError:
        raise PacoteDesconhecido(codigo) from None


banco = sqlite3.connect(":memory:")
banco.execute("create table pacote (codigo text, quilos integer)")
banco.execute("insert into pacote values ('A1', 3)")


def ler_sqlite(codigo):
    linha = banco.execute("select quilos from pacote where codigo = ?", (codigo,)).fetchone()
    if linha is None:
        raise PacoteDesconhecido(codigo)
    return linha[0]


for ler in [ler_dicionario, ler_sqlite]:
    print(ler.__name__, frete("A1", ler), end=" ")
    try:
        frete("Z9", ler)
    except PacoteDesconhecido as falta:
        print("desconhecido:", falta)
```

O nome do erro mora com a regra, porque é ela que sabe o que "desconhecido" significa. As duas leituras o importam. Pela contagem de setas, os dados passaram a conhecer um nome da regra: é a seta (c) do segundo exercício. Se isso incomoda no seu desenho, ponha o erro em um nível abaixo dos dois. Trocar a direção de uma vez é o assunto de [aula:inverter].
:::

## Um roteiro de pesquisa de duas semanas
**Pergunta.** No seu sistema, com que frequência uma mudança de negócio atravessa todas as camadas?

**Dado.** Os últimos 200 pedidos concluídos, com os arquivos que cada um tocou, tirados do histórico do controle de versão.

**Método.** Dê a cada arquivo uma camada e um assunto. Antes de olhar os arquivos, classifique cada pedido como técnico ou de negócio só pela descrição. Peça a outra pessoa que classifique 50 deles sem ver a sua resposta e meça a concordância. Depois calcule $t$, a média de camadas e a de assuntos por pedido, e compare com $t^{*}$.

**Ameaças.** Um pedido pode ter sido dividido em vários envios, o que esconde a travessia. Um envio pode misturar dois pedidos, o que a inventa. Trocas raras e grandes, como a do banco, podem não cair na janela. E a organização atual influencia que mudanças as pessoas pedem.

**O que mudaria a conclusão.** Se as mudanças que atravessam se concentrarem em um ou dois assuntos, não reorganize tudo: separe esses.

# lembrar
## O que está assentado e o que é aposta
**Provado.** Um conjunto de partes se empilha se e somente se a relação de uso não tem círculo. Um único atalho entre camadas não vizinhas pode tornar a versão estrita impossível.

**Medido, com limites.** A quebra da hierarquia anda junto com custos altos. Na empresa que Sturtevant estudou no doutorado, diferenças de complexidade arquitetural explicaram quedas de 50% na produtividade, o triplo de defeitos e uma saída de pessoas dez vezes maior [@sturtevant2013]. É uma empresa e um produto, ao longo de oito versões. E a hierarquia limpa parece ser exceção: em 1.286 versões de 19 aplicações, de 75% a 80% dos sistemas tinham uma estrutura de núcleo e periferia, com componentes do núcleo espalhados e difíceis de localizar [@maccormack2010].

**Opinião de especialista.** Que o corte de cima deva ser por assunto quando o sistema cresce. O argumento é bom, o modelo desta aula o apoia sob hipóteses explícitas, e não encontramos nesta busca um experimento controlado que compare os dois cortes no mesmo sistema.

::: aberto As camadas reduzem o custo de mudar?
A revisão de Li e colegas termina pedindo mais estudos empíricos sobre como a indústria detecta e trata a erosão [@li2022]. A pergunta por baixo é mais difícil: comparar sistemas com e sem camadas confunde a estrutura com o tamanho, a idade e a equipe.

**Como investigar.** Um caminho é o experimento natural: projetos que passaram do corte por camada para o corte por assunto. Compare, antes e depois, o número de pastas por pedido e o tempo até a entrega, com um grupo de projetos parecidos que não mudou. **Ameaça central:** quem reorganiza costuma também ter trocado de liderança, de processo ou de escala. **O que mudaria a conclusão desta aula:** um ganho igual no grupo que não reorganizou.
:::

::: aberto Quem escreve o código respeita a pilha?
A causa de violação mais citada pelos desenvolvedores de Monteiro foi a facilidade do caminho proibido. Ferramentas que geram código deslocam a pergunta: para elas, o caminho curto também é tentador? [aula:hexagonal] discute um primeiro estudo, pequeno, sobre isso. O que já se pode fazer não depende da resposta: a regra que reprova a entrega vale para qualquer autoria.
:::

## Uma decisão por sintoma
| O que você observa | O que costuma ser | Primeira medida |
|---|---|---|
| Quase todo pedido mexe em todas as pastas | o corte de cima é por camada, e as mudanças são de negócio | medir $t$ e separar o assunto que mais muda |
| Uma função só repassa a chamada | camada sem promessa própria | remover em um ramo e ver o que piora |
| A tela é lenta, e cada consulta é rápida | a fronteira pergunta item por item | uma pergunta do tamanho do uso |
| Ninguém consegue testar uma parte sozinha | há um círculo, talvez por uma pasta comum | achar o círculo e partir uma das partes |
| O alarme de camadas é ignorado | faltam as exceções legítimas na regra | escrever as exceções e congelar o passado |
| A troca do banco quebrou a regra | a forma dos dados subiu | devolver termos da regra, inclusive nos erros |

## Para levar
Antes de criar uma camada, responda por escrito a três perguntas. Que mudança ela vai conter? Que promessa ela faz na fronteira, com unidade, arredondamento e caso de falta? Que teste reprova quem passar por fora? Uma camada sem as três respostas é uma pasta com nome bonito.
