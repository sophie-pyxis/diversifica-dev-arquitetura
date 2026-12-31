# ideia
## O contrato fica no meio, e não de um lado
A primeira passada mostrou um texto que uma máquina confere. Falta dizer **quem** está preso por ele. A resposta mais comum é "quem produz". Ela está pela metade.

Pense em três conjuntos de linhas. O que a origem de fato manda, hoje e nos dias estranhos. O que o contrato permite. E o que cada pessoa que usa sabe tratar sem errar. O contrato cumpre o seu papel quando fica entre os outros dois.

::: definicao Contrato de dados como fronteira
Seja $P$ o conjunto das linhas que quem produz pode mandar, e $C_i$ o conjunto das linhas que o leitor $i$ trata corretamente. Um contrato é um conjunto $K$ de linhas permitidas. Ele é **cumprido** quando $P \subseteq K$, e **serve** ao leitor $i$ quando $K \subseteq C_i$.
:::

São duas promessas, com dois donos. $P \subseteq K$ é dever de quem produz. $K \subseteq C_i$ é dever de quem usa: aguentar tudo o que o contrato permite, mesmo o que nunca apareceu. Um relatório que quebra no primeiro `turno` igual a 3, permitido desde o primeiro dia, não foi traído. Ele não leu o contrato.

As outras partes, como prazo, resposta à falha e regra de mudança, estão em [aula:sdcontrato], com um caso completo. Aqui vamos ao que uma máquina consegue conferir, até onde ela consegue, e ao que acontece com as pessoas quando ela começa a apontar.

## De onde veio a palavra, e o que mudou no caminho
Bertrand Meyer trouxe o contrato para dentro do programa em 1992. O documento protege os dois lados: diz a quem contrata **quanto** receberá, e a quem é contratado **quão pouco** já é suficiente [@meyer1992, p. 41]. Dele vem também uma regra que o mundo dos dados esqueceu, a das cláusulas escondidas. Se o contrato está completo, ninguém pode cobrar o que não está nele [@meyer1992, p. 41 e 42].

Em 2006, Ian Robinson virou a seta. No exemplo dele, um serviço de busca de produtos devolve um campo que diz se há estoque. O campo é caro de calcular. A equipe pergunta, e ninguém o usa. Mesmo assim, tirá-lo quebraria todo mundo, porque cada leitor validava o documento **inteiro** [@robinson2006]. A proposta: cada leitor escreve só o que precisa, e o contrato de quem produz é derivado da soma desses pedidos. Ele chamou isso de contrato dirigido por quem consome.

| | Quem escreve primeiro | O que o contrato diz | O que o autor avisa |
|---|---|---|---|
| Meyer, 1992 | quem oferece a rotina | condição de entrada e de saída | conferir a mesma coisa nos dois lados só acrescenta complexidade |
| Robinson, 2006 | quem usa | a soma do que os leitores precisam | o serviço perde a unidade ao atender pedidos fora do seu propósito |
| padrão aberto ODCS, 3.2.0 | quem produz, em um arquivo YAML | esquema, qualidade, equipe, nível de serviço | não encontramos no texto uma lista de riscos |

A última coluna resume Meyer [@meyer1992, p. 41], Robinson [@robinson2006, seção Liabilities] e a nossa leitura do padrão [@odcs2026].

Na definição desta aula, os dois primeiros são os extremos do mesmo intervalo. Meyer olha $P \subseteq K$. Robinson olha $K \subseteq C_i$. Falta escolher onde, entre os dois, pôr o contrato.

## O que cabe aqui
- [aula:sdcontrato] defende o caso inteiro: prazo, versão do dia, quem decide o que não está escrito.
- [aula:evolucao] trata a mudança que **já chegou**, vista de quem recebe. [aula:confirmarorigem] é a conversa anterior.
- [aula:substituir] prova a regra geral de trocar uma peça por outra. Usamos a versão dela para tabelas.
- [aula:dbtcontrato] e [aula:schemareg] mostram ferramentas. [aula:gate] escolhe a reação quando a conferência falha.
- [aula:dataproduct] cuida da ficha, do dono e do fim de um produto de dados.

# imagine
## O pedido do bolo tem uma linha que ninguém lê
A folha da confeitaria acerta em três coisas: vem antes, vale para os dois e tem um telefone. Ela esconde duas.

**Quem encomenda também promete.** A folha diz "sem nozes". Se a festa tem alguém alérgico a leite e isso não foi escrito, a confeitaria cumpriu o pedido e a pessoa passou mal. O erro foi de quem pediu. Em dados, isso acontece toda vez que um relatório supõe algo e não conta: que as linhas vêm em ordem, que nunca haverá valor zero, que a loja 9 não existe.

**O bolo é um só.** Uma tabela tem milhões de linhas, e há promessas que nenhuma linha sozinha consegue quebrar. "Cada pedido aparece uma vez" é verdade para qualquer linha isolada. Só a tabela inteira a desmente. A seção "Linha a linha" mostra que essa diferença decide o que dá para consertar e o que obriga a parar.

# preveja
## "Passou no contrato, então está certo"
Volte ao contrato da cantina: `id` inteiro e `valor_centavos` inteiro. Antes de rodar, aposte quantas das cinco linhas abaixo ele recusa.

::: experimento Cinco linhas estranhas diante do mesmo contrato
```python rodar
TIPOS = {"int": int, "str": str}
contrato = {"id": "int", "valor_centavos": "int"}


def violacoes(linha):
    return [c for c, t in contrato.items() if not isinstance(linha.get(c), TIPOS[t])]


casos = {
    "valor negativo": {"id": 1, "valor_centavos": -1250},
    "reais redondos": {"id": 2, "valor_centavos": 12},
    "verdadeiro": {"id": 3, "valor_centavos": True},
    "campo a mais": {"id": 4, "valor_centavos": 900, "cpf": "x"},
    "id repetido": {"id": 1, "valor_centavos": 900},
}
for nome, linha in casos.items():
    print(f"{nome:15} violações: {violacoes(linha)}")
```
:::

Nenhuma. O valor negativo é inteiro. Os doze reais de um lanche, escritos como 12, também são. `True` passa porque, em Python, verdadeiro é um tipo de inteiro. O CPF que ninguém pediu entrou sem comentário. E o `id` repetido não tem como ser visto, porque a função olha uma linha por vez.

A lista vazia da primeira passada quer dizer "nenhuma promessa **escrita** foi quebrada". O contrato da cantina escreveu duas. Cada um dos cinco casos pede uma linha a mais: faixa, unidade no nome com faixa coerente, tipo mais severo, regra para campo desconhecido e uma regra sobre o conjunto.

## "Quanto mais apertado, melhor"
Apertar o contrato parece cuidado. Olhe pela definição. Cada linha retirada de $K$ ajuda quem usa, porque há menos casos a tratar. E aumenta a chance de uma linha legítima de amanhã ser recusada.

O outro extremo é tão ruim quanto e mais silencioso. Um contrato que permite tudo **nunca** é violado.

::: teorema Alargar apaga alarmes e garantias na mesma medida
Se $K \subseteq K'$, toda linha que viola $K'$ viola também $K$, e todo leitor servido por $K'$ é servido também por $K$. Se $K$ é o conjunto de todas as linhas possíveis, nenhuma linha o viola, e só é servido o leitor que sabe tratar qualquer coisa.
:::
::: demonstracao
Uma linha viola $K'$ quando está fora de $K'$. Como $K \subseteq K'$, está fora de $K$. Se o leitor $i$ é servido por $K'$, então $K \subseteq K' \subseteq C_i$. Para a última frase: nada está fora do conjunto de tudo, e $K \subseteq C_i$ passa a exigir que $C_i$ seja o conjunto de tudo. $\blacksquare$
:::

Guarde a consequência, porque ela volta em uma cena com gente: **"zero violações no ano" pode ser um contrato cumprido ou um contrato vazio**. O número é igual nos dois casos.

## "A versão conta o que mudou"
A numeração em três partes promete muito: maior quebra, menor acrescenta, ajuste conserta. Andrew Habib e colegas conferiram essa promessa em um projeto aberto de coleta de eventos, o Snowplow, que versiona os seus esquemas dessa forma. Em cinco mudanças, o número não correspondia ao que a mudança fazia [@habib2021, p. 627 e 628].

A mais grave trocou o nome de dois campos obrigatórios e subiu de 1.0.0 para 1.0.1, como se fosse um retoque. Outras erraram para o lado do susto: subiram a versão maior sem ter quebrado nada. A equipe do projeto confirmou as cinco. O número de versão é a **opinião** de quem publicou, até que alguém o calcule. É o que faremos.

# rodar
## Entre o que sai e o que se aguenta existe uma folga
Uma central de triagem de recicláveis tem duas balanças, que mandam pesagens com o tipo de material. Duas áreas leem: o pagamento e o transporte. O programa trata só o campo `material`, para caber na tela. Ele testa quatro contratos.

::: experimento Quatro contratos para as mesmas balanças
```python rodar
sai = {
    "balança A": {"PET", "vidro"},
    "balança B": {"PET", "lata"},
}
usa = {
    "pagamento": {"PET", "vidro", "lata", "papel"},
    "transporte": {"PET", "vidro", "lata", "papel", "óleo"},
}


def situacao(contrato):
    viola = [p for p, s in sai.items() if not s <= contrato]
    sem = [c for c, a in usa.items() if not contrato <= a]
    return viola or "-", sem or "-"


minimo = set.union(*sai.values())
maximo = set.intersection(*usa.values())
for nome, contrato in {
    "justo": minimo,
    "folgado": maximo,
    "apertado demais": {"PET", "vidro"},
    "nunca quebra": maximo | {"óleo", "outro"},
}.items():
    viola, sem = situacao(contrato)
    print(f"{nome:16} viola: {viola} | sem garantia: {sem}")
print("cabe um contrato:", minimo <= maximo)
```
:::

Dois contratos funcionam, e são diferentes. O **justo** permite só o que sai hoje: PET, vidro e lata. O **folgado** permite tudo o que as duas áreas aguentam, e inclui papel, que ninguém manda ainda. O apertado demais acusa a balança B por mandar lata. O último não acusa ninguém, e deixou as duas áreas sem garantia.

Qual dos dois primeiros escolher? A resposta está em quem você quer deixar livre. Com o justo, o pagamento pode mudar o próprio programa e deixar de tratar papel. Com o folgado, as balanças podem começar a mandar papel sem pedir. **A folga é uma só, e o contrato diz de quem ela é.** Escreva essa escolha ao lado do arquivo, porque daqui a um ano ninguém vai lembrar que foi uma escolha.

```svg alt="Três caixas, uma dentro da outra. A de dentro, o que a origem manda: PET, vidro e lata. A do meio, tracejada, o contrato, que também permite papel. A de fora, o que os leitores tratam, que inclui óleo" legenda="A linha tracejada pode ficar em qualquer lugar entre as outras duas. Se a caixa de dentro furar a de fora, não há onde desenhá-la."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="14" y="14" width="372" height="262" rx="10" fill="#13202f" stroke="#6aaeff" stroke-width="2"/><text x="28" y="38" fill="#6aaeff" font-size="15" text-anchor="start" font-weight="700">os leitores tratam</text><rect x="48" y="56" width="304" height="186" rx="10" fill="#2a2713" stroke="#facc15" stroke-width="2" stroke-dasharray="8 6"/><text x="62" y="80" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">o contrato permite</text><rect x="92" y="98" width="216" height="96" rx="10" fill="#12281f" stroke="#34d399" stroke-width="2"/><text x="200" y="122" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">a origem manda</text><text x="200" y="150" fill="#e6edf3" font-size="15" text-anchor="middle">PET, vidro</text><text x="200" y="174" fill="#e6edf3" font-size="15" text-anchor="middle">lata</text><text x="200" y="222" fill="#facc15" font-size="15" text-anchor="middle">papel: folga da origem</text><text x="200" y="264" fill="#6aaeff" font-size="15" text-anchor="middle">óleo: folga dos leitores</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3s" repeatCount="indefinite" path="M300 160L336 200L300 216"/></circle></svg>
```

## Para que serve o do meio, demonstrado
Sem contrato, cada par precisa ser conferido: esta balança com aquele leitor. Com ele, cada lado olha um texto só.

::: teorema O contrato do meio separa os dois lados
Sejam $P_1, \dots, P_n$ o que cada origem manda e $C_1, \dots, C_m$ o que cada leitor trata.

**(a)** Existe um contrato cumprido por todas as origens e que serve a todos os leitores se, e somente se, toda linha que alguma origem manda é tratada por todos os leitores.

**(b)** Se $K$ é um desses contratos, qualquer origem pode trocar $P_j$ por outro conjunto dentro de $K$, e qualquer leitor pode trocar $C_i$ por outro que contenha $K$, ao mesmo tempo e sem se consultar, e tudo continua certo.
:::
::: demonstracao
**(a)** Chame de $U$ a união dos $P_j$ e de $I$ a interseção dos $C_i$. Se $K$ existe, então $P_j \subseteq K \subseteq C_i$ para todo par, logo $U \subseteq K \subseteq I$. Na volta, se $U \subseteq I$, o próprio $K = U$ serve. $K = I$ também serve, e todo conjunto entre os dois.

**(b)** Depois das trocas, ainda vale $P'_j \subseteq K \subseteq C'_i$. Então toda linha de $P'_j$ está em $C'_i$. A conta usou só o que cada lado promete a $K$, e nada do outro lado. $\blacksquare$
:::

A parte (b) é o motivo econômico do contrato. São $n + m$ conferências no lugar de $n \times m$. Com quatro origens e nove leitores, 13 em vez de 36. E a frase "sem se consultar" é o que duas equipes ganham: a reunião deixa de ser obrigatória para as mudanças que cabem.

A parte (a) dá um diagnóstico para a reunião que não anda. Se $U$ não cabe em $I$, **não existe** texto que resolva. Alguma origem manda algo que algum leitor não aguenta. Ou ela para, ou ele aprende, ou alguém traduz no meio. Reescrever o YAML pela quinta vez não muda isso.

## O padrão aberto, lido como quem vai assinar
O Open Data Contract Standard é um formato mantido em aberto, na versão 3.2.0 quando o lemos, em 30 de dezembro de 2026. Ele resolve um problema real: todo mundo escreve os mesmos campos com os mesmos nomes. Quatro leituras ajudam a usá-lo bem.

**Quase nada é obrigatório.** Entre as informações gerais, só são exigidos a versão do padrão, o tipo do arquivo, um identificador e a versão do contrato [@odcs2026, seção Fundamentals]. Dono, finalidade, qualidade e prazo são opcionais. Um arquivo válido pode não prometer nada.

**Regra em texto é bem-vinda.** Há quatro espécies de regra de qualidade: texto para gente, métrica de uma lista, consulta SQL e trecho de ferramenta [@odcs2026, seção Data Quality]. A primeira, "o e-mail foi verificado pelo sistema", nenhuma máquina confere. Escrever assim é honesto: a promessa existe, e fica visível que a prova falta.

**A gravidade existe, e a reação não.** Há um campo `severity`, sem lista de valores, e outro para o impacto no negócio. Não encontramos nas seções lidas um campo que diga *o que fazer* quando a regra falha: parar, separar ou avisar. Combine isso à parte. É o assunto de [aula:gate].

**Uma regra admite duas leituras.** O operador `mustBeBetween` aparece em uma tabela com o símbolo ∈ e o exemplo `[0, 100]`, que se lê "de 0 a 100, com as pontas". Logo abaixo, o texto o declara equivalente a "maior que" e "menor que", sem as pontas [@odcs2026, seção Data Quality]. O exemplo do próprio padrão pede entre 100 e 120 linhas. Duas ferramentas podem ler o mesmo arquivo assim:

::: experimento A mesma regra, duas ferramentas de boa-fé
```python rodar
def pela_equivalencia(x, a, b):
    return a < x < b


def pelo_simbolo(x, a, b):
    return a <= x <= b


faixa = [100, 120]
for linhas in (99, 100, 110, 120):
    a = "passa" if pela_equivalencia(linhas, *faixa) else "falha"
    b = "passa" if pelo_simbolo(linhas, *faixa) else "falha"
    print(linhas, "linhas | A:", a, "| B:", b)
```
:::

Com 100 linhas, uma falha e a outra passa. Isto é um achado de leitura desta aula, e uma versão futura pode corrigi-lo. Enquanto isso, escreva "maior ou igual" e "menor ou igual" separados. E tenha um teste **na ponta**: é lá que as pessoas discordam, também sem máquina nenhuma.

# linhas
## Comparar contratos é procurar uma linha
O desafio da primeira passada comparou duas versões pelo nome e pelo tipo dos campos. Agora dá para dizer o que se quer saber. A versão nova é segura para quem confiava na antiga quando $K_{\text{novo}} \subseteq K_{\text{velho}}$: tudo o que passa a ser permitido já era. Se não é segura, existe uma linha que prova isso, permitida pelo novo e proibida pelo velho. Lyes Attouche e colegas chamam essa linha de **testemunha**, e mostram que várias perguntas sobre esquemas se reduzem a achar uma [@attouche2022, p. 1 da versão aberta].

O programa trabalha com faixas de números e com a permissão de vazio. Ele responde com a testemunha.

::: experimento O comparador que mostra a linha
```python rodar
def vazio(campo):
    return campo["min"] > campo["max"] and not campo["nulo"]


def testemunha(novo, velho):
    """Linha que `novo` aceita e `velho` recusa, ou None."""
    if any(vazio(c) for c in novo.values()):
        return None
    base = {n: c["min"] if c["min"] <= c["max"] else None for n, c in novo.items()}
    for nome, v in velho.items():
        n = novo.get(nome)
        if n is None:
            return base | {nome: "(ausente)"}
        if n["nulo"] and not v["nulo"]:
            return base | {nome: None}
        if n["min"] <= n["max"]:
            if n["min"] < v["min"]:
                return base | {nome: n["min"]}
            if n["max"] > v["max"]:
                return base | {nome: n["max"]}
    return None


def campo(a, b, nulo=False):
    return {"min": a, "max": b, "nulo": nulo}


v1 = {"peso_g": campo(1, 800_000), "turno": campo(1, 3)}
mudancas = {
    "coluna nova": v1 | {"doca": campo(1, 9)},
    "faixa menor": v1 | {"peso_g": campo(1, 500_000)},
    "turno da noite": v1 | {"turno": campo(1, 4)},
    "peso opcional": v1 | {"peso_g": campo(1, 800_000, True)},
    "sem turno": {"peso_g": campo(1, 800_000)},
}
for nome, novo in mudancas.items():
    t = testemunha(novo, v1)
    fim = "compatível" if t is None else f"quebra com {t}"
    print(f"{nome:15}", fim)
```
:::

"Quebra com turno 4" vale mais em uma revisão do que "incompatível". A pessoa que publicou o turno da noite lê o exemplo e sabe a quem perguntar. O caso "peso opcional" é o que o comparador da primeira passada deixava passar: nome igual, tipo igual, e agora pode vir vazio.

A coluna nova saiu como compatível por uma escolha escondida: supomos que o contrato velho **aceita campos que não conhece**. Um contrato fechado, que os proíbe, daria a resposta contrária. Escreva qual é o seu. No caso do Snowplow, o esquema era fechado [@habib2021, p. 627], e isso muda quem quebra.

::: teorema Sem regra entre colunas, compare coluna por coluna
Sejam $K = A_1 \times \dots \times A_c$ e $L = B_1 \times \dots \times B_c$ contratos que dizem, para cada coluna, os valores permitidos, sem regra que ligue duas colunas. Então $K \subseteq L$ se, e somente se, algum $A_k$ é vazio ou $A_k \subseteq B_k$ para toda coluna $k$.
:::
::: demonstracao
Se algum $A_k$ é vazio, nenhuma linha satisfaz $K$, e o conjunto vazio cabe em qualquer outro. Se todo $A_k$ está em $B_k$, uma linha de $K$ tem cada valor em $B_k$ e está em $L$.

Falta a volta. Suponha que nenhum $A_k$ é vazio e que, na coluna $j$, um valor $x$ está em $A_j$ e não em $B_j$. Escolha um valor qualquer de $A_k$ para cada outra coluna, o que é possível porque nenhum é vazio, e ponha $x$ na coluna $j$. A linha está em $K$ e não está em $L$. $\blacksquare$
:::

A demonstração **é** o programa: `base` escolhe um valor de cada coluna, e o laço procura o $x$. O caso vazio parece capricho e aparece na vida real, quando alguém escreve mínimo 10 e máximo 5. O contrato fica impossível de cumprir, e uma comparação apressada o declara compatível com tudo. Com razão, aliás.

## Uma regra entre duas colunas estraga a conta curta
Na balança, a tara (o peso da caixa vazia) não pode passar do peso bruto. Essa frase liga duas colunas, e o teorema deixa de valer. O programa abaixo confere por enumeração, com valores de 0 a 100.

::: experimento O texto mudou, e o conjunto não
```python rodar
def linhas(regra):
    faixa = range(0, 101)
    return {(t, p) for t in faixa for p in faixa if regra(t, p)}


velho = lambda tara, peso: tara <= peso
sem_regra = lambda tara, peso: tara <= 50 and peso >= 50
regra_a_mais = lambda tara, peso: tara <= peso and tara < 101


def cabe(novo, antigo):
    sobra = linhas(novo) - linhas(antigo)
    return "cabe" if not sobra else f"não cabe, veja {min(sobra)}"


print("tirou a regra, apertou as faixas:", cabe(sem_regra, velho))
print("mesma regra, texto diferente:", cabe(regra_a_mais, velho))
print("e na volta:", cabe(velho, regra_a_mais))
print("só tirou a regra:", cabe(lambda t, p: True, velho))
```
:::

A primeira resposta contraria a leitura do texto. A regra "tara menor ou igual ao peso" foi **apagada**, e o contrato novo ainda cabe no velho: com a tara até 50 e o peso a partir de 50, a regra continua verdadeira sem estar escrita. A segunda e a terceira mostram dois textos diferentes para o mesmo conjunto. Uma ferramenta que compara textos erraria nas três.

Enumerar serve para números até 100. Para esquemas de verdade é preciso raciocinar sobre o conjunto, e isso tem um preço conhecido. Attouche e colegas reúnem os resultados para o JSON Schema: decidir se existe **alguma** linha válida é completo para PSPACE sem recursão, e para EXPTIME com ela, deixando de fora a regra de itens únicos [@attouche2022, p. 2 da versão aberta]. Em português: nos piores casos, o tempo pode crescer muito mais depressa que o tamanho do esquema. O mesmo grupo mediu que, em milhares de esquemas reais, o algoritmo se comporta bem.

A equipe de Habib trilhou o caminho prático. A ferramenta dela responde "cabe", "não cabe" ou **"não sei"**. Em 300 pares conferidos à mão, acertou todas as 278 respostas que deu, e em 22 disse que não sabia. Uma ferramenta anterior, que se arriscava mais, errou em 65 dos 288 casos em que respondeu [@habib2021, p. 629]. Ao ligar o conferidor a um sistema de aprendizado de máquina e a um de eventos, o grupo achou 43 defeitos reais.

Fique com o desenho da resposta. Um comparador que diz "não sei" manda o caso para uma pessoa. Um comparador que chuta manda o caso para a produção.

## Há promessas que nenhuma linha consegue quebrar
A função `violacoes` recebe **uma linha**. O `id` repetido passou por ela, e passaria por qualquer versão melhorada. Dá para dizer exatamente quais regras cabem em uma função assim.

::: teorema O que se decide linha a linha
Considere uma regra que aprova ou reprova tabelas, e que aprova a tabela vazia. Existe um conjunto $R$ de linhas boas tal que "a tabela é aprovada se todas as suas linhas estão em $R$" se, e somente se, a regra tem duas propriedades: toda parte de uma tabela aprovada é aprovada, e empilhar duas tabelas aprovadas dá uma tabela aprovada.
:::
::: demonstracao
Se $R$ existe, uma parte de uma tabela feita de linhas de $R$ é feita de linhas de $R$, e a pilha de duas também.

Na volta, chame de $R$ o conjunto das linhas que, sozinhas em uma tabela, são aprovadas. Tome uma tabela aprovada. Cada linha dela, sozinha, é uma parte, e portanto é aprovada: está em $R$. Tome agora uma tabela com todas as linhas em $R$. Ela é a pilha de tabelas de uma linha, todas aprovadas. Pela segunda propriedade, aplicada uma vez por linha, a tabela é aprovada. $\blacksquare$
:::

Passe as regras do padrão aberto por esse crivo.

| Regra | Uma parte de tabela boa é boa? | Empilhar duas boas dá boa? | Decide linha a linha? |
|---|---|---|---|
| nenhum valor vazio | sim | sim | sim |
| valor em uma lista | sim | sim | sim |
| menos de 1% de vazios | **não** | sim | não |
| `id` sem repetição | sim | **não** | não |
| pelo menos 100 linhas | **não** | sim | não |
| soma igual à do outro sistema | **não** | **não** | não |

A terceira linha surpreende. Uma tabela com um vazio em mil linhas passa. A parte dela que só tem a linha vazia reprova. E "pelo menos 100 linhas" já cai antes do teorema, porque reprova a tabela vazia, que toda regra de linha aprova.

Três consequências práticas saem da última coluna. Regra de linha pode ser conferida **antes** de o conjunto existir, por quem produz, evento por evento. Pode ser dividida entre máquinas sem combinar nada. E, quando falha, aponta a linha culpada. As outras precisam do conjunto fechado e, quando falham, não apontam ninguém: se dois registros têm o mesmo `id`, qual deles é o errado? É por isso que a reação a elas não pode ser a mesma, e a aula [aula:gate] começa daí.

```svg alt="À esquerda, três linhas conferidas uma a uma, e a do turno 4 é recusada. À direita, duas linhas com id 7, cada uma boa sozinha, unidas por um colchete com um ponto de interrogação" legenda="Regra de linha aponta a linha. Regra de tabela acusa um grupo, e escolher quem sai é outra decisão."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="100" y="28" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">regra de linha</text><text x="300" y="28" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">regra de tabela</text><path d="M200 14V276" stroke="#33415a" stroke-width="2"/><rect x="24" y="48" width="118" height="36" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="83" y="72" fill="#e6edf3" font-size="15" text-anchor="middle">turno 1</text><path d="M156 66l7 8 13-16" stroke="#34d399" stroke-width="4" fill="none"/><rect x="24" y="94" width="118" height="36" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="83" y="118" fill="#e6edf3" font-size="15" text-anchor="middle">turno 4</text><path d="M156 104l16 16M172 104l-16 16" stroke="#fb8b8b" stroke-width="4"/><rect x="24" y="140" width="118" height="36" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="83" y="164" fill="#e6edf3" font-size="15" text-anchor="middle">turno 3</text><path d="M156 158l7 8 13-16" stroke="#34d399" stroke-width="4" fill="none"/><text x="100" y="216" fill="#e6edf3" font-size="15" text-anchor="middle">a culpada aparece</text><text x="100" y="238" fill="#e6edf3" font-size="15" text-anchor="middle">e sai sozinha</text><rect x="222" y="60" width="110" height="36" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="277" y="84" fill="#e6edf3" font-size="15" text-anchor="middle">id 7, PET</text><rect x="222" y="116" width="110" height="36" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="277" y="140" fill="#e6edf3" font-size="15" text-anchor="middle">id 7, lata</text><path d="M340 78h22v56h-22" stroke="#fb8b8b" stroke-width="4" fill="none"/><text x="378" y="112" fill="#fb8b8b" font-size="24" text-anchor="middle" font-weight="700">?</text><text x="300" y="184" fill="#e6edf3" font-size="15" text-anchor="middle">cada uma passa;</text><text x="300" y="206" fill="#e6edf3" font-size="15" text-anchor="middle">juntas, falham</text><text x="300" y="238" fill="#fb8b8b" font-size="15" text-anchor="middle">qual é a errada?</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="2.4s" repeatCount="indefinite" path="M340 78h22v56h-22"/></circle></svg>
```

# quebre
## O apontado nem sempre é o culpado
O conserto da primeira passada imprime "Avisar: cantina". Parece que a máquina descobriu quem errou. Ela descobriu **onde a conferência falhou**, e as duas coisas se separam com facilidade.

Lukas Lazarek e colegas mediram essa distância em programas. O grupo conta que a ideia de culpa em contratos nasceu do desejo de saber qual parte do código entregou o valor errado, e que havia vinte anos de fé nela sem evidência [@lazarek2019, p. 2]. Eles plantaram defeitos em programas pequenos e seguiram o apontado, reforçando o contrato dele até a culpa mudar de lugar. Na maioria dos casos, o caminho chega ao defeito. Em um dos programas, para alguns defeitos, a culpa parou em quem não tinha nada com isso [@lazarek2019, p. 20 e 22].

O padrão desse caso cabe na balança. Traduzimos o exemplo do artigo para etiquetas, e os números são nossos.

```svg alt="Um rolo com quatro etiquetas, três do dia e uma da noite. A balança A puxa três em vez de duas. A balança B recebe a quarta, da noite, e a conferência falha nela" legenda="O defeito nasce na A. A conferência falha na B, que usou a etiqueta que sobrou."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="26" fill="#a9b7c6" font-size="15" text-anchor="middle">rolo de etiquetas, em ordem</text><rect x="56" y="38" width="62" height="42" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="87" y="56" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">1</text><text x="87" y="74" fill="#6aaeff" font-size="15" text-anchor="middle">dia</text><rect x="132" y="38" width="62" height="42" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="163" y="56" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">2</text><text x="163" y="74" fill="#6aaeff" font-size="15" text-anchor="middle">dia</text><rect x="208" y="38" width="62" height="42" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="239" y="56" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">3</text><text x="239" y="74" fill="#6aaeff" font-size="15" text-anchor="middle">dia</text><rect x="284" y="38" width="62" height="42" rx="10" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="315" y="56" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">4</text><text x="315" y="74" fill="#f472b6" font-size="15" text-anchor="middle">noite</text><g fill="none" stroke-width="3"><path d="M87 84L96 136" stroke="#6aaeff"/><path d="M163 84L118 136" stroke="#6aaeff"/><path d="M239 84L140 138" stroke="#fb8b8b" stroke-dasharray="7 5"/><path d="M315 84L300 136" stroke="#f472b6"/></g><rect x="34" y="142" width="150" height="62" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="109" y="168" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">balança A</text><text x="109" y="190" fill="#fb8b8b" font-size="15" text-anchor="middle">puxou 3, não 2</text><rect x="224" y="142" width="150" height="62" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="299" y="168" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">balança B</text><text x="299" y="190" fill="#facc15" font-size="15" text-anchor="middle">ficou com a 4</text><text x="109" y="236" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">o defeito</text><text x="299" y="236" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">a conferência falha</text><text x="200" y="274" fill="#a9b7c6" font-size="15" text-anchor="middle">o contrato só olha a B</text><circle class="pulso" r="5" fill="#f472b6"><animateMotion dur="2.4s" repeatCount="indefinite" path="M315 84L300 136"/></circle></svg>
```

O contrato conferiu a balança B, e a etiqueta errada saiu dela. O defeito está na A, que puxou três etiquetas quando deveria puxar duas. Nenhuma regra escrita para a B desvia a culpa para a A. A promessa quebrada era sobre a **ordem de uso de uma coisa comum**, e ninguém a escreveu.

São programas de laboratório, com defeitos plantados por mutação, e os próprios autores avisam que defeitos de verdade podem ser diferentes [@lazarek2019, p. 24]. A lição que levamos é de vocabulário. A mensagem deve dizer "a conferência falhou aqui", e não "a culpa é de".

## Cinco mensagens em seis semanas
**Segunda-feira, revisão de mudança.** A equipe da balança propõe a versão 2 do contrato de pesagens. Descrição: "simplificar tipos". `peso_g` passa de inteiro para texto. `material` e `turno` também, e tudo fica opcional. O teste automático rodou a proposta contra o ano inteiro e respondeu em verde: *nenhuma violação*.

Gumercindo, que fecha o pagamento das cooperativas, leu e escreveu: "Isto não é um contrato. É uma desistência."

Ele tinha razão, e a história começa antes. A Central Três Esteiras, as pessoas e os números são inventados.

Em março, a balança mandou quilos no lugar de gramas por nove dias. Gumercindo avisou três vezes, e a resposta foi que olhariam. Duzentas e doze pessoas que trabalham na triagem receberam errado em uma sexta-feira. Em abril veio o contrato, e com ele um robô que escreve no canal geral, para 140 pessoas:

*CONTRATO QUEBRADO: pesagens. Responsável: equipe da balança.*

Foi a primeira coisa que funcionou. O conserto passou a sair no mesmo dia. Em seis semanas, houve cinco mensagens. Eliete, que chefia a equipe da balança, de quatro pessoas, guardou as cinco.

| Semana | O que o robô viu | De onde veio |
|---|---|---|
| 1 | peso com casas decimais | atualização da balança, feita pelo fornecedor |
| 2 | `turno` igual a 4 | a direção de operação abriu o turno da noite |
| 4 | peso acima do limite | Gumercindo baixou o teto para 500 kg e não avisou; o fardo de 620 kg era real |
| 5 | peso com casas decimais | o mesmo fornecedor, outra vez |
| 6 | campo com nome trocado | a equipe da balança |

Cinco vezes o mesmo nome no canal, e **uma** falha nascida ali. Na quarta mensagem, alguém de outra área respondeu com uma figurinha. Uma das quatro pessoas da equipe pediu para sair do canal. Na semana seguinte apareceu a versão 2.

### A proposta é ruim, e faz sentido
O teorema da seção "Preveja" explica o verde. Um contrato que permite tudo nunca é violado, e deixa de servir a quem usa. A equipe da balança descobriu sozinha o único conserto que dependia só dela.

Não é preciso supor má-fé. Eliete responde por um número que não controla: o fornecedor atualiza quando quer, a operação muda turnos, o leitor aperta regras. Uma pessoa entrevistada por Iisa Paananen, em uma empresa finlandesa que começava a usar contratos de dados, disse quase a mesma coisa: ninguém pode ser responsável pelo que não consegue controlar [@paananen2025, p. 67].

E Gumercindo não quer humilhar ninguém. Ele passou março pedindo com educação e viu 212 pessoas receberem errado. O canal público deu a ele o que a educação não deu. Pedir que volte ao pedido em particular soa como pedir que volte a março.

### Três formas de apontar, e o preço de cada uma
**Continuar como está.** O conserto sai no dia. O preço é a versão 2, ou uma parecida, toda vez que a equipe puder escolher.

**Tornar tudo particular.** A equipe respira. E ninguém fora dela sabe que o pagamento de sexta está em risco, que foi o problema de março.

**Dar um caminho à mensagem.** Foi a que escolheram, em uma conversa de quarenta minutos, com a tabela das cinco na mesa. A mensagem vai primeiro a Eliete e a Gumercindo, com a linha que falhou. Depois de duas horas sem resposta, ela vai ao canal, e diz o **efeito**, com quem está a próxima ação e desde quando. Some a palavra "responsável". A versão 2 é retirada. Os tipos continuam severos, e a conferência passa a rodar também antes, quando a balança é atualizada. Toda mudança de regra, de qualquer lado, precisa do sim dos dois, inclusive o teto de 500 kg.

O preço apareceu na segunda semana. Uma falha às 11h de sexta ficou em particular até as 13h, e o pagamento de 37 pessoas passou para segunda. Gumercindo teve de telefonar. Do lado da balança, cada atualização do fornecedor agora leva meio dia de conferência, e Eliete perdeu uma entrega que tinha prometido em junho. Se pagamentos fossem diários, duas horas de silêncio seriam demais, e o canal deveria vir primeiro.

### O que a pesquisa diz, e até onde
Michael Gill e Cameron Wylie levaram 185 estudantes de uma universidade dos Estados Unidos a receber uma crítica por vídeo, feita por um suposto amigo. Metade estava só. Metade tinha duas pessoas em silêncio na sala, treinadas para não reagir. Com plateia, a **humilhação** relatada foi maior: 3,85 contra 3,37. Vergonha e raiva não mudaram [@gill2026, seção Results]. O efeito da plateia foi mais que o dobro do efeito de uma crítica mais dura.

Isso ilumina o canal com 140 pessoas em que quase ninguém falou: a plateia não precisa rir. E pede cuidado. São estudantes, uma crítica pessoal encenada e um efeito de tamanho médio. O estudo não mediu trabalho, dados nem o que as pessoas fizeram depois. A ligação com a versão 2 é uma leitura desta aula.

A visibilidade também tem defesa séria. Mostrar a nota de um restaurante na porta mudou o que o público escolhia, e a discussão que se seguiu está em [aula:dataproduct]. A diferença que nos parece importante: a nota na porta fala do **serviço**, para quem vai usá-lo. O robô falava de uma **equipe**, para quem passava.

::: exercicio Reescreva o robô
Escreva as duas mensagens do caso da semana 2, em que chegou `turno` igual a 4: a primeira, para Eliete e Gumercindo, e a que vai ao canal duas horas depois, se ninguém responder. Até quatro linhas cada.
:::
::: solucao
**Às 9h, para os dois.** *"A conferência de pesagens parou 318 linhas da noite: `turno` veio 4, e o contrato permite de 1 a 3. Exemplo: linha 88.214, 02h10, PET, 41.300 g. Se não resolvermos até quinta às 18h, essas pesagens ficam fora do pagamento de sexta. Eliete, o turno 4 existe? Gumercindo, o pagamento sabe tratá-lo?"*

**Às 11h, no canal.** *"Pagamento de sexta: 318 pesagens da madrugada ainda não entraram. Motivo: um turno novo que o contrato não previa. Próxima ação: confirmar com a operação se o turno 4 é oficial, com Eliete, desde as 9h. Quem souber quando ele começou, escreva aqui."*

**Correção, de 0 a 5.** Mostra a linha, e não só o nome da regra (1). Diz quem fica sem o quê, e quando (1). Faz uma pergunta que cada um dos dois sabe responder (1). No canal, dá a próxima ação sem afirmar de quem é a falha (1). Reconhece que o contrato pode estar atrasado em relação ao mundo (1). Quem escreve "a balança mandou turno inválido" perde o último ponto: inválido para quem?
:::

**Um degrau acima.** Uma pessoa especialista lê a versão 2 antes do código e pergunta o que tornou a desistência barata. Depois confere o próprio lado: a regra que ela acrescentou na semana 4 também quebrou alguém. Quem dirige as duas áreas olha a tabela das cinco e vê o seu nome em uma linha, a do turno da noite. Foi uma decisão da direção que quebrou o contrato, e o robô a pôs na conta de uma equipe de quatro. O indicador "contratos quebrados por equipe", que alguém vai propor na reunião seguinte, compraria mais versões 2.

## O que dez pessoas esperavam de um contrato
O estudo de Paananen merece ser lido inteiro, porque há poucos assim. Dez pessoas, três unidades de negócio, uma empresa. A autora trabalhava nela, e avisa que isso pode ter inibido queixas e que o caso não se generaliza [@paananen2025, p. 85 e 86].

As falas puxam para lados opostos. Uma pessoa vê ganho em **forçar um dono**: alguém precisa assinar, e essa pessoa passa a existir [@paananen2025, p. 65]. Outra teme que o acordo de compartilhamento vire papel que ninguém consulta, a não ser quando algo dá errado [@paananen2025, p. 60]. Uma terceira conta que, quando o pedido formal de acesso demora duas semanas, ela manda o dado por um caminho menos seguro [@paananen2025, p. 61]. E há a previsão sobre o tempo: no curto prazo dá trabalho, no médio empata, no longo economiza [@paananen2025, p. 61].

A terceira fala é a mais útil para quem vai desenhar. Um contrato que atrasa a entrega cria o desvio que ele deveria impedir. Como o trabalho formal não ganha gente só por estar assinado está em [aula:podatab].

## Quando não escrever um
- **Um leitor, na mesma equipe, publicado junto.** Um teste resolve, como já disse a primeira passada.
- **Dado de exploração, que muda toda semana de propósito.** Um contrato frouxo dá falsa segurança. Escreva "sem garantia, pergunte antes de usar", com data.
- **A origem é de fora e não vai assinar.** Um órgão público ou um fornecedor pequeno não lerá o seu YAML. Escreva o contrato mesmo assim, do seu lado, como **suposição** conferida na chegada, e não o chame de acordo.
- **Ninguém vai atualizá-lo.** O contrato envelhecido que barra dado bom está em [aula:sdcontrato]. Sem uma pessoa e uma hora por mês, ele fará isso.

# agora
## O primeiro contrato, em uma manhã
Escolha uma tabela que outra equipe usa para decidir ou cobrar.

1. **Pergunte aos leitores antes de abrir o editor.** Para cada um: que campos usa, que valores não sabe tratar, o que supõe sem ter escrito. As suposições são a parte valiosa.
2. **Meça o que sai hoje**, por campo: menor, maior, vazios, lista de valores.
3. **Ponha os dois lado a lado.** Onde o que sai não cabe no que se aguenta, pare: não é caso de texto, e sim de conversa. Onde sobra folga, escolham de quem ela é e escrevam.
4. **Separe as regras em duas listas**: as que se decidem linha a linha e as que pedem a tabela fechada.
5. **Teste as pontas.** Uma linha em cada limite, uma vazia, uma com campo desconhecido, uma repetida.
6. **Combinem a mensagem da falha.** Para quem vai, o que mostra, em quanto tempo sobe. Façam isso na manhã calma.

## Exercícios, do reconhecimento à qualificação
::: exercicio 1. De quem é a falha?
Diga se foi $P \subseteq K$ ou $K \subseteq C$ que falhou. (a) O contrato permite `turno` de 1 a 3; chegou 3 pela primeira vez, e o relatório parou. (b) O contrato exige `peso_g` acima de zero; chegou zero. (c) O relatório supõe que as linhas vêm em ordem de hora, e um dia vieram embaralhadas. O contrato não fala de ordem.
:::
::: solucao
(a) $K \subseteq C$. A linha era permitida, e quem usa não a tratava. (b) $P \subseteq K$. (c) $K \subseteq C$ de novo: o contrato permite qualquer ordem, por silêncio. Se a ordem importa, o caminho é pedi-la, e a origem pode recusar. É a regra das cláusulas escondidas de Meyer [@meyer1992, p. 41 e 42], aplicada a quem lê.
:::

::: exercicio 2. O que a origem pode tirar?
Três leitores disseram que campos usam. Calcule quem perde se cada campo sair e diga o que a equipe pode fazer com `operador`.
:::
::: solucao
```python rodar
usa = {
    "pagamento": {"peso_g", "material", "pessoa"},
    "transporte": {"peso_g", "doca"},
    "meta do mês": {"peso_g", "material"},
}
contrato = {"peso_g", "material", "pessoa", "doca", "operador"}


def quem_perde(campo):
    return sorted(q for q, c in usa.items() if campo in c)


for campo in sorted(contrato):
    print(f"{campo:9}", ", ".join(quem_perde(campo)) or "ninguém")
```
`operador` pode sair, **se** a lista dos leitores estiver completa. A resposta "ninguém" quer dizer "ninguém que declarou". Antes de tirar, olhe as leituras reais, como em [aula:depreciar]. E repare em outra coisa: um campo com o nome de quem operou a balança, que ninguém usa, é também dado pessoal guardado sem finalidade.
:::

::: exercicio 3. Linha a linha ou tabela inteira?
Classifique com as duas propriedades do teorema: (a) `peso_g` maior que a tara, na mesma linha; (b) toda `pessoa` da pesagem existe no cadastro, com o cadastro fixo; (c) no máximo 40 fardos por pessoa por dia; (d) nenhum fardo repetido **em relação ao de ontem**, com a tabela de ontem fixa.
:::
::: solucao
(a) Linha a linha. (b) Linha a linha: com o cadastro parado, cada linha responde por si. Se o cadastro também muda durante a carga, a resposta depende da hora. (c) Tabela inteira: 30 fardos de manhã e 30 à tarde passam separados e falham juntos. (d) Linha a linha, porque a comparação é com algo fixo. A repetição **dentro** da carga de hoje continua pedindo a tabela inteira. A letra (d) mostra um truque útil: fixar um dos lados transforma uma regra de conjunto em regra de linha.
:::

::: exercicio 4. Quando não há testemunha
O contrato tem só faixas e listas por coluna. Mostre que uma mudança pede versão maior exatamente quando existe uma testemunha. Depois dê um caso em que o comparador diz "compatível" e um leitor quebra mesmo assim.
:::
::: solucao
Sem testemunha, toda linha nova já era permitida, e nenhum leitor servido pelo velho deixa de ser servido: a mudança é menor ou de ajuste. Com testemunha, existe um leitor que cumpre o contrato velho e falha nela, por exemplo o que trata exatamente as linhas do velho. A mudança é maior.

O caso: a coluna nova `peso_kg` em um contrato que aceita campos desconhecidos, com um leitor que faz `SELECT *` e grava por posição. O leitor não era servido pelo contrato velho, porque o contrato permitia campos a mais e ele não os aguentava. A quebra estava escrita desde o começo, do lado de quem lê. [aula:evolucao] mostra essa falha rodando.
:::

::: exercicio 5. A folga que vira briga
A origem quer o contrato folgado. O leitor quer o justo. Escreva, em até seis linhas, um critério para decidir de quem é a folga em **cada campo**, e aplique-o a `material` e a `peso_g` da central.
:::
::: solucao
Um critério possível: a folga fica com quem paga mais caro por uma surpresa naquele campo, e o outro lado ganha aviso. Em `material`, um valor novo é um material novo, a operação decide com semanas de antecedência, e o pagamento precisa de preço para ele. Contrato justo, com mudança em cinco dias úteis. Em `peso_g`, o teto existe para pegar erro de digitação, fardos reais variam, e barrar um fardo atrasa alguém. Contrato folgado, até 800 kg, com aviso acima de 500.

**Correção, de 0 a 5.** Decide por campo, e não para a tabela toda (1). O critério fala de custo, e não de quem tem mais poder (1). Os dois campos recebem respostas diferentes, com motivo (2). O lado que perde a folga ganha algo em troca (1).
:::

::: exercicio 6. Qualificação: doze hortas e uma merenda
Um município fictício compra de 12 hortas comunitárias para a merenda. Fatos: (1) cada horta manda uma planilha por dia; (2) quatro hortas têm uma pessoa só, que preenche no celular; (3) a prefeitura quer um contrato único, fechado, e recusar a planilha que falhar; (4) a nutricionista precisa de `alimento` e `quilos`, e tem uma lista de 60 alimentos; (5) o setor de pagamento precisa também de `preco` e `nota`; (6) no mês passado, 18% das planilhas falhariam no contrato proposto, e 11 das 12 hortas falhariam ao menos uma vez; (7) quem não entrega planilha não recebe na quinzena; (8) o secretário quer publicar uma lista mensal das hortas com mais falhas.

Escreva a proposta em uma página: o contrato, quem fica com a folga, o que se confere onde, a mensagem de falha, a resposta ao secretário e o que você ainda não sabe.
:::
::: solucao
**Existe um contrato?** Com 18% de falhas, o que sai não cabe no que se aguenta. Pelo teorema do meio, texto nenhum resolve. É preciso mudar um dos lados ou pôr alguém para traduzir. As hortas de uma pessoa só são as que menos podem mudar. A proposta põe a tradução na prefeitura.

**Dois contratos no lugar de um.** O da horta é pequeno e aberto: alimento, como ela chama; quilos; data. O da nutricionista é severo: um dos 60 alimentos, quilos entre 0,1 e 300. Entre os dois, uma tabela de nomes mantida pela prefeitura: "couve", "couve manteiga" e "couve-mant." viram um só. `preco` e `nota` vêm do pedido de compra, e não da horta, que hoje os copia à mão.

**Onde conferir.** Quilos e data, no próprio formulário do celular, na hora. Alimento desconhecido não é recusado: entra em uma lista curta para uma pessoa resolver no dia. Repetição e total, na tabela fechada.

**A mensagem.** Vai para a horta, com a linha e o que fazer: "Dona da horta 7: em 'cove', você quis dizer couve? Responda 1 ou 2". Sem resposta até as 16h, alguém telefona. O fato 7 pesa: a falha de digitação não pode suspender o pagamento de quem entregou o alimento. Pague pelo recibo e corrija depois.

**Ao secretário.** Uma lista das hortas com mais falhas mostraria quem tem menos gente, e a resposta mais barata para elas é mandar menos dados. Proponha publicar a nossa parte: quantas planilhas resolvemos no mesmo dia e quais as três causas mais comuns. Se ele insistir, mostre as quatro hortas do fato 2 na lista de teste.

**O que falta saber.** Quais regras respondem pelos 18%; se as falhas se concentram em `preco` e `nota`; quantos nomes diferentes existem para os 60 alimentos; se a compra pública exige algum desses campos da horta, pergunta para o jurídico.

**Correção, de 0 a 10.** Percebe que não há contrato possível sem mudar um lado (2). Separa o contrato da horta do contrato de quem usa (2). Tira da horta campos que outro sistema já tem (1). Distingue regra de linha e de tabela (1). Não deixa a falha de forma suspender pagamento sem revisão (2). Responde ao secretário com outra medida, e diz por quê (1). Lista o que não sabe (1). Quem aplica o contrato único e "dá um treinamento" fica abaixo de 4: treinou as pessoas para uma tarefa que não precisava ser delas.
:::

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** Depois que um contrato passa a apontar falhas, ele fica mais frouxo?

**Método.** Reúna projetos com contratos ou esquemas guardados com histórico. Para cada mudança, use um comparador para dizer se o conjunto permitido cresceu, encolheu ou mudou de lado. Compare as semanas depois de uma falha com as semanas comuns.

**Dado.** Uma linha por mudança: data, sentido da mudança, dias desde a última falha, quem propôs e se a mensagem de falha era pública.

**Ameaças à validade.** Uma falha também revela que o contrato estava errado, e alargá-lo pode ser o conserto certo. Leia à mão uma amostra dos alargamentos e separe os dois casos, com duas pessoas julgando sem ver a decisão uma da outra. Projetos abertos não são equipes de uma empresa.

**Por que vale.** Não encontramos, nesta busca, estudo que meça isso para dados. O resultado diria se a cena das cinco mensagens é exceção.

# lembrar
## O que está firme e o que é aposta
**Provado aqui.** O contrato do meio permite que os dois lados mudem sem se consultar, e só existe quando tudo o que sai é tratado por todos. Alargar um contrato apaga alarmes e garantias juntos. Sem regra entre colunas, comparar contratos é comparar coluna por coluna. Uma regra se decide linha a linha quando vale para as partes e para as pilhas.

**Medido por outros.** Versões que não diziam a verdade em um projeto de eventos, e 43 defeitos achados comparando esquemas. A culpa apontada por contratos costuma levar ao defeito, e nem sempre. Uma plateia calada aumenta a humilhação de quem recebe uma crítica, entre estudantes.

**Relatado.** O que dez pessoas de uma empresa esperavam e temiam.

**Escolha desta aula.** Dar duas horas em particular à mensagem, decidir a folga campo por campo e escrever suposições sobre quem não assina. Têm preço, e você pode discordar com bons motivos.

**O que não achamos.** Um estudo que compare equipes com e sem contrato de dados e meça o efeito. A própria Paananen registra que o tema tem pouca pesquisa acadêmica e muito texto de empresas [@paananen2025, p. 9 e 86]. Desconfie de percentuais de melhora sem fonte, inclusive em apresentações de quem vende a ferramenta.

## Debates que continuam
::: debate Conferir dos dois lados é prudência ou desperdício?
**Desperdício.** Meyer é direto: conferir de novo o que o outro já conferiu acrescenta programa, e programa a mais é mais lugar para errar. Cada condição deveria ter um responsável só [@meyer1992, p. 41 e 44].

**Prudência.** Ele falava de partes do mesmo programa. Entre duas equipes há uma rede, um arquivo que pode chegar cortado e uma versão antiga ainda no ar. O contrato conferido na origem não viu nada disso.

**Onde fica a linha.** A nossa sugestão: quem produz confere as regras de linha **antes** de mandar. Quem recebe confere o que só ele pode ver, que são a chegada completa, a versão e as regras de tabela fechada. A primeira passada diz que a mesma função serve aos dois lados. Serve, e isso não obriga a rodá-la duas vezes sobre as mesmas regras.
:::

::: debate O contrato nasce do leitor ou da origem?
**Do leitor.** Só o que é usado tem valor, e a origem ganha liberdade para mexer no resto. É a posição de Robinson [@robinson2006].

**Da origem.** Quem produz conhece o que o dado quer dizer. O mesmo texto de Robinson avisa que atender a cada leitor pode tirar a unidade do serviço [@robinson2006, seção Liabilities].

**O que decide.** Conte os leitores que você conhece pelo nome. Com cinco, comece por eles. Com quinhentos, a soma dos pedidos é quase tudo, e a origem precisa propor.
:::

## Perguntas em aberto
::: aberto Dá para provar que a origem cumpre, sem olhar os dados?
Vittal Mirji mostrou, em um protótipo, um compilador que recusa o programa quando a estrutura da saída não combina com a do contrato [@mirji2026]. Ele alcança forma, e não faixa nem sentido, e o autor diz que o ganho de confiabilidade na prática fica para outro trabalho. Investigação viável: pegar cem falhas reais de contrato e contar quantas o compilador teria visto.
:::
::: aberto Um contrato escrito por um modelo de linguagem serve?
Harshraj Bhoite relata um modelo ajustado que acertou, em média, 92% dos campos e tipos em 500 tabelas [@bhoite2025, p. 5]. É um relato de quem construiu, sem revisão que tenhamos encontrado. E o número mede a parte do contrato que já está nos dados. O modelo vê o que sai. O que cada leitor aguenta e quem fica com a folga não estão na tabela. Uma investigação útil mediria quantas suposições de leitores o rascunho revela, e não quantos tipos acerta.
:::
::: aberto Que regra pega o que está entre duas partes?
O caso das etiquetas mostra uma promessa sobre a ordem de uso de algo comum. Lazarek e colegas tratam contratos desse tipo, os de protocolo, como uma pergunta de pesquisa em boa parte aberta [@lazarek2019, p. 23].
:::

## O que faria esta aula mudar de conselho
- Se um estudo mostrasse que mensagens públicas não mudam a severidade dos contratos, o caminho de duas horas seria burocracia.
- Se as ferramentas passassem a mostrar a linha testemunha e a responder "não sei", o comparador caseiro deixaria de fazer falta.
- Se os seus leitores e a origem publicam juntos, a folga não precisa de dono.

## Seis perguntas para a segunda-feira
1. Que suposição do meu relatório a origem não conhece?
2. Zero violações no último mês: contrato cumprido ou contrato vazio? Que linha errada ele pegaria?
3. De quem é a folga, em cada campo?
4. Quais das minhas regras uma linha sozinha consegue quebrar?
5. A última mudança de versão foi calculada ou foi opinião?
6. O que a mensagem de falha diz sobre pessoas? Eu a mandaria com o meu nome no lugar?
