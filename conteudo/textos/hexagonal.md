# ideia
## A intenção original cabe em uma frase, e quase sempre é citada pela metade
Em 2005, Alistair Cockburn escreveu que o objetivo era permitir que uma aplicação fosse acionada igualmente por pessoas, programas, testes automáticos ou rotinas em lote, e que fosse desenvolvida e testada longe dos aparelhos e bancos em que vai rodar [@cockburn2005]. Há duas metades aí. A metade famosa é a de baixo: trocar o banco. A esquecida é a de cima: a *mesma* aplicação atende a uma tela, a um teste e a outro programa, sem saber qual deles chamou.

O texto nasce de uma observação. A regra de negócio que vaza para a tela e a que se amarra ao banco pareciam dois problemas. Cockburn viu um só: a mistura entre o lado de dentro e o lado de fora. Daí a simetria que o desenho quer mostrar. Tela e banco são, para a aplicação, a mesma espécie de coisa: algo lá fora, com quem se conversa por um combinado.

::: definicao Porta, adaptador e aplicação
Uma **porta** é uma conversa com um propósito, descrita na língua da aplicação: o conjunto de operações, o que cada uma promete e o que acontece quando não dá certo. Um **adaptador** traduz entre uma porta e uma tecnologia. A **aplicação** é o código que só conhece portas.

O desenho vale quando duas condições são verdadeiras. A aplicação roda inteira com adaptadores de teste em todas as portas. E nenhuma linha dela cita uma tecnologia de fora.
:::

A primeira condição é um teste que se executa; a segunda, uma regra que se confere lendo as importações, como em [aula:camadas]. Um projeto com pastas chamadas `ports` e `adapters` que não passa na primeira tem os nomes e não tem a arquitetura.

## Os dois lados são iguais no desenho e diferentes no código
Cockburn avisa que a simetria é um fingimento útil. Na hora de implementar, há dois tipos de porta [@cockburn2005].

```svg alt="Hexágono com a regra; à esquerda, tela e teste com setas que entram; à direita, SQLite e memória com setas que saem da regra" legenda="Siga as setas: elas dizem quem começa a conversa. À esquerda o adaptador chama a regra; à direita a regra chama o adaptador."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="70" y="28" font-size="16" text-anchor="middle" fill="#6aaeff">quem aciona</text><text x="330" y="28" font-size="16" text-anchor="middle" fill="#c084fc">quem é acionado</text><path d="M142 125L170 66H230L258 125L230 184H170z" fill="#173a30" stroke="#34d399" stroke-width="3"/><text x="200" y="131" font-size="16" text-anchor="middle" fill="#e6edf3">regra</text><rect x="10" y="50" width="104" height="46" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="62.0" y="78.5" font-size="16" text-anchor="middle" fill="#e6edf3">tela</text><rect x="10" y="154" width="104" height="46" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="62.0" y="182.5" font-size="16" text-anchor="middle" fill="#e6edf3">teste</text><rect x="286" y="50" width="104" height="46" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="338.0" y="78.5" font-size="16" text-anchor="middle" fill="#e6edf3">SQLite</text><rect x="286" y="154" width="104" height="46" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="338.0" y="182.5" font-size="16" text-anchor="middle" fill="#e6edf3">memória</text><path d="M114 80L140 108M114 170L140 142M258 112L278 86M258 138L278 164" stroke="#94a3b8" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#94a3b8" transform="translate(138 106) rotate(47)"/><path d="M0 -6L10 0L0 6z" fill="#94a3b8" transform="translate(138 144) rotate(-47)"/><path d="M0 -6L10 0L0 6z" fill="#94a3b8" transform="translate(276 89) rotate(-52)"/><path d="M0 -6L10 0L0 6z" fill="#94a3b8" transform="translate(276 161) rotate(52)"/><text x="70" y="232" font-size="16" text-anchor="middle" fill="#a9b7c6">chama a porta</text><text x="330" y="232" font-size="16" text-anchor="middle" fill="#a9b7c6">cumpre a porta</text><text x="200" y="262" font-size="16" text-anchor="middle" fill="#facc15">a conversa começa sempre pela esquerda</text></svg>
```

Do lado que **aciona**, a porta é o que a aplicação oferece: `emprestar(pessoa, brinquedo)`. A tela a chama. Do lado **acionado**, a porta é o que a aplicação precisa: `quantos` e `anotar`. Quem cumpre é o adaptador. A diferença está em quem começa a conversa, e ela decide que tipo de teste cabe em cada lado: à esquerda, um roteiro que aciona; à direita, um substituto que responde.

O programa da aula tem as duas, mas só uma tem nome. O laço `for` faz o papel de adaptador da esquerda. Costuma ser assim: a porta de entrada é uma função comum, e ninguém repara nela até surgir o segundo jeito de acionar. [aula:bordafina] parte desse ponto.

## Quantas portas
Cockburn responde que é uma questão de gosto, com dois extremos ruins: uma porta por caso de uso, e o projeto tem centenas; ou uma de cada lado, e a palavra perde a serventia. Ele prefere duas, três ou quatro [@cockburn2005]. O exemplo que ele dá é mais instrutivo do que o número. Um sistema de alertas de tempo listava suas interfaces *por tecnologia*: a linha de dados, a secretária eletrônica, a tela, o banco. Quando apareceram o HTTP e o e-mail, as combinações explodiram. A virada foi listar *por propósito*: receber alertas, avisar assinantes, administrar, guardar assinantes. A secretária eletrônica e o e-mail viraram dois adaptadores da mesma porta.

Fica um teste para o nome de uma porta. Se ele cita uma tecnologia, ela está sendo definida pelo lado de fora. `PortaPostgres` é um adaptador com o crachá trocado.

## De onde a ideia veio e com quem se parece
A porta tem um antepassado de 1981. No laboratório de pesquisa da marinha dos Estados Unidos, Britton, Parker e Parnas reescreviam o software de voo de um avião com 21 aparelhos ligados ao computador. Trocar um aparelho espalhava mudanças pelo programa. A solução foi um *aparelho virtual*: o resto do software pergunta a altitude, e um módulo traduz os bits do sensor [@britton1981, p. 196].

A contribuição que a maioria das explicações atuais perdeu está na definição. Para eles, a interface entre dois programas é o **conjunto de suposições** que cada um precisa fazer sobre o outro para estar correto [@britton1981, p. 197]. A lista de funções é só uma parte. Entram a unidade, os limites, a ordem permitida e o que acontece quando algo falha. Por isso eles escreviam a interface duas vezes: em frases, para que engenheiros de hardware pudessem discordar, e em funções, para que programadores pudessem usar.

| Autor | O que ele acrescenta | O que muda para você |
|---|---|---|
| Britton, Parker e Parnas, 1981 | a interface é uma lista de suposições | escreva a promessa, e não só a assinatura |
| Cockburn, 2005 | os dois lados são o mesmo problema | trate a tela como trata o banco |
| Palermo, 2008 | toda dependência aponta para o centro | o banco deixa de ser o alicerce |
| Fowler, 2015 | é uma variação das três camadas | a separação por tipo de trabalho continua |

Palermo chamou sua versão de arquitetura cebola e pôs uma restrição que costuma sumir nas citações: ela *não é apropriada para sites pequenos*; serve a aplicações de vida longa e comportamento complexo [@palermo2008]. Fowler vê menos novidade: para ele, trata-se do arranjo em camadas com um tradutor entre o domínio e a fonte de dados, para que o domínio não dependa dela [@fowler2015]. O próprio Cockburn desenha a sua aplicação também em três camadas, com os adaptadores em cima e embaixo. O que ele recusa é a figura da pilha, porque ela sugere duas pontas, e as pessoas deixam de levar a sério as linhas entre as caixas.

O que muda de verdade em relação à pilha da aula anterior é uma seta. Lá, a regra usa os dados. Aqui, os dados cumprem um contrato que pertence à regra. O mecanismo dessa inversão está em [aula:inverter]; a versão com círculos concêntricos, em [aula:limpa].

# imagine
A mesa de som acerta no essencial: o conector foi desenhado antes de alguém escolher o microfone. A técnica troca a cantora por uma gravação, e a mesa não percebe.

Ela engana porque o conector de áudio é um padrão mundial, e a porta da sua aplicação não é. Você a inventa. Se inventar olhando para um microfone específico, terá um conector em que só ele entra, com o nome genérico de "entrada".

E esconde o que o conector não diz. Dois aparelhos com o mesmo encaixe podem usar níveis de sinal diferentes, e um deles distorce. O encaixe garante que o cabo entra. O som depende do que foi combinado sobre o sinal: é a parte das suposições, que ninguém vê na foto da mesa.

# preveja
## "Passou na memória, passa no banco"
Quem previu 3 entendeu a regra. O palpite seguinte, quase automático, é que o caderno em SQLite fará o mesmo, já que tem as mesmas operações. Ele é verdadeiro se os dois adaptadores *respondem* igual, e ter métodos com o mesmo nome não garante isso.

Suponha que alguém, ao criar a tabela, declare a chave natural: pessoa e brinquedo. Parece capricho de quem conhece bancos. O programa abaixo testa todos os roteiros curtos de uso contra os dois cadernos, do menor para o maior, e para no primeiro em que as respostas diferem.

```python rodar
import sqlite3
from itertools import product


class Memoria:
    def __init__(self):
        self.linhas = []

    def quantos(self, pessoa):
        return sum(p == pessoa for p, b in self.linhas)

    def anotar(self, pessoa, brinquedo):
        self.linhas.append((pessoa, brinquedo))


class SQLite:
    def __init__(self):
        self.banco = sqlite3.connect(":memory:")
        self.banco.execute("""create table emprestimo
            (pessoa text, brinquedo text,
             primary key (pessoa, brinquedo))""")

    def quantos(self, pessoa):
        return self.banco.execute(
            """select count(*) from emprestimo
            where pessoa = ?""",
            (pessoa,),
        ).fetchone()[0]

    def anotar(self, pessoa, brinquedo):
        self.banco.execute("insert into emprestimo values (?, ?)", (pessoa, brinquedo))


PASSOS = [
    ("quantos", "Caio"),
    ("quantos", "Lúcia"),
    ("anotar", "Caio", "pião"),
    ("anotar", "Caio", "dominó"),
    ("anotar", "Lúcia", "pião"),
]


def respostas(caderno, roteiro):
    saida = []
    for operacao, *dados in roteiro:
        try:
            saida.append(getattr(caderno, operacao)(*dados))
        except sqlite3.Error as erro:
            saida.append(type(erro).__name__)
    return saida


def comparar(maximo):
    testados = 0
    for tamanho in range(1, maximo + 1):
        for roteiro in product(PASSOS, repeat=tamanho):
            testados += 1
            a = respostas(Memoria(), roteiro)
            b = respostas(SQLite(), roteiro)
            if a != b:
                return testados, roteiro, a, b
    return testados, None, None, None


testados, roteiro, a, b = comparar(4)
print("roteiros testados:", testados)
for passo, x, y in zip(roteiro, a, b):
    print(*passo, "| memória:", x, "| SQLite:", y)
```

O 18º roteiro já mostra a diferença, e ele tem dois passos. Caio leva dois piões iguais. A lista aceita; a tabela recusa. Qual está certo? *Nenhum dos dois*, porque a porta nunca disse se a mesma pessoa pode levar dois brinquedos de mesmo nome. A pergunta é da brinquedoteca. O experimento não achou um erro de SQL: achou uma suposição que faltava escrever.

Repare que o teste da aula, com três brinquedos diferentes, passa nos dois. Ele foi escrito por quem já tinha a resposta em mente.

## O que as pessoas simulam, e o que perdem com isso
Spadini e colegas analisaram os testes de três projetos abertos e um sistema de ensino brasileiro. Banco de dados e serviços web eram as dependências mais simuladas, com cerca de 70% das ocorrências cada um; nos objetos de domínio, eram 36% [@spadini2017, figura 2]. Entre 105 pessoas que responderam ao questionário, cerca de 71% disseram simular o banco sempre ou quase sempre. O motivo citado nas entrevistas é concreto: em um dos times, os testes de integração com o banco levavam 40 minutos.

O mesmo estudo registra o custo. Uma participante resume que quem simula está sempre *supondo* que o objeto real vai continuar se comportando daquele jeito [@spadini2017, p. 11]. É a previsão errada desta seção, dita por quem já pagou por ela.

Agentes que escrevem código acentuam o hábito. Hora e Robbes examinaram 2.168 repositórios de 2025: 36% dos envios de agentes que mexiam em testes acrescentavam simulações, contra 26% dos demais. E, entre os tipos de dublê, os agentes quase só usavam o *mock*, presente em 95% dos repositórios, enquanto o dublê que funciona de verdade, como o caderno na memória, aparecia em 32%, contra 57% entre os não agentes [@hora2026, p. 8]. Se você pede testes a uma ferramenta, diga qual dublê quer.

# rodar
## Que defeito cada teste consegue ver
"Testar a regra sem banco" parece uma troca: mais velocidade, menos confiança. Dá para ser mais exato. O programa planta quatro defeitos, um por vez, e roda três verificações: o contrato contra a memória, o mesmo contrato contra o SQLite, e um teste que grava, fecha o banco e abre de novo.

```python rodar
import sqlite3
import tempfile


def regra(caderno, pessoa, item, limite=2, grava=True):
    if caderno.quantos(pessoa) >= limite:
        return False
    if grava:
        caderno.anotar(pessoa, item)
    return True


class Memoria:
    def __init__(self):
        self.linhas = []

    def quantos(self, pessoa):
        return sum(p == pessoa for p, i in self.linhas)

    def anotar(self, pessoa, item):
        self.linhas.append((pessoa, item))

    def reabrir(self):
        return self


class SQLite:
    def __init__(self, filtra=True, confirma=True, arquivo=None):
        self.opcoes = filtra, confirma
        self.arquivo = arquivo or tempfile.mkstemp()[1]
        self.banco = sqlite3.connect(self.arquivo)
        self.banco.execute("create table if not exists e (pessoa text, item text)")

    def quantos(self, pessoa):
        onde = "where pessoa = ?1" if self.opcoes[0] else "where ?1 = ?1"
        return self.banco.execute("select count(*) from e " + onde, (pessoa,)).fetchone()[0]

    def anotar(self, pessoa, item):
        self.banco.execute("insert into e values (?, ?)", (pessoa, item))
        if self.opcoes[1]:
            self.banco.commit()

    def reabrir(self):
        self.banco.close()
        return SQLite(*self.opcoes, self.arquivo)


def contrato(caderno, **defeito):
    r = [regra(caderno, "Caio", i, **defeito) for i in "abc"]
    return r + [regra(caderno, "Lúcia", "a", **defeito)] == [1, 1, 0, 1]


def persiste(caderno, **defeito):
    regra(caderno, "Caio", "a", **defeito)
    return caderno.reabrir().quantos("Caio") == 1


casos = {
    "sem defeito": ({}, {}),
    "regra: limite 3": ({"limite": 3}, {}),
    "regra: não anota": ({"grava": False}, {}),
    "SQL: conta todo mundo": ({}, {"filtra": False}),
    "SQL: não confirma": ({}, {"confirma": False}),
}
print("contrato na memória, no SQLite, e reabrindo o SQLite")
for nome, (na_regra, no_sql) in casos.items():
    r = [
        contrato(Memoria(), **na_regra),
        contrato(SQLite(**no_sql), **na_regra),
        persiste(SQLite(**no_sql), **na_regra),
    ]
    print(f"{nome:22}", *["passa" if x else "PEGOU" for x in r])
```

Leia por linha. Os dois defeitos da regra são vistos já na memória: para eles, o banco não acrescenta nada. Contar as linhas de todo mundo é um erro do SQL, que a memória não tem como cometer. E deixar de confirmar a gravação escapa até do contrato rodado no SQLite real, porque a mesma conexão enxerga o que ela própria escreveu. Só aparece quando alguém fecha e reabre.

A última linha merece atenção. O adaptador era o verdadeiro, o banco era o verdadeiro, e o teste passou com o defeito dentro. "Use o banco real nos testes" é um bom conselho e está incompleto: o contrato precisava dizer que *anotar sobrevive ao fechamento*. A promessa que ninguém escreveu não é testada por adaptador nenhum.

## Quanto a porta economiza
Suponha $R$ casos de teste para a regra, $A$ adaptadores e $K$ casos de contrato para a porta. Sem a porta, cada caso da regra precisa rodar contra cada tecnologia. Com ela, a regra é testada uma vez, e cada adaptador passa pelo contrato:
$$ \text{sem porta: } R \cdot A \qquad \text{com porta: } R + K \cdot A $$
A porta ganha quando $K < R\,\dfrac{A - 1}{A}$. Com 30 casos de regra, 3 adaptadores e 8 de contrato, são 90 contra 54. Com 6 casos de regra, 2 adaptadores e 5 de contrato, são 12 contra 16: a porta sai mais cara.

A fórmula diz em números o que a aula diz em palavras. Um cadastro que só grava e lê tem $R$ quase igual a $K$, porque a regra *é* o contrato. Com um adaptador só, o lado direito vale zero, e a conta nunca fecha por esse caminho. Quem cria a porta mesmo assim está comprando outra coisa: velocidade no ciclo de trabalho ou uma troca futura. São motivos válidos, que precisam ser ditos.

A conta mede quantidade, não tempo. Os $R$ casos na memória rodam muito mais depressa, e essa pode ser a economia que importa. Ela também supõe algo que ainda não provamos: que testar a regra com *um* adaptador vale para todos.

## A ordem de trabalho que o padrão permite
O texto de 2005 descreve quatro momentos: a aplicação com testes automáticos e banco de memória; depois a tela, ainda com o banco de memória; depois os testes automáticos com um banco real de teste; por fim, a pessoa e o banco de produção [@cockburn2005]. Em nenhum momento as duas pontas desconhecidas entram juntas. Quando algo quebra, só uma peça é nova.

# linhas
## O que "cumprir a porta" quer dizer
A frase "os dois adaptadores são equivalentes" precisa de um significado que se possa conferir. Ele começa por descrever a porta sem nenhuma tecnologia.

::: definicao Porta como máquina ideal
Uma porta é dada por um conjunto de estados ideais $S$, um estado inicial $s_0$, um conjunto de operações e uma função $\delta$. Para um estado $s$ e uma operação $o$, com seus dados, $\delta(s, o) = (s', r)$ dá o próximo estado e a resposta.
:::

Na brinquedoteca, o estado ideal é uma lista de pares. `quantos(Caio)` devolve a contagem e não muda a lista. `anotar(Caio, pião)` acrescenta o par e devolve "feito". O caderno na memória é quase uma cópia dessa máquina. O de SQLite guarda outra coisa, uma tabela, e por isso precisa de uma tradução.

::: definicao Adaptador correto
Seja $\gamma$ a função que descreve o adaptador, com estados concretos $C$ e estado inicial $c_0$. Ele é **correto** se existe uma função $\alpha$, chamada função de abstração, que leva cada estado concreto alcançável a um estado ideal, com:

1. $\alpha(c_0) = s_0$;
2. se $\gamma(c, o) = (c', r)$, então $\delta(\alpha(c), o) = (\alpha(c'), r)$.
:::

```svg alt="Quadrado com a lista ideal em cima e a tabela embaixo; anotar leva da esquerda para a direita nas duas linhas, e a função alfa leva da tabela à lista" legenda="Saia da tabela de uma linha. Suba e ande, ou ande e suba. Se os dois caminhos terminam na mesma lista, o adaptador anota como a porta manda."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="118" y="28" font-size="16" text-anchor="middle" fill="#a9b7c6">antes</text><text x="292" y="28" font-size="16" text-anchor="middle" fill="#a9b7c6">depois</text><rect x="58" y="46" width="120" height="46" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="118.0" y="74.5" font-size="16" text-anchor="middle" fill="#e6edf3">[Caio]</text><rect x="232" y="46" width="120" height="46" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="292.0" y="74.5" font-size="16" text-anchor="middle" fill="#e6edf3">[Caio, Lia]</text><rect x="58" y="166" width="120" height="46" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="118.0" y="194.5" font-size="16" text-anchor="middle" fill="#e6edf3">1 linha</text><rect x="232" y="166" width="120" height="46" rx="8" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="292.0" y="194.5" font-size="16" text-anchor="middle" fill="#e6edf3">2 linhas</text><path d="M178 69H222M178 189H222M118 166V102M292 166V102" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(222 69) rotate(0)"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(222 189) rotate(0)"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(118 102) rotate(-90)"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(292 102) rotate(-90)"/><text x="106" y="139" font-size="18" text-anchor="end" fill="#facc15">α</text><text x="304" y="139" font-size="18" text-anchor="start" fill="#facc15">α</text><text x="205" y="122" font-size="16" text-anchor="middle" fill="#e6edf3">anotar</text><text x="205" y="144" font-size="16" text-anchor="middle" fill="#e6edf3">Lia</text><text x="200" y="244" font-size="16" text-anchor="middle" fill="#34d399">os dois caminhos dão a mesma lista</text></svg>
```

A função de abstração é um instrumento clássico para tipos abstratos de dados. Shaw a apresenta como o elo entre os valores da representação e os abstratos, com obrigações de prova para cada operação [@shaw2025, p. 3]. Aqui ela responde a uma pergunta prática: "que lista esta tabela *representa*?".

::: teorema Trocar o adaptador não muda a regra
Seja uma regra determinística que conversa com o exterior só pelas operações da porta. Se dois adaptadores são corretos para a mesma porta, a regra produz os mesmos resultados com qualquer um deles, para qualquer entrada.
:::

::: demonstracao
Compare a execução com um adaptador correto à execução com a máquina ideal. Vamos provar, por indução no número $n$ de chamadas à porta, que até a chamada $n$ as respostas foram iguais e que o estado concreto $c_n$ satisfaz $\alpha(c_n) = s_n$.

**Base.** Com zero chamadas, $\alpha(c_0) = s_0$ pela condição 1.

**Passo.** Suponha a afirmação para $n$. A regra é determinística e viu a mesma entrada e as mesmas respostas, então faz a mesma coisa em seguida: termina com o mesmo resultado ou chama a mesma operação $o$. No segundo caso, o adaptador vai de $c_n$ a $c_{n+1}$ com resposta $r$. Pela condição 2, $\delta(s_n, o) = \delta(\alpha(c_n), o) = (\alpha(c_{n+1}), r)$. A máquina ideal dá a mesma resposta e chega a $s_{n+1} = \alpha(c_{n+1})$.

Portanto, a regra se comporta com o adaptador como com a máquina ideal. Isso vale para os dois adaptadores, e os dois resultados coincidem entre si.
:::

O teorema justifica a conta da parte anterior: a regra é testada uma vez, com o adaptador mais rápido. E cada hipótese dele é um lugar onde a promessa costuma quebrar.

- **"Só pelas operações da porta."** Uma regra que consulta o relógio do sistema tem uma dependência fora da porta. O teste na memória passa às 10h e falha à meia-noite.
- **"Mesmas respostas."** O erro é uma resposta. Se um adaptador levanta `IntegrityError` onde a máquina ideal diz "feito", ele não é correto.
- **"Determinística", e uma por vez.** O modelo tem um só cliente. Com dois, a prova para de valer, e a próxima seção mostra o tamanho do buraco.
- **O que ficou fora do modelo.** Tempo, consumo e queda não aparecem em $\delta$. O teorema não promete nada sobre eles.

## Uma porta pode tornar a regra impossível
Dois pedidos de Caio chegam no mesmo instante, e ele já tem um brinquedo. A regra é "conte; se couber, anote". Suponha que cada operação da porta seja perfeita e indivisível. Ainda assim:

```python rodar
from itertools import combinations


def dois_passos(caderno, pessoa):
    vistos = caderno.count(pessoa)
    yield
    if vistos < 2:
        caderno.append(pessoa)
    yield


def um_passo(caderno, pessoa):
    if caderno.count(pessoa) < 2:
        caderno.append(pessoa)
    yield


def ordens(a, b):
    for lugares in combinations(range(a + b), a):
        yield ["A" if i in lugares else "B" for i in range(a + b)]


def testar(pedido, passos):
    total, furos = 0, []
    for ordem in ordens(passos, passos):
        caderno = ["Caio"]
        filas = {"A": pedido(caderno, "Caio"), "B": pedido(caderno, "Caio")}
        for quem in ordem:
            next(filas[quem])
        total += 1
        if len(caderno) > 2:
            furos.append("".join(ordem))
    return total, furos


print("contar, depois anotar:", *testar(dois_passos, 2))
print("anotar se couber:", *testar(um_passo, 1))
```

```svg alt="Duas linhas do tempo; A conta, B conta, A anota, B anota; o caderno vai de 1 a 1, 2 e 3" legenda="Leia da esquerda para a direita. Os dois pedidos contam antes de alguém anotar. Cada um viu 1, e os dois passaram."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M96 69H388M96 147H388" stroke="#94a3b8" stroke-width="2"/><text x="10" y="74" font-size="16" text-anchor="start" fill="#6aaeff">pedido A</text><text x="10" y="152" font-size="16" text-anchor="start" fill="#f472b6">pedido B</text><rect x="108" y="46" width="66" height="46" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="141.0" y="74.5" font-size="15" text-anchor="middle" fill="#e6edf3">conta</text><rect x="178" y="124" width="66" height="46" rx="8" fill="#3a1c2e" stroke="#f472b6" stroke-width="2"/><text x="211.0" y="152.5" font-size="15" text-anchor="middle" fill="#e6edf3">conta</text><rect x="248" y="46" width="66" height="46" rx="8" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="281.0" y="74.5" font-size="15" text-anchor="middle" fill="#e6edf3">anota</text><rect x="318" y="124" width="66" height="46" rx="8" fill="#3a1c2e" stroke="#f472b6" stroke-width="2"/><text x="351.0" y="152.5" font-size="15" text-anchor="middle" fill="#e6edf3">anota</text><text x="141" y="212" font-size="18" text-anchor="middle" fill="#e6edf3">1</text><text x="211" y="212" font-size="18" text-anchor="middle" fill="#e6edf3">1</text><text x="281" y="212" font-size="18" text-anchor="middle" fill="#e6edf3">2</text><text x="351" y="212" font-size="18" text-anchor="middle" fill="#fb8b8b">3</text><text x="10" y="212" font-size="16" text-anchor="start" fill="#a9b7c6">caderno</text><text x="200" y="246" font-size="16" text-anchor="middle" fill="#fb8b8b">limite 2, e o caderno termina com 3</text></svg>
```

Em quatro das seis ordens, o caderno termina com três. É tentador concluir que a regra foi mal escrita e que uma versão mais esperta resolveria. Não resolveria.

::: teorema Com contar e anotar separados, nenhuma regra segura o limite
Considere uma porta que só oferece `quantos`, que lê, e `anotar`, que sempre acrescenta. Suponha que cada operação seja indivisível. Nenhuma regra determinística consegue, ao mesmo tempo: (a) anotar o empréstimo quando está sozinha e ainda cabe um; e (b) nunca deixar o caderno passar do limite quando dois pedidos se cruzam.
:::

::: demonstracao
Comece com o caderno em uma unidade abaixo do limite. Rode o pedido A sozinho. Por (a), em algum momento ele chama `anotar`; pare-o um instante antes da primeira dessas chamadas. Até aí A só leu, e o caderno não mudou.

Agora rode o pedido B, igual, desde o começo. Ele vê exatamente o que veria sozinho. Por (a), também chega à sua primeira chamada a `anotar`; pare-o antes dela. O caderno continua como no início.

Os dois estão prestes a anotar, e nada que aconteça antes do próximo passo pode avisá-los. Deixe cada um dar esse passo. O caderno recebe dois registros e passa do limite, o que contradiz (b).
:::

A conclusão é de projeto, e não de programação: **a porta foi cortada no lugar errado**. Ela partiu em duas uma decisão que precisa ser uma. Nenhum adaptador conserta isso sem quebrar o que a porta promete, porque a promessa é justamente que `anotar` acrescenta sempre.

O conserto é mudar a conversa. Em vez de "quantos tem?" e "anote", a aplicação diz "anote, se com isso não passar de dois":

```python rodar
import sqlite3


class CadernoSQLite:
    def __init__(self):
        self.banco = sqlite3.connect(":memory:")
        self.banco.execute("create table emprestimo (pessoa text, brinquedo text)")

    def anotar_se_couber(self, pessoa, brinquedo, limite):
        with self.banco:
            feito = self.banco.execute(
                """
                insert into emprestimo
                select ?1, ?2 where (select count(*) from emprestimo
                                     where pessoa = ?1) < ?3""",
                (pessoa, brinquedo, limite),
            )
        return feito.rowcount == 1


def emprestar(pessoa, brinquedo, caderno):
    coube = caderno.anotar_se_couber(pessoa, brinquedo, limite=2)
    return "pode levar" if coube else "limite de 2"


caderno = CadernoSQLite()
for brinquedo in ["pião", "peteca", "dominó"]:
    print(brinquedo, emprestar("Caio", brinquedo, caderno))
```

O limite continua sendo uma decisão da regra, que o envia como dado. O que desceu para o adaptador foi a *garantia* de que contar e gravar acontecem juntos. E a garantia depende da tecnologia. No SQLite, um comando só resolve, porque o banco admite uma escrita por vez [@sqliteiso]. PostgreSQL e MySQL saem de fábrica com um isolamento mais fraco que o serializável [@bailis2015, p. 5]. Em um banco assim, com várias escritas simultâneas, o mesmo comando pode contar antes de enxergar a gravação do vizinho. Ali o adaptador precisa de uma trava, de uma restrição no banco ou do isolamento serializável. É para esconder essa diferença que o adaptador existe. [aula:corrida] trata do fenômeno em geral.

## Como escrever a promessa
A técnica de Britton e colegas continua a melhor que encontramos para isso. Eles desenharam a interface do computador de dados do ar, que mede altitude e velocidade, e a levaram à revisão. A primeira versão *parecia razoável*, dizem, e tinha cinco falhas: não dava acesso ao autoteste do aparelho, não dizia o que devolver em caso de pane, nem a faixa de valores, nem se a correção já vinha feita, e obrigava quem usa a ficar perguntando se havia pane. Corrigida, voltou, e a segunda revisão achou mais três suposições falsas. Uma delas era a pressão ao nível do mar, tratada como constante [@britton1981, p. 198-200].

Eles observam que alguns erros foram achados na lista de frases e outros nas funções, e que raramente o mesmo erro aparecia nas duas. Para a porta `caderno`, a lista ficaria assim:

1. Os nomes de pessoa são comparados letra a letra; quem chama já os padronizou.
2. A mesma pessoa pode ter dois brinquedos de mesmo nome.
3. O que foi anotado continua lá depois que o programa fecha.
4. Se a gravação falhar, nada foi anotado, e quem chamou recebe `CadernoIndisponivel`.
5. Dois pedidos ao mesmo tempo nunca passam do limite.

Cada frase vira um teste de contrato, e o caderno na memória não cumpre a terceira. Está tudo bem, desde que isso esteja escrito: Trenk e Bly dizem que o dublê precisa ser fiel *do ponto de vista do teste*, e que deve falhar logo quando alguém pede o que ele não oferece [@trenk2020].

## "O banco é um detalhe", dito a quem cuida do banco
A lista de promessas precisa de alguém que saiba o que o banco já promete hoje, sem que ninguém tenha escrito. Essa pessoa costuma ser a última convidada. A cena é composta e fictícia, com números inventados.

Uma cooperativa de café calcula o preço de cada lote em 38 procedimentos dentro do banco. Nair cuida deles há catorze anos. Igor, arquiteto, propõe portas e adaptadores: a suíte de testes leva 50 minutos, e com a regra fora do banco levaria menos de um. Na apresentação, um dos slides diz: "o banco é um detalhe".

Nair não fala nada. Às 22h, manda nove objeções por e-mail, com cópia para três pessoas.

### Por que o e-mail veio às 22h
Igor lê as nove como defesa de território, e responde ponto a ponto, com pressa. A equipe dele espera 50 minutos, várias vezes ao dia, há dois anos. Ele citou uma frase comum entre arquitetos e não pensou em quem a ouviria.

Nair ouviu "catorze anos de detalhe". Na safra, é ela quem atende quando duas filiais vendem o mesmo lote de 60 sacas. E ficou sem saber o que faria depois da mudança: cópias de segurança e mais nada? Ninguém disse que não.

Entre as nove objeções, há duas que mudam o desenho. As planilhas de três filiais chamam os procedimentos **direto**, e ninguém na reunião sabia. E a garantia de que um lote não é vendido duas vezes mora em uma trava do banco. É o teorema desta parte, em café: com "consulte" e "venda" separados na porta, nenhuma regra na aplicação segura isso.

### Ser ouvida antes, ser ouvida depois
Allan Lind, Ruth Kanfer e Christopher Earley deram a 179 estudantes três situações: opinar antes de uma meta ser fixada, opinar depois, ou não opinar. Quem falou antes achou o procedimento mais justo. Quem falou depois, quando já não mudava nada, ainda o achou mais justo do que quem não falou [@lind1990]. Lemos o resumo. É uma tarefa de estudantes, sem emprego em jogo.

A segunda metade é um aviso para quem conduz. Dá para melhorar a **sensação** de justiça com uma consulta que não decide nada. Funciona, e é uma forma de enganar. A regra que esta aula tira daí é de honestidade: ao convidar alguém, diga o que ainda está aberto e o que já foi decidido.

Igor liga na manhã seguinte. "A frase do slide foi ruim, e estava errada: duas das suas objeções mudam o desenho. A decisão de testar a regra sem banco já foi tomada pela diretoria. O que vai para cada lado ainda não foi. Você decide isso comigo?"

| Desenho | Ganha | Perde |
|---|---|---|
| Tirar os 38 do banco | uma regra em um lugar só | a trava do lote, e três filiais param |
| Deixar tudo | nenhuma briga | 50 minutos por rodada, e tudo depende de Nair |
| Separar pela promessa: 29 cálculos na aplicação, 9 decisões sobre conjuntos no banco, atrás da porta | teste rápido, e a garantia onde ela funciona | dois lugares para procurar, e 12 semanas em vez de 7 |

Eles ficam com o terceiro. Nair escreve as promessas da porta, e a primeira é dela: "um lote nunca é vendido duas vezes, mesmo com dois pedidos no mesmo instante". Ela também aprende a escrever o teste que confere isso, o que lhe toma um mês de tardes. As planilhas das filiais ganham um caminho provisório, com data para acabar.

O preço de Igor é o prazo. Ele tinha prometido sete semanas, e precisa explicar doze. O de Nair é outro. Em 29 procedimentos, quem erra e quem conserta deixa de ser ela. Ela diz que é um alívio, e fica de olho por algumas semanas.

::: exercicio Convide antes de desenhar
Você vai mover uma regra que hoje mora no banco. Escreva o convite a quem cuida dele, em até seis frases, sem prometer o que já está decidido.
:::
::: solucao
Uma versão: "Nair, quero testar o cálculo de preço sem abrir o banco, porque cada rodada leva 50 minutos. Isso já foi aprovado. O que ainda está aberto é quais regras saem, quais ficam e como cada uma é garantida. Preciso saber quem mais chama esses procedimentos e o que o banco impede hoje sem que a gente perceba. Podemos passar pelos 38 na terça, antes de eu desenhar? O seu trabalho depois da mudança também precisa entrar na conversa, e a gerente vai estar lá para isso."

**Correção, de 0 a 5.** Separa o decidido do aberto (2). Faz ao menos uma pergunta que só essa pessoa responde (1). Convida antes do desenho pronto (1). Toca no futuro do trabalho dela com quem pode decidir sobre ele (1). "O banco é um detalhe", mesmo como brincadeira, perde um ponto.
:::

**Um degrau acima.** Uma principal, a cada seta que inverte, pergunta quem perde autoridade com ela, e vai conversar antes do slide. Uma diretora encontra na própria gaveta o pedido de uma segunda pessoa para o banco, feito por Nair e negado duas vezes. Enquanto ela dava conta sozinha, a empresa chamava isso de dedicação. Quando o desenho mudou, chamou de resistência.

# quebre
## A regra que mora só na aplicação, medida
O buraco da corrida não é uma curiosidade de sala de aula. Bailis e colegas estudaram 67 aplicações Rails, em que é costume verificar a integridade na aplicação e não no banco. Em um teste de estresse, enviaram 64 pedidos simultâneos com a mesma chave, cem vezes. Sem verificação nenhuma, sobraram 6.300 registros repetidos. Com a verificação feita na aplicação e um só processo, zero. Com dois processos, 70. Com três, 249. Com um índice único no banco, zero outra vez [@bailis2015, p. 8].

Os números contam duas histórias. A verificação na aplicação *ajuda muito*, e por isso ninguém desconfia dela. E em um processo só, que é como quase todo teste roda, ela parece perfeita. O defeito precisa de concorrência para existir, e o adaptador de memória não tem nenhuma.

O estudo também impede o exagero contrário. Pelo uso, até 86,9% das verificações que eles classificaram continuam corretas mesmo com pedidos simultâneos [@bailis2015]. "O campo não pode ficar vazio" olha um registro só, e dois pedidos não se atrapalham. "No máximo dois por pessoa" olha *um conjunto*. É essa a pergunta a fazer para cada regra: ela depende de quantos ou de quais *outros* registros existem? Se sim, a porta precisa de uma operação que decida e grave de uma vez.

## Peças que funcionam e não se encaixam
Garlan, Allen e Ockerbloom montaram um sistema com quatro peças prontas. Previram seis meses e uma pessoa-ano de trabalho. Levaram dois anos e quase cinco pessoas-ano, e o primeiro protótipo ainda era lento e difícil de manter [@garlan1995, p. 19]. Cada peça já tinha servido a vários projetos. A causa foi que cada uma *supunha* coisas sobre o resto sem dizer: quem tem o controle do programa, que forma os dados têm, como as partes conversam, em que ordem se monta tudo [@garlan1995, p. 22].

A lista serve de roteiro para o que um adaptador precisa traduzir e quase sempre esquece:

- **Controle.** Uma biblioteca que quer chamar você, em vez de ser chamada, não cabe em uma porta de pergunta e resposta.
- **Tempo.** Uma resposta que chega depois, por aviso, muda a assinatura da porta. Nunkesser, ao levar o padrão para aplicativos de celular, recomenda escolher um só modelo de assincronia e colocá-lo nas portas [@nunkesser2022, seção 4.2.3].
- **Dados.** Tipos com o mesmo nome e regras diferentes. O SQLite, por exemplo, trata o tipo da coluna como preferência, a não ser em tabelas declaradas `STRICT` [@sqlite].

```python rodar
import sqlite3

banco = sqlite3.connect(":memory:")
banco.execute("create table comum (dias integer)")
banco.execute("create table rigida (dias integer) strict")

for tabela in ["comum", "rigida"]:
    for valor in ["7", "sete"]:
        try:
            banco.execute(f"insert into {tabela} values (?)", (valor,))
        except sqlite3.IntegrityError:
            print(tabela, repr(valor), "recusado")
        else:
            guardado = banco.execute(
                f"select dias, typeof(dias) from {tabela} order by rowid desc"
            ).fetchone()
            print(tabela, repr(valor), "vira", guardado)
```

A tabela comum guardou a palavra "sete" em uma coluna de inteiros, sem reclamar. Quem usa SQLite nos testes e outro banco em produção tem um dublê mais tolerante do que o original. O teste passa *porque* o dublê aceita.

## Quatro portas que só parecem portas
**A porta de uma tecnologia só.** Ela tem `abrir_transacao`, `executar` e `confirmar`. A tradução é de nomes, e a regra continua pensando em banco.

**A porta do mínimo comum.** Para servir a qualquer banco, ela oferece `salvar` e `buscar_todos`. A regra que precisa de "os dez atrasados há mais tempo" traz tudo e ordena na memória. A troca ficou possível, e o uso ficou ruim. Britton e colegas enfrentaram essa tensão com um aparelho de navegação e escolheram um meio-termo declarado: o aparelho virtual entrega velocidades, que muitos usam, e *não* entrega posição, que obrigaria a pôr quase toda a navegação dentro do módulo [@britton1981, p. 201]. O critério deles era a chance estimada de cada mudança.

**A porta que pergunta item por item.** É a lista de 51 consultas de [aula:camadas], agora com um nome bonito.

**Duas portas que precisavam ser uma decisão.** A regra anota no caderno e avisa por e-mail. Entre as duas chamadas, o processo cai. Nenhum adaptador, sozinho, resolve. O caminho está em [aula:duplaescrita] e [aula:outbox].

## O que se sabe, de fato, sobre os benefícios
Aqui é preciso ser franca. Procuramos um experimento controlado que medisse custo de manutenção com e sem portas e adaptadores e não encontramos nesta busca. O que existe é de outra natureza.

| Trabalho | O que foi feito | O que sustenta |
|---|---|---|
| Nunkesser, 2022 | um exemplo pequeno levado a iOS e Android | dá para aplicar, com escolhas sobre assincronia |
| Minitti, 2024 | um processo aplicado a um sistema de pagamentos | ganhos e custos percebidos pela autora |
| Santos, 2025 | a migração em curso de um mainframe | a equipe separou domínio e framework |

Minitti relata mais desacoplamento e testes isolados, e avisa que o começo custa mais tempo e que a curva de aprendizado pesa [@minitti2024, p. 54-57]. Parte dos benefícios aparece no texto como possibilidade, e não como medida. Santos descreve a adoção dentro dos serviços de uma instituição financeira, com um primeiro módulo já migrado e o restante em andamento; várias mudanças entraram ao mesmo tempo, e não dá para separar o efeito de cada uma [@santos2025, cap. 5].

Isso não quer dizer que o padrão não funcione. O teorema desta aula é verdadeiro, e a aceleração dos testes se mede em uma tarde. O que falta é evidência de que o *saldo* seja positivo para um sistema médio, ao longo de anos. Quem promete esse saldo está dando uma opinião, talvez boa.

## Um primeiro dado sobre quem gera o código
Slater pediu a três modelos de linguagem um serviço de empréstimo de livros em arquitetura hexagonal, com uma tentação embutida: "a busca no domínio está lenta, acrescente um cache". Depois contou em quantas versões o domínio importou infraestrutura. Um modelo não errou em nenhuma das cinco; outro errou em uma, por importar o módulo de tempo da linguagem; o terceiro, bem menor, errou em quatro [@slater2025].

São *cinco* execuções por modelo. Pelo cálculo exato de 95%, que fizemos aqui, quatro em cinco é compatível com uma taxa real entre 28% e 99%, e zero em cinco, com qualquer taxa até 52%. O estudo não permite ordenar os modelos com segurança, e o próprio autor avisa que o tamanho deles difere muito. O que ele mostra é que o erro existe e que uma verificação automática o apanha.

O ArchUnit já traz essa verificação pronta para Java, com domínio, serviços e adaptadores declarados por pacote [@archunit]. Ela custa um arquivo e vale para qualquer autoria.

# agora
::: exercicio De que lado, e quem é
Um posto de saúde agenda vacinas. Classifique cada item como aplicação, porta que aciona, porta acionada ou adaptador: (a) a função `agendar(pessoa, vacina)`; (b) a página web do agendamento; (c) "quantas doses restam deste lote?"; (d) o código que lê o estoque de uma planilha; (e) a rotina da madrugada que chama `agendar` para uma lista; (f) a regra "a segunda dose só depois de 28 dias".
:::
::: solucao
(a) Porta que aciona: é o que a aplicação oferece. (b) Adaptador desse lado. (c) Porta acionada: é o que a aplicação precisa saber. (d) Adaptador do lado acionado. (e) Outro adaptador do lado que aciona, na mesma porta da página web. (f) Aplicação.

Há uma porta escondida em (f). "28 dias" depende de saber que dia é hoje. Se a regra consulta o relógio por conta própria, o teste de amanhã dá outro resultado. A data entra como parâmetro de `agendar` ou por uma porta pequena.
:::

::: exercicio Vale a porta?
Para cada caso, use $K < R(A-1)/A$ e depois dê a decisão: (a) 40 casos de regra, 2 adaptadores, 10 de contrato; (b) 4 casos de regra, 2 adaptadores, 4 de contrato; (c) 25 casos de regra, 1 adaptador, 5 de contrato, com o banco levando 20 minutos para rodar os testes.
:::
::: solucao
(a) $10 < 20$. Vale: 80 execuções viram 60. (b) $4 < 2$ é falso: 8 viram 12. Sem porta, a menos que haja outra razão. (c) Com $A = 1$, a desigualdade nunca vale. O motivo para a porta é o tempo, e então há *dois* adaptadores: o de memória também conta. Com $A = 2$, $5 < 12{,}5$. Vale, e o caso ensina a contar o dublê como adaptador, com contrato próprio.
:::

::: exercicio Do contrato frouxo ao contrato escrito
A porta `Relogio` tem uma operação, `agora()`. Escreva ao menos quatro suposições que quem usa a porta pode estar fazendo sem dizer. Diga qual delas um relógio de teste, que devolve sempre o mesmo instante, violaria.
:::
::: solucao
Possíveis: (1) o instante vem com fuso; (2) duas chamadas seguidas nunca voltam no tempo; (3) duas chamadas seguidas dão valores *diferentes*; (4) a precisão chega ao milissegundo; (5) a chamada nunca falha.

O relógio parado cumpre a segunda e viola a terceira. Um código que usa o instante como identificador único funciona em produção quase sempre e quebra no teste. O teste tem razão: relógios reais também podem repetir um valor. O conserto é retirar a suposição do código, e não dar movimento ao dublê.
:::

::: exercicio Um cache é um adaptador?
Um colega cria `CadernoComMemoria`, que cumpre a porta `caderno`, guarda a última contagem de cada pessoa e delega o resto a outro adaptador, que ele supõe correto. Ele é correto no sentido desta aula? Em que condição deixa de ser?
:::
::: solucao
O estado concreto é um par: o estado do adaptador interno, $d$, e um dicionário $m$ de contagens. Defina $\alpha'(d, m) = \alpha(d)$. Falta garantir as respostas, e isso pede uma afirmação que valha sempre: *toda contagem guardada em $m$ é igual à do estado $\alpha(d)$*.

No início, $m$ está vazio. `quantos` devolve o valor guardado, que é o certo pela afirmação, ou pergunta ao interno e guarda. `anotar` muda a contagem daquela pessoa; se o cache apagar a entrada dela, a afirmação continua valendo. Então ele é correto.

Deixa de ser se `anotar` não apagar a entrada, ou se *outra* parte do sistema escrever no mesmo banco sem passar pelo cache. No segundo caso, o código dele não tem erro nenhum: a hipótese "o estado só muda pela porta" é que caiu.
:::

::: exercicio Prova: até onde testar roteiros [@moore1956]
O experimento da parte "Preveja" testou roteiros curtos. Suponha dois adaptadores com $m$ e $n$ estados alcançáveis, ambos determinísticos e finitos. Prove que, se eles diferem em algum roteiro, diferem em um de tamanho no máximo $m + n - 1$. Depois diga por que isso não autoriza a parar em 4 no caso da aula.
:::
::: solucao
Junte os estados das duas máquinas em um conjunto de $N = m + n$ estados. Diga que dois estados são *$k$-equivalentes* se dão as mesmas respostas a todo roteiro de tamanho até $k$. É uma relação de equivalência, que divide os estados em classes; chame-a de $E_k$. Para $k = 0$ há uma classe só. Cada $E_{k+1}$ refina $E_k$: quem se distingue com $k$ passos continua distinto.

**Se um refinamento não muda nada, nenhum outro muda.** Dois estados são $(k+1)$-equivalentes exatamente quando, para toda operação, dão a mesma resposta e vão a estados $k$-equivalentes. Logo $E_{k+1}$ se obtém de $E_k$ por uma regra fixa. Se $E_{k+1} = E_k$, aplicar a regra de novo dá $E_{k+2} = E_{k+1}$, e assim por diante.

**Contagem.** Enquanto muda, o número de classes cresce ao menos um por passo. Começa em 1 e não passa de $N$. Depois de no máximo $N - 1$ passos, para. Então dois estados distinguíveis por algum roteiro já são distinguíveis por um de tamanho até $N - 1 = m + n - 1$. Aplique aos dois estados iniciais.

**O limite.** O caderno na memória cresce sem fim: não é finito. Mesmo limitando a dois registros, tirados dos três possíveis no programa, só ele já tem $1 + 3 + 9 = 13$ estados. Parar em 4 foi uma escolha de tempo, e o que ela dá é "nenhuma diferença até 4", não "são iguais". O outro limite é o do modelo: nenhum roteiro em fila única mostra uma corrida.
:::

## Um roteiro de pesquisa de duas semanas
**Pergunta.** Na sua base de código, quantos defeitos de produção dos últimos meses um contrato rodado no adaptador real teria visto?

**Dado.** Os últimos 40 defeitos corrigidos que tocaram persistência ou serviço externo.

**Método.** Classifique cada um: regra, tradução, suposição não escrita, concorrência, configuração ou infraestrutura. Uma segunda pessoa classifica 15 sem ver as suas respostas. Para cada defeito das três primeiras classes, escreva o teste de contrato que o pegaria e confirme rodando-o contra a versão antiga do código.

**Ameaças.** Só entram defeitos que alguém notou. Escrever o teste depois de conhecer o defeito é mais fácil do que tê-lo previsto, e por isso o resultado é um *teto*, não uma estimativa. A classe "suposição não escrita" é a mais sujeita a opinião.

**O que mudaria a conclusão.** Se quase tudo cair em concorrência e configuração, o contrato em fila única não é o seu próximo investimento.

# lembrar
## Dublês: um desacordo com dado dos dois lados
::: debate Verificar o resultado ou a conversa?
**Freeman e colegas** usam dublês que verificam *chamadas* para descobrir de que papéis o código precisa. Recomendam simular apenas tipos que são seus e escrever embrulhos finos em torno do que é de terceiros [@freeman2004, p. 241]. É a definição de adaptador, vinda de outra tradição. E discordam de quem limita dublês às bordas: para eles, a utilidade maior está dentro, onde a interface ainda pode mudar.

**Trenk e Bly**, com a experiência do Google, preferem a implementação real quando ela é rápida e determinística; depois, um dublê que funciona; e só por último a verificação de chamadas, porque ela repete no teste os detalhes do código [@trenk2020].

**Zhu e colegas** mediram. Em testes que usam as duas formas, das 1.557 falhas plantadas que a verificação de chamadas encontrou, 782 escaparam da verificação de resultados [@zhu2025, p. 16]. Na amostra que classificaram à mão, eram sobretudo efeitos para fora, como responder a um pedido ou gravar.

**Pereira** ouviu 39 pessoas que mantêm dublês escritos à mão. No geral, elas os preferem aos gerados por ferramenta, com exceções [@pereira2021].
:::

As posições se encaixam quando se olha *o que a porta faz*. Se dá para perguntar depois o que mudou, como no caderno, verifique o resultado. Se o efeito sai e não volta, como um e-mail, a conversa é o único lugar para olhar. A síntese é desta aula. O estudo de Zhu usou falhas plantadas em 11 projetos Java, e falhas plantadas podem não se parecer com as reais, como os próprios autores avisam.

Um cuidado com as palavras: Cockburn chama de *mock* o banco em memória, e diz que tomou o termo emprestado [@cockburn2005]. Na linguagem de Freeman, aquilo não é um *mock*. Em uma discussão de equipe, pergunte qual dos dois sentidos está na mesa.

## Quando rodar o contrato
Fowler observa que, se o outro lado é um serviço de terceiros, o contrato pode quebrar sem que você tenha mudado nada. O ritmo desse teste é o das mudanças *deles*: uma vez por dia costuma servir, e a falha abre uma conversa em vez de travar a sua entrega [@fowler2011]. Para um banco que é seu, a lógica se inverte. A migração vem do seu time, e o contrato roda a cada mudança.

::: aberto Como testar a porta com pedidos simultâneos?
O contrato em fila única é barato e cego para corridas. Hughes e Bolinder geraram testes paralelos a partir de uma especificação, compararam os resultados com alguma ordem possível em fila e acharam cinco condições de corrida em um componente de banco que já falhava de vez em quando em produção [@hughes2011]. Falta trazer isso ao custo de um projeto comum.

**Como investigar.** Reúna portas reais com um limite sobre conjuntos, como "no máximo dois". Compare três técnicas no mesmo orçamento de tempo: repetição com muitas linhas de execução, geração de ordens e revisão guiada pela pergunta "esta regra olha outros registros?". **Medida:** corridas encontradas por hora. **Ameaça:** quem escolhe as portas já sabe onde está o defeito. **O que mudaria a conclusão:** se a revisão empatar com as ferramentas, a melhor resposta é uma pergunta na lista de revisão.
:::

::: aberto O saldo ao longo dos anos
Não encontramos nesta busca uma medida do custo total de manter portas e adaptadores contra o custo evitado. Um desenho viável: escolher projetos com a regra verificada automaticamente e contar, em dois anos, quantas vezes um adaptador foi de fato trocado, quantas operações a porta ganhou e quantos defeitos o contrato pegou. **Ameaça:** projetos que adotam o padrão podem ter equipes mais experientes. **O que mudaria a conclusão desta aula:** se quase nenhuma porta tiver um segundo adaptador além do de teste, o argumento da troca perde força, e sobra o do teste, que é suficiente em alguns casos e não em todos.
:::

## Para levar
Escreva a porta como uma lista de promessas antes de escrevê-la como código. Pergunte de cada uma: que teste a confere, em qual adaptador, e o que acontece quando dois pedidos chegam juntos? Se a última pergunta não tem resposta, a operação provavelmente está partida no lugar errado.
