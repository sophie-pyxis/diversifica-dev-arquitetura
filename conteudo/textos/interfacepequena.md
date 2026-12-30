# ideia
## O tamanho certo só existe em relação a alguém
"Interface pequena" soa como um conselho sobre contagem de métodos. O princípio diz outra coisa. Um contrato de um método pode ser grande demais, se ninguém o usa. Um de dez pode ter o tamanho exato, se todo mundo usa os dez. O tamanho é uma relação entre o contrato e quem o usa.

::: definicao Uso e sobra
Seja $M$ o conjunto das operações de um contrato e, para cada cliente $c$, seja $U(c) \subseteq M$ o conjunto das operações que ele chama. A **sobra** de $c$ é $M \setminus U(c)$: o que ele recebe e não usa. O contrato tem o tamanho do uso quando a sobra de todo cliente é vazia.
:::

Robert Martin publicou o princípio em 1996, em uma coluna para quem programava em C++, com o nome de segregação de interfaces. O enunciado é curto: nenhum cliente deve ser obrigado a depender de operações que não usa. Uma interface "gorda" é a que se divide em grupos de operações, cada grupo servindo a um conjunto de clientes diferente [@martin1996, p. 1 e 5].

O detalhe mais interessante do texto quase nunca é ensinado. Costumamos pensar que a interface empurra mudanças para os clientes. Martin chama a atenção para a **força contrária**: muitas vezes é um cliente que obriga a interface a mudar [@martin1996, p. 4]. Junte as duas forças e aparece o problema. O cliente A pede uma operação nova. A interface muda. O cliente B, que nunca ouviu falar daquela operação, é atingido. A interface grande ligou A e B, que não se conheciam.

## O exemplo original é uma porta com alarme
Martin parte de um sistema de segurança com um contrato `Door`: trancar, destrancar, dizer se está aberta. Uma das portas precisa tocar um alarme se ficar aberta por muito tempo, e para isso precisa receber o aviso de um relógio. A solução apressada põe o método de aviso no contrato de **toda** porta. As portas comuns passam a ter um método vazio, que não faz nada, em benefício de uma só [@martin1996, p. 2-3].

É o caso de Zélia, com um agravante. O `vender` dela gritava com `NotImplementedError`. Um método vazio não grita: aceita a chamada e não faz nada. A aula [aula:substituir] trata do combinado quebrado; aqui interessa **por que** alguém escreveu um método vazio. O contrato pediu.

## Interface de papel e interface de cabeçalho
Martin Fowler deu nome aos dois modos de desenhar. A **interface de cabeçalho** copia todos os métodos públicos da classe. A **interface de papel** nasce de uma conversa específica entre quem oferece e quem usa, e a mesma classe costuma cumprir vários papéis [@fowler2006]. Ele prefere a segunda e declara o custo: dá mais trabalho, porque é preciso olhar cada colaboração, enquanto copiar o cabeçalho não exige pensar.

Fowler registra também um desconforto legítimo. A interface de papel parece depender de quem a usa, e muita gente defende que um serviço publique o que oferece sem se importar com quem vai usar. As duas posições servem a situações diferentes.

| Situação | Quem conhece os clientes | O que costuma funcionar |
|---|---|---|
| Dentro de um projeto | todos, com uma busca | papel, escrito ao lado de quem usa |
| Biblioteca pública | ninguém, por completo | poucos contratos gerais e estáveis |
| Serviço entre times | em parte, pelos registros de acesso | contrato geral com escolha do que vem |

## Três vizinhos que se confundem com este princípio
- **Uma razão para mudar** olha para o lado de dentro: quem pede mudança no módulo. É a aula [aula:srp]. Aqui o olhar vem de fora: o que cada cliente enxerga. Uma classe com um só dono pode ter clientes que usam metades diferentes dela.
- **Depender do contrato** decide para onde a seta aponta, assunto de [aula:inverter]. Este princípio decide a **largura** da seta.
- **Privilégio mínimo** é uma regra de segurança de 1975: cada programa deve operar com o menor conjunto de permissões necessário ao trabalho [@saltzer1975, princípio f]. O argumento é parente, porque limita o dano de um erro. A diferença é a força. Uma permissão negada barra a chamada. Um `Protocol` pequeno em Python só avisa quem usa o verificador.

# imagine
## O anúncio acerta no candidato e esquece quem contrata
A analogia mostra bem o lado de quem cumpre o contrato: exigir demais afasta quem faria uma parte. Ela deixa de fora o outro lado.

- **Quem contrata também paga.** Quem depende de um cargo com três funções precisa saber o que fazer quando qualquer uma das três mudar. No código, esse é o custo mais frequente.
- **Três anúncios precisam ser lidos.** Com trinta, ninguém acha o seu. Dividir move o esforço, da exigência para a procura.
- **Zélia pode recusar a vaga.** Uma classe não recusa. Ela aceita o contrato inteiro e mente em um método. O anúncio longo afasta; a interface longa corrompe.

# preveja
## Conferir se o método existe não confere quase nada
Python deixa testar, com o programa rodando, se um objeto cumpre um `Protocol`. Parece a solução do problema de Zélia. Preveja quantos `True` aparecem.

```python rodar
from typing import Protocol, runtime_checkable


@runtime_checkable
class Lojista(Protocol):
    def vender(self, quantos: int) -> str: ...


class Zelia:
    def vender(self, quantos):
        raise NotImplementedError("Zélia não vende")


class Banca:
    def vender(self):
        return "vendi, e não sei quanto"


class Ruth:
    vender = None


for pessoa in [Zelia(), Banca(), Ruth()]:
    print(type(pessoa).__name__, isinstance(pessoa, Lojista))
```

Zélia tem o método e recusa o trabalho: `True`. A banca vende sem receber a quantidade: `True`. Só Ruth, cujo `vender` é `None`, ficou de fora. A documentação avisa que esse teste olha a presença dos atributos e ignora a assinatura deles [@typing].

O verificador de tipos vê mais: ele acusa a banca, porque a assinatura não bate. Zélia continua passando, porque nenhuma assinatura diz "este método recusa". Resta a saída da primeira passada: não dar a ela o método.

## Três apostas comuns, e o que os dados dizem
| Aposta | O que se mediu |
|---|---|
| "Meu método precisa do objeto inteiro" | Entre os parâmetros que foi possível analisar em 19 programas Java, 94% tinham um tipo com mais métodos que o necessário [@malayeri2009, p. 4-5] |
| "Interfaces são quase todas enormes" | Em 42.318 interfaces públicas com uso desigual, a mediana era de 4 métodos; a maior tinha 370 [@romano2014, p. 6] |
| "Quem recebe um dado grande usa boa parte dele" | Em sete sistemas que consultavam serviços na web, a mediana foi de 93,5 campos recebidos, e 5,5 eram suficientes [@brito2019, p. 7] |

As três linhas juntas contam uma história. A interface típica é pequena, e mesmo assim cada cliente usa pouco do que recebe. O problema não mora só nos gigantes.

# rodar
## A sobra tem uma medida, usada em pesquisa
A **coesão de uso** de uma interface é a média, entre os clientes, da fração das operações que cada um usa. Com $n$ clientes:

$$ \mathrm{IUC} = \frac{1}{n} \sum_{c} \frac{\lvert U(c) \rvert}{\lvert M \rvert} $$

Vale 1 quando todos usam tudo. O complemento, $1 - \mathrm{IUC}$, é a fração média de sobra. A medida nasceu para serviços e foi levada às interfaces de Java por Romano e Pinzger [@romano2011, seção II]. Com o museu do desafio:

```python rodar
def iuc(operacoes, telas):
    usos = [len(usa & operacoes) / len(operacoes) for usa in telas if usa & operacoes]
    return sum(usos) / len(usos)


museu = {"abrir", "guiar", "vender", "contar", "fechar"}
telas = [{"abrir", "fechar"}, {"guiar"}, {"vender", "contar"}]
print("um contrato:", round(iuc(museu, telas), 3))
for papel in telas:
    print(sorted(papel), iuc(papel, telas))
```

O contrato único tem 1/3: em média, cada tela carrega dois terços de operações alheias. Os três papéis têm 1.

## Os papéis podem ser calculados
Nos dados do desafio, nenhuma operação era dividida entre telas. A vida raramente é assim. Suponha que todas as telas também precisem de `contar`, e que loja e caixa dividam `vender`. Onde cortar?

::: definicao Átomos de uso
Duas operações são equivalentes quando são usadas exatamente pelos mesmos clientes. As classes dessa equivalência são os **átomos de uso** do contrato.
:::

::: teorema A divisão mais grossa sem sobra
Considere as divisões de $M$ em contratos separados, em que cada cliente pede os contratos que contêm algo que ele usa, e suponha que toda operação tenha ao menos um cliente. Uma divisão não deixa sobra para ninguém se, e somente se, cada contrato cabe em um átomo. A divisão em átomos é a que tem menos contratos entre as que não deixam sobra, e com $n$ clientes ela tem no máximo $\min(\lvert M \rvert,\, 2^n - 1)$ contratos.
:::

::: demonstracao
Não há sobra quando, para todo contrato $B$ e todo cliente $c$, ou $c$ não usa nada de $B$, ou usa $B$ inteiro. Isso diz que duas operações de $B$ têm sempre os mesmos clientes, ou seja, que $B$ está dentro de um átomo. Vale nos dois sentidos.

Se cada contrato está dentro de um átomo e a divisão cobre $M$, cada átomo é a união de um ou mais contratos. Logo há pelo menos tantos contratos quanto átomos, e a divisão em átomos atinge esse mínimo.

Cada átomo corresponde a um conjunto não vazio de clientes, e conjuntos diferentes dão átomos diferentes. Há $2^n - 1$ conjuntos não vazios. E não há mais átomos que operações, porque cada um tem ao menos uma.
:::

```python rodar
usos = {
    "portão": {"abrir", "fechar", "contar"},
    "passeio": {"guiar", "contar"},
    "loja": {"vender", "contar"},
    "caixa": {"vender", "estornar", "contar"},
}
atomos = {}
for operacao in sorted(set().union(*usos.values())):
    clientes = tuple(sorted(c for c, usa in usos.items() if operacao in usa))
    atomos.setdefault(clientes, []).append(operacao)
for clientes, operacoes in atomos.items():
    print(operacoes, "<-", ", ".join(clientes))
for cliente, usa in usos.items():
    print(
        cliente,
        "pede",
        sum(cliente in c for c in atomos),
        "contratos",
    )
```

O programa achou cinco átomos. O resultado é correto e pouco prático: dois contratos têm um método usado por uma tela só, e a caixa precisa pedir três. **Sobra zero é um extremo, e não um objetivo.**

## Quanto cada contrato a mais devolve
A pergunta útil é outra: com $k$ contratos, qual é a menor sobra possível? Com seis operações dá para testar todas as divisões.

```python rodar
def particoes(itens):
    if not itens:
        yield []
        return
    primeiro, resto = itens[0], itens[1:]
    for p in particoes(resto):
        yield [{primeiro}] + p
        for i in range(len(p)):
            yield p[:i] + [p[i] | {primeiro}] + p[i + 1 :]


def sobra(particao, usos):
    return sum(len(bloco - usa) for usa in usos for bloco in particao if bloco & usa)


usos = [
    {"abrir", "fechar", "contar"},
    {"guiar", "contar"},
    {"vender", "contar"},
    {"vender", "estornar", "contar"},
]


def tabela():
    todas = list(particoes(sorted(set().union(*usos))))
    menor = {k: min(sobra(p, usos) for p in todas if len(p) == k) for k in range(1, 7)}
    return len(todas), menor


quantas, menor = tabela()
print(quantas, "divisões possíveis")
for k, valor in menor.items():
    print(k, "contratos, sobra mínima", valor)
```

```svg alt="Gráfico de barras da sobra mínima: 14 com um contrato, 8 com dois, 4 com três, 1 com quatro, 0 com cinco e com seis" legenda="Cada barra é a menor sobra possível com aquele número de contratos. Os primeiros cortes devolvem muito. Depois do quarto, quase nada."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M50 24V214H388" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="64" y="45" width="38" height="168" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="83" y="36" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">14</text><text x="83" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><rect x="118" y="117" width="38" height="96" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="137" y="108" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">8</text><text x="137" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><rect x="172" y="165" width="38" height="48" rx="3" fill="#6aaeff" stroke="none" stroke-width="2" /><text x="191" y="156" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">4</text><text x="191" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><rect x="226" y="201" width="38" height="12" rx="3" fill="#34d399" stroke="none" stroke-width="2" /><text x="245" y="192" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">1</text><text x="245" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><rect x="280" y="209" width="38" height="4" rx="2" fill="#c084fc" stroke="none" stroke-width="2" /><text x="299" y="204" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">0</text><text x="299" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><rect x="334" y="209" width="38" height="4" rx="2" fill="#c084fc" stroke="none" stroke-width="2" /><text x="353" y="204" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">0</text><text x="353" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="218" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">número de contratos</text><text x="56" y="18" font-size="15" fill="#a9b7c6" text-anchor="start">sobra mínima</text><text x="228" y="150" font-size="15" fill="#34d399" text-anchor="start">sobra 1, com nomes</text><path d="M244 158V178" stroke="#34d399" stroke-width="2"/><text x="276" y="186" font-size="15" fill="#c084fc" text-anchor="start">sobra zero</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M83 45L137 117L191 165L245 201L299 209L353 209"/></circle></svg>
```

A curva cai depressa e depois quase para. O segundo contrato elimina seis unidades de sobra, o quarto elimina três e o quinto, uma. Com quatro contratos resta uma única sobra: a loja recebe `estornar` junto com `vender`. Talvez isso seja aceitável. Talvez não: estornar devolve dinheiro, e quem projeta pode querer que a loja nem veja essa operação. **A conta mostra o preço. O significado da operação decide.**

Testar todas as divisões só funciona com poucas operações. Com seis, são 203. O número cresce de modo explosivo. Romano e colegas citam um serviço com 118 operações, em que só os grupos de 20 já seriam cerca de $2 \times 10^{21}$ [@romano2014, p. 3]. Por isso eles usaram uma busca aproximada, com dois objetivos ao mesmo tempo: aumentar a coesão de uso e diminuir o número de contratos.

# linhas
## O contrato mora ao lado de quem usa
Na primeira passada, `Guia` foi escrito perto de `passeio`, e nem Zélia nem Ivo o mencionam. Isso só é possível porque o `Protocol` do Python compara a **forma**: serve quem tem os métodos com assinaturas compatíveis, sem declarar nada [@pep544]. Em linguagens que exigem a declaração, como Java, a classe precisa listar os contratos que cumpre.

A diferença muda o preço da divisão. Com declaração, criar um papel novo obriga a editar todas as classes que o cumprem, e classes de bibliotecas não podem ser editadas. Com forma, o papel nasce onde é usado e nenhuma classe muda. A linguagem Go seguiu esse caminho, e seu guia oficial diz que interfaces de um ou dois métodos são comuns nela [@effectivego].

Malayeri e Aldrich mediram o que acontece quando a linguagem cobra a declaração. Em 19 programas Java, os métodos usavam em média 3,5 operações do parâmetro que recebiam, e o tipo declarado oferecia 37,8 [@malayeri2009, p. 4]. Para 91% dos parâmetros analisados não existia um tipo do tamanho exato. As pessoas sabiam o que usavam e não tinham como dizer sem pagar.

```svg alt="Trinta e oito quadrados, dos quais três e meio estão preenchidos em amarelo e os demais são cinza" legenda="Cada quadrado é uma operação do tipo declarado; a média era 37,8. Em amarelo, as que o método chama. Todo o cinza é contrato que ele recebe sem usar."
<svg viewBox="0 0 400 208" font-family="system-ui"><rect width="400" height="208" fill="#0f1419"/><text x="20" y="28" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">um parâmetro médio em Java</text><rect x="20" y="42" width="22" height="22" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2" /><rect x="48" y="42" width="22" height="22" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2" /><rect x="76" y="42" width="22" height="22" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2" /><rect x="104" y="42" width="22" height="22" rx="4" fill="#2a3139" stroke="#facc15" stroke-width="2" /><path d="M104 46q0-4 4-4H115V64H108q-4 0-4-4z" fill="#facc15"/><rect x="132" y="42" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="160" y="42" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="188" y="42" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="216" y="42" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="244" y="42" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="272" y="42" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="300" y="42" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="328" y="42" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="356" y="42" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="20" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="48" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="76" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="104" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="132" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="160" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="188" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="216" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="244" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="272" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="300" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="328" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="356" y="70" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="20" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="48" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="76" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="104" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="132" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="160" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="188" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="216" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="244" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="272" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="300" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="328" y="98" width="22" height="22" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><rect x="20" y="144" width="20" height="20" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2" /><text x="50" y="160" font-size="15" fill="#facc15" text-anchor="start">usadas: 3,5 em média</text><rect x="20" y="174" width="20" height="20" rx="4" fill="#2a3139" stroke="#94a3b8" stroke-width="2" /><text x="50" y="190" font-size="15" fill="#a9b7c6" text-anchor="start">recebidas sem uso</text></svg>
```

O mesmo estudo calcula o preço de dizer. Criar uma interface nova para cada caso aumentaria o número de interfaces em 313% na média [@malayeri2009, p. 5]. E os autores recusam a conclusão fácil. Eles não recomendam deixar todo parâmetro o mais geral possível, porque o método pode vir a precisar de mais operações, e o contrato justo atrapalharia essa evolução. Examinando os casos à mão em dois programas, julgaram úteis 58% e 66% das generalizações [@malayeri2009, p. 6].

::: limite O alcance desse número
A comparação de 3,5 com 37,8 vale para os 15% dos parâmetros que a análise conseguiu examinar. Os outros eram tipos primitivos, textos, parâmetros sem uso ou objetos passados a bibliotecas [@malayeri2009, p. 4]. Os programas são de antes de 2009, e a utilidade foi julgada pelos próprios autores.
:::

## Pequeno para quem implementa, grande para quem usa
Há um truque que desfaz parte do conflito: exigir pouco e oferecer muito. A biblioteca padrão do Python faz isso com os contratos de coleções.

```python rodar
from collections.abc import Mapping, MutableMapping


class Horario(Mapping):
    def __init__(self, **horas):
        self._horas = horas

    def __getitem__(self, dia):
        return self._horas[dia]

    def __iter__(self):
        return iter(self._horas)

    def __len__(self):
        return len(self._horas)


museu = Horario(sabado=14, domingo=10)
print(
    museu.get("segunda", "fechado"),
    "sabado" in museu,
    dict(museu.items()),
)
for tipo in [Mapping, MutableMapping]:
    publicos = [n for n in dir(tipo) if not n.startswith("_")]
    print(
        tipo.__name__,
        "exige",
        len(tipo.__abstractmethods__),
        "e oferece",
        publicos,
    )
```

`Horario` escreveu três métodos e ganhou `get`, `items`, `keys`, `values` e o teste com `in`. Eles são derivados dos três. Quem implementa vê um contrato de três operações. Quem usa vê um de oito ou mais.

```svg alt="À esquerda uma caixa estreita com três operações exigidas; à direita uma caixa alta com get, keys, items, values, in e igualdade; linhas tracejadas ligam as duas" legenda="Uma mesma interface com duas larguras. Quem implementa Mapping escreve três operações. Quem usa recebe várias, calculadas a partir das três."
<svg viewBox="0 0 400 220" font-family="system-ui"><rect width="400" height="220" fill="#0f1419"/><text x="76" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle">quem implementa</text><text x="324" y="26" font-size="15" fill="#a9b7c6" text-anchor="middle">quem usa</text><rect x="16" y="86" width="120" height="70" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" /><text x="76" y="117" font-size="24" fill="#34d399" text-anchor="middle" font-weight="700">3</text><text x="76" y="142" font-size="15" fill="#34d399" text-anchor="middle">exigidas</text><rect x="258" y="40" width="128" height="164" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="322" y="64" font-size="16" fill="#6aaeff" text-anchor="middle">get</text><text x="322" y="90" font-size="16" fill="#6aaeff" text-anchor="middle">keys</text><text x="322" y="116" font-size="16" fill="#6aaeff" text-anchor="middle">items</text><text x="322" y="142" font-size="16" fill="#6aaeff" text-anchor="middle">values</text><text x="322" y="168" font-size="16" fill="#6aaeff" text-anchor="middle">in</text><text x="322" y="194" font-size="16" fill="#6aaeff" text-anchor="middle">==</text><path d="M136 86L258 40M136 156L258 204" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="197" y="117" font-size="15" fill="#facc15" text-anchor="middle">o resto</text><text x="197" y="137" font-size="15" fill="#facc15" text-anchor="middle">é derivado</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M140 150L254 196"/></circle></svg>
```

Isso separa duas larguras que a palavra "interface" mistura.

| Largura | Quem sente | O que a torna grande demais |
|---|---|---|
| **exigida**: o que é preciso escrever | quem implementa | métodos que não derivam dos outros e que nem todos sabem cumprir |
| **oferecida**: o que se pode chamar | quem usa | operações que o cliente não deveria ver, ou que mudam por causa de outros |

Um método derivado não obriga ninguém a mentir, então ele quase não custa do primeiro lado. A segunda linha continua valendo. Repare que a biblioteca separou `Mapping` de `MutableMapping`: ler e alterar são papéis diferentes. Uma função que só consulta deve pedir `Mapping`. O verificador então recusa uma alteração feita por engano.

## Contrato pequeno pode virar proteção, se o objeto também for
`passeio` recebe Ivo pelo contrato `Guia`, e Ivo continua sabendo vender. O contrato informa. Para **impedir**, é preciso entregar outro objeto, que só tenha a operação permitida.

```python rodar
class Ivo:
    def guiar(self, grupo):
        return f"Ivo guia {grupo}"

    def vender(self, quantos):
        return f"Ivo vendeu {quantos}"


class SoGuia:
    def __init__(self, pessoa):
        self.guiar = lambda grupo: pessoa.guiar(grupo)


def passeio(guia):
    try:
        return guia.vender(3)
    except AttributeError:
        return guia.guiar("a escola")


print(passeio(Ivo()))
print(passeio(SoGuia(Ivo())))
print(Ivo().guiar.__self__.vender(1))
```

Na primeira chamada, um `passeio` mal comportado vendeu. Na segunda, recebeu `SoGuia` e não achou o que vender. A terceira linha mostra que nem o método solto está isolado: em Python, `Ivo().guiar` carrega o objeto inteiro em `__self__`. Quem quiser furar `SoGuia` também consegue, examinando a função guardada. Isso protege de engano, e não de ataque.

A ideia tem uma versão forte. No modelo de capacidades, estudado por Mark Miller, uma referência a um objeto é ao mesmo tempo o nome e a permissão. Cada parte só alcança o que recebeu, e reduzir o poder é entregar uma referência mais estreita [@miller2006, p. 16-18]. O tamanho da interface passa a ser o tamanho do acesso. A linguagem precisa ajudar, proibindo os atalhos que Python permite.

As pessoas pedem só o que precisam? Felt e outros examinaram 940 aplicativos Android. Cerca de um terço pedia permissões que não usava. O exagero era pequeno: mais da metade desses pedia uma só a mais, e 6% pediam mais de quatro. A causa principal não era ganância. A documentação informava as permissões de 78 métodos, e os testes acharam exigência em 1.259 [@felt2011, p. 1]. **Quem não sabe o que uma operação exige pede a mais.** Vale para contratos: o tamanho justo depende de alguém conseguir descobrir o que usa.

## Entregar o objeto inteiro com outro nome
Falta um passo que costuma desfazer o trabalho. Suponha três contratos pequenos e uma classe `Servicos` com os três dentro, para facilitar a passagem. Toda função recebe `Servicos`. Os papéis foram separados e colados de novo.

Martin descreve essa armadilha no exemplo do caixa eletrônico. Ele separa os contratos de depósito, saque e transferência, considera reuni-los em uma classe de acesso global e conclui que ela **recombina** o que se tinha separado: quem quer um passa a depender dos três [@martin1996, p. 12]. No mesmo texto ele pergunta como passar dois papéis cumpridos pelo mesmo objeto, e a resposta que discute são dois parâmetros, um por papel. Parece estranho passar o mesmo objeto duas vezes. A assinatura, porém, diz a verdade: esta função guia e vende.

# quebre
## A maior biblioteca do mundo Java recusou o princípio, com motivo
O caso mais estudado de contrato grande é uma escolha. As coleções de Java têm operações opcionais: uma lista que não pode ser alterada tem o método `add`, e ele lança `UnsupportedOperationException`. É o `vender` de Zélia, na biblioteca padrão.

A equipe da biblioteca explica a decisão em documento oficial. Separar "alterável" de "não alterável" pedia quatro interfaces novas. Depois viriam as que só aceitam acréscimo, as de tamanho fixo e os iteradores correspondentes. A hierarquia explodiria, e ainda restariam erros durante a execução. Consideraram um acordo de engenharia razoável ter um conjunto muito pequeno de interfaces centrais que podem falhar [@javafaq].

::: debate Explosão ou exagero?
Malayeri e Aldrich voltaram ao caso com dados. Os projetistas falavam em ao menos 25 interfaces a mais. Contando as combinações que os programas da amostra usavam de fato, seriam 18, em uma biblioteca com 27: um aumento de 67%. Havia 50 classes de iterador que não permitiam remover e 19 coleções que só permitiam ler [@malayeri2009, p. 8].

Os dois lados olham para o mesmo número e concluem coisas diferentes, porque pesam custos diferentes. A biblioteca pública tem milhões de leitores, e cada interface é um nome a aprender e um compromisso para sempre. O estudo pensa em uma linguagem em que o tipo não precisaria de nome nem de declaração.

A leitura desta aula: a decisão de Java foi defensável **dado** o preço que a linguagem cobrava. Em Python, com `Protocol`, um projeto que repete `NotImplementedError` não tem a mesma desculpa.
:::

## Interfaces com uso desigual mudam mais, e a causa não está provada
Romano e Pinzger mediram dez projetos Java abertos. A coesão de uso teve a correlação mais forte com o número de mudanças da interface: mediana de $-0{,}605$, isto é, quanto mais desigual o uso, mais mudanças [@romano2011, tabela III]. É o melhor dado a favor do princípio, e pede três ressalvas.

1. **Tamanho.** O número de métodos também se correlaciona com as mudanças, com mediana de 0,505 [@romano2011, tabela III]. E ele aparece no denominador da coesão de uso. Uma interface grande tende a ter coesão baixa e mais lugares para mudar. Parte da relação pode ser aritmética. Esta ressalva é da aula.
2. **Direção.** Interfaces populares atraem pedidos variados, que aumentam a desigualdade e as mudanças ao mesmo tempo.
3. **Remédio.** Mostrar que a interface gorda muda mais não mostra que dividi-la reduz as mudanças. No estudo seguinte, com 42.318 interfaces, o algoritmo as dividiu em partes mais coesas, e os autores dizem que ainda não perguntaram a quem programa o que achava do resultado [@romano2014, seção VIII].

Sobre compreensão, há um dado direto. No experimento com 100 cientistas de dados, as perguntas sobre este princípio tiveram diferença significativa a favor do código dividido, com efeito de médio a grande [@cabral2024, p. 9]. São opiniões de quem leu trechos de código, com nível de significância de 0,1, e não medidas de tempo ou de erro.

E há um dado que contraria a intuição. No estudo de Sjøberg com seis profissionais, o cheiro de "herança recusada", em que uma classe herda o que não quer, apareceu associado a **menos** esforço de manutenção [@sjoberg2013]. Não é o mesmo defeito, e a amostra é pequena. O resultado serve de freio: um método que sobra incomoda mais a quem revisa do que, às vezes, a quem mantém.

## Interface pequena é mais usável? O tamanho sozinho não responde
A intuição diz que menos operações significam menos a aprender. A pesquisa sobre usabilidade de APIs, as interfaces que um programa oferece a quem programa, dá uma resposta mais interessante.

Myers e Stylos resumem mais de uma década de estudos. Eles relatam não ter achado correlação entre o número de elementos de uma API e a facilidade de uso, desde que os nomes fossem apropriados e a organização, boa. O que pesou foi outra coisa: encontrar. Em um estudo pequeno de laboratório, as pessoas foram de 2,4 a 11,2 vezes mais rápidas quando o método estava na classe em que o esperavam. E a chance de achar a classe certa era afetada por quantas outras havia no mesmo pacote [@myers2016, p. 63 e 67].

Robillard perguntou a quem sofre. Entre 74 profissionais da Microsoft que relataram obstáculos ao aprender uma API, 50 citaram falta de material, como exemplos e documentação, e 36 citaram a estrutura da própria API [@robillard2009, p. 30]. Nas entrevistas, muita gente precisava saber a **intenção** do desenho para escolher entre caminhos parecidos.

::: debate Dividir ajuda ou atrapalha quem procura?
Este princípio pede contratos menores. Os estudos de usabilidade avisam que cada contrato novo é mais um nome na lista em que alguém procura. As duas coisas se conciliam pelo **papel** de cada um. Quem recebe um contrato pequeno já o tem na mão: lê e usa. Quem chega de fora e procura por onde começar ganha com poucas portas, bem nomeadas.

Uma saída combina as duas: uma entrada larga e fácil de achar para quem chega, e contratos estreitos nas assinaturas internas.
:::

**Poucas funções também podem esconder uma interface enorme.** Luiz Marques Afonso, em tese na PUC-Rio, analisa uma API de conexão com um protocolo que ele chama de estreito: uma função genérica recebe o nome de uma opção e um valor, e por ela passam dezenas de comportamentos. Entre eles, conferir ou não a identidade do servidor. Os nomes parecidos das opções e a falta de exemplos levaram muita gente a desligar a conferência sem perceber o que fazia [@afonso2015, p. 127-129]. `configurar(nome, valor)` tem um método. A largura real é a lista de nomes aceitos, e nem o verificador de tipos nem a assinatura a mostram. Conte comportamentos, e não métodos.

## Quem quebra o contrato, e quem sente
Se uma operação que sobra muda, o cliente sente? Os dados pedem calma.

| Estudo | O que mediu | Resultado |
|---|---|---|
| Xavier, 2017 (UFMG) | 317 bibliotecas Java e 260 mil clientes | 14,78% das mudanças quebram o contrato; 2,54% dos clientes são atingidos [@xavier2017] |
| Ochoa e outros, 2022 | 119.879 atualizações no repositório Maven | 7,9% dos clientes quebrariam; a maioria das quebras cai em código que nenhum cliente usa [@ochoa2022, p. 2 e 30] |
| Brito e outros, 2018 (UFMG) | mudanças em 400 bibliotecas, com pergunta a quem mudou | 39% das candidatas a quebra foram confirmadas [@brito2018, p. 4-5] |

O argumento original de Martin, o de que mudar uma operação atinge quem não a usa, é forte quando a ligação é por compilação. Nestes dados, a maior parte das quebras não encosta em ninguém. **O custo da sobra depende da tecnologia que liga as partes.**

Há uma ironia no terceiro estudo. Perguntadas por que quebraram o contrato, as pessoas citaram recursos novos em 32% dos casos e, em 29%, o desejo de **simplificar a API** [@brito2018, p. 5-6]. A interface que nasceu larga demais cobra duas vezes: enquanto existe e quando alguém a encolhe. Aline Brito desenvolveu o estudo em sua dissertação e registra que a maioria não avisa antes, com a marca de obsoleto, porque manter as duas versões dá trabalho [@alinebrito2018, resumo]. Encolher é mais caro que crescer, o que é um bom motivo para publicar pouco no começo.

## Fora do código, o mesmo desenho aparece em escala maior
**No sistema operacional.** Tsai e outros analisaram todos os pacotes de uma distribuição Linux. Das 320 chamadas de sistema, 224 são indispensáveis para uma instalação típica, e 40 já permitem rodar os programas mais simples. Na biblioteca C, com 1.274 funções exportadas, 39,7% tinham importância abaixo de 1% [@tsai2016, p. 6 e 9]. Uma interface pública só cresce: remover a operação que quase ninguém usa quebra alguém.

**Nos serviços web.** Brito, Mombach e Valente, da UFMG, trocaram as consultas de sete sistemas por uma linguagem em que o cliente escolhe os campos. A mediana caiu de 93,5 para 5,5 campos [@brito2019, p. 7]. O contrato do tamanho do uso virou recurso da linguagem de consulta. Os limites estão no mesmo artigo: 17 das 22 funções continuaram com uma única chamada, uma passou a precisar de duas, e migrar 29 chamadas levou cerca de 60 horas [@brito2019, p. 6-7]. Em outro estudo, 22 estudantes escreveram as consultas em 6 minutos, contra 9 no modo tradicional, em mediana [@brito2020].

**Na exposição de dados.** Em serviços web, a sobra pode ser um vazamento. A lista de riscos de segurança de APIs da OWASP, de 2023, inclui o caso em que o serviço devolve propriedades que a pessoa não deveria ver. O nome anterior dizia tudo: exposição excessiva de dados. A recomendação é a deste princípio, com outra justificativa: evite converter o objeto inteiro e escolha, um a um, os campos que saem [@owasp2023].

```python rodar
voluntaria = {
    "nome": "Zélia",
    "turno": "sábado",
    "telefone": "0000-0000",
    "endereco": "Rua B, 10",
}


def tudo(pessoa):
    return dict(pessoa)


PUBLICO = ("nome", "turno")


def cracha(pessoa):
    return {campo: pessoa[campo] for campo in PUBLICO}


print(sorted(tudo(voluntaria)))
print(cracha(voluntaria))
voluntaria["saude"] = "alergia"
print(len(tudo(voluntaria)), len(cracha(voluntaria)))
```

Quando alguém acrescentou um campo de saúde ao cadastro, `tudo` passou a entregá-lo no mesmo instante, sem que ninguém tivesse decidido isso. `cracha` continuou com dois campos. A lista escrita à mão, que parecia trabalho repetido, é a decisão. Um aviso da mesma fonte: deixar o cliente escolher os campos não resolve sozinho, porque ele pode pedir os que não deveria.

Fowler faz um alerta para o excesso inofensivo. Um serviço pode devolver mais do que foi pedido sem ofender o princípio, desde que o cliente **ignore** o que não usa e só confira o que precisa [@fowler2006]. A dependência está no que se confere, e não no que chega.

## O contrato obrigatório ensina a inventar o número
Um método que ninguém sabe cumprir vira `NotImplementedError` ou um valor falso. O primeiro para o programa, e alguém conserta. O segundo passa. Quando quem implementa é uma organização pequena, e quem escreveu o contrato paga as contas, o valor falso é a saída mais provável. A federação, as pessoas e os números deste caso são fictícios.

Uma federação reúne 31 cooperativas de reciclagem. Para vender em conjunto, cada uma liga o seu programa ao da federação por um contrato com 12 operações: peso, tipo de material, data, e também umidade, densidade, foto do lote. Quatro cooperativas grandes têm os aparelhos. As outras 27 têm uma balança.

O contrato não aceita campo vazio. Então `umidade()` responde `0` em 27 cooperativas. No relatório da federação, a umidade média do papelão é de 1%, e com esse número Marilda fechou preço com uma fábrica. A fábrica mediu os fardos: 8%. Papelão úmido vale menos, e veio um desconto que ninguém esperava.

Marilda fala em fraude. Dinis, de uma cooperativa com nove pessoas, responde: "o programa não me deixava enviar o peso sem a umidade. Eu tinha um caminhão esperando".

### Cada um respondeu ao que lhe cobravam
Dinis precisava vender o fardo. O zero lhe pareceu um "não medi", porque quem conhece papelão sabe que zero não existe. Marilda precisava de um relatório completo. Uma fundação paga o sistema e pede "indicadores de todas as cooperativas". A fundação queria mostrar que o dinheiro servia aos pequenos. Ninguém ali quis enganar a fábrica.

O defeito é o da aula, com um agravante. Zélia, no museu, podia não se inscrever. Dinis não podia: fora do contrato, ele não vendia.

A saúde estudou isso de perto, porque lá o campo obrigatório também encontra gente com pressa. Vincent Blijleven, Florian Hoxha e Monique Jaspers reviram 62 estudos sobre as gambiarras que surgem em torno de prontuários eletrônicos. Entre os motivos está este: o sistema obriga a preencher um dado que nem quem atende nem o paciente conhece [@blijleven2022, resultados]. A gambiarra, ali, é uma resposta ao desenho. O estudo lista motivos, e não diz com que frequência cada um ocorre.

E há um caso que contraria o "obrigatório nunca funciona". Alexander Avidan e Charles Weissman fizeram os campos de um sistema de anestesia serem obrigatórios **só quando a situação os pedia**. Em um ano, 99,6% de 12.290 registros ficaram completos. Nos dados que dava para conferir pela idade do paciente, a concordância foi de 98,7% a 99,9% [@avidan2012]. Lemos o resumo, que avisa não ter havido comparação com outro desenho. A leitura desta aula é que exigir pode dar certo quando a exigência tem o tamanho do que a pessoa sabe naquele momento.

### Dividir o contrato divide também a fotografia
A federação separa dois papéis. **Entrega**, com 4 operações, é cumprido por todas. **Qualidade**, com as outras 8, só por quem mede. O comprador passa a ver, em cada lote, se houve medida.

Os custos aparecem na mesma semana. O indicador "umidade" cai de 31 cooperativas para 4, e a fundação vai perguntar o que piorou. A fábrica passa a preferir lote medido e paga 3% a mais por ele. Sem querer, o contrato pequeno criou duas classes de cooperativa, e Dinis ficou na segunda.

Isso o código não resolve, e a federação discute duas saídas. Pagar um medidor portátil que visite as 27 por rodízio, com atraso de até três semanas e um salário a mais. Ou não fazer nada e deixar o preço decidir. Escolhem o rodízio por seis meses. As quatro grandes, que já tinham pago os seus aparelhos, reclamam de financiar os das outras, e têm um argumento. O acordo prevê que o aparelho passe também por elas, para conferir as medidas que já fazem.

::: exercicio Explique o número que caiu
Escreva a Marilda uma versão da mensagem que ela deve mandar à fundação: o indicador de umidade vai passar de 31 cooperativas para 4. Use até seis frases.
:::
::: solucao
Uma versão: "No próximo relatório, a umidade virá de 4 cooperativas, e não de 31. O número anterior estava errado: 27 cooperativas não têm aparelho, e o nosso sistema exigia um valor, então elas enviavam zero. O erro foi do nosso contrato, e não delas. Ele nos custou um desconto na venda de papelão. Separamos o que todas informam do que só algumas medem, e um aparelho começa a visitar as 27 em março. Pedimos que o indicador passe a ser 'lotes com medida real', que começa baixo e tem como subir."

**Correção, de 0 a 5.** Dá a má notícia na primeira frase, com os dois números (1). Assume o defeito no desenho, sem expor as cooperativas (1). Diz a consequência que já houve (1). Mostra o que mudou e quando melhora (1). Propõe um indicador que não premie o zero (1). Escrever "ajuste metodológico" sem dizer que o número antigo era falso perde dois pontos.
:::

**Um degrau acima.** Uma principal desconfia de coluna sempre preenchida e procura o valor que se repete demais. Quem dirige a fundação pode olhar para o próprio formulário. Ela pediu "indicadores de todas" para proteger os pequenos. O pedido chegou a Dinis como um campo que não o deixava trabalhar, e voltou como um zero. Cada degrau acrescentou uma exigência, e nenhum perguntou quem tinha o aparelho.

## Quatro maneiras de errar ao dividir
**Um contrato por método.** Sobra zero e nenhuma ideia. Quem lê `TemAbrir`, `TemFechar` e `TemContar` não descobre que existe um porteiro. Os métodos usados juntos formam o papel; separá-los apaga a informação.

**Um contrato por classe.** `GuiaImpl` implementa `Guia`, que tem um método para cada método da classe. É a interface de cabeçalho. Ela dobra os arquivos e não estreita nada.

**Dividir pelo uso de hoje.** O uso é uma fotografia. Se `passeio` vai precisar de `cancelar` na semana que vem, o contrato justo muda na semana que vem. Dentro de um projeto isso custa uma linha. Em uma interface publicada, custa uma migração, assunto da aula [aula:paralela].

**Usar o contrato pequeno como cadeado.** `passeio` recebe Ivo como `Guia`, mas o objeto continua sendo Ivo, com `vender` e tudo. Quem quiser chama. Se a restrição é de segurança, entregue um objeto que só tenha a operação permitida.

# agora
## Exercícios, do básico ao de qualificação
::: exercicio Grande ou pequena?
Diga se o contrato tem o tamanho do uso: (a) uma operação, dois clientes, e um deles nunca a chama; (b) oito operações, três clientes, e os três chamam as oito; (c) duas operações, `abrir` e `fechar`, e um cliente que só chama `abrir`.
::: solucao
(a) Não. Para um dos clientes, tudo é sobra. Ele não deveria receber o contrato. (b) Sim, apesar do tamanho. (c) Pela definição, não. Antes de dividir, olhe o caso: quem abre e nunca fecha pode ter um defeito, e não um papel menor. O uso mostra o que o código faz, e não o que deveria fazer.
:::
:::

::: exercicio Calcule e proponha
Um contrato de quatro operações, `ler`, `gravar`, `apagar` e `listar`, tem três clientes: o relatório usa `ler` e `listar`; o formulário usa `ler` e `gravar`; a faxina usa `listar` e `apagar`. Calcule a coesão de uso, ache os átomos e proponha uma divisão.
::: solucao
Cada cliente usa 2 de 4, então a coesão é $0{,}5$. Os clientes de cada operação são: `ler`, relatório e formulário; `gravar`, formulário; `apagar`, faxina; `listar`, relatório e faxina. Os quatro conjuntos são diferentes, logo há quatro átomos, um por operação.

Quatro contratos de um método seriam a sobra zero sem ideia nenhuma. Uma proposta com nome: `Leitura`, com `ler` e `listar`, mais `Escrita`, com `gravar`, e `Remocao`, com `apagar`. O relatório fica exato. O formulário recebe `listar` a mais, e a faxina, `ler` a mais. São duas sobras inofensivas, de leitura. A operação perigosa ficou isolada.
:::
:::

::: exercicio O preço de um cliente novo
Um contrato tem coesão de uso $I$ com $n$ clientes e $m$ operações. Entra um cliente que usa $u$ operações. Qual é a nova coesão? Em que condição ela cai?
::: solucao
A soma das frações era $nI$. Passa a ser $nI + u/m$, com $n+1$ clientes:
$$ I' = \frac{nI + u/m}{n+1}. $$
Ela cai exatamente quando $u/m < I$, isto é, quando o cliente novo usa uma fração menor que a média. Um cliente que usa pouco é o sinal mais barato para rever o contrato, e aparece no dia em que alguém escreve a primeira chamada.
:::
:::

::: exercicio Um contrato por cliente
Em vez de contratos separados, permita que eles se sobreponham: a mesma operação pode estar em vários. Quantos contratos são suficientes para que cada cliente dependa de **um só** e não haja sobra? Compare com os átomos.
::: solucao
Um contrato para cada conjunto $U(c)$ diferente. São no máximo $n$, e cada cliente pede exatamente um, sem sobra. Com átomos, podem ser até $2^n - 1$, e um cliente pode precisar pedir muitos.

A troca está em quem implementa e em quem muda. Com sobreposição, `contar` aparece em quatro contratos; se a assinatura dela mudar, são quatro lugares. Com `Protocol`, os contratos podem se compor: `class Caixa(Venda, Estorno, Contagem, Protocol)`. Assim cada operação tem uma definição só, e o cliente pede um nome só.
:::
:::

::: exercicio Nível de qualificação: sobra e mudança
Suponha que cada operação $m$ mude, em um mês, com probabilidade $p_m$, independente das outras. Um cliente é **incomodado** quando muda alguma operação de um contrato que ele pede. (a) Escreva a probabilidade de incômodo de um cliente com um contrato único $M$ e com sobra zero. (b) Mostre que dividir nunca aumenta essa probabilidade. (c) Diga quando o ganho é quase nulo e o que isso ensina.
::: solucao
(a) Com o contrato único: $1 - \prod_{m \in M}(1-p_m)$. Com sobra zero: $1 - \prod_{m \in U(c)}(1-p_m)$.

(b) Em qualquer divisão, as operações que o cliente alcança formam um conjunto $A(c)$ com $U(c) \subseteq A(c) \subseteq M$. Cada fator $(1-p_m)$ está entre 0 e 1. Multiplicar por mais fatores não aumenta o produto. Logo $\prod_{A(c)} \ge \prod_{M}$, e o incômodo com a divisão é menor ou igual.

(c) O ganho é quase nulo quando as operações da sobra quase nunca mudam: se $p_m = 0$ para toda $m$ fora de $U(c)$, os dois valores são iguais. **A sobra que importa é a que muda.** Um contrato grande e parado incomoda pouco; um médio, com uma operação instável, incomoda todos os meses. Antes de dividir por uso, separe o que muda do que está parado. O modelo ignora a leitura e o teste, em que a sobra parada também custa.
:::
:::

## Um roteiro de pesquisa pequeno
**Pergunta:** no seu projeto, a sobra que muda incomoda mesmo?

1. Liste os cinco contratos com mais clientes. Anote as operações que cada cliente chama.
2. Calcule a coesão de uso de cada um.
3. No histórico do último ano, ache as mudanças de assinatura nesses contratos. Para cada uma, conte quantos clientes foram editados e quantos deles não usavam a operação alterada.
4. Compare com o número de operações do contrato, e não só com a coesão, para separar o efeito do tamanho.

Com `Protocol` e sem recompilação, espere um número baixo no passo 3. Se for zero, a sobra custa leitura e testes, e não edição. É um resultado útil: diz qual argumento vale na sua equipe.

# lembrar
## O que ainda se discute
**O argumento original sobrevive fora do C++?** Martin mostrava clientes recompilados por causa de operações que não usavam [@martin1996, p. 4-5]. Em Python nada recompila. O que resta do prejuízo são três coisas: quem lê precisa descobrir o que importa; quem testa precisa imitar um objeto maior; quem implementa pode ser levado a mentir. São custos reais. O estudo do Maven sugere que o de ser quebrado é raro [@ochoa2022], e não encontramos nesta busca um que meça os outros separadamente.

**Quem usa deve mandar no contrato?** Dentro de um projeto, sim, quase sempre. Em uma interface pública, seguir cada cliente produz dezenas de variações. Romano e colegas citam que a classe de texto de Java era usada de 2.460 maneiras diferentes [@romano2014, p. 2]. Nenhuma divisão atende a isso. Ali vale um núcleo pequeno e estável, com o resto derivado dele.

**As pessoas usam bem o que já têm?** Carlos Eduardo Dantas, em dissertação na Universidade Federal de Uberlândia, analisou 1.656 sistemas Java abertos. As classes tinham pouca relação com as interfaces que implementavam, e havia indícios de que o recurso é pouco aproveitado [@dantas2017]. Antes de discutir o tamanho ideal, muitos projetos ainda precisam descobrir para que o contrato serve.

::: aberto Dividir reduz as mudanças?
A correlação entre uso desigual e mudança é conhecida [@romano2011]. O efeito da divisão, não. *Pergunta:* depois de dividir, o conjunto de contratos muda menos do que mudaria inteiro? *Método:* achar no histórico interfaces que foram divididas e compará-las com outras parecidas em tamanho, idade e coesão de uso que não foram. *Dado:* repositórios com clientes conhecidos. *Ameaça:* divide-se justamente o que está mudando muito, e a queda pode vir depois sem que a divisão seja a causa.
:::

::: aberto Uma máquina acha a violação?
Em um teste com 240 exemplos sintéticos, o melhor modelo de linguagem chegou a 71,1 em 100 na medida F1 para este princípio, bem abaixo dos 99,7 que obteve para o princípio de uma razão para mudar [@pehlivan2025, p. 3]. *Pergunta:* o acerto melhora se o modelo receber também quem chama o contrato? A definição desta aula sugere que sim, porque a sobra não está na interface: está nos clientes. *Ameaça:* em exemplo sintético, o contrato gordo costuma ter um nome que o denuncia.
:::

## O que faria esta aula mudar de ideia
- Um estudo com divisões reais em que nada melhora: nem mudanças, nem tempo de leitura, nem testes. O princípio viraria gosto.
- Um verificador que apontasse, em cada chamada, quais operações do parâmetro não são usadas. Boa parte do que o contrato pequeno informa passaria a ser informada pela ferramenta.

A ordem de trabalho sugerida: comece pelos métodos que recusam ou não fazem nada, porque mentem. Depois isole as operações perigosas, como apagar e estornar. Em seguida, separe leitura de escrita. Só divida o resto quando um cliente novo usar bem menos que os outros.
