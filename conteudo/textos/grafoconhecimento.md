# ideia
## Um grafo de conhecimento é uma lista de frases curtas que valem por um período
O mural da aula tem barbantes. No computador, cada barbante vira uma linha com cinco campos: quem, faz o quê, com quem, desde quando, até quando. O resto desta aula trata do que se ganha, e do que se arrisca, quando muitas dessas linhas são lidas em sequência.

::: definicao Grafo com tipos e períodos
Seja $V$ um conjunto de **pontos** e $T$ um conjunto de **tipos** de ligação. Um grafo com períodos é um conjunto finito de **ligações** $(u, t, v, s, e)$, em que $u, v \in V$, $t \in T$ e $s < e$. Cada uma afirma: "$u$ tem a relação $t$ com $v$ em todo instante $x$ com $s \le x < e$". A **foto** do instante $x$ é o conjunto dos trios $(u, t, v)$ das ligações que valem em $x$.
:::

O começo entra e o fim fica de fora, pela razão provada em [aula:scd]. O período aqui é o de **validade**, quando a frase vale no mundo. O dia em que alguém a registrou é outro dado, e mora com a fonte, em [aula:fatofonte].

Repare no que a definição não traz: nada diz o que "cuida de" significa. Isso é trabalho da ontologia, em [aula:ontologia]. O grafo guarda quem está ligado a quem. A ontologia diz o que a ligação quer dizer.

## O nome ficou famoso em 2012, e a definição continua em disputa
A expressão aparece na literatura desde pelo menos 1972. O uso atual vem de 2012, quando o Google anunciou o seu; outras empresas seguiram com anúncios próprios [@hogan2021, p. 1 da versão do arXiv]. Hogan e colegas avisam que a definição é contestada, com propostas que se contradizem. Eles adotam uma inclusiva: um grafo de dados destinado a acumular e transmitir conhecimento do mundo real, com pontos que representam coisas de interesse e ligações que representam relações entre elas [@hogan2021, p. 2 da versão do arXiv].

A palavra "destinado" pesa. Pela definição deles, o que separa um grafo de conhecimento de outro grafo qualquer é a **intenção**, e não a tecnologia. Uma tabela de cinco colunas serve. Um banco especializado sem ninguém que responda pelas frases não serve.

## Três famílias guardam a mesma frase, e discordam sobre onde pôr a data
| Família | Como guarda "Rui cuida da catraca" | Onde vai o período |
|---|---|---|
| Trios (RDF) | três partes: sujeito, predicado, objeto | fora do trio, por algum truque |
| Grafo de propriedades | a ligação tem identidade e campos próprios | nos campos da ligação |
| Tabela relacional | uma linha | em duas colunas |

O modelo de trios é declaradamente **atemporal**: um grafo RDF é uma foto parada [@rdf12, seção 1.6]. Para falar *sobre* uma frase, é preciso transformá-la em coisa. Hogan e colegas mostram três maneiras de fazer isso com pontos extras, e outras três em que a própria ligação recebe um nome ou campos [@hogan2021, p. 21 e 22 da versão do arXiv]. Em 2007, Gutierrez, Hurtado e Vaisman propuseram pôr o tempo dentro do modelo, com ligações etiquetadas por intervalos, e mostraram que isso não acrescenta custo assintótico à dedução; lemos o resumo [@gutierrez2007].

A versão 1.2 do RDF, ainda em fase de candidata a recomendação em novembro de 2026, permite citar um trio dentro de outro. Um detalhe dela vale para qualquer sistema: a frase citada **não** está sendo afirmada [@rdf12, seção 1.5]. "Beto disse que Rui cuida da catraca" registra o que Beto disse. A cena desta aula nasce de alguém que perdeu essa distinção.

## Vizinhos com que se confunde
- **Linhagem**, em [aula:catalogo]: é um grafo com um tipo de ligação só, "foi feito de". A busca com memória e a sua prova estão lá.
- **Organograma**: uma árvore, em que cada pessoa tem uma chefia. Aqui a mesma pessoa pode ter dez ligações de seis tipos.
- **Banco de grafos**: é um programa. O grafo de conhecimento é um conteúdo, e pode morar em um banco relacional, como a seção sobre desempenho discute.
- **Rede social**: responde quem conversa com quem. Usá-la para medir gente é outro assunto, com outros cuidados, em [aula:metricaspessoas].

# imagine
## O mural acerta a etiqueta e esconde quem prendeu o barbante
O mural acerta três coisas. O tipo está na cor. O período está na etiqueta. E trocar de treinadora acrescenta um barbante em vez de arrancar outro.

Ele engana em três pontos.

**No mural, você vê a parede inteira.** Com três fotos, ninguém confunde "treina" com "mora perto". Com 60 mil fotos, só se enxerga o que a pergunta traz. Um tipo esquecido na consulta não aparece como barbante de cor errada. Aparece como um nome a mais em uma lista.

**No mural, quem prende o barbante costuma estar na foto.** Em um sistema, uma pessoa pode ganhar uma ligação sem saber. Alguém rodou um programa que leu o histórico e concluiu.

**Barbante que falta não chama atenção.** Uma foto sem fio pode ser alguém que não treina ninguém, ou alguém que ninguém perguntou. As duas leituras, de mundo fechado e de mundo aberto, estão em [aula:ontologia]. Para este assunto, guarde a regra curta: "sem responsável registrado" e "sem responsável" são frases diferentes, e a tela deve mostrar a primeira.

# preveja
## "Se estão a dois passos, têm a ver"
Dois passos parecem pouco. Rui participou de um projeto, Noa também, logo os dois se conhecem. A intuição funciona até aparecer um ponto ligado a todo mundo.

::: experimento Um ponto comum liga quase todos a quase todos
São 200 pessoas em 40 projetos de cinco. Depois entra uma lista de avisos com todas elas. O programa conta os pares de pessoas que têm um ponto em comum. Anote um palpite para a segunda linha.
```python rodar
def pares_a_dois_passos(grupos):
    vizinhos = {}
    for membros in grupos:
        for p in membros:
            vizinhos.setdefault(p, set()).update(membros - {p})
    return sum(len(v) for v in vizinhos.values()) // 2


projetos = [set(range(i, i + 5)) for i in range(0, 200, 5)]
todos = [set(range(200))]
print("só projetos:", pares_a_dois_passos(projetos))
print("com a lista de avisos:", pares_a_dois_passos(projetos + todos))
```
:::

Um ponto com $d$ vizinhos cria até $d(d-1)/2$ pares a dois passos. Com 5, são 10. Com 200, são 19.900. Um único ponto novo multiplicou os pares por quase 50, e nenhuma informação útil entrou.

```svg alt="À esquerda, nove pessoas em três grupos de três; à direita, as mesmas nove ligadas a um ponto central" legenda="As mesmas nove pessoas. Três grupos pequenos dão 9 pares próximos. Um ponto comum a todas dá 36, e nenhum deles diz nada."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><path d="M50 40L73 79" stroke="#6aaeff" stroke-width="2"/><path d="M73 79L27 79" stroke="#6aaeff" stroke-width="2"/><path d="M27 79L50 40" stroke="#6aaeff" stroke-width="2"/><circle cx="50" cy="40" r="7" fill="#6aaeff"/><circle cx="73" cy="79" r="7" fill="#6aaeff"/><circle cx="27" cy="79" r="7" fill="#6aaeff"/><path d="M140 40L163 79" stroke="#6aaeff" stroke-width="2"/><path d="M163 79L117 79" stroke="#6aaeff" stroke-width="2"/><path d="M117 79L140 40" stroke="#6aaeff" stroke-width="2"/><circle cx="140" cy="40" r="7" fill="#6aaeff"/><circle cx="163" cy="79" r="7" fill="#6aaeff"/><circle cx="117" cy="79" r="7" fill="#6aaeff"/><path d="M95 124L118 163" stroke="#6aaeff" stroke-width="2"/><path d="M118 163L72 163" stroke="#6aaeff" stroke-width="2"/><path d="M72 163L95 124" stroke="#6aaeff" stroke-width="2"/><circle cx="95" cy="124" r="7" fill="#6aaeff"/><circle cx="118" cy="163" r="7" fill="#6aaeff"/><circle cx="72" cy="163" r="7" fill="#6aaeff"/><path d="M200 20V200" stroke="#334155" stroke-width="2" stroke-dasharray="5 5"/><path d="M300 106L368 106" stroke="#fb8b8b" stroke-width="2"/><circle cx="368" cy="106" r="7" fill="#6aaeff"/><path d="M300 106L352 150" stroke="#fb8b8b" stroke-width="2"/><circle cx="352" cy="150" r="7" fill="#6aaeff"/><path d="M300 106L312 173" stroke="#fb8b8b" stroke-width="2"/><circle cx="312" cy="173" r="7" fill="#6aaeff"/><path d="M300 106L266 165" stroke="#fb8b8b" stroke-width="2"/><circle cx="266" cy="165" r="7" fill="#6aaeff"/><path d="M300 106L236 129" stroke="#fb8b8b" stroke-width="2"/><circle cx="236" cy="129" r="7" fill="#6aaeff"/><path d="M300 106L236 83" stroke="#fb8b8b" stroke-width="2"/><circle cx="236" cy="83" r="7" fill="#6aaeff"/><path d="M300 106L266 47" stroke="#fb8b8b" stroke-width="2"/><circle cx="266" cy="47" r="7" fill="#6aaeff"/><path d="M300 106L312 39" stroke="#fb8b8b" stroke-width="2"/><circle cx="312" cy="39" r="7" fill="#6aaeff"/><path d="M300 106L352 62" stroke="#fb8b8b" stroke-width="2"/><circle cx="352" cy="62" r="7" fill="#6aaeff"/><circle cx="300" cy="106" r="17" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M368 106L300 106L248 62"/></circle><g font-size="16" fill="#e6edf3" text-anchor="middle"><text x="98" y="220">9 pares</text><text x="300" y="220">36 pares</text></g><text x="300" y="24" font-size="15" fill="#facc15" text-anchor="middle">lista de avisos</text></svg>
```

Pontos assim existem em toda organização: o prédio, a lista geral, o sistema de crachá, a empresa. Três saídas, em ordem de preferência. Dê um tipo próprio a essas ligações e não as percorra. Se precisar percorrer, exija que o ponto do meio tenha poucos vizinhos. Se não puder, mostre ao lado de cada resposta por onde o caminho passou.

## "A resposta certa são todos os caminhos"
Outra intuição cara é pedir "todos os caminhos entre A e B". Em geral, a pessoa quer saber **se** há caminho, ou **quais pontos** se alcançam. O número de caminhos cresce de um jeito que essas perguntas não crescem.

::: experimento Muitos caminhos, uma resposta
Cada losango oferece duas passagens. O programa lista todos os caminhos do primeiro ao último ponto.
```python rodar
import networkx as nx


def rede(losangos):
    g = nx.MultiDiGraph()
    for i in range(losangos):
        for meio in ("a", "b"):
            g.add_edge(i, f"{meio}{i}")
            g.add_edge(f"{meio}{i}", i + 1)
    return g


def contar(losangos):
    g = rede(losangos)
    return g.number_of_edges(), sum(1 for _ in nx.all_simple_paths(g, 0, losangos))


for n in (3, 6, 12):
    ligacoes, caminhos = contar(n)
    print(n, "losangos:", ligacoes, "ligações,", caminhos, "caminhos")
```
:::

São $2^n$ caminhos para $4n$ ligações. Com 40 losangos, ou 160 ligações, seriam mais de um trilhão. A pergunta "dá para chegar?" continua custando 160 passos.

Isso já derrubou o rascunho de uma norma. Em 2012, Arenas, Conca e Pérez mostraram que uma versão do SPARQL 1.1, a linguagem de consulta do RDF, obrigava a contar caminhos, e que por isso qualquer programa fiel a ela teria desempenho ruim até em casos pequenos. O defeito estava na especificação, e não nos programas; lemos o resumo [@arenas2012]. O texto final passou a devolver pares de pontos, sem contar repetições, nos caminhos de tamanho livre [@angles2017, p. 26 e 32 da versão do arXiv].

## "Se a consulta voltou vazia, ninguém cuida"
A terceira previsão ruim troca ausência de registro por ausência no mundo. Na dúvida, faça a consulta devolver três valores: um nome, "sem responsável, confirmado em tal data" ou "sem registro". O segundo só existe se alguém perguntou.

# rodar
## A pergunta é um pequeno roteiro de tipos
O desafio da aula pediu quem avisar quando a "Decisão 7" sai. O programa andou por `altera`, depois por `alimenta`, uma vez, e procurou quem cuida. E se o sistema de bilhetes alimentar outro, que alimenta um terceiro? A pergunta completa é: siga `altera`, depois `alimenta` **quantas vezes der**, depois `cuida_de` ao contrário.

Escreve-se assim: `altera · alimenta* · cuida_de⁻`. O asterisco quer dizer "zero ou mais vezes". O sinal de menos quer dizer "na contramão". É uma expressão regular, como as que procuram texto, só que lida sobre as ligações de um caminho. Mendelzon e Wood estudaram esse tipo de pergunta em 1989, a partir de uma linguagem em que a consulta era desenhada na tela [@mendelzon1989, p. 185].

Para responder, leve dois marcadores ao mesmo tempo: em que **ponto** você está e em que **parte do roteiro**. O programa anda pelos pares (ponto, estado) e nunca repete um par.

::: experimento Quem avisar, com um ciclo no meio
O repasse realimenta a catraca, então há uma volta. Preveja: o programa termina?
```python rodar
from collections import deque

arestas = [
    ("Decisão 7", "altera", "Catraca"),
    ("Catraca", "alimenta", "Bilhetes"),
    ("Bilhetes", "alimenta", "Repasse"),
    ("Repasse", "alimenta", "Catraca"),
    ("Rui", "cuida_de", "Catraca"),
    ("Noa", "cuida_de", "Bilhetes"),
    ("Íris", "cuida_de", "Repasse"),
    ("Rui", "conhece", "Téo"),
]
# estado: lista de (tipo, sentido, próximo estado)
roteiro = {
    0: [("altera", "ida", 1)],
    1: [("alimenta", "ida", 1), ("cuida_de", "volta", 2)],
    2: [],
}


def responder(inicio, final=2):
    fila, vistos = deque([(inicio, 0)]), {(inicio, 0)}
    while fila:
        ponto, estado = fila.popleft()
        for tipo, sentido, proximo in roteiro[estado]:
            for de, t, para in arestas:
                sai, chega = (de, para)
                if sentido == "volta":
                    sai, chega = (para, de)
                novo = (chega, proximo)
                serve = t == tipo and sai == ponto
                if serve and novo not in vistos:
                    vistos.add(novo)
                    fila.append(novo)
    return sorted(p for p, e in vistos if e == final), len(vistos)


nomes, pares = responder("Decisão 7")
print("avisar:", nomes)
print("pares (ponto, estado) visitados:", pares)
```
:::

Termina, com sete pares. Téo ficou de fora, embora esteja a um passo de Rui, porque `conhece` não faz parte do roteiro. É a diferença entre "ligado a" e uma pergunta.

## O roteiro duplo sempre termina e sempre acerta
::: teorema Resposta em tempo proporcional ao grafo vezes o roteiro
Seja $G$ um grafo finito com $m$ ligações e um roteiro com $q$ estados e $k$ passos. A busca acima devolve exatamente os pontos $v$ para os quais existe um caminho do início até $v$ que cumpre o roteiro. Com as ligações agrupadas por ponto, ela examina no máximo $m \cdot k$ combinações, com ou sem ciclos.
:::
::: demonstracao
Monte outro grafo. Os pontos dele são os pares (ponto, estado). Há uma ligação de $(u, i)$ para $(v, j)$ quando $G$ tem uma ligação de $u$ a $v$, no sentido pedido, com um tipo que leva o roteiro do estado $i$ ao $j$.

Um caminho em $G$ que cumpre o roteiro dá, passo a passo, um caminho no grafo novo que termina no estado final. E um caminho no grafo novo, esquecendo os estados, dá um caminho em $G$ que cumpre o roteiro. Então a pergunta virou alcance simples no grafo novo, e a busca com memória o resolve, como provado em [aula:catalogo].

Cada ligação do grafo novo vem de uma ligação de $G$ com um passo do roteiro, e portanto há no máximo $m \cdot k$. A busca olha cada uma no máximo uma vez.
:::

Leia o que a prova usou: o caminho **pode repetir pontos**. Essa liberdade parece um descuido e é o que mantém a conta barata.

## Proibir a repetição muda a dificuldade, e não só a resposta
Muita gente pede "caminhos sem voltar ao mesmo ponto", porque uma rota de viagem que passa duas vezes na mesma cidade é estranha. Angles e colegas listam quatro regras em uso, e elas dão respostas diferentes para a mesma pergunta [@angles2017, p. 24 e 25 da versão do arXiv]:

| Regra | O que aceita | Com um ciclo no grafo |
|---|---|---|
| Qualquer caminho | tudo | infinitos caminhos, finitos pontos alcançados |
| Mais curto | só os de tamanho mínimo | finito |
| Sem repetir ponto | cada ponto uma vez | finito |
| Sem repetir ligação | cada ligação uma vez | finito |

Mendelzon e Wood se surpreenderam ao descobrir o preço da terceira. Dado um roteiro tão curto quanto "um número par de ligações do tipo zero", decidir se existe um caminho **sem repetir ponto** entre dois lugares é NP-completo [@mendelzon1989, p. 187]. Ninguém conhece método que escape do crescimento explosivo em todos os casos. A pergunta com repetição permitida custa $m \cdot k$.

A lição prática cabe em uma pergunta para quem pede: "você precisa da rota ou da lista de quem está no fim dela?". Para avisar gente, a lista serve, e a repetição não atrapalha.

As linguagens novas deixaram a escolha à vista. O padrão de busca comum ao SQL/PGQ, que acrescenta grafos ao SQL, e à linguagem GQL exige que um pedido de tamanho livre venha com um limite, como "sem repetir ligação" ou "um dos mais curtos", justamente porque sem ele a consulta poderia não terminar [@deutsch2022, p. 17 e 18 da versão do arXiv]. Lemos o artigo de quem participou do desenho, anterior à publicação das normas. O trecho abaixo mostra a forma, com nomes nossos, e **não foi executado nesta aula**:

```sql
-- quem avisar, em SQL com grafo (SQL/PGQ)
SELECT DISTINCT pessoa
FROM GRAPH_TABLE (empresa
  MATCH ANY SHORTEST
    (d IS decisao)-[IS altera]->(s1 IS sistema)
    -[IS alimenta]->*(s2 IS sistema)<-[IS cuida_de]-(p IS pessoa)
  WHERE d.nome = 'Decisão 7'
  COLUMNS (p.nome AS pessoa));
```

# linhas
## As linhas 4 a 6 escondem uma troca silenciosa
As três primeiras ligações da aula usam `key` para guardar o tipo. O NetworkX trata `key` como **identidade** da ligação entre aqueles dois pontos. Lia cuidou da catraca até março, Rui assumiu, e em setembro Lia voltou.

::: experimento A história que se apagou sozinha
Preveja quantas ligações aparecem no primeiro grafo.
```python rodar
import networkx as nx

g = nx.MultiDiGraph()
g.add_edge("Lia", "Catraca", key="cuida_de", desde="2025-01", ate="2026-03")
g.add_edge("Rui", "Catraca", key="cuida_de", desde="2026-03", ate="2026-09")
g.add_edge("Lia", "Catraca", key="cuida_de", desde="2026-09", ate="9999-12")
for de, _, tipo, d in g.in_edges("Catraca", keys=True, data=True):
    print(de, tipo, d["desde"], d["ate"])

h = nx.MultiDiGraph()
for de, desde, ate in [
    ("Lia", "2025-01", "2026-03"),
    ("Rui", "2026-03", "2026-09"),
    ("Lia", "2026-09", "9999-12"),
]:
    h.add_edge(de, "Catraca", key=("cuida_de", desde), ate=ate)
print("com o início na chave:", h.number_of_edges(), "ligações")
```
:::

Duas, e não três. A volta de Lia escreveu por cima da primeira temporada dela, sem aviso. Perguntado sobre fevereiro de 2025, o grafo responde que ninguém cuidava.

O defeito não é do NetworkX. Hogan e colegas mostram o mesmo buraco com um exemplo político: uma pessoa que presidiu o Chile duas vezes. Em uma representação que não dá identidade à ligação, os quatro anos, dois de começo e dois de fim, ficam soltos, e ninguém sabe qual começo casa com qual fim [@hogan2021, p. 22 da versão do arXiv]. A regra que sai daí: **a identidade de uma ligação com período inclui o começo do período.** Em tabela, é a chave `(de, tipo, para, desde)`.

## Um caminho de frases verdadeiras pode nunca ter existido
A linha 10 filtra cada ligação pelo mês. Com um passo, resolve. Com vários, surge uma pergunta nova: as frases do caminho valeram **ao mesmo tempo**?

A catraca alimentou o sistema de bilhetes de junho de 2025 a janeiro de 2026. Noa cuida dos bilhetes desde março. A "Decisão 7" altera a catraca desde abril. Cada frase é verdadeira. Quem seguir as três liga para Noa por um cano que foi desligado antes de ela chegar.

::: teorema Quando um caminho existiu
Os períodos $[s_1, e_1), \dots, [s_k, e_k)$ têm um instante em comum se, e só se, $\max_i s_i < \min_i e_i$. Nesse caso, os instantes comuns formam exatamente o período $[\max_i s_i, \min_i e_i)$. Além disso, há um instante comum a todos sempre que cada **dupla** tiver um instante comum.
:::
::: demonstracao
Um instante $x$ está em todos os períodos quando $s_i \le x$ e $x < e_i$ para todo $i$, ou seja, quando $\max_i s_i \le x < \min_i e_i$. Existe um $x$ assim se, e só se, $\max_i s_i < \min_i e_i$. Isso prova as duas primeiras frases.

Para a última, seja $a$ o período de maior começo e $b$ o de menor fim. Se $a$ e $b$ têm um instante comum, pela primeira parte $s_a < e_b$. Mas $s_a = \max_i s_i$ e $e_b = \min_i e_i$, e a condição para todos está cumprida.
:::

A última frase tem utilidade própria: em uma linha do tempo, conferir dois a dois é suficiente. Em um plano isso é falso, porque três círculos podem se cruzar dois a dois sem ponto comum.

```svg alt="Três barras no tempo: altera a partir de abril, alimenta até fevereiro, cuida de a partir de março; não há mês comum às três" legenda="Procure uma linha vertical que cruze as três barras. Não há. O teste é comparar o maior começo com o menor fim."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><rect x="222" y="26" width="28" height="140" fill="#3a2f12"/><text x="100" y="57" font-size="16" fill="#c084fc" text-anchor="end">altera</text><rect x="250" y="40" width="126" height="24" rx="4" fill="#c084fc"/><text x="100" y="101" font-size="16" fill="#6aaeff" text-anchor="end">alimenta</text><rect x="110" y="84" width="112" height="24" rx="4" fill="#6aaeff"/><text x="100" y="145" font-size="16" fill="#34d399" text-anchor="end">cuida de</text><rect x="236" y="128" width="140" height="24" rx="4" fill="#34d399"/><path d="M222 26V166" stroke="#fb8b8b" stroke-width="3"/><path d="M250 26V166" stroke="#facc15" stroke-width="3"/><g font-size="15"><text x="218" y="188" fill="#fb8b8b" text-anchor="end">menor fim: fev</text><text x="254" y="188" fill="#facc15">maior começo: abr</text></g><text x="200" y="218" font-size="16" fill="#e6edf3" text-anchor="middle">o fim vem antes: o caminho nunca existiu</text></svg>
```

Para a consulta, leve o período junto e aperte-o a cada passo, com o maior começo e o menor fim.

::: experimento O caminho carrega o próprio período
Olhe a coluna `leitura`. A linha de Noa junta três frases verdadeiras.
```sql rodar
create table liga (
  de text, tipo text, para text, desde text, ate text);
insert into liga values
 ('Decisão 7', 'altera',   'Catraca',  '2026-04', '9999-12'),
 ('Catraca',   'alimenta', 'Bilhetes', '2025-06', '2026-02'),
 ('Catraca',   'alimenta', 'Painel',   '2026-01', '9999-12'),
 ('Noa',       'cuida_de', 'Bilhetes', '2026-03', '9999-12'),
 ('Íris',      'cuida_de', 'Painel',   '2025-01', '2026-08'),
 ('Beto',      'cuida_de', 'Painel',   '2026-08', '9999-12');
with recursive alcance as (
  select para as ponto, desde, ate from liga
  where de = 'Decisão 7' and tipo = 'altera'
  union
  select l.para, greatest(a.desde, l.desde), least(a.ate, l.ate)
  from alcance a join liga l
    on l.de = a.ponto and l.tipo = 'alimenta')
select a.ponto, l.de as pessoa,
       greatest(a.desde, l.desde) as desde,
       least(a.ate, l.ate) as ate,
       case when greatest(a.desde, l.desde) < least(a.ate, l.ate)
            then 'avisar' else 'nunca existiu' end as leitura
from alcance a join liga l
  on l.para = a.ponto and l.tipo = 'cuida_de'
order by a.ponto, pessoa;
```
:::

O resultado traz mais do que nomes. Íris deve ser avisada se a mudança sair até julho, e Beto, a partir de agosto. A resposta de um grafo com períodos é uma lista de pares (quem, quando). Para uso real, corte os períodos vazios dentro da recursão, e não no fim, para não carregar caminhos mortos.

::: limite Dois sentidos de "caminho no tempo"
Esta seção exige que tudo valha **junto**: serve para responsabilidade, vigência, contrato. Em [aula:catalogo], o caminho exige que as datas venham **em ordem**: o dado saiu de um lugar na segunda e chegou a outro na terça. Uma pergunta sobre quem responde usa o primeiro. Uma pergunta sobre o que contaminou o quê usa o segundo. O mesmo grafo aceita as duas, e trocar uma pela outra dá respostas plausíveis e erradas.
:::

## Levar o período não faz a busca explodir
Com a data no estado, o mesmo ponto pode ser alcançado com vários períodos. Quantos? Se fossem infinitos, um ciclo prenderia a busca.

::: teorema Poucos períodos são possíveis
Em um grafo com $m$ ligações, um caminho a partir do início só pode ter um de $m^2$ períodos, além do período inteiro do caminho vazio. A busca que guarda pares (ponto, período) e descarta períodos vazios visita no máximo $|V|\,m^2 + 1$ pares, mesmo com ciclos. Ela devolve, para cada ponto, exatamente os instantes em que ele era alcançável.
:::
::: demonstracao
O período de um caminho não vazio é $[\max s_i, \min e_i)$. O começo é o começo de alguma ligação, e o fim é o fim de alguma. Há $m$ escolhas para cada um. Com $|V|$ pontos e o par inicial, sai o teto, e a memória impede repetir um par.

Se a busca chega a $v$ com o período $P$, há um caminho cujas ligações valem todas em cada $x \in P$, e então $v$ era alcançável em $x$. Na outra direção, se $v$ era alcançável em $x$, tome um caminho da foto de $x$. Cada pedaço inicial dele tem um período que contém $x$, portanto não vazio, e a busca o segue até o fim.
:::

::: experimento A prova contra 300 redes sorteadas
A segunda função refaz a busca mês a mês, sem usar períodos. As duas precisam concordar.
```python rodar
import random


def por_periodos(ligacoes, inicio):
    fila = [(inicio, "0000", "9999")]
    vistos = set(fila)
    while fila:
        ponto, a, b = fila.pop()
        for de, para, desde, ate in ligacoes:
            novo = (para, max(a, desde), min(b, ate))
            vale = de == ponto and novo[1] < novo[2]
            if vale and novo not in vistos:
                vistos.add(novo)
                fila.append(novo)
    return vistos


def por_mes(ligacoes, inicio, meses):
    certo = set()
    for m in meses:
        vistos, fila = {inicio}, [inicio]
        while fila:
            p = fila.pop()
            for de, para, desde, ate in ligacoes:
                vale = de == p and desde <= m < ate
                if vale and para not in vistos:
                    vistos.add(para)
                    fila.append(para)
        certo |= {(p, m) for p in vistos}
    return certo


def conferir(rodadas):
    sorteio, iguais, maior = random.Random(3), 0, 0
    meses = [f"{m:04}" for m in range(12)]
    for _ in range(rodadas):
        ligacoes = []
        for _ in range(9):
            i, j = sorted(sorteio.sample(range(13), 2))
            de, para = sorteio.sample("ABCDE", 2)
            ligacoes.append((de, para, f"{i:04}", f"{j:04}"))
        pares = por_periodos(ligacoes, "A")
        maior = max(maior, len(pares))
        a = {(p, m) for p, s, e in pares for m in meses if s <= m < e}
        iguais += a == por_mes(ligacoes, "A", meses)
    return iguais, maior


iguais, maior = conferir(300)
print(iguais, "de 300 redes deram o mesmo resultado")
print("maior número de pares:", maior, "| teto:", 5 * 9 * 9 + 1)
```
:::

O teto é folgado: 406 pares possíveis, e a pior rede usou 33. O modelo e as redes são desta aula. Em dados reais, em que quase tudo começa em poucas datas, a folga tende a ser maior ainda.

# quebre
## Um engano por dez mil comparações cola a empresa inteira
O erro da aula mistura tipos. O próximo mistura **pessoas**. Antes de ligar, alguém precisou decidir que "Rui S.", "rui.souza" e "Rui de Souza" são o mesmo ponto. Quando essa decisão é automática e se propaga (se A é B e B é C, então A é C), um engano raro vira um desastre.

::: experimento Quando os pontos começam a se fundir
Há 2.000 pessoas, cada uma com três fichas corretamente ligadas. Um comparador erra de vez em quando e junta duas fichas ao acaso. Preveja o tamanho do maior grupo com 100 erros por milhão de comparações.
```python rodar
import random


def fundir(pessoas, taxa, semente=8):
    sorteio = random.Random(semente)
    fichas = pessoas * 3
    chefe = list(range(fichas))

    def raiz(x):
        while chefe[x] != x:
            chefe[x] = chefe[chefe[x]]
            x = chefe[x]
        return x

    for p in range(pessoas):
        chefe[raiz(3 * p + 1)] = raiz(3 * p)
        chefe[raiz(3 * p + 2)] = raiz(3 * p)
    falsas = round(fichas * (fichas - 1) / 2 * taxa)
    for _ in range(falsas):
        a, b = sorteio.sample(range(fichas), 2)
        chefe[raiz(a)] = raiz(b)
    tamanho = {}
    for x in range(fichas):
        r = raiz(x)
        tamanho[r] = tamanho.get(r, 0) + 1
    return falsas, len(tamanho), max(tamanho.values())


print("erros por milhão | falsas | grupos | maior grupo")
for n in (10, 100, 300):
    falsas, grupos, maior = fundir(2000, n / 1_000_000)
    print(f"{n:16} | {falsas:6} | {grupos:6} | {maior:11}")
```
:::

Com 10 erros por milhão, o maior grupo tem 15 fichas, e parece aceitável. Com 100, um só ponto engoliu 4.317 das 6.000. Uma taxa de acerto de 99,99% por comparação soa excelente, e o número de comparações cresce com o quadrado das fichas: são quase 18 milhões. A conta é um sorteio desta aula, com erros espalhados ao acaso. Erros reais se concentram em nomes comuns.

Por isso, guarde "é a mesma pessoa" como **mais uma ligação**, com quem decidiu e quando, e não fundindo as fichas. Desfazer passa a ser fechar um período. O custo de juntar duas pessoas em tabelas está em [aula:rel].

## Banco de grafos é mais rápido? Depende do tamanho do caminho e de quem mede
A propaganda diz que andar por ligações é natural em um banco de grafos e penoso em tabelas. Há medições dos dois lados.

**A favor.** Marino Catarino, em uma dissertação da USP, montou a mesma base de publicações científicas em MySQL e em Neo4j, em cinco tamanhos, e fez dez consultas com uma a nove junções. Nas duas bases menores, o relacional ganhou em quase todas. Nas três maiores, o de grafos foi mais rápido em média, e a vantagem cresceu nas consultas com mais de três junções. A de nove junções, na base maior, levou 157 segundos contra 395. O preço: a base em grafo ocupou cerca de 77% mais disco nas maiores [@catarino2017, p. 62, 69, 72, 77]. Os dois bancos rodaram com a configuração de fábrica, e o próprio autor limita as conclusões ao seu caso [@catarino2017, p. 63, 64, 79].

**Contra.** Pacaci, Zhou, Lin e Özsu testaram, com uma rede social artificial, bancos de grafos, bancos de trios e bancos relacionais. Achar os vizinhos dos vizinhos levou 368 ms no Neo4j e 29 ms no PostgreSQL. No caminho mais curto entre duas pessoas, a ordem se inverteu: 21 ms contra 2.242. Um terceiro sistema, relacional com suporte a caminhos, fez os dois em menos de 12 ms [@pacaci2017, p. 5]. A conclusão deles é que não se deve descartar o relacional para esse uso.

**O meio que está nascendo.** Ten Wolde e colegas puseram consultas de grafo dentro do DuckDB. Em um teste de padrões, os dois sistemas relacionais superaram o Neo4j de forma constante. Os autores são do grupo que criou o DuckDB, e uma das consultas, no tamanho maior, nenhum sistema terminou [@wolde2023, p. 1 e 5].

| Se a sua pergunta | Então |
|---|---|
| dá um ou dois passos, com tipos conhecidos | tabela de ligações com índice em `(de, tipo)` e `(para, tipo)` |
| dá muitos passos, ou um número que varia | consulta recursiva primeiro; meça; depois avalie um banco com busca de caminhos |
| procura ciclos ou triângulos em rede grande | veja em [aula:join] por que juntar de duas em duas falha |

Os números de cada estudo são de uma versão, uma máquina e uma carga. Na pesquisa de Sahu e colegas, feita em 2017, 21 de 84 pessoas que trabalham com grafos citaram um banco relacional entre as ferramentas, e 16 delas usavam também um banco de grafos [@sahu2019, p. 9 da versão do arXiv]. A amostra veio sobretudo de usuários de bancos de grafos. Conviver parece mais comum do que trocar.

## Um programa pode sugerir a ligação que falta, e a nota dele engana
Se faltam responsáveis, por que não pedir a um modelo que complete o grafo? A tarefa tem nome, **completação**, e uma literatura grande. O modelo aprende com as ligações conhecidas e ordena candidatos para uma lacuna, como (?, `cuida_de`, Repasse).

A dificuldade começa na régua. A tese de Daniel da Silva, defendida no LNCC, parte da hipótese de mundo aberto: uma ligação ausente tem valor desconhecido, e não falso [@silva2023, p. 31 e 32]. Logo, quando o modelo sugere algo que não está no grafo, ninguém sabe se errou.

E a régua pode vazar a resposta. Akrami e colegas reexaminaram os dois conjuntos de teste mais usados da área. Em um deles, 70% das ligações vinham em pares inversos, como "é pai de" e "é filho de". Uma ficava no treino, e a outra, na prova. Uma regra de uma linha, que só inverte o par, acertou 71,6% na primeira posição. O melhor modelo da época fez 73,8% [@akrami2020, p. 2]. Sem os pares inversos, todos caíram muito.

::: experimento A regra que só sabe inverter
Metade dos fatos é escondida para a prova. No primeiro grafo, cada fato tem o seu inverso gravado.
```python rodar
import random


def prova(com_inverso, n=400):
    sorteio = random.Random(5)
    fatos = [(f"p{i}", "cuida_de", f"s{sorteio.randrange(80)}") for i in range(n)]
    treino, teste = set(fatos[: n // 2]), fatos[n // 2 :]
    if com_inverso:
        treino |= {(s, "cuidado_por", p) for p, _, s in fatos}
    palpite = {p: s for s, t, p in treino if t == "cuidado_por"}
    certos = sum(palpite.get(p) == s for p, _, s in teste)
    return 100 * certos / len(teste)


print("com o inverso no grafo:", prova(True), "% de acerto")
print("sem o inverso:", prova(False), "% de acerto")
```
:::

De 100% a zero, com a mesma regra. Antes de aceitar a nota de um modelo que completa grafos, pergunte se a prova esconde fatos **que alguém de fato não saberia**. No caso dos responsáveis, a prova honesta é separar por data: treinar com o que se sabia até junho e conferir com quem aceitou depois.

## Um telefonema às onze da noite
A empresa de barcas Maré Alta, as pessoas e os números desta cena são fictícios.

Sábado, 23h10. A catraca do terminal norte parou, com 200 pessoas na fila. Edmundo, do plantão, abriu o painel novo e digitou "catraca". O grafo respondeu com um nome: Rui, `cuida_de`. Edmundo ligou quatro vezes.

Rui estava em uma festa. Em março, ele tinha trocado uma frase na tela da catraca, como favor. Não sabia que estava escrito que ele cuidava dela. Não sabia consertá-la. Atendeu, ficou até a uma da manhã tentando, e na segunda foi ver o painel. Havia 14 sistemas em seu nome.

Quem escreveu foi Thaís, que montou o grafo. Dos 64 sistemas da empresa, só 23 tinham responsável conhecido. Para os outros 41, ela usou o histórico: quem alterou por último, cuida. Avisou em uma nota de rodapé que ninguém leu.

```svg alt="Três relações em três caixas: alterou, responde por e acionar primeiro, cada uma com a origem e o efeito" legenda="Uma palavra só fazia três trabalhos. Compare, em cada caixa, de onde a ligação vem e o que ela dispara."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="12" y="12" width="376" height="72" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="26" y="54" font-size="17" font-weight="700" fill="#6aaeff">alterou</text><text x="186" y="42" font-size="15" fill="#e6edf3">vem do histórico</text><text x="186" y="66" font-size="15" fill="#a9b7c6">não aciona ninguém</text><rect x="12" y="94" width="376" height="72" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="26" y="136" font-size="17" font-weight="700" fill="#34d399">responde_por</text><text x="186" y="124" font-size="15" fill="#e6edf3">a pessoa disse sim</text><text x="186" y="148" font-size="15" fill="#a9b7c6">tem prazo e substituta</text><rect x="12" y="176" width="376" height="72" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="26" y="218" font-size="17" font-weight="700" fill="#facc15">acionar_primeiro</text><text x="186" y="206" font-size="15" fill="#e6edf3">escala da semana</text><text x="186" y="230" font-size="15" fill="#a9b7c6">até alguém aceitar</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.6s" repeatCount="indefinite" path="M176 104V156"/></circle></svg>
```

### Os dois lados tinham um caso
Janete chefia a operação e gostou do painel. Dois meses antes, uma parada durou duas horas porque o chamado foi para um grupo de 30 pessoas, e cada uma achou que outra responderia. "Prefiro o nome errado a nome nenhum. O errado me diz quem é o certo."

Ela tem apoio em um bom experimento. Na Meta, pedidos de revisão de código que iam só para uma equipe passaram a ir também para **uma pessoa**, sorteada entre as três mais indicadas. Com 12,5 mil autores divididos em dois grupos, o tempo de espera caiu 11,6%, sem sinal de revisão apressada [@rigby2025, p. 16 da versão do arXiv].

Rui também tinha um caso. "Se o meu nome vai para o plantão, eu preciso ter dito sim." A Meta também tem algo a dizer por ele. Um artigo sobre o sistema que sugere donos para arquivos, tabelas e configurações define dono como quem **assume a responsabilidade**, e avisa que o dono pode variar com o fim: quem revisa não é sempre quem atende incidente. Diz ainda que combinar quem é dono é um processo social, em que a sugestão pode ser recusada, delegada ou levada para cima [@ahlgren2020, p. 1 e 4].

Repare no que separa os dois estudos. No primeiro, ninguém pediu licença às pessoas sorteadas, e funcionou. Recusar uma revisão custa pouco, e ela chega de dia. Uma ligação à noite, para quem não sabe consertar, custa à pessoa e à fila. Essa comparação é desta aula, e não dos estudos.

Lucy Suchman escreveu em 1995 que quem tem conhecimento do próprio trabalho deveria poder moldar também como ele aparece para os outros; lemos o resumo [@suchman1995]. Uma ligação chamada `cuida_de` é uma dessas aparências.

### Uma palavra virou três
Thaís começou por onde doía: escreveu a Rui e a Edmundo que o tipo estava errado, e que a escolha tinha sido dela. O histórico sabia quem **alterou**. Ela tinha escrito quem **cuida**.

Depois levou a Janete três saídas:

- **Manter os 41 nomes, com a marca "deduzido".** O painel continua cheio. Às onze da noite, porém, ninguém lê marca.
- **Mostrar só os 23 aceitos.** É honesto, e deixa Edmundo sem ninguém para chamar em 41 sistemas.
- **Separar as relações.** `alterou` vem do histórico, com data, e não aciona ninguém. `responde_por` só entra com o sim da pessoa, com substituta e prazo de seis meses para confirmar de novo. E `acionar_primeiro` aponta para uma escala semanal, paga, enquanto o sistema não tiver responsável.

Janete ficou com a terceira e não gostou da conta. A escala custa horas que saíram da reforma do terminal sul. E o painel que ela já tinha elogiado à diretoria passou a mostrar 41 sistemas sem responsável. Ela pediu que a tela esperasse um mês. Thaís aceitou esperar uma semana, com uma condição: os números iriam para a diretoria antes, pela mão da própria Janete.

Rui disse sim para 3 dos 14, os que conhecia. Dos 11 restantes, 6 foram para outras pessoas em um mês. Cinco continuaram na escala, e um deles era o que calcula o repasse à prefeitura. Ninguém na casa sabia como funcionava. O grafo antigo dizia que Rui sabia, e por isso ninguém tinha perguntado.

::: exercicio Peça o sim
Você vai trocar nomes deduzidos por nomes aceitos. Priscila aparece como última a alterar o cadastro de fornecedores, há oito meses. Escreva a mensagem a ela, em até sete linhas.
:::
::: solucao
Uma versão: "Priscila, o registro mostra que você foi a última a alterar o cadastro de fornecedores, em abril. Isso não quer dizer que você responde por ele, e hoje o painel não diz isso. Estamos procurando quem responda. Seria: ser chamada em horário comercial se ele parar, com o Davi como substituto, e decidir mudanças. Fora do horário, a escala atende. Você aceita, prefere indicar alguém ou acha que não deve ser do seu time? As três respostas servem, e 'não' não precisa de explicação. Se eu não tiver notícia até sexta, o sistema fica marcado como 'sem responsável', e não com o seu nome."

**Correção, de 0 a 5.** Separa o que o registro mostra do que se está pedindo (1). Diz o que a responsabilidade inclui e o que não inclui (1). Dá mais de uma saída, com o não entre elas (1). Trata o silêncio como falta de resposta, e não como sim (1). Informa quem cobre enquanto isso (1). Perde um ponto quem avisa que "já colocou o nome, é só reclamar se não concordar".
:::

**Um degrau acima.** Quem é especialista pergunta, para cada tipo de ligação, que ação ela dispara e em quem. Uma principal vê que o painel vazio era a notícia: 41 sistemas sem responsável é um risco que ninguém tinha contado, e preencher com o histórico o escondeu. Uma diretora reconhece a parte dela. Pediu "todo sistema com um dono até junho", e recebeu exatamente isso, em uma coluna preenchida por um programa.

## O mapa de quem sabe o quê tem outros usos, e alguns fazem mal
O mesmo grafo que diz a quem ligar permite contar quantas ligações cada pessoa tem. Alguém vai propor um ranking. O número mede quem mexeu em mais coisas registradas, e deixa de fora quem ensina, quem revisa e quem trabalha em sistema que não registra. A diferença entre conhecer e ser indispensável, com dados de projetos abertos, está em [aula:pessoachave].

Combine três coisas antes de publicar: para que serve, quem pode consultar por **pessoa** em vez de por sistema, e quando a ligação some depois que a pessoa sai. Nome ligado a sistema e horário é dado pessoal; veja [aula:lgpd].

# agora
## Exercícios, do mural à prova de qualificação
::: exercicio Leia o mural
As ligações são: (Íris, `treina`, time, 2024-02, 2025-07); (Beto, `treina`, time, 2025-07, 9999-12); (Íris, `mora_perto`, quadra, 2023-01, 9999-12). Quem treina o time em julho de 2025? Quantos trios tem a foto de março de 2024? O que muda se a pergunta for "quem está ligado ao time"?
:::
::: solucao
Beto: o fim fica de fora, então Íris treina até junho. A foto de março de 2024 tem dois trios, os de Íris. "Ligado ao time", sem tipo nem data, devolve Íris e Beto, e daria o mesmo se um deles fosse o patrocinador.
:::

::: exercicio O caminho valeu quando?
Um contrato autoriza a oficina de janeiro a setembro. A oficina usa o depósito de março a dezembro. O depósito pertence à cooperativa de agosto em diante. Em que meses o contrato alcança a cooperativa? E se a oficina deixar o depósito em agosto (fim em agosto)?
:::
::: solucao
Maior começo: agosto. Menor fim: setembro. O fim fica de fora, então só agosto. No segundo caso, o menor fim passa a ser agosto, igual ao maior começo: nunca. Repare que as três frases continuam verdadeiras.
:::

::: exercicio Escreva o roteiro
Escreva os roteiros de tipos para: (a) sistemas que dependem, direta ou indiretamente, de algo que Rui cuida; (b) pessoas que cuidam de um sistema que também tem Noa como responsável; (c) decisões que alteraram um sistema que hoje alimenta o repasse.
:::
::: solucao
(a) De Rui: `cuida_de · alimenta · alimenta*`. O `alimenta` solto obriga a pelo menos um passo; sem ele, o próprio sistema de Rui entraria. (b) De Noa: `cuida_de · cuida_de⁻`. A própria Noa volta na resposta, porque nada proíbe ir e voltar pela mesma ligação; tire-a no fim. (c) Do repasse: `alimenta⁻ · alimenta⁻* · altera⁻`. A palavra "hoje" vale para `alimenta`, e não para `altera`: a decisão pode ser antiga. É preciso dizer a data de cada tipo, e não uma só para o caminho.
:::

::: exercicio O teto dos vizinhos
Um ponto com $d$ vizinhos cria até $d(d-1)/2$ pares a dois passos. Em um grafo de 10 mil pessoas, cada uma tem 20 ligações com pontos pequenos, e há um ponto ligado a todas. Quantos pares esse ponto cria? Se a sua consulta aceita só pontos do meio com até 50 vizinhos, o que você perde?
:::
::: solucao
$10.000 \cdot 9.999 / 2 = 49.995.000$ pares. Com o corte, eles somem. Perde-se toda relação que só passa por pontos grandes, e às vezes ela é a que importa: duas empresas que dividem um endereço com mais 300 podem ser um prédio comercial ou uma fraude. O corte é uma decisão sobre a pergunta. Escreva o valor ao lado do resultado.
:::

::: exercicio Um ciclo e o tempo
Considere $A \to B$ de 1 a 10, $B \to C$ de 5 a 20 e $C \to B$ de 8 a 30. Liste os pares (ponto, período) que a busca visita a partir de $A$. Em que instantes $C$ é alcançável? O par ($B$, [8, 10)) acrescenta algo?
:::
::: solucao
$(A, \text{tudo})$, $(B, [1,10))$, $(C, [5,10))$, $(B, [8,10))$, e de novo $C$ com $[8,10)$. Depois, $B$ com $[8,10)$ já foi visto, e a busca para: cinco pares. $C$ é alcançável de 5 a 9.

O par $(B, [8,10))$ não acrescenta instantes, porque está dentro de $[1,10)$. Uma versão mais econômica descarta todo período contido em outro já visto para o mesmo ponto. Ela continua certa: tudo o que se alcança a partir do período menor se alcança a partir do maior, em mais instantes.
:::

::: exercicio Nível de qualificação: o grafo que ninguém confirma
Um hospital quer um grafo de "quem responde por qual equipamento", com 900 equipamentos. Você tem três fontes: (1) o contrato de manutenção, com uma empresa por equipamento, certo e atualizado por ano; (2) o registro de chamados, com o técnico que atendeu por último; (3) uma planilha preenchida pelas chefias há 14 meses. Elas concordam em 38% dos casos. Um engenheiro propõe votar: vale o que duas fontes disserem. A direção quer o grafo em três semanas. Um aparelho de suporte à vida sem responsável é inaceitável.
1. O voto é um bom critério?
2. Desenhe os tipos de ligação.
3. O que você entrega em três semanas?
4. Como saberia, em seis meses, se o grafo ainda é verdadeiro?
:::
::: solucao
**1.** Não. As fontes respondem a perguntas diferentes: quem tem o contrato, quem consertou, quem a chefia indicou. Concordar pode ser coincidência, e discordar não é erro de ninguém. Além disso, a planilha pode ter sido copiada dos chamados, e então dois votos seriam um só.

**2.** `tem_contrato_com` (empresa, com início e fim), `atendeu` (técnico, com data), `responde_por` (pessoa, com aceite, substituta e data de confirmação). A planilha entra como **sugestão** de `responde_por`, com fonte e data, e não como a ligação.

**3.** Comece pelo risco, e não pela fonte mais completa. Liste os aparelhos de suporte à vida, consiga o aceite de uma pessoa e de uma substituta para cada um, por conversa. Para os demais, publique "sem responsável confirmado, contrato com tal empresa, último atendimento por tal técnico". Isso já diz a quem ligar primeiro. A direção recebe a contagem dos sem responsável.

**4.** Sorteie 30 ligações por mês e pergunte à pessoa. Com 30 acertos em 30, a taxa de erro ainda pode chegar perto de 10%, porque $0{,}9^{30} \approx 0{,}04$. Meça também o uso: em quantos chamados a primeira pessoa chamada foi a certa.

**Correção, de 0 a 10.** Percebe que as fontes medem relações diferentes (3). Separa sugestão de aceite (2). Ordena por risco (2). Entrega algo útil e honesto no prazo (1). Propõe uma medida de envelhecimento com o seu limite (2). Uma resposta que escolhe a "melhor fonte" e segue fica em 3.
:::

## Um roteiro de pesquisa que cabe em quatro semanas
**Pergunta.** Em quanto tempo uma ligação de responsabilidade deixa de ser verdadeira?

**Dado.** Uma lista de sistemas com responsável e data de registro, e a resposta de cada pessoa a "você ainda responde por isto?".

**Método.** Sorteie 60 ligações de idades variadas. Trace a proporção que ainda vale por idade. A idade em que metade deixou de valer sugere o prazo de confirmação.

**Ameaças à validade.** Quem saiu não responde, e é justamente quem invalida a ligação: conte à parte. Quem responde pode dizer sim para não abrir discussão. E uma organização que acabou de se reorganizar não representa um ano comum.

**O que mudaria a conclusão.** Se quase nada envelhece em um ano, o aceite com prazo de seis meses é trabalho sem retorno. Alongue-o.

# lembrar
## O que é prova, o que é medida e o que é escolha
| Afirmação | De que tipo é |
|---|---|
| Um roteiro de tipos se responde em tempo proporcional ao grafo vezes o roteiro | provado aqui, com repetição de pontos permitida |
| Proibir a repetição de pontos pode tornar a pergunta intratável | provado por Mendelzon e Wood |
| Um caminho valeu quando o maior começo vem antes do menor fim | provado aqui |
| Enganos raros de identidade fundem quase todos os pontos | sorteio desta aula, com erro ao acaso |
| Banco de grafos vence em caminhos longos, relacional em passos curtos | medido em estudos pequenos, que não concordam em tudo |
| Dar um nome em vez de um grupo encurta a espera | medido em uma empresa, para revisão de código |
| Que tipos existem, e o que cada um dispara | escolha, com a pessoa citada na conversa |

**Até onde lemos.** Das 17 obras desta aula, três foram lidas só no resumo: a de Gutierrez, Hurtado e Vaisman, a de Arenas, Conca e Pérez e a de Suchman. Duas das obras sobre responsáveis vêm da mesma empresa, escritas por quem construiu os sistemas.

::: debate Grafo ou texto para um modelo de linguagem?
**Grafo**, dizem os que montam sistemas de resposta sobre documentos: extraem pontos e ligações do texto e deixam o modelo andar por eles.

**Depende da pergunta**, mostram Han e colegas, que compararam as duas buscas com o mesmo protocolo. Procurar trechos de texto foi melhor em perguntas de um passo e de detalhe. O grafo ajudou nas de vários passos. Os sistemas que respondiam só pelo grafo extraído foram em geral piores, e um motivo aparece no apêndice: só cerca de 65% das respostas certas existiam como ponto no grafo construído [@han2026, p. 2 e 4 da versão do arXiv].

A leitura desta aula: um grafo extraído por programa é uma lista de sugestões, como o histórico de Thaís. Serve para achar. Para acionar alguém, precisa de confirmação.
:::

## Problemas em aberto
::: aberto Medir se o grafo ainda é verdade
Hogan e colegas contam a atualidade entre as dimensões da qualidade: um grafo pode estar certo hoje e errar em pouco tempo se nada o mantiver em dia [@hogan2021, p. 59 da versão do arXiv]. **Pergunta:** que ligações envelhecem mais depressa? **Método:** o roteiro de quatro semanas acima, repetido em várias equipes. **Ameaça:** quem mantém bem aceita ser medido. **Mudaria a conclusão:** se o tipo da ligação não prever a idade, um prazo único serve para todas.
:::
::: aberto Sugerir responsáveis sem criar obrigações
Ahlgren e colegas pedem pesquisa sobre como explicar uma sugestão de dono e sobre o que acontece quando ela é recusada ou passada adiante [@ahlgren2020, p. 4]. **Pergunta:** mostrar o motivo da sugestão aumenta o aceite ou a recusa informada? **Método:** sortear pedidos com e sem o motivo. **Dado:** resposta, e se a pessoa ainda responde seis meses depois. **Ameaça:** uma chefia em cópia transforma pergunta em ordem.
:::
::: limite O que não encontramos
Não encontramos nesta busca um estudo que compare, em incidentes, chamar um responsável deduzido e chamar um responsável que aceitou. A cena se apoia em revisão de código, que tem outro custo.
:::

## Para a segunda-feira
Abra o lugar em que a sua equipe registra responsáveis e escolha cinco linhas. Para cada uma, pergunte à pessoa citada se ela sabe que está ali. Depois escreva, ao lado do nome da coluna, que ação ela dispara. Se ninguém souber dizer, o tipo ainda não tem significado.

O próximo passo do curso é encher essas tabelas todos os dias. [aula:lote] começa por decidir de quanto em quanto tempo.
