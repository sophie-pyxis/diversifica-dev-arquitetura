# ideia
## Refazer sem mudar é uma afirmação que se pode testar
A frase "refiz e não mudei nada" tem uma parte escondida: nada *para quem*. O tempo de resposta mudou. O arquivo do banco mudou. O texto do erro interno talvez também. O projeto da aula promete algo mais estreito, e é essa promessa que vale escrever antes da primeira linha nova.

::: definicao Equivalência observável
Seja $O$ o conjunto de operações que um cliente pode pedir e $V$ o conjunto do que ele consegue ver em resposta. Duas implementações $A$ e $B$ são **equivalentes para** $(O, V)$ quando, partindo de estados iniciais correspondentes, toda sequência finita de operações de $O$ produz em $A$ e em $B$ as mesmas respostas de $V$, na mesma ordem.
:::

A definição tem três botões, e cada um muda o trabalho.

- **Quem é o cliente.** Para a regra `marcar_falta`, o cliente é a rota. Para a rota, é o painel. Dois adaptadores podem ser iguais para a regra e diferentes para quem lê o banco por fora, com um relatório antigo que ninguém lembrou de listar.
- **O que ele vê.** O status 404 entra. O texto da exceção em Python, não. O tempo entra se alguém espera por ele.
- **Sequências, e não chamadas soltas.** Um diário que responde certo a cada pedido isolado pode errar o terceiro pedido por causa do primeiro. A parte "Veja rodar" acha um caso assim.

O que ficar fora de $V$ está liberado para mudar. Escrever essa lista é metade da rede de proteção; a outra metade é o assunto de [aula:seguranca].

## Cinco pessoas em volta de uma mudança que ninguém deve notar
A escola Jatobá é a de [aula:projeto7], um ano depois. É fictícia, como as pessoas, e os números são inventados. Estamos em fevereiro, e o banco será trocado em julho. Você é a referência técnica de quatro sistemas e não chefia ninguém.

| Quem | O que faz | O que quer | O que teme |
|---|---|---|---|
| **Marina** | escreveu a API e cuida dela, 20 horas por semana | um banco novo que não a acorde | ouvir que o trabalho dela era o problema |
| **Cauê** | chegou há cinco meses, para dividir a API com ela | poder mexer sem pedir licença | quebrar a chamada na frente de todos |
| **Joana** | mantém o painel, em outro time | que nada mude sem aviso | repetir o painel vazio de que ainda se fala |
| **Otávio** | dirige a escola | saber em que o dinheiro foi gasto | pagar por algo que não consegue mostrar |
| **Selma** | coordena a secretaria | a chamada certa às 7h | ligar para uma família com notícia falsa |

Seu plano vai para o canal da equipe com o título "Refazer a API da turma". Marina responde em uma linha: "não sabia que estava tão ruim assim".

O título fala do código, e o código tem autora. Volte à definição: a mudança é invisível **para** o painel. Para Marina, some o arquivo que ela conhece de cor, inclusive no escuro. Você muda duas coisas naquele dia. O título passa a ser "Preparar a API para trocar de banco", que é o motivo verdadeiro. E a primeira conversa deixa de ser no canal: "o que essa rota aprendeu nestes dois anos que não está escrito em lugar nenhum?". Ela traz seis respostas. Uma delas, a gravação do total e do recibo juntos, volta em "Quebre de propósito" como o defeito que ninguém enxerga.

## Três trabalhos usam a mesma palavra
Equipes dizem "refazer" para coisas com riscos muito diferentes.

| Trabalho | O que fica igual | O que é novo | Prova que pede |
|---|---|---|---|
| Refatorar | comportamento e tecnologia | a forma do código | os testes que já existem, a cada passo |
| Trocar um adaptador | o que a porta promete | a tecnologia atrás dela | o mesmo contrato contra os dois |
| Reescrever | o que o negócio precisa, se alguém souber listar | quase tudo | comparação com o sistema antigo em uso real |

A confusão é medida. Em uma pesquisa com 328 profissionais da Microsoft, 46% definiram refatoração sem mencionar que o comportamento deveria ser preservado, e 78% a descreveram como mudança que melhora alguma qualidade, como a legibilidade ou o desempenho [@kim2012, p. 3]. Um dos participantes resume a prática: no papel o comportamento não muda, e na vida real a refatoração vem junto com função nova ou correção. Quando alguém da sua equipe diz "é só refatoração", a pergunta útil é qual linha da tabela descreve o plano.

O projeto da aula faz as duas primeiras, em ordem. Primeiro move a regra para fora da rota, sem trocar nada. Depois escreve o segundo adaptador. Quem faz as duas ao mesmo tempo perde a capacidade de dizer qual delas causou a diferença.

## De onde vem o teste que roda contra os dois
Alistair Cockburn já escrevia em 2005 que a aplicação deveria poder ser desenvolvida e testada longe dos bancos e dispositivos de verdade, com um banco falso em memória ocupando o lugar do real [@cockburn2005]. O desenho estava pronto. Faltava uma pergunta: quem garante que o falso se comporta como o verdadeiro? Três respostas apareceram, e não são a mesma.

| Autor | Quem é comparado | Quando roda | Se falhar |
|---|---|---|---|
| Fowler, 2011 | o dublê e um serviço externo | no ritmo das mudanças do serviço, por exemplo uma vez por dia | vira tarefa e conversa com o fornecedor, sem travar a entrega |
| Trenk e Bly, no livro do Google | o falso e a implementação real da mesma equipe | junto com os testes da casa | o falso está errado e deve ser corrigido |
| Bornholt e colegas, na Amazon | um modelo de referência e o sistema de armazenamento | dezenas de milhões de sequências sorteadas antes de cada implantação | ou o modelo ou o sistema está errado, e é preciso decidir |

Fowler trata do caso em que você não manda no outro lado: por isso a falha não pode parar a sua entrega [@fowler2011]. No livro de engenharia do Google, o falso precisa ter testes próprios, escritos contra a interface pública e executados nas duas implementações, porque sem eles o comportamento se afasta com o tempo [@trenk2020]. Já a equipe do ShardStore, parte do Amazon S3, inverteu a hierarquia: o modelo simples em memória é a *especificação*, e o sistema real é que precisa se conformar a ele [@bornholt2021, p. 2 e 6].

O projeto da aula está mais perto dos dois últimos: os dois adaptadores são seus. A falha trava a entrega.

## O modelo de referência é o seu adaptador na memória
O caso da Amazon merece uma parada, porque é o desenho desta aula em um sistema de mais de 40 mil linhas [@bornholt2021, p. 4]. O índice real é uma árvore em disco, com escrita concorrente e recuperação depois de queda. O modelo de referência do mesmo índice é um dicionário. Os modelos somam cerca de 1% do tamanho da implementação e servem duas vezes: como especificação, na comparação, e como dublê, nos testes de unidade das outras partes [@bornholt2021, p. 2].

O segundo uso sustenta o primeiro. Quem acrescenta uma função precisa atualizar o dicionário para que os próprios testes passem, e assim a especificação não envelhece em uma gaveta [@bornholt2021, p. 5]. Os autores contam 16 problemas barrados antes da produção, alguns de concorrência e de recuperação que os testes comuns não pegavam [@bornholt2021, p. 1]. O número vem da própria equipe, sem grupo de comparação. O que ele permite dizer é que o método achou defeitos reais, e não quantos outro método acharia.

A `DiarioNaMemoria` da aula tem o mesmo papel. Trate-a como o texto oficial do combinado, e não como um brinquedo para o teste ficar rápido.

# imagine
A companhia de teatro acerta no ponto central: o texto é um, os palcos são muitos, e o ensaio curto é o mesmo em todos. Acerta também ao ensaiar no palco pobre e no rico, e não só no novo.

Ela engana quando sugere que o ensaio cobre a peça. O ensaio curto percorre as cenas que alguém escolheu. Se ninguém pensou na cena em que falta luz, os dois palcos passam, e a diferença aparece na estreia. A parte "Preveja" mostra quantas cenas ficaram de fora do contrato da aula.

E ela esconde o texto errado. Se a peça tem uma fala trocada, ela sai trocada em todos os palcos, com aplauso do ensaio. Dois adaptadores que concordam provam concordância. A correção precisa de outra fonte: a regra da escola, uma pessoa, um documento.

# preveja
## Três testes passam por todas as linhas e deixam três defeitos vivos
O contrato do desafio tem três testes e executa cada linha da regra e do adaptador de SQLite. Parece completo. Uma forma de conferir é estragar o código de propósito, um pedaço por vez, e ver se algum teste reclama. Cada versão estragada se chama **mutante**. Se um teste falha, o mutante foi morto. Se todos passam, ele sobreviveu, e você acaba de achar uma mudança que o seu contrato não percebe.

Antes de rodar, faça a sua aposta: dos oito defeitos da lista `MUTANTES`, quantos os três testes pegam?

```python rodar
import sqlite3

REGRA = """
def marcar_falta(nome, chave, diario):
    recibo = diario.recibo(chave)
    if recibo is not None:
        return recibo
    total = diario.faltas(nome) + 1
    diario.gravar(nome, total, chave)
    return total
"""

ADAPTADOR = """
class Diario:
    def __init__(self, faltas):
        self.banco = sqlite3.connect(":memory:")
        self.banco.execute("CREATE TABLE aluna (nome, faltas)")
        self.banco.execute("CREATE TABLE recibo (chave, total)")
        self.banco.executemany("INSERT INTO aluna VALUES (?, ?)", faltas.items())
    def recibo(self, chave):
        linha = self.banco.execute("SELECT total FROM recibo WHERE chave = ?", (chave,)).fetchone()
        return linha[0] if linha else None
    def faltas(self, nome):
        linha = self.banco.execute("SELECT faltas FROM aluna WHERE nome = ?", (nome,)).fetchone()
        if linha is None:
            raise LookupError(nome)
        return linha[0]
    def gravar(self, nome, total, chave):
        with self.banco:
            self.banco.execute("UPDATE aluna SET faltas = ? WHERE nome = ?", (total, nome))
            self.banco.execute("INSERT INTO recibo VALUES (?, ?)", (chave, total))
"""

MUTANTES = {
    "regra: soma 2": ("faltas(nome) + 1", "faltas(nome) + 2"),
    "regra: ignora o recibo": ("is not None", "is None"),
    "regra: recibo 0 conta como vazio": ("recibo is not None", "recibo"),
    "banco: guarda total errado no recibo": ("(chave, total))", "(chave, total + 1))"),
    "banco: não guarda o recibo": ("INSERT INTO recibo VALUES (?, ?)", "SELECT ?, ?"),
    "banco: atualiza todas as alunas": (
        "SET faltas = ? WHERE nome = ?",
        "SET faltas = ? WHERE ? != ''",
    ),
    "banco: sem transação": ("with self.banco:", "if True:"),
    "banco: desconhecida vira zero": ("raise LookupError(nome)", "return 0"),
}


def repetida_conta_uma_vez(marcar, d):
    return marcar("Davi", "b-1", d) == marcar("Davi", "b-1", d) == 5


def chave_nova_soma(marcar, d):
    marcar("Davi", "b-1", d)
    return marcar("Davi", "b-2", d) == 6


def desconhecida_recusada(marcar, d):
    try:
        marcar("Zoe", "b-1", d)
    except LookupError:
        return d.recibo("b-1") is None
    return False


def outra_aluna_nao_muda(marcar, d):
    marcar("Davi", "b-1", d)
    return d.faltas("Lia") == 2


def passa(codigo, contrato):
    mundo = {"sqlite3": sqlite3}
    exec(codigo, mundo)
    try:
        return all(
            t(mundo["marcar_falta"], mundo["Diario"]({"Davi": 4, "Lia": 2})) for t in contrato
        )
    except Exception:
        return False


def sobreviventes(contrato):
    codigo = REGRA + ADAPTADOR
    assert passa(codigo, contrato)
    assert all(velho in codigo for velho, _ in MUTANTES.values())
    return [
        n for n, (velho, novo) in MUTANTES.items() if passa(codigo.replace(velho, novo), contrato)
    ]


tres = [repetida_conta_uma_vez, chave_nova_soma, desconhecida_recusada]
for contrato in [tres, tres + [outra_aluna_nao_muda]]:
    vivos = sobreviventes(contrato)
    print(len(contrato), "testes matam", len(MUTANTES) - len(vivos), "de", len(MUTANTES))
    for nome in vivos:
        print("   vivo:", nome)
```

Três escapam. Olhe para o do meio: um adaptador que grava o novo total em **todas as alunas** passa no contrato publicado no desafio desta aula. O motivo é que a turma do teste tem uma aluna só. Um quarto teste, com Lia ao lado de Davi, resolve. Ninguém acharia isso olhando a porcentagem de linhas cobertas, que já era 100%.

Os outros dois sobreviventes ensinam coisas diferentes.

- **"recibo 0 conta como vazio"** só faria diferença se existisse um recibo de valor zero. Como a regra sempre guarda o total depois de somar 1 a um número que não é negativo, esse recibo nunca nasce. Pela porta, o mutante é *equivalente* ao original, e nenhum teste do contrato pode matá-lo. Escrever um teste que grava um recibo zero à mão mataria o mutante e cobraria algo que o sistema não promete.
- **"sem transação"** é um defeito de verdade, invisível enquanto nada cai. A parte "Quebre de propósito" derruba a máquina no meio.

## O que se sabe sobre mutantes e defeitos reais
A técnica apoia-se em uma hipótese antiga: testes que percebem defeitos pequenos percebem também os grandes. Ela foi medida.

Just e colegas pegaram 357 defeitos reais, já corrigidos, de cinco programas Java com 321 mil linhas ao todo. Para 73% deles, o teste que revelava o defeito real também matava mutantes que os outros testes deixavam vivos [@just2014, p. 2]. A relação continuou depois de descontar a cobertura de linhas. Os 27% restantes se dividem: 10% pediriam operadores de mutação melhores e 17% não se parecem com nenhum mutante, quase sempre porque o conserto trocou o algoritmo ou apagou código [@just2014, p. 8].

Sete anos depois, no Google, Petrović e colegas repetiram a pergunta com 1.502 defeitos de prioridade alta. Em 1.043 deles, 70%, a mudança que introduziu o defeito teria mostrado um mutante vivo ligado a ele. Todas aquelas mudanças já estavam cobertas por testes [@petrovic2021, p. 8]. Dois contextos muito diferentes, Java aberto e uma empresa com quatro linguagens principais, chegaram a números vizinhos.

::: debate O número de mutantes mortos é uma nota?
Sobre a *ligação* entre mutantes e defeitos há acordo razoável. Sobre usar a porcentagem de mutantes mortos como nota, não. Parte dos estudos encontrou correlação forte com defeitos achados; outra parte viu a correlação quase sumir ao comparar conjuntos de testes do mesmo tamanho. Chen e colegas, em uma equipe com autores de estudos que pareciam se contradizer, reexaminaram a briga com 2.311 defeitos reais e atribuíram o conflito ao desenho dos experimentos: o tamanho do conjunto não é um fator externo a controlar, nem algo que se deva fixar à força [@chen2020, p. 1-2]. Na comparação deles, a melhor ordem foi primeiro cobrir as linhas e depois ir atrás dos mutantes vivos [@chen2020, p. 9].
Para o seu projeto, a consequência é prática. Leia o mutante vivo como uma pergunta sobre uma linha. Não prometa "80% de mutantes mortos" a ninguém.
:::

## Por que listar todos os mutantes cansa mais do que ajuda
Em um arquivo pequeno, oito mutantes escolhidos à mão são legíveis. Uma ferramenta gera centenas. No Google, as pessoas consideraram inúteis 85% dos primeiros mutantes mostrados, por exemplo os que mudavam a capacidade inicial de uma lista [@petrovic2021b, p. 2]. Matá-los exigiria testes que repetem a implementação, os mesmos que quebram na próxima refatoração.

A equipe inverteu a proporção: depois de seis anos de retorno de mais de 20 mil pessoas, 89% dos mutantes mostrados passaram a ser úteis [@petrovic2021b, p. 3]. As regras cabem em qualquer projeto: mutar só as linhas que a mudança tocou, no máximo um mutante por linha, e pular código em que ninguém escreveria teste, como mensagens de log. Um mutante por linha perde pouco, já que em mais de 90% das linhas ou todos os mutantes morriam ou todos sobreviviam [@petrovic2021, p. 10].

Para uma porta com três operações, comece pelas perguntas que geraram a lista da aula: e se a gravação atingir mais linhas do que devia? E se não atingir nenhuma? E se metade acontecer? E se o erro virar um valor?

## "Se nada muda, ninguém vai se incomodar"
Este palpite não aparece em teste nenhum, e falha com três pessoas na mesma semana.

**Joana** pergunta a data da troca. Você responde "não muda nada para você", e ela ouve a mesma frase de antes do painel vazio. O que a tranquiliza é a lista $V$, com as respostas que o painel lê, e o convite para acrescentar uma linha. Ela acrescenta duas.

**Marina** aceita depressa o teste de contrato e o segundo adaptador. Trava na hora de tirar o SQL da rota: "isso funciona". Markus Baer e Graham Brown observaram algo assim em experimentos com ideias. Quem sentia que a ideia era sua acolhia o que a ampliava e resistia ao que tirava um pedaço dela [@baer2012]. Vimos a nota da universidade, e não o artigo; o assunto volta em [aula:versaodesign]. A observação tem um uso honesto: diga cedo **o que vai sair**, para que ela discuta isso com você, em vez de descobrir na revisão. E ouça, porque a resistência traz informação. Marina aponta que o adaptador na memória será uma segunda coisa para cuidar em 20 horas por semana. Vocês cortam dele tudo o que o contrato não pede.

**Otávio** faz as contas. São 72 horas, seis semanas de Marina a 12 horas cada. "E o que eu vou ver de diferente no fim?" Nada. É a promessa do projeto.

Nelson Repenning e John Sterman estudaram por que melhorias que funcionam são abandonadas. Quem apaga incêndio aparece. Quem evitou o incêndio não tem o que mostrar, e a organização vai promovendo o primeiro tipo [@repenning2001, p. 81]. São casos de fábricas e de desenvolvimento de produtos, e o argumento vem de entrevistas e de um modelo. A cena de Otávio cabe nele sem forçar.

A resposta que serve a ele cabe em três frases: "Em julho o banco será trocado. Se trocarmos hoje, são quatro rotas abertas ao mesmo tempo, na semana dos boletins. Com o preparo, é uma configuração, com volta em minutos". Ele aceita e põe uma condição: poder parar depois de cada entrega. O aviso por idioma, que onze famílias pediram, fica para agosto. Otávio liga para elas. Foi ele quem escolheu.

# rodar
## A menor sequência que separa dois diários
Exemplos escolhidos à mão herdam os pontos cegos de quem os escolheu. O caminho oposto é percorrer **todas** as sequências curtas de pedidos, da menor para a maior, e comparar as respostas. A primeira diferença encontrada já é a mais curta possível.

O diário `Preguicoso` tem um defeito plausível: para economizar espaço, guarda só o último recibo.

```python rodar
from itertools import product


class Desconhecida(Exception):
    pass


class Memoria:
    def __init__(self):
        self.total, self.recibos = {"Davi": 4}, {}

    def recibo(self, chave):
        return self.recibos.get(chave)

    def faltas(self, nome):
        if nome not in self.total:
            raise Desconhecida
        return self.total[nome]

    def gravar(self, nome, total, chave):
        self.total[nome], self.recibos[chave] = total, total


class Preguicoso(Memoria):
    """Guarda o último recibo e esquece os anteriores."""

    def gravar(self, nome, total, chave):
        self.total[nome], self.recibos = total, {chave: total}


def marcar_falta(nome, chave, diario):
    recibo = diario.recibo(chave)
    if recibo is not None:
        return recibo
    total = diario.faltas(nome) + 1
    diario.gravar(nome, total, chave)
    return total


def respostas(Adaptador, pedidos):
    diario, saida = Adaptador(), []
    for nome, chave in pedidos:
        try:
            saida.append(marcar_falta(nome, chave, diario))
        except Desconhecida:
            saida.append("desconhecida")
    return saida


def procurar(limite):
    pedidos = list(product(["Davi", "Zoe"], ["b-1", "b-2"]))
    for tamanho in range(1, limite + 1):
        for vistas, seq in enumerate(product(pedidos, repeat=tamanho), 1):
            if respostas(Memoria, seq) != respostas(Preguicoso, seq):
                return seq, respostas(Memoria, seq), respostas(Preguicoso, seq)
        print(f"tamanho {tamanho}: {vistas} sequências, nenhuma diferença")


seq, certo, errado = procurar(5)
print("menor diferença:", *[f"{nome}/{chave}" for nome, chave in seq])
print("memória:   ", certo)
print("preguiçoso:", errado)
```

Um pedido repetido logo em seguida funciona. É o caso que todo mundo testa, inclusive o primeiro teste do contrato da aula. O defeito pede três passos: marcar, marcar outro, repetir o primeiro. A família de Davi teria perdido um dia por uma rede lenta.

O preço da busca completa cresce depressa. Com $k$ pedidos possíveis há $k^n$ sequências de tamanho $n$. Aqui $k = 4$, e o tamanho 3 custa 64. Com 10 pedidos possíveis e tamanho 8 seriam 100 milhões. Por isso as ferramentas de teste por propriedades *sorteiam* sequências longas e, quando uma falha, cortam pedaços dela até sobrar um caso pequeno. A equipe do ShardStore usa esse esquema, com sorteio inclinado para o que interessa, como pedir chaves que já foram gravadas [@bornholt2021, p. 6-7].

O sorteio também tem ponto cego, e o mesmo relato conta um. Um defeito no caminho de falta do cache passou porque os testes configuravam um cache enorme, que nunca faltava. A revisão humana o achou. Reduzido o cache, o teste automático passou a achar também [@bornholt2021, p. 11]. A lição para o seu contrato é usar limites pequenos no teste: turma de duas alunas, cache de uma posição, página de um item.

## Dez milhões de comparações iguais ainda deixam uma dúvida com tamanho
Em 2015, o GitHub trocou o código que junta dois ramos quando alguém aperta o botão de merge. É a troca de adaptador desta aula, em escala: a implementação antiga chamava um script do Git; a nova usava uma biblioteca, `libgit2`. As duas ganharam a mesma assinatura. Em produção, uma fração dos pedidos executava as duas, devolvia sempre a resposta antiga e registrava as diferenças [@marti2015]. O padrão tem aula própria, [aula:sombra]. Aqui interessa a conta.

Ao final, 24 horas com 100% dos pedidos, sem uma diferença, e dezenas de milhões de junções conferidas [@marti2015]. O que o silêncio prova?

::: teorema Teto para uma falha nunca vista
Se cada comparação falha de modo independente com probabilidade $p$ e $n$ comparações saíram iguais, então, com 95% de confiança, $p \le 1 - 0{,}05^{1/n}$, valor próximo de $3/n$ quando $n$ é grande.
:::

::: demonstracao
A chance de não ver falha em $n$ comparações é $(1-p)^n$. Os valores de $p$ que tornariam esse silêncio raro, com menos de 5% de chance, são os que satisfazem $(1-p)^n < 0{,}05$, isto é, $p > 1 - 0{,}05^{1/n}$. Eles são rejeitados; sobra o teto. Para a aproximação, $0{,}05^{1/n} = e^{\ln(0{,}05)/n} \approx 1 + \ln(0{,}05)/n$, e $-\ln(0{,}05) \approx 2{,}996$.
:::

```python rodar
import math


def teto(observacoes, confianca=0.95):
    return 1 - (1 - confianca) ** (1 / observacoes)


for n in [100, 10_000, 10_000_000]:
    p = teto(n)
    print(
        f"{n:>10,} comparações iguais: a taxa pode chegar a 1 em {1 / p:>9,.0f}".replace(",", ".")
    )


def chance_de_ver(taxa, observacoes):
    return 1 - (1 - taxa) ** observacoes


print(f"caso de 1 em 1 milhão, 1% de 5 milhões de pedidos: {chance_de_ver(1e-6, 50_000):.0%}")
print(f"o mesmo caso, com todos os pedidos: {chance_de_ver(1e-6, 5_000_000):.0%}")
```

Dez milhões de iguais ainda admitem um erro a cada 3,3 milhões de operações. Para um serviço com milhões de junções por dia, isso não é zero. E a conta supõe independência: dez milhões de pedidos parecidos valem bem menos do que parecem.

As duas últimas linhas explicam o aumento gradual da amostra. Com 1% dos pedidos, um caso de um em um milhão quase nunca aparece em 5 milhões. Com todos, quase sempre aparece. Foi com a amostra crescendo que o GitHub achou um arquivo com exatamente 768 conflitos. O script antigo devolvia a contagem como código de saída, o terminal guarda só o resto da divisão por 256, e 768 virava 0, ou seja, "sem conflitos" [@marti2015]. O defeito morava no código **antigo**.

## A troca de adaptador aumenta o número de dependências
Quem mede o projeto antes e depois pode ter uma surpresa desagradável. Veja quatro rotas que falavam com o banco e o mesmo sistema depois do trabalho.

```python rodar
def alcancados(setas, mudou):
    """Quem pode precisar mudar quando `mudou` muda, seguindo as dependências ao contrário."""
    achados, fila = set(), [mudou]
    while fila:
        alvo = fila.pop()
        novos = {quem for quem, usa in setas if usa == alvo} - achados
        achados |= novos
        fila += novos
    return achados


rotas = ["marcar", "consultar", "corrigir", "relatorio"]
antes = [(rota, "banco") for rota in rotas]
depois = [(rota, "nucleo") for rota in rotas]
depois += [("diario_sqlite", "nucleo"), ("diario_memoria", "nucleo"), ("diario_sqlite", "banco")]
depois += [("inicio", peca) for peca in ["diario_sqlite", *rotas]]

for nome, setas in {"antes": antes, "depois": depois}.items():
    print(
        nome,
        "| dependências:",
        len(setas),
        "| se o banco muda:",
        len(alcancados(setas, "banco")),
        "| se o núcleo muda:",
        len(alcancados(setas, "nucleo")),
    )
```

Contando setas, o projeto piorou: eram 4, são 12. Contando quem pode ser atingido por uma troca de banco, melhorou de 4 para 2, e os 2 são o adaptador e o ponto de montagem. Surgiu um custo novo: uma mudança no núcleo alcança tudo. O desenho não eliminou o risco. Ele o moveu do lugar que vai mudar no próximo semestre para o lugar que deveria mudar pouco.

A escolha da medida decide a conclusão, e deve ser feita antes do trabalho. Para esta decisão, a medida é "quantos arquivos a troca de banco toca". A teoria das medidas de alcance está em [aula:coesao]. O que interessa ao projeto é não trocar de régua depois de ver o resultado.

## O antes e depois mente quando você escolhe o pior módulo
Suponha que a equipe escolha os módulos com mais defeitos do ano, refaça todos, e no ano seguinte os defeitos caiam. A refatoração funcionou?

Parte da queda viria de qualquer jeito. Um módulo entra na lista dos piores por ser ruim **e** por ter tido um ano de azar. A ruindade fica; o azar não se repete. O fenômeno chama-se **regressão à média**. O estatístico Martin Bland dá um exemplo da medicina: em um ensaio australiano com pessoas escolhidas por ter pressão alta, o grupo que tomou placebo caiu de 100,4 para 93,9 mm Hg [@bland]. O programa inventa 200 módulos, separa os 40 piores e refaz metade, escolhida por sorteio. A outra metade fica na fila.

```python rodar
import random


def experimento(efeito, sorteio, modulos=200, piores=20):
    gravidade = [sorteio.gammavariate(4, 2) for _ in range(modulos)]

    def ano(fator):
        return [
            sum(sorteio.random() < g * fator[i] / 100 for _ in range(100))
            for i, g in enumerate(gravidade)
        ]

    antes = ano([1] * modulos)
    ordem = sorted(range(modulos), key=lambda i: -antes[i])[: piores * 2]
    sorteio.shuffle(ordem)
    mexidos, espera = ordem[:piores], ordem[piores:]
    depois = ano([1 - efeito if i in mexidos else 1 for i in range(modulos)])
    queda = lambda grupo: 1 - sum(depois[i] for i in grupo) / sum(antes[i] for i in grupo)
    return queda(mexidos), queda(espera)


def media(efeito, vezes=300):
    sorteio = random.Random(13)
    pares = [experimento(efeito, sorteio) for _ in range(vezes)]
    return [sum(coluna) / vezes for coluna in zip(*pares)]


for efeito in [0, 0.3]:
    mexidos, espera = media(efeito)
    print(
        f"efeito real {efeito:.0%}: refeitos caem {mexidos:.0%}, "
        f"os que ficaram na fila caem {espera:.0%}"
    )
```

```svg alt="Quatro barras. Sem efeito real, refeitos e fila caem 15% cada. Com efeito real de 30%, refeitos caem 41% e a fila cai 15%" legenda="Compare sempre a barra azul com a amarela ao lado. À esquerda elas empatam: a queda veio do acaso da escolha. À direita, a diferença entre as duas é o que o trabalho rendeu."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><rect x="60" y="149.0" width="54" height="51.0" fill="#6aaeff" fill-opacity=".85"/><text x="87" y="141.0" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">15%</text><rect x="126" y="149.0" width="54" height="51.0" fill="#facc15" fill-opacity=".85"/><text x="153" y="141.0" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">15%</text><text x="120" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">sem efeito real</text><rect x="230" y="60.6" width="54" height="139.4" fill="#6aaeff" fill-opacity=".85"/><text x="257" y="52.6" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">41%</text><rect x="296" y="149.0" width="54" height="51.0" fill="#facc15" fill-opacity=".85"/><text x="323" y="141.0" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">15%</text><text x="290" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">efeito real de 30%</text><path d="M46 30V200H388" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="60" y="28" width="12" height="12" fill="#6aaeff"/><text x="78" y="39" font-size="15" fill="#e6edf3" text-anchor="start">módulos refeitos</text><rect x="60" y="50" width="12" height="12" fill="#facc15"/><text x="78" y="61" font-size="15" fill="#e6edf3" text-anchor="start">módulos na fila</text><text x="217" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">queda de defeitos no ano seguinte</text></svg>
```

Com efeito zero, os módulos refeitos melhoram 15%. Os que ninguém tocou também. Só a comparação com a fila mostra quanto do ganho pertence ao trabalho. Nos dados com efeito real de 30%, quem olha só o antes e depois anuncia 41%.

O estudo da Microsoft sobre o Windows 7 tomou um cuidado desse tipo: comparou os binários mais refatorados com os mais modificados, e não com eles mesmos no passado apenas. Os refatorados reduziram os defeitos depois do lançamento 12,2% mais do que os outros [@kim2012, p. 2]. Mesmo assim os autores escrevem que se trata de correlação, com fatores que não controlaram, como a experiência de quem mexeu [@kim2012, p. 9].

No seu projeto, a fila é barata: se seis rotas precisam da mudança, sorteie a ordem e meça todas desde o começo.

# linhas
## Por que a rota não percebe a troca
As linhas 2, 5 e 6 da regra são os três lugares em que ela conversa com o diário. Se nesses três pontos os dois adaptadores responderem igual, a regra não tem por onde notar a diferença. A frase convence, mas esconde uma condição: "responder igual" precisa valer depois de *qualquer* história de gravações. A forma de provar isso sem percorrer todas as histórias é procurar uma **relação** entre os estados dos dois lados.

Para os diários da aula, a relação $R$ é: a memória $m$ e o banco $b$ estão relacionados quando, para todo nome e toda chave, o dicionário `_faltas` e a tabela `aluna` dizem o mesmo, e o dicionário `_recibos` e a tabela `recibo` também.

::: teorema A troca é invisível quando a relação se mantém
Sejam $A$ e $B$ dois adaptadores deterministas da mesma porta e $R$ uma relação entre os estados deles. Suponha que:
1. os estados iniciais estão em $R$;
2. se $(a, b) \in R$ e a mesma operação é pedida aos dois, as respostas são iguais e os novos estados estão em $R$.
Então qualquer cliente determinista que só converse com o adaptador pela porta recebe as mesmas respostas, faz as mesmas chamadas e produz o mesmo resultado com $A$ e com $B$.
:::

::: demonstracao
Por indução no número $n$ de chamadas que o cliente fez à porta. Afirmação: depois de $n$ chamadas, o cliente recebeu as mesmas $n$ respostas nos dois casos, e os estados dos adaptadores estão em $R$.
Para $n = 0$ não houve resposta e vale a condição 1.
Suponha a afirmação para $n$. O cliente é determinista e tudo o que ele viu foi igual, então ou ele termina com o mesmo resultado nos dois casos, ou faz a mesma próxima chamada. Pela condição 2, a resposta é igual e os estados continuam em $R$. A afirmação vale para $n + 1$.
:::

A técnica é clássica na teoria dos sistemas de estados. Para máquinas finitas e deterministas, existir uma relação assim equivale a produzir as mesmas saídas para toda sequência de entradas [@vaandrager2025, p. 25]. O ShardStore usa a versão testável: depois de cada operação, compara as respostas *e* confere se o conjunto de chaves e valores dos dois lados ainda coincide [@bornholt2021, p. 5].

```svg alt="Quadrado: memória e banco ligados pela relação R; a operação gravar leva cada um a um novo estado, e os novos estados também estão ligados por R; no centro, mesma resposta" legenda="Leia da esquerda para a direita. Se o quadrado fecha para cada operação da porta, ele fecha para qualquer sequência delas, e o cliente não tem como saber quem respondeu."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><rect x="18" y="48" width="148" height="50" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="92" y="78" font-size="16" fill="#e6edf3" text-anchor="middle">memória</text><rect x="18" y="168" width="148" height="50" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="92" y="198" font-size="16" fill="#e6edf3" text-anchor="middle">banco</text><path d="M92 98V168" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="104" y="138" font-size="18" fill="#facc15" text-anchor="start" font-weight="700">R</text><rect x="234" y="48" width="148" height="50" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="308" y="78" font-size="16" fill="#e6edf3" text-anchor="middle">memória nova</text><rect x="234" y="168" width="148" height="50" rx="9" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="308" y="198" font-size="16" fill="#e6edf3" text-anchor="middle">banco novo</text><path d="M308 98V168" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="320" y="138" font-size="18" fill="#facc15" text-anchor="start" font-weight="700">R</text><path d="M166 73L222 73" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#34d399" transform="translate(222 73) rotate(0)"/><path d="M166 193L222 193" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#c084fc" transform="translate(222 193) rotate(0)"/><text x="194" y="60" font-size="15" fill="#a9b7c6" text-anchor="middle">gravar</text><text x="194" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">gravar</text><text x="200" y="128" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">mesma</text><text x="200" y="148" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">resposta</text><text x="20" y="28" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">A relação R sobrevive a cada operação</text></svg>
```

A prova também diz onde procurar o defeito, porque cada hipótese pode falhar.

- **Estados iniciais.** A migração de dados é a condição 1. Um registro que não veio quebra a promessa antes do primeiro pedido.
- **Mesma resposta.** É o caso de Zoe na aula: `None` de um lado, exceção do outro. Exceção é resposta.
- **Novos estados em $R$.** O mutante que muda todas as alunas responde certo na hora e viola a relação. A falha só aparece quando alguém pergunta por Lia.
- **Só conversa pela porta.** Um relatório que lê a tabela direto não é um cliente deste teorema.
- **Determinista, uma chamada por vez.** Duas pessoas marcando falta ao mesmo tempo ficam fora da prova. Quem cuida delas é [aula:corrida].

## Duas máquinas pequenas se distinguem cedo
Se os estados são finitos, a prova pode ser trocada por uma busca com fim garantido. E há um limite para o tamanho da busca.

::: teorema Limite para a menor diferença
Sejam $A$ e $B$ máquinas deterministas com $n$ e $m$ estados e as mesmas entradas. Se alguma sequência de entradas produz saídas diferentes, então existe uma com no máximo $n + m - 1$ entradas.
:::

::: demonstracao
Junte os estados das duas em um só conjunto de $N = n + m$ estados. Escreva $s \sim_k t$ quando nenhuma sequência de até $k$ entradas distingue $s$ de $t$. A relação $\sim_0$ põe todos no mesmo grupo, e cada $\sim_{k+1}$ refina $\sim_k$: pode dividir grupos, nunca juntá-los.
Se em algum passo nada se divide, isto é, $\sim_{k+1}$ é igual a $\sim_k$, então nada se divide nunca mais. De fato, $s \sim_{k+2} t$ quer dizer que toda entrada dá a mesma saída nos dois e leva a estados relacionados por $\sim_{k+1}$, que é $\sim_k$; e isso é a definição de $s \sim_{k+1} t$.
Enquanto há divisão, o número de grupos cresce ao menos 1 por passo. Começa em 1 e não passa de $N$, então há no máximo $N - 1$ passos com divisão. Depois de $k = N - 1$ passos a relação já é a definitiva. Logo, dois estados que alguma sequência distingue são distinguidos por uma de tamanho até $N - 1 = n + m - 1$. Aplique aos dois estados iniciais.
:::

O programa percorre os pares de estados alcançáveis, em largura. As três primeiras comparações são filas com lugares limitados. As duas últimas comparam um serviço certo com outro que falha no quinto ou no quinquagésimo pedido.

```python rodar
from collections import deque


def menor_diferenca(a, b, entradas):
    """a e b: (estado inicial, função estado, entrada -> (estado, saída))."""
    inicio = (a[0], b[0])
    fila, vistos = deque([(inicio, ())]), {inicio}
    while fila:
        (ea, eb), caminho = fila.popleft()
        for x in entradas:
            (na, sa), (nb, sb) = a[1](ea, x), b[1](eb, x)
            if sa != sb:
                return caminho + (x,), len(vistos)
            if (na, nb) not in vistos:
                vistos.add((na, nb))
                fila.append(((na, nb), caminho + (x,)))
    return None, len(vistos)


def fila_com_limite(limite):
    def passo(estado, x):
        if x == "entra":
            return (estado + 1, "ok") if estado < limite else (estado, "cheia")
        return (estado - 1, "ok") if estado > 0 else (estado, "vazia")

    return 0, passo


print("limites 3 e 3:", menor_diferenca(fila_com_limite(3), fila_com_limite(3), ["entra", "sai"]))
for limite in [4, 6]:
    print(
        f"limites 3 e {limite}:",
        menor_diferenca(fila_com_limite(3), fila_com_limite(limite), ["entra", "sai"]),
    )


def contador_ruim(volta):
    def passo(estado, x):
        novo = (estado + 1) % volta
        return novo, "defeito" if novo == 0 else "ok"

    return 0, passo


certo = (0, lambda estado, x: (0, "ok"))
for volta in [5, 50]:
    caminho, pares = menor_diferenca(certo, contador_ruim(volta), ["pedido"])
    print(f"defeito escondido até o pedido {volta}: tamanho {len(caminho)}")
```

O caso dos 50 pedidos atinge o limite exato: 1 estado contra 50, e a menor diferença tem tamanho 50. O limite não pode ser melhorado.

A teoria traz uma má notícia. O teorema exige saber quantos estados a implementação tem, e um banco de verdade tem mais estados do que se conta. Sem essa informação, **nenhum** conjunto finito de testes prova equivalência: se o teste mais longo tem $L$ entradas, sempre existe uma implementação que se comporta bem até $L$ e falha depois [@vaandrager2025, p. 2]. Quem aceita supor no máximo $e$ estados a mais do que a especificação consegue um conjunto completo, e o tamanho dele cresce de forma exponencial em $e$ [@vaandrager2025, p. 1].

Um resultado de 2025 melhora o que se pode supor. Em vez de contar estados extras, supõe-se que todo estado da implementação é alcançado por um caminho conhecido seguido de até $k$ entradas quaisquer. Vaandrager e Melse provaram que dois métodos clássicos de gerar testes já são completos sob essa hipótese, que abrange muito mais defeitos, e que outros três métodos nem sempre são [@vaandrager2025, p. 1]. Traduzindo para a sua porta: leve o diário a cada situação que você sabe nomear (vazio, uma falta, chave repetida, duas alunas) e, a partir de cada uma, tente *tudo* em um ou dois passos. Rende mais do que uma sequência longa e bonita.

## A fronteira também é código, e pode ser testada
O contrato prova que os adaptadores se equivalem. Ele não impede que, na semana que vem, alguém escreva `import sqlite3` dentro do núcleo para resolver uma pressa. Para isso existe a **verificação de conformidade**: comparar a arquitetura que se combinou com a que o código mostra. O nome técnico da comparação tem três resultados possíveis [@passos2010, p. 3].

- **Convergência:** a dependência combinada existe.
- **Divergência:** existe uma dependência que ninguém combinou.
- **Ausência:** a dependência combinada não aparece.

A lição [aula:bordafina] mostra um teste que lê a estrutura de uma borda. Aqui o alvo é o projeto inteiro, com as quatro peças que a aula criou e dois defeitos plantados, mais um que o verificador não vê.

```python rodar
import ast

REGRAS = {
    "nucleo": {"dataclasses", "typing"},
    "memoria": {"nucleo"},
    "sqlite_diario": {"nucleo", "sqlite3"},
    "rotas": {"nucleo", "fastapi"},
}
EXIGE = {("sqlite_diario", "nucleo"), ("rotas", "nucleo")}

ARQUIVOS = {
    "nucleo": "from dataclasses import dataclass\nimport sqlite3\n",
    "memoria": "from nucleo import AlunaDesconhecida\n",
    "sqlite_diario": "import sqlite3\n",
    "rotas": "import fastapi\nimport nucleo\nbanco = __import__('sqlite3')\n",
}


def importa(codigo):
    for no in ast.walk(ast.parse(codigo)):
        if isinstance(no, ast.Import):
            yield from (nome.name.split(".")[0] for nome in no.names)
        elif isinstance(no, ast.ImportFrom):
            yield no.module.split(".")[0]


vistos = {(quem, alvo) for quem, codigo in ARQUIVOS.items() for alvo in importa(codigo)}
for quem, alvo in sorted(vistos):
    if alvo not in REGRAS[quem]:
        print("divergência:", quem, "->", alvo)
for quem, alvo in sorted(EXIGE - vistos):
    print("ausência:   ", quem, "->", alvo)
```

A divergência é o caso conhecido. A ausência é mais sutil e igualmente útil: o diário de SQLite não importa nada do núcleo, então não pode estar lançando `AlunaDesconhecida`. O verificador achou, sem executar nada, uma pista do defeito de Zoe.

O terceiro defeito passou. `rotas` abre o banco com `__import__('sqlite3')`, e a análise só lê comandos `import`. O estudo comparativo de Passos e colegas avisa disso: técnicas estáticas deixam escapar o que não foi escrito nas regras e não controlam dependências criadas em tempo de execução [@passos2010, p. 7-8]. Em linguagens como Python o problema cresce. A dissertação de Sergio Miranda Júnior, na UFMG, atacou o caso de Ruby com uma ferramenta que tenta adivinhar os tipos. Em três sistemas reais, ela achou 48 violações que os próprios arquitetos desconheciam; a adivinhação de tipos, sozinha, recuperou em média 44% do que a execução do programa revelava [@miranda2017].

Há duas formas de obter a regra. Ou alguém a escreve, como em `REGRAS`, ou ela é inferida do histórico. A tese de Cristiano Maffort, também na UFMG, seguiu o segundo caminho e encontrou centenas de violações em sistemas de grande porte, com precisão entre 51,2% e 62,7% nos quatro sistemas avaliados com as heurísticas [@maffort2014]. Quase metade dos avisos, portanto, era falsa. Para um projeto de quatro peças, escreva a regra: são seis linhas.

## O conserto que volta
Uma regra verificada uma vez vale pouco. João Brunet Monteiro, em tese na UFCG, acompanhou violações em quatro sistemas abertos, versão a versão. Parte das que tinham sido consertadas reapareceu: 11% no ArgoUML, 20% no Lucene, 23% no SweetHome3D e 94% no Ant, neste último por causa de uma reversão de versão [@monteiro2014, p. 43]. Os consertos também se concentravam em poucas classes, que recebiam objetos do sistema inteiro [@monteiro2014, p. 42].

Isso muda o lugar da verificação. Ela não é a festa de encerramento da refatoração. É um teste que roda a cada envio, ao lado dos outros, e que alguém precisa alterar de propósito quando a exceção for legítima. A exceção tem forma própria em [aula:dividaregistro].

## Você escreve em quatro dias; Cauê, em nove
A regra tem sete linhas e o adaptador, umas vinte. Você já fez isso antes. Escrever tudo sozinha, em quatro dias, é a proposta mais eficiente da mesa, e deixaria a escola com uma API que duas pessoas mantêm e só você entende.

Erik Arisholm e colegas contrataram 295 consultores por um dia e compararam pessoas sozinhas e em duplas, nas mesmas mudanças. Em média, as duplas não acertaram mais, e gastaram 84% mais esforço para chegar a soluções corretas. No sistema mais complexo, a parcela de soluções corretas foi 48% maior, e o ganho ficou principalmente com quem estava começando [@arisholm2007]. Lemos o resumo. O estudo mediu um dia de trabalho, e não o que cada pessoa ainda sabia fazer meses depois, que é a aposta aqui. Ele desmente quem diz que trabalhar em dupla sai de graça.

Vocês combinam assim: **quem vai manter digita**. Cauê escreve, Marina ao lado, e você faz perguntas. São nove dias. No segundo, ele chama a porta de `caderno`, e você teria chamado de `diario`. O nome é bom, só não é o seu. Você fica quieta. No quarto, ele grava o total e o recibo em dois comandos separados. Aí você não fica quieta, e também não pega o teclado: "o que acontece se faltar luz entre estas duas linhas?". Marina responde antes dele, com a história de uma noite de junho.

A diferença entre os dois dias é a mesma de uma boa revisão: o que é gosto passa, e o que é promessa para. Os cinco dias a mais são o preço de não virar indispensável. Se o banco trocasse na semana que vem, a escolha seria outra, e o certo seria dizer isso a Cauê, em vez de tirar dele o trabalho em silêncio.

# quebre
## Dois adaptadores iguais e errados
A explicação do desafio avisa que Zoe, com a chave que Davi usou, recebe o recibo dele. Veja o que isso faz com a sua prova.

```python rodar
def marcar_falta(nome, chave, diario):
    recibo = diario["recibos"].get(chave)
    if recibo is not None:
        return recibo
    diario["faltas"][nome] += 1
    diario["recibos"][chave] = diario["faltas"][nome]
    return diario["faltas"][nome]


diario = {"faltas": {"Davi": 4, "Zoe": 0}, "recibos": {}}
print("Davi:", marcar_falta("Davi", "b-1", diario))
print("Zoe: ", marcar_falta("Zoe", "b-1", diario))
print("no diário, Zoe tem", diario["faltas"]["Zoe"])
```

Rode o contrato, a busca em todas as sequências ou a comparação em produção: tudo passa. Os dois adaptadores fazem a mesma coisa, porque o erro mora na regra. A escola responde "5 faltas" para uma aluna que não tem nenhuma, e não registra a dela.

Comparar implementações responde "mudou?". A pergunta "está certo?" precisa de uma fonte de fora. O GitHub viveu os dois lados: das diferenças que a comparação acusou, duas eram defeitos antigos do Git, que ninguém havia notado em anos, e uma era um passo que faltava na biblioteca nova [@marti2015]. Se as duas implementações tivessem o mesmo defeito, o gráfico estaria limpo.

Uma defesa barata é escrever no contrato propriedades que não citam nenhuma implementação. Para o diário: *a resposta dada a uma aluna nunca depende dos pedidos de outra*. Zoe sozinha recebe 1; Zoe depois de Davi, com a mesma chave, deveria receber 1 ou uma recusa. A propriedade falha nos dois adaptadores, e aponta para a regra.

## Marina já sabia
Cauê escreve a propriedade no contrato, roda, e ela falha nos dois adaptadores. Marina fica calada durante a chamada. Uma hora depois, manda uma mensagem só para você: "eu vi isso em outubro. Achei que quase nunca acontecia. Depois ficou tarde para contar".

Antes de responder, veja o que levou a isso. Em outubro ela cuidava sozinha da API, e a última falha que contou em reunião virou o assunto da semana. Repenning e Sterman ouviram, em uma das empresas, o lema de uma equipe: nunca revele um problema antes de ter também a solução [@repenning2001, p. 80]. Marina seguiu essa regra sem que ninguém a tivesse escrito.

Há três respostas ruins à mão. Ralhar ensina que contar custa mais do que calar. Dizer "imagina, acontece" apaga o fato de que uma aluna pode ter tido falta não registrada. E contar a Otávio sem ela transforma uma confissão em denúncia.

Uma resposta possível: "Obrigada por contar. Precisamos saber hoje se alguém foi afetado, e Otávio precisa ouvir ainda hoje. Prefere contar você, comigo junto, ou prefere que eu conte e diga que foi você quem achou? As duas coisas são verdade".

A consulta mostra três recibos usados por duas alunas. São três faltas que ninguém marcou, e uma delas é de uma tarde em que a família não foi avisada. Selma liga para as três. Otávio fica irritado, e tem razão para isso. Marina conta sozinha, e ele pergunta por que só agora. Ela diz.

A parte técnica também muda. Corrigir a regra é **mudar o que a API responde**, e o projeto prometeu não mudar. Vocês não aproveitam a obra para esconder o conserto dentro dela. Ele vai ao ar antes, sozinho, com a data anotada e com Joana avisada. Só depois as fotografias da entrega 1 são refeitas.

## A queda que nenhum teste de respostas vê
O mutante "sem transação" sobreviveu a todos os testes. O programa agora derruba a máquina entre as duas gravações e deixa o cliente repetir o pedido, como a chave de repetição manda fazer.

```python rodar
import sqlite3


class Diario:
    def __init__(self, junto):
        self.junto = junto
        self.banco = sqlite3.connect(":memory:", isolation_level=None)
        self.banco.execute("CREATE TABLE aluna (nome PRIMARY KEY, faltas)")
        self.banco.execute("CREATE TABLE recibo (chave PRIMARY KEY, total)")
        self.banco.execute("INSERT INTO aluna VALUES ('Davi', 4)")

    def recibo(self, chave):
        linha = self.banco.execute("SELECT total FROM recibo WHERE chave = ?", (chave,)).fetchone()
        return linha and linha[0]

    def faltas(self, nome):
        return self.banco.execute("SELECT faltas FROM aluna WHERE nome = ?", (nome,)).fetchone()[0]

    def gravar(self, nome, total, chave, cair):
        if self.junto:
            self.banco.execute("BEGIN")
        try:
            self.banco.execute("UPDATE aluna SET faltas = ? WHERE nome = ?", (total, nome))
            if cair:
                raise ConnectionError("a máquina caiu aqui")
            self.banco.execute("INSERT INTO recibo VALUES (?, ?)", (chave, total))
            if self.junto:
                self.banco.execute("COMMIT")
        except ConnectionError:
            if self.junto:
                self.banco.execute("ROLLBACK")
            raise


def marcar_falta(nome, chave, diario, cair=False):
    recibo = diario.recibo(chave)
    if recibo is not None:
        return recibo
    total = diario.faltas(nome) + 1
    diario.gravar(nome, total, chave, cair)
    return total


for junto in [True, False]:
    sem_queda = [marcar_falta("Davi", "b-1", d) for d in [Diario(junto)] for _ in range(2)]
    d = Diario(junto)
    try:
        marcar_falta("Davi", "b-1", d, cair=True)
    except ConnectionError:
        pass
    print(
        "com transação" if junto else "sem transação",
        "| sem queda:",
        sem_queda,
        "| depois da queda e da repetição:",
        marcar_falta("Davi", "b-1", d),
    )
```

Sem queda, os dois são idênticos. Com queda, a versão sem transação conta a falta duas vezes, e a promessa da chave de repetição se desfaz justamente no caso para o qual ela foi inventada. A queda precisa virar uma operação do contrato, ou o contrato não fala dela.

O adaptador na memória também mente aqui, de outro jeito. Quando o processo cai, ele perde tudo, e um teste contra ele nunca pode acusar meia gravação. A equipe do ShardStore precisou ampliar o modelo de referência para dizer *quais* dados podem se perder em uma queda, e verificar então uma equivalência mais fraca [@bornholt2021, p. 5]. Fidelidade perfeita não é a meta. A meta é ter escrito onde ela termina.

## Dublês que ninguém compara
Muita equipe nem chega ao contrato. Um estudo com quatro sistemas e 105 profissionais mostrou que bancos e serviços de rede são o que mais se substitui por dublês, e que a dificuldade mais citada é justamente manter o dublê compatível com o original [@spadini2017, p. 1 e 6].

A pressão cresceu com os agentes que escrevem código. Hora e Robbes analisaram mais de 1,2 milhão de commits de 2025 em 2.168 repositórios. Entre os commits de teste, 36% dos feitos por agentes acrescentavam dublês, contra 26% dos demais [@hora2026, p. 2]. Os agentes ficaram quase sempre em um só tipo de dublê, o *mock* (95%), enquanto os demais também recorriam bastante a falsos que funcionam (57%), como a `DiarioNaMemoria` [@hora2026, p. 2]. O estudo conta dublês e não mede defeitos que escaparam. A inferência desta aula é que o teste de contrato ficou mais importante, porque o dublê ficou mais barato de criar do que de conferir.

## Às 6h52, a cozinha não tem o número
Na quinta entrega, vocês mudam o arquivo do SQLite de pasta, e só a porta sabe o endereço novo. É um teste: se mais ninguém o usa, nada acontece. Às 6h52, Selma liga: a cozinha não sabe quantos almoços fazer.

Nestor, da secretaria, tem uma planilha que abre aquele arquivo todos os dias às 6h40, conta as presenças da véspera e imprime a previsão. Funciona há dois anos. Naquele dia, cozinharam pela lista antiga e sobraram 38 refeições.

A sua lista $V$ tinha a rota, o painel e os testes. Foi feita lendo código, e a planilha de Nestor não está no código. "Ninguém perguntou", diz ele, e é verdade. Você perguntou à equipe quem *chama* a API. Ele não chama nada. Ele lê.

A primeira frase que vem à cabeça é "ele não deveria ter acesso". Também é verdade: ali há nomes de alunos, e a porta foi feita para que isso não acontecesse. Só que a planilha existe porque, dois anos atrás, a cozinha precisava de um número e a API não tinha como dá-lo.

| Saída | A favor | O que custa |
|---|---|---|
| fechar o arquivo hoje | protege os dados das alunas | a cozinha erra até alguém fazer outra coisa |
| manter o arquivo, copiado do banco novo | ninguém percebe a troca | o banco antigo nunca morre, e os nomes continuam expostos |
| nova operação na porta, `presentes(dia)`, que devolve só a contagem | Nestor recebe menos dados e a mesma resposta | uma semana de atraso, e mais uma linha no contrato |

Vocês ficam com a terceira. O arquivo volta por dez dias, só para leitura, com data para sumir combinada com Nestor. Ele testa o número novo contra o antigo todas as manhãs, e acha uma diferença: a API contava quem tinha saído mais cedo.

A regra que sobra vale para qualquer troca: **o código mostra quem chama; só as pessoas mostram quem lê.** Antes da próxima, vá à secretaria às 6h30 e pergunte o que cada uma abre primeiro.

## O que as grandes trocas permitem concluir
Os casos abaixo aparecem muito em apresentações. A última coluna é a que costuma sumir.

| Caso | O que foi feito | Resultado relatado | O que enfraquece |
|---|---|---|---|
| Windows 7, 2012 | equipe dedicada refatorou binários do sistema | defeitos caíram 12,2% mais que nos outros binários modificados | correlação, uma empresa |
| Brightsquid, 2018 | refatoração guiada por análise de dependências | linhas por correção de 102 para 34 | código cortado junto com funções |
| GitHub, 2015 | troca de uma peça com comparação em produção | cerca de 5 dias de trabalho parcial | relato da própria equipe |
| Dropbox, 2020 | motor de sincronização reescrito do zero | novo motor entregue a todas as pessoas | relato da própria equipe, custo não informado |
| Google, 2025 | 39 migrações assistidas por modelo de linguagem | metade do tempo, na estimativa de quem fez | três pessoas, sem cronômetro |

O caso da Brightsquid mostra como ler a coluna. É um dos poucos com medidas antes e depois de uma refatoração grande, em uma empresa de comunicação em saúde [@nayebi2018, p. 1]. A refatoração gerou 106 pedidos de mudança e 563,8 horas de trabalho [@nayebi2018, p. 6]. O tempo médio de correção caiu de 10,74 para 7,31 dias, e o código alterado por defeito, de 102 para 33,9 linhas [@nayebi2018, p. 6].

Agora o outro lado, que os autores também publicam. O número de arquivos caiu de 1.713 para 711, porque funções e tabelas foram aposentadas por decisão de negócio [@nayebi2018, p. 6-7]. Um sistema com 58% menos arquivos teria mudanças menores de qualquer forma. E os defeitos abertos subiram de 157 para 310, que a equipe atribui à quantidade de função nova [@nayebi2018, p. 6-7]. Os autores dizem com todas as letras que não afirmam causa [@nayebi2018, p. 8]. O caso sustenta "refatorar e podar coincidiram com correções mais baratas". Não sustenta "refatorar reduz defeitos".

A dissertação de Andrei Akaikine, no MIT, tentou uma medida mais direta: acompanhou o esforço de engenheiros em correções em duas versões de um produto maduro que passou por um grande redesenho, e usou a diferença para argumentar o retorno econômico do investimento [@akaikine2010].

## Quando reescrever é a resposta
A equipe do Dropbox reescreveu, e publicou a lista de perguntas que fez antes. As primeiras são sobre *não* reescrever: já tentou refatorar em módulos? Já otimizou os pontos quentes? Consegue entregar valor no caminho? Código feio, sozinho, não foi considerado motivo [@jayakar2020]. O que decidiu foi o modelo de dados. O motor antigo aceitava estados demais para que alguém conseguisse testá-los [@goldberg2020], e refatorar, sozinho, não troca o modelo de dados [@jayakar2020].

A lista tem outra pergunta que cabe em uma conta: você aceita entregar menos função enquanto isso? Cada mudança no sistema antigo empurrava a linha de chegada do novo [@jayakar2020]. Seja $B$ o número de regras do sistema antigo, $v$ quantas a equipe refaz por mês e $g$ quantas o antigo ganha por mês. O novo alcança o antigo em

$$ T = \frac{B}{v - g}, \qquad v > g $$

```python rodar
import math


def meses_ate_alcancar(tamanho, entrega, crescimento):
    if entrega <= crescimento:
        return math.inf
    return tamanho / (entrega - crescimento)


for crescimento in [0, 2, 4, 6, 8]:
    meses = meses_ate_alcancar(120, 8, crescimento)
    prazo = f"{meses:.0f} meses" if meses < math.inf else "nunca alcança"
    print(f"sistema antigo ganha {crescimento} regras por mês: {prazo}")
```

```svg alt="Gráfico de linhas. O sistema novo sobe 8 regras por mês e encontra o antigo parado em 15 meses; se o antigo ganha 4 por mês, o encontro ocorre em 30 meses" legenda="Siga a linha azul até cruzar cada uma das outras. A equipe trabalha no mesmo ritmo nos dois casos. O que dobra o prazo é o alvo que anda."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M52 30V212H388" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M52.0 212.0L234 38" stroke="#6aaeff" stroke-width="3"/><path d="M52.0 138L374 138" stroke="#34d399" stroke-width="3" stroke-dasharray="8 5"/><circle cx="130" cy="138" r="6" fill="#34d399"/><path d="M130 146V212" stroke="#34d399" stroke-width="1.5" stroke-dasharray="3 4"/><text x="130" y="230" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">15</text><path d="M52.0 138L260 38" stroke="#facc15" stroke-width="3" stroke-dasharray="none"/><circle cx="208" cy="63" r="6" fill="#facc15"/><path d="M208 71V212" stroke="#facc15" stroke-width="1.5" stroke-dasharray="3 4"/><text x="208" y="230" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">30</text><text x="376" y="157.6" font-size="15" fill="#34d399" text-anchor="end">antigo parado</text><text x="388" y="104" font-size="15" fill="#facc15" text-anchor="end">antigo ganha 4 por mês</text><text x="66" y="50" font-size="15" fill="#6aaeff" text-anchor="start">sistema novo:</text><text x="66" y="70" font-size="15" fill="#6aaeff" text-anchor="start">8 por mês</text><text x="220" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">meses de trabalho</text></svg>
```

Os números são inventados; o formato da curva não. Com o antigo parado, 15 meses. Com 6 regras novas por mês, 60. Quando as duas velocidades se igualam, o projeto não termina, e nada no dia a dia da equipe avisa, porque ela continua entregando 8 regras por mês. O atraso de reescritas costuma ser contado como falta de disciplina. Esta conta sugere outra causa, que se pode verificar no primeiro mês: meça $g$.

E o benefício? Khadka e colegas voltaram a cinco modernizações já concluídas para conferir se os objetivos de negócio tinham sido atingidos. Em todos os casos foram, ao menos em parte, com ganhos que ninguém planejou e também alguns efeitos prejudiciais [@khadka2015]. São cinco projetos que *terminaram*. Os que foram cancelados não têm "depois" para visitar, e a amostra não os representa. A troca de um sistema inteiro em uma data é assunto de [aula:bigbang].

## Quando a máquina escreve o adaptador
Trocar chamadas repetidas em centenas de arquivos é o trabalho que os modelos de linguagem prometem encurtar. No Google, três pessoas fizeram 39 migrações de identificadores em um ano: 595 mudanças, 74,45% delas com código gerado pelo modelo, 69,46% das edições feitas por ele [@ziftci2025, p. 1]. A economia de 50% no tempo é estimativa das próprias pessoas, e o artigo avisa que não houve medição nem grupo de comparação [@ziftci2025, p. 9].

Para esta aula, repare no que não mudou. O modelo gera a peça nova, e a prova de que ela cabe no lugar da velha continua sendo o contrato, a compilação, os testes e a revisão. Sem contrato, gerar o adaptador mais depressa só antecipa a surpresa.

# agora
## O projeto em seis entregas, cada uma com volta
A solução da aula mostra o ponto de chegada. O caminho até ele, em um sistema que o painel usa todo dia, cabe em entregas pequenas. Cada linha da tabela vai ao ar sozinha.

| Entrega | O que muda | Prova antes de seguir | Como voltar |
|---|---|---|---|
| 1. Fotografar | nada; só testes sobre a API atual | os testes passam no código atual | apagar os testes |
| 2. Extrair a regra | `marcar_falta` sai da rota, ainda com o SQL antigo por trás | as respostas fotografadas não mudaram | desfazer a entrega |
| 3. Criar a porta | o SQL que já existia vira o primeiro adaptador | o contrato passa nele | desfazer a entrega |
| 4. Escrever o contrato inteiro | entram Zoe, a segunda aluna, a queda e a chave repetida por outra pessoa | os mutantes escolhidos morrem | nada foi ao ar |
| 5. Segundo adaptador | existe, sem responder a ninguém | contrato, sequências curtas e comparação com pedidos reais | desligar a comparação |
| 6. Trocar quem responde | uma configuração | nenhuma diferença sem explicação no período combinado | voltar a configuração |

Dois detalhes da ordem importam. O contrato completo vem *depois* de o adaptador antigo existir, porque é nele que se descobre o que o sistema faz hoje, inclusive o que ninguém decidiu. E a entrega 6 só tem volta barata enquanto os dois bancos recebem as gravações. Quando o antigo para de receber, voltar significa trazer os dados de volta, e isso é outro projeto, tratado em [aula:fonteverdade].

## As mesmas seis entregas, na agenda de cada um
A tabela acima diz como provar e como voltar. Esta diz quem decide seguir, quem trabalha e o que cada entrega pede de alguém.

| Entrega | Quem digita | Quem diz "pode seguir" | O que se pede a uma pessoa |
|---|---|---|---|
| 1. Fotografar | Cauê | Joana, dona das respostas que o painel lê | que ela leia a lista e aponte o que falta |
| 2. Extrair a regra | Marina | Marina | que ela tire do lugar o próprio SQL |
| 3. Criar a porta | Cauê, com Marina ao lado | Marina | que você não corrija o nome |
| 4. Contrato inteiro | Cauê | Selma, que conhece os casos estranhos da chamada | que conte os casos que ninguém gosta de contar |
| 5. Segundo adaptador | Marina | você | que se vá perguntar a quem lê, e não só a quem chama |
| 6. Trocar quem responde | Cauê | Otávio, que aceita o risco daquela manhã | que esteja acordado às 6h30 |

Note a segunda linha. Marina podia ter sido poupada de desmontar o que escreveu, e pediu para fazê-lo: "se é para tirar, tiro eu". Em outra equipe, a autora pode preferir que outra pessoa faça. Pergunte.

Note também quem **não** aparece na terceira coluna: você, na maioria das linhas. A sua assinatura fica na entrega em que o conhecimento é seu. Se todas passassem por você, a escola teria trocado uma pessoa indispensável por outra.

## Exercícios, do contrato à banca

::: exercicio 1. A lista do que pode mudar
A escola vai trocar o SQLite por outro banco. Escreva três coisas que o contrato deve manter iguais e três que ficam liberadas. Para uma das liberadas, diga quem poderia se machucar com a mudança.
:::
::: solucao
Iguais: o total devolvido para cada sequência de pedidos; o recibo devolvido para a chave repetida; a exceção `AlunaDesconhecida` para um nome que não existe. Liberadas: o tempo de cada chamada, a ordem interna das linhas, o arquivo em que os dados moram. Quem pode se machucar: um relatório mensal que lê o arquivo do SQLite direto. Ele não passa pela porta, então nenhum teste do contrato fala dele. Antes da troca, ou ele ganha uma operação na porta, ou entra na lista de quem precisa ser avisado.
:::

::: exercicio 2. Mate o mutante certo
Um mutante troca `raise AlunaDesconhecida(nome)` por `return -1`. O terceiro teste do contrato o mata? E um mutante que troca a mensagem da exceção?
:::
::: solucao
O primeiro morre: `marcar_falta` gravaria total 0 e devolveria 0, sem exceção, e o teste exige a exceção. O segundo sobrevive, porque o teste só confere o tipo. Não escreva um teste para ele, a menos que alguém leia aquela mensagem. Se a borda a repassa ao painel, ela faz parte de $V$, e então o teste pertence à rota.
:::

::: exercicio 3. Quanto vale uma noite sem diferenças
Uma equipe comparou 20 mil pedidos entre o adaptador antigo e o novo, sem diferença. Ela recebe 1 milhão de pedidos por mês. Com 95% de confiança, quantos pedidos por mês ainda podem sair diferentes? O que faria você confiar menos nesse número?
:::
::: solucao
O teto é perto de $3/20\,000 = 0{,}00015$. Em 1 milhão de pedidos, até cerca de 150 por mês. Eu confiaria menos se os 20 mil viessem de uma noite só, porque a matrícula, o fechamento do bimestre e a volta das férias geram pedidos que não apareceram. A conta supõe que o futuro se parece com a amostra. O conserto é escolher os dias, e não só aumentar o número.
:::

::: exercicio 4. O relatório da diretora
A diretora de tecnologia escolheu os 5 módulos com mais chamados em 2025, mandou refazer todos e mostrou: chamados caíram 35%. Que três perguntas você faz antes de repetir a receita? Desenhe a versão do próximo ano.
:::
::: solucao
1. Quanto caíram os módulos de posição 6 a 10, que ninguém refez? 2. O número de pessoas usando o sistema mudou? 3. Alguma função foi retirada junto? Para o próximo ano: escolha os 10 piores, sorteie 5 para refazer agora e deixe 5 para o semestre seguinte. Meça chamados e mudanças por módulo nos dois grupos, com a mesma régua, definida antes. A diferença entre as quedas dos dois grupos estima o efeito. Com 10 módulos ela será imprecisa, e isso deve ir no relatório.
:::

::: exercicio 5. O verificador que falta
Estenda o verificador de conformidade para acusar `__import__("x")` e `importlib.import_module("x")` com texto fixo. Que caso continua escapando? É possível fechar todos?
:::
::: solucao
Ao percorrer a árvore, trate também os nós `ast.Call`: se o nome chamado é `__import__`, ou o atributo é `import_module`, e o primeiro argumento é uma constante de texto, devolva esse texto como alvo. Escapa `__import__("sql" + "ite3")`, ou um nome lido de um arquivo. Não dá para fechar todos lendo o código: saber que texto chega à função exigiria saber o que um programa qualquer calcula, e isso não tem solução geral. A resposta prática é outra regra: proibir importação dinâmica fora do ponto de montagem. Ela troca uma pergunta impossível por uma que o verificador sabe responder.
:::

::: exercicio 6. Questão de qualificação
Um colega afirma: "o contrato tem 200 testes, o mais longo com 30 pedidos, e os dois adaptadores passaram; logo são equivalentes". (a) Construa um adaptador que passe em qualquer conjunto finito de testes e seja diferente. (b) Que hipótese tornaria a frase verdadeira? (c) Com a hipótese, os 200 testes bastam?
:::
::: solucao
**(a)** Seja $L$ o tamanho do teste mais longo. O adaptador conta quantas chamadas recebeu. Até $L$ vezes o máximo de chamadas à porta por pedido, repassa tudo ao adaptador correto. Depois disso, devolve sempre 0 em `faltas`. Cada teste começa com um diário novo e não chega ao ponto de falha, então todos passam. A sequência com pedidos suficientes para cruzar o ponto revela a diferença.
**(b)** Um limite para os estados. Se os dois são deterministas, com no máximo $n$ e $m$ estados para as entradas consideradas, uma diferença, quando existe, aparece em até $n + m - 1$ entradas.
**(c)** Não necessariamente. A hipótese garante que *existe* uma sequência curta que distingue; não garante que ela esteja entre as 200. É preciso percorrer todos os pares de estados alcançáveis, ou gerar os testes por um método com prova de completude. E a hipótese em si precisa de defesa: "o banco tem no máximo $m$ estados" só é razoável com turma, chaves e valores limitados no teste, o que devolve a pergunta de se o caso grande se comporta como o pequeno.
:::

::: exercicio 7. O relato do que não aconteceu
A troca foi numa terça-feira, às 6h30, e ninguém percebeu. Otávio quer saber em que foram gastas as 72 horas, que viraram 86. Escreva o relato a ele, em até sete frases, com o crédito certo.
:::
::: solucao
Uma versão: "Na terça trocamos o banco da API, e a chamada das 7h saiu igual. Gastamos 86 horas, 14 a mais do que o previsto: a maior parte foi a contagem da cozinha, que ninguém tinha mapeado e que Nestor nos ajudou a refazer. No caminho, Marina encontrou um erro que deixou três faltas sem registro; está corrigido, e Selma falou com as famílias. Cauê escreveu a maior parte do código e já consegue cuidar da API sem Marina. Uma troca parecida, daqui para a frente, deve levar dias, e não semanas; só saberemos quando houver outra. Ficou para trás o aviso por idioma, que começa em agosto. O que eu faria diferente: perguntar à secretaria antes de olhar o código."

**Correção, de 0 a 5.** Diz o que foi evitado sem inventar um desastre que teria ocorrido (1). Conta o estouro das horas e a causa (1). Relata o erro das três faltas, com quem o achou (1). Dá crédito por nome e por coisa feita, inclusive a Nestor (1). Separa o que se sabe do que se espera (1). Quem escreve "eu refiz a API" perde dois pontos.
:::

::: exercicio 8. A banca de pessoas
Fim da entrega 3. Chegam quatro notícias no mesmo dia. O fornecedor adia o banco novo por três meses. Otávio quer usar esse tempo para passar Cauê a outro projeto. Marina escreve: "então paramos aqui, já está bem melhor". Joana pergunta se o contrato completo, da entrega 4, ainda vem, porque ela parou de escrever os próprios testes contando com ele. Proponha o que fazer, com quem falar primeiro e o que se perde.
:::
::: solucao
Parar na entrega 3 é defensável: a regra está separada, o SQL tem um lugar só, e o motivo da troca foi adiado. Continuar também é: o contrato serve hoje, com um banco só, e pega o erro da chave repetida. As entregas 5 e 6 podem esperar, porque um segundo adaptador parado envelhece.

Uma proposta: fazer a 4, em duas semanas, e congelar a 5 e a 6 com gatilho escrito, a data confirmada pelo fornecedor. Falar primeiro com Marina, porque é das horas dela que se trata, e porque "paramos aqui" pode ser cansaço, ou uma avaliação técnica melhor do que a sua. Depois com Joana, que tomou uma decisão contando com a promessa. Só então com Otávio, levando uma opção: Cauê fica até o fim da 4, ou sai já e a API volta a depender de uma pessoa. Quem escolhe entre as duas é ele, sabendo do risco.

Perde-se o embalo: em três meses, parte do que se aprendeu terá de ser relida. E, se Cauê sair, os nove dias de ensino renderam pouco à escola, embora não a ele.

**Correção, de 0 a 5.** Não trata o plano original como obrigação (1). Escolhe um ponto de parada com motivo técnico (1). Percebe a promessa feita a Joana (1). Leva a Otávio uma escolha com risco, em vez de um pedido de socorro (1). Pergunta a Marina antes de interpretar a frase dela (1).
:::

## Um roteiro de pesquisa que cabe em um mês
**Pergunta.** Em projetos abertos que têm um dublê em memória e uma implementação real da mesma interface, com que frequência os dois respondem diferente a sequências curtas de chamadas?

**Dados.** De 15 a 20 projetos em Python com uma classe falsa e uma real sob o mesmo protocolo. Registre como foram procurados e quais foram descartados.

**Método.** Para cada par, liste as operações, limite os valores a dois ou três por tipo e percorra todas as sequências até o tamanho 4. Guarde a menor diferença de cada par. Classifique cada uma com duas pessoas, sem que uma veja a resposta da outra: defeito do falso, defeito do real, diferença liberada ou dúvida. Relate a concordância descontando o acaso.

**Comparação.** Separe os projetos que já têm teste comum aos dois. A hipótese é que eles tenham menos diferenças da primeira classe. O desenho é observacional: projetos com contrato podem ser mais cuidadosos em tudo, e o relatório precisa dizer isso.

**O que derruba o estudo.** Interfaces com nomes iguais e intenções diferentes; projetos em que o falso é simplificado de propósito e a documentação avisa. Decida como tratar os dois casos antes de olhar os resultados.

# lembrar
## O que está firme e o que é aposta

| Afirmação | Situação |
|---|---|
| Uma relação mantida por todas as operações torna a troca invisível para um cliente determinista | provado, com as hipóteses da parte "Linha a linha" |
| Nenhum conjunto finito de testes prova equivalência sem limitar os estados | provado |
| Cerca de 7 em cada 10 defeitos reais estão ligados a mutantes comuns | medido em dois contextos, Java aberto e Google |
| Refatoração dirigida reduz defeitos | associação medida em poucos casos; causa não estabelecida |
| Trocar aos poucos é melhor do que reescrever | consenso de quem relata, sem comparação controlada que tenhamos encontrado |
| Migração com modelo de linguagem corta o tempo pela metade | estimativa de três pessoas |

A quinta linha merece honestidade. Os relatos do GitHub e do Dropbox são de quem deu certo e quis contar. Nesta busca não encontramos um estudo que comparasse reescritas e trocas graduais em sistemas parecidos.

## O debate de hoje
::: debate O dublê deve existir?
**Prefira o real.** Trenk e Bly recomendam usar a implementação de verdade sempre que ela for rápida, previsível e simples de montar, e só depois pensar em um falso [@trenk2020]. Com um banco que roda dentro do processo do teste, o argumento ganha força: talvez a `DiarioNaMemoria` não precise nascer.
**O falso é a especificação.** Para Bornholt e colegas, o modelo simples vale por si, mesmo que o sistema real fosse rápido, porque é nele que se lê o que o sistema deve fazer [@bornholt2021, p. 5].
**Em que condição cada um tem razão.** Se a porta tem três operações e nenhum estado difícil, o banco real no teste cobre quase tudo, e o segundo adaptador é manutenção sem retorno. Se a implementação real tem queda, concorrência e cache, uma descrição curta do comportamento certo paga o próprio custo. A leitura é desta aula.
:::

Outro ponto aberto é o preço. O trabalho inicial no ShardStore tomou nove meses de duas pessoas especialistas, mais três meses de uma terceira, antes de a equipe assumir [@bornholt2021, p. 11]. O relato não traz uma estimativa do que os 16 problemas teriam custado em produção. Sem os dois lados, "vale a pena" continua sendo opinião.

## Problemas em aberto
::: aberto Do diagnóstico ao conserto
Uma revisão de 2026 com 284 estudos sobre degradação de arquitetura contou 277 formas de medir, 357 métricas e 238 ferramentas, e concluiu que o campo sabe diagnosticar muito melhor do que sabe ligar o diagnóstico a um conserto eficaz [@ahmad2026, p. 1 e 9].
**Pergunta.** Corrigir as violações que uma regra aponta reduz o custo das mudanças seguintes naquela região?
**Método.** Em uma organização com muitas equipes, sortear a ordem em que as regiões são corrigidas e comparar, mês a mês, as já corrigidas com as que esperam.
**Dado.** Horas por mudança e arquivos tocados, coletados antes do sorteio.
**Ameaça.** Quem corrige também aprende a região, e o ganho pode vir da pessoa, e não da estrutura.
:::

::: aberto Violações que voltam
Monteiro mostrou que consertos de arquitetura reaparecem, e avisou que os dados não permitiam saber quem reintroduzia o problema nem por quê [@monteiro2014, p. 43-44]. A verificação a cada envio deveria impedir a volta. Falta medir o efeito colateral: a regra que bloqueia pode produzir exceções registradas às pressas, ou importações dinâmicas que a enganam. O dado existe no histórico de projetos que adotaram um verificador em uma data conhecida; compare antes, depois e projetos semelhantes que não adotaram.
:::

::: aberto Contrato para o que não se repete
O contrato da aula supõe determinismo. Serviços reais escolhem entre respostas aceitáveis: a ordem de uma lista, qual réplica atendeu, o texto de um modelo de linguagem. Hughes e colegas criaram uma técnica para testar sincronizadores de arquivos sem enxergar as escolhas internas deles, e acharam comportamentos surpreendentes em dois dos três testados [@hughes2016, p. 1 e 10]. Definir "respostas igualmente boas" para a sua porta é trabalho de especificação, e continua sendo feito caso a caso.
:::

## Um degrau acima
Quem é **principal** repara que o projeto quase falhou em três lugares, e nenhum estava no código do adaptador: um título, um silêncio de quatro meses e uma planilha às 6h40. Ela escreve isso no registro da decisão, ao lado dos mutantes, e leva a pergunta aos outros três sistemas: quem lê sem chamar?

Quem é **diretora** ou diretor, no lugar de Otávio, tem duas contas para refazer. Durante dois anos, a escola pagou 20 horas por semana e tratou como coragem o que era uma pessoa sozinha. E a reunião em que a falha de Marina virou o assunto da semana foi conduzida por ele. O silêncio de outubro começou ali. A frase que mais barateia o próximo projeto não é sobre arquitetura. É a que ele disse a Marina na semana seguinte, na frente dos outros: "você me contou uma notícia ruim no mesmo dia em que a encontrou de novo. Faça isso sempre".

## O que levar para a próxima troca
1. Escreva $V$: o que o cliente vê. Mostre a lista a alguém que usa o sistema.
2. Faça a mudança de forma e a mudança de tecnologia em entregas separadas.
3. Escreva o contrato antes do segundo adaptador e estrague o código de propósito para ver o que o contrato não percebe.
4. Percorra todas as sequências curtas, com valores pequenos.
5. Inclua no contrato uma propriedade que não venha de nenhuma das implementações.
6. Em uso real, compare as respostas antes de trocar quem responde, e traduza o silêncio em um teto.
7. Escolha a medida de sucesso antes, e deixe uma parte na fila para comparar.
8. Transforme a fronteira em teste, no mesmo dia em que ela ficar limpa.
9. Dê ao plano o nome do motivo, e não o do defeito, e converse com quem escreveu o código antes de publicá-lo.
10. Pergunte quem **lê** os dados, e não só quem chama. Vá ao lugar, na hora em que o trabalho começa.
11. Deixe o teclado com quem vai manter, e diga o que evitou, com nomes, a quem pagou.

O que mudaria esta aula: um estudo com sorteio mostrando que equipes com contrato entre adaptadores não têm menos incidentes de troca do que equipes que testam direto no banco real. Nesse caso, a recomendação ficaria com a opção mais curta. A teoria por trás da porta está em [aula:hexagonal], e o combinado entre versões de uma classe, em [aula:substituir].
