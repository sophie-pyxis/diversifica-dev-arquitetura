# ideia
## O nome fala de corrupção, e o perigo é uma soma de pequenas concessões
Eric Evans deu nome ao padrão no livro sobre projeto guiado por domínio, no começo dos anos 2000, e o resumo que ele publicou depois descreve o perigo com precisão. Uma interface grande com um sistema de fora pode acabar esmagando a intenção do modelo de quem consome. Ele vai sendo mudado, um remendo por vez, até ficar parecido com o outro [@evans2015, p. 34]. Ninguém decide copiar o sistema antigo. Alguém compara um `03` em uma tela porque é sexta-feira. Alguém acrescenta um campo com o nome de lá para facilitar uma conferência. Cada passo é razoável.

::: definicao Camada anticorrupção
Uma camada que isola um sistema consumidor e lhe entrega o que outro sistema oferece **nos termos do modelo do consumidor**. Ela conversa com o outro pela interface que já existe, com pouca ou nenhuma mudança nele, e traduz em um ou nos dois sentidos [@evans2015, p. 34].
:::

Três detalhes dessa definição costumam se perder. A camada é do **consumidor**: quem está abaixo a constrói, paga e mantém. Ela traz **funcionalidade**, e não só dados: marcar e cancelar também passam por ela. E ela é uma resposta a uma situação de relacionamento. Evans a recomenda quando não há controle nem comunicação suficientes para um acordo melhor. Que acordos são esses, e como escolher entre eles, está em [aula:mapa]. Aqui supomos a escolha feita, e a pergunta passa a ser como construir a camada, como saber se ela funciona e como tirá-la.

"Corrupção", nesse nome, é um termo técnico para mistura de modelos. Não é um juízo sobre o sistema antigo nem sobre quem o fez. Vale repetir isso em voz alta na primeira reunião, porque as pessoas que sabem o que o `03` quer dizer estão na sala.

## A ideia de um intérprete no meio é mais velha
Em 1992, Gio Wiederhold propôs módulos entre os bancos de dados e as aplicações, os **mediadores**, com a tarefa de conciliar diferenças de representação e de estrutura [@wiederhold1992]. A diferença para a camada de Evans está em quem é servido. O mediador nasceu para muitos consumidores. A camada anticorrupção protege um modelo, o de quem a escreveu.

Essa diferença explica um conselho que parece contraditório. Quando muitos precisam da mesma tradução, o próprio Evans recomenda outro padrão: que o fornecedor abra um protocolo comum, em vez de cada um escrever o seu tradutor [@evans2015, p. 35]. Se a tradução passar a servir a empresa inteira, ela muda de nome e de dono. Os riscos dessa mudança são o assunto de [aula:canonico].

## O significado se perde de três maneiras, e o formato é só uma
A linha que chega de Vila Serena tem uma data sem traços, um nome cortado e um código. As três coisas parecem o mesmo problema. Aykut Firat, em tese de doutorado no MIT, estudou bancos de dados financeiros e separou as diferenças de significado em três tipos [@firat2003, p. 37-41]. Eles pedem trabalhos bem distintos:

| Tipo de diferença | O que muda | Em finanças, no estudo | Na agenda |
|---|---|---|---|
| **De contexto** | A mesma ideia, escrita de outro jeito | Vendas em moeda local ou em dólar | `20270105` ou `2027-01-05` |
| **De definição** | A ideia é outra, com o mesmo nome | Lucro com ou sem depreciação | "Consulta" inclui retorno, ou não? |
| **De época** | A definição mudou com o tempo | A receita da Exxon antes e depois de 1996 | O `03` de 2009 e o de 2027 |

A quarta coluna é da aula. O tamanho do problema surpreende. Firat comparou duas bases comerciais que descreviam as mesmas empresas. O número de empregados divergia em 40% dos casos, e o crescimento do lucro por ação em cinco anos, em 92%. Os fornecedores atribuíram as diferenças a definições e formas de apresentar, e não a erro de digitação [@firat2003, p. 36].

A primeira linha da tabela se resolve com uma função. A segunda exige uma conversa entre pessoas. A terceira exige a conversa e uma data. Equipes que orçam a camada olhando só para o formato descobrem as outras duas em produção.

```svg alt="Três salas empilhadas dentro de uma moldura chamada camada: fachada, tradutor e adaptador. A agenda nova fala só com a fachada, e só o adaptador fala com o sistema antigo" legenda="Siga o pedido de cima para baixo. A agenda não conhece o tradutor, e o tradutor não sabe onde o sistema antigo mora."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="8" y="40" width="84" height="150" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="50" y="108" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">agenda</text><text x="50" y="128" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">nova</text><rect x="112" y="28" width="176" height="222" rx="12" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="20" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">a camada</text><rect x="124" y="44" width="152" height="54" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200" y="67" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">fachada</text><text x="200" y="87" font-size="15" text-anchor="middle" fill="#e6edf3">fala a língua de casa</text><rect x="124" y="112" width="152" height="54" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="135" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">tradutor</text><text x="200" y="155" font-size="15" text-anchor="middle" fill="#e6edf3">liga os dois modelos</text><rect x="124" y="180" width="152" height="54" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="200" y="203" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">adaptador</text><text x="200" y="223" font-size="15" text-anchor="middle" fill="#e6edf3">sabe chegar lá</text><rect x="308" y="40" width="84" height="150" rx="9" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="350" y="108" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">sistema</text><text x="350" y="128" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">antigo</text><path d="M94 71L113.0 71.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M122 71L113.0 65.5L113.0 76.5z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M94 71L122 71"/></circle><path d="M200 98L200.0 102.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M200 111L205.5 102.0L194.5 102.0z" fill="#facc15"/><path d="M200 166L200.0 170.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M200 179L205.5 170.0L194.5 170.0z" fill="#facc15"/><path d="M278 207H298V170H300" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M308 170l-9 -6v12z" fill="#c084fc"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M278 207H298V170H306"/></circle><text x="200" y="276" font-size="15" text-anchor="middle" fill="#e6edf3">a agenda só enxerga a primeira sala</text></svg>
```

## Uma camada tem três peças, e misturá-las recria o problema
Fachadas, tradutores e adaptadores são as peças que Ian Cartwright, Rob Horn e James Lewis citam ao descrever camadas desse tipo [@cartwright2022b]. Evans acrescenta um cuidado: o tradutor deve ficar o mais solto possível do resto da camada [@evans2013, p. 5]. A aula usa estes papéis:

- A **fachada** fala a língua de casa. Ela oferece `proximas_consultas(paciente)`, e nunca `ler_tabela("TB_CONS")`.
- O **tradutor** converte um modelo no outro. É uma função pura: entra uma linha antiga, sai uma consulta, ou um erro.
- O **adaptador** sabe chegar ao outro sistema: endereço, protocolo, senha, arquivo noturno.

O código da primeira passada tem só o tradutor. Ele cabe em treze linhas e continua sendo o centro. Os outros dois aparecem quando a fonte deixa de ser um dicionário na memória e vira uma chamada que pode falhar.

A separação tem uma utilidade imediata. O tradutor se testa com uma lista de linhas, sem rede. O adaptador se testa contra o sistema antigo, poucas vezes. A fachada se testa com as perguntas da recepção. Quando uma consulta aparece errada, a primeira pergunta ("chegou errada, foi traduzida errada ou foi pedida errada?") tem três lugares onde procurar.

## Vizinhos que se confundem
| Ideia | O que ela resolve | O que ela não resolve | Aula |
|---|---|---|---|
| Adaptador, em portas e adaptadores | Encaixar uma tecnologia em uma porta | Dois modelos de negócio diferentes | [aula:hexagonal] |
| Tradutor de mensagens | Converter um formato em outro | Quem é dono do significado | [aula:tradutor] |
| Ambassador | Prazo, repetição, cifra | Nomes e códigos | [aula:ambassador] |
| Fachada de migração | Decidir para qual sistema vai o pedido | O que o pedido quer dizer | [aula:fachada] |
| Modelo canônico | Uma língua comum para muitos | Proteger o modelo de um só | [aula:canonico] |

Uma pergunta separa a camada anticorrupção das outras: **se eu apagar esta peça, que ideia de fora entra no meu código?** Se a resposta é "nenhuma, só perco o transporte", é um adaptador ou um ambassador. Se a resposta é uma lista de códigos, nomes e regras do outro, é ela.

# imagine
## A ficha na capa acerta no lugar e esconde o trabalho de fazê-la
**Onde acerta.** A conversão está em um lugar só. A cozinha nunca lê "pires". E quando aparece "uma mancheia", a confeitaria para e pergunta.

**Onde engana.** Uma xícara de farinha e uma xícara de mel têm pesos diferentes. A ficha da analogia diz "xícara, 120 gramas", e isso só vale para um ingrediente. Traduzir um código sem olhar para o resto da linha é o mesmo erro, e ele passa nos testes enquanto só houver farinha.

**O que esconde.** A avó está viva e atende o telefone. Em muitos sistemas antigos, a única pessoa que sabia o que era "uma mancheia" se aposentou. A parte cara da ficha nunca foi escrevê-la. Foi descobrir o que pôr nela. E a história também não diz quem avisa a neta quando a avó compra xícaras maiores.

# preveja
## "Temos a lista de códigos": ela costuma ser menor que o banco
A tabela da aula tem três códigos. A documentação do sistema antigo talvez liste oito. Quem abre o banco encontra onze. Três previsões falham com frequência nesse ponto, e a experiência da equipe não protege contra elas:

- **"A documentação está completa."** Ela descreve o que foi combinado no começo. Códigos criados em uma emergência, para um mutirão ou um convênio que durou seis meses, ficam no dado e fora do papel.
- **"Código que não aparece há anos não importa."** Ele volta no dia em que alguém reprocessa o histórico, e aí chega aos milhares.
- **"Se a tradução rodou para todas as linhas, está certa."** Rodar sem erro prova que todo código tinha uma entrada na tabela. Não prova que a entrada era a verdadeira. O defeito do valor padrão, na seção "Quebre de propósito", roda sem erro nenhum.

A primeira previsão pode ser medida antes de começar, e a seção "Veja rodar" mostra como.

## "Traduzir de volta é inverter o dicionário"
O desafio da primeira passada inverte a tabela e funciona, porque ela tem três códigos e três palavras. Fora do exemplo, isso é exceção. Um caso grande foi medido: a troca da classificação de doenças usada nos Estados Unidos, da CID-9 para a CID-10. As duas tabelas oficiais de conversão, a de ida e a de volta, não são o inverso uma da outra. Os cerca de 14 mil códigos antigos apontam para cerca de 18 mil dos 68 mil novos. Na volta, quase todos os 68 mil apontam para algum antigo [@boyd2013, Methods]. Quem inverte a tabela de ida deixa de fora perto de 50 mil códigos.

Ida e volta são **duas** traduções, com duas revisões. As condições em que uma desfaz a outra estão em [aula:tradutor].

## "A camada vai proteger o modelo"
Ela protege o que passa por ela. A previsão que falha é a de que **tudo** passará. Um relatório urgente lê a tabela antiga direto. Um serviço novo pede "só esse campo" cru. Um colega copia o tradutor para outro repositório. Seis meses depois, a camada está impecável e o `03` está em sete lugares. A proteção precisa ser conferida por uma máquina, e isso também tem programa, mais abaixo.

# rodar
## Quantos códigos ainda não apareceram? Dá para estimar com os que apareceram uma vez
Você tem uma amostra de linhas do sistema antigo e anotou todos os códigos que viu. A pergunta que importa para a segunda-feira é outra: **qual a chance de a próxima linha trazer um código que nunca vi?** Parece impossível responder sobre o que não se viu. Alan Turing e I. J. Good acharam um caminho durante a Segunda Guerra, e Good o publicou em 1953 [@good1953]. Conte os códigos vistos **exatamente uma vez** e divida pelo tamanho da amostra.

A intuição: um código visto uma única vez quase não foi visto. Se há muitos assim, há muitos outros que por pouco escaparam.

::: teorema O estimador exagera, e exagera pouco
Em uma amostra de $n$ linhas sorteadas de modo independente, seja $N_1$ o número de códigos vistos uma vez e $M_0$ a chance total dos códigos não vistos. Então
$$ 0 \;\le\; E\!\left[\frac{N_1}{n}\right] - E[M_0] \;\le\; \frac{1}{n} . $$
:::

::: demonstracao
Seja $p_s$ a chance do código $s$. Ele aparece exatamente uma vez com chance $n\,p_s (1-p_s)^{n-1}$. Somando e dividindo por $n$, $E[N_1/n] = \sum_s p_s (1-p_s)^{n-1}$. Ele não aparece com chance $(1-p_s)^n$, e então $E[M_0] = \sum_s p_s (1-p_s)^n$. A diferença é
$$ \sum_s p_s (1-p_s)^{n-1}\,[1 - (1-p_s)] = \sum_s p_s \cdot p_s (1-p_s)^{n-1} . $$
Cada termo é maior ou igual a zero. E $n\,p_s(1-p_s)^{n-1}$ é uma probabilidade, logo não passa de 1, o que dá $p_s(1-p_s)^{n-1} \le 1/n$. A soma fica no máximo $\frac{1}{n}\sum_s p_s = 1/n$.
:::

O programa inventa um sistema com 60 códigos, alguns comuns e muitos raros, e compara a estimativa com a verdade, que no mundo real ninguém conhece.

```python rodar
from collections import Counter
from random import Random

codigos = [f"{i:02}" for i in range(1, 61)]
pesos = [1 / i**2 for i in range(1, 61)]
total = sum(pesos)
chance = {c: p / total for c, p in zip(codigos, pesos)}


def amostra(n, semente):
    linhas = Random(semente).choices(codigos, pesos, k=n)
    vezes = Counter(linhas)
    unicos = sum(1 for v in vezes.values() if v == 1)
    falta = sum(chance[c] for c in codigos if c not in vezes)
    return len(vezes), unicos, unicos / n, falta


print("linhas  códigos vistos  vistos 1 vez  estimado  verdadeiro")
for n in (100, 500, 2000, 10000):
    vistos, unicos, estimado, falta = amostra(n, 7)
    print(f"{n:6} {vistos:15} {unicos:13} {estimado:9.2%} {falta:11.2%}")

n = 500
estimado = sum(p * (1 - p) ** (n - 1) for p in chance.values())
falta = sum(p * (1 - p) ** n for p in chance.values())
print(f"valor esperado com {n}: {estimado:.3%} e {falta:.3%}")
```

Leia a terceira linha. Depois de 2.000 consultas examinadas, foram vistos 38 dos 60 códigos. Faltam 22, mais de um terço, e eles respondem por menos de 1% das linhas. As duas frases são verdadeiras e levam a decisões diferentes. "Conhecemos 99% do movimento" acalma. "Um posto com 400 consultas por dia verá perto de três desconhecidas por dia" monta uma equipe de revisão.

A última linha confere o teorema: a diferença entre os dois valores esperados é menor que $1/500$, ou 0,2%.

::: limite A amostra precisa ser sorteada de verdade
O teorema supõe linhas independentes. As primeiras 2.000 linhas do arquivo são de um mesmo posto e de um mesmo mês, e não servem. Prafulla Chandra e colegas mostram que, em sequências com dependência, a qualidade do estimador depende de como a sequência se mistura, e que ele funcionou bem em textos reais [@chandra2023, p. 1]. Sorteie linhas de todos os anos e de todos os postos. Repita a conta por posto: um convênio local pode ter códigos que o total esconde. E mesmo com a amostra bem feita, o valor tem erro. Maciej Skorski determina o pior erro possível para cada tamanho de amostra e de alfabeto [@skorski2021, p. 1].
:::

## Parar ou seguir com um palpite: a conta tem um ponto de virada
A camada da aula para diante do desconhecido. Parar também custa: alguém precisa olhar. Quando compensa seguir com um palpite?

Chame de $q$ a chance de o palpite estar errado, de $E$ o custo de um erro que chega à pessoa e de $R$ o custo de uma revisão. Seguir custa $q E$ em média. Parar custa $R$. Então **pare quando $q > R/E$**.

Com números inventados: uma pessoa que perde o dia e a passagem por uma consulta inexistente custa, somando o que o posto e ela perdem, 180 reais. Uma revisão de cinco minutos custa 6. O limite é $6/180 \approx 3{,}3\%$. Um palpite que acerta 95% das vezes, e que pareceria ótimo em uma apresentação, está acima do limite. A camada deve parar.

A mesma conta dá outra resposta para outro campo. Se o que falta é a cor preferida da etiqueta, $E$ é perto de zero, e parar a linha seria absurdo. A decisão é **por campo**, e o documento da camada deveria ter uma coluna dizendo o que cada um faz quando não sabe.

| Campo | Se o código é desconhecido | Por quê |
|---|---|---|
| Situação da consulta | Para e manda para revisão | Alguém pode atravessar a cidade à toa |
| Unidade de saúde | Para | Endereço errado |
| Canal em que foi marcada | Segue com "não informado" | Só entra em relatório |
| Observação livre | Segue com o texto original, marcado | Quem lê é uma pessoa |

Repare que "não informado" é diferente de "telefone". O primeiro diz a verdade. O segundo é o palpite disfarçado de dado, e é o que o `get` com padrão faz.

::: limite Quem paga o erro nem sempre está na conta
A soma de 180 reais inclui a perda da pessoa. Em muitas organizações, o custo dela não aparece em planilha nenhuma, e $E$ vira só o custo interno. A conta então recomenda seguir com o palpite. O cálculo está certo e a decisão está errada, porque um dos lados ficou de fora. Escreva quem foi incluído em $E$.
:::

## Trocar o sistema antigo sem que a agenda perceba tem uma condição exata
A primeira passada afirma que a última linha do código continuaria igual se o sistema antigo fosse trocado. Isso pode ser escrito como uma condição e testado.

::: teorema Troca invisível
Seja $A$ o sistema atual com seu tradutor $t_A$, e $B$ o substituto com o tradutor $t_B$. Se a agenda só conhece o mundo externo pela camada, e se para todo pedido $x$ vale $t_A(A(x)) = t_B(B(x))$, então a agenda se comporta do mesmo modo com $A$ e com $B$.
:::

::: demonstracao
Por indução no número de pedidos que a agenda faz à camada. Antes do primeiro, os dois casos são idênticos. Suponha que até o pedido $k$ tudo o que a agenda recebeu foi igual nos dois. Como ela só depende do que recebeu, o pedido $k+1$ é o mesmo $x$ nos dois casos. As respostas, $t_A(A(x))$ e $t_B(B(x))$, são iguais por hipótese. Logo a agenda está no mesmo estado depois dele.
:::

A prova é curta, e a utilidade está nas hipóteses, porque cada uma vira um teste. "Só conhece pela camada" é a conferência de vazamento da próxima seção. "Para todo pedido" é uma comparação: rode os dois lado a lado com pedidos reais e compare **as saídas traduzidas**, e não as cruas, que serão sempre diferentes. É o tráfego-sombra de [aula:sombra].

E "resposta" inclui mais do que o dado. Se $B$ demora três vezes mais, ou devolve erro onde $A$ devolvia uma lista vazia, a igualdade não vale, e a agenda percebe.

# linhas
## Linha 2: a tabela de códigos precisa de uma data
A tabela liga `03` a `remarcar`. Suponha que uma funcionária antiga conte: "até a metade de 2014, `03` era falta; depois reaproveitaram". É a diferença de época da tese de Firat, e ela é comum em sistemas que não podiam criar códigos novos. A tabela da aula traduziria uma falta de 2009 como um pedido de remarcação, e alguém telefonaria dezoito anos depois.

A correção é dar a cada linha da tabela um período de validade e exigir que exista **exatamente uma** tradução para cada código em cada dia.

```python rodar
SITUACOES = [
    ("03", "1996-01-01", "2014-06-30", "falta"),
    ("03", "2014-07-01", "9999-12-31", "remarcar"),
    ("09", "1996-01-01", "9999-12-31", "cancelada"),
]


def traduzir(codigo, dia):
    achadas = [nome for c, de, ate, nome in SITUACOES if c == codigo and de <= dia <= ate]
    if len(achadas) != 1:
        raise ValueError(f"{codigo} em {dia}: {len(achadas)} traduções")
    return achadas[0]


consultas = [
    ("03", "2009-03-10"),
    ("03", "2027-01-05"),
    ("09", "1990-05-02"),
]
for codigo, dia in consultas:
    try:
        print(codigo, dia, "->", traduzir(codigo, dia))
    except ValueError as erro:
        print("revisar:", erro)
```

A exigência de "exatamente uma" pega dois defeitos com a mesma linha de código. Zero traduções indicam um buraco no período. Duas indicam períodos que se sobrepõem, porque alguém fechou um e abriu o outro no mesmo dia.

Há uma sutileza: que data usar? A da consulta, a do registro ou a de hoje? O código foi escrito por alguém que conhecia as regras do dia em que **escreveu**. Uma consulta de agosto de 2014 marcada em maio carrega o significado de maio, se ninguém a tocou depois. Quando o sistema antigo guarda a data da última alteração, use essa. Quando não guarda, escreva na tabela que a escolha foi uma aproximação, e quantas linhas estão perto da virada.

Como a equipe descobre que o `03` mudou em 2014? Raramente por um documento. As fontes de significado têm pesos diferentes, e a ordem abaixo, da aula, vai da mais forte à mais fraca:

1. **O programa que grava o código.** Ele mostra em que situação o `03` nasce. É a prova mais direta, quando alguém consegue lê-lo.
2. **A tela que o mostra.** O texto ao lado do campo é o que as pessoas acreditaram durante anos.
3. **As contagens por mês.** Um gráfico simples de quantos `03` por mês denuncia a mudança: o número pula em julho de 2014 e nunca mais volta.
4. **Quem usa.** Pergunte por casos, e não por definições: "me conte da última vez que você escolheu esse".
5. **O manual.** Diz o que se pretendia.

Quando duas fontes concordam, escreva "confirmado". Quando só há uma, escreva qual. A terceira merece destaque porque é barata, não depende de ninguém e acha mudanças que as pessoas esqueceram.

## Linha 6: parar a linha não é parar o sistema
O `raise` da aula interrompe tudo. Com uma consulta, serve. Com quatro mil por dia, a primeira desconhecida derrubaria as outras 3.999. O conserto da primeira passada já separa a linha ruim das boas. O que transforma essa separação em operação são quatro campos na fila de revisão: a linha original intacta, o motivo, o horário em que chegou e quem deve olhar.

```svg alt="Uma linha chega e passa pela pergunta código conhecido. Se sim, é traduzida. Se não, vai para revisão. Da revisão saem dois caminhos: a tabela aprende e a linha é traduzida, ou, sem resposta a tempo, a tela mostra em conferência" legenda="Nenhuma seta leva do desconhecido direto ao traduzido. O caminho passa por uma pessoa ou por um aviso honesto."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><rect x="110" y="10" width="180" height="40" rx="9" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="36" font-size="15" text-anchor="middle" fill="#e6edf3">linha do antigo</text><path d="M200 52L200.0 67.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M200 76L205.5 67.0L194.5 67.0z" fill="#a9b7c6"/><rect x="110" y="78" width="180" height="40" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="200" y="104" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">código conhecido?</text><path d="M140 120L83.6 155.2" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M76 160L86.5 159.9L80.7 150.6z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M140 120L76 160"/></circle><text x="62" y="142" font-size="15" text-anchor="middle" fill="#34d399">sim</text><path d="M200 120L200.0 151.0" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M200 160L205.5 151.0L194.5 151.0z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M200 120L200 160"/></circle><text x="224" y="146" font-size="15" text-anchor="start" fill="#fb8b8b">não</text><rect x="8" y="162" width="124" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="70" y="186" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">traduzida</text><text x="70" y="206" font-size="15" text-anchor="middle" fill="#e6edf3">segue o caminho</text><rect x="138" y="162" width="124" height="56" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="186" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">em revisão</text><text x="200" y="206" font-size="15" text-anchor="middle" fill="#e6edf3">uma pessoa olha</text><rect x="268" y="162" width="124" height="56" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="330" y="186" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">em conferência</text><text x="330" y="206" font-size="15" text-anchor="middle" fill="#e6edf3">a tela avisa</text><path d="M200 220V246H68" stroke="#34d399" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/><path d="M68 220l-6 11h12z" fill="#34d399"/><path d="M68 246V230" stroke="#34d399" stroke-width="2.5" stroke-dasharray="6 5"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3.2s" repeatCount="indefinite" path="M200 220V246H68V228"/></circle><path d="M212 220V246H330V230" stroke="#6aaeff" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/><path d="M330 220l-6 11h12z" fill="#6aaeff"/><text x="118" y="268" font-size="15" text-anchor="middle" fill="#34d399">a tabela aprende</text><text x="296" y="268" font-size="15" text-anchor="middle" fill="#6aaeff">sem resposta a tempo</text></svg>
```

A fila tem uma capacidade, e vale calculá-la antes. Se 1% de quatro mil linhas por dia cai na revisão, são 40. A cinco minutos cada, são 3 horas e 20 minutos de trabalho por dia. Existe essa pessoa? Se não existe, a fila só cresce, e em um mês alguém a esvazia "aprovando tudo", que é o valor padrão voltando com outro nome.

Dois hábitos mantêm a fila pequena. O primeiro: **revisar é ensinar a tabela**. Cada decisão vira uma linha nova na tradução, com data e autora, e aquele código não volta. O segundo: agrupar por código, e não por consulta. Quarenta linhas com o mesmo `12` são uma pergunta, e não quarenta.

E quando a resposta não chega antes da consulta? A camada ainda tem uma saída honesta, que é entregar à agenda uma situação própria, `em conferência`, prevista no modelo novo. Ela diz à recepção: "o sistema antigo informou algo que não entendemos; confirme por telefone". É um estado do domínio, com um nome que uma pessoa entende, e não um código de fora disfarçado.

## Linha 9: o que volta é o modelo de quem pergunta, e não uma cópia renomeada
A função devolve três campos. O registro antigo talvez tenha quarenta. A tentação é traduzir todos, "para já ficar pronto". Cada campo traduzido é um campo a manter, a testar e a explicar, e campos que ninguém usa são os que mais demoram a revelar um erro.

A regra prática: a fachada nasce das perguntas da agenda, e não das colunas da tabela. Sam Peng e Ying Hu chegaram a ela por outro caminho, em uma casa de câmbio que ligava um sistema novo a um antigo, feito em FoxPro. Na primeira versão, o código do sistema novo montava conjuntos de dados no formato que o exportador pedia. A conversão foi se espalhando pelos objetos do negócio, e um depósito bancário passou a ter dentro dele um arquivo do outro sistema [@peng2007, p. 3]. Na versão refeita, a camada aceitava o próprio pedido, do jeito que o sistema novo o conhecia: em vez de "exporte este conjunto de dados", a chamada virou "um pedido foi fechado" [@peng2007, p. 6].

O trabalho deles tem um segundo achado, mais surpreendente. O sistema antigo não tinha modelo escrito. Havia uma tabela plana, em que um pedido se espalhava por vários registros sem nada que os ligasse. Traduzir campo a campo levou a mais de 3 mil linhas em um só exportador [@peng2007, p. 4]. A virada veio quando a equipe escreveu, **dentro da camada**, um pequeno modelo do sistema antigo, com nomes para o que ele fazia sem dizer. A tradução passou a ligar dois modelos, e a gravação dos registros virou uma etapa mecânica [@peng2007, p. 6-7].

::: exemplo O mesmo movimento na agenda
Em Vila Serena, uma consulta remarcada aparece no banco antigo como duas linhas: uma com `03` e outra, nova, com `01`, para a mesma pessoa e a mesma especialidade. Traduzir linha a linha mostra à recepção uma consulta a remarcar que já foi remarcada. A camada precisa de uma ideia que o sistema antigo nunca nomeou, "remarcação", formada pelo par. Primeiro junte as linhas em um objeto do mundo antigo. Depois traduza.
:::

Juntar linhas muda a natureza da peça. Khononov separa a tradução **sem estado**, feita na passagem de cada pedido, da tradução **com estado**, que guarda o que chegou em partes até poder uni-lo e, por isso, não cabe em um gateway de API [@khononov2021, p. 138-142]. O tradutor da primeira passada é do primeiro tipo. Reconhecer uma remarcação é do segundo, e traz três perguntas, que são da aula: quanto tempo esperar pela segunda linha, o que mostrar enquanto ela não vem e o que fazer se a primeira chegar de novo. A função pura continua existindo e passa a receber o **par**. Quem guarda a linha sozinha é outra peça, ao lado dela.

## Quando muitos códigos se cruzam, a tradução pede contexto
Na tabela da aula, cada código tem uma palavra, e cada palavra, um código. Andrew Boyd e colegas mediram quanto a vida real se afasta disso. Eles trataram as duas tabelas oficiais de conversão entre a CID-9 e a CID-10 como uma rede, e classificaram os desenhos que apareciam em cinco famílias: um para um; um código que se divide; vários que se juntam; os que não têm par; e os **emaranhados**, em que códigos dos dois lados se ligam de forma cruzada e sem volta certa [@boyd2013, resumo].

Os emaranhados eram 36% dos diagnósticos. A média esconde o que interessa: 5% em hematologia e 60% em obstetrícia e em lesões. Em 24 mil atendimentos de emergência no estado de Illinois, 27% dos custos estavam em diagnósticos emaranhados [@boyd2013, resumo]. O nome do artigo fala em custo **discriminatório**: a mesma troca pesa muito mais para umas especialidades que para outras.

Três consequências para uma camada:

1. **Meça o emaranhado antes de prometer prazo.** Desenhe os códigos em duas colunas e ligue-os. Conte as famílias. A família de um para um se resolve em uma tarde. A dos cruzados ocupa o projeto.
2. **Meça por área.** "A tradução está 90% pronta" pode querer dizer pronta para uma clínica e inútil para outra.
3. **Nos cruzados, o código sozinho não decide.** A regra precisa de outro campo da linha, como a especialidade ou a data, ou de uma pessoa. Uma tabela de duas colunas não representa isso. Dê ao tradutor a **linha inteira**, como faz a função da aula, e não só o código.

## O número do paciente também é uma palavra a traduzir
A linha 9 copia `000417` como texto e segue adiante. É a escolha certa para o formato e deixa uma pergunta aberta: quem é o 000417? O sistema antigo pode ter a mesma pessoa duas vezes, com e sem o sobrenome de casada. A agenda nova talvez identifique pessoas por outro número. A camada precisa então de uma tabela de correspondência, e essa tabela erra de dois modos: junta duas pessoas ou separa uma.

O Brasil tem um dos maiores exercícios desse tipo já publicados. Daniela Almeida e colegas, da Fiocruz Bahia, ligaram 27,7 milhões de nascimentos a um cadastro de 114 milhões de pessoas, usando nome da mãe, idade ou data de nascimento e município. Encontraram correspondência para 59,4% das crianças. A proporção foi de 39,3% em 2001 a 82,1% em 2014, e melhorou muito quando a data de nascimento da mãe passou a ser registrada, em 2011 [@almeida2020, Results]. Um campo a mais na origem valeu mais do que esperteza na ligação.

O resultado que mais importa para quem desenha a camada é outro. Os registros sem par tinham mais dados faltando e vinham mais de pessoas em piores condições de vida [@almeida2020, Discussion]. **O erro da fronteira não cai ao acaso.** Em um posto de saúde, quem fica de fora é quem mudou de endereço, quem não tem documento, quem teve o nome escrito de três jeitos.

::: limite O que esse estudo não diz sobre a sua camada
Ele liga mães e filhos em bases administrativas, com o objetivo de pesquisa, e nem todo nascimento deveria ter par, porque o cadastro reúne famílias que pediram assistência social. Os percentuais não se transferem. O que se transfere é a pergunta: "quem são os que não casaram?".
:::

## Buscar na hora ou manter uma cópia: dois tipos de camada
Até aqui a agenda pergunta e a camada busca. Evans descreve essa forma como um cordão: o contexto novo não tem banco próprio e obtém tudo do antigo, no momento do uso [@evans2013, p. 6-9]. A outra forma é a **camada que sincroniza**. O sistema novo tem seus dados, e a camada os atualiza por fora, com um prazo combinado para a informação estar fresca. O exemplo dele é humilde: o processamento noturno que tantas empresas já têm [@evans2013, p. 10-11].

```svg alt="Dois arranjos. No primeiro, o pedido vai da agenda ao sistema antigo pela camada e volta. No segundo, a camada copia do antigo para um banco da agenda durante a madrugada" legenda="Compare a direção das setas. Em cima, a agenda depende do antigo a cada pergunta. Embaixo, depende dele uma vez por noite."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">busca na hora</text><rect x="12" y="38" width="96" height="46" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="60" y="67" font-size="15" text-anchor="middle" fill="#e6edf3">agenda</text><rect x="152" y="38" width="96" height="46" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="200" y="67" font-size="15" text-anchor="middle" fill="#facc15">camada</text><rect x="292" y="38" width="96" height="46" rx="9" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="340" y="67" font-size="15" text-anchor="middle" fill="#e6edf3">antigo</text><path d="M110 54L141.0 54.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M150 54L141.0 48.5L141.0 59.5z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M110 54L150 54"/></circle><path d="M250 54L281.0 54.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M290 54L281.0 48.5L281.0 59.5z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M250 54L290 54"/></circle><path d="M290 72L259.0 72.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M250 72L259.0 77.5L259.0 66.5z" fill="#34d399"/><path d="M150 72L119.0 72.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M110 72L119.0 77.5L119.0 66.5z" fill="#34d399"/><text x="200" y="106" font-size="15" text-anchor="middle" fill="#a9b7c6">antigo fora do ar: a agenda para</text><text x="14" y="142" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">mantém uma cópia</text><rect x="12" y="156" width="96" height="46" rx="9" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><text x="60" y="185" font-size="15" text-anchor="middle" fill="#e6edf3">agenda</text><rect x="152" y="156" width="96" height="46" rx="9" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="200" y="185" font-size="15" text-anchor="middle" fill="#facc15">camada</text><rect x="292" y="156" width="96" height="46" rx="9" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="340" y="185" font-size="15" text-anchor="middle" fill="#e6edf3">antigo</text><path d="M290 180L259.0 180.0" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M250 180L259.0 185.5L259.0 174.5z" fill="#c084fc"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M290 180L250 180"/></circle><path d="M150 180L119.0 180.0" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M110 180L119.0 185.5L119.0 174.5z" fill="#c084fc"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M150 180L110 180"/></circle><ellipse cx="60" cy="222" rx="30" ry="8" fill="#17304d" stroke="#6aaeff" stroke-width="2"/><path d="M30 222v22c0 11 60 11 60 0v-22" fill="none" stroke="#6aaeff" stroke-width="2"/><text x="104" y="240" font-size="15" text-anchor="start" fill="#a9b7c6">de madrugada; segue com dado velho</text></svg>
```

| | Busca na hora | Mantém uma cópia |
|---|---|---|
| Sistema antigo fora do ar | A agenda para | A agenda segue, com dado velho |
| Frescor | O de agora | O do último carregamento |
| Erro de tradução aparece | Na frente da pessoa atendida | De madrugada, em um relatório |
| Dois lados escrevem | Não há conflito | Precisa de regra |
| Custo para começar | Menor | Maior |

A terceira linha costuma decidir. Traduzir de madrugada dá tempo de revisar o que ninguém entendeu antes que a recepção abra. O preço é a quarta linha: assim que os dois lados puderem alterar a mesma consulta, existe um problema novo, que é de [aula:bidirecional] e de [aula:fonteverdade].

Uma combinação frequente, para agendas e cadastros, é copiar de madrugada e confirmar na hora só o que mudou a decisão: antes de mandar alguém embora, pergunte ao sistema antigo.

## Dentro da agenda ou em um serviço separado
A aula colocou a camada como um módulo, porque só a agenda usa os dados. A alternativa é um serviço próprio. A escolha muda pouco no código do tradutor e muito em volta dele.

Um módulo não acrescenta chamada de rede, é publicado junto com quem o usa e não tem plantão próprio. Um serviço serve a vários consumidores e pode crescer sozinho. A documentação da AWS lista o que vem junto: um ponto a mais que pode derrubar o destino, atraso, risco de virar gargalo e trabalho de operação [@awsacl2026].

Há um custo que as listas não trazem. Um módulo traduz para **um** modelo, o seu. Um serviço que atende a três sistemas precisa escolher uma língua para responder, e ela não será a de nenhum dos três. Os três voltam a precisar de tradução. Se isso acontecer, dê nome ao que você construiu: um modelo comum, com as regras de [aula:canonico].

Khononov vê o serviço com melhores olhos. Ele chama de *contexto de intercâmbio* a camada que atende vários consumidores [@khononov2021, p. 139] e argumenta que, à parte, ela tira de quem consome a complexidade de integrar e reduz a do sistema inteiro [@khononov2021, p. 230]. O argumento vale quando a tradução é grande e os consumidores querem respostas parecidas. Nessas páginas, ele não põe na conta o plantão nem a chamada a mais que a AWS lista, e nenhum dos dois traz medição.

A ordem que a aula recomenda: comece como módulo, com a fachada bem separada. Quando o segundo consumidor aparecer, ofereça a ele a **biblioteca** do tradutor. Só quando aparecer um motivo de operação, como uma linguagem diferente ou uma carga que precise crescer à parte, transforme em serviço. Cada passo é reversível, e o último é o que menos volta atrás.

## A camada também aponta para o outro lado
Quando a agenda cancela uma consulta, o sistema antigo precisa saber, e quer ouvir na língua dele. Cartwright, Horn e Lewis chamam de **imitador do legado** a peça que cumpre um contrato antigo para que os componentes velhos não percebam mudança. Eles notam que ela muitas vezes realiza uma camada anticorrupção, com uma diferença de destino: o imitador é provisório e sai quando o sistema antigo sai, enquanto a camada diante de um parceiro externo tende a ficar [@cartwright2022b].

A documentação da AWS coloca a camada do lado oposto ao da nossa aula, dentro do sistema **antigo**: uma função migrou para um serviço novo, e o código velho que a chamava passa por uma classe que traduz a chamada [@awsacl2026]. As duas posições são corretas. Quem decide é uma pergunta: **qual código você não quer mudar?** A camada fica encostada nele, do lado de quem a mantém.

## O outro lado muda sem avisar, e a contagem percebe antes do erro
Um código novo faz a camada parar, e isso é bom: o aviso é imediato. Há mudanças que não param nada. O sistema antigo passa a gravar `01` também para consultas provisórias. O campo de data começa a receber a data do pedido. Todos os códigos continuam conhecidos, toda linha é traduzida, e o significado andou.

Khononov põe o contrato que muda com frequência entre os motivos para ter a camada, porque a mudança para na tradução [@khononov2021, p. 54]. Isso vale para a mudança de **forma**. A de significado, como a deste exemplo, atravessa a tradução sem tocar em nada.

O sinal está na proporção. Guarde, por dia e por posto, quantas linhas de cada código passaram. Se `01` era 70% das linhas durante um ano e vira 85% em uma semana, algo mudou: a demanda, a regra ou o significado. A camada não sabe qual. Ela sabe que vale perguntar.

Para não acordar alguém a cada feriado, compare com a mesma semana em outros postos. Se todos mudaram juntos, suspeite de uma versão nova do sistema antigo. Se só um mudou, suspeite de um jeito novo de trabalhar ali. Essa contagem custa uma tabela pequena, e é a mesma que revelou a virada de 2014.

Combine também um canal humano. Peça à equipe do sistema antigo uma mensagem antes de cada publicação, com uma frase: "criamos, mudamos ou reaproveitamos algum código?". Funciona melhor quando a pergunta é curta e quando a resposta "não" também é enviada.

## Uma linha por vez custa caro quando são muitas
A tradução em si gasta quase nada. O que pesa é o caminho até a linha. Uma tela que lista 40 consultas e pede a situação de cada uma ao sistema antigo faz 41 viagens: uma pela lista e uma por linha. A 50 milissegundos cada, são 2 segundos de espera, e ninguém culpa o tradutor, porque ele é rápido.

A fachada resolve isso quando oferece a pergunta inteira. `proximas_consultas(paciente)` busca as 40 linhas em uma viagem e traduz todas na volta. Uma fachada que só oferece `consulta(numero)` obriga quem usa a fazer o laço. É mais uma razão para desenhá-la pelas perguntas de casa.

Guardar a tabela de códigos na memória é seguro, porque ela é sua. Guardar respostas do sistema antigo é outra decisão: acelera, e mostra uma consulta que alguém acabou de cancelar. Escreva o prazo de validade ao lado de cada resposta guardada, e não guarde a que decide mandar alguém embora.

## O teste que interessa é escrito com linhas reais
Testar o tradutor com as três linhas que você inventou prova que ele traduz o que você imaginou. Um conjunto útil tem quatro origens:

1. **Uma linha real de cada código**, sem dados de pessoas: troque nome, número e data por valores fictícios do mesmo formato.
2. **As linhas estranhas**: data `00000000`, campo com espaços, letra onde só havia número. O CNPJ, que ganhou letras em 2026, mostrou o que acontece com quem trata identificador como número; a história está em [aula:decisao].
3. **As viradas de época**: o último dia do significado velho e o primeiro do novo.
4. **As que já erraram.** Cada incidente deixa uma linha no conjunto.

E um teste que não olha linha nenhuma: some. O sistema antigo diz que há 212 consultas amanhã. A agenda nova mostra 209. Onde estão as três? Devem estar na fila de revisão. Se não estão, a camada perdeu gente sem avisar. **Entrou é igual a traduzido mais em revisão**, todos os dias, por posto. É a conferência mais barata desta aula, e a de [aula:reconciliar] a leva mais longe.

# quebre
## Uma camada que ninguém confere vaza sem fazer barulho
O modelo antigo não entra pela porta da frente. Ele entra em um relatório escrito às pressas. Como a camada continua funcionando, nada falha, e a descoberta só acontece no dia de desligar o sistema antigo.

Dá para procurar. Os nomes e códigos de fora são uma lista finita, e está escrita na própria camada. O programa abaixo lê quatro arquivos de mentira e aponta onde essas palavras aparecem fora do lugar.

```python rodar
import ast

arquivos = {
    "camada/tradutor.py": 'nome = {"03": "remarcar"}[linha["SIT"]]',
    "agenda/regras.py": 'ligar = consulta["situacao"] == "remarcar"',
    "telas/painel.py": 'cor = "red" if linha["SIT"] == "03" else "gray"',
    "relatorios/mes.py": 'marco = [d for d in dias if d[5:7] == "03"]',
}
DE_FORA = {"SIT", "CD_PAC", "DT_CONS", "01", "03", "09"}


def achados(codigo):
    nos = ast.walk(ast.parse(codigo))
    textos = {n.value for n in nos if isinstance(n, ast.Constant)}
    return sorted(textos & DE_FORA)


for nome, codigo in arquivos.items():
    vistos = achados(codigo)
    dentro = nome.startswith("camada/")
    estado = "permitido" if dentro else "olhar" if vistos else "limpo"
    print(f"{nome:19} {estado:9} {vistos}")
```

O painel tem um vazamento de verdade: a tela decide a cor pelo `03`. O relatório é um alarme falso: ali `03` é o mês de março. Por isso o estado se chama `olhar`, e não `errado`. Códigos curtos geram muitos alarmes falsos, nomes como `CD_PAC` quase nenhum. Comece pelos nomes.

Coloque essa conferência na esteira, com uma lista curta de exceções assinadas, e ela passa a ser uma fitness function de camada, como as de [aula:cincofitness]. Ela pega o que está escrito no código. Não pega o vazamento mais difícil, o de **ideia**: a agenda nova que só permite uma especialidade por consulta porque o sistema antigo era assim. Nenhuma palavra de fora aparece, e o modelo de fora está lá. Para esse, o único detector é uma pessoa do posto perguntando "por que não posso marcar os dois no mesmo dia?".

## Uma casa de câmbio mediu o antes e o depois
Relatos com números sobre esse padrão são raros. O de Peng e Hu é o mais completo que encontramos. Dois anos depois da primeira versão, as tarefas ligadas à integração consumiam quase 30% do esforço de desenvolvimento, e a equipe de testes considerava aquela área uma das mais frágeis do sistema [@peng2007, p. 2]. Eles pararam, refizeram a integração como uma camada anticorrupção e registraram: de quatro a seis pessoas, por seis semanas. Os projetos seguintes informaram menos de 10% do esforço naquela área [@peng2007, p. 10].

::: exemplo Em quanto tempo o conserto se pagou
O trabalho custou entre 24 e 36 semanas de uma pessoa. Se a equipe tem $N$ pessoas, a economia é de cerca de $0{,}2N$ semanas de uma pessoa por semana. Com dez pessoas, são 2 por semana, e o conserto se paga entre 12 e 18 semanas. O artigo não informa $N$, e a conta é da aula. Ela serve para estimar o seu caso: meça primeiro **quanto do esforço vai para a integração hoje**. Sem esse número, a discussão é de gosto.
:::

Leia com três cuidados. Quem mede é quem fez. O próprio Evans ajudou a equipe [@peng2007, p. 5], e o texto foi escrito para mostrar que o padrão funciona. E o que mudou não foi só a camada: a equipe também inverteu a dependência, separou etapas e escreveu testes. O caso prova que uma integração ruim pode ser consertada. Não separa o efeito de cada peça.

## Um banco em que a tradução e a regra moravam na mesma peça
O maior banco da Dinamarca descreveu por dentro o seu sistema de câmbio antes de refazê-lo. Uma das peças recebia pedidos, traduzia para o computador central e de volta. A mesma peça autenticava clientes, validava operações, registrava negócios e conhecia todos os protocolos externos. Parte do registro era feita também por outra peça, com lógica repetida nas duas [@dragoni2017, p. 5]. Havia tradução, e não havia camada: nada dizia onde o banco terminava e o computador central começava.

As pessoas da equipe estimaram que perto de 90% da lógica de negócio ainda estava no computador central, em um código que quase ninguém conseguia ler, e que os especialistas nas tecnologias dele iam embora [@dragoni2017, p. 8]. Esse número muda o modo de pensar a camada. Quem espera traduzir **dados** descobre que precisa traduzir **decisões**: o limite aprovado, a operação recusada, o motivo da recusa.

No desenho novo, o computador central continuou ligado por um tempo, com menos peso graças a cópias locais, e o plano era extrair as funções aos poucos [@dragoni2017, p. 13]. O artigo foi escrito com alguém do próprio banco e não avalia o resultado anos depois. A lição que dá para tirar é anterior ao resultado: antes de desenhar a camada, pergunte quanto da regra mora do lado de lá. Se for a maior parte, a fachada vai devolver respostas prontas, e o modelo novo terá pouco a decidir por um bom tempo. Diga isso a quem espera um domínio independente no primeiro trimestre.

## O que a pesquisa sabe, e o que ela só repete
Ozan Özkan, Önder Babur e Mark van den Brand revisaram 36 estudos sobre projeto guiado por domínio. A camada anticorrupção aparece entre os conceitos explicados, e o balanço geral é favorável. Mas a revisão registra que parte dos estudos não traz avaliação empírica, e pede mais [@ozkan2025, p. 1 da versão no arXiv]. Não encontramos, nesta busca, um experimento que compare equipes com e sem essa camada.

Há dado antigo sobre o **custo** desse tipo de código. Victor Basili e Barry Boehm reuniram, em 2001, hipóteses sobre sistemas montados com produtos comprados. Uma delas: cada linha do código que cola um produto ao sistema custa, em média, perto de três vezes o esforço de uma linha comum. A comparação usa 20 projetos de um lado e 161 do outro [@basili2001, p. 92]. Eles a apresentam como hipótese, e o título da seção diz isso. A direção combina com a experiência de quem já fez: a tradução é curta e lenta, porque o tempo vai em descobrir o que as coisas querem dizer. **Não estime uma camada pelo número de linhas.**

No aprendizado de máquina, D. Sculley e colegas do Google descreveram o mesmo material pelo lado do risco. O código de cola tende a congelar o sistema nas manias de um pacote, e a saída que eles sugerem é embrulhar o pacote atrás de uma interface própria [@sculley2015, p. 5]. É a camada anticorrupção chegando por outra porta, sem usar o nome.

## Às vezes ela não era necessária
Taylor Lopes, em dissertação na UnB, migrou parte de um sistema de seleção de pessoal do Exército Brasileiro para microsserviços. O texto prevê que integrar o serviço novo ao antigo pode exigir uma camada anticorrupção. No caso dele, porém, o método antigo já era compatível com a chamada nova na maior parte, e só faltava converter o tipo dos dados [@lopes2021, apêndice B].

É um resultado valioso porque raramente se publica. O serviço novo saiu do mesmo domínio que o antigo atendia, e os dois modelos eram quase iguais. Uma camada completa ali traduziria iguais em iguais. A documentação da Microsoft diz o mesmo em uma linha: o padrão pode não servir quando não há diferença importante de significado entre os sistemas [@azureacl2026].

O teste antes de construir: escolha dez linhas reais e escreva, à mão, como cada uma deveria ficar no modelo novo. Se em todas você só trocou nome e formato, uma função pequena resolve. Se em alguma você precisou perguntar a alguém o que ela queria dizer, há uma camada a construir, e a pergunta que você fez é a primeira linha da documentação dela.

## A tradução pode virar o motivo para nunca mudar
Até novembro de 2025, bancos do mundo inteiro conviveram com dois formatos de mensagem para pagamentos internacionais: o antigo, chamado MT, e o novo, baseado na norma ISO 20022, mais rico em dados. A rede Swift ofereceu um serviço que traduzia de um para o outro no caminho. O banco BNY avisou os clientes de que, a partir de 22 de novembro de 2025, essa tradução para quem recebe passaria a ser cobrada nas instruções de pagamento, e que a conversão feita no envio deveria ser vista como último recurso [@bny2024, p. 2].

Consultores da Thoughtworks chamaram o arranjo de **armadilha da tradução**: a instituição cumpre o prazo, marca a tarefa como feita e deixa o núcleo antigo intocado [@zalaki2025]. A fonte vende projetos de modernização, e o argumento merece desconto. A observação de fundo, porém, vale para qualquer camada. Ela remove a dor que faria a organização agir. Quanto melhor funciona, mais fácil fica adiar.

::: debate O sistema antigo precisa sair?
Evans, que inventou o nome da camada, discorda de quem responde "sim" por reflexo. Para ele, a ideia de que o objetivo final é substituir os sistemas antigos é uma esteira sem fim. Se um deles é estável, não faz parte do que a empresa quer inovar e dá acesso ao que tem, por que não deixá-lo em paz? [@evans2013, p. 17]. Cartwright e colegas partem do pressuposto contrário, porque escrevem para quem já decidiu trocar. As duas posições concordam em um ponto: a camada precisa de um destino **escrito**. "Provisória até março" e "permanente, com dono e orçamento" são boas respostas. "Depois a gente vê" é a armadilha.
:::

## Andaimes ficam de pé quando ninguém é pago para desmontar
Cartwright, Horn e Lewis usam a imagem do andaime. Ele custa para montar, permite que a obra aconteça com segurança e, no fim, outra equipe vem desmontar. Eles são francos sobre a parte desconfortável: você vai investir em trabalho que será jogado fora [@cartwright2022a]. A AWS recomenda registrar a camada provisória como dívida técnica e retirá-la quando o último a depender dela tiver migrado [@awsacl2026].

Registrar funciona? Everton Maldonado e colegas estudaram, em cinco projetos de código aberto, comentários em que a própria autora admite uma solução provisória. Em média, 74,4% foram removidos, com grande diferença entre projetos: de 40,5% a 90,6% [@maldonado2017, p. 4]. E quase nunca em um esforço dedicado à limpeza: a remoção vinha junto de uma correção ou de uma função nova [@maldonado2017, p. 2]. Uma camada anticorrupção é bem maior que um comentário, e a transposição é da aula. Ela sugere duas coisas. Anotar ajuda, sem garantir. E a retirada precisa pegar carona em um trabalho que já vai acontecer.

O contrário também ocorre: a camada morre antes da hora. Evans descreve o fim mais comum de um modelo protegido. A disciplina afrouxa, aparecem furos na camada, alguém passa por fora dela, e o isolamento acaba sem que ninguém tenha decidido [@evans2013, p. 8].

Três mecanismos simples seguram os dois lados:

- **Um contador de chamadas por função da fachada.** Função sem uso há 90 dias é candidata a sair.
- **Um teste com data.** Depois do dia combinado, a esteira falha com a mensagem "a camada devia ter saído; renove a decisão ou remova". Renovar é permitido. Esquecer, não.
- **A retirada dentro do plano de desligamento**, com horas e nome, na mesma página em que o sistema antigo é desligado.

## A regra de negócio que se muda para a fronteira
A camada vê tudo o que passa, e isso atrai regras. "Já que estamos aqui, não deixe entrar consulta de quem faltou três vezes." Parece prático. A regra passa a existir em um lugar que a equipe do domínio não lê, vale só para o que vem do sistema antigo e some no dia em que a camada for retirada.

Evans mostra um caso sutil. Duas traduções dão o mesmo número na tela. Uma leva o limite e o saldo do cartão para o modelo novo, que faz a subtração. A outra subtrai dentro do tradutor e entrega o resultado pronto. A segunda é coerente e esconde uma regra na fronteira. Ele reconhece que há zonas cinzentas e deixa o princípio: o tradutor deveria só traduzir [@evans2013, p. 5].

Uma pergunta ajuda nas zonas cinzentas: **se o sistema antigo sumisse amanhã, esta linha ainda faria sentido?** "Três faltas bloqueiam" ainda faria, então é do domínio. "`03` antes de julho de 2014 quer dizer falta" não faria, então é da camada.

## A fronteira também é um lugar de defesa
Os dois sistemas podem ter níveis de confiança diferentes. A Microsoft recomenda validar e limpar a entrada nesse ponto e guardar um identificador que permita seguir uma linha de um lado ao outro [@azureacl2026]. O campo de observação de um sistema de trinta anos pode conter qualquer coisa, inclusive um trecho que a tela nova interpretaria como comando.

Há um cuidado na direção oposta. A fila de revisão e o registro de erros guardam a linha original, com nome e número de paciente. Essa é a cópia que ninguém lembrou de proteger. Dê à fila o mesmo controle de acesso do sistema de origem e um prazo para apagar.

## Quem sabe o que o código quer dizer
A tabela de tradução é um documento sobre pessoas. Cada linha tem uma origem: alguém contou, alguém deduziu, alguém achou em um manual. Escreva qual foi. "Deduzido de 40 exemplos" e "confirmado pela coordenação" não merecem a mesma confiança.

Karine Venâncio, em dissertação na FGV sobre a Secretaria de Fazenda do Rio de Janeiro, estudou a migração de sistemas antigos pelo lado da organização, com entrevistas. Concluiu que o modelo de microsserviços adotado ali foi uma adaptação às necessidades da casa, diferente do conceito original [@venancio2025]. Lemos o resumo. Ele reforça uma cautela: a fronteira que se desenha no código segue acordos entre áreas, e copiá-la de um livro ignora esses acordos.

Renato Teixeira, na UTFPR, entrevistou profissionais de organizações latino-americanas sobre a decisão de modernizar. Pelo resumo, ela raramente tem motivo só tecnológico: pesam a organização, a percepção de risco e a experiência de quem decide [@teixeira2026]. O mesmo vale para o destino da camada. Quem mantém o sistema antigo pode ler "retirar em setembro" como o fim do próprio trabalho. Se for esse o caso, a conversa sobre o que essa pessoa fará depois vem antes da conversa sobre códigos, por respeito e porque sem ela a tabela de tradução ficará incompleta.

Existe também um uso ruim do padrão. Chamar o sistema dos outros de "corrupção", erguer uma camada e não conversar mais com a equipe de lá. A camada foi pensada para quando a comunicação é insuficiente. Usada como desculpa, ela garante que continue sendo. A pessoa que sabe o significado do `12` responde a uma mensagem gentil em dez minutos. Sem ela, a dedução leva uma semana e pode sair errada.

## No slide estava escrito "corrupção", e o outro lado leu
Comece pelo exercício. A história vem depois, e fica diferente se você já tiver respondido. A federação de xadrez, as pessoas e os números são fictícios.

::: exercicio Quem mais lê este slide?
Leandra vai mostrar o projeto novo na reunião anual, diante de clubes, árbitros e funcionários. O slide tem três caixas, da esquerda para a direita: "LEGADO (1999)", em vermelho; "CAMADA ANTICORRUPÇÃO", com um escudo; "NOVA PLATAFORMA", em verde. Embaixo: "legado sai em dezembro". Diga quem lê cada caixa de um jeito que Leandra não pretendia, e reescreva os quatro textos.
:::
::: solucao
**Leituras.** Quem mantém o sistema de 1999 lê que o seu trabalho é a fonte da corrupção, que alguém precisa se proteger dele e que há uma data para acabar. Um clube pode ler que houve corrupção de verdade na federação. Um árbitro pode concluir que os registros antigos não valem.

**Uma versão.** "Cadastro atual (48 mil jogadores)", "Tradução dos códigos", "Nova tela de inscrição". Embaixo: "o cadastro atual continua em uso; a data de troca será decidida com quem o mantém".

**Correção, de 0 a 5.** Encontra quem mantém o sistema (1) e alguém de fora da tecnologia (1). Troca o nome da camada por um que diga o que ela faz (1). Tira da frase de baixo o que ainda não foi conversado (2). Pôr "legado querido" ou um coração na caixa vermelha não soma ponto.
:::

O slide foi mostrado como estava. Na plateia, Petrônio e Isaura, que cuidam do cadastro há mais de vinte anos, souberam ali da data de dezembro.

Antes da reunião, Leandra tinha feito onze perguntas a eles, e a resposta costumava vir em um dia. Depois, fez oito, e a demora foi para nove dias. Faltavam 17 códigos. "Estão boicotando", ela concluiu.

### A explicação mais curta, e a que faltava
Petrônio tinha três torneios para fechar naquele mês. Isso explica quase toda a demora. O resto Isaura disse a uma árbitra, e não a Leandra: "fizemos 26 campeonatos sem perder um registro, e viramos uma doença com escudo".

A distância entre os dois lados já foi observada. Ravi Khadka e colegas entrevistaram 26 profissionais e ouviram outros 198 em um questionário. A pesquisa costumava tratar sistema legado como coisa ultrapassada, embora vital. Quem trabalhava com eles lhes dava **muito valor**, e apontava dificuldades de negócio e de organização, além das técnicas [@khadka2014].

Blake Ashforth e Glen Kreiner estudaram, em teoria, ocupações que a sociedade trata como "trabalho sujo". Em vez de se sentir menor, o grupo costuma reforçar a própria cultura e dar menos peso à opinião de fora [@ashforth1999]. Manter um cadastro não é uma dessas ocupações, e a comparação é da aula. Ela sugere o que esperar de um rótulo ruim: menos protesto e mais silêncio. Lemos os resumos dos dois.

### Uma frase valia mais que a dedução
Leandra já tinha deduzido um dos códigos sozinha. `14`, no campo de título, aparece em 212 jogadores, quase todos sem partidas recentes. Ela anotou "título suspenso". Com isso, 212 pessoas ficariam fora da inscrição do estadual, que abre em cinco semanas. Isaura explica em uma frase, quando é perguntada: "é título ganho em torneio de fora, válido, à espera de carimbo". A dedução estava bem feita e errada.

O que falta agora tem tamanho. São 17 códigos, a uns 40 minutos cada um, com exemplos: 11 horas e 20 minutos de duas pessoas que já trabalham no limite. Leandra pode continuar deduzindo, sem depender de ninguém, e correr o risco de outros `14`. Pode esperar o fim da temporada e perder o estadual. Ou pode pedir essas horas a quem manda na agenda deles, e aí alguma coisa deles atrasa.

Ela vai à mesa dos dois antes de ir à chefia. Diz que o slide foi um erro dela, sem explicar que "é o nome técnico". Propõe quatro manhãs, com o relatório dos clubes adiado em duas semanas, por escrito, para que o atraso não apareça como falha de Isaura. Petrônio põe uma condição: participar da reunião que decidir o destino do cadastro. Leandra não pode prometer que a data mude. Promete o convite, e avisa que é só isso.

No fim das quatro manhãs, doze códigos ficam como "confirmado", com o nome de quem confirmou. Cinco continuam "deduzido": nem Isaura sabe. Ela responde a tudo e segue de poucas palavras. O pedido de desculpas abriu a agenda, e não devolveu o dia da plateia.

**Um degrau acima.** Uma principal lê cada nome do desenho em voz alta, imaginando na sala quem está do outro lado da seta. Eulália, que dirige a federação, viu o slide na véspera e só pediu letras maiores. A frase "sai em dezembro" era dela. Ela tinha a data e nenhum plano para as duas pessoas, e deixou que um projetor desse a notícia. O silêncio que atrasou o projeto começou naquela decisão, e não na demora de Petrônio.

## Quando não usar
- **Os modelos já são parecidos.** Uma função de conversão resolve o formato, e a camada só acrescenta lugar para errar.
- **O outro sistema vai sair em semanas.** O andaime custa mais do que a obra.
- **Você pode mudar a origem.** Um campo a mais lá pode valer mais que uma dedução aqui, como mostraram os nascimentos.
- **O seu modelo não tem nada de especial.** Se a área é comum e o fornecedor tem um bom modelo, adotar o dele é mais barato. A conta está em [aula:mapa].
- **Repetir custa menos que traduzir.** Se os modelos são tão diferentes que a camada sairia mais cara do que refazer a função em casa, refaça. Khononov dá esse conselho com uma exceção: o que é núcleo não se duplica [@khononov2021, p. 56-57].
- **Muitos precisam da mesma tradução.** Peça ao fornecedor uma interface melhor, ou trate a tradução como um serviço com dono.
- **O que incomoda é a lentidão ou a queda.** Isso é do caminho, e não do significado: veja [aula:ambassador].

# agora
## Quatro perguntas antes da primeira linha de código
Reserve uma manhã, com alguém que usa o sistema antigo e alguém que o mantém.

1. **Que perguntas o sistema novo faz?** Escreva-as como frases: "quais consultas desta pessoa ainda vão acontecer?". Elas são a fachada.
2. **Como dez linhas reais deveriam ficar no modelo novo?** Façam à mão. Anotem cada vez que foi preciso perguntar.
3. **O que cada campo faz quando não sabe?** Para, segue com "não informado" ou passa o original marcado.
4. **Quando e por quem a camada será retirada, ou quem a mantém para sempre?**

Se a segunda pergunta não gerar nenhuma dúvida, talvez você não precise da camada. Isso também é um bom resultado para uma manhã.

## Em que ordem construir para errar cedo
A ordem natural é começar pelo adaptador, porque conectar parece o difícil. Ela adia a descoberta mais cara, que é a de significado. Esta outra ordem, proposta pela aula, põe as dúvidas na frente:

1. **Semana 1: fachada de mentira.** Escreva as funções que a agenda quer e devolva respostas fixas. A tela já funciona, e a recepção já reclama do que falta.
2. **Semana 2: tradutor com linhas de verdade.** Cem linhas sorteadas, em um arquivo, sem conexão nenhuma. É aqui que aparecem os códigos sem dono e as consultas em duas linhas.
3. **Semana 3: conta dos desconhecidos** e a primeira reunião de revisão, com os casos reais na mesa.
4. **Semana 4: adaptador**, só de leitura, em um posto. Compare o total do dia com o do sistema antigo.
5. **Depois: a escrita de volta**, uma operação por vez. Cancelar vem antes de marcar, porque desfazer um cancelamento errado é um telefonema, e desfazer uma marcação errada é uma viagem perdida.

Os prazos são ilustrativos. O que importa é a posição da segunda etapa. Se as cem linhas revelarem que metade dos significados é desconhecida, o plano inteiro muda, e ainda se gastaram só duas semanas.

## A página que acompanha a camada
Uma página por camada, no mesmo repositório do código. Esta é a de Vila Serena, fictícia:

| Item | Conteúdo |
|---|---|
| Protege | O modelo da agenda nova |
| De quem | Sistema de consultas de 1996 |
| Fachada | `proximas_consultas`, `cancelar`, `situacao_de` |
| Tipo | Cópia de madrugada, com confirmação na hora ao cancelar |
| Códigos conhecidos | 11 de situação; estimativa de desconhecidos: 0,4% das linhas, medida em 3 de novembro |
| Quando não sabe | Situação e unidade: revisão. Canal: "não informado" |
| Quem revisa | Coordenação da recepção, todo dia às 9h; substituta definida |
| Conferência diária | Recebidas = traduzidas + em revisão, por posto |
| Quem conhece o antigo | Duas pessoas, com nome e ramal |
| Destino | Sai com o sistema antigo, em 30 de setembro; teste com data na esteira |

A linha que mais se esquece é a penúltima. A que mais se adia é a última.

## Exercícios
::: exercicio 1. Mora na camada ou no domínio?
Decida para cada regra: (a) datas `00000000` viram "sem data"; (b) idosos têm prioridade na remarcação; (c) antes de 2014, `03` quer dizer falta; (d) consulta com menos de 24 horas não pode ser cancelada pela internet; (e) o nome vem em maiúsculas e deve aparecer com iniciais maiúsculas.
:::

::: solucao
Use a pergunta "se o sistema antigo sumisse, isto ainda faria sentido?". (a) Camada: é uma mania do formato antigo. (b) Domínio. (c) Camada. (d) Domínio, mesmo que a regra tenha nascido no sistema antigo; confirme se ela ainda vale antes de copiá-la. (e) Depende. Se a agenda guarda o nome como a pessoa o escreve, a conversão é da camada, e há risco: "DE SOUZA" e "MCGREGOR" não se resolvem com uma regra simples. O melhor é pedir o nome certo à pessoa na próxima visita.
:::

::: exercicio 2. Quantos ainda não vi?
Em uma amostra sorteada de 5.000 linhas, 12 códigos apareceram uma única vez. O posto recebe 4.000 linhas por dia. Quantas linhas por dia devem trazer código nunca visto? Quanto o estimador pode exagerar, em média? E se a amostra fosse das últimas 5.000 linhas gravadas?
:::

::: solucao
A estimativa é $12/5000 = 0{,}24\%$, o que dá 9,6 linhas por dia. Pelo teorema, o exagero médio fica entre zero e $1/5000 = 0{,}02\%$, menos de uma linha por dia. Com as últimas 5.000 linhas, a hipótese de sorteio cai: a amostra cobre pouco mais de um dia, talvez de um período sem mutirão. A estimativa pode ficar muito abaixo do que aparecerá no reprocessamento do histórico. Isto não se corrige com fórmula, só com outro sorteio.
:::

::: exercicio 3. Parar ou seguir
Um palpite acerta 92% das vezes. Uma revisão custa 8 reais. A partir de que custo do erro vale a pena parar? O gestor informa que o erro custa 60 reais, contando só o retrabalho interno. O que você responde?
:::

::: solucao
Pare quando $q E > R$, ou seja, $E > 8/0{,}08 = 100$ reais. Com 60, a conta manda seguir. A resposta útil questiona o 60: ele não inclui a passagem, o dia de trabalho e o atraso no tratamento de quem perde a consulta. Se essas parcelas somarem mais de 40 reais, a decisão se inverte. Peça que o documento diga quem está incluído em $E$, e decida com a pessoa responsável pelo atendimento, e não só com a de custos.
:::

::: exercicio 4. A soma dos vazamentos
Uma equipe tem 14 lugares com código de fora e corrige 2 por mês. Sem conferência na esteira, aparecem em média 1,5 novos por mês. Em quanto tempo chega a zero? E se a esteira barrar 80% dos novos? O que o resultado diz sobre a ordem das tarefas?
:::

::: solucao
O saldo é de $2 - 1{,}5 = 0{,}5$ por mês, e leva 28 meses. Com a barreira, entram $0{,}3$ por mês, o saldo é de $1{,}7$, e leva pouco mais de 8 meses. A conferência não corrige nada e encurta o trabalho em mais de três vezes. Primeiro feche a entrada, depois limpe. O modelo supõe ritmo constante; na prática, os últimos vazamentos são os mais difíceis, porque são de ideia e não de palavra.
:::

::: exercicio 5. Prove o limite
Mostre que, no teorema do estimador, a diferença $E[N_1/n] - E[M_0]$ é igual a $E[N_1^{*}]/n$, em que $N_1^{*}$ soma, para cada código visto uma vez, a chance $p_s$ dele. Use isso para explicar por que o exagero é pequeno quando os códigos vistos uma vez são raros.
:::

::: solucao
Da demonstração, a diferença é $\sum_s p_s \cdot p_s (1-p_s)^{n-1}$. Como $s$ aparece exatamente uma vez com chance $n p_s (1-p_s)^{n-1}$, temos $p_s(1-p_s)^{n-1} = \Pr[f_s = 1]/n$. Logo a diferença é $\frac{1}{n} \sum_s p_s \Pr[f_s = 1] = \frac{1}{n} E\!\left[\sum_s p_s \mathbf{1}(f_s = 1)\right]$, que é $E[N_1^{*}]/n$. Essa soma é a chance total dos códigos vistos uma vez. Se eles são raros, ela é bem menor que 1, e o exagero fica muito abaixo de $1/n$.
:::

## Um caso de qualificação: a água que pode ser cortada
::: exercicio 6. Decida e defenda
A Companhia Águas do Vale, fictícia, troca o sistema de cobrança. O antigo, de 1994, não pode ser alterado e sai em 14 meses. O novo decide, entre outras coisas, **quem terá a água cortada**. Os números são inventados.

- O campo `ST` tem nove valores documentados. Em 6.000 linhas sorteadas, apareceram treze, e quatro deles uma única vez cada.
- O valor `07` quer dizer "ligação suspensa". Um técnico afirma que, desde 2015, ele cobre dois casos: a pedido do morador e por dívida. O campo `MOT` distingue os dois, mas está vazio em 18% das linhas com `07`.
- A diretora quer o projeto em produção em oito semanas e propõe tratar `MOT` vazio como dívida, "que é o mais comum: 85% dos preenchidos".
- A área social informa que há famílias com tarifa protegida, cujo corte exige aviso prévio. No sistema antigo, isso está em uma planilha à parte.
- Três equipes querem usar os mesmos dados: cobrança, atendimento e um painel da prefeitura.

Em duas páginas: desenhe a camada, decida o que fazer com `07`, com os desconhecidos e com a planilha, diga o que vai para produção em oito semanas e como a camada sai.
:::

::: solucao
**Uma resposta defensável.** A pergunta que organiza tudo é: o que acontece com uma família se a tradução errar?

- **O `07` com `MOT` vazio não vira dívida.** Mesmo que os 85% valessem para os vazios, um em cada sete seria tratado como devedor sem ser. E não há motivo para valerem: o campo pode estar vazio justamente em casos diferentes, como os anteriores a 2015. O modelo novo ganha a situação `suspensa, motivo não confirmado`, que **nunca** autoriza corte nem cobrança automática.
- **Validade no tempo.** Antes de 2015, `07` tem outro significado, a confirmar. O gráfico de `07` por mês e as linhas em torno da virada vêm antes do código.
- **Desconhecidos.** A estimativa é $4/6000 \approx 0{,}07\%$. É pouco em proporção. Se a companhia tem 200 mil ligações, são perto de 130 famílias. A linha vai para revisão, e a ligação fica como está até alguém decidir.
- **A planilha é uma segunda fonte, com o seu próprio tradutor**, e a fachada responde a uma só pergunta: `pode_cortar(ligacao)`. A resposta possível inclui "não sei", e "não sei" vale como não. A **regra** de aviso prévio mora no domínio; a camada informa que a tarifa é protegida.
- **Em oito semanas:** leitura para atendimento e emissão de contas dos casos claros. O corte automático fica desligado, com decisão humana, até a revisão dos `07` vazios terminar.
- **Três equipes.** Módulo com fachada para a cobrança; biblioteca do tradutor para o atendimento. O painel da prefeitura recebe totais, sem dados de famílias.
- **Saída.** Data igual à do desligamento, no mesmo plano, com teste na esteira. O significado de cada código fica guardado depois da retirada, porque processos antigos podem ser questionados.

**Outra resposta defensável.** Adiar todo o módulo de cobrança e começar só pelo atendimento. É mais lenta e mais segura, e precisa explicar quem paga pela convivência mais longa dos dois sistemas.

**Critérios de correção.** (1) Recusou tratar vazio como dívida, com argumento e não só com intuição: 3 pontos. (2) Notou que a proporção dos preenchidos não vale para os vazios: 2. (3) Traduziu 0,07% em famílias: 1. (4) Separou a regra de aviso prévio da tradução: 1. (5) Entregou algo útil em oito semanas sem o risco do corte: 2. (6) Deu destino e data à camada e aos significados: 1. Quem desenhou uma camada impecável e deixou o corte automático ligado não passa.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Uma conferência automática na esteira reduz o número de vazamentos do modelo externo ao longo do tempo?

**Método.** Escolha projetos de código aberto que integrem um serviço externo e tenham uma pasta de integração reconhecível. Extraia os nomes próprios do serviço externo e conte, mês a mês, onde aparecem fora da pasta. Compare projetos com e sem regra automática de dependência, e os mesmos projetos antes e depois de adotá-la.

**Dado.** Ocorrências por mil linhas, idade de cada uma e quem a removeu. Uma amostra lida por duas pessoas separa vazamento de alarme falso, com medida de concordância.

**Ameaças à validade.** Projetos que adotam a regra já podem ser mais cuidadosos; a contagem por palavras não vê o vazamento de ideia; projetos abertos integram serviços modernos, e não sistemas de trinta anos. Escreva a conclusão com esses três limites na primeira página.

# lembrar
## O que está firme, o que é experiência e o que falta saber
**Firme, por argumento.** Se o consumidor só enxerga o mundo pela camada, e as respostas traduzidas são iguais, a troca do sistema de trás é invisível. O número de códigos vistos uma única vez estima quanto ainda falta ver, desde que a amostra seja sorteada.

**Firme, por medição, em outro contexto.** Conversões oficiais e bem cuidadas entre classificações têm partes emaranhadas, e elas se concentram em algumas áreas. Erros ao ligar registros de pessoas não caem ao acaso.

**Experiência relatada.** Uma integração refeita como camada reduziu o esforço de 30% para menos de 10% em uma empresa, segundo a própria equipe. O tradutor deve ficar separado do resto. A camada precisa de dono e de destino.

**Falta saber.** Se equipes com essa camada entregam melhor que equipes parecidas sem ela. Quanto tempo uma camada provisória dura de fato.

## O debate: proteger o modelo ou aprender com o de fora?
A camada parte da ideia de que o modelo de casa é melhor para a casa. Isso nem sempre é verdade. Um sistema de trinta anos guarda exceções que alguém descobriu do pior jeito. Quando a equipe nova encontra um código estranho e o traduz para "outros", ela pode estar jogando fora uma lição.

A leitura da aula: a camada protege contra a **forma** do sistema antigo e deveria transmitir o **conhecimento** dele. Cada código difícil é uma pergunta ao domínio: isto ainda acontece? Se acontece, o modelo novo precisa de um nome para isso. A fila de revisão, lida uma vez por mês pela equipe do produto, é a melhor lista de requisitos esquecidos que alguém vai receber.

O que nos faria mudar de ideia sobre a camada: um estudo que comparasse, em sistemas parecidos, o custo total de adotar o modelo externo e o de traduzi-lo, ao longo de cinco anos.

## Problemas em aberto
::: aberto O efeito da camada, separado do resto
A revisão de Özkan e colegas pede mais avaliação empírica do projeto guiado por domínio [@ozkan2025, p. 1 da versão no arXiv]. **Como investigar:** acompanhar integrações novas em uma empresa grande, algumas com camada e outras sem, escolhidas por data e não por preferência. **Dado:** esforço por mudança vinda de fora, incidentes, tempo até desligar o fornecedor. **Ameaça:** as integrações difíceis receberem mais camadas, o que faria a camada parecer culpada.
:::

::: aberto Quantos significados ainda não vimos, quando as linhas não são independentes
Chandra e colegas mostram que o caso com dependência exige condições sobre a sequência [@chandra2023, p. 1]. Dados de sistemas antigos vêm em blocos: por posto, por mutirão, por convênio. **Como investigar:** comparar o estimador com a verdade em bases já migradas, em que todos os códigos acabaram conhecidos. **Dado:** erro da estimativa por tipo de sorteio. **Ameaça:** bases migradas terem sido limpas antes.
:::

::: aberto Quanto dura o provisório
Há medidas sobre a remoção de soluções provisórias anotadas em comentários [@maldonado2017]. Não encontramos medidas sobre camadas inteiras. **Como investigar:** datar a criação e a remoção de pastas de integração em repositórios com histórico longo. **O que mudaria a prática:** saber se a data escrita no começo altera a duração.
:::

## O que levar para a próxima revisão
1. Descubra se a diferença é de contexto, de definição ou de época. Só a primeira é trabalho de formato.
2. Desenhe a fachada pelas perguntas de casa, e não pelas colunas de fora.
3. Dê validade no tempo a cada código.
4. Estime o que ainda não apareceu antes de prometer que a tabela está pronta.
5. Decida, campo a campo, o que fazer quando não se sabe, e diga quem paga o erro.
6. Confira todo dia que entrou é igual a traduzido mais em revisão.
7. Procure os nomes de fora com uma máquina. Procure as ideias de fora com uma pessoa.
8. Escreva o destino da camada no dia em que ela nasce.
