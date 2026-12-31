# ideia
## Repetir não é o problema; poder deduzir é
A parte curta diz que cada fato deve ter um só lugar. Falta dizer quando dois valores iguais são *o mesmo fato*. Rita aparece em três linhas da escala, e o telefone dela também. O número 1111 poderia aparecer em outra linha por coincidência, se duas pessoas dividissem um aparelho.

O teste é tapar o valor com o dedo. Se o resto da tabela, junto com uma regra, obriga o valor escondido a ser aquele, ele é **redundante**.

::: definicao Valor redundante
Em uma tabela que obedece a um conjunto de regras, uma ocorrência de um valor é redundante se trocá-la por *qualquer* outro valor viola alguma regra.
:::

Köhler e Link usam essa ideia em um exemplo de pedidos em que o mesmo item do mesmo catálogo tem sempre o mesmo preço: cada repetição do preço está presa pelas outras [@kohler2016, p. 2 do relatório]. Repare que a definição fala de regras, e não de aparência. Sem regra, não há redundância, por mais que os valores se repitam.

## A regra tem nome: dependência funcional
::: definicao Dependência funcional
Sejam $X$ e $Y$ grupos de colunas de uma tabela. A regra $X \to Y$, lida "X determina Y", vale quando duas linhas quaisquer com os mesmos valores em $X$ têm sempre os mesmos valores em $Y$.
:::

Na escala do festival há duas: $\text{turno} \to \text{coordenador}$ e $\text{coordenador} \to \text{telefone}$. Uma chave é o caso extremo, em que $X$ determina todas as outras colunas. Escolher a chave é assunto de [aula:rel]. Aqui ela já existe, e procuramos as regras que **não** são chave.

Com isso, as formas normais deixam de ser uma lista para decorar. Chame de **superchave** um grupo de colunas que determina a linha inteira, e de coluna **prima** a que faz parte de alguma chave.

| forma | o que exige de toda regra $X \to A$ não trivial | o que ainda deixa passar |
|---|---|---|
| segunda | se $X$ é só um pedaço de uma chave, $A$ é prima | telefone que depende do coordenador |
| terceira | $X$ é superchave, ou $A$ é prima | repetição dentro das chaves |
| Boyce e Codd | $X$ é superchave | repetição que não vem de regra desse tipo |

"Não trivial" quer dizer que $A$ não está em $X$. As definições da terceira forma e da de Boyce e Codd são as de Abiteboul, Hull e Vianu [@abiteboul1995, p. 251 e 257]. A de Boyce e Codd é a mais curta, e a frase de resumo dela é a desta aula: não represente o mesmo fato duas vezes.

## Três estragos, e o terceiro ninguém vê
Os livros chamam de **anomalia** o estrago que uma redundância permite. A parte curta mostrou a de atualização. Há outras duas:
- **Inserção.** O festival cria o turno da madrugada e já sabe que Saulo o coordena. Na tabela única não há onde escrever isso até alguém se inscrever.
- **Exclusão.** Caio desiste. Ele era o único da tarde. Ao apagar a linha dele, o festival esquece quem coordena a tarde e qual é o telefone de Saulo.

A de atualização gera duas verdades, e alguém acaba reclamando. A de exclusão gera silêncio. A dissertação de Farias, defendida em Campina Grande em 1992, tem um exemplo que dói: uma campanha apaga as doações antigas, que estavam na mesma tabela dos doadores, e esquece de quem costumava doar [@farias1992, p. 1-2]. Kent, em um guia de 1983 que continua atual, põe as duas lado a lado com exemplos de armazém e de departamento [@kent1983, seções 3.1 e 3.2].

Fagin deu a isso uma forma exata. Definiu anomalia de inserção e de exclusão em termos de duas coisas que todo banco sabe conferir, domínio e chave, e provou que um esquema está livre das duas se, e só se, toda regra dele é consequência de domínios e chaves [@fagin1981]. Essa é a meta por trás de todas as formas: **transformar cada regra em uma chave**, porque chave o banco cobra de graça.

## A primeira forma é um acordo, não uma lei
A palavra *normalização* nasceu em 1970 com um sentido mais estreito. Codd partiu de tabelas em que uma célula podia conter outra tabela, como o histórico de salários dentro da ficha de uma pessoa, e mostrou como trocar isso por tabelas separadas, em que todo valor é atômico [@codd1970, p. 380-381].

"Atômico" depende de quem usa. Uma data é um valor só, ou são três? Um endereço? Bancos atuais guardam listas em uma célula e sabem consultá-las. Uma regra que funciona: o valor é atômico **se nenhuma consulta precisa de um pedaço dele**. No dia em que alguém pergunta "quem tem o telefone 5555?", a lista `1111;5555` deixou de ser um valor.

Kent faz a mesma observação de outro ângulo. A primeira forma trata do formato do registro, e é menos um conselho de desenho do que uma definição do que se aceita chamar de relação [@kent1983, seção 2].

## Vizinhos com que se confunde
- **Dividir tabela por tamanho.** Separar colunas pouco usadas é decisão de armazenamento, como em [aula:oltp]. Não elimina fato repetido.
- **Trocar texto por código.** Substituir "manhã" por 1 encurta a célula. Se o coordenador continua ao lado, a redundância continua.
- **Limpar dados.** Normalizar impede contradições novas. As que já existem precisam ser resolvidas por alguém, antes.

# imagine
## O quadro da portaria resolve a cópia e cria uma viagem
A analogia acerta no essencial. Com um número só, não há como corrigir pela metade. E mostra o preço: quem mora no oitavo andar precisa descer para ler.

Ela engana em dois pontos, e esconde um terceiro.

**No prédio, ler o quadro cansa. No banco, quase nunca.** Seguir a referência por uma chave custa a leitura de poucas páginas, como mostra [aula:indice]. A parte sobre medidas traz um caso em que a versão separada foi quatro vezes mais rápida.

**O papel na porta tem uma vantagem que a cópia no banco não tem.** Se faltar luz na portaria, as portas continuam informando. Cópia também é disponibilidade. Quando se guarda cópia por esse motivo, ela precisa de data e de dono, e deixa de ser um descuido.

**Quem tem a chave da vitrine do quadro?** Quando havia quarenta papéis, qualquer morador corrigia o seu. Agora só a portaria escreve. Normalizar mudou quem manda no número, e a parte sobre a lista escondida trata disso.

# preveja
## "Se nunca se contradiz, é regra"
Você olha a tabela e vê que cada coordenador tem sempre a mesma cidade. Será uma dependência? Os dados podem desmentir uma regra. Confirmar, eles não conseguem.

::: experimento Quantas regras uma tabela sorteada parece ter
São seis colunas. Só uma regra é verdadeira: a coluna 0, o turno, determina a coluna 1, o coordenador. As outras quatro são sorteios. O programa lista toda regra mínima que nenhuma linha contradiz.
```python rodar
import random
from itertools import combinations


def vale(linhas, lado, efeito):
    visto = {}
    for li in linhas:
        chave = tuple(li[c] for c in lado)
        antes = visto.setdefault(chave, li[efeito])
        if antes != li[efeito]:
            return False
    return True


def regras_minimas(linhas, total):
    achadas = []
    for efeito in range(total):
        lados = []
        for tamanho in range(1, total):
            for lado in combinations(range(total), tamanho):
                sobra = any(set(a) <= set(lado) for a in lados)
                if efeito in lado or sobra:
                    continue
                if vale(linhas, lado, efeito):
                    lados.append(lado)
        achadas += [(lado, efeito) for lado in lados]
    return achadas


def sorteia(quantas):
    rng = random.Random(4)
    saida = []
    for _ in range(quantas):
        turno = rng.randrange(6)
        outras = [rng.randrange(f) for f in (9, 7, 5, 4)]
        saida.append((turno, turno % 3, *outras))
    return saida


print("linhas  regras que os dados mostram")
for quantas in (6, 25, 100, 400, 1600):
    achadas = regras_minimas(sorteia(quantas), 6)
    print(f"{quantas:>6}{len(achadas):>8}  turno -> coordenador: {((0,), 1) in achadas}")
```
:::

Com seis linhas aparecem 26 regras, e 25 são acaso. Com 400, sobra a verdadeira. O teste a fazer antes de separar uma tabela, então, tem duas partes: procurar a linha que desmente e perguntar a alguém se a linha que desmentiria **poderia** existir.

Em tabela real, larga, o número explode. Papenbrock e Naumann contaram as dependências mínimas de seis conjuntos de dados. Um deles, com 27 colunas e 368 linhas, tinha 128.727. As tabelas do teste TPC-H, juntadas em uma só de 52 colunas, tinham mais de 13 milhões [@papenbrock2017, p. 10 do PDF]. Nenhuma pessoa lê isso, e quase nada ali é regra do negócio.

## "Pus um `id` em tudo, então está normalizado"
Esse é o engano mais comum em sistemas feitos com ferramentas que criam `id` sozinhas. Acrescente `id` à escala. Agora a chave tem uma coluna só, e a segunda forma está cumprida de graça: não existe pedaço de chave.

E o telefone de Rita continua em três linhas. A regra $\text{coordenador} \to \text{telefone}$ não mudou, e coordenador continua não sendo superchave. O `id` trocou a violação de lugar no livro, e não na tabela. Pior: a combinação voluntário e turno, que era a chave, ficou sem proteção, e Ana pode se inscrever duas vezes no mesmo turno.

## "Mais tabelas, mais lento"
Parece evidente: separar obriga a juntar. Taipalus mediu com os dados públicos de um grande catálogo de filmes, no PostgreSQL, com sete consultas de leitura. Sem repetir a conta, aposte qual versão atendeu mais consultas por segundo.

| versão | tabelas | tamanho com índices | consultas por segundo |
|---|---|---|---|
| primeira forma | 8 | 27,1 GB | 96,6 |
| segunda forma | 10 | 24,3 GB | 396,6 |
| quarta forma | 13 | 26,0 GB | 393,8 |

Separar o que dependia de parte da chave multiplicou a vazão por quatro [@taipalus2025, p. 10 e 13-14]. O autor atribui o resultado a tabelas com menos linhas, mais baratas de juntar do que as grandes eram de percorrer. Ir além, até a quarta forma, não mudou quase nada e custou 7% de espaço.

Antes de usar esse número em uma reunião, leia as condições. Foram só leituras, sete consultas imaginadas pelo autor e sorteadas com a mesma frequência, em uma máquina. O próprio artigo diz que não busca um resultado geral e desconfia da generalização [@taipalus2025, p. 15-16]. O que ele derruba é o "sempre", nos dois sentidos.

# rodar
## Tudo o que uma regra obriga cabe em um laço
Das duas regras da escala segue uma terceira que ninguém escreveu: turno determina telefone. Quais outras? A pergunta tem uma resposta mecânica. Comece com as colunas que você conhece e vá acrescentando o que as regras permitem deduzir, até parar. O resultado se chama **fecho** do conjunto inicial e se escreve $X^+$.

::: experimento O fecho acha a chave da escala
```python rodar
from itertools import combinations

regras = [
    ({"turno"}, {"coordenador"}),
    ({"coordenador"}, {"telefone"}),
]
colunas = ["voluntario", "turno", "coordenador", "telefone"]


def fecho(partida, regras):
    sabe = set(partida)
    mudou = True
    while mudou:
        mudou = False
        for lado, efeito in regras:
            if lado <= sabe and not efeito <= sabe:
                sabe |= efeito
                mudou = True
    return sabe


def chaves(colunas, regras):
    achadas = []
    for tamanho in range(1, len(colunas) + 1):
        for g in combinations(colunas, tamanho):
            sobra = any(set(k) <= set(g) for k in achadas)
            if not sobra and fecho(g, regras) == set(colunas):
                achadas.append(g)
    return achadas


for g in (["turno"], ["voluntario"], ["voluntario", "turno"]):
    sabe = fecho(g, regras)
    print(" + ".join(g), "->", [c for c in colunas if c in sabe])
print("chaves:", chaves(colunas, regras))
```
:::

Sabendo o turno, chega-se ao coordenador e ao telefone, e o voluntário fica de fora. Com os dois, chega-se a tudo. O programa confirma que essa é a única chave.

```svg alt="Uma corrente de caixas: turno leva a coordenador, que leva a telefone; voluntário fica fora da corrente" legenda="O fecho de turno acende duas caixas. Voluntário nunca acende: por isso precisa entrar na chave. O ponto amarelo segue a dedução."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><text x="200" y="26" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">o que o turno permite deduzir</text><rect x="10" y="50" width="104" height="44" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="62.0" y="77.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">turno</text><rect x="148" y="50" width="116" height="44" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="206.0" y="77.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">coordenador</text><rect x="296" y="50" width="94" height="44" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="343.0" y="77.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">telefone</text><path d="M114 72H138" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M138 66l11 6-11 6z" fill="#a9b7c6"/><path d="M264 72H286" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M286 66l11 6-11 6z" fill="#a9b7c6"/><rect x="148" y="136" width="116" height="44" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="206.0" y="163.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">voluntário</text><text x="206" y="206" fill="#fb8b8b" font-size="15" text-anchor="middle">nenhuma seta chega aqui</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-0s" repeatCount="indefinite" path="M20 72H340"/></circle></svg>
```

## O laço nunca erra, para nenhum dos dois lados
Dá para confiar? Duas coisas poderiam falhar: deduzir demais ou deduzir de menos.

::: teorema O fecho decide a implicação
Seja $F$ um conjunto de dependências funcionais. A regra $X \to A$ é consequência de $F$ se, e só se, a coluna $A$ está no fecho $X^+$ calculado pelo laço.
:::
::: demonstracao
**Não deduz demais.** Tome duas linhas iguais em $X$, em qualquer tabela que obedeça a $F$. Mostramos que elas são iguais em toda coluna que o laço acrescenta. No começo, só há $X$. Se elas já são iguais no conjunto atual, e a regra $W \to Z$ tem $W$ dentro dele, então são iguais em $W$ e, pela regra, em $Z$. A igualdade se mantém a cada passo.

**Não deduz de menos.** Suponha que $A$ não está em $X^+$. Construa uma tabela com duas linhas: iguais em todas as colunas de $X^+$ e diferentes em todas as outras. Ela obedece a $F$. De fato, se as duas linhas são iguais em $W$, então $W$ está dentro de $X^+$; como o laço parou, $Z$ também está, e elas são iguais em $Z$. Mas essa tabela tem duas linhas iguais em $X$ e diferentes em $A$. Portanto $X \to A$ não é consequência de $F$.
:::

O argumento das duas linhas é o de Abiteboul, Hull e Vianu, que mostram também que a decisão pode ser feita em tempo proporcional ao tamanho das regras [@abiteboul1995, p. 165-166]. Guarde a tabela de duas linhas. Ela é o contraexemplo mais barato que existe, e serve em qualquer discussão sobre se uma regra decorre das outras.

## Quanto um valor ainda informa
Entre "livre" e "totalmente deduzível" há um meio. Se o telefone de Rita está em duas linhas, tapar um deles deixa o outro contar. Se alguém também tiver apagado o segundo, o primeiro voltou a ser informação.

Arenas e Libkin transformaram isso em medida. Escolha um valor. Apague cada um dos outros, com chance de metade, de modo independente. O **conteúdo de informação** do valor vai de zero a um: vale um quando nada do que sobra o denuncia. Eles usaram a medida para justificar a forma de Boyce e Codd e outras [@arenas2005]. Kolahi e Libkin mostram que, com dependências funcionais, ela é a proporção dos sorteios em que o valor não fica determinado [@kolahi2008, p. 12 do manuscrito].

Dá para calcular o caso da escala. Para a conta ficar limpa, use só a regra $\text{coordenador} \to \text{telefone}$. O mesmo par coordenador e telefone aparece em $m$ linhas. O telefone da primeira linha é deduzível quando o coordenador dela sobrou, com chance $1/2$, e em ao menos uma das outras $m-1$ linhas sobraram os dois valores, com chance $1 - (3/4)^{m-1}$. Logo
$$ I(m) = 1 - \frac{1}{2}\left(1 - \left(\frac{3}{4}\right)^{m-1}\right) = \frac{1}{2} + \frac{1}{2}\left(\frac{3}{4}\right)^{m-1} $$

::: experimento A fórmula contra a contagem de todos os sorteios
```python rodar
from itertools import product


def por_contagem(vezes):
    casas = 2 * vezes - 1
    livres = total = 0
    for sorte in product((0, 1), repeat=casas):
        lado = sorte[:vezes]
        copias = (0,) + sorte[vezes:]
        deduz = lado[0] and any(lado[i] and copias[i] for i in range(1, vezes))
        livres += not deduz
        total += 1
    return livres / total


def por_formula(vezes):
    return 0.5 + 0.5 * 0.75 ** (vezes - 1)


print("linhas  contando  fórmula")
for vezes in (1, 2, 3, 4, 7):
    print(f"{vezes:>6}{por_contagem(vezes):>10.3f}{por_formula(vezes):>9.3f}")
print(f"    40{'':>10}{por_formula(40):>9.3f}")
```
:::

Os valores 0,875, 0,781 e 0,711 são os mesmos que Kolahi e Libkin publicam para esse caso, com duas, três e quatro linhas [@kolahi2008, p. 8 do manuscrito]. A fórmula fechada é uma conta desta aula.

```svg alt="Barras do conteúdo de informação: 1 com uma linha, 0,88 com duas, 0,78 com três, 0,71 com quatro e 0,50 com quarenta" legenda="Cada repetição rouba um pouco do que o valor informa. Neste caso a queda para na metade, na linha tracejada. O ponto percorre a descida."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="200" y="24" fill="#e6edf3" font-size="16" text-anchor="middle" font-weight="700">quanto o valor ainda informa</text><path d="M30 206H386" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="44" y="56" width="44" height="150" rx="4" fill="#34d399" opacity=".85"/><text x="66" y="78" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">1,00</text><text x="66" y="226" fill="#e6edf3" font-size="15" text-anchor="middle">1</text><rect x="112" y="75" width="44" height="131" rx="4" fill="#6aaeff" opacity=".85"/><text x="134" y="96.75" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">0,88</text><text x="134" y="226" fill="#e6edf3" font-size="15" text-anchor="middle">2</text><rect x="180" y="89" width="44" height="117" rx="4" fill="#c084fc" opacity=".85"/><text x="202" y="110.85" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">0,78</text><text x="202" y="226" fill="#e6edf3" font-size="15" text-anchor="middle">3</text><rect x="248" y="99" width="44" height="107" rx="4" fill="#f472b6" opacity=".85"/><text x="270" y="121.35000000000001" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">0,71</text><text x="270" y="226" fill="#e6edf3" font-size="15" text-anchor="middle">4</text><rect x="316" y="131" width="44" height="75" rx="4" fill="#fb8b8b" opacity=".85"/><text x="338" y="153.0" fill="#0f1419" font-size="15" text-anchor="middle" font-weight="700">0,50</text><text x="338" y="226" fill="#e6edf3" font-size="15" text-anchor="middle">40</text><path d="M30 131H386" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="200" y="248" fill="#a9b7c6" font-size="15" text-anchor="middle">linhas com o mesmo fato</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" begin="-0s" repeatCount="indefinite" path="M66 56L134 75L202 89L270 99L338 131"/></circle></svg>
```

A queda para em meio porque, na metade dos sorteios, o próprio coordenador da linha foi apagado, e então nada denuncia o telefone. Com várias regras apontando para a mesma coluna, ela continua caindo.

# linhas
## Quando dá para separar sem perder
As linhas 1 a 6 cortam a escala em três tabelas, e as linhas 8 a 11 a remontam. O que garante que a remontagem devolve a escala original, sem faltar nem sobrar?

::: teorema Decomposição em duas partes
Seja $R$ uma tabela com colunas $X$, $Y$ e $Z$, sem linhas repetidas. Se vale $X \to Y$, juntar as projeções $R[X,Y]$ e $R[X,Z]$ por $X$ devolve exatamente $R$. Se, pelas regras conhecidas, $X$ não determina nem $Y$ nem $Z$, existe uma tabela que obedece às regras e em que a junção inventa linhas.
:::
::: demonstracao
**Nada falta.** Cada linha $(x,y,z)$ de $R$ deixou $(x,y)$ em uma projeção e $(x,z)$ na outra, e a junção as reúne.

**Nada sobra, com a regra.** Tome uma linha $(x,y,z)$ da junção. Ela veio de alguma linha $(x,y,z')$ e de alguma linha $(x,y',z)$ de $R$. As duas têm o mesmo $x$, e $X \to Y$ obriga $y = y'$. Então $(x,y,z)$ é a segunda linha, que está em $R$.

**Sobra, sem a regra.** Se $X$ não determina $Y$ nem $Z$, o fecho $X^+$ deixa de fora alguma coluna de $Y$ e alguma de $Z$. Use a tabela de duas linhas da parte anterior: iguais em $X^+$, diferentes no resto. Ela obedece às regras. Juntando as projeções, aparece a mistura que tem o $Y$ da primeira linha e o $Z$ da segunda, e essa linha não existia.
:::

A primeira metade é a base de todo o método, e está em Abiteboul, Hull e Vianu com a mesma prova [@abiteboul1995, p. 164]. A segunda diz que ela não é um truque de sorte: em duas partes, a coluna comum **precisa** determinar um dos lados.

::: experimento O corte que perde sem apagar nada
Aqui se corta por coordenador, que não determina nem o voluntário nem o turno. Nenhuma linha foi apagada. Olhe a coluna `existia`.
```sql rodar
CREATE TABLE lista (
    voluntario VARCHAR, turno VARCHAR, coordenador VARCHAR
);
INSERT INTO lista VALUES
  ('Ana', 'manhã', 'Rita'), ('Beto', 'manhã', 'Rita'),
  ('Ana', 'noite', 'Rita'), ('Caio', 'tarde', 'Saulo');
CREATE TABLE quem AS
SELECT DISTINCT voluntario, coordenador FROM lista;
CREATE TABLE quando AS
SELECT DISTINCT turno, coordenador FROM lista;
SELECT q.voluntario, t.turno, q.coordenador,
       EXISTS (
           SELECT 1 FROM lista AS l
           WHERE l.voluntario = q.voluntario AND l.turno = t.turno
       ) AS existia
FROM quem AS q
JOIN quando AS t ON t.coordenador = q.coordenador
ORDER BY q.voluntario, t.turno;
```
:::

Beto foi escalado para uma noite em que nunca se inscreveu. O nome técnico é decomposição **com perda**, e ele confunde: a tabela ficou com linhas *a mais*. O que se perdeu foi a informação de quais eram as verdadeiras.

```svg alt="Quatro linhas certas entram em duas tabelas cortadas por coordenador e cinco linhas saem da junção, uma delas em vermelho" legenda="Entram quatro, saem cinco. A linha tracejada, Beto à noite, nasceu da junção. O ponto mostra o caminho das duas metades até ela."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="62" y="22" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">4 linhas</text><text x="200" y="22" fill="#a9b7c6" font-size="15" text-anchor="middle" font-weight="700">duas metades</text><text x="330" y="22" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">5 linhas</text><rect x="6" y="34" width="122" height="28" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="14" y="53" fill="#e6edf3" font-size="15" text-anchor="start">Ana</text><text x="122" y="53" fill="#a9b7c6" font-size="15" text-anchor="end">manhã</text><rect x="6" y="70" width="122" height="28" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="14" y="89" fill="#e6edf3" font-size="15" text-anchor="start">Ana</text><text x="122" y="89" fill="#a9b7c6" font-size="15" text-anchor="end">noite</text><rect x="6" y="106" width="122" height="28" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="14" y="125" fill="#e6edf3" font-size="15" text-anchor="start">Beto</text><text x="122" y="125" fill="#a9b7c6" font-size="15" text-anchor="end">manhã</text><rect x="6" y="142" width="122" height="28" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="14" y="161" fill="#e6edf3" font-size="15" text-anchor="start">Caio</text><text x="122" y="161" fill="#a9b7c6" font-size="15" text-anchor="end">tarde</text><rect x="152" y="62" width="88" height="28" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="196.0" y="81.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Beto, Rita</text><rect x="152" y="122" width="88" height="28" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="196.0" y="141.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">noite, R.</text><path d="M128 120L143 84" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M142 72l11 6-11 6z" fill="#a9b7c6"/><path d="M128 84L143 128" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M142 128l11 6-11 6z" fill="#a9b7c6"/><rect x="270" y="34" width="124" height="28" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="278" y="53" fill="#e6edf3" font-size="15" text-anchor="start">Ana</text><text x="388" y="53" fill="#a9b7c6" font-size="15" text-anchor="end">manhã</text><rect x="270" y="70" width="124" height="28" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="278" y="89" fill="#e6edf3" font-size="15" text-anchor="start">Ana</text><text x="388" y="89" fill="#a9b7c6" font-size="15" text-anchor="end">noite</text><rect x="270" y="106" width="124" height="28" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="278" y="125" fill="#e6edf3" font-size="15" text-anchor="start">Beto</text><text x="388" y="125" fill="#a9b7c6" font-size="15" text-anchor="end">manhã</text><rect x="270" y="142" width="124" height="28" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="278" y="161" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">Beto</text><text x="388" y="161" fill="#fb8b8b" font-size="15" text-anchor="end" font-weight="700">noite</text><rect x="270" y="178" width="124" height="28" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="278" y="197" fill="#e6edf3" font-size="15" text-anchor="start">Caio</text><text x="388" y="197" fill="#a9b7c6" font-size="15" text-anchor="end">tarde</text><path d="M240 76L262 150" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M240 136L262 154" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M260 150l11 6-11 6z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-0s" repeatCount="indefinite" path="M152 76H240L264 154H330"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-1.5s" repeatCount="indefinite" path="M152 136H240L264 156H330"/></circle><text x="200" y="238" fill="#fb8b8b" font-size="15" text-anchor="middle">ninguém foi apagado, uma foi inventada</text></svg>
```

## Das regras às tabelas, sem adivinhar
Em 1976, Bernstein inverteu o processo. Em vez de partir uma tabela grande, ele monta as tabelas a partir das regras, e prova que o resultado está na terceira forma e tem o menor número possível de tabelas [@bernstein1976]. A versão que cabe em uma página tem três passos [@abiteboul1995, p. 257-258]:
1. **Enxugue as regras.** Tire do lado esquerdo toda coluna que não faz falta, e descarte toda regra que as outras já obrigam.
2. **Uma tabela por lado esquerdo**, com tudo o que ele determina.
3. **Se nenhuma tabela contém uma chave do todo**, acrescente uma que contenha.

::: experimento As três tabelas da aula saem de um programa
As duas últimas regras da escala são sobras postas de propósito. O segundo caso é o de uma escola em que cada curso tem uma só professora, e cada professora dá um só curso por hora.
```python rodar
from itertools import combinations


def fecho(partida, regras):
    sabe = set(partida)
    while True:
        novo = {a for lado, a in regras if lado <= sabe}
        if novo <= sabe:
            return sabe
        sabe |= novo


def enxuga(regras):
    enxutas = []
    for lado, a in regras:
        for c in sorted(lado):
            menor = lado - {c}
            if a in fecho(menor, regras):
                lado = menor
        enxutas.append((lado, a))
    for r in list(enxutas):
        resto = [x for x in enxutas if x is not r]
        if r[1] in fecho(r[0], resto):
            enxutas = resto
    return enxutas


def uma_chave(colunas, regras):
    chave = set(colunas)
    for c in sorted(colunas):
        if fecho(chave - {c}, regras) == set(colunas):
            chave -= {c}
    return chave


def tabelas(colunas, regras):
    enxutas = enxuga(regras)
    grupos = {}
    for lado, a in enxutas:
        grupos.setdefault(tuple(sorted(lado)), set(lado)).add(a)
    saida = list(grupos.values())
    tudo = set(colunas)
    if not any(fecho(t, enxutas) == tudo for t in saida):
        saida.append(uma_chave(colunas, enxutas))
    return [sorted(t) for t in saida if not any(t < outra for outra in saida)]


F = frozenset
escala = [
    (F({"turno"}), "coordenador"),
    (F({"coordenador"}), "telefone"),
    (F({"turno"}), "telefone"),
    (F({"turno", "voluntario"}), "coordenador"),
]
for t in tabelas({"voluntario", "turno", "coordenador", "telefone"}, escala):
    print("escala:", t)
aulas = [(F({"professora", "hora"}), "curso"), (F({"curso"}), "professora")]
for t in tabelas({"professora", "hora", "curso"}, aulas):
    print("aulas: ", t)
```
:::

A escala virou as três tabelas que a aula fez à mão. O passo 3 criou a de inscrições: nenhuma regra fala de voluntário, e sem ela as inscrições se perderiam. Testamos o programa com 4 mil conjuntos de regras sorteados, de três a cinco colunas. Em todos, as tabelas preservaram as regras, remontaram o original e ficaram na terceira forma.

::: teorema Cada tabela do passo 2 está na terceira forma
Seja $X \to A$ uma regra já enxuta, e $T$ a tabela com as colunas de $X$ e $A$. Então $T$ está na terceira forma.
:::
::: demonstracao
Tome qualquer regra não trivial $Y \to B$ que valha em $T$. Precisamos mostrar que $Y$ é superchave de $T$ ou que $B$ é prima.

Se $B = A$, então $Y$ está dentro de $X$, porque $A$ não está em $Y$. Como $X \to A$ está enxuta, nenhum pedaço menor de $X$ determina $A$. Logo $Y = X$, que determina $T$ inteira.

Se $B$ está em $X$, mostramos que $X$ é chave de $T$, e portanto $B$ é prima. $X$ determina $T$. Se um pedaço menor $X'$ também determinasse $T$, determinaria $A$, o que a primeira observação proíbe.
:::

## Há um caso em que nenhum corte serve
O segundo exemplo do programa devolveu a tabela inteira. Ela está na terceira forma, porque professora faz parte da chave (professora, hora). E ainda repete: se o curso de violão tem três horários, Iara aparece três vezes ao lado dele. A regra $\text{curso} \to \text{professora}$ não parte de uma superchave, então falta a forma de Boyce e Codd.

::: teorema Às vezes é preciso escolher
Com as regras $\{\text{professora}, \text{hora}\} \to \text{curso}$ e $\text{curso} \to \text{professora}$, nenhuma divisão em tabelas na forma de Boyce e Codd conserva as duas regras dentro das tabelas.
:::
::: demonstracao
A tabela de três colunas não serve: $\text{curso} \to \text{professora}$ vale nela, e curso não determina a hora. Qualquer outra divisão só tem tabelas de até duas colunas. Veja o que cada par consegue conferir sozinho. Em (curso, professora) vale $\text{curso} \to \text{professora}$. Em (professora, hora), o fecho de cada coluna é ela mesma, e nenhuma regra vale. Em (curso, hora), o fecho de curso é curso e professora, que não inclui hora, e também não há regra. Das regras locais resta só $\text{curso} \to \text{professora}$. Com ela, o fecho de (professora, hora) não contém curso, então a outra regra se perdeu.
:::

É um exemplo clássico, na versão de Abiteboul, Hull e Vianu [@abiteboul1995, p. 256-257]. Perder a regra quer dizer isto: o banco aceitaria marcar Iara em dois cursos na mesma hora, e só uma consulta que junte as tabelas descobriria.

Quanto custa ficar na terceira forma, então? Kolahi e Libkin responderam com a medida da parte anterior. Toda tabela pode ser dividida, sem perder regras, de modo que cada valor guarde ao menos metade da informação. E nenhuma forma que preserve regras consegue prometer mais do que isso [@kolahi2008, p. 17 do manuscrito]. A terceira forma paga o menor preço possível.

Leia a letra miúda desse resultado. Ele vale para a **boa** terceira forma, a que sai do algoritmo de síntese. Uma tabela qualquer que por acaso esteja na terceira forma pode repetir muito mais [@kolahi2008, p. 4 e 21 do manuscrito].

## Dois fatos independentes na mesma linha
Ana sabe cuidar de som, luz e portaria. Ana fala Libras e espanhol. Uma tabela guarda (pessoa, tarefa, língua). Nenhuma coluna determina outra, a chave é a linha inteira, e a forma de Boyce e Codd está cumprida. Mesmo assim, algo está errado:

```sql rodar
CREATE TABLE sabe (pessoa VARCHAR, tarefa VARCHAR, lingua VARCHAR);
INSERT INTO sabe
SELECT 'Ana', t.tarefa, l.lingua
FROM (VALUES ('som'), ('luz'), ('portaria')) AS t(tarefa),
     (VALUES ('Libras'), ('espanhol')) AS l(lingua);
SELECT count(*) AS linhas,
       count(DISTINCT tarefa) + count(DISTINCT lingua) AS fatos
FROM sabe;
DELETE FROM sabe WHERE tarefa = 'luz' AND lingua = 'Libras';
SELECT tarefa, list(lingua ORDER BY lingua) AS linguas
FROM sabe
GROUP BY tarefa
ORDER BY tarefa;
```

Seis linhas para cinco fatos. E, depois de uma exclusão, a tabela afirma algo sem sentido: Ana fala Libras, menos quando cuida da luz.

```svg alt="À esquerda, uma grade de três tarefas por duas línguas com uma casa vazia; à direita, duas listas separadas de três e dois itens" legenda="A grade precisa de todas as combinações para dizer a verdade. Uma casa vazia vira uma afirmação falsa. As duas listas dizem o mesmo com cinco itens."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="112" y="22" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">uma tabela: 6 linhas</text><text x="318" y="22" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">duas: 3 + 2</text><text x="108" y="50" fill="#a9b7c6" font-size="15" text-anchor="middle">Libras</text><text x="182" y="50" fill="#a9b7c6" font-size="15" text-anchor="middle">espanhol</text><text x="66" y="84" fill="#e6edf3" font-size="15" text-anchor="end">som</text><rect x="76" y="60" width="64" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="108.0" y="83.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="150" y="60" width="64" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="182.0" y="83.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">✓</text><text x="66" y="130" fill="#e6edf3" font-size="15" text-anchor="end">luz</text><rect x="76" y="106" width="64" height="36" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="108.0" y="129.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">?</text><rect x="150" y="106" width="64" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="182.0" y="129.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">✓</text><text x="66" y="176" fill="#e6edf3" font-size="15" text-anchor="end">portaria</text><rect x="76" y="152" width="64" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="108.0" y="175.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="150" y="152" width="64" height="36" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="182.0" y="175.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">✓</text><rect x="232" y="40" width="78" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="271.0" y="60.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">som</text><rect x="232" y="78" width="78" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="271.0" y="98.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">luz</text><rect x="232" y="116" width="78" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="271.0" y="136.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">portaria</text><rect x="314" y="40" width="80" height="30" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="354.0" y="60.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Libras</text><rect x="314" y="78" width="80" height="30" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="354.0" y="98.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">espanhol</text><path d="M226 30V190" fill="none" stroke="#33445a" stroke-width="2"/><text x="112" y="222" fill="#fb8b8b" font-size="15" text-anchor="middle">na luz, sem Libras?</text><text x="312" y="182" fill="#34d399" font-size="15" text-anchor="middle">5 fatos, 5 linhas</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" begin="-0s" repeatCount="indefinite" path="M108 78H182V124H182V170H108V78"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0s" repeatCount="indefinite" path="M275 55V131"/></circle></svg>
```

Fagin chamou essa regra de **dependência multivalorada** e definiu a quarta forma normal: a pessoa determina o *conjunto* das línguas, qualquer que seja a tarefa. Provou também que toda tabela pode ser dividida até lá sem perda [@fagin1977]. O sinal para reconhecê-la é a palavra "e" na descrição da tabela: guarda as tarefas **e** as línguas de cada pessoa.

O teste é o contrário do que se faz com a relação de três pontas de [aula:rel]. Lá, os três valores formavam um fato só, e separar inventava aulas. Aqui são dois fatos, e juntar inventa vínculos. A pergunta é a mesma: **sabendo os pares, eu sei o trio?**

Existem formas além da quarta. Darwen, Date e Fagin mostraram em 2012 que uma forma um pouco mais fraca do que a quinta já é suficiente para impedir linhas redundantes [@darwen2012]. Elas tratam de regras raras, em que uma tabela só se remonta com três ou mais pedaços.

## O SQL real tem linhas repetidas e nulos
A teoria acima supõe tabelas sem linhas iguais e sem ausências. O SQL permite as duas, e o resultado muda:

```sql rodar
CREATE TABLE precos (item VARCHAR, loja VARCHAR, preco INTEGER);
INSERT INTO precos VALUES
  ('corda', 'centro', 30), ('corda', 'centro', 30);
SELECT count(*) AS linhas,
       count(DISTINCT (item, loja)) AS itens_por_loja,
       count(DISTINCT preco) AS precos
FROM precos;
```

A regra $\{\text{item}, \text{loja}\} \to \text{preco}$ vale: há um preço só. Na teoria, isso faria de (item, loja) uma chave. Aqui há duas linhas, e o preço está repetido. Köhler e Link partem desse ponto. Com linhas repetidas, chave e dependência precisam ser estudadas separadas. Com nulos, a noção de "mesmo valor" se divide em duas, e há esquemas que não têm conversão para a forma de Boyce e Codd [@kohler2016, p. 4-6 do relatório]. A lição prática é modesta: **declare a chave**. Nas tabelas com chave declarada e colunas obrigatórias, a teoria clássica vale como está.

# quebre
## A forma normal não vê o que não é regra dentro da tabela
Uma tabela pode estar na forma mais alta e continuar permitindo contradição. Quatro casos aparecem com frequência.

**O total guardado ao lado das parcelas.** A tabela de pedidos tem `total`, e a de itens tem os preços. O total é deduzível, mas a dedução atravessa duas tabelas e faz uma soma. Nenhuma forma normal a proíbe. É uma cópia, e precisa de conferência como qualquer cópia.

**O fato que muda com o tempo.** O telefone de Rita em março e o de abril são dois fatos. Se o festival precisa saber para onde ligou em março, a tabela de coordenadores sem data apaga história. O preço cobrado, da seção para lembrar, é o mesmo caso. Guardar a história é o assunto de [aula:scd].

**A coluna escolhida pela metade.** Dois sistemas têm o endereço da pessoa, cada um normalizado por dentro. Entre eles, a cópia vive. Normalizar é uma garantia dentro de um esquema.

**A regra que ninguém contou.** O método entrega tabelas boas para as regras que recebeu. Kent dá um exemplo em que a mesma pessoa aparece com o endereço escrito de três jeitos. Formalmente não há dependência nenhuma, porque os valores diferem, e a tabela passa no teste com o defeito inteiro [@kent1983, seção 3.3].

## Descobrir as regras nos dados: até onde a máquina vai
Papenbrock e Naumann construíram um programa que faz o caminho completo: acha as dependências, escolhe uma, divide a tabela e repete. Para testá-lo, juntaram bancos conhecidos em uma tabela gigante e pediram que os refizesse. No TPC-H, ele recuperou quase todo o esquema original, com chaves e referências corretas [@papenbrock2017, p. 11 do PDF].

Os dois defeitos que sobraram ensinam mais do que o acerto. Ele dividiu demais a tabela de itens. E pôs a prioridade de entrega na tabela de **regiões**, porque nos dados a região a determinava. Os autores notam que, pela conta da redundância, era uma boa decisão [@papenbrock2017, p. 11 do PDF]. Uma pessoa que conhece entregas veria na hora que a prioridade é do pedido.

O custo também importa. Achar as dependências daquela tabela de 52 colunas e 6 milhões de linhas levou 61 horas em uma máquina de 32 processadores lógicos [@papenbrock2017, p. 10 do PDF]. A comparação de sete algoritmos feita antes já concluía que nenhum dava conta de centenas de colunas ou de milhões de linhas, e que ordenar por interesse os resultados era um problema em si [@papenbrock2015, p. 1093].

A ferramenta serve para levantar suspeitas em um banco herdado. A dissertação de Farias já dividia o trabalho assim: a pessoa desenha as dependências, e o programa acha as redundâncias e gera as tabelas [@farias1992, p. 7-8].

## Repetir de propósito, com a conta feita
Voltemos à pergunta de quando a cópia vale. Um modelo pequeno ajuda. A leitura que precisa do telefone custa 1 busca na tabela repetida e 2 nas separadas. A correção custa 1 gravação nas separadas e $k$ na repetida, em que $k$ é o número de cópias. Com $L$ leituras e $T$ correções por dia, separar faz menos trabalho quando
$$ 2L + T < L + kT \quad\Longleftrightarrow\quad L < (k-1)\,T $$

| leituras por dia | correções por dia | cópias | separado | repetido |
|---|---|---|---|---|
| 10.000 | 5 | 40 | 20.005 | **10.200** |
| 10.000 | 5 | 5.000 | **20.005** | 35.000 |
| 300 | 20 | 40 | **620** | 1.100 |

O modelo e os números são desta aula. Ele conta buscas, trata todas como iguais e ignora que a tabela repetida é mais larga, que foi o que pesou no estudo de Taipalus. E deixa de fora a parcela que não cabe em buscas: **quanto custa uma contradição**. Um telefone errado às dez da noite de um sábado não aparece em nenhuma das colunas.

Se a conta mandar repetir, duas condições tornam a cópia honesta. Ela é gerada por programa, e nunca editada. E existe uma consulta que a compara com a origem:

```sql rodar
CREATE TABLE origem (coordenador VARCHAR PRIMARY KEY, telefone VARCHAR);
INSERT INTO origem VALUES ('Rita', '5555'), ('Saulo', '2222');
CREATE TABLE copia (turno VARCHAR, coordenador VARCHAR, telefone VARCHAR);
INSERT INTO copia VALUES
  ('manhã', 'Rita', '5555'), ('noite', 'Rita', '1111'),
  ('tarde', 'Saulo', '2222');
SELECT c.turno, c.telefone AS na_copia, o.telefone AS na_origem
FROM copia AS c
JOIN origem AS o ON o.coordenador = c.coordenador
WHERE c.telefone IS DISTINCT FROM o.telefone;
```

Para análise, a repetição planejada tem uma teoria própria, a de [aula:estrelafloco], e a comparação entre os caminhos está em [aula:tresmod].

## A lista que apareceu dentro de um caderno
Domingo, onze da noite, fim do festival. Jussara, que mantém o banco, ajudava a desmontar a portaria e achou uma folha dentro de um caderno: "TELEFONES CERTOS. Não mostrar para o Hélio". As pessoas, o festival e os números desta cena são fictícios.

Ela tinha normalizado a escala em março, igual à aula. Os telefones dos 18 coordenadores moravam em uma tabela só, e quem escrevia nela era a secretaria. Funcionou por sete semanas. O que ela achou no caderno era a tabela antiga, à mão.

Perguntou a Rita. O celular dela tinha sido roubado na quinta à tarde. A secretaria fechava às cinco e só voltava na segunda. Rita mandou o pedido de correção, avisou os voluntários por mensagem e, na sexta, alguém fez a lista. "Não era para esconder", disse. "Da última vez que corrigi por fora, ele ficou bravo com razão. Eu só não tinha outro jeito até segunda."

Hélio, da secretaria, também tinha história. No ano anterior, com a planilha aberta a todos, alguém ordenou uma coluna sem as outras e trocou quarenta telefones de dono. Um voluntário recebeu por engano a ligação sobre um acidente com o filho de outra pessoa. Foi Hélio quem ligou para se desculpar. E telefone é dado pessoal: se vazar, o nome no papel é o dele.

```svg alt="Uma tabela central com cadeado, aberta de segunda a sexta, e quatro folhas escondidas em volta com telefones diferentes" legenda="O dado continuou com um só lugar oficial. O trabalho de sábado não cabia no horário dele, e as cópias voltaram, agora sem ninguém saber."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><rect x="136" y="84" width="128" height="84" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><rect x="184" y="100" width="32" height="26" rx="4" fill="#facc15"/><path d="M190 100v-7a10 10 0 0 1 20 0v7" fill="none" stroke="#facc15" stroke-width="4"/><text x="200" y="146" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">oficial</text><text x="200" y="162" fill="#facc15" font-size="15" text-anchor="middle">seg. a sex.</text><rect x="14" y="24" width="92" height="58" rx="3" fill="#f3ead2" stroke="#f472b6" stroke-width="3" stroke-dasharray="6 5"/><path d="M24 40h50" stroke="#b9ad8c" stroke-width="3"/><text x="60" y="66" fill="#1d2630" font-size="16" text-anchor="middle" font-weight="700">5555</text><rect x="294" y="24" width="92" height="58" rx="3" fill="#f3ead2" stroke="#6aaeff" stroke-width="3" stroke-dasharray="6 5"/><path d="M304 40h50" stroke="#b9ad8c" stroke-width="3"/><text x="340" y="66" fill="#1d2630" font-size="16" text-anchor="middle" font-weight="700">1111</text><rect x="14" y="172" width="92" height="58" rx="3" fill="#f3ead2" stroke="#c084fc" stroke-width="3" stroke-dasharray="6 5"/><path d="M24 188h50" stroke="#b9ad8c" stroke-width="3"/><text x="60" y="214" fill="#1d2630" font-size="16" text-anchor="middle" font-weight="700">7777</text><rect x="294" y="172" width="92" height="58" rx="3" fill="#f3ead2" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 5"/><path d="M304 188h50" stroke="#b9ad8c" stroke-width="3"/><text x="340" y="214" fill="#1d2630" font-size="16" text-anchor="middle" font-weight="700">5551</text><path d="M106 72L134 92" fill="none" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="5 5"/><path d="M294 72L266 92" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="5 5"/><path d="M106 186L134 164" fill="none" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="5 5"/><path d="M294 186L266 164" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 5"/><text x="200" y="40" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">e no sábado?</text><text x="200" y="214" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">cópias</text><text x="200" y="232" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">escondidas</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0s" repeatCount="indefinite" path="M134 92L106 72"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-1.2s" repeatCount="indefinite" path="M266 164L294 186"/></circle></svg>
```

### O que o desenho tinha mudado sem dizer
A tabela única estava certa. Jussara tinha resolvido a contradição e, no mesmo comando, transferido um poder. Antes, cada coordenador corrigia o próprio número. Depois, passou a pedir. Ninguém anunciou isso, porque ela viu a mudança como técnica.

Van Alstyne, Brynjolfsson e Madnick estudaram esse efeito com um modelo econômico e alguns casos. Em um deles, as agências de um correio nacional mandavam seus dados a um escritório central, que os guardava e devolvia relatórios. O centro tinha pouco motivo para devolver depressa. As agências, sem relatório útil, tinham pouco motivo para mandar dado bom. No fim, nenhum dos dois tinha o que precisava [@vanalstyne1995, p. 16 do manuscrito]. A saída que propõem é uma regra: quem é indispensável para uma parte dos dados deve controlar essa parte [@vanalstyne1995, p. 18-19 do manuscrito].

São casos de entrevistas de 1991 e um modelo com suposições fortes, e não um experimento. O argumento, ainda assim, descreve a folha do caderno. Só Rita sabe o número novo de Rita. Hélio é indispensável para outra coisa: garantir que ninguém troque quarenta números de uma vez.

### Recolher as listas antes de decidir
Jussara tinha vontade de começar pelo desenho. Começou pedindo as folhas, com uma frase combinada antes com Hélio: "mandem as listas que tiverem; elas mostram onde o sistema falhou, e ninguém vai ser cobrado por ter feito uma". Chegaram sete. Comparadas com a tabela oficial, tinham 23 diferenças. Em nove, quem estava errada era a **oficial**.

Esse número mudou a conversa com Hélio mais do que qualquer princípio. As cópias escondidas eram um risco. Eram também o único lugar onde nove telefones certos existiam.

Três caminhos ficaram na mesa:
- **Cada coordenador edita a própria linha.** Resolve o sábado. Hélio perde a conferência antes, e um dígito errado só aparece quando alguém ligar.
- **Plantão na secretaria no fim de semana.** Mantém a conferência. Custa os fins de semana de Hélio, que ninguém tinha perguntado se podia.
- **Assumir a lista de sábado como oficial, com data.** Barato e honesto. Traz de volta as duas verdades, com hora marcada para a briga.

Ficaram com o primeiro e com uma trava pedida por Hélio: cada pessoa só altera a própria linha, o valor antigo fica guardado, e a troca avisa por e-mail a pessoa e a secretaria. Avisar o número antigo pareceu boa ideia por um minuto, até Rita lembrar com quem ele estava. Hélio passou a receber um resumo na segunda, em vez de um pedido na quinta.

Não saiu de graça. No primeiro sábado, um coordenador digitou um número sem o último dígito, e uma voluntária ficou quarenta minutos do lado de fora de um portão. A conferência de Hélio teria pegado. Jussara contou isso na reunião antes que alguém perguntasse, e acrescentou a checagem de tamanho. Se em dois meses houvesse mais de três casos assim, voltariam a discutir o plantão, com pagamento.

::: exercicio Responda a quem tem a lista
Em uma rede de postos de coleta, você centralizou os endereços. Um gerente, Abel, escreve: "Pode deixar o endereço central lá, mas o motorista usa a minha planilha, que está atualizada. Não precisa mexer no que funciona". Você sabe que a central atualiza endereços em até três dias úteis. Responda em até seis linhas.
:::
::: solucao
Uma versão: "Abel, obrigada por contar. Se a sua planilha está mais certa do que a central, o problema é meu, e quero ver a diferença antes de pedir qualquer mudança. Pode me mandar a versão de hoje? Vou comparar e devolver a lista do que divergiu, sem mudar a sua rota. Três dias é tempo demais para um motorista, então proponho que você corrija direto os endereços dos seus postos, e a central passa a receber o aviso. O que preciso em troca: que a planilha deixe de existir quando isso funcionar, porque os outros postos leem só a central. Você topa testar por duas semanas?"

**Correção, de 0 a 5.** Trata a planilha como informação, e não como desobediência (1). Reconhece a falha do próprio desenho, com o número de dias (1). Muda quem pode corrigir, e não só pede obediência (1). Diz por que a cópia não pode ficar para sempre (1). Marca um teste com prazo (1).
:::

**Um degrau acima.** Uma principal acrescenta uma linha a toda proposta que junta dados: "quem corrigia isto antes, quem corrige agora, e em quanto tempo?". Uma diretora repara em outra coisa. Hélio tinha avisado em abril, por escrito, que uma pessoa só não cobria um evento de sábado e domingo. Ela tinha respondido "vamos ver". A folha do caderno era a conta desse "vamos ver", paga por quem estava na portaria.

# agora
## Exercícios, da escala à prova de qualificação
::: exercicio Ache a chave e a forma
A tabela `(leitora, livro, titulo, editora, cidade_da_editora, retirada)` obedece a: livro determina título e editora; editora determina a cidade; leitora e livro juntos determinam a data de retirada. Ache a chave, diga em que forma a tabela está e divida-a.
:::
::: solucao
O fecho de `{leitora, livro}` acrescenta a retirada, o título, a editora e a cidade: é tudo. Nenhuma das duas sozinha chega lá, e as outras colunas nunca aparecem sozinhas de um lado esquerdo que devolva leitora. A chave é `(leitora, livro)`.

Título depende só do livro, que é um pedaço da chave. A tabela não está nem na segunda forma. A divisão: `(livro, titulo, editora)`, `(editora, cidade)` e `(leitora, livro, retirada)`. As três ficam na forma de Boyce e Codd, e nenhuma regra se perde.

Repare no que a chave diz: cada leitora retira cada livro uma vez só na vida. Se isso é falso, a regra dada estava errada, e a data precisa entrar na chave.
:::

::: exercicio Duas colunas nunca dão trabalho
Prove que toda tabela com duas colunas está na forma de Boyce e Codd.
:::
::: solucao
Sejam $A$ e $B$ as colunas. As únicas regras não triviais têm uma coluna de cada lado, ou o lado esquerdo vazio. Se vale $A \to B$, o fecho de $A$ é a tabela inteira, e $A$ é superchave. O mesmo para $B \to A$. Uma regra com lado esquerdo vazio, $\emptyset \to B$, diz que a coluna $B$ é constante; esse caso quebra a afirmação, porque o vazio não determina $A$. Excluídas as colunas constantes, a afirmação vale.

A exceção costuma ficar de fora dos livros. Ela tem sentido prático: uma coluna que vale sempre a mesma coisa é um fato sobre a tabela, e não sobre a linha.
:::

::: exercicio Quando a cópia compensa
Um painel lê o nome da região junto com o pedido 200 mil vezes por dia. São 12 regiões e 6 milhões de pedidos. Os nomes mudam, em média, uma vez a cada dois anos. Aplique a conta $L < (k-1)T$ e diga o que ela não mostra.
:::
::: solucao
As cópias de cada nome são $k = 6.000.000/12 = 500.000$, e $T = 1/730$ por dia. O limite é $(k-1)T \approx 685$ leituras por dia. Com 200 mil, a cópia faz menos trabalho.

O que a conta não mostra: a mudança, quando vier, altera 500 mil linhas de uma vez, talvez em horário ruim. E, se o painel deve mostrar o nome que valia no dia do pedido, a pergunta deixa de ser de desempenho, porque passam a ser dois fatos.
:::

::: exercicio Duas regras apertam mais do que uma
Agora valem $A \to C$ e $B \to C$, e $m$ linhas têm os mesmos valores de $A$, $B$ e $C$. Mostre que o conteúdo de informação de um $C$ é $\frac14 + \frac12\left(\frac34\right)^{m-1} + \frac14\left(\frac58\right)^{m-1}$. Para onde ele vai quando $m$ cresce?
:::
::: solucao
Separe pelos valores que sobraram em $A$ e $B$ na própria linha.
- **Nenhum**, com chance $1/4$: nada denuncia $C$. Contribui com $1/4$.
- **Só um**, com chance $1/2$: cada outra linha denuncia se conservou esse valor e o $C$, com chance $1/4$. Nenhuma denuncia com chance $(3/4)^{m-1}$.
- **Os dois**, com chance $1/4$: cada outra linha denuncia se conservou $C$ e ao menos um entre $A$ e $B$, com chance $\frac12 \cdot \frac34 = \frac38$. Nenhuma denuncia com chance $(5/8)^{m-1}$.

Somando, sai a fórmula. Com $m$ grande, ela vai a $1/4$, metade do caso de uma regra só.
```python rodar
from itertools import product


def contado(m):
    livres = total = 0
    for v in product((0, 1), repeat=3 * m - 1):
        a, b, c = v[:m], v[m : 2 * m], (0,) + v[2 * m :]
        deduz = any(c[i] and ((a[0] and a[i]) or (b[0] and b[i])) for i in range(1, m))
        livres += not deduz
        total += 1
    return livres / total


def formula(m):
    return 1 / 4 + 0.75 ** (m - 1) / 2 + 0.625 ** (m - 1) / 4


for m in (2, 3, 4):
    print(f"{m} linhas: {contado(m):.3f} e {formula(m):.3f}")
```
Os três valores são os que Kolahi e Libkin publicam para esse caso [@kolahi2008, p. 8 do manuscrito].
:::

::: exercicio Nível de qualificação: a regra que quase vale
Uma clínica registra `atendimento(paciente, profissional, data, hora, sala, convenio)`. A recepção afirma: "cada profissional tem a sua sala". Em 4.200 atendimentos, 37 contrariam a frase. A limpeza diz: "às quintas, a Dra. Ivone usa a sala 3". Uma analista mostra que `(profissional, dia da semana)` determina a sala em 4.198 dos 4.200. Os números são inventados.
1. Qual regra você aceita?
2. Desenhe as tabelas.
3. O setor de infecções precisa saber em que sala cada paciente **esteve**. Muda algo?
:::
::: solucao
**1.** Nenhuma por contagem. A primeira frase é falsa como regra e verdadeira como costume. A segunda, da analista, tem só dois desvios, e a pergunta é o que eles são. Se foram trocas de última hora, a regra vale para o **planejado** e não para o **ocorrido**. Se foram erros de digitação, vale para os dois, e as linhas devem ser corrigidas.

**2.** Uma resposta defensável separa os dois fatos. `alocacao(profissional, dia_semana, sala)`, com chave `(profissional, dia_semana)`, guarda o plano. `atendimento(paciente, profissional, data, hora, sala)` guarda o que aconteceu, com a sala real. A sala aparece nas duas e **não** é redundante: tapando a sala de um atendimento, o plano não obriga o valor, só o sugere. Falta uma regra a declarar: `(sala, data, hora)` é única, se duas consultas não cabem na mesma sala. O convênio pede outra pergunta: é do paciente, ou daquele atendimento?

Outra resposta defensável guarda só o plano e uma tabela de exceções, `(profissional, data, sala)`. Ocupa menos e mostra bem as trocas. Depende de alguém registrar a exceção no dia.

**3.** Muda a escolha. Para rastrear contágio, o dado que serve é o ocorrido. A versão com exceções responde errado sempre que alguém esquecer de anotar, e o erro só aparece no dia em que mais importa.

**Correção.** Metade dos pontos para quem distingue plano e ocorrido. Perde pontos quem aceita a regra por ter 99,95% de acerto. Ganha quem diz com quem conversaria sobre as duas linhas, e o que cada resposta mudaria no desenho.
:::

## Um roteiro de pesquisa que cabe em um mês
**Pergunta.** Em um banco que você mantém, quantas tabelas têm uma regra que não parte de superchave, e quantas dessas regras já estão violadas nos dados?

**Método.** Escolha dez tabelas em uso. Para cada uma, escreva as regras com quem a alimenta, antes de olhar os dados. Depois rode, para cada $X \to Y$, uma consulta que agrupe por $X$ e conte valores distintos de $Y$ acima de um. Compare com uma busca automática de dependências e anote quantas das sugeridas a pessoa reconhece como regra.

**Medida.** Regras declaradas, violadas, e o tempo que levou para resolver cada contradição.

**Ameaças à validade.** Quem alimenta a tabela pode descrever o costume, e não a regra. Dez tabelas escolhidas por você não são uma amostra.

**O que mudaria a conclusão.** Se quase nenhuma regra solta estiver violada, a disciplina das pessoas está fazendo o trabalho do esquema. Vale perguntar o que acontece quando elas saírem de férias.

# lembrar
## O que é prova, o que é medida e o que é escolha
- **Provado.** O fecho decide se uma regra decorre das outras. Em duas partes, separar só é seguro quando as colunas comuns determinam um dos lados. Há esquemas em que não se pode ter, ao mesmo tempo, nenhuma repetição e todas as regras conferíveis em uma tabela só.
- **Medido, em um caso.** Em um catálogo de filmes, só com leituras, passar da primeira à segunda forma quadruplicou a vazão, e ir à quarta não mudou quase nada.
- **Escolha.** Quais regras são do negócio, até que forma ir, que cópias manter, e quem pode corrigir cada fato.

**Até onde lemos.** Das obras desta aula, seis foram lidas só no resumo: a de Bernstein, as duas de Fagin, a de Arenas e Libkin, a de Darwen, Date e Fagin, e o experimento de Bowen e colegas. O que dizemos delas é o que o resumo diz.

::: debate Normalizar ainda compensa?
**Sim, por padrão**, dizem Papenbrock e Naumann. Memória barata não torna barato o dado errado, e separar pode até acelerar. Repetir deveria ser uma decisão consciente, tomada por último [@papenbrock2017, p. 2 do PDF].

**Depende de quem lê**, sugere o experimento de Bowen, O'Farrell e Rohde. Pessoas que escrevem consultas foram pior com um modelo lógico mais expressivo e maior do que com um correspondente mais enxuto [@bowen2009]. Mais tabelas são mais lugares para se perder.

**Depende da pergunta**, mostra Kohita com oito modelos de linguagem que escrevem SQL. Em dados reais de artigos científicos, as consultas de resumo saíram em média 0,30 ponto piores na versão repetida, porque os modelos contavam a mesma coisa mais de uma vez. Nas de busca, a diferença média foi de 0,13 [@kohita2025, p. 5].

As três posições cabem juntas se o esquema que guarda e o que se mostra puderem ser diferentes. Guardar separado, e oferecer uma visão pronta para quem pergunta, atende à primeira e à segunda.
:::

## Problemas em aberto e como atacá-los
::: aberto O custo das regras que não viram chave
Um banco confere chaves com um índice. Uma dependência que não é chave precisa de gatilho ou de código no programa. Zhang e Link propõem conferir por chaves tudo o que for possível, e deixar para o resto o mínimo. Em dados feitos para o teste, um exemplo com endereço, cidade e código postal ficou 99% mais rápido na inserção [@zhang2024, p. 1578-1579]. **Pergunta:** quanto sobra desse ganho em uma carga real, com gravações concorrentes? **Ameaça:** as amostras do artigo foram montadas para mostrar o efeito. **Mudaria a conclusão:** se as violações fossem raras, conferir em lote, à noite, custaria menos do que qualquer das duas.
:::
::: aberto Pedir a uma máquina que normalize
Koh e colegas montaram um teste com 3.275 casos para modelos de linguagem. Com as dependências dadas, a nota média de quatro modelos abertos foi 0,34 de 1. Quando as regras de negócio vinham em texto corrido, caiu para 0,21. Em mais da metade das tabelas que já estavam certas, os modelos dividiram sem necessidade [@koh2026, p. 5-6 do PDF]. O gargalo não foi dividir, e sim **descobrir a regra**. **Pergunta:** o resultado melhora se o modelo puder fazer perguntas a uma pessoa em vez de adivinhar? **Ameaça:** tabelas de teste nascem de esquemas públicos, que o modelo pode já ter visto.
:::
::: aberto Quem corrige, e em quanto tempo
Não encontramos nesta busca um estudo que meça quantas cópias paralelas surgem depois que um dado é centralizado, em função do tempo de correção. **Método:** registrar, por três meses, os pedidos de correção e o tempo de resposta, e perguntar, com anonimato, quem mantém lista própria. **Ameaça:** quem esconde a lista também esconde da pesquisa. A frase que Jussara combinou com Hélio é parte do método.
:::

## Para a segunda-feira
Escolha uma tabela sua e escreva as regras dela em português, uma por linha: "isto determina aquilo". Para cada uma, responda a três perguntas. O lado esquerdo é chave? Alguma linha já desmente? **Quem corrige o valor quando ele muda, e em quanto tempo?** A terceira não está em nenhuma forma normal, e é a que explica a folha dentro do caderno.

Para continuar, leia o guia de Kent, curto e sem símbolos, e depois os capítulos 8 e 11 de Abiteboul, Hull e Vianu, que a própria autoria deixa abertos. O passo seguinte no curso é [aula:oltp], que discute quando a leitura pede outro desenho, e [aula:grao], que começa pela pergunta "o que é uma linha?" do lado de quem analisa.
