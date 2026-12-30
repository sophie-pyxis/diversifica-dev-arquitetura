# ideia
## Uma ontologia é uma teoria pequena, e as perguntas são o seu teste
A aula tratou a ontologia como uma lista de relações permitidas. É um bom começo. Falta dizer com precisão o que uma lista dessas afirma, porque é daí que saem as surpresas das partes seguintes.

Uma ontologia formal tem um **vocabulário** e um conjunto de **axiomas**. O vocabulário traz nomes de tipos (Pessoa, Oficina, Sala) e de relações (conduz, acontece_em). Um axioma é uma frase que vale para todos os casos: "quem conduz é uma pessoa", "nada é pessoa e sala ao mesmo tempo". Os fatos sobre Nara e a Sala 2 ficam em outro lugar.

::: definicao Ontologia, fatos e resposta certa
Seja $T$ o conjunto de axiomas e $A$ o conjunto de fatos. Um **mundo** é uma descrição completa: diz, para cada coisa e cada par de coisas, a que tipos e relações pertencem. Um mundo é **modelo** de $T \cup A$ quando nenhuma frase de $T$ nem de $A$ é falsa nele.

Uma frase $q$ é **consequência** de $T \cup A$, escrito $T \cup A \models q$, quando $q$ é verdadeira em **todos** os modelos. Para uma pergunta com lacuna, $q(x)$, a **resposta certa** é o conjunto dos nomes $a$ tais que $T \cup A \models q(a)$.
:::

A palavra que decide tudo é "todos". Uma resposta só é certa se nenhuma situação compatível com o que você escreveu a desmente. Quando alguns modelos dizem sim e outros dizem não, a resposta honesta é "não dá para saber".

A definição também separa duas coisas que o código curto juntou. Verificar se a relação existe em `modelo` testa o **vocabulário**: há palavras para fazer a pergunta? Verificar se $T \cup A \models q(a)$ testa a **teoria com os dados**: há resposta? A primeira condição é necessária. Não é suficiente, como veremos em "Quebre de propósito".

## Três definições, três consequências para quem projeta
A área não tem uma definição única. As três abaixo discordam em algo que muda o trabalho.

| Quem | O que é uma ontologia | O que isso pede de você |
|---|---|---|
| Gruber | uma especificação explícita de uma conceitualização | escrever o que o grupo supõe, com o menor compromisso que sirva |
| Guarino | uma teoria lógica que dá conta do significado pretendido de um vocabulário | aproximar, com axiomas, o que as pessoas querem dizer |
| Grüninger e Fox | uma descrição formal de coisas, propriedades, relações e restrições, avaliada pelas perguntas que responde | começar pelas perguntas e terminar provando que são respondidas |

Gruber trata a ontologia como objeto de projeto, com critérios que competem entre si. Um deles é o compromisso mínimo: afirmar o menos possível sobre o mundo, o suficiente para que as partes troquem conhecimento. Ele também avisa que adotar uma ontologia comum garante consistência entre as partes, e não que alguém saiba responder a tudo [@gruber1995, p. 2 e 3 do relatório].

Guarino acha a definição de Gruber incompleta. Uma relação, diz ele, não é a lista dos pares que valem hoje; é a regra que diz quais pares valeriam em cada situação possível. A ontologia só alcança isso de modo indireto. Seus axiomas deixam passar um conjunto de mundos, e o melhor que se pode fazer é aproximá-lo do conjunto que o grupo tinha em mente [@guarino1998, p. 3 e 4].

```svg alt="Três regiões, uma dentro da outra: todos os mundos imagináveis, os que os axiomas permitem e, menor, os que o grupo quis dizer. Um ponto vermelho fica entre as duas últimas: uma sala que conduz uma oficina" legenda="O ponto vermelho é permitido e não foi desejado. Cada axioma novo aperta a região azul; a verde só existe na cabeça de quem combinou o significado."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="10" y="10" width="380" height="242" rx="10" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><ellipse cx="200" cy="146" rx="172" ry="92" fill="#1e3a5f" stroke="#6aaeff" stroke-width="3"/><ellipse cx="238" cy="160" rx="100" ry="48" fill="#123a2e" stroke="#34d399" stroke-width="3"/><g font-size="16" text-anchor="middle"><text x="200" y="36" fill="#a9b7c6">todos os mundos imagináveis</text><text x="200" y="94" fill="#6aaeff" font-weight="700">o que os axiomas permitem</text><text x="238" y="156" fill="#34d399" font-weight="700">o que o grupo</text><text x="238" y="178" fill="#34d399" font-weight="700">quis dizer</text></g><g><circle cx="78" cy="146" r="8" fill="#fb8b8b"/><path d="M78 154V206" stroke="#fb8b8b" stroke-width="2"/><rect x="24" y="206" width="136" height="28" rx="6" fill="#0f1419" stroke="#fb8b8b"/><text x="92" y="225" font-size="15" text-anchor="middle" fill="#fb8b8b">sala conduz</text></g></svg>
```

O desenho explica um fracasso comum em integração. Dois sistemas usam as mesmas palavras e até axiomas compatíveis, e ainda assim querem dizer coisas diferentes: os conjuntos permitidos se cruzam, e os pretendidos não [@guarino1998, p. 7]. Nenhum teste automático entre os dois arquivos mostra isso. Quem mostra é uma pergunta concreta, respondida pelas duas equipes, com o mesmo caso na mão.

### Onde os três discordam na prática
Para Gruber, axioma demais atrapalha, pois cada um afasta um possível usuário. Para Guarino, axioma de menos atrapalha, pois deixa passar mundos absurdos. Os dois têm razão em condições diferentes, e o próprio Guarino oferece a saída: uma ontologia **de referência**, detalhada, consultada para resolver dúvidas de significado; e outra **leve**, usada pelos sistemas no dia a dia por quem já concorda sobre o significado [@guarino1998, p. 6]. As perguntas de competência dizem de qual das duas você precisa.

## As perguntas nasceram em uma empresa simulada
O método veio do projeto TOVE, da Universidade de Toronto, que modelava empresas: atividades, recursos, custos, autoridade. Em 1995, Michael Grüninger e Mark Fox descreveram o procedimento em seis passos [@gruninger1995, p. 2 e 3]:

1. cenários que motivam a ontologia, contados como problemas reais;
2. perguntas de competência informais, em língua comum;
3. vocabulário em lógica;
4. as mesmas perguntas, agora escritas com esse vocabulário;
5. axiomas, acrescentados até que as perguntas tenham resposta;
6. teoremas que dizem em que condições as respostas são completas.

Dois detalhes costumam se perder quando o método é resumido.

**Toda peça precisa de uma pergunta.** Para cada objeto, atributo, relação ou axioma proposto, deve existir antes uma pergunta que o exija [@gruninger1995, p. 3]. É a regra que retirou a cor da sala no desafio desta aula.

**Só perguntas de consulta não chegam.** Os autores escrevem que uma ontologia em que todas as perguntas são consultas diretas não está bem projetada. As perguntas devem formar camadas, em que as de cima usam as respostas das de baixo [@gruninger1995, p. 3]. "Quem conduz a oficina?" é de baixo. "Quem pode substituir Nara na quinta, em uma sala com rampa?" é de cima.

Trabalhos recentes datam a primeira menção em 1996, em um artigo de Uschold e Grüninger [@keet2024, p. 2; @lippolis2025, p. 3]. O texto de abril de 1995 já traz o nome, o procedimento e exemplos. A diferença de um ano pesa pouco. A lição é maior: vale abrir a fonte, porque o conselho sobre camadas está lá e raramente é repetido.

## Nem toda pergunta serve ao mesmo fim
Keet e Khan separam as perguntas pelo trabalho que fazem [@keet2024, p. 5 a 10]. Os exemplos do centro cultural são desta aula.

| Tipo | Para que serve | Exemplo no centro cultural | Quem responde |
|---|---|---|---|
| Escopo | dizer do que a ontologia trata | "Que oficinas existem?" | pode nem ter resposta ainda |
| Validação | testar o conteúdo | "Que oficinas acontecem em sala com rampa?" | a ontologia com os dados |
| Fundamento | encaixar um tipo em categorias gerais | "Uma oficina se desenrola no tempo, como um evento?" | quem modela |
| Relação | decidir como uma relação se comporta | "Se A substitui B, B substitui A?" | quem modela |
| Propriedade do tipo | saber se o tipo é permanente | "Toda instrutora é instrutora a vida inteira?" | quem modela |

A distinção resolve uma briga frequente. Uma pergunta de escopo pode ser vaga, pois serve para conversar. Uma pergunta de validação precisa caber na linguagem escolhida e ter resposta; se não couber, nunca será testada, e mantê-la na lista de testes só engana [@keet2024, p. 6 e 7].

Há também o que parece pergunta de competência e não é. "Uma sala pode conduzir uma oficina?" verifica uma restrição. Keet e Khan a colocam entre as consultas de verificação de regras [@keet2024, p. 14]. Ela merece um teste, só que em outra lista: a das regras de validação, que veremos adiante.

::: debate Pergunta é consulta ou é pedido de explicação?
Na prática mais comum, a pergunta vira uma consulta: procura-se um padrão e devolve-se uma lista. Segundo Keet e Khan, Guizzardi e Guarino contestam esse uso. Para eles, o valor da pergunta está em pedir uma explicação, e tratá-la como busca desperdiça isso [@keet2024, p. 3].

A tese por trás é que um diagrama não explica a si mesmo. Os dois autores propõem revelar o que, no mundo, torna verdadeira cada relação desenhada [@guizzardi2023, p. 1 e 8]. Em "Nara conduz Violão", o que torna a frase verdadeira? Um contrato? Um semestre? Ter dado a primeira aula? Se for um contrato, talvez falte um tipo `Contrato`, com início e fim.

As duas leituras convivem bem em momentos diferentes. A explicação ajuda a **descobrir** o modelo. A consulta ajuda a **testá-lo** toda noite. Essa divisão é da aula, não dos autores.
:::

## Cinco vizinhos com que a ontologia é confundida
| Vizinho | O que ele diz | O que falta para ser ontologia |
|---|---|---|
| Glossário | o que cada palavra significa, em prosa | relações e regras que uma máquina confira |
| Taxonomia | o que é subtipo do quê | relações além de "é um" |
| Esquema de banco | que dados cabem em cada coluna | significado independente daquele armazenamento |
| Grafo de conhecimento | quem está ligado a quem | o que os tipos e verbos querem dizer em geral |
| Camada de métricas | como se calcula um número | o que são as coisas contadas |

A fronteira com o glossário é a da aula [aula:linguagem]: lá a linguagem é combinada na conversa, aqui ela ganha forma verificável. O grafo com fatos, datas e caminhos é o assunto da próxima aula, [aula:grafoconhecimento]. A definição única de um número está em [aula:semantica].

Com o esquema de banco a diferença é mais sutil e mais importante. O documento de introdução da OWL 2, a linguagem de ontologias do W3C, avisa que ela não é uma estrutura de banco de dados. Um fato ausente do banco costuma ser tratado como falso. Na OWL, ele está em aberto [@owlintro, seção 2]. A próxima previsão testa essa diferença.

# imagine
## A planta acerta a ordem e esconde quem mora na casa
A comparação com a reforma acerta duas coisas. As perguntas vêm antes dos móveis. E a planta não é a casa: a mesma planta serve a várias casas, como a mesma ontologia serve a vários conjuntos de dados.

Ela engana em três pontos.

**A família está toda na sala.** A arquiteta ouve quem vai morar ali. Em uma empresa, quem fará a pergunta difícil daqui a dois anos ainda não foi contratado. Veremos que duas especialistas, lendo o mesmo pedido, escrevem listas de perguntas quase sem repetição entre si.

**A planta proíbe; o axioma nem sempre.** Uma parede impede a passagem. Um axioma de ontologia pode fazer o contrário do que se espera: em vez de barrar um registro estranho, tira conclusões dele. A parte "Linha a linha" mostra isso acontecendo.

**Falta na planta é visível.** Olhando o papel, percebe-se que não há banheiro. Em uma ontologia, a ausência não tem forma. Ela aparece quando alguém faz a pergunta que ninguém escreveu.

# preveja
## Entre o sim e o não há uma terceira resposta
Sabemos uma coisa: a Sala 1 tem rampa. Nada foi anotado sobre a Sala 2. Ela tem rampa?

O experimento constrói todos os mundos compatíveis com o que sabemos, usando duas salas e dois recursos. Depois faz a pergunta em cada um. Preveja as três respostas para a Sala 2: sem regra nenhuma; com a regra "há no máximo uma rampa"; e com o aviso "a lista está completa".

::: experimento Perguntar em todos os mundos possíveis
```python rodar
from itertools import combinations

sabidos = {("Sala 1", "Rampa")}
possiveis = [(s, r) for s in ("Sala 1", "Sala 2") for r in ("Rampa", "Piano")]


def mundos(regra):
    livres = [f for f in possiveis if f not in sabidos]
    for n in range(len(livres) + 1):
        for extra in combinations(livres, n):
            mundo = sabidos | set(extra)
            if regra(mundo):
                yield mundo


def responder(fato, regra):
    vistos = {fato in m for m in mundos(regra)}
    if vistos == {True}:
        return "sim"
    return "não" if vistos == {False} else "não sei"


aberta = lambda m: True
uma_rampa = lambda m: sum(r == "Rampa" for _, r in m) <= 1
fechada = lambda m: m == sabidos

for nome, regra in [
    ("sem regra", aberta),
    ("no máximo uma rampa", uma_rampa),
    ("lista completa", fechada),
]:
    n = len(list(mundos(regra)))
    print(f"{nome}: mundos possíveis = {n}")
    for sala in ("Sala 1", "Sala 2"):
        print("  ", sala, "->", responder((sala, "Rampa"), regra))
```
:::

Sem regra, há 8 mundos: três fatos em aberto, cada um presente ou ausente, dão $2^3$. Em quatro deles a Sala 2 tem rampa. A resposta é "não sei", e nenhum programa mais esperto mudaria isso, pois a informação não está lá.

Com a regra, os mundos com duas rampas desaparecem. O "não" passa a ser uma **dedução**, garantida em todos os mundos que sobraram. Com a lista completa, resta um mundo só, e o "não" vem de uma **promessa** de quem forneceu os dados.

As duas leituras têm nome. Na de **mundo aberto**, o que não foi dito está em aberto. Na de **mundo fechado**, o que não foi dito é falso. A maior parte dos bancos de dados trabalha na segunda; a OWL, na primeira [@owlintro, seção 2; @krotzsch2012, p. 10].

O código curto desta aula usa o mundo fechado sem avisar. `relacao in modelo` devolve falso quando a relação não está na lista. Para o vocabulário, isso é correto: a lista de relações é sua, e você sabe que está completa. Para os fatos sobre salas, quase nunca é. "Não há registro de rampa" e "não há rampa" levam uma pessoa que usa cadeira de rodas a decisões diferentes.

A escolha não é entre certo e errado. Ela segue uma pergunta: quem forneceu a lista garante que ela está completa? Se sim, feche. Se não, mostre "sem registro". O valor ausente em SQL, da aula [aula:null], é um parente próximo dessa terceira resposta.

## O que se sabe sobre quem erra ao modelar
Os erros de previsão nesse assunto foram observados, embora em estudos pequenos.

**O mundo aberto engana até quem estuda lógica.** Krötzsch, Simančík e Horrocks dão um exemplo: a ontologia cita um filho de Julia, e isso não impede que ela tenha três. Eles atribuem um número significativo de erros de modelagem a enganos desse tipo [@krotzsch2012, p. 12]. É a experiência dos autores, não uma medição.

**Tipos diferentes parecem separados sem que ninguém o diga.** Sem um axioma de disjunção, nada impede que algo seja pessoa e sala. O mesmo vale para nomes: a OWL não supõe que dois nomes sejam duas coisas [@owlintro, seções 4.3 e 4.7]. Em uma dissertação da Universidade Técnica de Viena, os erros mais comuns de iniciantes foram de legibilidade, de disjunção entre tipos, de relações inversas não declaradas e de confusão entre "e" e "ou" lógicos [@orsa2023, resumo].

**A experiência ajuda menos do que se espera.** Keet, Suárez-Figueroa e Poveda-Villalón passaram um detector automático em 406 ontologias: 23 de estudantes, 21 conhecidas e maduras e 362 enviadas por usuários. As diferenças entre os grupos foram pequenas. Os alertas mais comuns foram falta de descrições, de domínio e alcance, e problemas com inversas [@keet2013, p. 1 e 2]. Um alerta não é um erro confirmado, e a amostra veio de um só curso e de quem já usava a ferramenta.

**A dificuldade percebida é um sinal útil.** Em um estudo com 19 pessoas que verificaram se perguntas tinham resposta em ontologias, quanto mais difícil a tarefa parecia, menor foi o acerto, com correlação de $-0{,}47$ [@lippolis2025, p. 13]. São 20 perguntas, e a relação perde força quando se separam os casos em que um assistente deu sugestão errada. Ainda assim, há uma prática barata aí: peça a cada pessoa que marque de 1 a 5 a dificuldade, e reveja em dupla as notas altas.

# rodar
## Uma pergunta é tão fraca quanto a soma de suas peças
O laço da aula responde com "sim" ou "falta". Para planejar, convém um modelo com números. Suponha que uma pergunta exija $k$ peças: tipos, relações ou fatos. Suponha que cada peça esteja presente com probabilidade $p$, de modo independente. A pergunta só tem resposta completa se todas estiverem:

$$ \Pr[\text{resposta completa}] = p^k $$

::: experimento Quanto custa depender de muitas peças
O programa calcula $p^k$ e confere o resultado somando, uma a uma, todas as combinações de peça presente e ausente.
```python rodar
from itertools import product


def todas(p, k):
    return p**k


def conferir(p, k):
    total = 0
    for achou in product([True, False], repeat=k):
        peso = 1
        for a in achou:
            peso *= p if a else 1 - p
        total += peso * all(achou)
    return total


print("peças  p=0,95  p=0,90  p=0,70")
for k in (1, 2, 3, 5, 8):
    linha = [f"{todas(p, k):6.1%}" for p in (0.95, 0.9, 0.7)]
    assert all(abs(todas(p, k) - conferir(p, k)) < 1e-12 for p in (0.95, 0.9, 0.7))
    print(f"{k:5}", *linha, sep="  ")

print(f"meta de 90% com 5 peças: {0.9 ** (1 / 5):.1%} em cada")
```
:::

```svg alt="Três curvas que caem quando a pergunta exige mais peças. Com 8 peças, a de 95 por cento por peça chega a 66, a de 90 chega a 43 e a de 70 chega a 6" legenda="A altura é a chance de a pergunta ter resposta completa. O rótulo à direita é a cobertura de cada peça. De 95% para 90% parece pouco, e a diferença passa de 5 para 23 pontos com 8 peças."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><g stroke="#2b3a4d" stroke-width="1"><path d="M60 218H340"/><path d="M60 173H340"/><path d="M60 128H340"/><path d="M60 83H340"/><path d="M60 38H340"/></g><g font-size="15" fill="#a9b7c6" text-anchor="end"><text x="52" y="223">0%</text><text x="52" y="133">50%</text><text x="52" y="43">100%</text></g><g font-size="15" fill="#a9b7c6" text-anchor="middle"><text x="60" y="238">1</text><text x="100" y="238">2</text><text x="140" y="238">3</text><text x="180" y="238">4</text><text x="220" y="238">5</text><text x="260" y="238">6</text><text x="300" y="238">7</text><text x="340" y="238">8</text><text x="200" y="260">peças que a pergunta exige</text></g><polyline points="60,47.0 100,55.6 140,63.7 180,71.4 220,78.7 260,85.7 300,92.3 340,98.6" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="60" cy="47.0" r="4" fill="#34d399"/><circle cx="100" cy="55.6" r="4" fill="#34d399"/><circle cx="140" cy="63.7" r="4" fill="#34d399"/><circle cx="180" cy="71.4" r="4" fill="#34d399"/><circle cx="220" cy="78.7" r="4" fill="#34d399"/><circle cx="260" cy="85.7" r="4" fill="#34d399"/><circle cx="300" cy="92.3" r="4" fill="#34d399"/><circle cx="340" cy="98.6" r="4" fill="#34d399"/><text x="350" y="104" font-size="15" font-weight="700" fill="#34d399">95%</text><polyline points="60,56.0 100,72.2 140,86.8 180,99.9 220,111.7 260,122.3 300,131.9 340,140.5" fill="none" stroke="#facc15" stroke-width="3"/><circle cx="60" cy="56.0" r="4" fill="#facc15"/><circle cx="100" cy="72.2" r="4" fill="#facc15"/><circle cx="140" cy="86.8" r="4" fill="#facc15"/><circle cx="180" cy="99.9" r="4" fill="#facc15"/><circle cx="220" cy="111.7" r="4" fill="#facc15"/><circle cx="260" cy="122.3" r="4" fill="#facc15"/><circle cx="300" cy="131.9" r="4" fill="#facc15"/><circle cx="340" cy="140.5" r="4" fill="#facc15"/><text x="350" y="146" font-size="15" font-weight="700" fill="#facc15">90%</text><polyline points="60,92.0 100,129.8 140,156.3 180,174.8 220,187.7 260,196.8 300,203.2 340,207.6" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle cx="60" cy="92.0" r="4" fill="#fb8b8b"/><circle cx="100" cy="129.8" r="4" fill="#fb8b8b"/><circle cx="140" cy="156.3" r="4" fill="#fb8b8b"/><circle cx="180" cy="174.8" r="4" fill="#fb8b8b"/><circle cx="220" cy="187.7" r="4" fill="#fb8b8b"/><circle cx="260" cy="196.8" r="4" fill="#fb8b8b"/><circle cx="300" cy="203.2" r="4" fill="#fb8b8b"/><circle cx="340" cy="207.6" r="4" fill="#fb8b8b"/><text x="350" y="213" font-size="15" font-weight="700" fill="#fb8b8b">70%</text></svg>
```

Duas leituras saem daí. A primeira: com 90% de cada peça, uma pergunta de cinco peças fica completa em 59% dos casos. Um painel que mostra "90% dos campos preenchidos" descreve as peças, e quem pergunta sente as respostas. A segunda inverte a conta: para responder 90% das perguntas de cinco peças, cada peça precisa de 97,9%.

A independência é a hipótese frágil. Se as lacunas se concentram nas mesmas salas, a cobertura real das perguntas é melhor do que $p^k$; se cada equipe esqueceu uma peça diferente, pode ser pior. O modelo dá a ordem de grandeza e mostra o que medir: a **cobertura por pergunta**, e não a cobertura por campo.

### O mesmo efeito aparece em um teste com nove modelos de linguagem
Li, Wang, Garijo e Poveda-Villalón pediram a nove modelos de linguagem que propusessem o vocabulário exigido por 99 perguntas, tiradas de seis ontologias. O acerto global nos termos, medido por F1, ficou entre 59,1% e 66,5%. Contado por pergunta, 89,2% tinham ao menos um termo certo, a cobertura média era de 54,8%, e só 23,5% tinham todos os termos de que precisavam [@li2026, p. 11]. Quando a tarefa passou a exigir também os axiomas, a cobertura completa caiu para 2,1% [@li2026, p. 12].

A fórmula não explica esses números sozinha, pois termos da mesma pergunta não são independentes. Ela explica a direção: a medida global parece razoável, e a medida por pergunta desaba.

## Quantas perguntas ainda não foram feitas?
O programa da aula parte de três perguntas prontas. De onde elas vêm, e quando parar de procurar?

Alharbi, Tamma, Payne e de Berardinis fizeram um experimento controlado com um único pedido, sobre um acervo de música. Duas pessoas experientes escreveram perguntas sem se falar, 44 e 54. Outra pessoa preencheu modelos de frase, e dois modelos de linguagem geraram as suas. Três avaliadores julgaram as 204 perguntas [@alharbi2025, p. 4, 5 e 9].

| Origem | Perguntas | Aceitas pela maioria |
|---|---|---|
| Especialista 1 | 44 | 91% |
| Especialista 2 | 54 | 98% |
| Modelos de frase | 38 | 50% |
| GPT 4.1 | 26 | 85% |
| Gemini 2.5 Pro | 42 | 67% |

O resultado mais instrutivo está na comparação entre as duas especialistas. Mesmo pedido, perguntas aceitas nas duas listas, e a sobreposição foi de 15,3%. Foi a **maior** de todas as duplas [@alharbi2025, p. 13]. Os autores mediram a semelhança com um modelo de texto e um corte de 0,75, de modo que frases próximas podem ter sido contadas como diferentes.

::: experimento Uma conta de ecologia aplicada a perguntas
Biólogas estimam quantos peixes há em um lago com duas pescas: marcam os da primeira e contam quantos marcados voltam na segunda. A mesma ideia dá uma ordem de grandeza aqui. Com $n_1$ e $n_2$ perguntas em cada lista e $m$ em comum, o estimador de Chapman é
$$ \hat N = \frac{(n_1 + 1)(n_2 + 1)}{m + 1} - 1 $$
O estudo dá duas contagens para $m$: 20,5% das 44 são 9, e 11,1% das 54 são 6.
$$ \frac{45 \cdot 55}{10} - 1 \approx 247 \qquad \frac{45 \cdot 55}{7} - 1 \approx 353 $$
:::

Leia com cuidado. A conta é desta aula, e não do estudo. O estimador supõe que toda pergunta tem a mesma chance de ser lembrada, o que é falso: perguntas centrais ocorrem a todos. E o corte de semelhança altera $m$. O que se sustenta é qualitativo: duas listas quase disjuntas são sinal de que há muito fora das duas. A prática que decorre disso é pedir listas **separadas** a pessoas diferentes antes de reuni-las, e olhar a sobreposição. Se for alta, a busca está perto do fim.

Essa insegurança aparece no trabalho real. Entre 63 profissionais ouvidos em um levantamento liderado por pesquisadoras da Universidade Federal do Espírito Santo, a dificuldade mais citada, por 77,8%, foi garantir que as perguntas são as necessárias e suficientes [@monfardini2023, p. 10]. Metade, 50,8%, disse usar sempre perguntas de competência, e a falta de tempo foi o motivo mais citado para não usar, com 27% [@monfardini2023, p. 7]. A amostra foi por conveniência e tem muita gente da academia, como as autoras avisam [@monfardini2023, p. 11 e 15]. Como 84,1% não usavam ferramenta de apoio [@monfardini2023, p. 8 a 10], um arquivo de testes como o desta aula já é um avanço.

# linhas
## Da pergunta ao teste há cinco traduções, e cada uma pode perder algo
O dicionário `perguntas` liga uma frase a uma relação. Por trás dessa linha há um caminho mais longo. Siga uma pergunta do centro cultural até virar teste.

| Etapa | Resultado | O que costuma se perder |
|---|---|---|
| Frase de quem pergunta | "Dona Célia consegue fazer cerâmica aqui?" | o motivo: ela usa cadeira de rodas |
| Pergunta geral | "Que oficinas acontecem em sala com rampa?" | elevador, porta estreita, banheiro |
| Vocabulário | Oficina, Sala, Recurso, acontece_em, oferece | sinônimos: ateliê, espaço, estúdio |
| Consulta | oficinas ligadas a salas ligadas a rampa | datas: qual sala, em qual dia? |
| Caso com resposta esperada | "Cerâmica: não. Violão: sim." | o caso raro, que ninguém incluiu |

A última linha é a mais esquecida e a mais barata. Sem resposta esperada, o teste só prova que a consulta roda.

Quanto se perde no caminho? Wiśniewski, Potoniec, Ławrynowicz e Keet reuniram 234 perguntas de cinco ontologias e tentaram escrever a consulta de cada uma. Conseguiram com 131, ou 56%. Faltava vocabulário na ontologia ou a pergunta era vaga demais [@wisniewski2018, p. 14].

```svg alt="Barras por ontologia: tipos de dado, 13 de 14; substâncias, 9 de 11; demência, 60 de 107; vida selvagem, 7 de 14; software, 42 de 88" legenda="A parte azul é o que se conseguiu traduzir. As duas ontologias com mais perguntas ficaram perto da metade."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6">Perguntas que viraram consulta</text><text x="12" y="60" font-size="15" fill="#e6edf3">Tipos de dado</text><rect x="150" y="43" width="160" height="24" rx="4" fill="#17202c" stroke="#a9b7c6"/><rect x="150" y="43" width="148.6" height="24" rx="4" fill="#6aaeff"/><text x="318" y="60" font-size="15" font-weight="700" fill="#6aaeff"> 13 de 14</text><text x="12" y="100" font-size="15" fill="#e6edf3">Substâncias</text><rect x="150" y="83" width="160" height="24" rx="4" fill="#17202c" stroke="#a9b7c6"/><rect x="150" y="83" width="130.9" height="24" rx="4" fill="#6aaeff"/><text x="318" y="100" font-size="15" font-weight="700" fill="#6aaeff"> 9 de 11</text><text x="12" y="140" font-size="15" fill="#e6edf3">Demência</text><rect x="150" y="123" width="160" height="24" rx="4" fill="#17202c" stroke="#a9b7c6"/><rect x="150" y="123" width="89.7" height="24" rx="4" fill="#6aaeff"/><text x="318" y="140" font-size="15" font-weight="700" fill="#6aaeff"> 60 de 107</text><text x="12" y="180" font-size="15" fill="#e6edf3">Vida selvagem</text><rect x="150" y="163" width="160" height="24" rx="4" fill="#17202c" stroke="#a9b7c6"/><rect x="150" y="163" width="80.0" height="24" rx="4" fill="#6aaeff"/><text x="318" y="180" font-size="15" font-weight="700" fill="#6aaeff"> 7 de 14</text><text x="12" y="220" font-size="15" fill="#e6edf3">Software</text><rect x="150" y="203" width="160" height="24" rx="4" fill="#17202c" stroke="#a9b7c6"/><rect x="150" y="203" width="76.4" height="24" rx="4" fill="#6aaeff"/><text x="318" y="220" font-size="15" font-weight="700" fill="#6aaeff"> 42 de 88</text></svg>
```

Os autores mostram também que não há correspondência fixa entre frase e consulta. O mesmo formato de pergunta leva a consultas diferentes, e a mesma consulta atende a frases diferentes, porque a mesma ideia pode ser modelada de vários jeitos [@wisniewski2018, p. 2]. "Este programa é livre?" pode virar uma propriedade verdadeira ou falsa, ou uma ligação com um tipo de licença [@wisniewski2018, p. 3]. A consequência para o seu projeto: escreva a pergunta **antes** do modelo e com as palavras de quem pergunta. Se a frase já cita nomes de relações, ela descreve o modelo em vez de testá-lo.

## Fatos novos nunca retiram uma resposta certa
No mundo aberto, vale uma propriedade que o mundo fechado não tem.

::: teorema As respostas certas só crescem
Se $T \cup A \models q$ e $A \subseteq A'$, então $T \cup A' \models q$. O mesmo vale ao acrescentar axiomas.
:::
::: demonstracao
Seja $M$ um modelo qualquer de $T \cup A'$. Nele, toda frase de $T$ e de $A'$ é verdadeira. Como $A \subseteq A'$, toda frase de $A$ também é. Logo $M$ é modelo de $T \cup A$. Por hipótese, $q$ é verdadeira em todos os modelos de $T \cup A$, portanto em $M$. Como $M$ era qualquer, $T \cup A' \models q$. Para axiomas novos, troque os papéis de $T$ e $A$. $\blacksquare$
:::

A propriedade se chama monotonicidade, e é um resultado clássico da lógica. Ela explica por que o mundo aberto combina com dados que chegam de muitas fontes: nada do que você já concluiu precisa ser desfeito quando outra equipe acrescenta um registro.

No mundo fechado ela falha. "Quais salas **não** têm rampa?" devolve a Sala 2 hoje e deixa de devolver amanhã, quando alguém registra a rampa. Toda pergunta com "não", "nenhuma", "só" ou "quantas no total" depende de fechar o mundo em algum ponto. Marque essas perguntas na sua lista. São elas que precisam de uma resposta para "quem garante que a lista está completa?".

## Domínio e alcance tiram conclusões em vez de barrar
Aqui está a surpresa que mais custa em projetos reais. Na parte "Quebre de propósito", o registro trocado dizia que a Sala 2 conduz a oficina de violão. Quem conhece bancos de dados espera que declarar "quem conduz é uma pessoa" faça o sistema recusar o registro. Em RDFS e OWL, a declaração é um axioma: se algo conduz, **então** é uma pessoa.

::: experimento A sala que virou pessoa
O programa aplica as declarações de domínio (quem está na origem do verbo) e de alcance (quem está no destino). Preveja o que ele deduz sobre a Sala 2.
```python rodar
dominio = {"conduz": "Pessoa", "acontece_em": "Oficina"}
alcance = {"conduz": "Oficina", "acontece_em": "Sala"}
tipos = {
    ("Nara", "Pessoa"),
    ("Violão", "Oficina"),
    ("Sala 2", "Sala"),
}
fatos = [
    ("Nara", "conduz", "Violão"),
    ("Sala 2", "conduz", "Violão"),
]


def deduzir(tipos, fatos):
    novos = set(tipos)
    for origem, verbo, destino in fatos:
        novos.add((origem, dominio[verbo]))
        novos.add((destino, alcance[verbo]))
    return novos


tudo = deduzir(tipos, fatos)
print("deduzido:", sorted(tudo - tipos))


def choques(tipos, separados):
    return [(x, a, b) for a, b in separados for x, t in sorted(tipos) if t == a and (x, b) in tipos]


print("sem disjunção:", choques(tudo, []))
print("com disjunção:", choques(tudo, [("Pessoa", "Sala")]))
```
:::

O sistema não recusou nada. Deduziu que a Sala 2 é uma pessoa, e continuou satisfeito. Só com o axioma de disjunção, "nada é pessoa e sala", aparece uma contradição. E uma contradição tem um efeito radical. Se não existe modelo, qualquer frase é verdadeira em todos os modelos, por falta de contraexemplo. Uma ontologia inconsistente responde "sim" a tudo.

```svg alt="O mesmo fato, Sala 2 conduz Violão, segue dois caminhos. Na dedução, a sala vira pessoa. Na validação, o registro volta com o motivo" legenda="Mesma frase, duas tarefas. À esquerda, a regra acrescenta conhecimento. À direita, a regra cobra que ele já exista."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="60" y="12" width="280" height="42" rx="9" fill="#3b3413" stroke="#facc15" stroke-width="2"/><text x="200" y="39" font-size="16" font-weight="700" text-anchor="middle" fill="#e6edf3">Sala 2 conduz Violão</text><path d="M130 56L104 88M270 56L296 88" stroke="#a9b7c6" stroke-width="3"/><rect x="12" y="92" width="180" height="74" rx="9" fill="#1e3a5f" stroke="#6aaeff" stroke-width="2"/><g text-anchor="middle"><text x="102" y="118" font-size="17" font-weight="700" fill="#6aaeff">Dedução</text><text x="102" y="146" font-size="15" fill="#e6edf3">quem conduz é pessoa</text></g><path d="M102 168v28M96 189l6 8 6-8" stroke="#a9b7c6" stroke-width="3" fill="none"/><rect x="12" y="202" width="180" height="74" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g text-anchor="middle" font-size="15" fill="#e6edf3"><text x="102" y="232">Sala 2 vira</text><text x="102" y="256">pessoa</text></g><rect x="208" y="92" width="180" height="74" rx="9" fill="#123a2e" stroke="#34d399" stroke-width="2"/><g text-anchor="middle"><text x="298" y="118" font-size="17" font-weight="700" fill="#34d399">Validação</text><text x="298" y="146" font-size="15" fill="#e6edf3">exige tipo Pessoa</text></g><path d="M298 168v28M292 189l6 8 6-8" stroke="#a9b7c6" stroke-width="3" fill="none"/><rect x="208" y="202" width="180" height="74" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><g text-anchor="middle" font-size="15" fill="#e6edf3"><text x="298" y="232">o registro volta</text><text x="298" y="256">com o motivo</text></g><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M130 56L104 88V198"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.8s" repeatCount="indefinite" path="M270 56L296 88V198"/></circle></svg>
```

## Validar é outra tarefa, com outra pergunta por trás
O conserto da aula compara o tipo registrado com o tipo exigido e recusa o que não bate. Isso é **validação**, e o W3C tem uma linguagem para ela, a SHACL.

Bogaerts, Jakubowski e Van den Bussche explicam a diferença com precisão. Para a OWL, os dados são uma **teoria**: frases que restringem os mundos possíveis. Para a SHACL, os dados são **um mundo**: uma descrição que já está dada. A tarefa da OWL é deduzir; a da SHACL é verificar se aquele mundo obedece às regras. Eles acrescentam uma nuance: a SHACL fecha o mundo quanto às relações, e não quanto à existência de outras coisas [@bogaerts2022, p. 3].

| | Dedução (OWL) | Validação (SHACL) |
|---|---|---|
| Os dados são | frases sobre muitos mundos possíveis | um mundo só |
| "Toda oficina tem sala", e falta a sala | há uma sala, não se sabe qual | erro: falta a sala |
| "Quem conduz é pessoa", e a origem é uma sala | a sala é pessoa | erro: tipo errado |
| Resultado | conhecimento novo | relatório de violações |
| Serve para | juntar fontes incompletas | aceitar ou recusar um lote |

O mesmo artigo sustenta que a SHACL é, no fundo, uma lógica de descrição, a família em que a OWL se apoia [@bogaerts2022, p. 1]. Os defensores de cada lado às vezes as tratam como rivais. A leitura dos autores é mais útil: mesma linguagem de fundo, tarefas diferentes. Um projeto pode usar as duas, primeiro validando o que entra e depois deduzindo.

Você não precisa de SHACL para aplicar a ideia. Uma regra de validação é uma consulta que deveria devolver **zero** linhas.

::: experimento Duas regras do modelo escritas em SQL
Há três defeitos plantados. A primeira regra procura ligações que o modelo não permite. A segunda procura oficinas sem sala. Ache os três antes de rodar.
```sql rodar
CREATE TABLE coisa (nome VARCHAR, tipo VARCHAR);
INSERT INTO coisa VALUES
  ('Nara', 'Pessoa'), ('Ivo', 'Pessoa'),
  ('Violão', 'Oficina'), ('Cerâmica', 'Oficina'),
  ('Sala 2', 'Sala');
CREATE TABLE fato (
  origem VARCHAR, verbo VARCHAR, destino VARCHAR);
INSERT INTO fato VALUES
  ('Nara', 'conduz', 'Violão'), ('Sala 2', 'conduz', 'Violão'),
  ('Violão', 'acontece_em', 'Sala 2'),
  ('Ivo', 'conduz', 'Cerâmica'), ('Lia', 'conduz', 'Cerâmica');
CREATE TABLE modelo (de VARCHAR, verbo VARCHAR, para VARCHAR);
INSERT INTO modelo VALUES
  ('Pessoa', 'conduz', 'Oficina'),
  ('Oficina', 'acontece_em', 'Sala');

SELECT 'ligação proibida' AS regra, f.origem AS onde,
       coalesce(o.tipo, 'sem tipo') AS achado
FROM fato AS f
LEFT JOIN coisa AS o ON o.nome = f.origem
LEFT JOIN coisa AS d ON d.nome = f.destino
WHERE NOT EXISTS (
  SELECT 1 FROM modelo AS m
  WHERE m.de = o.tipo AND m.verbo = f.verbo AND m.para = d.tipo)
UNION ALL
SELECT 'oficina sem sala', c.nome, 'nenhuma'
FROM coisa AS c
WHERE c.tipo = 'Oficina' AND NOT EXISTS (
  SELECT 1 FROM fato AS f
  WHERE f.origem = c.nome AND f.verbo = 'acontece_em')
ORDER BY regra, onde;
```
:::

Lia aparece porque conduz uma oficina e não foi cadastrada como nada. A Sala 2 aparece pela troca de ordem. A oficina de cerâmica aparece pela ausência: não há registro errado, há um registro que falta. Regras de presença só fazem sentido no mundo fechado, e por isso a OWL não as oferece: a introdução da OWL 2 avisa que não há como exigir que uma informação esteja escrita [@owlintro, seção 2].

A decisão de bloquear, alertar ou separar o que falhou é a da aula [aula:gate].

::: limite O que a norma de validação deixa em aberto
Uma regra pode citar a si mesma: "uma sala segura é ligada só a salas seguras". A SHACL de 2017 deixa o efeito dessas regras recursivas a cargo de cada programa [@shacl, seção 3.4.3]. Oito anos depois, um grupo com autores das comunidades de Web Semântica e de bancos de dados registra que ainda não há consenso sobre o significado delas [@ahmetaj2025, p. 2]. Se o seu modelo precisa disso, teste no programa que vai usar.
:::

## Por dentro de um deduzidor: marcar tipos até nada mudar
Como um programa conclui algo sobre **todos** os mundos, se eles são infinitos? Para uma família de axiomas chamada EL, há um método que nunca olha para os mundos. Ela só permite "é um", "e também" e "tem ao menos um". Baader, Brandt e Lutz mostraram que uma versão mais rica, a EL++, continua tratável em tempo polinomial, e que quase todo acréscimo usual além dela estraga isso [@baader2005, p. 1].

Reescreva cada axioma em uma de quatro formas, criando nomes novos se preciso:

1. todo $A$ é $B$;
2. quem é $A$ e também $B$ é $C$;
3. todo $A$ tem ao menos uma ligação $r$ com um $B$;
4. quem tem uma ligação $r$ com um $A$ é $B$.

O método guarda, para cada nome $X$, um conjunto $S(X)$ de tipos que se sabe conterem $X$, e pares $R(r)$ de nomes ligados. Começa com $S(X) = \{X\}$ e $R(r)$ vazio. Aplica as formas enquanto algo mudar:

- forma 1: se $A \in S(X)$, ponha $B$ em $S(X)$;
- forma 2: se $A, B \in S(X)$, ponha $C$ em $S(X)$;
- forma 3: se $A \in S(X)$, ponha $(X, B)$ em $R(r)$;
- forma 4: se $(X, Y) \in R(r)$ e $A \in S(Y)$, ponha $B$ em $S(X)$.

::: experimento Quem descobriu que a aula de violão é acessível?
Ninguém escreveu que a aula de violão é acessível. O programa parte de seis axiomas e mostra cada dedução, com o motivo.
```python rodar
# (A, B): todo A é B
simples = [("AulaDeViolão", "Oficina"), ("SalaTérrea", "Sala")]
# (A, r, B): todo A tem ao menos uma ligação r com um B
existe = [
    ("AulaDeViolão", "acontece_em", "SalaTérrea"),
    ("SalaTérrea", "oferece", "Rampa"),
]
# (r, A, B): quem tem ligação r com um A é B
volta = [
    ("oferece", "Rampa", "LugarAcessível"),
    ("acontece_em", "LugarAcessível", "EmLugarAcessível"),
]
# (A, B, C): quem é A e também B é C
juntos = [("Oficina", "EmLugarAcessível", "OficinaAcessível")]


def saturar():
    nomes = {n for a, b in simples for n in (a, b)}
    nomes |= {n for a, _, b in existe for n in (a, b)}
    s = {n: {n} for n in nomes}
    ligas, motivo, mudou = set(), [], True
    while mudou:
        mudou = False
        for a in sorted(nomes):
            novos = [(b, "A é B") for x, b in simples if x in s[a]]
            novos += [(c, "junção") for x, y, c in juntos if x in s[a] and y in s[a]]
            novos += [
                (c, f"por {r}")
                for r, x, c in volta
                for de, q, alvo in sorted(ligas)
                if de == a and q == r and x in s[alvo]
            ]
            for tipo, por in novos:
                if tipo not in s[a]:
                    s[a].add(tipo)
                    motivo.append((a, tipo, por))
                    mudou = True
            for x, r, b in existe:
                if x in s[a] and (a, r, b) not in ligas:
                    ligas.add((a, r, b))
                    mudou = True
    return motivo


for a, tipo, por in saturar():
    print(f"{a} é {tipo}  ({por})")
```
:::

A última linha é a resposta para a pergunta de três relações do desafio da aula, obtida sem que nenhuma sala ou pessoa tenha sido cadastrada. É uma conclusão sobre tipos: vale para toda aula de violão, inclusive as que ainda não existem.

::: teorema O método para, e acerta
Com $n$ nomes e $m$ relações, o método faz no máximo $n^2(1 + m)$ acréscimos. Ao parar, $B \in S(X)$ se e somente se todo $X$ é $B$ em todos os modelos.
:::
::: demonstracao
**Para.** Nada é retirado. Há no máximo $n^2$ pares (nome, tipo) e $n^2 m$ ligações. Cada volta útil acrescenta ao menos um.

**Não inventa.** Mostramos, por indução nos passos, que em todo modelo: (a) se $B \in S(X)$, todo $X$ é $B$; (b) se $(X, Y) \in R(r)$, todo $X$ tem ligação $r$ com algum $Y$. No início só há $X \in S(X)$, e (a) vale. As formas 1 a 3 preservam (a) e (b) pela leitura direta do axioma. Na forma 4, todo $X$ tem ligação $r$ com algum $Y$ por (b), esse $Y$ é $A$ por (a), e então o axioma diz que $X$ é $B$.

**Não esquece.** Suponha que o método parou e $B \notin S(X)$. Construímos um modelo em que algum $X$ não é $B$. As coisas desse mundo são os próprios nomes. A coisa $Z$ é do tipo $A$ quando $A \in S(Z)$, e $Z$ tem ligação $r$ com $Y$ quando $(Z, Y) \in R(r)$. Os axiomas valem ali. Forma 1: se $Z$ é $A$, então $A \in S(Z)$, e como nada mais muda, $B \in S(Z)$. A forma 2 é igual. Forma 3: se $Z$ é $A$, então $(Z, B) \in R(r)$, e a coisa $B$ é do tipo $B$, pois $B \in S(B)$. Forma 4: se $Z$ tem ligação $r$ com $Y$, e $Y$ é $A$, então $A \in S(Y)$ e $B \in S(Z)$. É um modelo. Nele a coisa $X$ é do tipo $X$ e não é do tipo $B$. $\blacksquare$
:::

O resultado para a linguagem completa é de Baader, Brandt e Lutz [@baader2005, p. 3 e 4]; a prova acima é da aula e cobre as quatro formas, sem negação. O truque da terceira parte merece atenção: **um único mundo**, feito de nomes, serve de contraexemplo para tudo o que não foi deduzido. É por isso que não é preciso olhar para os outros. Quando a linguagem ganha "ou", esse mundo único deixa de existir, e o programa passa a ter de explorar casos.

## Cada palavra a mais na linguagem tem um preço
A OWL 2 completa é muito mais expressiva que a EL, e a norma informa quanto isso custa no pior caso. Ela define três recortes, chamados perfis, para quem precisa de garantia [@owlperfis, seções 1 e 5].

| Linguagem | Verificar consistência, no pior caso | Feita para |
|---|---|---|
| OWL 2 (semântica direta) | N2EXPTIME-completo | expressar quase tudo, com risco de demora |
| Perfil EL | PTIME-completo | muitos tipos, como vocabulários de saúde |
| Perfil QL | NLOGSPACE-completo | muitos fatos em banco relacional |
| Perfil RL | PTIME-completo | regras sobre fatos |

PTIME é a classe do que se resolve em tempo polinomial. N2EXPTIME admite tempo duas vezes exponencial, $2^{2^n}$, com escolhas de sorte. São limites de pior caso, medidos no tamanho total de axiomas e fatos. Ontologias reais costumam ficar longe do pior caso, e nada na tabela diz quanto a sua vai demorar.

O perfil QL tem uma propriedade útil para esta parte do curso. A pergunta pode ser reescrita com os axiomas dentro dela e enviada a um banco relacional comum, sem mexer nos dados [@owlintro, seção 10.2]. Se "Instrutora" e "Monitora" são subtipos de "Pessoa", a pergunta por pessoas vira uma união de três consultas.

A regra prática é antiga e vale aqui: escolha a linguagem mais pobre que responda às suas perguntas. As perguntas de competência dizem qual é.

## Relação com mais de dois participantes vira um tipo
O modelo da aula só tem relações entre dois. A pergunta "Quem conduz Violão **nas quintas, neste semestre**?" traz dia e período. Onde guardá-los?

Em RDF e OWL, uma relação liga exatamente duas coisas. Uma nota do W3C trata o caso, e o primeiro padrão que propõe é criar um tipo para a própria relação [@nary, padrão 1]. Em vez de Nara `conduz` Violão, aparece uma coisa nova, a **Turma**, que liga Nara, Violão, a sala, o dia e o período.

| Desenho | Responde | Não responde |
|---|---|---|
| Pessoa `conduz` Oficina, Oficina `acontece_em` Sala | quem conduz, onde acontece | em que sala Nara dá a aula de quinta |
| Turma `tem_instrutora` Pessoa, `é_de` Oficina, `usa` Sala, `no_dia` Dia | as três | nada disso falta |

A primeira linha esconde uma perda de informação. Se Violão tem duas turmas, com Nara na Sala 1 e Ivo na Sala 2, as relações separadas guardam {Nara, Ivo} e {Sala 1, Sala 2}. Ao juntar, saem quatro combinações, duas delas falsas. É o mesmo defeito da junção que multiplica linhas, da aula [aula:joindup], agora dentro do modelo.

A nota conta como a necessidade costuma surgir: descobre-se depois que uma relação que parecia ter dois participantes precisava de mais um [@nary, casos de uso]. As perguntas antecipam essa descoberta. Se uma delas traz "quando", "desde", "segundo quem" ou "com que certeza", a relação está pedindo para virar tipo.

## Crescer sem mudar o que já era resposta
A ontologia vai receber axiomas de outras equipes. O teorema do começo garante que nada se perde. Não garante que nada **apareça**. Uma equipe acrescenta "toda oficina livre de degraus acontece no térreo" para uso próprio, e relatórios antigos passam a incluir oficinas do segundo andar que têm elevador.

::: definicao Extensão conservadora
$T'$ contém $T$. A extensão é **conservadora** quando toda frase do tipo "todo $A$ é $B$", escrita só com o vocabulário de $T$, que decorre de $T'$ já decorria de $T$ [@ghilardi2006, p. 188]. A definição original admite também tipos compostos no lugar de $A$ e $B$; aqui ficamos com os nomes.
:::

Ghilardi, Lutz e Wolter propuseram essa verificação com uma pergunta no título: estraguei a minha ontologia? Para uma lógica de descrição com "e", "ou" e "não", a ALC, mostraram que ela é decidível e 2EXPTIME-completa, mais difícil do que as tarefas comuns. O algoritmo ainda devolve um exemplo do que mudou [@ghilardi2006, p. 187]. Para a sua equipe, uma regra parcial custa muito menos.

::: teorema Definir por cima é seguro
Nas quatro formas desta aula, acrescente axiomas das formas 1, 2 e 4 cuja conclusão seja sempre um nome **novo**. A extensão é conservadora.
:::
::: demonstracao
Rode o método na ontologia estendida e observe só os nomes antigos $X$. Um axioma novo acrescenta a $S(X)$ um nome novo, e nunca um antigo. Os axiomas antigos têm premissas antigas, então um nome novo em $S(X)$ não ativa nenhum deles. As ligações que partem de $X$ vêm só da forma 3, que não foi acrescentada, e levam a nomes antigos, para os quais vale o mesmo argumento. Logo a parte antiga de $S(X)$ é a mesma antes e depois. Pelo teorema do método, as conclusões "todo $X$ é $B$" com nomes antigos são as mesmas. $\blacksquare$
:::

Em palavras de projeto: outra equipe pode criar `OficinaParaIdosos` a partir dos seus tipos sem pedir licença. Quando o axioma dela **conclui** algo sobre um tipo seu, a mudança precisa passar por você. É a mesma fronteira que os contratos de dados desenham entre quem publica e quem usa, na aula [aula:contrato]. Para os demais casos, há um teste barato: guarde as respostas de todas as perguntas antes da mudança e compare depois.

# quebre
## O teste passa e a resposta não existe
O laço da aula mostra "responde" quando a relação está no modelo. Três defeitos atravessam esse teste.

**O caminho não encaixa.** `conduz` vai de Pessoa a Oficina; `oferece` vai de Sala a Recurso. As duas relações existem. Uma pergunta que use só as duas, "que pessoas conduzem oficinas com rampa?", não tem por onde passar, pois falta `acontece_em`. Verificar relações uma a uma não vê o buraco. É preciso verificar que o destino de cada passo é o tipo de origem do seguinte.

**O vocabulário existe e os dados não.** A relação `oferece` está no modelo e nenhuma sala foi preenchida. O teste de vocabulário passa para sempre.

**A resposta existe e está errada.** A consulta devolve uma lista plausível, e quem perguntou discorda. Só a comparação com uma resposta esperada, dada por essa pessoa, revela isso.

São três testes diferentes: há palavras, há dados, a resposta confere. Um relatório honesto mostra as três colunas para cada pergunta.

## Suas perguntas pegariam um erro plantado?
Uma lista de perguntas que passa pode ser boa ou pode ser frouxa. Há um modo de saber: estrague a ontologia de propósito e veja se alguma pergunta reclama. É o **teste de mutação**, vindo da engenharia de software. Na Universidade Federal do Paraná, Alex Porn e Leticia Peres definiram oito tipos de estrago para ontologias em OWL e propõem usar perguntas de competência como casos de teste [@porn2017, p. 3 e 4].

::: experimento Dez estragos e quatro perguntas
Duas perguntas esperam "sim": a aula de violão é em lugar livre de degraus? A sala térrea é? Duas esperam que a frase **não** decorra: toda oficina é livre? Toda sala é térrea? Cada linha estraga um axioma. `falta` quer dizer que um "sim" sumiu; `sobra`, que apareceu uma conclusão indevida.
```python rodar
base = [
    ("é", "Violão", "Oficina"),
    ("é", "Térrea", "Sala"),
    ("tem", "Violão", "acontece_em", "Térrea"),
    ("tem", "Térrea", "oferece", "Rampa"),
    ("quem", "oferece", "Rampa", "LugarLivre"),
    ("quem", "acontece_em", "LugarLivre", "EmLugarLivre"),
    ("junto", "Oficina", "EmLugarLivre", "OficinaLivre"),
]


def deduz(axiomas, x, alvo):
    s, ligas, antes = {}, set(), -1
    while antes != sum(map(len, s.values())) + len(ligas):
        antes = sum(map(len, s.values())) + len(ligas)
        for n in {x} | {b for _, _, b in ligas}:
            t = s.setdefault(n, {n})
            for a in axiomas:
                if a[0] == "é" and a[1] in t:
                    t.add(a[2])
                elif a[0] == "junto" and {a[1], a[2]} <= t:
                    t.add(a[3])
                elif a[0] == "tem" and a[1] in t:
                    ligas.add((n, a[2], a[3]))
                elif a[0] == "quem" and any(
                    de == n and r == a[1] and a[2] in s.get(b, {b}) for de, r, b in ligas
                ):
                    t.add(a[3])
    return alvo in s[x]


sim = [("Violão", "OficinaLivre"), ("Térrea", "LugarLivre")]
nao = [("Oficina", "OficinaLivre"), ("Sala", "Térrea")]

estragos = {f"sem: {' '.join(a)}": [b for b in base if b != a] for a in base}
for a in base[:2]:
    virado = [("é", a[2], a[1]) if b == a else b for b in base]
    estragos[f"virado: {' '.join(a)}"] = virado
estragos["frouxo: Oficina vira OficinaLivre"] = [
    *base[:-1],
    ("é", "Oficina", "OficinaLivre"),
]

for nome, axiomas in estragos.items():
    falta = any(not deduz(axiomas, *p) for p in sim)
    sobra = any(deduz(axiomas, *p) for p in nao)
    print(
        f"{nome:44} {'falta' if falta else '-':6}",
        "sobra" if sobra else "-",
    )
```
:::

As duas perguntas de "sim" pegam sete dos dez estragos. Os que elas perdem são os piores: axiomas que concluem **demais**. Com as duas de "não", sobe para nove. O que sobrou, "toda sala térrea é uma sala", não é defendido por ninguém. Ou falta uma pergunta, ou o axioma é como a cor da sala no desafio da aula.

A lição sobre perguntas de "não" tem apoio em escala. Álvez, Lucio e Rigau testaram versões de uma ontologia geral com mais de 7.000 perguntas, separadas em testes de verdade e de falsidade. Versões anteriores deduziam que mesas podem comer e não deduziam que pessoas podem raciocinar [@alvez2015, p. 1]. Eles usam três resultados, passa, não passa e **desconhecido**, porque o programa pode não terminar [@alvez2015, p. 3]. Seu relatório de testes também merece essa terceira cor.

Escrever e rodar esses testes à mão cansa, e a falta de ferramenta integrada é o motivo que Fiorela Ciroku dá, em sua tese na Universidade de Bolonha, para que a etapa seja esquecida. Ela propõe rodá-los junto com o repositório de código [@ciroku2023, resumo].

## As perguntas também podem se contradizer
A família do começo da aula pode pedir uma parede e uma abertura no mesmo lugar. Com perguntas acontece igual, e o conflito fica escondido porque cada uma parece razoável.

Camila Bezerra da Silva estudou esse problema em seu doutorado na Universidade Federal de Pernambuco. Um exemplo dela, em resumo: a resposta de uma pergunta diz que só a pizza margherita tem cobertura; a de outra diz que sorvete tem cobertura de limão; e alguém declarou que sorvete não é pizza. Juntas, as respostas tornam impossível a existência de qualquer sorvete [@bezerra2019, p. 88 a 90]. A ferramenta da tese transforma cada resposta em axiomas, chama um deduzidor e aponta **quais perguntas** causaram o choque.

A ideia é forte: achar a contradição antes de haver ontologia, quando corrigir custa uma conversa. A evidência é inicial. O questionário de avaliação teve 8 participantes, cinco deles alunos de uma turma, e mediu opinião [@bezerra2019, p. 102]. A própria autora lista entre as ameaças a amostra pequena e a sua presença durante o experimento [@bezerra2019, p. 99].

## Duas áreas, uma palavra, e ninguém quer soltá-la
Bezerra trata de respostas que se contradizem dentro da lógica. Em uma empresa, a contradição costuma vir com crachá. A cena é composta e fictícia, com números inventados.

O conselho de uma editora pergunta: "quantos **títulos** novos lançamos no ano?". Yolanda, dos direitos autorais, responde 17. Cassiano, do comercial, responde 43. O conselho pede "o número certo" até quinta, e Inaê, que desenha a ontologia, ganha o problema.

Inaê pede a cada um um caso, e não uma definição. O mesmo romance saiu em capa dura, em bolso e em formato digital. Para Yolanda, é um título: houve um contrato com a autora. Para Cassiano, são três: há três preços e três códigos de venda. No total, a casa tem 812 obras contratadas e 1.946 itens à venda. E há uma caixa com três romances: um item só, com três obras dentro.

As duas contas estão certas. São duas coisas com o mesmo nome.

### O que cada um perde se a palavra mudar
**Cassiano** tem meta de 40 títulos novos por ano, e 43 a cumprem. Se "título" passar a ser a obra, ele termina o ano com 17, sem ter vendido um livro a menos. A equipe dele também é avaliada por isso.

**Yolanda** tem 812 contratos assinados com a palavra "título". Se ela passar a ser o item, cada autora pode perguntar, com razão, se a caixa de três conta uma vez ou três.

Nenhum dos dois diz isso na reunião. Cassiano fala em "linguagem do mercado", e Yolanda, em "rigor". Inaê percebe quando pergunta: "o que deixa de funcionar para você se a palavra for do outro?". É uma pergunta de competência também, feita sobre a palavra.

### Como outra equipe saiu desse lugar
David Ribes e Geoffrey Bowker acompanharam por três anos cientistas da Terra que montavam ontologias comuns. Em uma das reuniões, a disputa era entre dois nomes para um período geológico. Um era o mais usado na instituição maior, e o outro, na especialidade que faria a pesquisa. Decidir a palavra era decidir **de quem** era o conhecimento que o modelo guardaria [@ribes2009, p. 11 e 12 do manuscrito].

Os autores descrevem quatro saídas que os modeladores propunham [@ribes2009, p. 12 do manuscrito]. Os exemplos da editora são nossos.

| Saída | Na editora | O que custa |
|---|---|---|
| Subir para um termo mais geral | "publicação" serve aos dois | não responde ao conselho: 17 ou 43? |
| Acordo de trabalho, válido para uma pergunta | "neste relatório, título é obra" | a próxima pergunta reabre a briga |
| Deixar para depois | quinta-feira chega sem número | o conselho escolhe por eles |
| Representar a divergência no modelo | os dois sentidos entram, com nomes diferentes | mais tipos, e uma tradução para manter |

A quarta era uma promessa que os pesquisadores **não viram em uso** ali. Em outra disputa, sobre cores de mapa, o grupo guardou as duas convenções e deixou cada pessoa escolher [@ribes2009, p. 11 e 12 do manuscrito]. E nem sempre houve saída: em uma reunião que eles não presenciaram, o encontro teria acabado sem acordo [@ribes2009, p. 11 do manuscrito]. É um projeto só, de cientistas, observado de perto. Ninguém ali tinha meta de vendas, e em uma empresa a parte do dinheiro pesa mais.

### A palavra sai do modelo e fica na tela
Inaê propõe dois tipos, `Obra` e `Edição`, com `Edição contém Obra`. A caixa de três romances deixa de ser exceção. "Título" **não entra** no modelo comum. Nas telas de cada área, ele continua, com uma nota: "título, em Direitos, é Obra; no Comercial, é Edição".

O relatório do conselho passa a trazer dois números com nome próprio: 17 obras novas e 43 edições novas. E a proposta tem uma condição que não é técnica. A meta de Cassiano precisa ser reescrita como "40 edições" **antes** de a ontologia entrar no ar, e quem assina a meta é a direção. Sem isso, pedir que ele aceite o modelo é pedir que aceite um corte.

O preço: a editora perde a frase curta, "quantos títulos?", e quem chega precisa aprender três palavras em vez de uma. Alguém mantém a tradução. E o conselho, que queria um número, recebe dois e uma explicação.

::: exercicio Escreva a definição que os dois assinam
Em um hospital-escola, o Ensino conta como "aluno" quem está matriculado, e a Segurança, quem tem crachá válido. Há 640 matrículas e 705 crachás. A diretoria pede "o número de alunos". Escreva uma resposta de até seis frases que as duas áreas assinariam.
:::
::: solucao
Uma versão: "Temos 640 pessoas matriculadas e 705 com crachá de estudante válido. Os números respondem a perguntas diferentes: quem estuda aqui e quem pode entrar. A diferença mínima é de 65 crachás sem matrícula, e pode ser maior, se houver matriculados sem crachá. No modelo, usaremos 'matrícula' e 'autorização de acesso', e cada área mantém a sua tela. Para vagas de estágio, use o primeiro; para lotação do prédio, o segundo. Ensino e Segurança vão conferir as duas listas até o dia 20, e respondem juntos por essa conta."

**Correção, de 0 a 5.** Dá os dois números com nomes diferentes (1). Diz a que decisão cada um serve (1). Não chama nenhum de errado (1). Percebe que 65 é o mínimo de crachás sem matrícula, e não o total de diferenças (1). Diz quem confere e até quando (1).
:::

**Um degrau acima.** Uma principal, ao ver duas áreas brigando por uma palavra, procura o que está pendurado nela: uma meta, um contrato, um orçamento. Uma diretora percebe que a briga foi criada por uma meta escrita com uma palavra que ninguém definiu, e que quem assinou a meta é quem pode encerrá-la.

## Papel não é tipo, e trocar os dois apaga pessoas
Um erro resiste a todos os testes acima. Alguém escreve "Instrutora é subtipo de Pessoa", o que está certo, e guarda as pessoas em `Instrutora`. Em julho, Nara deixa de dar aulas. O registro sai de `Instrutora`. Nara deixou de existir?

O critério vem da filosofia. Um tipo é **rígido** quando tudo o que pertence a ele pertence enquanto existir: ser pessoa. É **antirrígido** quando qualquer membro poderia deixar de pertencer sem deixar de existir: ser estudante, ser instrutora. Segue uma regra que se confere à mão: um tipo rígido não pode ser subtipo de um antirrígido, pois nenhuma pessoa nasce e morre estudante [@keet2020, p. 103 e 104]. A tese de Giancarlo Guizzardi, defendida na Universidade de Twente, construiu sobre distinções como essa uma teoria para avaliar linguagens de modelagem inteiras [@guizzardi2005, p. 28 a 35].

Na prática, transforme o papel em relação com período: Nara `conduz` Violão, de março a julho. A pessoa fica, a ligação termina. É a ponte para [aula:grafoconhecimento].

## Uma nota alta pode vir de quem responde sempre "sim"
Verificar se uma ontologia responde a centenas de perguntas cansa, e a tentação de entregar isso a um modelo de linguagem é grande. O maior conjunto de dados que lemos para essa tarefa tem 1.393 casos: em 1.204 a pergunta está respondida, em 189 não [@lippolis2025, p. 6].

::: experimento O avaliador que nunca lê
Antes de olhar qualquer resultado, calcule a nota de quem responde "sim" a tudo. O F1 combina acertos e omissões de cada classe, e a média das duas classes dá o mesmo peso ao "não", que é raro.
```python rodar
def f1(vp, fp, fn):
    return 2 * vp / (2 * vp + fp + fn) if vp else 0.0


sim, nao = 1204, 189
total = sim + nao

# quem responde "sim" para tudo
acerto = sim / total
f_sim = f1(vp=sim, fp=nao, fn=0)
f_nao = f1(vp=0, fp=0, fn=nao)
print(f"acerto: {acerto:.1%}")
print(f"F1 do sim: {f_sim:.2f}, F1 do não: {f_nao:.2f}")
print(f"F1 médio das duas classes: {(f_sim + f_nao) / 2:.2f}")

# quem erra 1 em cada 5, nas duas classes
vp, vn = 0.8 * sim, 0.8 * nao
f_sim = f1(vp, fp=nao - vn, fn=sim - vp)
f_nao = f1(vn, fp=sim - vp, fn=nao - vn)
print(f"acerto de 80%: F1 médio {(f_sim + f_nao) / 2:.2f}")
```
:::

Quem nunca lê acerta 86,4%. A média de F1 mostra o truque: 0,46. Agora os resultados do estudo no conjunto completo: 0,48 para o GPT-4o, 0,58 para o o3-mini e 0,66 para o o1-preview [@lippolis2025, p. 12]. O artigo compara com um sorteio, que dá 0,43. A comparação com "sempre sim" é desta aula e deixa o primeiro modelo quase no nível de quem não lê. As aulas do nível 12 tratam desses modelos; aqui interessa a lição de medida: compare sempre com a resposta mais preguiçosa.

### Quando a sugestão ajuda e quando atrapalha
O mesmo estudo pôs 19 pessoas de oito instituições para verificar 20 perguntas, metade com sugestão de um modelo. Com sugestão certa, o acerto foi de 70,5% para 83,2%. Com sugestão errada, caiu de 71,9% para 43,9%. No total, a diferença não foi estatisticamente significativa [@lippolis2025, p. 12].

Dá para tirar daí um ponto de equilíbrio. Se o assistente acerta uma fração $c$ das vezes, o efeito médio é

$$ 12{,}7\,c - 28{,}1\,(1 - c) $$

pontos, que só é positivo quando $c$ passa de 28,1 / 40,8, cerca de 69%. A conta é da aula e supõe que os dois efeitos não mudem com a taxa de acerto, o que é duvidoso: quem percebe muitos erros passa a desconfiar. Os autores sugerem conferir a consulta proposta contra a ontologia antes de mostrá-la [@lippolis2025, p. 14]. É uma boa regra geral: a parte que uma máquina confere não deve chegar a uma pessoa sem conferência.

### Gerar perguntas é mais fácil do que gerar as certas
Modelos de linguagem também escrevem perguntas a partir de uma ontologia pronta. Alharbi, Tamma, Grasso e Payne mostram que isso recupera quase todas as perguntas originais, com cobertura acima de 95% nas combinações testadas, e produz muitas a mais: em um caso, 4.536 perguntas brutas para uma ontologia de jogos [@alharbi2023, p. 6]. Serve para entender uma ontologia que chegou sem documentação.

Para projetar uma nova, o caminho é circular. Perguntas tiradas do modelo sempre têm resposta no modelo. Elas não revelam o que falta, e revelar o que falta era o motivo de escrevê-las.

## Avaliar é raro, até onde a ontologia é levada a sério
Na área biomédica, com décadas de investimento em vocabulários comuns, Amith e colegas examinaram uma amostra de 200 ontologias de um grande repositório. Só 15 tinham alguma avaliação documentada no artigo que as apresentou [@amith2018, resumo]. Pode ter havido avaliação sem registro; para quem quer reusar, dá no mesmo.

A falta de motivo registrado tem o mesmo efeito. Jordana Salamon mapeou, em sua dissertação na Universidade Federal do Espírito Santo, abordagens para integrar ontologias existentes. Só uma, 7% do conjunto, usava perguntas de competência, e nenhuma partia de objetivos [@salamon2018, p. 56]. Ela defende que as perguntas dizem o alcance de uma ontologia, e não o porquê dela, e propõe derivá-las de um modelo de objetivos [@salamon2018, p. 17]. Uma versão mínima disso cabe em uma coluna: ao lado de cada pergunta, escreva **que decisão** muda com a resposta.

## "Triplicou o acerto" depende de com que se compara
Um argumento atual a favor das ontologias vem de testes com modelos de linguagem. Sequeda, Allemang e Jacob deram 43 perguntas de seguros ao GPT-4. Escrevendo SQL a partir das definições das tabelas, ele acertou 16,7%. Escrevendo consultas a partir de uma ontologia ligada às mesmas tabelas, 54,2% [@sequeda2023, p. 9 e 10].

::: limite O que esse resultado prova
O ganho é real naquele teste. Três cuidados antes de levá-lo para uma decisão de compra. O teste usou um modelo só, com um pedido direto, sem exemplos [@sequeda2023, p. 8 e 17]. A ontologia continha contexto de negócio que as definições das tabelas não tinham; os próprios autores concluem que o decisivo é investir em contexto, e a ontologia foi a forma escolhida para fornecê-lo [@sequeda2023, p. 15]. E o experimento rodou na plataforma da empresa em que eles trabalhavam, que vende esse tipo de solução [@sequeda2023, p. 7].

A pergunta que falta é outra: com o **mesmo** contexto escrito como comentários nas tabelas, quanto da diferença some? O artigo não testa isso. Você pode testar com dez perguntas suas.
:::

## Quando parar antes da ontologia formal
Uma ontologia formal cobra em três moedas: alguém que a mantenha, uma linguagem que a equipe aprenda e reuniões para decidir significados. Considere ficar com uma lista de perguntas, um glossário e regras de validação em SQL quando:

- um só sistema usa os dados, e a mesma equipe os produz e consome;
- nenhuma pergunta precisa de dedução, isto é, toda resposta está escrita em algum registro;
- ninguém aceita ser responsável por decidir o que é uma "oficina".

O terceiro item é o que mais pesa. Os axiomas registram um acordo. Sem quem possa fechar o acordo, a ontologia vira mais uma opinião em arquivo. Esses critérios são julgamento de projeto desta aula; não encontramos, nesta busca, um estudo controlado que compare os dois caminhos.

# agora
## Exercícios do básico ao de qualificação
Tente cada um antes de abrir a solução. Os números foram conferidos com execução.

::: exercicio Traduzir uma pergunta inteira
Dona Célia pergunta: "Quem da minha rua faz aula na mesma sala que eu?". Escreva os tipos, as relações e o caminho. Que peça não existe no modelo da aula? Qual é o caso com resposta esperada?
:::
::: solucao
Tipos: Pessoa, Rua, Oficina, Sala. Relações: Pessoa `mora_em` Rua, Pessoa `frequenta` Oficina, Oficina `acontece_em` Sala. O caminho sai de Célia por `frequenta` e `acontece_em` até a sala e volta, ao contrário, por `acontece_em` e `frequenta` até outras pessoas. Um segundo caminho, por `mora_em`, exige a mesma rua.

Faltam `mora_em`, `frequenta` e o tipo Rua. Um caso de teste: Célia e Ivo moram na Rua das Flores e usam a Sala 2 em oficinas diferentes; Lia usa a Sala 2 e mora em outra rua. Esperado: Ivo.

O caso revela duas decisões que a frase esconde. Célia deve aparecer na própria resposta? E "mesma sala" vale em dias diferentes? Pergunte a ela. Note ainda que endereço é dado pessoal, e a pergunta merece a análise da aula [aula:lgpd] antes de entrar no modelo.
:::

::: exercicio Sim, não ou não sei
Axiomas: quem conduz é pessoa; nada é pessoa e sala. Fatos: Nara conduz Violão; Torre é uma sala. No mundo aberto, responda: (a) Nara é pessoa? (b) Torre conduz Violão? (c) Só Nara conduz Violão? (d) Violão é uma oficina? Quais respostas mudam se os fatos forem uma lista completa?
:::
::: solucao
(a) Sim: decorre do primeiro axioma. (b) Não: se conduzisse, seria pessoa, e é sala. É um "não" garantido, sem fechar o mundo. (c) Não sei: nada impede que outra pessoa também conduza. (d) Não sei: nenhum axioma fala do destino de `conduz`.

Com lista completa, (c) vira "sim" e (d) vira "não", pois nenhum registro diz que Violão é uma oficina. O caso (d) mostra o risco de fechar cedo: a resposta "não" é falsa na vida real e nasceu de um cadastro que faltou.
:::

::: exercicio Marcar tipos à mão
Axiomas: toda Monitora é Pessoa; toda Monitora acompanha alguma Criança; quem acompanha uma Criança é Cuidadora; quem é Pessoa e Cuidadora é ContatoDeEmergência. Aplique o método das quatro formas a partir de Monitora. Depois diga por que não se conclui que toda ContatoDeEmergência é Monitora.
:::
::: solucao
$S(\text{Monitora})$ começa com Monitora. Forma 1: entra Pessoa. Forma 3: a ligação (Monitora, Criança) entra em `acompanha`. Forma 4: Criança está em $S(\text{Criança})$, então entra Cuidadora. Forma 2: Pessoa e Cuidadora estão lá, então entra ContatoDeEmergência. Nada mais muda.

$S(\text{ContatoDeEmergência})$ contém só o próprio nome. No mundo feito de nomes, a coisa ContatoDeEmergência não é Monitora, e isso é um contraexemplo. Em palavras: os axiomas dizem o que torna alguém contato de emergência, e não que esse seja o único caminho.
:::

::: exercicio A regra que faltou
Escreva, em SQL, uma terceira regra de validação para o experimento desta aula: nenhuma oficina pode ter duas salas. Ela faz sentido no mundo aberto?
:::
::: solucao
```sql rodar
CREATE TABLE fato (
  origem VARCHAR, verbo VARCHAR, destino VARCHAR);
INSERT INTO fato VALUES
  ('Violão', 'acontece_em', 'Sala 2'),
  ('Violão', 'acontece_em', 'Sala Dois'),
  ('Cerâmica', 'acontece_em', 'Sala 1');

SELECT origem, count(DISTINCT destino) AS salas
FROM fato WHERE verbo = 'acontece_em'
GROUP BY origem HAVING count(DISTINCT destino) > 1;
```
Na validação, dois nomes contam como duas salas, e a oficina é devolvida como erro. Em OWL, o axioma "no máximo uma sala" levaria a outra conclusão: Sala 2 e Sala Dois são **a mesma sala**. Sem a declaração de que os nomes se referem a coisas diferentes, essa é a dedução correta. Aqui, por acaso, ela é a verdade: alguém escreveu o nome por extenso.
:::

::: exercicio O menor modelo que responde a tudo
Cada pergunta $q$ exige um conjunto de relações $R_q$, e só um. (1) Prove que existe um único menor modelo que responde a todas. (2) Agora suponha que uma pergunta possa ser respondida por caminhos alternativos: "como falo com ela?" serve com telefone **ou** com e-mail. Mostre que o menor modelo pode não ser único.
:::
::: solucao
(1) Seja $U$ a união dos $R_q$. $U$ responde a todas, pois contém cada $R_q$. Se $M$ responde a todas, então $R_q \subseteq M$ para todo $q$, logo $U \subseteq M$. Portanto $U$ está contido em todo modelo suficiente: é o menor, e único.

É isso que o desafio da aula calcula. `usadas` é $U$, e `modelo - usadas` é o que sobra.

(2) Uma pergunta só, com alternativas {telefone} e {e-mail}. Há dois menores, de tamanho 1. Com muitas perguntas desse tipo, achar o menor é o problema de escolher um conjunto que toque todas as listas de alternativas, conhecido como conjunto de acerto mínimo, difícil no caso geral. A lição de projeto: alternativas em uma pergunta são uma **decisão** a tomar com quem perguntou, e não um detalhe para o programa resolver.
:::

::: exercicio Nível de qualificação: escolher o que cabe no orçamento
Há tempo para manter só $k$ relações. Cada pergunta exige um conjunto delas. Queremos responder ao maior número de perguntas. (1) Mostre, com um exemplo, que acrescentar a cada passo a relação que mais aumenta o número de perguntas respondidas pode ficar longe do melhor. (2) Prove que decidir se é possível responder a pelo menos $t$ perguntas com $k$ relações é NP-completo. (3) O que isso muda no seu trabalho?
:::
::: solucao
(1) O programa compara a escolha passo a passo com a busca completa.
```python rodar
from itertools import combinations

perguntas = {
    "qual é o telefone": {"tem_telefone"},
    "quanto custa": {"tem_preço"},
    "de que cor é a sala": {"tem_cor"},
    "quem ensina quem": {"conduz", "frequenta"},
    "quem usa cada sala": {"frequenta", "acontece_em"},
    "quem precisa da chave": {"conduz", "acontece_em"},
    "quem avisar se a sala fechar": {
        "conduz",
        "frequenta",
        "acontece_em",
    },
}
relacoes = sorted(set().union(*perguntas.values()))


def respondidas(modelo):
    return [q for q, pede in perguntas.items() if pede <= set(modelo)]


def gulosa(limite):
    modelo = set()
    while len(modelo) < limite:
        resto = [r for r in relacoes if r not in modelo]
        modelo.add(
            max(
                resto,
                key=lambda r: len(respondidas(modelo | {r})),
            )
        )
    return modelo


for limite in range(1, len(relacoes) + 1):
    melhor = max(
        combinations(relacoes, limite),
        key=lambda m: len(respondidas(m)),
    )
    print(
        limite,
        "relações:",
        "melhor",
        len(respondidas(melhor)),
        "| gulosa",
        len(respondidas(gulosa(limite))),
    )
```
Com três relações, a escolha passo a passo pega telefone, preço e cor, que rendem uma pergunta cada, e responde 3. As três relações `conduz`, `frequenta` e `acontece_em` não rendem nada sozinhas, e juntas respondem 4. Com quatro ou cinco relações a distância é de duas perguntas. O ganho está na combinação, e quem olha um passo por vez não o vê.

(2) O problema está em NP: dado o conjunto de $k$ relações, contam-se em tempo polinomial as perguntas contidas nele.

Para a dificuldade, partimos do problema do clique, NP-completo: dado um grafo $G$ e um número $k$, há $k$ vértices ligados todos entre si? Crie uma relação para cada vértice de $G$ e, para cada aresta $\{u, v\}$, uma pergunta que exige $u$ e $v$. Peça $t = k(k-1)/2$ perguntas com $k$ relações. A construção é polinomial.

Se $G$ tem clique de tamanho $k$, escolha as relações dos seus vértices: as $k(k-1)/2$ arestas entre eles são perguntas respondidas. Na outra direção, suponha $k$ relações, ou menos, respondendo a $t$ perguntas. As perguntas respondidas são arestas entre os vértices escolhidos. Entre $j$ vértices há no máximo $j(j-1)/2$ arestas, então $j = k$ e todas as arestas existem. Os vértices formam um clique. $\blacksquare$

(3) Não há receita rápida que sempre ache o melhor, a menos que P = NP. Na prática, listas de perguntas têm dezenas de relações, e bons programas de busca dão conta de tamanhos assim. O maior ganho vem de outro lugar: agrupe as perguntas que dividem relações e decida por grupo. Dar peso a cada pergunta, pela decisão que ela apoia, não facilita o problema e melhora a resposta.
:::

## Um roteiro de pesquisa que cabe em quatro semanas
**Pergunta.** No seu contexto, quantas perguntas uma segunda pessoa acrescenta, e quantas delas mudam o modelo?

**Por que interessa.** O estudo que encontramos com listas independentes tem duas pessoas, um pedido e um domínio [@alharbi2025]. Não mede o efeito das perguntas novas sobre o modelo.

**Método.**
1. Semana 1: escolha um pedido real e curto. Convide quatro pessoas: duas que conhecem o trabalho e duas que conhecem os dados. Cada uma escreve perguntas sozinha, por 40 minutos.
2. Semana 2: duas pessoas juntam as perguntas de mesmo sentido, separadamente, e registram quando discordam. Calcule a sobreposição de cada dupla e a estimativa de Chapman.
3. Semana 3: construa o modelo com a primeira lista. Acrescente uma lista por vez, em ordens diferentes, e conte tipos e relações novos.
4. Semana 4: leve as perguntas sem resposta a quem decide, e registre quantas mudariam uma decisão.

**Ameaças.** Quatro pessoas não formam uma amostra. Quem junta as perguntas influencia a sobreposição. E perguntas escritas sob observação tendem a ser mais comportadas do que as de um dia ruim de trabalho.

**O que mudaria a conclusão.** Se a segunda lista trouxer muitas perguntas e nenhuma relação nova, a diversidade está na redação, e uma pessoa atenta seria suficiente.

# lembrar
## O que está provado, o que foi medido e o que é escolha
| Afirmação | De que tipo é | Até onde vale |
|---|---|---|
| Fatos novos não retiram respostas certas | teorema | mundo aberto, lógica clássica |
| O método das quatro formas para e acerta | teorema | axiomas das quatro formas |
| Escolher relações com orçamento é NP-completo | teorema | pior caso |
| 131 de 234 perguntas viraram consulta | medida | cinco ontologias, um grupo de autores |
| Duas pessoas coincidem em 15,3% das perguntas | medida | um pedido, corte de semelhança de 0,75 |
| Sugestão errada derruba o acerto em 28 pontos | medida | 19 pessoas, 20 perguntas |
| "Comece pelas perguntas" | recomendação de método | apoiada por prática e opinião; sem experimento que a compare |

A última linha merece honestidade. As perguntas de competência são recomendadas há três décadas. Quem as usa relata benefícios: 92,1% dizem que ajudam a definir o alcance e 82,5% que ajudam na avaliação [@monfardini2023, p. 10]. Relato de quem já escolheu usar não é prova de efeito, e as autoras pedem que o método seja comparado com outras formas de levantar requisitos [@monfardini2023, p. 12 e 16]. O mais perto de um experimento que lemos é o de escrever testes antes dos axiomas: em um estudo com usuários, quem usou a ferramenta de testes cometeu menos erros e gastou menos tempo do que com o editor comum [@keet2018, resumo]. Compara ferramentas; não compara trabalhar com e sem perguntas.

::: debate Uma ontologia grande para todos ou várias pequenas?
Guarino defende concordar em um nível alto comum, pois juntar ontologias locais pode produzir acordo aparente [@guarino1998, p. 7]. A prática de equipes autônomas vai na direção contrária: cada contexto com o seu modelo e traduções explícitas entre eles, como na aula [aula:contexto2].

As duas posições respondem a custos diferentes. O nível comum compensa quando muitas fontes precisam ser consultadas **juntas**, e o preço é uma negociação longa. Modelos locais compensam quando cada equipe muda rápido, e o preço é manter as traduções. Perguntas de competência ajudam a decidir: conte quantas atravessam mais de uma equipe. Se forem poucas, traduza. Se forem a maioria, negocie o nível comum só com os tipos que elas citam.
:::

## Problemas em aberto e como atacá-los
::: aberto O que é uma boa pergunta?
Alharbi e colegas registram que não há consenso sobre uma definição de qualidade para perguntas de competência, e por isso medem várias características [@alharbi2025, p. 5]. Keet e Khan dizem que ainda não está claro como seria uma pergunta exemplar [@keet2024, p. 2].

*Como investigar.* Tome projetos encerrados, com as perguntas originais e o histórico do modelo. Meça se características da pergunta, como tamanho, vagueza e número de relações, antecipam mudanças posteriores no modelo. *Ameaça:* projetos que publicam as suas perguntas são os mais organizados. *Mudaria a conclusão:* se nenhuma característica do texto antecipar nada, a qualidade está na conversa que gerou a pergunta, e não na frase.
:::

::: aberto Do vocabulário à estrutura
No teste com nove modelos de linguagem, os nomes de tipos foram recuperados com F1 médio de 59,7%, e a hierarquia deduzida, com 16,7% [@li2026, p. 11]. Os autores apontam três fraquezas: hierarquias rasas, relações instáveis e perguntas atendidas pela metade [@li2026, p. 12].

*Como investigar.* Dê ao modelo, em vez de uma nova chance, o relatório de quais perguntas falharam e por qual peça. Compare com a mesma quantidade de tentativas às cegas. *Ameaça:* as ontologias do teste são públicas e podem ter sido vistas no treino. *Mudaria a conclusão:* ganho igual nos dois grupos mostraria que o efeito vem de tentar mais vezes.
:::

::: aberto O significado das regras que citam a si mesmas
Não há acordo sobre a semântica da SHACL recursiva [@ahmetaj2025, p. 2]. Há propostas diferentes, e elas podem discordar sobre o mesmo grafo.

*Como investigar.* Reúna regras recursivas reais e verifique em quantas as propostas divergem. *Ameaça:* quem sabe que a recursão é indefinida evita escrevê-la, e a coleta fica pequena. *Mudaria a conclusão:* se quase nunca divergirem nos casos reais, a escolha pode ser feita por custo de execução.
:::

## Como continuar estudando
Leia primeiro o artigo de Grüninger e Fox, de dez páginas, e refaça o procedimento com um assunto seu. Para a lógica, a introdução de Krötzsch, Simančík e Horrocks não supõe conhecimento prévio [@krotzsch2012]. O livro aberto de Maria Keet traz exercícios e os métodos de avaliação [@keet2020]. Depois escolha: a tese de Guizzardi, se a sua dúvida é o que significa cada tipo [@guizzardi2005]; ou o artigo que compara as três linguagens de regras para grafos, se a sua dúvida é como validar [@ahmetaj2025].

O próximo passo do curso está em [aula:grafoconhecimento]. Com os tipos e verbos combinados aqui, falta guardar quem fez o quê, quando, e perguntar por caminhos.
