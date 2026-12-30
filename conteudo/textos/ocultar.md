# ideia
## Um módulo é uma responsabilidade, e o segredo dela é uma decisão
Em 1972, quase todos concordavam que programas grandes deviam ser divididos em módulos. David Parnas notou que faltava dizer **como** escolher a divisão. No artigo dele, módulo é uma atribuição de responsabilidade, e não um pedaço de código [@parnas1972, p. 1054]. Cada módulo se caracteriza por conhecer uma decisão de projeto que esconde dos outros, e a interface dele deve revelar o mínimo sobre o funcionamento interno [@parnas1972, p. 1056].

A decisão escondida costuma ser chamada de **segredo** do módulo. Um segredo aqui não é uma senha. É uma escolha que os outros não precisam conhecer para trabalhar, como "as entregas ficam em uma lista".

::: definicao Decisão escondida
Uma decisão $D$ admite várias opções $d_1, d_2, \dots$ Um módulo esconde $D$ dos seus usuários quando nenhum uso permitido pela interface consegue distinguir uma opção da outra. Trocar $d_1$ por $d_2$ não muda nenhuma resposta que o usuário possa observar.
:::

A definição é desta aula, no espírito das obras citadas. Ela tem duas palavras exigentes: **permitido** e **observar**. O relatório da parte "Quebre de propósito" fez um uso não permitido. E o que alguém consegue observar vai além do valor devolvido, como veremos.

## Três palavras vizinhas que não são sinônimas
| Palavra | Pergunta que ela responde | No banco de sementes |
|---|---|---|
| ocultação de informação | qual decisão os outros não devem conhecer? | potes ou gavetas |
| encapsulamento | o que impede ou desaconselha entrar? | a parede, ou o sublinhado |
| abstração | o que sobra quando o detalhe sai de cena? | "quanto temos de feijão?" |

A primeira é um critério de projeto. A segunda é um mecanismo. A terceira é o resultado visto de fora. Uma classe pode ter todos os atributos privados e não esconder nada, se a interface contar a decisão. O nome `obter_lista_de_itens` já entrega que existe uma lista.

## A origem: o mesmo programa, cortado de dois jeitos
O exemplo de Parnas é um índice de títulos. O programa lê linhas de texto, gera todos os giros de cada linha, passando a primeira palavra para o fim, e mostra tudo em ordem alfabética. Ele compara dois cortes [@parnas1972, p. 1054 e 1055].

- **Pelas etapas.** Ler, girar, ordenar, mostrar e coordenar. Todos os módulos leem as mesmas tabelas na memória.
- **Pelas decisões.** Guardar linhas, ler, girar, ordenar, mostrar e coordenar. Quem quer uma palavra pede ao módulo que guarda as linhas.

As listas parecem quase iguais. A diferença aparece quando ele imagina cinco mudanças prováveis e pergunta quem precisa ser alterado.

```svg alt="Tabela com cinco mudanças. No corte por etapas elas atingem 1, todos, todos, 3 e mais de um módulo. No corte por decisão, sempre 1" legenda="Cada linha é uma mudança imaginada por Parnas, e cada célula diz quantos módulos ela atinge. A coluna da direita é sempre 1. O “mais de um” resume o que ele descreve sem dar um número."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="238" y="24" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">por etapas</text><text x="342" y="24" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">por decisão</text><text x="12" y="60" font-size="15" fill="#e6edf3" text-anchor="start">formato de entrada</text><rect x="190" y="38" width="96" height="34" rx="6" fill="#13291f" stroke="#34d399" stroke-width="2" /><text x="238" y="61" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">1</text><rect x="300" y="38" width="84" height="34" rx="6" fill="#13291f" stroke="#34d399" stroke-width="2" /><text x="342" y="61" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">1</text><text x="12" y="102" font-size="15" fill="#e6edf3" text-anchor="start">linhas na memória</text><rect x="190" y="80" width="96" height="34" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2" /><text x="238" y="103" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">todos</text><rect x="300" y="80" width="84" height="34" rx="6" fill="#13291f" stroke="#34d399" stroke-width="2" /><text x="342" y="103" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">1</text><text x="12" y="144" font-size="15" fill="#e6edf3" text-anchor="start">letras empacotadas</text><rect x="190" y="122" width="96" height="34" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2" /><text x="238" y="145" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">todos</text><rect x="300" y="122" width="84" height="34" rx="6" fill="#13291f" stroke="#34d399" stroke-width="2" /><text x="342" y="145" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">1</text><text x="12" y="186" font-size="15" fill="#e6edf3" text-anchor="start">guardar os giros</text><rect x="190" y="164" width="96" height="34" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2" /><text x="238" y="187" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">3</text><rect x="300" y="164" width="84" height="34" rx="6" fill="#13291f" stroke="#34d399" stroke-width="2" /><text x="342" y="187" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">1</text><text x="12" y="228" font-size="15" fill="#e6edf3" text-anchor="start">quando ordenar</text><rect x="190" y="206" width="96" height="34" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2" /><text x="238" y="229" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">mais de um</text><rect x="300" y="206" width="84" height="34" rx="6" fill="#13291f" stroke="#34d399" stroke-width="2" /><text x="342" y="229" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">1</text></svg>
```

Duas dessas mudanças, tirar as linhas da memória e mudar o empacotamento das letras, atingem **todos** os módulos no primeiro corte e um só no segundo [@parnas1972, p. 1055]. O corte por etapas segue o fluxograma, que era o que os cursos ensinavam. Parnas conclui que começar pelo fluxograma quase sempre leva ao corte errado, e propõe começar por uma lista das decisões difíceis ou com chance de mudar [@parnas1972, p. 1058].

Os dois cortes, observa ele, podem gerar o mesmo programa executável [@parnas1972, p. 1055]. A máquina não vê a diferença. Quem a vê é a pessoa que precisa entender, dividir o trabalho ou mudar.

## Esconder cria outro problema: achar
No fim dos anos 1970, a equipe de Parnas no laboratório de pesquisa da Marinha dos Estados Unidos resolveu refazer, com essas ideias, um programa de voo já existente. Era pequeno, mal cabia na memória e precisava cumprir prazos rígidos. Eles queriam um caso difícil, para ninguém dizer que a ideia só servia em exemplos de livro [@parnas1985, p. 1].

Logo apareceu um limite que o artigo de 1972 não mostrava. Com até 25 módulos, dá para saber quais serão atingidos por uma mudança. Com centenas, não dá. Quem mantém o sistema teria de abrir muitos documentos só para descobrir onde mexer. Os autores perceberam que a ocultação podia sair pela culatra [@parnas1985, p. 3].

A saída foi um **guia de módulos**: uma árvore, em menos de 30 páginas, que diz o segredo de cada módulo. No primeiro nível são três segredos: como o equipamento funciona, que comportamento foi pedido e que decisões foram tomadas por quem programou [@parnas1985, p. 5 e 13]. Duas lições deles valem para qualquer projeto:

- Descreva o segredo, e não a função. Quando a pressa os fez esquecer isso, surgiram módulos sem responsabilidade clara, e o desenho teve de ser refeito [@parnas1985, p. 13].
- Nem tudo pode ser escondido. Um diagnóstico do equipamento precisa chegar à tela, e quem o usa muda quando o equipamento muda. Eles marcaram essas interfaces como **restritas** [@parnas1985, p. 4].

Os autores avisam que as conclusões eram provisórias, porque o programa ainda não rodava [@parnas1985, p. 12].

## Uma família de programas, e não um programa
Por que imaginar mudanças? Parnas respondeu em 1979: quem projeta não faz um programa, faz uma **família** deles. Os membros rodam em máquinas diferentes, leem formatos diferentes, ou oferecem só parte das funções. Em outras engenharias, prever essas variações é rotina [@parnas1979, p. 129].

Daí vem uma distinção que evita muito código inútil. A **interface** deve ser geral, isto é, valer para todos os membros da família. O **conteúdo** não precisa ser: ele pode ser especializado, porque é isso que o torna barato e rápido [@parnas1979, p. 131]. Um módulo que tenta atender por dentro a todos os casos possíveis confundiu as duas coisas.

Ele também separa duas estruturas que costumam ser desenhadas como uma só. O **módulo** é a unidade de mudança. A relação **usa** diz quem precisa de quem para funcionar, e ela liga programas, e não módulos [@parnas1979, p. 131 e 136]. Se a relação "usa" tem voltas, nada funciona até que tudo funcione [@parnas1979, p. 130]. A aula [aula:inverter] trata de como desfazer essas voltas.

## A ideia entrou na linguagem e ganhou preço
Em 1974, Liskov e Zilles defenderam que a linguagem deixasse a pessoa criar as próprias abstrações, com dados e operações juntos, já que ninguém consegue prever todas as que serão necessárias [@liskov1974]. Em 1987, Barbara Liskov explicou o ganho com uma palavra: **localidade**. Se cada módulo cumpre uma especificação e o interior está fechado, dá para entender, corrigir ou trocar um módulo por vez, lendo dos outros só a especificação [@liskov1987, p. 19 e 20].

No início dos anos 2000, a pergunta passou a ser quanto vale. Sullivan e colegas aplicaram aos dois cortes de Parnas uma teoria que trata módulos como opções, no sentido financeiro. O resultado concordou com as conclusões dele [@sullivan2001]. A parte "Veja rodar" monta uma versão pequena dessa conta.

A aula [aula:coesao] mede arquivos tocados por mudança. Aqui a pergunta vem antes: que corte faz essa conta dar 1 para as mudanças em que você aposta?

# imagine
## O balcão esconde os potes, mas não a fila
A analogia acerta no centro: você pergunta pelo problema (gramas de feijão) e não pelo depósito. Ela engana em três pontos.

- **O balcão não esconde tudo.** Se com gavetas a resposta demora o dobro, você percebe. Tempo, limite de tamanho e casas decimais passam pela parede mesmo quando ninguém fala deles.
- **Um segredo pode fazer falta.** Uma pesquisadora que precisa saber se as sementes dividiram o mesmo pote não consegue perguntar isso no balcão. O que é detalhe para um é o assunto de outro.
- **A parede é de quem a respeita.** No banco de sementes há uma porta trancada. Em Python há uma placa.

A analogia também não mostra o custo do balcão. Alguém precisa atender, decidir que perguntas aceitar e manter as respostas com o mesmo sentido por anos.

# preveja
## "O atributo é interno, então está protegido"
Essa é a previsão errada mais comum. O sublinhado protege o nome, e o conteúdo pode sair por outra porta. A classe abaixo não deixa ninguém tocar em `_itens`, em teoria:

```python rodar
class Estoque:
    def __init__(self):
        self._itens = {}

    def guardar(self, nome, gramas):
        self._itens[nome] = self._itens.get(nome, 0) + gramas

    def itens(self):
        return self._itens


estoque = Estoque()
estoque.guardar("feijão", 200)
relatorio = estoque.itens()
relatorio["feijão"] = 0
print("no estoque:", estoque.itens())
```

O relatório zerou o estoque sem escrever nenhum sublinhado. O método `itens` devolveu o próprio dicionário, e não uma cópia. A partir daí havia dois donos da mesma informação. A regra "só `guardar` altera o estoque" deixou de valer, e nenhuma linha parece culpada.

Os consertos têm preços diferentes. Devolver `dict(self._itens)` custa uma cópia por chamada. Devolver só a resposta da pergunta, como `total`, dispensa a cópia e ainda esconde que existe um dicionário.

## "Os totais bateram, então as versões são iguais"
O programa da previsão mostrou 250 nas duas classes. Um caso que dá certo não prova que todos dão. As duas versões respondem igual a quais perguntas, com quais números? A parte "Linha a linha" prova a igualdade para gramas inteiros e mostra um caso com 0,1 em que ela falha.

Ostermann e colegas descrevem esse salto como normal. Quem programa testa um módulo com algumas entradas e conclui uma regra geral, ainda mais quando a documentação é vaga [@ostermann2011, seção 3.1]. O problema é que a regra concluída nunca foi prometida por ninguém.

## "Se eu escondi a estrutura, escondi a decisão"
O próprio Parnas cometeu esse engano, e contou. No segundo corte dele, o módulo que gera os giros escondia como eles eram guardados, mas prometia uma **ordem**. Com a ordem na interface, ficava proibida uma versão que já produzisse tudo em ordem alfabética, que seria ótima. Ele classificou isso como erro de projeto: a definição revelava mais do que o necessário [@parnas1972, p. 1056].

| O que a interface diz | O que ela proíbe sem querer |
|---|---|
| "devolve os giros na ordem das linhas" | produzir já em ordem alfabética |
| "devolve uma lista" | entregar um item por vez |
| "lança `KeyError` se não existir" | trocar o dicionário por um banco de dados sem imitar o erro |
| "o código do pedido é um número crescente" | gerar códigos em duas máquinas ao mesmo tempo |

Cada palavra a mais no contrato é uma decisão que saiu do depósito.

## "Ninguém usaria o valor padrão sem pensar"
Um valor padrão é uma decisão do módulo que o usuário aceita sem ver. Montandon e colegas, de instituições de Minas Gerais e do Canadá, procuraram mudanças de valores padrão em três bibliotecas de ciência de dados e acharam 93. No Scikit Learn, 35% dos programas clientes faziam ao menos uma chamada exposta a alguma delas. No NumPy, 0,13% [@montandon2025]. A assinatura fica igual, o programa roda, e o resultado muda.

# rodar
## O corte de Parnas em Python, com o depósito trocado
O programa abaixo refaz a parte central do índice. As duas classes guardam as linhas de jeitos opostos: uma em lista de palavras, outra em um texto só. A função `giros` não sabe qual recebeu.

```python rodar
class LinhasEmLista:
    def __init__(self, textos):
        self._linhas = [t.split() for t in textos]

    def quantas(self):
        return len(self._linhas)

    def palavras(self, linha):
        return len(self._linhas[linha])

    def palavra(self, linha, posicao):
        return self._linhas[linha][posicao]


class LinhasEmTexto:
    def __init__(self, textos):
        self._tudo = "\n".join(textos)

    def quantas(self):
        return self._tudo.count("\n") + 1

    def palavras(self, linha):
        return len(self._tudo.split("\n")[linha].split())

    def palavra(self, linha, posicao):
        return self._tudo.split("\n")[linha].split()[posicao]


def giros(linhas):
    for n in range(linhas.quantas()):
        total = linhas.palavras(n)
        for inicio in range(total):
            yield " ".join(linhas.palavra(n, (inicio + i) % total) for i in range(total))


textos = ["banco de sementes", "horta da escola"]
for guarda in [LinhasEmLista, LinhasEmTexto]:
    print(guarda.__name__, sorted(giros(guarda(textos))))
```

As saídas são iguais. A mudança que atingiria todos os módulos no corte por etapas coube em uma classe. Repare também no preço: a segunda versão corta o texto inteiro de novo a cada palavra pedida.

Parnas previu essa conta. Avisou que o corte por decisões, feito com uma chamada de função para cada operação, tende a ser menos eficiente, e que seria preciso uma ferramenta para montar o código sem esse custo [@parnas1972, p. 1057]. Muitos compiladores atuais fazem isso ao copiar funções pequenas para o lugar da chamada. O Python comum em geral paga a chamada.

## Quanto vale poder trocar uma parte só
Por que gastar para esconder, se a mudança talvez nem venha? Baldwin e Clark responderam com a teoria das opções: um módulo escondido dá o direito, e não a obrigação, de trocar aquela parte depois. LaMantia resume a ideia na dissertação de mestrado no MIT [@lamantia2006, p. 14]. O modelo a seguir é uma versão simplificada, feita para esta aula.

Imagine que refazer o sistema produza um ganho sorteado: na média, zero, com variação $\sigma$. Se sair pior, você fica com o antigo. O valor é a média do ganho quando ele é positivo.

::: definicao Valor de uma troca opcional
Se o ganho $X$ segue uma distribuição normal de média 0 e desvio $\sigma$, o direito de trocar vale
$$ \mathrm{E}[\max(X, 0)] = \frac{\sigma}{\sqrt{2\pi}} \approx 0{,}4\,\sigma $$
:::

Agora divida o sistema em $N$ módulos independentes, cada um com uma fração $1/N$ da variância. Você pode aceitar a troca que deu certo e recusar a que deu errado, módulo por módulo. Esconder tem um custo $c$ por módulo: desenhar a interface, documentar, manter.

::: teorema Número de módulos que compensa
Nesse modelo, o valor líquido é $V(N) = \sigma\sqrt{N}/\sqrt{2\pi} - cN$, e ele é máximo em $N^* = \sigma^2/(8\pi c^2)$.
:::

::: demonstracao
Cada módulo tem desvio $\sigma/\sqrt{N}$ e, pela definição anterior, vale $\sigma/(\sqrt{N}\sqrt{2\pi})$. Somando os $N$, vem $\sigma\sqrt{N}/\sqrt{2\pi}$, e desconta-se $cN$. A derivada em $N$ é $\sigma/(2\sqrt{N}\sqrt{2\pi}) - c$. Ela é zero quando $\sqrt{N} = \sigma/(2c\sqrt{2\pi})$, ou seja, $N = \sigma^2/(8\pi c^2)$. Antes desse ponto a derivada é positiva e depois é negativa, então ele é o máximo.
:::

```python rodar
from math import pi, sqrt


def valor(modulos, sigma, custo):
    return sigma * sqrt(modulos) / sqrt(2 * pi) - custo * modulos


sigma, custo = 100, 5
otimo = sigma**2 / (8 * pi * custo**2)
print("ponto ótimo:", round(otimo, 1), "módulos")
for modulos in [1, 4, 16, 36, 64, 100]:
    print(modulos, "módulos valem", round(valor(modulos, sigma, custo), 1))
```

```svg alt="Curva que sobe depressa a partir de um módulo, tem pico em 16 e desce até quase zero em 64" legenda="A curva usa os números inventados do programa. À esquerda, faltam partes que se possam trocar; à direita, as interfaces custam mais do que rendem."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><path d="M50.0 30.0L50.0 196.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M50.0 178.0L386.0 178.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M50.0 178.0L51.3 150.0L55.1 125.7L60.2 108.4L70.4 88.3L80.6 76.4L95.9 66.0L111.2 60.7L131.6 58.6L152.0 60.4L177.5 66.3L203.0 75.2L233.6 89.0L264.2 105.2L299.9 126.6L335.6 150.2L376.4 179.3" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M131.6 58.6L131.6 128.0" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="4 4"/><circle cx="131.6" cy="58.6" r="6" fill="#facc15"/><text x="132" y="44" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">pico em 16</text><text x="63.1" y="148" font-size="15" fill="#a9b7c6" text-anchor="start">um bloco só</text><text x="330" y="92" font-size="15" fill="#a9b7c6" text-anchor="middle">pedaços demais</text><text x="55" y="198" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="132" y="198" font-size="15" fill="#a9b7c6" text-anchor="middle">16</text><text x="234" y="198" font-size="15" fill="#a9b7c6" text-anchor="middle">36</text><text x="376" y="198" font-size="15" fill="#a9b7c6" text-anchor="middle">64</text><text x="216" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">número de módulos</text><text x="60" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">valor líquido</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M50.0 178.0L51.3 150.0L55.1 125.7L60.2 108.4L70.4 88.3L80.6 76.4L95.9 66.0L111.2 60.7L131.6 58.6L152.0 60.4L177.5 66.3L203.0 75.2L233.6 89.0L264.2 105.2L299.9 126.6L335.6 150.2L376.4 179.3"/></circle></svg>
```

Com estes números inventados, dividir em 16 mais que dobra o valor. Dividir em 64 dá prejuízo. O modelo ensina três coisas:

- **Incerteza paga a parede.** O ponto ótimo cresce com $\sigma^2$. Onde nada muda, quase nenhuma interface se justifica.
- **O custo da interface pesa muito.** Se $c$ dobra, o número ideal de módulos cai para um quarto.
- **Há excesso.** Uma classe para cada variável está à direita do pico.

O modelo também engana. Módulos reais não são independentes nem do mesmo tamanho, e ninguém mede $\sigma$ antes. Use-o para raciocinar sobre direções, e não para calcular quantas classes criar.

## A mesma resposta, trezentas viagens
Uma ferramenta que transforma linhas do banco de dados em objetos esconde o banco. Você escreve como se tudo estivesse na memória. O programa conta o que ficou escondido, supondo 5 ms por viagem ao banco:

```python rodar
class Banco:
    def __init__(self, produtores):
        self._produtores, self.viagens = produtores, 0

    def pedidos(self):
        self.viagens += 1
        return list(range(len(self._produtores)))

    def produtor(self, pedido):
        self.viagens += 1
        return self._produtores[pedido]

    def pedidos_com_produtor(self):
        self.viagens += 1
        return list(enumerate(self._produtores))


for total in [3, 300]:
    um_a_um = Banco(["Ana"] * total)
    a = [(p, um_a_um.produtor(p)) for p in um_a_um.pedidos()]
    de_uma_vez = Banco(["Ana"] * total)
    b = de_uma_vez.pedidos_com_produtor()
    print(f"{total} pedidos, mesma resposta: {a == b}")
    print(f"  um a um: {um_a_um.viagens} viagens,", end=" ")
    print(f"{um_a_um.viagens * 5} ms")
    print(f"  de uma vez: {de_uma_vez.viagens} viagem,", end=" ")
    print(f"{de_uma_vez.viagens * 5} ms")
```

Com 3 pedidos, ninguém nota. Com 300, a tela demora um segundo e meio. As respostas são iguais nos dois jeitos, então nenhum teste de resultado acusa.

Tse-Hsun Chen e colegas procuraram esse padrão, e o de buscar dados que ninguém usa, em dois sistemas abertos e um comercial. Em cerca de metade dos conjuntos de testes avaliados, corrigir teve efeito mensurável no tempo. A melhora média foi de 35%, e a maior, de 98% [@chen2014, seção 4]. Na outra metade, a correção não fez diferença. Por isso eles ordenam os casos pelo efeito medido, em vez de mandar consertar todos.

O defeito não é da ocultação em si. A interface só tinha a pergunta "um por vez". Ao acrescentar `pedidos_com_produtor`, o módulo continua escondendo o banco e passa a oferecer a pergunta que a tela faz de verdade. A aula [aula:orm] mostra a ferramenta por dentro.

## Esconder a forma das tabelas
Tabela também é estrutura interna. Quando vários programas a consultam direto, cada coluna vira promessa. Uma **visão** dá um nome a uma pergunta, e o banco de dados guarda como respondê-la:

```python rodar
import sqlite3

banco = sqlite3.connect(":memory:")


def perguntar(sql):
    try:
        return banco.execute(sql).fetchall()
    except sqlite3.OperationalError as erro:
        return f"erro: {erro}"


banco.executescript("""
CREATE TABLE entrega (semente TEXT, gramas INTEGER, produtor TEXT);
INSERT INTO entrega VALUES
  ('feijão', 200, 'Ana'), ('feijão', 50, 'Beto');
CREATE VIEW estoque AS
  SELECT semente, SUM(gramas) AS gramas FROM entrega GROUP BY semente;
""")
pela_tabela = "SELECT SUM(gramas) FROM entrega WHERE semente = 'feijão'"
pela_visao = "SELECT gramas FROM estoque WHERE semente = 'feijão'"
print("antes:", perguntar(pela_tabela), perguntar(pela_visao))

banco.executescript("""
DROP VIEW estoque;
CREATE TABLE lote (id INTEGER, semente TEXT, produtor TEXT);
CREATE TABLE pesagem (lote INTEGER, gramas INTEGER);
INSERT INTO lote SELECT rowid, semente, produtor FROM entrega;
INSERT INTO pesagem SELECT rowid, gramas FROM entrega;
DROP TABLE entrega;
CREATE VIEW estoque AS
  SELECT semente, SUM(gramas) AS gramas
  FROM lote JOIN pesagem ON lote.id = pesagem.lote GROUP BY semente;
""")
print("depois, pela tabela:", perguntar(pela_tabela))
print("depois, pela visão:", perguntar(pela_visao))
```

A tabela `entrega` foi dividida em duas. A consulta escrita sobre a tabela quebrou. A escrita sobre a visão não percebeu nada.

```svg alt="Dois momentos. Antes, a consulta fala com a visão estoque, que lê a tabela entrega. Depois, a mesma consulta fala com a mesma visão, que lê as tabelas lote e pesagem" legenda="O verde é a parede. À esquerda dela nada mudou. À direita, uma tabela virou duas."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="12" y="28" font-size="15" fill="#a9b7c6" text-anchor="start">antes</text><rect x="12" y="44" width="104" height="44" rx="6" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="64" y="71" font-size="15" fill="#e6edf3" text-anchor="middle">consulta</text><rect x="152" y="44" width="96" height="44" rx="6" fill="#13291f" stroke="#34d399" stroke-width="2" /><text x="200" y="71" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">estoque</text><path d="M118.0 66.0L140.0 66.0" fill="none" stroke="#6aaeff" stroke-width="2.5" /><path d="M0 -5L9 0L0 5z" fill="#6aaeff" transform="translate(139.0 66.0) rotate(0)"/><rect x="286" y="44" width="102" height="44" rx="6" fill="#2b2114" stroke="#facc15" stroke-width="2" /><text x="337" y="71" font-size="15" fill="#e6edf3" text-anchor="middle">entrega</text><path d="M250.0 66.0L274.0 66.0" fill="none" stroke="#facc15" stroke-width="2.5" /><path d="M0 -5L9 0L0 5z" fill="#facc15" transform="translate(273.0 66.0) rotate(0)"/><text x="12" y="168" font-size="15" fill="#a9b7c6" text-anchor="start">depois da divisão</text><rect x="12" y="184" width="104" height="44" rx="6" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="64" y="211" font-size="15" fill="#e6edf3" text-anchor="middle">consulta</text><rect x="152" y="184" width="96" height="44" rx="6" fill="#13291f" stroke="#34d399" stroke-width="2" /><text x="200" y="211" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">estoque</text><path d="M118.0 206.0L140.0 206.0" fill="none" stroke="#6aaeff" stroke-width="2.5" /><path d="M0 -5L9 0L0 5z" fill="#6aaeff" transform="translate(139.0 206.0) rotate(0)"/><rect x="286" y="162" width="102" height="40" rx="6" fill="#2b2114" stroke="#facc15" stroke-width="2" /><text x="337" y="187" font-size="15" fill="#e6edf3" text-anchor="middle">lote</text><path d="M250.0 206.0L275.6 186.8" fill="none" stroke="#facc15" stroke-width="2.5" /><path d="M0 -5L9 0L0 5z" fill="#facc15" transform="translate(274.8 187.4) rotate(-37)"/><rect x="286" y="220" width="102" height="40" rx="6" fill="#2b2114" stroke="#facc15" stroke-width="2" /><text x="337" y="245" font-size="15" fill="#e6edf3" text-anchor="middle">pesagem</text><path d="M250.0 206.0L276.5 234.2" fill="none" stroke="#facc15" stroke-width="2.5" /><path d="M0 -5L9 0L0 5z" fill="#facc15" transform="translate(275.8 233.4) rotate(47)"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M118 66H282"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M118 206H250L282 182"/></circle></svg>
```

Quanto custa não ter essa parede? Qiu, Li e Su seguiram dez aplicações abertas. Cada mudança elementar no esquema veio com 7 a 120 linhas de código alteradas, em média, conforme a aplicação. A média esconde muito: a **mediana** fica entre 1 e 9 [@qiu2013, tabela 7]. A mudança típica é pequena. Algumas, enormes, puxam a média.

As mudanças também não se espalham por igual: 80% delas caíram em 20% a 30% das tabelas, e quase 40% das tabelas nunca mudaram [@qiu2013]. Vassiliadis e colegas viram o mesmo no tempo. Em 98 de 195 projetos abertos, três quartos da evolução do esquema aconteceram nos primeiros 20% da vida do projeto [@vassiliadis2023].

Há duas leituras para esse segundo resultado. O esquema pode ter ficado bom cedo. Ou pode ter ficado **caro de mudar**, porque muito código já dependia dele. Os autores defendem a segunda e a chamam de atração pela rigidez [@vassiliadis2023, p. 28]. Os dados mostram que a mudança para, e não por quê.

A visão não resolve tudo. Ela esconde a forma na leitura, mas gravar através dela tem restrições, e uma consulta que ficou lenta continua lenta. Para mudar tabelas com o sistema no ar, veja [aula:paralela].

# linhas
## Por que as duas classes são mesmo intercambiáveis
As linhas 1 a 7 e 9 a 15 da previsão não têm quase nada em comum por dentro. Ainda assim, nenhum programa que use só `guardar` e `total` distingue uma da outra. Isso pode ser provado, e a técnica serve para qualquer troca de estrutura.

O passo decisivo é ligar os dois depósitos. Digamos que uma lista $L$ e um dicionário $S$ **correspondem** quando, para todo nome $n$, o valor de $S$ em $n$ (ou 0, se faltar) é a soma das gramas de $n$ em $L$.

::: teorema As duas versões do estoque são indistinguíveis
Se as gramas são números inteiros, qualquer sequência de chamadas a `guardar` e `total`, começando de um estoque novo, recebe as mesmas respostas nas duas classes.
:::

::: demonstracao
**Começo.** Lista vazia e dicionário vazio correspondem: toda soma é 0, e todo nome falta.

**Guardar conserva a correspondência.** Suponha que $L$ e $S$ correspondam e chame `guardar(n, g)`. Na lista, a soma de $n$ cresce $g$ e as outras ficam iguais. No dicionário, o valor de $n$ passa do antigo, ou 0, para o antigo mais $g$, e os outros ficam iguais. A correspondência continua.

**Total responde igual e não altera nada.** Se $L$ e $S$ correspondem, a soma das gramas de $n$ em $L$ é o valor de $S$ em $n$, ou 0 se faltar. É o que cada método devolve.

Por indução no número de chamadas, os depósitos correspondem em todo momento, e toda resposta de `total` é a mesma.
:::

```svg alt="Duas trilhas paralelas de três estados. Em cima, a lista vazia, com 200, e com 200 e 50. Embaixo, o dicionário vazio, com 200 e com 250. Linhas tracejadas ligam cada par e mostram o total igual" legenda="Leia da esquerda para a direita. Cada entrega move as duas trilhas, e a linha amarela, que é o total visto de fora, continua valendo para as duas."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="200" y="22" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">versão em lista</text><text x="200" y="226" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">versão em dicionário</text><rect x="12" y="34" width="108" height="40" rx="6" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="66" y="59" font-size="15" fill="#e6edf3" text-anchor="middle">[ ]</text><rect x="12" y="166" width="108" height="40" rx="6" fill="#2a1d3a" stroke="#c084fc" stroke-width="2" /><text x="66" y="191" font-size="15" fill="#e6edf3" text-anchor="middle">{ }</text><path d="M66.0 78.0L66.0 162.0" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><rect x="42" y="108" width="48" height="24" rx="6" fill="#0f1419" stroke="none" stroke-width="2" /><text x="66" y="126" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">0</text><path d="M121.0 54.0L137.0 54.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(136.0 54.0) rotate(0)"/><path d="M121.0 186.0L137.0 186.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(136.0 186.0) rotate(0)"/><text x="133" y="104" font-size="15" fill="#a9b7c6" text-anchor="middle">+200</text><text x="133" y="150" font-size="15" fill="#a9b7c6" text-anchor="middle">+200</text><rect x="146" y="34" width="108" height="40" rx="6" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="200" y="59" font-size="15" fill="#e6edf3" text-anchor="middle">[200]</text><rect x="146" y="166" width="108" height="40" rx="6" fill="#2a1d3a" stroke="#c084fc" stroke-width="2" /><text x="200" y="191" font-size="15" fill="#e6edf3" text-anchor="middle">200</text><path d="M200.0 78.0L200.0 162.0" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><rect x="176" y="108" width="48" height="24" rx="6" fill="#0f1419" stroke="none" stroke-width="2" /><text x="200" y="126" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">200</text><path d="M255.0 54.0L271.0 54.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(270.0 54.0) rotate(0)"/><path d="M255.0 186.0L271.0 186.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(270.0 186.0) rotate(0)"/><text x="267" y="104" font-size="15" fill="#a9b7c6" text-anchor="middle">+50</text><text x="267" y="150" font-size="15" fill="#a9b7c6" text-anchor="middle">+50</text><rect x="280" y="34" width="108" height="40" rx="6" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="334" y="59" font-size="15" fill="#e6edf3" text-anchor="middle">[200, 50]</text><rect x="280" y="166" width="108" height="40" rx="6" fill="#2a1d3a" stroke="#c084fc" stroke-width="2" /><text x="334" y="191" font-size="15" fill="#e6edf3" text-anchor="middle">250</text><path d="M334.0 78.0L334.0 162.0" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><rect x="310" y="108" width="48" height="24" rx="6" fill="#0f1419" stroke="none" stroke-width="2" /><text x="334" y="126" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">250</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M12 82H388"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M12 158H388"/></circle></svg>
```

Essa propriedade se chama **independência de representação**. Mitchell a estudou em uma linguagem com tipos: se há correspondência entre o comportamento das operações de duas implementações, a verificação de tipos garante que os programas não as distinguem [@mitchell1986]. Em Python essa garantia não vem da linguagem. Ela vale enquanto as pessoas respeitarem o sublinhado, e foi essa hipótese que o relatório quebrou.

## A prova falha com 0,1, e a falha ensina
O teorema diz "números inteiros". Veja o que acontece com décimos de grama:

```python rodar
class EstoqueLista:
    def __init__(self):
        self._itens = []

    def guardar(self, nome, gramas):
        self._itens.append((nome, gramas))

    def total(self, nome):
        return sum(g for n, g in self._itens if n == nome)


class EstoqueSoma:
    def __init__(self):
        self._itens = {}

    def guardar(self, nome, gramas):
        self._itens[nome] = self._itens.get(nome, 0) + gramas

    def total(self, nome):
        return self._itens.get(nome, 0)


for medida in [1, 0.1]:
    lista, soma = EstoqueLista(), EstoqueSoma()
    for _ in range(10):
        lista.guardar("cravo", medida)
        soma.guardar("cravo", medida)
    print(
        medida,
        lista.total("cravo"),
        soma.total("cravo"),
        lista.total("cravo") == soma.total("cravo"),
    )
```

Com 1 grama, tudo igual. Com 0,1, a lista responde `1.0` e o dicionário responde `0.9999999999999999`. Os dois somaram dez vezes o mesmo número na mesma ordem.

A causa é um detalhe interno da função `sum`. Desde o Python 3.12, na maioria das instalações, ela soma números com casas decimais por um método mais preciso [@pyfuncoes]. A classe do dicionário soma com `+`, um de cada vez, e acumula o arredondamento. No Python 3.11 as duas dariam a mesma resposta. Uma decisão escondida dentro da linguagem atravessou duas camadas e apareceu na tela.

O que fazer? Há três caminhos honestos:

1. escrever na interface que as gramas são inteiras, e recusar o resto;
2. usar um tipo exato, como `Decimal` ou inteiros em miligramas;
3. prometer só uma precisão, como "correto até o miligrama", e comparar assim.

O que não funciona é deixar a pergunta sem resposta. Alguém vai comparar com `==`.

## O que a interface promete é um conjunto de respostas
Os dois casos anteriores, a ordem dos giros e o arredondamento, têm a mesma forma. A interface deixou **mais de uma** resposta possível, e alguém contou com uma delas. Vale escrever isso com cuidado.

::: definicao Interface como conjunto de respostas
Uma interface diz quais pedidos aceita, o conjunto $A$, e, para cada pedido $x$ em $A$, quais respostas são permitidas, o conjunto $R(x)$. Uma implementação é correta quando sempre responde dentro de $R(x)$. Um usuário é correto quando só faz pedidos de $A$ e funciona com **qualquer** resposta de $R(x)$.
:::

::: teorema Que mudanças de interface não quebram nenhum usuário correto
Troque a interface $(A, R)$ por $(A', R')$. Todo usuário correto da antiga continua correto na nova se, e somente se, $A \subseteq A'$ e $R'(x) \subseteq R(x)$ para todo $x$ em $A$.
:::

::: demonstracao
**Se.** Um usuário correto da antiga só faz pedidos de $A$, que continuam aceitos. As respostas novas estão em $R'(x) \subseteq R(x)$, e ele funciona com todas as de $R(x)$. **Somente se.** Suponha que algum $x$ de $A$ não esteja em $A'$. O usuário que só pede $x$ era correto e deixou de ser. Suponha agora que exista $y$ em $R'(x)$ fora de $R(x)$. O usuário que pede $x$ e falha exatamente quando recebe $y$ era correto, porque $y$ não era permitido, e agora pode falhar.
:::

Em palavras: aceite mais, varie menos. É a mesma regra que diz quando uma peça substitui outra, em [aula:substituir]. O teorema tem uma letra miúda importante. Ele protege usuários **corretos**. Quem conta com uma resposta entre as várias permitidas não está protegido, e em geral não sabe disso.

O programa abaixo mostra como descobrir. A classe não promete ordem. Então, durante os testes, ela sorteia uma:

```python rodar
from random import Random


class Catalogo:
    def __init__(self, sorteio=None):
        self._nomes, self._sorteio = [], sorteio

    def incluir(self, nome):
        self._nomes.append(nome)

    def nomes(self):
        """Devolve os nomes. A ordem não é prometida."""
        resposta = list(self._nomes)
        if self._sorteio:
            self._sorteio.shuffle(resposta)
        return resposta


def primeiro(catalogo):
    return catalogo.nomes()[0]


def quantos(catalogo):
    return len(catalogo.nomes())


def testar(uso, certo, rodadas=100):
    falhas = 0
    for semente in range(rodadas):
        catalogo = Catalogo(Random(semente))
        for nome in ["feijão", "milho", "abóbora"]:
            catalogo.incluir(nome)
        falhas += uso(catalogo) != certo
    return falhas


comum = Catalogo()
for nome in ["feijão", "milho", "abóbora"]:
    comum.incluir(nome)
print("sem sorteio:", primeiro(comum), quantos(comum))
print("falhas de primeiro:", testar(primeiro, "feijão"), "em 100")
print("falhas de quantos:", testar(quantos, 3), "em 100")
```

A função `primeiro` passava sempre, porque a ordem de chegada se repetia. Com sorteio, falhou em 67 de 100 rodadas, perto dos dois terços esperados com três nomes. A função `quantos` só usa o que foi prometido e não falhou nenhuma vez.

## Esconder pode ser do tipo ou do objeto
A linha 17 põe as duas versões na mesma lista. William Cook explica por que isso não é óbvio: **objetos** e **tipos abstratos de dados** são coisas diferentes, embora muitos livros as tratem como uma só [@cook2009, seção 1]. As classes da previsão funcionam como objetos.

A diferença aparece quando uma operação precisa de dois estoques. Imagine `juntar(outro)`:

- em um **tipo abstrato**, há uma representação por vez, e a operação pode abrir os dois lados e usar um atalho veloz;
- em um **objeto**, cada um só conhece o próprio interior e precisa conversar com o outro pela interface pública. Versões diferentes convivem, e certos atalhos ficam impossíveis [@cook2009, seções 2 e 3].

| | Tipo abstrato | Objeto |
|---|---|---|
| duas representações no mesmo programa se misturam? | não | sim |
| pode olhar dentro do outro argumento? | sim | não |
| otimizar uma operação com dois valores | mais direto | exige ampliar a interface |

Se `EstoqueSoma.juntar` ler `outro._itens`, ela deixou de aceitar um `EstoqueLista`. O sublinhado foi respeitado aos olhos da classe e furado aos olhos do objeto.

## Quem fiscaliza a parede: o compilador, a execução ou o costume
Barbara Liskov separou as linguagens pelo momento da fiscalização. Na linguagem CLU, criada pelo grupo dela, o compilador recusa o acesso ao interior. Em Smalltalk, a recusa vem durante a execução. Outras não recusam. Nesse terceiro caso a parede depende de as pessoas lerem o código, e ela previu que isso piora depressa à medida que o programa é modificado [@liskov1987, p. 22].

O mesmo texto aponta uma porta que as linguagens deixam aberta: a herança. Uma subclasse costuma poder usar as variáveis e os métodos internos da classe de cima. Aí é preciso entender as duas juntas, e trocar uma obriga a rever a outra [@liskov1987, p. 23]. A aula [aula:heranca] parte desse ponto.

E quando a linguagem fiscaliza muito? Rust verifica o uso da memória na compilação e oferece uma saída, o bloco `unsafe`, para o que o compilador não consegue conferir. A recomendação é esconder esse bloco atrás de uma interface segura. Ian McCormack e colegas entrevistaram 19 pessoas que fazem isso e ouviram outras 160 em questionário [@mccormack2026].

- Entre quem publica uma interface segura por cima de código `unsafe`, 62% disseram que, na maioria das vezes ou sempre, as exigências cabem todas no sistema de tipos. Os demais dependem de algo que o compilador não vê.
- Só 58% costumam pôr verificações durante a execução nesses casos.
- Muitos dos entrevistados não tinham certeza de que a parede aguentava em todas as situações.

Os números estão na seção 5.5 da versão aberta [@mccormack2026, p. 21 a 23]. São respostas de quem se ofereceu para responder, e não defeitos contados. A conclusão que tiramos: a linguagem muda **onde** fica a confiança. Ela sai de todos os usuários e se concentra em quem escreveu o bloco. É um ganho grande, porque há menos linhas a revisar com cuidado. Não é o fim da confiança.

## O sublinhado, linha 3, é um aviso com regras próprias
O tutorial oficial diz que variáveis privadas, inacessíveis de fora do objeto, não existem em Python. Há uma convenção: um nome que começa com sublinhado deve ser tratado como parte não pública, sujeita a mudar sem aviso [@pyclasses, seção 9.6]. A PEP 8 chama o sublinhado único de indicador fraco de uso interno. Com dois, a linguagem troca o nome para incluir o da classe, e o motivo é evitar choque de nomes com subclasses. Quem insistir ainda entra [@pep8].

Uma máquina pode fiscalizar o combinado. Este programa lê o código dos outros arquivos e aponta quem toca no interior alheio:

```python rodar
import ast

fontes = {
    "estoque.py": "class Estoque:\n    def total(self):\n        return len(self._itens)\n",
    "relatorio.py": "def primeiro(estoque):\n    return estoque._itens[0]\n",
    "tela.py": "def mostrar(estoque):\n    print(estoque.total())\n",
}
for nome, texto in fontes.items():
    for no in ast.walk(ast.parse(texto)):
        if (
            isinstance(no, ast.Attribute)
            and no.attr.startswith("_")
            and not no.attr.startswith("__")
        ):
            dono = no.value.id if isinstance(no.value, ast.Name) else "?"
            if dono not in ("self", "cls"):
                print(f"{nome}, linha {no.lineno}: {dono}.{no.attr}")
```

A ideia é antiga. Em 1994, David Evans apresentou, no mestrado no MIT, um verificador para a linguagem C, que não tem tipos abstratos. Em um dos exemplos, uma única linha declarando que um tipo era abstrato fez o verificador apontar sete acessos diretos ao interior dele, em um programa que já existia [@evans1994, p. 55 e 56]. O nosso programa é bem mais fraco: ele olha só os nomes, e não sabe de que classe é cada objeto.

# quebre
## Com usuários suficientes, tudo o que se observa vira contrato
O relatório leu `_itens`, e a culpa parecia dele. Há um caso mais duro: quem só usa a interface pública também pode depender de um detalhe. Hyrum Wright, a partir de migrações em grande escala no Google, resumiu assim: quando uma interface tem usuários bastantes, alguém dependerá de cada comportamento observável, prometido ou não [@wright]. É uma observação de prática, sem medição publicada na página.

Uma conta simples mostra por que ela é plausível. Se cada usuário tem chance $q$, independente, de depender de certo detalhe, a chance de **ninguém** depender é $(1-q)^n$. Ela encolhe depressa.

```python rodar
from math import ceil, log

for q in [0.01, 0.001, 0.0001]:
    metade = ceil(log(0.5) / log(1 - q))
    quase_certo = ceil(log(0.01) / log(1 - q))
    print(f"1 em {round(1 / q)}: {metade} usuários para 50%, {quase_certo} para 99%")
```

Um detalhe que só um em mil usaria tem chance de 50% de já estar em uso quando você chega a 693 usuários. A hipótese de independência é generosa: quem copia exemplo da internet copia a dependência junto.

```svg alt="Um círculo pequeno com o que foi prometido dentro de um círculo grande com tudo o que se observa. Ordem, texto do erro, tempo e arredondamento ficam entre os dois" legenda="O círculo verde é o contrato. A faixa entre os dois círculos é o que ninguém prometeu e alguém pode estar usando."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><circle cx="130" cy="130" r="112" fill="#2b2114" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><circle cx="130" cy="146" r="66" fill="#13291f" stroke="#34d399" stroke-width="2.5"/><text x="130" y="142" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">prometido</text><text x="130" y="162" font-size="15" fill="#34d399" text-anchor="middle">total por nome</text><text x="130" y="52" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">observável</text><text x="262" y="59" font-size="15" fill="#e6edf3" text-anchor="start">ordem</text><path d="M254.0 54.0L196.0 72.0" fill="none" stroke="#facc15" stroke-width="2" /><text x="262" y="107" font-size="15" fill="#e6edf3" text-anchor="start">texto do erro</text><path d="M254.0 102.0L212.0 102.0" fill="none" stroke="#facc15" stroke-width="2" /><text x="262" y="155" font-size="15" fill="#e6edf3" text-anchor="start">tempo</text><path d="M254.0 150.0L212.0 150.0" fill="none" stroke="#facc15" stroke-width="2" /><text x="262" y="203" font-size="15" fill="#e6edf3" text-anchor="start">arredondamento</text><path d="M254.0 198.0L196.0 186.0" fill="none" stroke="#facc15" stroke-width="2" /><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" repeatCount="indefinite" path="M254 102H212"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" repeatCount="indefinite" path="M254 150H212"/></circle></svg>
```

Ordem dos itens, texto da mensagem de erro, tempo de resposta e casas decimais são os candidatos de sempre. Escrever no manual "não dependa disso" ajuda a explicar a quebra. Não a evita. Uma defesa melhor é variar de propósito o que você não promete, por exemplo devolvendo em ordem embaralhada nos testes.

## A observação tem números, ao menos em Java
A página de Wright não mede nada. Outros mediram um caso particular dela: testes que contam com uma ordem que a documentação de Java diz não garantir. A ferramenta NonDex faz com a biblioteca oficial o que o nosso `Catalogo` fez, e embaralha tudo o que não foi prometido.

- Em 2021, Zhang e colegas a rodaram em 200 projetos abertos e acharam 275 testes que falhavam por esse motivo. Percorrer `HashMap` ou `HashSet` respondia por 152, e listar os campos de uma classe, por 93 [@zhang2021, seção I].
- Em 2025, Ke e Marinov a rodaram em projetos maiores. Encontraram 734 testes assim em 31 dos 125 projetos que usavam Maven, e 267 em 25 dos 121 que usavam Gradle [@ke2025, p. 24].
- No mesmo trabalho, uma única suposição errada dentro da ferramenta Gradle explicava 109 dos 626 testes frágeis examinados em outros projetos [@ke2025, p. 24].

O último item é o mais instrutivo. A dependência não estava no código de quem sofria. Veio junto com uma ferramenta que todos usavam. A hipótese de independência da nossa conta falha exatamente assim.

Leia a proporção também. Os 734 testes estão entre 108 mil que passavam, menos de 1%. A maioria dos testes não conta com a ordem, ou conta e a ferramenta não viu. E são testes: em produção, a proporção pode ser outra.

Se os usuários dependem do que você não prometeu, os testes deles sabem mais do seu contrato do que os seus. Lingchao Chen e colegas usaram essa ideia: rodaram os testes de milhares de projetos clientes contra versões novas de bibliotecas. Acharam 97 defeitos de comportamento, 19 deles confirmados como desconhecidos até então [@chen2020].

## Vinte anos para fechar uma porta: o caso do Java
A classe `sun.misc.Unsafe` nasceu em 2002 para uso interno do Java. Na época, não havia como impedir que gente de fora a usasse, e seus métodos viraram ferramenta de bibliotecas que buscavam velocidade [@jep471].

- Em 2015, Mastrangelo e colegas analisaram 86.479 pacotes Java. Um quarto deles dependia de código de terceiros que usava esses recursos [@mastrangelo2015].
- Em 2021, o Java 17 fechou o acesso ao interior da plataforma, com exceção de alguns pontos críticos. `sun.misc.Unsafe` foi uma das exceções, porque ainda faltavam substitutos [@jep403].
- Em 2024, o Java 23 marcou para remoção os métodos de acesso à memória dessa classe, já com substitutos oficiais [@jep471].

A equipe do Java descreve o custo sem rodeios: o esforço de preservar interfaces internas para não quebrar os outros é esforço que deixa de ir para a evolução da plataforma [@jep403]. E a ordem que funcionou foi oferecer a pergunta que faltava, avisar, e só depois trancar. É o conserto desta aula, em escala de décadas.

## Quem fura a parede sofre? No Eclipse, depende
O Eclipse separa interfaces oficiais de internas pelo nome do pacote, e avisa que as internas podem sumir. Na tese dele, John Businge acompanhou 513 extensões, em 1.873 versões. Destas, 44% usavam alguma parte interna. Eram as maiores, e o motivo mais citado era que a interface oficial não oferecia o necessário [@businge2013, p. 428].

As que ficavam só nas interfaces oficiais continuavam compilando nas versões novas. As outras iam pior no conjunto. A surpresa: extensões **recentes** que usavam partes internas também iam muito bem, porque em geral dependiam de partes antigas, que já tinham parado de mudar [@businge2013, p. 428 e 429].

O nome `internal` diz "isto pode mudar", e não "isto vai mudar". Quem fura a parede faz uma aposta, e às vezes ganha. O problema é que só o dono do módulo sabe quais são as chances.

O dono pode aprender com isso. Hora, Valente, Robbes e Anquetil viram que, em cinco sistemas Java, 195 de 2.722 interfaces internas acabaram promovidas a públicas. As promovidas tinham mais usuários [@hora2016]. Um acesso interno muito repetido é um pedido: falta uma pergunta no balcão.

## Esconder a estrutura protege, esconder o motivo isola
A palavra "esconder" tem dois sentidos no trabalho, e eles costumam morar no mesmo módulo. Um é o desta aula: a decisão fica atrás da interface para poder mudar. O outro é humano: alguém sabe por que o número é aquele e não conta. A fábrica, as pessoas e os números a seguir são inventados.

Uma fábrica de tintas tem um módulo que todo mundo evita abrir. Ele responde a uma pergunta, "quantos gramas de cada pigmento para tantos litros desta cor?". Genival o escreveu há sete anos. Por dentro, há uma tabela de correções: cada lote de pigmento chega um pouco mais forte ou mais fraco, e a conta se ajusta.

Na sexta-feira, Genival trocou a tabela por outra mais rápida. Era direito dele, e a dosagem saiu perfeita. Na segunda, o relatório de Doroteia, do controle de qualidade, mostrava correção zero em tudo. O programa dela lia a tabela interna. O de compras e o do laboratório também.

Genival escreve: "a tabela é interna, vou trancar o acesso hoje". Doroteia responde ao grupo: "ele esconde tudo, sempre foi assim".

### Duas coisas trancadas na mesma gaveta
Quem lê a conversa escolhe um lado depressa. Separe antes o que está escondido:

| O que está escondido | Quem ganha com isso | Quem perde |
|---|---|---|
| A forma da tabela | todos: ela pôde mudar em um dia | ninguém, se a pergunta certa existir |
| A correção em vigor para um lote | ninguém | as três áreas, que precisam dela para trabalhar |
| O motivo de o azul ter 1,08 | ninguém | quem herdar o módulo, e Genival, que não pode adoecer nem mudar de área em paz |

Na primeira linha, Genival está certo. Na segunda, falta uma pergunta no balcão. A terceira é a que ninguém menciona. Doroteia já tinha perguntado do azul. A resposta foi "é complicado".

O que "é complicado" queria dizer? Genival tem uma explicação que não deu a ninguém: o 1,08 saiu de dois lotes medidos em 2019, em uma tarde corrida. Ele não sabe se ainda vale. Nas três vezes em que contou algo do módulo, foi chamado para explicar o erro de outra pessoa. Calar pareceu mais seguro. Doroteia, do lado dela, assina laudos com um número que não consegue justificar.

### O que a pesquisa chama de esconder
Catherine Connelly e colegas estudaram pessoas que ocultam de propósito o que um colega pediu. Encontraram três formas: responder de modo evasivo, justificar por que não vai contar e fingir que não sabe. A **desconfiança** previa as três, e cada uma tinha ainda causas próprias [@connelly2011]. Uma metanálise de 2023, com 131 estudos e 47.348 participantes, acrescenta um detalhe útil: esconder não é o contrário de compartilhar. As duas medidas não andam juntas [@skerlavaj2023]. Uma pessoa pode ajudar muito e, em um assunto, desviar.

Há também o achado que contraria o tom da mensagem de Doroteia. Quem recebeu a recusa nem sempre a viu como dano, e algumas formas de ocultar podem até melhorar a relação entre colegas [@connelly2014]. Lemos os resumos dos três. Eles sustentam uma distinção, e não um diagnóstico de Genival: dizer "isto eu não posso afirmar, e o motivo é este" é muito diferente de dizer "é complicado".

### Contar antes de trancar
Doroteia propõe uma contagem no lugar da briga. Em um mês, os três programas leram a tabela 41 vezes. Em 36, a pergunta era a mesma: qual correção vale para este lote? As outras 5 pediam o histórico, para auditoria.

Genival acrescenta duas perguntas à interface e mantém a tabela antiga por seis semanas, com aviso. Ele perde a liberdade de mexer na estrutura nesse período, e assume duas respostas que terá de manter por anos. As áreas perdem o atalho que respondia a qualquer curiosidade. E o motivo passa a ser escrito ao lado do número: "1,08, dois lotes de 2019, a confirmar". Essa linha é a mais cara para ele, porque mostra uma fragilidade com o seu nome. Doroteia oferece medir três lotes novos. Não é um favor: o laudo é dela.

::: exercicio A ficha do módulo
Escreva a ficha do módulo de dosagem em cinco linhas: o que ele esconde, por quê, a que perguntas responde, o que não promete e o que ainda não se sabe.
:::
::: solucao
Uma versão: "**Esconde** a forma como as correções são guardadas. **Porque** ela já mudou duas vezes e vai mudar de novo. **Responde** à dose por cor e litros, à correção em vigor de um lote e ao histórico de um lote. **Não promete** ordem nem tempo de resposta. **Não sabemos** se a correção do azul, 1,08, ainda vale: veio de dois lotes de 2019, e a qualidade mede três novos até dia 20."

**Correção, de 0 a 5.** Diz a decisão escondida, e não a função do módulo (1). O motivo fala de mudança, e não de proteção contra colegas (1). As perguntas são as que as áreas fazem de verdade (1). Há uma linha do que não se promete (1). A dúvida aparece com origem, responsável e data, sem culpar quem fez a conta (1).
:::

**Um degrau acima.** Uma principal trata cada leitura do interior alheio como pedido, e não como invasão. Quem dirige a área deveria se incomodar com outra coisa. Por sete anos, o módulo foi elogiado porque "nunca dá problema". Ninguém perguntou quem mais saberia mudá-lo. O silêncio de Genival foi premiado, até o dia em que virou acusação.

## Quantas mudanças quebram alguém: dois estudos do mesmo repositório
::: debate Raemaekers e colegas; Ochoa e colegas
O versionamento semântico promete que só um número principal novo quebra a interface pública [@semver]. Isso é respeitado?

**Raemaekers, van Deursen e Visser (2017)** compararam versões no Maven Central. Acharam ao menos uma mudança incompatível em 35,7% das versões secundárias e em 23,8% das correções, as secundárias quase empatadas com as principais, que tiveram 35,8% [@raemaekers2017, tabela 6].

**Ochoa e colegas (2022)** repetiram a pergunta com sete anos a mais de dados e outro protocolo. Concluíram que 83,4% das atualizações respeitam a regra, e que só 7,9% dos programas clientes são atingidos [@ochoa2022].

O que mudou entre os dois? O segundo estudo retirou pacotes que não são bibliotecas e partes marcadas como instáveis ou internas. O primeiro havia considerado desprezível a quantidade de pacotes internos [@raemaekers2017, seção 12.3]. A divergência é sobre o tema desta aula: **o que conta como interface?**
:::

Um estudo brasileiro chega à mesma questão pelo outro lado. Aline Brito e colegas detectaram mudanças suspeitas em bibliotecas Java e perguntaram a quem as fez. De 151 casos com resposta, só 59 foram reconhecidos como quebra. Muitos dos outros estavam em partes que os autores consideravam internas, sem que o nome avisasse [@brito2018, seção IV]. O segredo existia na cabeça de quem escreveu, e o usuário não tinha como saber.

## Pela rede, a parede é mais alta e o vazamento também
Um serviço chamado pela rede parece o esconderijo perfeito, porque ninguém consegue ler `_itens` do outro lado. Em compensação, quem fornece não vê o código de quem usa, e pode mudar a resposta com o programa do outro rodando.

Souhaila Serbout e Cesare Pautasso estudaram a história de 3.075 interfaces de rede descritas em um formato padrão. Delas, 927 nunca fizeram uma mudança incompatível. Entre as que fizeram, no melhor cenário, 517 sempre avisaram com um número de versão principal [@serbout2024]. Só 32% das versões secundárias traziam apenas mudanças compatíveis [@serbout2024, p. 9].

A classificação deles é uma aplicação do nosso teorema, com uma novidade. Dos 195 tipos de mudança, 33 ficaram como **indecidíveis**: a leitura da descrição não diz se quebram [@serbout2024, p. 5]. Acrescentar um campo à resposta é o caso típico. Se a interface disse "ignore campos que não conhece", o conjunto $R(x)$ já incluía respostas com campos a mais, e nada quebra. Se não disse, um usuário rigoroso pode recusar.

| Mudança na interface de rede | Pelo teorema |
|---|---|
| aceitar um parâmetro opcional novo | segura: aceita mais |
| tornar obrigatório um parâmetro que era opcional | quebra: aceita menos |
| deixar de devolver um campo prometido | quebra: responde fora do combinado |
| devolver um valor novo em uma lista fechada de situações | quebra |
| devolver um campo a mais | depende de a interface ter avisado |

E o que o usuário faz quando a resposta muda? Tiago Espinha e colegas alteraram as respostas recebidas por 48 aplicativos de celular. Um campo a mais não atrapalhou nenhum. Um campo a menos derrubou 10 [@espinha2014, seção IV]. Os aplicativos toleravam o que a regra manda tolerar. O estudo é de 2014, com aplicativos escolhidos pela popularidade.

Há um vazamento que o número de versão não pega. Se o serviço devolve a linha do banco de dados como ela está, cada coluna vira campo público, inclusive a que ninguém deveria ver. A resposta merece uma estrutura própria, escrita para a pergunta. Na tese de Serbout, essa separação entre a forma interna e a publicada aparece entre os padrões que permitem evoluir sem quebrar quem usa [@serbout2025, p. 160 do PDF]. A aula [aula:versaoapi] trata do que fazer quando a quebra é inevitável.

## A crítica: esconder também atrapalha
Ostermann e colegas escreveram a crítica mais direta que lemos. Eles não propõem abandonar a ocultação. Dizem que ela tem limites que o costume não discute [@ostermann2011].

- **Desempenho não cabe em uma interface curta.** Para quem se importa com tempo, memória ou arredondamento, a representação importa. Se a interface contar tudo isso, só uma implementação a satisfaz, e não resta o que esconder [@ostermann2011, seção 4.1].
- **Partes muito ligadas têm pouco a esconder.** O exemplo deles é o núcleo do Linux, em que memória e sistema de arquivos precisam conhecer um ao outro [@ostermann2011, seção 4.2].
- **Um corte só atende um ponto de vista.** O que é detalhe para um grupo é central para outro [@ostermann2011, seção 4.3]. Tarr e colegas já tinham argumentado que os métodos dominantes separam os assuntos em uma única dimensão, e que os problemas reais têm várias que se sobrepõem [@tarr1999].
- **É preciso adivinhar o futuro.** Esconder o que vai mudar supõe saber o que vai mudar [@ostermann2011, seção 4.4].

A tentativa de resolver o terceiro ponto criou um problema novo. A programação orientada a aspectos separa assuntos que atravessam o sistema, como registro e segurança. Alberto Costa Neto mostrou, no doutorado na UFPE, que ela pode quebrar a modularidade das classes, porque o aspecto depende de detalhes delas sem contrato. A proposta dele é escrever regras de projeto entre os dois lados e verificá-las [@costaneto2010]. Tirar a decisão de um lugar não dispensa combinar quem depende dela.

## Código escrito por modelos: a parede ainda serve?
Aqui há duas perguntas misturadas. Modelos **criam** boas paredes? E eles **precisam** delas?

Sobre a primeira, dois estudos de 2026. Zushuai Zhang e colegas pediram a três modelos um trabalho de pós-graduação em Java e compararam os projetos com os de estudantes de antes e de depois dos assistentes de código. Os projetos dos modelos tinham menos classes e menor acoplamento total. Parecia bom. Mas as classes que faltavam eram as que representavam conceitos do problema, e o que restava era, em média, maior e mais acoplado [@zhang2026oo, seção 5.1]. Um módulo que não existe não aparece como defeito em nenhuma medida.

Yue Cai Zhu e colegas mandaram um conjunto de agentes escrever cinco programas, em quatro etapas cada. O número de sinais de arquitetura ruim cresceu quase junto com o tamanho, com correlação de 0,94, e pedidos mais detalhados não ajudaram. Eles chamam de miragem modular o código separado em arquivos cujas partes continuam entrelaçadas [@zhu2026, seções 4.2 e 4.3]. Cuidado com o 0,94: é uma contagem, e programa maior tem mais de quase tudo. Foram 20 programas, de um modelo e uma ferramenta.

::: debate Wang e colegas; a resposta desta aula
**Wang e colegas (2026)** defendem, em um artigo de opinião, que a ocultação foi criada para a memória curta das pessoas. Um modelo lê muito mais de uma vez. Obrigá-lo a respeitar paredes seria vendá-lo, e ele inventaria desvios [@wang2026, p. 2 e 3].

**O que pesa contra.** Os próprios autores reconhecem que esses princípios também servem para controlar dependências, verificar e deixar partes evoluírem separadas [@wang2026, p. 2]. E o teorema desta aula não fala de memória. Ele diz quais trocas são seguras para **todos** os usuários, inclusive os que ninguém no projeto conhece. Um leitor que enxerga o repositório inteiro ainda não enxerga os programas dos outros.

**Onde há acordo possível.** Dentro de um repositório que o agente consegue ler e testar por completo, o argumento da memória enfraquece. Na fronteira com quem está fora, o da compatibilidade continua. Não encontramos nesta busca um experimento que compare os dois casos.
:::

## Defeitos de quem esconde demais
| Sinal | O que aconteceu | Conserto |
|---|---|---|
| classe com um método para cada atributo | há parede, e nenhuma decisão atrás dela | mostrar o dado, ou trocar os métodos por perguntas do problema |
| todo pedido novo muda a interface | a decisão escondida não era a que varia | refazer a lista de mudanças prováveis |
| usuários leem o banco de dados direto | falta uma pergunta no balcão | acrescentar a pergunta |
| cinco camadas que só repassam a chamada | cada parede custou e nenhuma guarda segredo | juntar camadas |

# agora
## Exercícios, do balcão à prova
::: exercicio Ache o segredo
Para cada módulo, diga qual decisão ele deveria esconder e um detalhe que costuma vazar: (a) envio de mensagens; (b) cálculo de frete; (c) busca de livros.
::: solucao
Uma resposta possível. (a) O fornecedor e o protocolo; vaza o código de erro do fornecedor. (b) A tabela e a fórmula; vaza o nome da transportadora dentro do valor devolvido. (c) O modo de indexar; vaza a sintaxe de consulta do mecanismo de busca, quando a tela a repassa sem traduzir.
:::
:::

::: exercicio Feche o vazamento
A classe `Estoque` da parte "Preveja" devolve o próprio dicionário. Proponha dois consertos e diga o que cada um ainda revela.
::: solucao
Devolver `dict(self._itens)` impede a alteração por fora, custa uma cópia, e ainda revela que há um dicionário com nomes e somas. Oferecer `nomes()` e `total(nome)`, com os nomes ordenados, revela menos: a versão em lista também consegue responder. A ordem alfabética vira promessa, então escreva-a de propósito ou diga que não há ordem.
:::
:::

::: exercicio O preço da interface
No modelo de opções, $\sigma = 100$ e $c = 5$ dão um ótimo de cerca de 16 módulos. (a) O que acontece se uma boa ferramenta reduzir $c$ à metade? (b) E se a área parar de mudar e $\sigma$ cair para 25?
::: solucao
(a) $N^* = \sigma^2/(8\pi c^2)$ depende de $1/c^2$, então metade do custo quadruplica o ótimo: perto de 64. (b) $\sigma$ caiu para um quarto, e o ótimo cai para 1/16 do anterior: cerca de 1. Em uma área parada, o modelo recomenda um módulo só.
:::
:::

::: exercicio Outra troca, outra prova
A `Agenda` do desafio guarda os dias em um conjunto. Escreva a correspondência para uma versão que guarda uma lista de 31 valores verdadeiros ou falsos e prove que `livre` e `marcar` respondem igual. Que hipótese é necessária?
::: solucao
Correspondência: o dia $d$ está no conjunto se, e somente se, a posição $d$ da lista é verdadeira. No começo, conjunto vazio e tudo falso correspondem. `livre(d)` responde o contrário da mesma condição nos dois. `marcar(d)`: se ocupado, ambos devolvem falso e nada muda; se livre, ambos devolvem verdadeiro, um inclui $d$ e o outro marca a posição $d$, e a correspondência se mantém. Por indução, as respostas são iguais. Hipótese: $1 \le d \le 31$. Com $d = 45$, o conjunto aceita e a lista falha. Com $d = 0$ ou negativo, a lista do Python pode aceitar e marcar a posição errada. O domínio faz parte da interface.
:::
:::

::: exercicio Quantas rodadas bastam
No programa que sorteia a ordem, com três nomes, um teste que exige um certo primeiro nome passa por sorte em 1 de cada 3 rodadas. (a) Qual a chance de ele passar em 5 rodadas seguidas? (b) Outro teste só falha em uma das 6 ordens possíveis. Quantas rodadas para ter 99% de chance de pegá-lo? (c) O que concluir de um teste que nunca falhou?
::: solucao
(a) $(1/3)^5 = 1/243$, cerca de 0,4%. (b) Ele passa com chance 5/6. É preciso $(5/6)^k \le 0{,}01$, e o menor inteiro é $k = 26$. (c) Que ele não depende da ordem com a frequência que você testou. Pode depender de outra coisa que o sorteio não varia, como o tempo ou o texto do erro.
:::
:::

::: exercicio Quem quebra
Um serviço de agenda responde a `livre(dia)` com `sim` ou `não`. Use o teorema das interfaces para julgar três mudanças: (a) passar a responder também `talvez`; (b) aceitar datas do ano seguinte, antes recusadas; (c) responder `não` para feriados, em que antes podia responder `sim` ou `não`.
::: solucao
(a) Quebra: `talvez` está fora do conjunto antigo, e quem tratava só dois casos falha. (b) Segura para usuários corretos: o conjunto de pedidos cresceu. Quem usava a recusa como sinal de "ano errado" sofre, se a recusa fazia parte do que foi prometido; nesse caso o pedido já era aceito, com a resposta "recusado", e a mudança quebra. (c) Segura: o conjunto de respostas encolheu. A discussão do item (b) mostra por que os erros também precisam estar na interface.
:::
:::

::: exercicio Nível de qualificação
Acrescente à interface do estoque a pergunta `entregas(nome)`, que devolve quantas entregas houve. (a) Prove que nenhuma implementação cujo estado dependa só da soma de cada nome consegue responder. (b) Generalize: que condição o estado de **qualquer** implementação precisa cumprir para uma interface dada? (c) O que isso diz sobre acrescentar perguntas a um módulo?
::: solucao
(a) Compare duas histórias: uma entrega de 250, e duas entregas de 200 e 50. As somas são iguais, logo o estado é o mesmo, e a resposta também seria. Mas as respostas certas são 1 e 2. Contradição.

(b) Diga que duas histórias são **equivalentes** quando nenhuma sequência de chamadas posteriores produz respostas diferentes depois de uma e de outra. Se duas histórias não equivalentes levassem ao mesmo estado, as chamadas seguintes responderiam igual, contra a definição. Logo uma implementação correta precisa de estados diferentes para histórias não equivalentes. O número de classes de equivalência é o mínimo de estados que a interface exige. É o mesmo raciocínio usado para achar o menor autômato que reconhece uma linguagem.

(c) Cada pergunta nova pode separar histórias antes equivalentes, e nunca as une. A interface maior exige lembrar mais e admite menos implementações. Acrescentar `entregas` elimina a versão que guarda só a soma. É a forma exata do aviso de Parnas: revelar mais do que o necessário restringe os sistemas que você pode construir.
:::
:::

## Um roteiro de pesquisa que cabe em um mês
**Pergunta.** Em projetos Python abertos, com que frequência o código de um pacote lê nomes com sublinhado de **outro** pacote, e o que acontece quando o outro muda?

1. Escolha 30 projetos com testes e dependências declaradas.
2. Adapte o programa da parte "Linha a linha" para apontar acessos a `_nome` que venham de outro pacote.
3. Confira à mão uma amostra de 100 acessos e calcule a precisão da ferramenta.
4. Atualize uma dependência por vez e rode os testes.
5. Compare a frequência de falhas entre dependências com e sem acesso ao interior.

**O que pode enganar você.** Python decide muita coisa na execução, então a leitura do código perde acessos. Projetos que invadem podem ser também os mais ativos. Teste que passa não prova que o comportamento ficou igual. **O que mudaria a conclusão.** Se as falhas forem parecidas nos dois grupos, como nas extensões recentes do Eclipse, o sublinhado avisa sobre um risco que raramente se realiza.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Situação |
|---|---|
| duas representações ligadas por uma correspondência são indistinguíveis | provado, dentro das hipóteses |
| cada pergunta a mais na interface nunca aumenta o conjunto de implementações possíveis | provado no exercício 8 |
| aceitar mais e variar menos não quebra nenhum usuário correto | provado; usuários reais nem sempre são corretos |
| o corte por decisões atinge menos módulos nas mudanças imaginadas por Parnas | demonstrado em um exemplo pequeno, escolhido por ele |
| usuários acabam dependendo de detalhes não prometidos | medido em testes de projetos Java e em extensões do Eclipse |
| modelos de linguagem criam módulos piores do que pessoas | dois estudos pequenos, com sinais na mesma direção |
| esconder decisões baixa o custo total de um projeto | plausível; não encontramos nesta busca um experimento que o meça diretamente |

O próprio Parnas chamou de julgamento subjetivo a afirmação de que o segundo corte é mais compreensível [@parnas1972, p. 1056].

## Problemas em aberto
::: aberto Perceber que o comportamento mudou
Uma revisão sistemática de 2026 reuniu 97 estudos sobre mudanças que quebram usuários. As ferramentas acertam muito quando a assinatura muda e cobrem pouco quando só o comportamento muda. A revisão lista esse ponto entre três desafios em aberto [@chen2026revisao]. É o caso do 0,1 desta aula: nenhuma assinatura mudou. Rodar os testes dos clientes, como fizeram Chen e colegas, já achou defeitos novos [@chen2020]. Não sabemos que parte do total isso alcança.

**Como investigar.** Pergunta: que parte das mudanças de comportamento os testes dos usuários encontram? Dado: pares de versões com mudança conhecida. Ameaça: só se conhecem as que alguém relatou.
:::

::: aberto Agentes de IA respeitam a parede?
Ferdous e colegas compararam 7.191 pedidos de mudança feitos por agentes com 1.402 feitos por pessoas em projetos Python. Em geração de código, os agentes quebraram menos a compatibilidade: 3,45% contra 7,40%. Em tarefas de manutenção, o risco deles subiu, com 6,72% em refatorações e 9,35% em tarefas de rotina [@ferdous2026]. A medida é estática e fala em quebras **potenciais**.

**Como investigar.** Pergunta: um guia de módulos no repositório reduz o acesso de agentes ao interior alheio? Método: as mesmas tarefas, com e sem o guia, em ordem sorteada. Ameaça: o agente pode já ter visto o repositório durante o treinamento.
:::

::: aberto Uma teoria para o que passa pela parede
Ostermann e colegas propõem procurar outras lógicas para falar de módulos, em que seja possível concluir algo e voltar atrás quando surge informação nova [@ostermann2011]. É um convite de pesquisa, e não um método pronto.

**Como investigar.** Pergunta: que suposições as pessoas fazem sobre um módulo sem que a interface as declare? Dado: perguntas em revisões de código e testes que falharam após uma troca interna.
:::

## Um guia de módulos em uma página
Este formato, inspirado no guia de Parnas, Clements e Weiss, cabe no `README` de um projeto pequeno:

| Módulo | Segredo | Perguntas que responde | O que ele não promete |
|---|---|---|---|
| estoque | como as entregas são guardadas | total por nome | ordem, histórico, tempo de resposta |
| agenda | onde os dias ficam | está livre? marcar | dias fora do mês |
| relatório | formato da página | mostrar o resumo do dia | posição das colunas |

A última coluna é a mais útil e a menos escrita. Ela responde, antes da discussão, o que fazer quando alguém depende de algo que nunca foi prometido.

1. Liste as decisões que podem mudar no próximo ano. Se a lista estiver vazia, não esconda nada.
2. Dê um dono a cada uma. Se duas decisões mudam sempre juntas, elas são uma só.
3. Escreva a interface com as palavras do problema e releia procurando palavras da solução.
4. Implemente de dois jeitos, nem que o segundo seja de brinquedo. O que não couber no segundo vazou.
5. Anote o que você não promete.
