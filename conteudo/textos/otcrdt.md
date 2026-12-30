# ideia
## Um texto é uma fila em que todos mudam de lugar

A aula anterior tratou de conjuntos, contadores e mapas. Neles, cada coisa tem um nome, e a ordem não importa. Um texto é diferente: a ordem é o conteúdo. A mesma letra aparece muitas vezes, e o jeito natural de falar de uma delas é dizer onde ela está. O problema desta aula nasce daí. "Onde" é uma informação que envelhece a cada tecla de outra pessoa.

A operação `põe S na posição 5` parece completa. Ela esconde um contexto: o texto que Davi tinha na tela quando contou até 5. Fora desse texto, o 5 pode apontar para outro lugar. As duas famílias de solução são duas maneiras de não perder o contexto. A **transformação operacional** (OT) guarda o que aconteceu desde então e recalcula o número. Os **CRDTs de sequência** nunca escrevem o número na mensagem: usam o nome da letra vizinha.

## O que se exige de um editor em grupo

A literatura fundadora da área fixou três exigências, que Sun e colegas resumem assim [@sun2018, p. 3]:

- **Causa antes de efeito.** Se Davi respondeu a algo que Ana escreveu, ninguém vê a resposta antes.
- **Convergência.** Quem recebeu as mesmas edições vê o mesmo texto.
- **Preservação da intenção.** O efeito de uma edição nas outras telas é o mesmo que teve na tela de quem a fez.

As duas primeiras são precisas. A terceira usa a palavra "intenção", e por mais de vinte anos cada artigo a leu a seu modo. Em 2016, Attiya, Burckhardt, Gotsman, Morrison, Yang e Zawirski propuseram uma especificação que se pode conferir [@attiya2016, p. 3-4].

::: definicao Especificação forte de lista
Existe uma única ordem total entre todas as letras já inseridas, inclusive as apagadas, tal que: (a) cada tela mostra exatamente as letras cuja inserção conhece e cuja retirada não conhece; (b) elas aparecem nessa ordem; (c) uma letra inserida na posição $k$ aparece na posição $k$ da tela de quem a inseriu.
:::

**A especificação fraca pede menos:** a ordem só precisa ser coerente entre letras que alguma tela mostrou juntas. A diferença aparece quando a letra que separava duas outras é apagada. Ana põe `a` antes do `x`; Beto põe `b` depois do `x`; Caio apaga o `x`. Pela versão forte, o resultado é `ab`, porque `a` vinha antes de `x`, que vinha antes de `b`. Pela fraca, `ba` também é aceito, já que o `x` não está mais lá para testemunhar. Os autores mostram que um protocolo CRDT, o RGA, cumpre a versão forte. Conjecturaram que o protocolo Jupiter, base do Google Docs, cumpre a fraca; Wei, Huang e Lu provaram a conjectura [@wei2018, p. 1].

Note o que nenhuma das duas diz. Não dizem se duas palavras digitadas no mesmo ponto ficam inteiras. Não falam de negrito, de comentário nem de desfazer. Cada um desses silêncios virou um campo de pesquisa.

## Três décadas em cinco movimentos

**1989: editar sem pedir licença.** Ellis e Gibbs descrevem um editor em que cada pessoa vê a própria edição na hora, sem trava, e em que as edições alheias são transformadas antes de aplicar [@ellis1989]. Nasce a OT, sem servidor que dê a ordem.

**1995: um servidor no meio.** O sistema Jupiter liga cada cliente a um servidor central [@nichols1995; @wei2018, p. 2]. Cada par cliente e servidor tem só dois lados, e a transformação fica muito mais simples. É essa linhagem que chega ao Google Docs: em 2010, a equipe descreveu publicamente um protocolo com número de revisão, registro no servidor e uma única mudança pendente por cliente [@google2010].

**1996 a 2005: a caça aos contraexemplos.** Para dispensar o servidor, as transformações precisam obedecer a uma segunda propriedade. Uma função após outra foi publicada como correta e depois derrubada [@gomes2017, p. 22].

**2006 em diante: dar nome às letras.** O WOOT inaugura a família dos CRDTs de texto, e a sigla brinca com isso: sem transformação operacional [@sun2018, p. 1]. Seguem-se Treedoc, Logoot, RGA, LSEQ, YATA, e bibliotecas como Automerge e Yjs [@almeida2024, p. 31]. Eles pagam em memória e provam mais.

**2019 em diante: sentido, formato e custo.** Descobre-se que quase todos podem embaralhar palavras [@kleppmann2019inter]; aparecem algoritmos para texto formatado [@litt2022] e híbridos que guardam posições e montam identidades só quando precisam [@gentle2024].

```svg alt="Três formas de dizer aqui: posição 5 com histórico para recalcular; depois da letra O de nome base 5, que não muda; e posição 5 mais a versão do texto em que foi contada" legenda="As três mensagens descrevem a mesma edição de Davi em PRATO. A diferença é qual informação viaja e quem refaz a conta."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="14" y="16" width="372" height="72" rx="10" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="28" y="42" font-size="16" fill="#6aaeff" font-weight="700">OT</text><text x="110" y="42" font-size="16" fill="#e6edf3">põe S na posição 5</text><text x="110" y="70" font-size="15" fill="#a9b7c6">quem recebe recalcula: 5 vira 6</text><rect x="14" y="99" width="372" height="72" rx="10" fill="#2a1f3d" stroke="#c084fc" stroke-width="2"/><text x="28" y="125" font-size="16" fill="#c084fc" font-weight="700">CRDT</text><text x="110" y="125" font-size="16" fill="#e6edf3">põe S depois da letra base.5</text><text x="110" y="153" font-size="15" fill="#a9b7c6">o nome vale em qualquer tela</text><rect x="14" y="182" width="372" height="72" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="28" y="208" font-size="16" fill="#34d399" font-weight="700">Híbrido</text><text x="110" y="208" font-size="16" fill="#e6edf3">posição 5, contada na versão v1</text><text x="110" y="236" font-size="15" fill="#a9b7c6">nomes só na hora de juntar</text></svg>
```

## O mesmo cálculo visto de dois lados

::: debate CRDT de texto também transforma?
Sun, Sun, Agustina e Cai sustentam que sim. A pessoa digita em uma posição e vê letras em posições. Um CRDT converte posição em identidade na origem e identidade em posição no destino. A posição de chegada difere da de partida exatamente pelo efeito das edições concorrentes. É o que a OT calcula de modo direto; o CRDT o faria de modo indireto, e a literatura esconderia o custo das conversões [@sun2018, p. 2-7].

Gentle e Kleppmann, vindos do outro campo, concordam com a parte técnica: descrevem a ida e a volta entre posição e identidade como sendo, na prática, uma transformação operacional, e constroem um algoritmo em cima disso [@gentle2024, p. 4-5].

A discordância que resta é sobre o que concluir. Para Sun e colegas, os ganhos anunciados dos CRDTs não se sustentam em editores reais. Para Gentle e Kleppmann, a equivalência permite escolher, em cada momento, a representação mais barata. Um dado ajuda a ler o debate: entre os autores do primeiro texto há gente ligada a uma empresa de coedição com OT, e entre os do segundo há autores de bibliotecas de CRDT. Isso não invalida os argumentos. Pede que se confira cada medição.
:::

# imagine
## Bilhete com número, bilhete com nome, e o que o teatro não conta

O teatro da primeira passada acerta na troca central: número é curto e envelhece; nome é longo e dura.

A analogia engana quando sugere que alguém sabe todos os números. No teatro há um funcionário que vê a sala inteira. Em um editor sem servidor, cada pessoa vê uma sala com cadeiras diferentes, e os bilhetes são trocados entre salas.

Ela também esconde a cadeira retirada. Se alguém pede "um lugar depois da cadeira Eva" e a cadeira Eva foi levada embora, o pedido só faz sentido se a sala ainda guardar a marca de onde Eva ficava. Um editor guarda essas marcas às centenas de milhares, porque escrever é, em grande parte, apagar.

E o teatro não tem frases. Duas famílias que pedem cadeiras juntas no mesmo ponto aceitam sentar uma depois da outra, em qualquer ordem. Ninguém aceitaria sentar alternado, um de cada família. Um algoritmo que só pensa em cadeiras isoladas pode fazer isso e estar formalmente correto.

# preveja
## Três previsões que costumam falhar

**"É raro duas pessoas mexerem no mesmo lugar."** Em parte, é verdade. Nguyen e Ignat analisaram registros de 108 documentos escritos em grupo por estudantes de engenharia em um editor compartilhado. Procuraram edições de pessoas diferentes a menos de 30 segundos e 10 caracteres de distância. Foram poucas: em torno de 2% dos casos examinados para inserções dentro do trecho do outro. Mas, quando ocorriam, quase sempre viravam conflito de fato, em cerca de 97% das vezes [@nguyen2020, p. 13]. O raro se concentra no pior momento. A tese de Hoai Le Nguyen, que inclui esse estudo, conclui na mesma direção e lembra que a divergência longa aumenta a chance de conflito [@nguyen2021].

**"Sempre cabe um número entre dois números."** O desafio da primeira passada usou lugares como 0,5. Na matemática, entre dois números sempre há outro. No computador, um número comum tem 64 bits.

```python rodar
def cabem(escolher):
    esquerda, direita, letras = 5.0, 6.0, 0
    while True:
        novo = escolher(esquerda, direita)
        if not esquerda < novo < direita:
            return letras
        esquerda, letras = novo, letras + 1


print("sempre no meio:     ", cabem(lambda a, b: (a + b) / 2), "letras")
print("um décimo do espaço:", cabem(lambda a, b: a + (b - a) / 10), "letras")
```

Digitar uma frase no mesmo ponto esgota o espaço em 50 letras. Dividir com mais cuidado adia o fim e não o evita. Os algoritmos dessa família usam identificadores de tamanho variável, caminhos em uma árvore, e então o problema muda de forma: os nomes vão ficando compridos [@almeida2024, p. 31].

**"Se todos recebem as mesmas edições, o servidor não faz diferença."** Faz, e a razão ocupa a parte das linhas. Com duas pessoas, uma função de ajuste cuidadosa resolve. Com três, a mesma função pode dar resultados diferentes conforme a ordem em que é aplicada, mesmo que esteja certa para cada par.

# rodar
## O que o servidor faz por todos

O programa da primeira passada tinha duas telas e uma edição de cada. Um editor de verdade tem pessoas que digitam sem parar enquanto mensagens estão no caminho. A solução mais usada põe um servidor no meio e dá a ele uma tarefa: numerar.

O protocolo descrito pela equipe do Google Docs cabe em poucas regras [@google2010]. O servidor mantém um registro numerado de mudanças. Cada cliente sabe qual foi a última revisão que viu, qual mudança sua está a caminho e quais estão na fila. Só uma viaja por vez. Quando chega uma mudança alheia, o cliente a ajusta contra as suas pendentes, e ajusta as suas pendentes contra ela. Quando chega uma mudança ao servidor, ele a ajusta contra tudo o que foi registrado depois da revisão em que ela se baseou, e a grava no fim.

O programa simula três pessoas digitando e apagando em momentos sorteados. Cada sessão tem 60 passos. Repetimos 500 sessões.

```python rodar
import random


def aplicar(texto, op):
    tipo, p, letra = op
    if tipo == "nada":
        return texto
    return texto[:p] + letra + texto[p:] if tipo == "põe" else texto[:p] + texto[p + 1 :]


def par(minha, oficial):
    """Ajusta uma à outra. No empate, a que já está no servidor fica antes."""
    (a, p, x), (b, q, y) = minha, oficial
    if "nada" in (a, b):
        return minha, oficial
    if a == b == "tira":
        if p == q:
            return ("nada", 0, ""), ("nada", 0, "")
        return (a, p - (q < p), x), (b, q - (p < q), y)
    if a == b == "põe":
        return ((a, p + 1, x), oficial) if q <= p else (minha, (b, q + 1, y))
    if a == "põe":
        return ((a, p - 1, x), oficial) if q < p else (minha, (b, q + 1, y))
    return ((a, p + 1, x), oficial) if q <= p else (minha, (b, q - 1, y))


def sessao(semente, pessoas=3, passos=60):
    r = random.Random(semente)
    registro, correio, oficial = [], [], ""
    telas = [{"n": n, "texto": "", "visto": 0, "enviada": None, "fila": []} for n in range(pessoas)]

    def enviar(t):
        if t["fila"] and not t["enviada"]:
            t["enviada"] = t["fila"].pop(0)
            correio.append((t["n"], t["visto"], t["enviada"]))

    def receber(t):
        autora, op = registro[t["visto"]]
        t["visto"] += 1
        if autora == t["n"]:
            t["enviada"] = None
            return
        if t["enviada"]:
            t["enviada"], op = par(t["enviada"], op)
        for i, minha in enumerate(t["fila"]):
            t["fila"][i], op = par(minha, op)
        t["texto"] = aplicar(t["texto"], op)

    def servidor():
        autora, base, op = correio.pop(0)
        for _, outra in registro[base:]:
            op, _ = par(op, outra)
        registro.append((autora, op))
        return aplicar(oficial, op)

    for _ in range(passos):
        t, acao = r.choice(telas), r.choice(("digita", "digita", "envia", "servidor", "recebe"))
        if acao == "digita":
            texto = t["texto"]
            apaga = texto and r.random() < 0.3
            op = (
                ("tira", r.randrange(len(texto)), "")
                if apaga
                else ("põe", r.randint(0, len(texto)), "abc"[t["n"]])
            )
            t["texto"] = aplicar(texto, op)
            t["fila"].append(op)
        elif acao == "envia":
            enviar(t)
        elif acao == "servidor" and correio:
            oficial = servidor()
        elif acao == "recebe" and t["visto"] < len(registro):
            receber(t)
    while correio or any(t["fila"] or t["enviada"] or t["visto"] < len(registro) for t in telas):
        for t in telas:
            enviar(t)
            while t["visto"] < len(registro):
                receber(t)
        if correio:
            oficial = servidor()
    return {t["texto"] for t in telas} == {oficial}


print("sessões em que todas as telas terminaram iguais:", sum(map(sessao, range(500))), "de 500")
```

As 500 terminaram iguais. É um teste, e não uma prova; a prova vem na próxima parte, e explica por que duas regras bem escolhidas, `par` e a fila do servidor, dão conta de qualquer número de pessoas. Repare em `enviar`: segurar as próximas mudanças até a confirmação da anterior garante que cada mudança que chega ao servidor se baseia em uma revisão que o servidor conhece.

O custo aparece no mesmo desenho. O servidor precisa ler o conteúdo para ajustar. Se ele cai, ninguém recebe as mudanças dos outros. E a ordem de chegada decide os empates: quem tem conexão pior perde o lugar com mais frequência. Isso raramente importa em uma palavra; em uma lista de inscrição, importaria.

## Quanto custa ficar longe

Com todos ligados, cada mudança encontra poucas concorrentes. Sun e colegas estimam menos de dez em sessões normais [@sun2018, p. 13]. A conta muda quando alguém passa o dia sem ligação. Se cada lado fez $n$ edições, cada uma das $n$ de um lado precisa ser ajustada contra as $n$ do outro: $n^2$ ajustes.

```python rodar
from math import log2

print("edições por lado   ajustes n x n   proporcional a n log n")
for n in (10, 100, 1000, 10000):
    print(f"{n:>16} {n * n:>15} {round(2 * n * log2(2 * n)):>24}")
```

A terceira coluna é a forma de crescimento que Gentle e Kleppmann obtêm ao trocar os ajustes aos pares por uma estrutura de identidades montada na hora [@gentle2024, p. 2]. Não compare as colunas como tempos: cada passo custa diferente. Compare como crescem.

Os mesmos autores mediram o efeito em sete históricos de edição derivados de documentos reais. O caso extremo tem 299 autores e muitos ramos paralelos. Alguns números, todos com o histórico inteiro sendo juntado de uma vez [@gentle2024, p. 11-13]:

| Medida | Híbrido (Eg-walker) | OT da comparação | CRDT de referência | Automerge |
|---|---|---|---|---|
| Juntar o histórico com muitos ramos | 23,5 ms | 61 minutos | 26,2 ms | 520 ms |
| Juntar um histórico sequencial (S1) | 1,8 ms | 2,4 ms | 17,9 ms | 620 ms |
| Memória com esse documento sequencial aberto | 597 KiB | 597 KiB | 11,7 MiB | 294 MiB |

Três leituras. Sem concorrência, OT e híbrido não pagam quase nada, e o CRDT paga sempre. Com muita divergência, a OT da comparação fica inviável. E a diferença entre dois CRDTs, na primeira linha, é de vinte vezes: a qualidade da implementação pesa tanto quanto a família.

Agora as ressalvas. A OT medida foi escrita pelos próprios autores, com um algoritmo que funciona sem servidor; a versão com servidor, a mais usada na indústria, ficou de fora por não suportar os ramos do teste. Juntar um histórico inteiro é o pior caso, e não o uso diário. Versões de biblioteca mudam rápido. O que sobrevive a essas ressalvas é a forma: quadrático para um lado, custo permanente de memória para o outro.

## O atraso muda as pessoas, e não só o texto

A convergência promete que o texto será igual. Enquanto não é, as pessoas trabalham com versões diferentes. Ignat, Oster, Fox, Shalin e Charoy simularam atraso em uma tarefa de tomar notas em grupo. O atraso prejudicou o desempenho, por meio da dificuldade de lidar com redundância e erros no documento. Os autores interpretam que as pessoas perdem a noção do que as outras fazem e voltam a trabalhar sozinhas. Grupos menos experientes tentaram compensar conversando mais; os experientes não mudaram a comunicação e continuaram sensíveis ao atraso [@ignat2015].

O estudo é de laboratório, com tarefa artificial, em francês. Ainda assim, sugere um critério de projeto que as tabelas de desempenho não mostram: o algoritmo que esconde o atraso com perfeição pode piorar o trabalho, se a tela não avisar que há edições a caminho.

# linhas
## O que a função de ajuste precisa prometer

Chame de $T(x, y)$ a operação $x$ reescrita para depois de $y$. A quinta linha do programa é um pedaço dela. A primeira promessa trata de duas operações.

::: definicao Primeira propriedade da transformação (TP1)
Para quaisquer operações concorrentes $x$ e $y$ feitas sobre o mesmo texto, aplicar $x$ e depois $T(y, x)$ dá o mesmo texto que aplicar $y$ e depois $T(x, y)$.
:::

**Desenhe como um losango.** No alto, o texto comum. Desce-se à esquerda por $x$ e depois por $y$ ajustada; à direita, por $y$ e depois por $x$ ajustada. TP1 diz que os dois caminhos chegam ao mesmo ponto. O defeito da parte que quebra o código, `PRATOS!` contra `PRATO!S`, é um losango que não fecha.

```svg alt="Losango: no alto PRATO; à esquerda 3PRATO; à direita PRATOS; embaixo 3PRATOS; as arestas levam as operações e suas versões ajustadas" legenda="Dois caminhos do mesmo texto ao mesmo texto. As arestas de baixo levam as operações ajustadas: só o S mudou de número."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M168 50 L96 112M232 50 L304 112M96 152 L168 216M304 152 L232 216" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M168 50 L96 112"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M96 152 L168 216"/></circle><g font-size="18" font-weight="700" text-anchor="middle"><rect x="145" y="14" width="110" height="36" rx="8" fill="#222c38"/><text x="200" y="38" fill="#e6edf3">PRATO</text><rect x="32" y="114" width="120" height="36" rx="8" fill="#16273d" stroke="#6aaeff" stroke-width="2"/><text x="92" y="138" fill="#e6edf3">3PRATO</text><rect x="248" y="114" width="120" height="36" rx="8" fill="#3a3213" stroke="#facc15" stroke-width="2"/><text x="308" y="138" fill="#e6edf3">PRATOS</text><rect x="134" y="218" width="132" height="38" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="243" fill="#e6edf3">3PRATOS</text></g><text x="112" y="76" font-size="15" fill="#6aaeff" text-anchor="end">Ana: 3 na 0</text><text x="288" y="76" font-size="15" fill="#facc15">Davi: S na 5</text><text x="112" y="198" font-size="15" fill="#facc15" text-anchor="end">S na 6</text><text x="288" y="198" font-size="15" fill="#6aaeff">3 na 0</text></svg>
```

A segunda promessa só é necessária quando três operações podem ser combinadas em qualquer ordem.

::: definicao Segunda propriedade da transformação (TP2)
Para três operações concorrentes, ajustar $z$ contra $x$ e depois contra $T(y, x)$ dá a mesma operação que ajustar $z$ contra $y$ e depois contra $T(x, y)$.
:::

**TP1 compara textos; TP2 compara operações.** Randolph, Boucheneb, Imine e Quintero reúnem as definições e as funções mais conhecidas em uma notação comum, o que permite testá-las lado a lado [@randolph2013, p. 5-8]. Fazemos isso com a função que ajusta posições e desempata pela autora, na linha da proposta por Ressel e colegas. O programa examina todos os trios possíveis em um texto de três letras.

```python rodar
from itertools import product


def ajustar(x, y, marcas):
    if x is None or y is None:
        return x
    p, q = x[1], y[1]
    if y[0] == "põe":
        fica = p < q or (p == q and x[0] == "põe" and x[2] < y[2])
        return x if fica else (x[0], p + 1, x[2])
    if x[0] == "tira" and p == q:
        return None
    if marcas or p <= q:
        return x
    return (x[0], p - 1, x[2])


def operacoes(tamanho, letra):
    return [("põe", p, letra) for p in range(tamanho + 1)] + [
        ("tira", p, letra) for p in range(tamanho)
    ]


def conferir(marcas):
    ruins = total = 0
    exemplo = None
    for trio in product(*(operacoes(3, letra) for letra in "xyz")):
        for i in range(3):
            x, y, z = trio[i - 2], trio[i - 1], trio[i]
            total += 1
            por_x = ajustar(ajustar(z, x, marcas), ajustar(y, x, marcas), marcas)
            por_y = ajustar(ajustar(z, y, marcas), ajustar(x, y, marcas), marcas)
            if por_x != por_y:
                ruins += 1
                exemplo = exemplo or (x, y, z, por_x, por_y)
    return ruins, total, exemplo


for nome, marcas in (("letra apagada some", False), ("letra apagada deixa marca", True)):
    ruins, total, exemplo = conferir(marcas)
    print(f"{nome}: {ruins} de {total} trios discordam")
    if exemplo:
        x, y, z, por_x, por_y = exemplo
        print(
            f"  {x[0]} {x[2]} em {x[1]}, tira {y[1]}, {z[0]} {z[2]} em {z[1]}: vira {por_x[1]} ou {por_y[1]}"
        )
```

São 18 trios em 1029, menos de 2%. Quem testasse alguns casos à mão acharia que a função funciona, e foi o que aconteceu na literatura.

## O empate que nunca existiu

O exemplo impresso conta a história toda. No texto `abc`, alguém põe `y` antes do `a`. Alguém tira o `a`. Alguém põe `x` depois do `a`. A ordem desejada é clara: `y`, depois `x`.

Um caminho ajusta `x` contra a inserção de `y` primeiro. As posições são 1 e 0, sem empate, e tudo dá certo. O outro caminho ajusta contra a retirada primeiro. Sem o `a`, a posição de `x` cai de 1 para 0. Agora as duas inserções estão na posição 0. A função vê um empate e o resolve pelo nome da autora. Só que ninguém empatou: o empate foi fabricado pela retirada. A literatura o chama de **falso empate** [@sun2018, p. 14].

```svg alt="Texto a b c com y antes do a e x depois do a; quando o a é tirado, as setas de y e de x apontam para o mesmo ponto" legenda="Em cima, y e x estão em lados diferentes do a. Embaixo, sem o a, os dois números viram 0, e a informação de quem vinha antes se perdeu."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><g font-size="22" font-weight="700" text-anchor="middle"><rect x="130" y="60" width="44" height="44" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2"/><text x="152" y="90" fill="#e6edf3">a</text><rect x="194" y="60" width="44" height="44" rx="6" fill="#222c38"/><text x="216" y="90" fill="#e6edf3">b</text><rect x="258" y="60" width="44" height="44" rx="6" fill="#222c38"/><text x="280" y="90" fill="#e6edf3">c</text><rect x="194" y="200" width="44" height="44" rx="6" fill="#222c38"/><text x="216" y="230" fill="#e6edf3">b</text><rect x="258" y="200" width="44" height="44" rx="6" fill="#222c38"/><text x="280" y="230" fill="#e6edf3">c</text></g><path d="M120 34V104" stroke="#6aaeff" stroke-width="3"/><text x="112" y="30" font-size="16" fill="#6aaeff" text-anchor="end" font-weight="700">y na 0</text><path d="M184 34V104" stroke="#facc15" stroke-width="3"/><text x="192" y="30" font-size="16" fill="#facc15" font-weight="700">x na 1</text><path d="M120 108 L178 190" fill="none" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 4"/><path d="M184 108 L184 190" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M184 108 L184 190"/></circle><path d="M182 194V248" stroke="#fb8b8b" stroke-width="4"/><text x="172" y="220" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">os dois na 0</text><text x="172" y="240" font-size="15" fill="#a9b7c6" text-anchor="end">quem vinha antes?</text><text x="330" y="150" font-size="15" fill="#fb8b8b" text-anchor="middle">tira o a</text></svg>
```

Não é falta de engenho. A informação não está mais na operação.

::: teorema Posição, letra e autora não resolvem o falso empate
Nenhuma função de ajuste que receba só o tipo, a posição, a letra e a autora de cada operação consegue, ao mesmo tempo, convergir em qualquer ordem e manter cada letra do lado em que foi escrita.
:::

::: demonstracao
A prova é desta aula e usa a exigência de manter o lado, mais forte do que só convergir. Tome o texto `a` e duas situações.

*Situação 1.* Uma pessoa põe `x` na posição 1, depois do `a`. Outra põe `y` na posição 0, antes do `a`. Uma terceira tira o `a`. O resultado precisa ser `yx`.

*Situação 2.* As mesmas pessoas e letras com os lugares trocados: `x` na posição 0 e `y` na posição 1. O resultado precisa ser `xy`.

Olhe para uma cópia que recebe a retirada primeiro. O texto fica vazio, e a única posição possível para uma inserção é 0. Nas duas situações, `x` ajustado é "põe x na 0", e `y` ajustado é "põe y na 0". A cópia aplica `x` e precisa ajustar `y` contra `x`. A função recebe exatamente os mesmos argumentos nas duas situações e devolve a mesma posição. Se devolver 0, a situação 2 termina em `yx`, errada. Se devolver 1, a situação 1 termina em `xy`, errada.
:::

**O resultado publicado é mais forte.** Randolph e colegas não supõem a preservação do lado. Usando síntese de controladores, uma técnica que procura exaustivamente uma estratégia vencedora, concluem que existem funções que satisfazem TP1 com essas assinaturas simples e que nenhuma satisfaz TP1 e TP2 juntas [@randolph2013, p. 1]. Há duas saídas: pôr mais informação na operação ou no texto, ou nunca precisar de TP2.

## Saída um: deixar a letra apagada no lugar

A segunda linha impressa pelo programa mostra a primeira saída. Se a letra apagada continua ocupando seu lugar, invisível, tirar não desloca ninguém. A posição de `x` continua 1, a de `y` continua 0, e nenhum empate falso nasce. Em 1029 trios, nenhum discorda. A ideia foi publicada como funções de transformação com marcas, e Gomes e colegas registram que era, até 2017, a única OT com TP2 para a qual não se conhecia contraexemplo [@gomes2017, p. 22].

Repare no que aconteceu. Para salvar as posições, guardamos as letras apagadas, exatamente o custo que se atribui aos CRDTs. As famílias se encontram no mesmo lugar.

## Saída dois: um lugar só para decidir a ordem

::: teorema Com uma ordem central, TP1 chega
Suponha que um servidor ponha todas as operações em uma sequência única; que cada cliente só troque mensagens com ele, em ordem; e que TP1 valha. Então, quando não há mais mensagens a caminho, todas as telas mostram o texto do servidor.
:::

::: demonstracao
Fixe um cliente. A qualquer momento, sua tela mostra o texto do servidor em alguma revisão $r$, seguido das mudanças locais ainda não confirmadas, $m_1, \dots, m_k$, cada uma escrita para depois da anterior. Chamamos isso de **invariante** e mostramos que cada passo o mantém.

*A pessoa digita.* A nova mudança é escrita sobre o que está na tela e entra no fim da lista. O invariante vale.

*Chega a mudança alheia $s$, a de número $r+1$.* Ela foi escrita para depois da revisão $r$, como $m_1$. São concorrentes sobre o mesmo texto. TP1 garante que aplicar $m_1$ e depois $T(s, m_1)$ dá o mesmo que aplicar $s$ e depois $T(m_1, s)$. Repita com $m_2$ e a versão ajustada de $s$, e assim até $m_k$: é uma fileira de losangos encostados. Ao final, a tela mostra a revisão $r+1$ seguida das $m_i$ ajustadas.

*Chega a confirmação de $m_1$.* O servidor a gravou como revisão $r+1$, ajustada contra o que veio antes. O cliente já processou essas mesmas mudanças, na mesma ordem e com a mesma função, então a sua $m_1$ ajustada é igual à gravada. A tela não muda; $m_1$ passa da lista para o prefixo confirmado.

Quando não há mensagens nem mudanças pendentes, $k = 0$ e a tela mostra a última revisão, que é a mesma para todos.
:::

**Cada losango tem o servidor de um lado.** Três operações de três clientes nunca são combinadas em ordens diferentes, e a pergunta que TP2 responde não chega a ser feita. O programa da parte anterior é esse argumento em código. Sun e colegas insistem em um ponto relacionado e correto: evitar TP2 é um papel do algoritmo de controle, e há controles que o evitam sem servidor de transformação [@sun2018, p. 14].

## Saída três: a letra diz ao lado de quem nasceu

Os CRDTs de sequência levam a marca às últimas consequências. O Fugue, de Weidner e Kleppmann, é um dos mais simples de explicar. O texto é uma árvore. Cada letra é filha de outra, à esquerda ou à direita. Ler o texto é percorrer a árvore: primeiro as filhas da esquerda, depois a própria letra, depois as da direita [@weidner2023, p. 4-5].

Para inserir entre duas letras vizinhas: se a da esquerda ainda não tem filhas à direita, a nova nasce ali; se já tem, a nova nasce como filha à esquerda da próxima. Quem recebe não precisa calcular posição nenhuma. Pendura a letra onde a mensagem manda, e irmãs do mesmo lado se ordenam pelo identificador.

```python rodar
import copy


class Texto:
    def __init__(self, autora):
        self.autora, self.n = autora, 0
        self.nos = {None: ("", None, "D", True)}

    def ordem(self, no=None):
        filhas = {
            lado: sorted(i for i, x in self.nos.items() if i and x[1] == no and x[2] == lado)
            for lado in "ED"
        }
        for f in filhas["E"]:
            yield from self.ordem(f)
        yield no
        for f in filhas["D"]:
            yield from self.ordem(f)

    def visiveis(self):
        return [i for i in self.ordem() if not self.nos[i][3]]

    def __str__(self):
        return "".join(self.nos[i][0] for i in self.visiveis())

    def por(self, posicao, letra):
        esquerda = self.visiveis()[posicao - 1] if posicao else None
        mae, lado = esquerda, "D"
        if any(i and x[1] == esquerda and x[2] == "D" for i, x in self.nos.items()):
            todas = list(self.ordem())
            mae, lado = todas[todas.index(esquerda) + 1], "E"
        self.n += 1
        self.nos[(self.autora, self.n)] = (letra, mae, lado, False)

    def tirar(self, posicao):
        i = self.visiveis()[posicao]
        self.nos[i] = (*self.nos[i][:3], True)

    def juntar(self, outro):
        for i, x in outro.nos.items():
            self.nos[i] = (*x[:3], x[3] or self.nos.get(i, x)[3])


def copiar(texto, autora):
    novo = copy.deepcopy(texto)
    novo.autora, novo.n = autora, 0
    return novo


base = Texto("base")
for k, letra in enumerate("leite."):
    base.por(k, letra)
ana, davi = copiar(base, "ana"), copiar(base, "davi")
for k, letra in enumerate(" ovos"):
    ana.por(5 + k, letra)
for letra in reversed(" pão"):
    davi.por(5, letra)
davi.tirar(0)
so_ana = copy.deepcopy(ana)
ana.juntar(davi)
davi.juntar(so_ana)
print("Ana: ", ana)
print("Davi:", davi)
print("letras guardadas:", len(ana.nos) - 1, "| visíveis:", len(ana.visiveis()))
```

Davi escreveu ` pão` de trás para a frente, sempre na mesma posição, e apagou o `l`. As palavras ficaram inteiras, e as duas telas são iguais.

```svg alt="Árvore em que o ponto final tem dois ramos do mesmo lado: um com ovos em cadeia para a direita, outro com pão em cadeia para a esquerda" legenda="As duas palavras nascem à esquerda do ponto final (o traço é o espaço). Cada uma ocupa um ramo inteiro, e o percurso termina um ramo antes de entrar no outro."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M200 46 L84 96 L112 124 L140 152 L168 180 L196 208" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M200 46 L352 96 L322 128 L292 160 L262 192" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><g font-size="18" font-weight="700" text-anchor="middle"><circle cx="200" cy="38" r="17" fill="#222c38" stroke="#e6edf3" stroke-width="2"/><text x="200" y="42" fill="#e6edf3">.</text><g fill="#6aaeff"><circle cx="84" cy="96" r="15"/><circle cx="112" cy="124" r="15"/><circle cx="140" cy="152" r="15"/><circle cx="168" cy="180" r="15"/><circle cx="196" cy="208" r="15"/></g><g fill="#facc15"><circle cx="352" cy="96" r="15"/><circle cx="322" cy="128" r="15"/><circle cx="292" cy="160" r="15"/><circle cx="262" cy="192" r="15"/></g><g fill="#14181d"><text x="84" y="102">_</text><text x="112" y="130">o</text><text x="140" y="158">v</text><text x="168" y="186">o</text><text x="196" y="214">s</text><text x="352" y="102">o</text><text x="322" y="134">ã</text><text x="292" y="166">p</text><text x="262" y="198">_</text></g></g><text x="16" y="170" font-size="15" fill="#6aaeff">Ana, para</text><text x="16" y="190" font-size="15" fill="#6aaeff">a frente</text><text x="384" y="170" font-size="15" fill="#facc15" text-anchor="end">Davi,</text><text x="384" y="190" font-size="15" fill="#facc15" text-anchor="end">para trás</text><text x="200" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">leitura: o ramo de Ana inteiro, depois o de Davi</text></svg>
```

O artigo prova que o algoritmo cumpre a especificação forte de lista [@weidner2023, p. 6]. O argumento é curto. A ordem total exigida é a do percurso sobre a árvore de todas as letras. Acrescentar um nó não muda a ordem relativa dos que já estavam lá. E a letra nova nasce, na tela de quem digita, exatamente entre as duas vizinhas: como primeira parada depois da esquerda, no primeiro caso, ou como última parada antes da direita, no segundo.

## O texto como função do histórico

Falta abrir a terceira família. O Eg-walker parte de uma ideia que serve às três: separar o **histórico** do **algoritmo**. O histórico é um grafo em que cada mudança guarda a posição como foi digitada e os nomes das mudanças que a autora já conhecia. Juntar históricos é unir conjuntos, um CRDT trivial da aula anterior. O texto é o resultado de reproduzir o grafo com uma função que não depende da ordem de chegada [@gentle2024, p. 3-4].

O programa faz a versão mais ingênua dessa função. Para interpretar uma posição, ele reconstrói o texto que a autora via, descobre ao lado de qual letra ela escreveu e pendura a letra nova ali.

```python rodar
def conhecidas(historico, nomes):
    todas = set()
    pilha = list(nomes)
    while pilha:
        nome = pilha.pop()
        if nome not in todas:
            todas.add(nome)
            pilha += historico[nome][0]
    return todas


def ler(historico, nomes):
    """Devolve as letras, na ordem, de um conjunto de mudanças."""
    filhas = {}
    for nome in sorted(nomes):
        filhas.setdefault(vizinha(historico, nome), []).insert(0, nome)

    def percorrer(nome):
        for filha in filhas.get(nome, []):
            yield filha
            yield from percorrer(filha)

    return list(percorrer(None))


def vizinha(historico, nome):
    maes, posicao, _ = historico[nome]
    antes = ler(historico, conhecidas(historico, maes))
    return antes[posicao - 1] if posicao else None


def texto(historico):
    return "".join(historico[nome][2] for nome in ler(historico, set(historico)))


base = {"1": ([], 0, "O"), "2": (["1"], 1, "L"), "3": (["2"], 2, "A")}
ana = base | {"4a": (["3"], 0, "¡")}
davi = base | {"4d": (["3"], 3, "!"), "5d": (["4d"], 4, "!")}
print("Ana: ", texto(ana))
print("Davi:", texto(davi))
print("juntos:", texto(ana | davi), "|", texto(davi | ana))
```

As mensagens levam posições, como na OT. Ninguém ajusta posição contra posição. As identidades existem só durante a leitura e são jogadas fora depois. Os nomes precisam crescer com a causa (`5d` depois de `4d`), porque o programa lê primeiro a irmã de nome maior. Esta versão trata só de inserções e refaz tudo a cada letra, o que a torna inútil em um documento grande. O trabalho do artigo está em evitar isso: percorrer o grafo uma vez, recuar e avançar mudanças em uma única estrutura, e pular os trechos em que ninguém escreveu em paralelo, nos quais a posição original já está certa [@gentle2024, p. 5-8].

## Existe um piso para as marcas

Guardar as apagadas parece desperdício, e a pergunta natural é se um algoritmo melhor o evitaria. Attiya e colegas respondem para uma classe ampla. Se cada cópia propaga suas mudanças assim que pode e aplica as recebidas assim que chegam, então, com três cópias ou mais, há históricos com $D$ retiradas em que os metadados crescem ao menos em proporção a $D$, mesmo quando o texto visível é minúsculo. Vale até para a especificação fraca, e vale para os clientes de um sistema com servidor [@attiya2016, teoremas 4 e 5, corolário 11].

A ideia da prova é a mesma do piso da aula anterior: esconder uma sequência de bits nas decisões de inserção e apagar tudo; se o estado fosse pequeno demais, dois segredos diferentes dariam o mesmo estado, e mensagens que ainda estavam a caminho não conseguiriam ser postas no lugar certo.

Como, então, existem editores em que ninguém carrega todas as apagadas na memória? Eles saem das hipóteses. Um protocolo com confirmações descobre que nenhuma mensagem antiga pode mais chegar, e descarta. O Eg-walker guarda o histórico em disco, compacto, e só o traz para a memória quando chega algo concorrente [@gentle2024, p. 5-8]. O piso continua de pé; o custo foi para um lugar mais barato.

# quebre
## Convergir para uma frase ilegível

O empate da primeira passada divergia. O próximo caso converge, cumpre a especificação forte e entrega lixo. Ana e Davi estão sem ligação e completam a mesma lista, no mesmo ponto. Cada letra recebe um número entre as vizinhas, com um pouco de sorteio, para reduzir choques.

```python rodar
import random


def digitar(palavra, esquerda, direita, sorteio):
    letras = {}
    for letra in palavra:
        esquerda += (direita - esquerda) * sorteio.uniform(0.05, 0.3)
        letras[esquerda] = letra
    return letras


base = {lugar: letra for lugar, letra in zip((1, 2, 3, 4, 5, 9), "leite.")}
sorteio = random.Random(4)
ana = base | digitar(" ovos", 5, 9, sorteio)
davi = base | digitar(" pães", 5, 9, sorteio)
texto = lambda letras: "".join(letras[lugar] for lugar in sorted(letras))
print("Ana escreveu: ", texto(ana))
print("Davi escreveu:", texto(davi))
print("as duas telas:", texto(ana | davi))
```

As duas telas concordam, letra por letra, em um texto que ninguém escreveu. Kleppmann, Gomes, Mulligan e Beresford documentaram a anomalia em 2019, com testes em implementações abertas de dois algoritmos publicados, Logoot e LSEQ. A causa está à vista: cada pessoa espalha suas letras pelo mesmo intervalo, sem saber da outra [@kleppmann2019inter, p. 3].

O caso é um aviso sobre especificações. Os algoritmos tinham sido estudados por anos com a pergunta "converge?". A pergunta "o resultado presta?" não estava escrita em lugar nenhum. Weidner e Kleppmann examinaram depois treze algoritmos anteriores aos seus, das duas famílias. Para só dois não encontraram exemplo de mistura, e nenhum deles tinha artigo ou prova; todas as cinco OTs da tabela misturam em algum caso [@weidner2023, p. 3].

## Nem a correção estava correta

A história seguinte é um presente para quem revisa trabalhos. O artigo de 2019 propôs uma definição de "não misturar" e um algoritmo corrigido. Quatro anos depois, um dos próprios autores publicou que os dois estavam errados: a definição não pode ser satisfeita por nenhum algoritmo, e o algoritmo corrigido não converge [@weidner2023, p. 3-4].

::: teorema Não misturar nada é impossível
Nenhum algoritmo garante que, para quaisquer dois grupos de letras $X$ e $Y$ inseridos em paralelo no mesmo ponto, todo o grupo $X$ fique de um lado de todo o grupo $Y$ [@weidner2023, p. 3-4].
:::

::: demonstracao
Comece com o texto vazio. Quatro pessoas, sem se ver, inserem uma letra cada. Juntas, as quatro letras ficam em alguma ordem. Chame-as, nessa ordem, de $a$, $b$, $c$ e $d$. Tome $X = \{a, c\}$ e $Y = \{b, d\}$. Os dois grupos foram inseridos em paralelo, no mesmo ponto. Mas $a$ está antes de $b$, e $c$ está depois. Nenhum lado serve. Como alguma ordem sempre existe, o algoritmo usado não importa.
:::

**A saída foi pedir o máximo possível.** A nova definição protege primeiro as sequências digitadas para a frente, depois as digitadas para trás, e admite exceções só quando as duas proteções se contradizem. O algoritmo FugueMax a cumpre; o Fugue, mais simples, difere em casos raros [@weidner2023, p. 6-7]. A versão atual desse artigo é de 2025, e a mistura para trás em bibliotecas usadas em produção é um dos pontos da tabela.

## A letra que separava as outras foi embora

Volte à especificação fraca. Davi põe `b` depois do `x`, Ana põe `a` antes do `x`, e alguém apaga o `x`. Usamos a função de ajuste com um servidor que recebe a retirada primeiro. Trocamos quem escreveu antes e quem escreveu depois.

```python rodar
def ajustar(x, y, marcas):
    p, q = x[1], y[1]
    if y[0] == "tira":
        return x if marcas or p <= q else (x[0], p - 1, x[2])
    return x if p < q or (p == q and x[2] < y[2]) else (x[0], p + 1, x[2])


def servidor(antes, depois, marcas):
    texto = ["(x)"] if marcas else []
    tira = ("tira", 0, "")
    segunda = ajustar(("põe", 1, depois), tira, marcas)
    texto.insert(segunda[1], depois)
    primeira = ajustar(ajustar(("põe", 0, antes), tira, marcas), segunda, marcas)
    texto.insert(primeira[1], antes)
    return "".join(letra for letra in texto if letra != "(x)")


for marcas in (False, True):
    print("com marcas:" if marcas else "sem marcas:", end=" ")
    print("a antes e b depois ->", servidor("a", "b", marcas), end=" | ")
    print("b antes e a depois ->", servidor("b", "a", marcas))
```

Sem marcas, a resposta é sempre `ab`. No segundo caso, `b` foi escrito antes do `x` e apareceu depois de `a`. Todas as telas concordam, porque o servidor decide. A ordem que as pessoas viram foi invertida. Isso é permitido pela especificação fraca e proibido pela forte.

Importa? Em uma frase, quase nunca: uma letra apagada entre duas inserções simultâneas é rara, e alguém corrige. Em uma lista de instruções numeradas, um passo invertido é outra coisa. Attiya e colegas acrescentam um dado que esfria a discussão sobre custo: aceitar a versão fraca pode não trazer economia, já que o piso de metadados vale para as duas [@attiya2016, p. 10].

## Um parágrafo arrastado, um negrito que cresce

**Mover.** Nenhuma das operações desta aula é "mover". Editores que implementam arrastar como apagar e inserir herdam dois defeitos. Se Ana arrasta um parágrafo e Davi corrige uma palavra dele, a correção cai no parágrafo apagado. Se os dois o arrastam, ele aparece duas vezes. A aula anterior mostrou o problema em pastas; em listas, a solução conhecida é guardar a posição como um valor próprio do item, em que a última gravação vence.

**Formatar.** Ana põe a frase em negrito enquanto Davi insere uma palavra no meio dela. A palavra nova fica em negrito? Litt, Lim, Kleppmann e van Hardenberg propõem que sim, e propõem mais: a resposta depende do tipo de marca. Texto digitado no fim de um negrito costuma herdar o negrito. Texto digitado no fim de um link costuma ficar fora dele. Dois comentários podem se sobrepor; duas cores, não [@litt2022, p. 8-12]. Para isso, o algoritmo Peritext guarda a formatação fora do texto, presa ao identificador da primeira e da última letra. Tratar formatação como apagar e reescrever o trecho duplica palavras.

Os autores dizem com clareza que o modelo é subjetivo, apoiado no comportamento de editores populares, e que cobre só formatação dentro de um parágrafo [@litt2022, p. 2-8]. É uma especificação de sentido, e especificações de sentido se discutem com pessoas, não com provas.

**Desfazer.** Ana pinta de vermelho, Davi pinta de verde, Ana desfaz. O que volta: a cor anterior à última mudança de qualquer pessoa, ou a anterior à última mudança de Ana? Stewen e Kleppmann testaram seis produtos de planilha, apresentação e desenho. Cinco desfazem a última ação da própria pessoa, mesmo que isso apague o efeito de outra; um bloqueia o desfazer quando alguém mexeu depois [@stewen2024, p. 1-2]. O histórico deixou de ser uma linha, e o botão com a seta continua prometendo uma.

## O número que ninguém escreveu, e o que sumiu sem avisar
Este caso junta as falhas desta parte em uma tarde. A prefeitura, as pessoas e os números são fictícios.

O edital para reformar passarelas dizia "prazo de 30 dias" para entregar o projeto. Solano, da engenharia, seleciona "30" e escreve 60. No mesmo minuto, Iracema, do jurídico, seleciona "30" e escreve 90. Pouco depois, ela leva o item 8 inteiro para o fim do documento, com recortar e colar, enquanto ele corrige ali "12 passarelas" para 13.

O programa refaz as duas junções com letras que têm nome, como na família CRDT.

```python rodar
def novo(texto, quem):
    return [[c, (quem, i), True] for i, c in enumerate(texto)]


def troca(doc, velho, posto, quem):
    vivos = [x for x in doc if x[2]]
    a = "".join(x[0] for x in vivos).index(velho)
    trecho = [x[1] for x in vivos[a : a + len(velho)]]
    return set(trecho), trecho[-1], novo(posto, quem)


def junta(doc, mudancas):
    doc = [list(x) for x in doc]
    for apagadas, vizinha, letras in mudancas:
        for x in doc:
            x[2] = x[2] and x[1] not in apagadas
        i = [x[1] for x in doc].index(vizinha)
        doc[i + 1 : i + 1] = letras
    return "".join(x[0] for x in doc if x[2])


prazo = novo("prazo de 30 dias", "base")
solano = troca(prazo, "30", "60", "Solano")
iracema = troca(prazo, "30", "90", "Iracema")
print(junta(prazo, [iracema, solano]))

item = novo("8. Reformar 12 passarelas.", "base")
recorta = troca(item, "8. Reformar 12 passarelas.", "", "I")
corrige = troca(item, "12", "13", "S")
print("onde estava o item 8:", junta(item, [recorta, corrige]))
print("no fim do documento: 14. Reformar 12 passarelas.")
```

O prazo virou 6090 dias. Com o outro desempate, seriam 9060. Esse erro grita. O segundo sussurra: a correção de Solano foi parar no lugar de onde o item saiu, como um "13" solto no meio da página. A pessoa que revisou achou que era sujeira e apagou.

Todas as telas estavam iguais, e o edital saiu assim. Sete empresas perguntaram pelo prazo. Só na segunda semana alguém contou as passarelas. A republicação levou 12 dias úteis.

### O documento era o lugar da briga
Na apuração, cada um disse "eu escrevi certo", e o histórico confirmou. Ele mostrava mais: nas três semanas anteriores, o prazo tinha ido de 30 para 60, para 90, para 60 e de volta a 30. Ninguém deixou comentário.

Solano queria 60 porque as chuvas começam em outubro, e obra parada no meio deixa gente atravessando a avenida. Iracema queria 90 porque, no ano anterior, um prazo curto foi contestado por empresas de fora, e tudo voltou ao começo. São dois riscos reais, e o número errado não nasceu do algoritmo. O algoritmo só tirou uma fotografia de duas pessoas que discordavam **sem se falar**.

### A etiqueta que some no fim do prazo
Ida Larsen-Ledet e Henrik Korsgaard fizeram 23 entrevistas com 32 pessoas que escrevem em grupo na universidade. Muitas evitavam tocar no texto dos outros: deixavam um comentário, para que a autora decidisse. Uma delas disse não achar aceitável apagar o que alguém escreveu sem explicar por quê [@larsenledet2019, p. 25]. Perto da entrega, essa etiqueta afrouxava [@larsenledet2019, p. 28].

Há o outro lado no mesmo estudo. Uma participante pedia "mude direto", e os colegas insistiam em comentar, o que lhe dava mais trabalho [@larsenledet2019, p. 27]. Cortesia também custa. São textos acadêmicos, sem edital nem prejuízo público, e as páginas são as da versão que os autores deixaram aberta. Uma ferramenta que mostra tudo ao vivo não cria essa etiqueta sozinha, e o prazo a desfaz na hora em que ela mais faria falta.

### Tirar os números do texto corrido
Travar o documento por parágrafo pararia as duas equipes na semana mais cheia. Exigir sugestão em tudo afogaria todos em avisos. O combinado foi mais estreito: os nove números que obrigam a prefeitura, como prazo, quantidade e multa, foram para um quadro no início, cada um com **duas** iniciais. O texto aponta para o quadro. Mudou o número, as duas iniciais caem, e o edital não sai sem elas. Nas últimas 24 horas, ninguém edita, e duas pessoas leem o quadro em voz alta.

Iracema perdeu a liberdade de corrigir um prazo às 23h, e isso já a tinha salvado antes. O ritual acrescenta dois dias a cada edital. E sobra um risco que ele não cobre: uma frase sem número que some em um recorte. Para ela, o que existe é comparar as versões antes de publicar.

::: exercicio Alguém trocou o seu número
Pela segunda vez, uma colega de outra área mudou um valor que você tinha escrito em um documento comum, sem comentário. Você acha que o seu está certo. Escreva a mensagem, em até cinco frases.
:::
::: solucao
Uma versão: "Oi, Iracema. Vi que o prazo voltou para 90, e eu tinha posto 60. Pus 60 porque a obra precisa começar antes das chuvas de outubro. O que acontece do seu lado se ficar em 60? Se não acharmos um número que sirva aos dois, levo as duas razões à Dalila até quinta, com o seu texto junto do meu, e até lá deixo o campo como 'em discussão'."

**Correção, de 0 a 5.** Descreve o fato sem atribuir intenção (1). Diz a razão do próprio número (1). Pergunta pelo risco do outro lado de um modo que possa mudar a sua opinião (1). Propõe quem decide e quando, levando as duas razões (1). Para de editar enquanto isso, e deixa a dúvida à vista (1).
:::

**Um degrau acima.** Uma principal lê o histórico de um documento como lê o de um programa: um valor que muda quatro vezes em três semanas é uma decisão sem dono. Dalila, a diretora das duas áreas, tinha sido procurada duas vezes, uma por cada lado, e respondeu "entendam-se". Ela achou que estava dando autonomia. Deixou o prazo de uma obra ser decidido por quem salvasse por último.

## O placar das funções publicadas

Kevin De Porre refez em 2022, com um verificador automático, a conferência de cinco funções de transformação publicadas [@deporre2022, tabela 6.2].

| Função | Fecha o losango (TP1)? | Funciona em qualquer ordem (TP2)? |
|---|---|---|
| Ellis e Gibbs, 1989 | Não | Não |
| Ressel e outros, 1996 | Sim | Não |
| Sun e outros, 1998 | Não | Não |
| Suleiman e outros, 1997 | Não | Não |
| Imine e outros, 2003 | Sim | Não |

Leia com a devida justiça. A tabela julga a função isolada, em qualquer combinação. Parte desses trabalhos foi publicada com um algoritmo de controle que restringe as combinações, e Sun e colegas protestam contra julgamentos que ignoram isso [@sun2018, p. 14]. Mesmo com o desconto, sobra a lição: a última função da lista foi publicada com uma prova conferida por máquina, e a prova partia de uma suposição errada [@gomes2017, p. 22]. Uma prova garante o que está escrito nela.

## Apagar da tela não é apagar do documento

Uma proposta de crédito circulou com um número errado, e alguém o apagou. Para onde foi o número? Depende do formato. Na comparação de Gentle e Kleppmann, o Automerge guarda o histórico completo, inclusive o texto apagado. O Yjs guarda o texto que sobrou e o necessário para juntar mudanças, sem o conteúdo apagado nem a relação completa entre as mudanças [@gentle2024, p. 13]. Um servidor de OT com registro de revisões guarda tudo o que foi numerado.

Nenhuma das escolhas é a certa em geral, porque duas exigências legítimas puxam para lados opostos. A auditoria quer saber o que foi escrito e por quem. A proteção de dados pessoais quer que o dado eliminado deixe de existir. Trate a pergunta como requisito: o que o arquivo exportado leva junto? Quem consegue abrir o histórico? O que acontece com o texto apagado depois do prazo? Um documento enviado a um cliente com o histórico dentro é um vazamento em que nenhum algoritmo falhou.

## O servidor que não pode ler

O caso do Banco Alameda escolheu um servidor que ordena e lê. Se o conteúdo for cifrado de ponta a ponta, o servidor ainda pode **ordenar** pacotes fechados. O que ele não pode é ajustar posições. As telas passariam a fazer todos os ajustes, cada uma contra o registro ordenado, e quem abrisse o documento precisaria processar tudo desde o último texto completo que alguém cifrou e publicou.

Esta análise é da aula, e não de um estudo. Ela mostra que "tem servidor" reúne três papéis diferentes: dar ordem, guardar e transformar. Vale separá-los antes de decidir, porque cada requisito novo costuma derrubar só um.

# agora
## Exercícios, do ajuste à mão à prova

::: exercicio Ajuste à mão
O texto é `CASA`. Ao mesmo tempo, Ana tira a letra da posição 0, Bia põe `S` na posição 4 e Caio põe `!` na posição 4. O servidor recebe Caio, depois Ana, depois Bia, e em um empate a mudança que já está no servidor fica antes. Qual é o registro do servidor e qual é o texto final?
:::

::: solucao
Caio chega primeiro: `põe ! na 4`. Texto: `CASA!`.

Ana: `tira 0`, ajustada contra a inserção na 4. A posição 0 vem antes e não muda. Texto: `ASA!`.

Bia: `põe S na 4`, ajustada contra Caio. Empate na 4, a do servidor fica antes, e Bia vai para 5. Depois contra a retirada na 0: 5 vira 4. Texto: `ASA!S`.

Bia queria o plural antes da exclamação. O algoritmo não tem como saber. Se Bia tivesse chegado antes de Caio, o texto seria `ASAS!`.
:::

::: exercicio O cursor também é uma posição
O cursor de Davi está na posição 3 de `PRATO`, entre `A` e `T`. Escreva a função que o ajusta quando chegam edições alheias. O que fazer quando alguém insere exatamente na posição do cursor?
:::

::: solucao
Inserção antes do cursor empurra; retirada antes do cursor puxa. No empate, há escolha: se o cursor ficar parado, o texto alheio aparece à direita, e a frase que Davi está digitando não é interrompida. É o comportamento adotado abaixo.

```python rodar
def mover_cursor(cursor, op):
    tipo, posicao = op
    if tipo == "põe":
        return cursor + 1 if posicao < cursor else cursor
    return cursor - 1 if posicao < cursor else cursor


cursor = 3
for op in (("põe", 0), ("põe", 4), ("tira", 1), ("tira", 5)):
    cursor = mover_cursor(cursor, op)
    print(op, "-> cursor em", cursor)
```

O mesmo cuidado vale para seleções, comentários e marcadores de busca. Cada um tem duas pontas, e cada ponta precisa de uma regra para o empate. Em um CRDT, guarda-se a letra vizinha e o lado, e nenhuma conta é necessária.
:::

::: exercicio Feche o losango
Prove TP1 para duas inserções, com desempate pela autora: $T(x, y)$ mantém a posição de $x$ se ela for menor que a de $y$, ou se empatarem e a autora de $x$ vier antes; nos outros casos, soma 1.
:::

::: solucao
Seja $x$ a inserção da letra $\ell_x$ na posição $p$ e $y$ a de $\ell_y$ na posição $q$. As autoras são diferentes. Suponha que $x$ venha antes: $p < q$, ou $p = q$ e a autora de $x$ vem antes. O outro caso é igual, trocando os nomes. O texto é $u\,v\,w$, com $u$ de tamanho $p$ e $v$ de tamanho $q - p$.

*Caminho 1.* Aplicar $x$ dá $u\,\ell_x\,v\,w$. Como $y$ não vem antes de $x$, $T(y, x)$ insere em $q+1$, logo depois de $v$. Resultado: $u\,\ell_x\,v\,\ell_y\,w$.

*Caminho 2.* Aplicar $y$ dá $u\,v\,\ell_y\,w$. $T(x, y)$ mantém $p$. Resultado: $u\,\ell_x\,v\,\ell_y\,w$.

São iguais, inclusive quando $v$ é vazio. A prova usa que exatamente uma das duas "vem antes". Sem o desempate, em $p = q$, as duas somariam 1, e o losango não fecharia: é o defeito da primeira passada.
:::

::: exercicio Quanto pesa um documento com histórico
Um relatório tem 60 mil letras visíveis. Ao longo da vida, 540 mil foram digitadas e apagadas. Compare guardar cada letra com um identificador de 12 bytes e guardar trechos: suponha que as letras se agrupem em blocos seguidos de 30, em média, e que cada bloco precise de 24 bytes de metadados. Os números são inventados para o exercício.
:::

::: solucao
São 600 mil letras no total. Letra a letra: $600\,000 \times 12 = 7{,}2$ MB de metadados para 60 kB de texto visível, 120 vezes mais.

Em blocos: $600\,000 / 30 = 20\,000$ blocos, vezes 24, dá 480 kB, ou 8 vezes o texto visível.

A mesma informação, com quinze vezes menos espaço, porque as pessoas digitam em sequência e os identificadores seguidos podem ser descritos pelo primeiro e pela quantidade. O ganho depende do hábito: um documento preenchido por um programa que insere letras em posições sorteadas perderia tudo. O piso de Attiya e colegas não é contrariado, porque ele fala do pior caso, e o texto humano está longe dele [@attiya2016].
:::

::: exercicio Por que digitar para trás engana o RGA
No RGA, cada letra é filha da letra à sua esquerda, e irmãs são lidas da mais nova para a mais antiga [@attiya2016, p. 4-5]. Mostre que duas palavras digitadas para a frente no mesmo ponto não se misturam, e dê um exemplo de mistura quando são digitadas de trás para a frente.
:::

::: solucao
*Para a frente.* A primeira letra de cada palavra é filha da mesma letra $e$. A segunda é filha da primeira, a terceira da segunda, e assim por diante. Cada palavra é um ramo inteiro da árvore. O percurso termina um ramo antes de começar o outro.

*Para trás.* Agora toda letra é inserida logo depois de $e$, e todas são filhas de $e$. Ana digita `s`, depois `o`, com carimbos 1 e 2, para escrever `os`. Davi digita `m`, depois `u`, com os mesmos carimbos 1 e 2, para escrever `um`. Lendo as irmãs do carimbo maior para o menor, vêm primeiro as duas de carimbo 2, depois as duas de carimbo 1: `o`, `u`, `s`, `m` ou `u`, `o`, `m`, `s`, conforme o desempate. As palavras se misturam. O Fugue evita isso ao pendurar a segunda letra à esquerda da primeira, o que recria um ramo por pessoa.
:::

::: exercicio Palavras inteiras no Fugue (nível de prova de qualificação)
Duas pessoas partem do mesmo texto, sem se comunicar. Cada uma digita uma palavra para a frente, no mesmo ponto, entre as letras vizinhas $e$ e $d$. Prove que, no Fugue, as duas palavras aparecem inteiras, uma depois da outra.
:::

::: solucao
Sejam $a_1 \dots a_m$ e $b_1 \dots b_n$ as palavras.

*Onde nascem as primeiras letras.* As duas pessoas têm a mesma árvore e aplicam a mesma regra. Se $e$ não tem filhas à direita, $a_1$ e $b_1$ são ambas filhas à direita de $e$. Se tem, ambas são filhas à esquerda de $d$, a letra seguinte no percurso, contando as apagadas. Nos dois casos, são irmãs, do mesmo lado da mesma mãe.

*Onde nascem as outras.* Na tela da primeira pessoa, $a_1$ acabou de nascer e não tem filhas. Logo $a_2$ é filha à direita de $a_1$. Por indução, $a_{k+1}$ é filha à direita de $a_k$. O mesmo vale para os $b$. Assim, a palavra $a$ está toda no ramo de $a_1$, que não contém mais nada, e a palavra $b$ no ramo de $b_1$.

*Leitura.* O percurso visita irmãs do mesmo lado uma por vez e só passa à seguinte depois de terminar o ramo inteiro. Se o identificador de $a_1$ vem antes, lê-se $a_1$, depois o ramo à sua direita, que é $a_2 \dots a_m$, e só então $b_1 \dots b_n$. Outras irmãs que já existissem do mesmo lado podem ficar antes, depois ou entre os dois ramos, mas nunca dentro de um deles.

*Onde a prova usa as hipóteses.* "Sem se comunicar" garante que ninguém pendurou nada no ramo alheio. "Para a frente" garante a cadeia de filhas à direita. Para palavras digitadas para trás, a cadeia é de filhas à esquerda, e o argumento é simétrico.
:::

## Um roteiro de pesquisa que cabe em dois meses

**Pergunta.** Quando duas pessoas revisam o mesmo parágrafo sem se ver, que fração das junções automáticas produz uma frase que uma leitora aceita sem corrigir?

**Por que vale.** Sabe-se medir se o texto convergiu e se as palavras ficaram inteiras. Falta medir se o resultado serve. Nguyen e Ignat contaram quando as edições se aproximam no tempo e na posição, e recomendam avisos nesses casos [@nguyen2020, p. 15].

**Método.** Escolha 20 parágrafos de domínio público. Peça a 20 pessoas que revisem cada uma 4 parágrafos, com uma instrução ("mais curto", "mais formal"). Junte pares de revisões do mesmo parágrafo com uma biblioteca pronta. Peça a outras pessoas, sem saber a origem, que classifiquem as frases: aceito, aceito com correção, sem sentido.

**Análise.** Informe o acordo entre quem classifica antes de informar a média. Compare com as revisões originais, sem junção, para saber quantas frases já eram ruins.

**Ameaças à validade.** Revisar por encomenda não é revisar o próprio texto. Vinte pessoas não representam um idioma. A biblioteca escolhida pode ter uma política incomum.

**O que mudaria a conclusão.** Se o tipo de instrução explicar mais do que a distância entre as edições, o problema é de combinação entre pessoas, e nenhum algoritmo de união o resolve.

# lembrar
## Uma tabela para decidir, linha por linha

| Pergunta | OT com servidor | CRDT de sequência | Híbrido |
|---|---|---|---|
| Editar por horas sem ligação | Possível, com junção cara | Bom | Bom |
| Funcionar sem servidor que ordene | Exige TP2 ou um controle especial | Sim | Sim |
| Memória com o documento aberto | Baixa | Maior, e depende muito da biblioteca | Baixa, com pico ao juntar |
| Servidor sem acesso ao conteúdo | Perde a transformação no servidor | Sim | Sim |
| Ordem oficial para auditoria | Vem de graça | Precisa ser acrescentada | Precisa ser acrescentada |
| Palavras inteiras em paralelo | Depende da função | Depende do algoritmo | Segue o CRDT interno |
| Maturidade em produto | Mais de uma década em larga escala | Bibliotecas em uso | Recente |

As linhas resumem fontes já citadas [@gentle2024; @sun2018; @weidner2023]; a última e a da auditoria são avaliação desta aula, na data em que foi escrita. A decisão do Banco Alameda se apoia nas linhas 1 e 5: todos ligados, ordem oficial exigida. Se a linha 1 virar, a escolha vira junto.

## A terceira resposta: talvez não seja um editor de texto

Em 2019, a Figma contou por que não usou nenhuma das duas famílias em estado puro. Seu documento é uma árvore de objetos com propriedades. O servidor guarda o último valor recebido de cada propriedade, e duas pessoas que editam o mesmo texto ao mesmo tempo ficam com a versão de uma delas. A equipe considerou a OT complexa demais para o caso, inspirou-se nos CRDTs e retirou o que só era necessário sem servidor. O laço entre pastas da aula anterior reaparece ali, e quem o recusa é o servidor [@figma2019].

É uma descrição da própria empresa, sem comparação medida. Vale como exemplo de método: perguntaram primeiro o que as pessoas editam ao mesmo tempo. Um formulário, um quadro de tarefas ou um desenho raramente precisam juntar letras. Precisam juntar campos.

E há uma quarta resposta, mais antiga. Jon Preston, em sua tese de 2007, propôs travas dinâmicas em vários níveis do documento, combinadas com transformação dentro de cada trecho, para reduzir comunicação e cálculo [@preston2007, p. 3-4 do arquivo]. A opção "travar o parágrafo", recusada no caso do banco, não é ingênua. Ela troca espera por clareza, e em textos legais a troca pode compensar.

## Um ensaio de um dia antes de escolher a biblioteca

As medições publicadas usam os documentos dos autores. A decisão usa os seus. Um ensaio pequeno responde a quase tudo:

1. Pegue um documento real e grande do seu caso, ou gere um com o mesmo tamanho e a mesma quantidade de reescrita.
2. Abra-o e meça tempo e memória, no aparelho mais fraco que as pessoas usam.
3. Separe duas cópias, edite as duas por um tempo equivalente a um dia de trabalho e junte. Meça de novo.
4. Faça as duas cópias inserirem uma frase no mesmo ponto, uma digitando para a frente e outra colando linhas no topo. Leia o resultado.
5. Desfaça em uma cópia algo que a outra já alterou. Mostre a tela a quem vai usar e pergunte o que esperava.
6. Mate o processo no meio de uma sincronização e abra outra vez.

Os passos 1 a 3 costumam ser feitos. Os passos 4 a 6 são os que mudam decisões.

## A resposta de entrevista, com o raciocínio

"OT ou CRDT?" pede quatro perguntas de volta. As pessoas ficam separadas por quanto tempo? Quem pode ler o conteúdo? O que elas editam ao mesmo tempo: letras, campos ou objetos? E quem mantém o código daqui a cinco anos? Depois delas, a escolha costuma ser de biblioteca, e o critério passa a ser concreto: abrir um documento grande do seu caso, medir memória e tempo, e testar uma junção depois de um dia de separação.

Um sinal de experiência é falar do que a biblioteca não resolve: cursor, desfazer, comentários, permissões, e o que a pessoa vê ao voltar.

## Problemas em aberto, e como começar a investigá-los

::: aberto Uma transformação sem ordem central que pessoas consigam conferir
Takeichi propôs em 2024 uma replicação baseada em OT sem coordenação, com o argumento de que CRDTs como o conjunto de duas fases se comportam de modo pouco intuitivo [@takeichi2024, p. 1]. *Pergunta:* a proposta satisfaz TP1 e TP2 para sequências, ou evita precisar delas? *Método:* escrever as funções em um verificador como o usado por De Porre e, antes disso, no programa de trios desta aula. *Ameaça:* verificar uma simplificação. *Mudaria a conclusão:* um contraexemplo com três operações, ou uma prova automática que cubra a retirada.
:::

::: aberto O espaço entre o piso e o teto
O piso de metadados é proporcional ao número de retiradas, $D$. O protocolo analisado gasta na ordem de $D \log k$, com $k$ operações. Os autores deixam em aberto fechar essa distância e estudar melhor sistemas com servidor [@attiya2016, p. 10]. *Método:* construir históricos piores ou estruturas mais compactas. *Ameaça:* uma estrutura que só é compacta em textos humanos não fecha a questão teórica, embora possa fechar a prática. *Mudaria a conclusão:* qualquer algoritmo da classe com custo proporcional a $D$.
:::

::: aberto Texto estruturado
O Peritext cobre marcas dentro do parágrafo e deixa títulos, listas e tabelas para depois [@litt2022, p. 2]. *Pergunta:* o que deve acontecer quando uma pessoa divide um item de lista e outra muda seu nível? *Método:* repetir o procedimento dos autores, com cenários pequenos julgados por pessoas, e só então o algoritmo. *Dado:* o comportamento de editores populares e a preferência de quem os usa. *Ameaça:* copiar o hábito dos produtos e chamá-lo de intenção. *Mudaria a conclusão:* cenários em que as pessoas se dividem ao meio, sinal de que o sistema deve perguntar.
:::

::: aberto Desfazer sem surpresas
Os princípios de Stewen e Kleppmann valem para um valor único [@stewen2024, p. 1-2]. *Pergunta:* o que uma pessoa espera ao desfazer uma palavra que outra já editou por dentro? *Método:* o mesmo de antes, com previsão antes do resultado. *Ameaça:* responder com o hábito de um só produto. *Mudaria a conclusão:* uma regra simples que acerte a previsão da maioria em casos que ela não viu.
:::

::: aberto Avisar na hora certa
Conflitos próximos são raros e quase sempre reais [@nguyen2020]. O atraso prejudica a percepção do que os outros fazem [@ignat2015]. *Pergunta:* um aviso discreto, quando alguém entra a poucas palavras de distância, reduz retrabalho sem atrapalhar a escrita? *Método:* comparar versões com e sem aviso no mesmo grupo, em ordens alternadas. *Dado:* trechos reescritos na meia hora seguinte e a opinião de quem escreveu. *Ameaça:* novidade, que faz qualquer aviso funcionar por uma semana. *Mudaria a conclusão:* nenhum ganho depois do primeiro mês.
:::

**A frase para levar é curta:** um número diz onde a letra estava, um nome diz qual letra era, e só uma conversa entre as pessoas diz o que o texto queria dizer.
