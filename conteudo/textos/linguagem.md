# ideia
## Homônimo é uma relação, e dá para desenhá-la
"A mesma palavra, dois sentidos" parece uma observação sobre gente. Ela também pode ser escrita como matemática, e isso ajuda a separar defeito de diferença legítima.

Florian Deissenboeck e Markus Pizka estudaram nomes em código. Eles partem de um conjunto de nomes $N$, um conjunto de conceitos $C$ e uma relação $R \subseteq N \times C$ que diz qual nome é usado para qual conceito. Um nome ligado a mais de um conceito é um *homônimo*. Dois nomes que dividem um conceito são *sinônimos*. O sistema de nomes é consistente quando $R$ é uma correspondência de um para um [@deissenboeck2006, p. 267-268]. O exemplo deles de homônimo em inglês é justamente *book*, que é livro e também é reservar.

::: definicao Consistência dentro de um contexto
Seja $K$ o conjunto de contextos e $R \subseteq K \times N \times C$ a relação "no contexto $k$, o nome $n$ quer dizer o conceito $c$". O contexto $k$ é **livre de homônimos** quando cada nome tem no máximo um conceito em $k$. Ele é **consistente** quando, além disso, cada conceito tem no máximo um nome em $k$.
:::

A diferença entre as duas versões é uma letra, o $k$. Na primeira, "livro" com dois sentidos é um defeito. Na segunda, "livro" pode estar certo dos dois lados, e o defeito passa a ser outro: usar o nome *sem dizer em qual contexto*. Os próprios autores avisam que o conjunto de conceitos vale para um escopo, que pode ser um programa, um domínio ou uma organização [@deissenboeck2006, p. 266]. A extensão com $k$ é desta aula. Ela põe em símbolos a frase de Eric Evans: um modelo, como qualquer expressão, só tem significado em um contexto, e por isso é preciso declarar onde ele se aplica [@evans2015, p. 2].

## Linguagem ubíqua não quer dizer linguagem da empresa inteira
"Ubíqua" significa "presente em toda parte", e o nome engana. Evans pede que o time use a mesma linguagem nos desenhos, na escrita, no código e sobretudo na fala, *dentro de um contexto delimitado* [@evans2015, p. 4]. Ela é ubíqua entre atividades, e não entre departamentos.

Há uma segunda frase dele que costuma passar batida: mudar a linguagem é mudar o modelo [@evans2015, p. 4]. Se a estante começa a dizer "exemplar" no lugar de "livro", a classe, a tabela e o teste mudam junto. Um glossário que muda sozinho vira a descrição de um sistema que não existe.

E há uma terceira, sobre a direção do esforço. Traduzir entre o jargão de quem conhece o assunto e o de quem programa enfraquece a conversa, mas nenhum dos dois dialetos serve sozinho como língua comum [@evans2015, p. 3]. A linguagem ubíqua, portanto, não é "falar como o cliente fala". É uma terceira língua, construída, em que os dois lados cedem.

Nem todo livro de DDD conta essa parte assim. Vlad Khononov põe o peso de um lado: a linguagem ubíqua é a língua do negócio, feita só de termos do negócio, e quem conhece o assunto precisa se sentir à vontade nela [@khononov2021, p. 25]. Parece o contrário de uma terceira língua. Páginas depois, ele reconhece que o trabalho também é de criação conjunta, porque o conhecimento de quem vive o assunto tem lacunas que só a pergunta revela [@khononov2021, p. 30]. As duas leituras cabem em uma regra, que é desta aula: a *palavra* vem de quem vive o problema, e a *precisão* se constrói a dois. "Exemplar" já existia na estante. O que o time acrescentou foi a decisão de que exemplar nunca é obra.

## Cinco tradições olharam para o mesmo problema
| Tradição | O que ela chama de problema | O que ela propõe |
|---|---|---|
| Interação humano-computador | pessoas escolhem palavras diferentes para a mesma coisa | aceitar muitos nomes na entrada [@furnas1987] |
| Qualidade de código | o mesmo identificador para conceitos diferentes, e o contrário | um nome por conceito, com dicionário vigiado por ferramenta [@deissenboeck2006] |
| Integração de dados | fontes que usam o mesmo campo com definições diferentes | declarar o contexto de cada fonte e converter [@firat2003] |
| Engenharia de requisitos | o vocabulário de quem vive o problema é desconhecido de quem programa | registrar cada termo com o que ele é e o que ele provoca [@kaplan2000] |
| Domain-driven design | um modelo usado onde ele não vale | um modelo por contexto e tradução na passagem [@evans2015] |

Duas linhas parecem se contradizer. Furnas quer mais nomes, Deissenboeck e Pizka querem um só. A contradição some quando se pergunta **quem está usando a palavra, e para quê**. Quem *procura* digita a palavra que lhe ocorre, e um campo de busca que aceita um termo só falha com muita gente. Quem *lê* código precisa saber a que conceito o nome se refere. Cabem as duas coisas no mesmo sistema: muitos nomes na busca e um nome no modelo. Esta conciliação é uma leitura da aula, e não uma conclusão dos estudos.

## Uma raiz latino-americana: o léxico ampliado da linguagem
Julio Cesar Sampaio do Prado Leite, da PUC-Rio, e colegas da Argentina tratavam a linguagem do problema como o primeiro produto do trabalho antes de "linguagem ubíqua" virar um termo conhecido. No **léxico ampliado da linguagem** (LAL, ou LEL em espanhol e inglês), cada símbolo tem um ou mais nomes, uma *noção*, que diz o que ele é, e um *impacto*, que diz como ele age ou o que recai sobre ele. Os símbolos são sujeitos, objetos, verbos ou estados [@kaplan2000, p. 73-74].

Duas regras governam a escrita. A *circularidade* pede que uma definição use outros símbolos do léxico sempre que puder. O *vocabulário mínimo* pede o menor número possível de palavras de fora [@kaplan2000, p. 75]. O efeito é um texto em rede: se "exemplar" aparece na definição de "empréstimo", quem lê chega à definição dele.

A parte do impacto é a que mais ajuda a achar fronteiras. "Livro: obra publicada" e "livro: objeto de papel" até parecem conciliáveis. Já "quando alguém leva, o livro fica indisponível" só é verdade em um dos lados. A noção disfarça o conflito que o impacto mostra. O mesmo grupo catalogou os defeitos das primeiras versões, e um deles interessa muito aqui: registrar como sinônimos dois símbolos parecidos que só são equivalentes em *parte* do problema [@kaplan2000, p. 77].

Khononov chega ao mesmo ponto pelo lado do defeito: um glossário guarda bem os substantivos e mal o comportamento, que são as regras e o que nunca pode acontecer. Ele sugere somar casos de uso ou testes escritos como cenários [@khononov2021, p. 29]. O impacto do léxico é uma resposta mais antiga à mesma falta, dentro do próprio verbete.

O tema continua vivo. Em 2026, pesquisadores ligados a La Plata descreveram o léxico como uma ontologia que o computador confere durante a escrita, e ilustraram a ideia com uma linha aérea [@alcantara2026].

## Uma ressalva de linguista
Quem estuda línguas separa dois casos que a engenharia costuma juntar. *Homonímia* é o acaso da forma, como a manga fruta e a manga da camisa. *Polissemia* é uma palavra com sentidos diferentes e aparentados. Ferrari e Esuli classificam como polissemia o caso de *argument*, que é proposição lógica para uma área e disputa para outra [@ferrari2019, p. 21]. "Livro" obra e "livro" volume também é polissemia.

Esta aula usa "homônimo" no sentido amplo de Deissenboeck e Pizka, que cobre os dois. Para o banco de dados tanto faz. Para a conversa, não: a homonímia ninguém confunde, e a polissemia passa despercebida porque os sentidos se tocam. É a segunda que você precisa procurar.

## Três coisas que parecem homônimo e não são
**Sinônimo** é o defeito espelhado: "cliente" e "freguesa" com os mesmos dados e as mesmas regras. Não indica fronteira. Pede uma escolha. Só confira antes se as regras são mesmo iguais: Khononov avisa que, na maioria das vezes, palavras tratadas como sinônimas escondem conceitos diferentes [@khononov2021, p. 26]. Se "sócia" e "leitora" parecem a mesma pessoa, pergunte se toda leitora paga mensalidade.

**Representação diferente** também não é homônimo. Aykut Firat, na tese de doutorado no MIT, chama de heterogeneidade *contextual* o caso em que a definição é a mesma e a forma varia, como preço sem imposto em dólares ou em milhares de euros. Chama de *ontológica* aquela em que a própria definição muda: preço sem imposto e preço com imposto [@firat2003, p. 37-39]. A primeira pede conversão. A segunda pede que alguém conheça a regra que liga os dois conceitos, e às vezes essa regra não existe.

**Mudança no tempo** é o terceiro caso. Firat mostra uma empresa cuja "receita", em uma mesma base, incluía certos itens antes de 1996 e deixou de incluir depois [@firat2003, p. 41]. Uma palavra, uma área, dois sentidos, separados por uma data. Nenhuma fronteira entre times resolve isso. A definição precisa de vigência, como um preço.

O que fazer *depois* de achar o sinal pertence às aulas vizinhas: classificar e dar dono está em [aula:contexto2], e nomear a relação entre dois contextos está em [aula:mapa]. Quando o conflito é de um número, e não de uma entidade, veja [aula:semantica]. Quando a definição precisa ser formal, veja [aula:ontologia].

# imagine
A manga da feira e a manga da camisa acertam em um ponto: ninguém precisa vencer. As duas palavras funcionam, cada uma na sua barraca.

A comparação engana porque as duas mangas não têm nada a ver uma com a outra. Em uma organização, o caso difícil é o contrário: os sentidos são **parentes**. O livro do catálogo e o livro da estante falam do mesmo Dom Casmurro. Por serem tão próximos, cada pessoa ouve a palavra, entende algo razoável e não pergunta. O comprimento da manga nunca entraria por engano em uma tabela de frutas. O número de volumes entra, sem barulho, em um relatório de obras.

Ela também esconde o trabalho da passagem. Entre a feira e o ateliê ninguém traduz nada. Entre o catálogo e a estante, alguém precisa dizer a qual obra pertence cada volume, e manter isso certo todos os dias.

# preveja
## A gente acha que combina mais do que combina
Quando a pergunta "quantos livros temos?" recebe 2 e 4, o primeiro impulso é procurar o erro. Esse impulso foi medido, com palavras bem mais comuns que as de um sistema.

Louis Marti e colegas pediram a 1.799 pessoas nos Estados Unidos julgamentos de semelhança sobre animais ou sobre políticos, do tipo "o que se parece mais com um tentilhão: uma baleia ou um pinguim?" [@marti2023, p. 83-84]. Cada pergunta aparecia duas vezes. A mesma pessoa repetiu a resposta em 88% dos casos: não era chute. Duas pessoas sorteadas concordaram em 50% [@marti2023, p. 84].

Um modelo estatístico agrupou as respostas em conceitos. A chance de duas pessoas estarem no mesmo grupo ficou entre 14% e 70% para animais e entre 13% e 33% para políticos. E veio a parte que interessa a quem projeta sistemas: em quase toda a faixa, as pessoas previam que cerca de dois terços das outras concordariam com elas, *qualquer que fosse o acordo real* [@marti2023, p. 87].

Discordar sobre um sentido é comum. **Não saber que se discorda** é o que deixa a reunião terminar com todo mundo satisfeito. A previsão de quem fala não serve de termômetro, porque quase não se mexe quando o acordo cai.

O estudo tem limites. Mede animais e políticos, e não vocabulário de trabalho. A amostra vem de plataformas de tarefas pagas, só com gente que está nos Estados Unidos, e os próprios autores a consideram homogênea [@marti2023, p. 90]. Colegas de profissão podem combinar mais. O resultado autoriza a pergunta, e não um número para a sua organização.

## Do acordo entre duas pessoas ao acordo da sala
Suponha que uma palavra tenha vários sentidos em circulação e que uma fração $p_i$ das pessoas use o sentido $i$. A chance de duas pessoas sorteadas usarem o mesmo é $A = \sum p_i^2$. Para $n$ pessoas, é $\sum p_i^n$. Em geral só temos alguma ideia de $A$. Dá para limitar o resto.

::: teorema Acordo de uma sala a partir do acordo de uma dupla
Se as pessoas são sorteadas de forma independente e $A = \sum_i p_i^2$, então, para todo $n \ge 2$,
$$ A^{n-1} \le \sum_i p_i^n \le A^{n/2} $$
:::

::: demonstracao
**Lado esquerdo.** Escreva $\sum p_i^n = \sum p_i \cdot p_i^{n-1}$. É a média de $p_i^{n-1}$ com pesos $p_i$, que somam 1. A função $x^{n-1}$ é convexa para $x \ge 0$. A média da função é pelo menos a função da média (desigualdade de Jensen), e a média de $p_i$ com pesos $p_i$ é $A$. Logo a soma é pelo menos $A^{n-1}$.

**Lado direito.** Divida cada $p_i$ por $\sqrt{A}$ e chame o resultado de $q_i$. Então $\sum q_i^2 = 1$, cada $q_i \le 1$ e, para $n \ge 2$, $q_i^n \le q_i^2$. Somando, $\sum q_i^n \le 1$, isto é, $\sum p_i^n \le A^{n/2}$.
:::

```python rodar
def todos_iguais(partes, pessoas):
    return sum(p**pessoas for p in partes)


palavras = {
    "um sentido domina": [0.8, 0.1, 0.1],
    "dois sentidos fortes": [0.5, 0.5],
    "cinco sentidos iguais": [0.2] * 5,
}
print("pessoas na sala:      2      3      5      8")
for nome, partes in palavras.items():
    linha = [todos_iguais(partes, n) for n in (2, 3, 5, 8)]
    print(f"{nome:22}" + "  ".join(f"{100 * x:4.1f}%" for x in linha))

print("limites para 5 pessoas, conhecendo só o acordo entre duas:")
for dupla in (0.14, 0.50, 0.70):
    print(f"  dupla {dupla:.2f}: entre {dupla**4:.4f} e {dupla**2.5:.4f}")
```

Leia a segunda linha da tabela. Uma dupla concorda metade das vezes. Em uma sala de cinco, o acordo de todos cai para 6%. As frações são inventadas, mas os limites valem para quaisquer frações. Mesmo com uma dupla que concorda em 70%, o topo da faixa do estudo, cinco pessoas compartilham o sentido em no máximo 41% dos casos. Quanto mais áreas na reunião, menos o silêncio quer dizer concordância.

A hipótese de independência é forte. Quem trabalha junto há anos não é sorteado. O modelo vale melhor para a primeira reunião entre áreas, justamente a que define o nome das tabelas.

# rodar
## Achar contextos é colorir um mapa
No desafio desta aula, a lista mostra palavras com mais de um sentido. Falta o passo seguinte: dadas várias áreas e várias palavras, **quantos contextos são precisos**, no mínimo?

Desenhe um ponto por área. Ligue duas áreas quando elas usam alguma palavra com sentidos diferentes. Um contexto livre de homônimos é um grupo de áreas sem nenhuma ligação entre si. Dividir as áreas em contextos é pintar os pontos de modo que pontos ligados tenham cores diferentes, uma cor por contexto.

::: teorema O número mínimo de contextos
Suponha que cada área use cada palavra com um único sentido. O menor número de contextos livres de homônimos que cobre todas as áreas é o menor número de cores que pinta o grafo de conflitos sem repetir cor em pontos ligados.
:::

::: demonstracao
Um grupo de áreas tem um homônimo quando existem uma palavra e dois sentidos usados no grupo. Como cada área tem um só sentido por palavra, esses dois sentidos vêm de duas áreas diferentes, e elas estão ligadas no grafo. No outro sentido, se duas áreas do grupo estão ligadas, a palavra que as liga é um homônimo no grupo. Então "livre de homônimos" e "sem ligação dentro do grupo" são a mesma condição. Uma divisão em $k$ contextos válidos é exatamente uma pintura com $k$ cores, e o mínimo de uma é o mínimo da outra.
:::

```python rodar
from itertools import product

sentido = {
    "catálogo": {"livro": "obra", "título": "nome da obra"},
    "estante": {"livro": "volume", "leitora": "quem pega livros"},
    "empréstimo": {"livro": "volume", "leitora": "quem pega livros"},
    "eventos": {"leitora": "quem lê em voz alta", "título": "nome da obra"},
    "compras": {"livro": "item da nota", "título": "nome da obra"},
}
areas = list(sentido)


def brigam(a, b):
    return [p for p in sentido[a] if sentido[b].get(p, sentido[a][p]) != sentido[a][p]]


conflitos = {(a, b): brigam(a, b) for a in areas for b in areas if a < b and brigam(a, b)}
for par, palavras in conflitos.items():
    print(" x ".join(par), "->", ", ".join(palavras))


def divisoes(k):
    validas = set()
    for cores in product(range(k), repeat=len(areas)):
        cor = dict(zip(areas, cores))
        if all(cor[a] != cor[b] for a, b in conflitos):
            grupos = [tuple(a for a in areas if cor[a] == c) for c in range(k)]
            validas.add(tuple(sorted(g for g in grupos if g)))
    return sorted(validas)


for k in (1, 2, 3):
    achadas = divisoes(k)
    print(f"até {k} contexto(s): {len(achadas)} divisão(ões)")
for divisao in achadas:
    print("  ", " | ".join(" + ".join(g) for g in divisao))
```

São cinco áreas e três palavras. Um contexto não serve, nem dois. Com três, aparecem **duas** respostas igualmente boas: eventos pode morar com compras ou com o catálogo. As palavras não desempatam.

```svg alt="Grafo de cinco áreas. Catálogo, estante, empréstimo e compras se ligam por conflito de sentido, menos estante com empréstimo. Eventos se liga só a estante e empréstimo, e tem borda tracejada" legenda="Cada linha vermelha é uma palavra em disputa. Áreas ligadas não podem ter a mesma cor. Eventos está tracejado porque aceita o amarelo do catálogo ou o verde de compras: a linguagem não decide."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M200 34L68 125" stroke="#fb8b8b" stroke-width="2.5"/><path d="M200 34L332 125" stroke="#fb8b8b" stroke-width="2.5"/><path d="M200 34L200 125" stroke="#fb8b8b" stroke-width="2.5"/><path d="M68 125L200 125" stroke="#fb8b8b" stroke-width="2.5"/><path d="M200 125L332 125" stroke="#fb8b8b" stroke-width="2.5"/><path d="M68 125L200 216" stroke="#fb8b8b" stroke-width="2.5"/><path d="M332 125L200 216" stroke="#fb8b8b" stroke-width="2.5"/><rect x="145" y="16" width="110" height="36" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="200" y="40" font-size="16" fill="#e6edf3" text-anchor="middle">catálogo</text><rect x="10" y="107" width="116" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="68" y="131" font-size="16" fill="#e6edf3" text-anchor="middle">estante</text><rect x="274" y="107" width="116" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="332" y="131" font-size="16" fill="#e6edf3" text-anchor="middle">empréstimo</text><rect x="148" y="107" width="104" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="200" y="131" font-size="16" fill="#e6edf3" text-anchor="middle">compras</text><rect x="145" y="198" width="110" height="36" rx="8" fill="#17202c" stroke="#e6edf3" stroke-width="3" stroke-dasharray="7 5"/><text x="200" y="222" font-size="16" fill="#e6edf3" text-anchor="middle">eventos</text><text x="200" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">estante e empréstimo dividem a mesma cor</text></svg>
```

## O que o modelo ensina sobre o método
**A linguagem proíbe, e não escolhe.** Ela diz quem não pode ficar junto. Quem *deve* ficar junto vem de outro lugar: das regras que mudam ao mesmo tempo, dos dados gravados juntos, do time que existe. "Eventos + compras" é válido no grafo e estranho na biblioteca. Khononov diz isso sem grafo: a coerência da linguagem mostra o maior contexto possível, e dividir mais é uma decisão de projeto, que se paga em integração [@khononov2021, p. 37-38].

**O grafo só enxerga o que foi perguntado.** Compras e eventos não têm conflito porque a única palavra em comum é "título". Pergunte por "fornecedora" e talvez surja um. Um grafo com poucas ligações pode ser sinal de harmonia ou de entrevista curta.

**Uma ligação errada custa um contexto.** Se quem trabalha na estante e quem trabalha no empréstimo descrevem o mesmo volume com palavras diferentes, uma lista que compara textos cria um conflito falso, e o mínimo sobe. Por isso a comparação de sentidos precisa de gente, mesmo quando a conta é do programa.

**Com muitas áreas, não há atalho geral conhecido.** Qualquer grafo pode aparecer: invente uma palavra nova para cada ligação, com um sentido em cada ponta. Logo, decidir se três contextos são suficientes é tão difícil quanto decidir se um grafo qualquer pode ser pintado com três cores, um problema NP-completo [@beigel2005]. Na prática isso não assusta, porque dez ou vinte áreas cabem em uma busca exaustiva bem feita. Serve de vacina contra a ferramenta que promete a divisão ótima de uma empresa inteira.

::: experimento Refaça com as suas palavras
Troque o dicionário `sentido` por três áreas e cinco palavras do seu trabalho. Preencha cada célula com a resposta que a pessoa deu, e só depois rode. Compare o número de contextos com o número de sistemas que existem hoje. Se o grafo pede três e há um sistema só, procure nele uma tabela com colunas que metade das áreas nunca preenche.
:::

# linhas
## O erro que o banco de dados aceita sem reclamar
O exemplo conta coisas diferentes nas duas últimas linhas e mostra isso, porque os rótulos foram escritos. Tire os rótulos e o engano passa. Aqui, uma loja anota o preço sem taxa, e uma oficina anota com 10% de taxa. As duas colunas se chamam `preco` e têm o mesmo tipo.

```sql rodar
create table loja (dia integer, preco decimal(8, 2));
create table oficina (dia integer, preco decimal(8, 2));
insert into loja values (1, 100.00), (2, 200.00);
insert into oficina values (1, 110.00), (2, 220.00);

select 'soma cega' as conta, sum(preco) as total
from (select preco from loja union all select preco from oficina)
union all
select 'tudo sem taxa', sum(sem_taxa)
from (
    select preco as sem_taxa from loja
    union all
    select cast(preco / 1.10 as decimal(8, 2)) from oficina
)
order by total desc;
```

A soma cega dá 630, a conta com um só sentido dá 600, e as duas consultas terminam bem. O tipo `decimal` garante que são números. Nada na tabela garante que são números *da mesma coisa*. Quem escreve `preco_com_taxa` põe no nome a informação que o tipo não carrega.

Isso acontece com dados de gente cuidadosa. Na tese de Firat, duas bases financeiras comerciais foram comparadas para as mesmas empresas. A variação registrada foi de 20% nas vendas líquidas e de 40% no número de funcionários [@firat2003, p. 36]. Parte dela vinha de incluir ou não quem é temporário e quem trabalha em subsidiárias [@firat2003, p. 40]. Nenhuma das bases estava errada. Um dos exemplos do trabalho parece saído desta aula: em uma fonte, "clientes" soma consumidores finais e distribuidores; em outra, soma consumidores finais e *possíveis* clientes [@firat2003, p. 40].

## Traduzir é uma função, e ela tem direção
Quando dois contextos precisam se falar, alguém escreve uma tradução. Vale perguntar o que ela perde.

::: teorema Ida e volta
Sejam $A$ e $B$ os conjuntos de coisas que cada contexto sabe nomear, e $f: A \to B$ a tradução. Existe uma tradução de volta $g: B \to A$ com $g(f(a)) = a$ para todo $a$ se, e somente se, $f$ nunca leva duas coisas diferentes para a mesma.
:::

::: demonstracao
Se $f(a) = f(a')$ e existe $g$, então $a = g(f(a)) = g(f(a')) = a'$. Portanto $f$ não junta coisas diferentes. No outro sentido, se $f$ não junta, cada $b$ que veio de $A$ veio de um único $a$, e definimos $g(b)$ como esse $a$. Para os $b$ que não vieram de $A$, escolha qualquer valor.
:::

Na biblioteca, os volumes 101, 102 e 103 vão todos para a obra Dom Casmurro. Da estante para o catálogo existe função. Do catálogo para a estante, não: "a obra Dom Casmurro" não diz *qual* volume. É por isso que a classe `Livro` única quebra em `emprestado`, e o defeito tem uma direção previsível: guardar no lado grosso um fato que só existe no lado fino.

A regra prática é perguntar, para cada campo, **em qual dos dois lados ele tem um só valor**. Autoria tem um só valor por obra. Página dobrada, por volume. Prazo de empréstimo, por volume e por leitora ao mesmo tempo, e isso avisa que falta um terceiro conceito, o empréstimo.

## Da entrevista ao código, em cinco passos
**1. Colha frases, e não definições.** Peça "me conte o que acontece quando um livro volta". A definição sai polida; a frase traz os verbos. É a diferença entre noção e impacto do léxico ampliado.

**2. Escreva a palavra com a área ao lado.** `livro@estante`, `livro@catálogo`. A marca feia obriga a decidir de quem é a frase. É marca de caderno, e não nome de classe. Khononov critica levar o prefixo para o código: ninguém fala assim, e dois modelos lado a lado convidam ao engano [@khononov2021, p. 35]. No código, quem diz a área é a fronteira do módulo.

**3. Teste com uma pergunta que separa.** "Se uma leitora leva um, sobram quantos?" Uma boa pergunta tem resposta diferente em cada sentido. Se todas as perguntas dão a mesma resposta, há um sentido só, dito com sotaques.

**4. Devolva a frase.** Diga a regra com as suas palavras e deixe a pessoa corrigir. Não pergunte "você concorda?": a pesquisa sobre conceitos mostrou que a sensação de acordo quase não acompanha o acordo [@marti2023, p. 87].

**5. Leve o nome para o código no mesmo dia.** Nome de classe, coluna e teste. Se o nome soar estranho em voz alta, volte ao passo 1. Evans pede que quem conhece o domínio reclame de termos desajeitados, e que quem programa vigie a ambiguidade [@evans2015, p. 3].

## Três tipos de fronteira, e só uma se resolve com dicionário
Paul Carlile propôs, em 2004, que passar conhecimento entre grupos esbarra em três fronteiras, cada uma mais exigente. Na *sintática*, transfere-se. Na *semântica*, traduz-se. Na *pragmática*, é preciso transformar o conhecimento, e aparecem desencontros práticos e políticos [@carlile2004]. A aplicação à biblioteca é desta aula:

| Fronteira | Como aparece | O que resolve |
|---|---|---|
| sintática | uma área manda a data como 03/04, a outra lê 4 de março | formato combinado |
| semântica | "disponível" é ter a obra ou ter um volume livre | duas palavras e uma tradução |
| pragmática | se "disponível" passar a excluir reservas, o indicador de uma chefia piora | conversa com quem decide, e uma troca |

Muita discussão de vocabulário é da terceira linha vestida de segunda. Se duas pessoas já entenderam os dois sentidos e a briga continua, o dicionário não ajuda. Alguém vai perder algo com a escolha, e isso precisa ser dito em voz alta.

```svg alt="Quatro volumes à esquerda e duas obras à direita. Os volumes 101, 102 e 103 apontam para Dom Casmurro, e o 104 aponta para Quarto de Despejo" legenda="Da esquerda para a direita, cada volume chega a uma obra só. No caminho de volta, Dom Casmurro teria três destinos, e a tradução não existe."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="78" y="26" font-size="16" fill="#6aaeff" text-anchor="middle">volume</text><text x="318" y="26" font-size="16" fill="#facc15" text-anchor="middle">obra</text><rect x="36" y="42" width="84" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="78" y="66" font-size="16" fill="#e6edf3" text-anchor="middle">101</text><path d="M122 60L236 104" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.6s" repeatCount="indefinite" path="M122 60L236 104"/></circle><path d="M236 104l-11 -5v10z" fill="#a9b7c6"/><rect x="36" y="86" width="84" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="78" y="110" font-size="16" fill="#e6edf3" text-anchor="middle">102</text><path d="M122 104L236 104" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.6s" repeatCount="indefinite" path="M122 104L236 104"/></circle><path d="M236 104l-11 -5v10z" fill="#a9b7c6"/><rect x="36" y="130" width="84" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="78" y="154" font-size="16" fill="#e6edf3" text-anchor="middle">103</text><path d="M122 148L236 104" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.6s" repeatCount="indefinite" path="M122 148L236 104"/></circle><path d="M236 104l-11 -5v10z" fill="#a9b7c6"/><rect x="36" y="186" width="84" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="78" y="210" font-size="16" fill="#e6edf3" text-anchor="middle">104</text><path d="M122 204L236 204" stroke="#a9b7c6" stroke-width="2.5"/><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="2.6s" repeatCount="indefinite" path="M122 204L236 204"/></circle><path d="M236 204l-11 -5v10z" fill="#a9b7c6"/><rect x="240" y="80" width="152" height="48" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="316" y="110" font-size="16" fill="#e6edf3" text-anchor="middle">Dom Casmurro</text><rect x="240" y="180" width="152" height="48" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="316" y="200" font-size="16" fill="#e6edf3" text-anchor="middle">Quarto de</text><text x="316" y="219" font-size="16" fill="#e6edf3" text-anchor="middle">Despejo</text><text x="316" y="152" font-size="15" fill="#fb8b8b" text-anchor="middle">qual volume?</text></svg>
```

## "Chegou" quando? Um atendimento, dois relógios
A terceira linha da tabela merece uma cena inteira, porque é ela que decide se a separação dos sentidos sai do papel. A cena é composta e fictícia, com números inventados.

Quatro municípios dividem um serviço de ambulâncias. O contrato diz: "em 75% dos chamados graves, a ambulância chega em até 12 minutos". Este é um chamado de uma terça-feira:

| Hora | O que aconteceu |
|---|---|
| 14:02:10 | o telefone toca |
| 14:03:25 | a central confirma o endereço |
| 14:04:40 | a ambulância sai |
| 14:13:50 | ela para no portão do prédio |
| 14:17:05 | a equipe está ao lado da paciente |

Pela regra da central, que conta do endereço confirmado ao portão, foram 10 min 25 s. Cumpriu. Para a filha que ligou, foram 14 min 55 s, do toque até alguém se ajoelhar ao lado da mãe. Não cumpriu.

Thaís recebeu a tarefa de criar o campo `chegada` em um sistema novo. Ela refaz a conta do mês com os dois relógios, usando as fichas de papel das equipes. São 410 chamados graves. Pelo primeiro, 338 ficam em até 12 minutos: 82%. Pelo segundo, 213: 52%. O contrato pede 75%.

### Ninguém está mentindo
**Nilton** coordena as equipes de rua. O relógio do portão mede o que ele controla. Elevador quebrado, porteiro que não abre e escada estreita não são dele, e a multa prevista no contrato pagaria uma ambulância a menos.

**Zoraide** dirige a central. Ela sabe que há um intervalo depois do portão, e já quis medi-lo. Para isso, alguém da equipe teria de tocar em uma tela no pior segundo do atendimento, com luvas.

**Os municípios** assinaram "chega" e pensaram na paciente. Ninguém perguntou de que porta se falava, e o contrato tem três anos.

Thaís percebe o tamanho da palavra quando sugere, na reunião, renomear o campo para `chegada_no_portao`. A sala esfria. Nilton pergunta: "quem pediu isso?". O nome atual não é descuido. É o lugar onde um desacordo foi guardado para que todos pudessem continuar trabalhando.

### O que houve em um lugar que contou assim
Gwyn Bevan e Richard Hamblin estudaram a meta britânica de atender 75% dos chamados com risco de vida em 8 minutos. A definição oficial parava o relógio quando o veículo chegava ao local. Na prática, serviços diferentes davam partida no relógio em momentos diferentes, e a parcela de chamados classificados como graves variava cinco vezes de um para outro [@bevan2008, seções 3.4 e 4.1]. Onde o mau resultado virava nota pública, uma nova análise dos dados encontrou tempos "corrigidos" à mão em cerca de um terço dos serviços [@bevan2008, seção 3.5].

O mesmo artigo impede a conclusão apressada de que a meta não prestava. As correções mais gritantes explicariam no máximo 6 pontos do resultado, e a melhora chegou a 20 [@bevan2008, seção 3.5]. A meta apressou ambulâncias **e** pressionou relógios. O caso britânico é público e grande, e a leitura para o consórcio de Thaís é nossa.

### Dois nomes, e a ordem em que se conta
Trocar o sentido da palavra de um dia para o outro transformaria 82% em 52% no meio de um contrato. Manter a palavra curta deixa o sistema novo afirmar algo que a filha da paciente sabe que é falso. Thaís propõe três passos.

1. Dois campos, `parada_no_local` e `contato_com_paciente`. Não existe `chegada` no sistema.
2. O contrato em vigor continua medido pelo primeiro, com o nome inteiro no relatório: "do endereço confirmado à parada no local".
3. O segundo é medido por três meses, sem meta e sem multa, em um botão único. A equipe aperta quando puder, e o atraso do aperto também é anotado.

Falta o mais difícil: quem conta aos municípios, e quando. Nilton quer esperar os três meses. Zoraide acha que, se um jornal descobrir antes, ninguém acreditará que a intenção era boa. Ela escreve no mesmo dia. Custa caro: uma prefeita chama aquilo de confissão, e a renovação do contrato atrasa. Nilton passa semanas sem falar com Thaís além do necessário.

No terceiro mês aparece o que nenhum dos dois relógios mostrava sozinho. Entre o portão e a paciente, a mediana é de 2 min 40 s, e em um conjunto de prédios passa de 6. A equipe combina a entrada com a portaria. Foi a primeira vez que aqueles minutos pertenceram a alguém.

::: exercicio A nota que vai junto
Escreva a nota, de até seis frases, que acompanha o primeiro relatório com os dois campos. Quem lê é a prefeitura, que nunca viu o segundo número.
:::
::: solucao
Uma versão: "Até hoje, 'chegada' neste relatório queria dizer a parada da ambulância no endereço. Por essa medida, a do contrato, 82% dos chamados graves ficaram em até 12 minutos em março. Passamos a medir também o contato com a paciente, contado desde o toque do telefone: 52%, em uma estimativa feita com as fichas das equipes. O serviço não piorou; o que mudou foi o que se vê. O segundo número ainda não tem meta, e vamos propor uma em julho, com três meses de dados. Se alguém divulgar um dos dois, peço que leve o nome completo."

**Correção, de 0 a 5.** Diz o que a palavra queria dizer (1). Dá os dois números, cada um com o seu começo e o seu fim (1). Não esconde o 52% no fim nem culpa quem contava do outro jeito (1). Distingue piora de mudança de medida (1). Diz o que acontece agora e quando (1).
:::

**Um degrau acima.** Uma principal, diante de uma palavra que esfria a sala, para de propor nomes e pergunta o que está assinado com ela. Quem dirige um dos municípios reconhece a própria assinatura: a meta de 12 minutos foi anunciada sem dizer de que instante a que instante. Cada lado escolheu, de boa-fé, o relógio em que ficava em pé, e a escolha só pareceu um truque três anos depois.

# quebre
## O defeito cresce em silêncio: um caso contado por quem o viveu
A classe `Livro` com tudo dentro nasce de uma vontade boa. Deissenboeck e Pizka contam como o mesmo defeito se instala aos poucos, em um projeto deles de 13 mil linhas. O programa comparava *linhas* de código. Depois passou a comparar *unidades*, e muitos nomes continuaram dizendo `line`. Por meses foi só um sinônimo, sem grande dano. Então a comparação por linhas voltou, como opção. Agora `line` queria dizer linha em um lugar e unidade em outro. Quem trabalhava ali já não entendia o sentido original em muitos trechos e começou a inventar nomes para os dois conceitos. A limpeza foi grande e, quando o artigo saiu, não tinha terminado [@deissenboeck2006, p. 274].

Repare na sequência. Ninguém *criou* um homônimo. Alguém deixou um sinônimo para depois, e o conceito antigo voltou. É um relato de um projeto só, contado pelos autores, e vale como mecanismo, e não como estatística. A regra que sai dele é concreta: renomeie quando o conceito muda, mesmo que hoje não faça falta.

## Quanto vale um nome claro: o que foi medido
Johannes Hofmeister, Janet Siegmund e Daniel Holt pediram a 72 profissionais de C# que achassem defeitos em trechos com três estilos de nome: palavras, abreviações e letras. Com palavras, acharam em média 19% mais defeitos por minuto. Entre abreviações e letras não houve diferença significativa [@hofmeister2017, p. 7-8].

Leia o experimento de perto antes de usá-lo em uma discussão:

- o efeito é de pequeno a médio ($d_z = 0{,}32$), em funções de 15 linhas [@hofmeister2017, p. 8-9];
- 135 pessoas terminaram, e 63 registros foram excluídos por critérios de qualidade [@hofmeister2017, p. 3];
- a amostra é de profissionais da Alemanha, e nenhuma participante que se declarou mulher ficou no conjunto final [@hofmeister2017, p. 9];
- os próprios autores apontam um resultado anterior, de Dawn Lawrie e colegas, em que abreviações ficaram perto das palavras, e explicam a diferença pelo modo de abreviar: `isPriNum` guarda mais da palavra do que `rqs` [@hofmeister2017, p. 9].

O resultado sustenta "use palavras". Ele **não** sustenta "use as palavras do negócio", nem "separe os sentidos", porque o experimento não comparou isso. A distinção importa: a linguagem ubíqua costuma ser defendida com estudos de legibilidade, que medem outra coisa.

E a linguagem ubíqua em si? A revisão de Ozan Özkan e colegas a encontrou entre os padrões mais usados nos 36 estudos analisados [@ozkan2025, p. 29]. A mesma revisão registra que 17 desses estudos não relatam nenhuma métrica concreta de avaliação [@ozkan2025, p. 20]. O que se tem é uma prática muito adotada, com relatos favoráveis e pouca medição do efeito isolado.

## Uma máquina consegue achar os homônimos?
Alessio Ferrari e Andrea Esuli treinaram um modelo de palavras para cada área, com textos da Wikipédia, e compararam os vizinhos de cada termo. Em inglês, *argument* apareceu junto de *proposição* e *verdade* em computação, e junto de *opinião* e *crítica* em medicina [@ferrari2019, p. 21]. *Formula* apareceu junto de lógica em computação e junto de equipes de corrida em esportes [@ferrari2019, p. 23].

A avaliação comparou a ordem da máquina com a ordem feita por pessoas, em uma escala em que 0,5 equivale ao acaso. O melhor cenário deu 0,88. A média foi 0,63 com as notas dos autores e 0,49 com as de pessoas contratadas pela internet, ou seja, igual ao acaso [@ferrari2019, p. 24].

O detalhe mais instrutivo está na concordância entre as próprias pessoas. No segundo grupo, o índice kappa de Cohen, que desconta o acaso, foi 0,09 [@ferrari2019, p. 25]. Quase nenhuma. Os autores contam que *ion* foi marcado como igual em eletrônica e em medicina por gente que não conhecia nenhuma das duas áreas, e concluem que a avaliação deveria ter envolvido especialistas [@ferrari2019, p. 26]. Vale para a sua empresa: quem está fora das duas áreas **não vê** a diferença. Pedir a uma pessoa neutra que faça o glossário sozinha é pedir que ela não ache os homônimos.

Vaibhav Jain e colegas, da Universidade Tecnológica de Délhi, criticaram o método por olhar só para a vizinhança: nomes próprios como *Michael* saíam como muito ambíguos, porque os vizinhos mudam e o sentido não. Eles alinham os modelos das áreas em um espaço comum, e os nomes próprios caem na lista. A comparação que publicaram é qualitativa, e a avaliação com números ficou para depois [@jain2019, p. 3-6].

Há um limite que não depende do algoritmo. Os textos de treino são públicos e gerais. A diferença entre o "disponível" do catálogo e o da estante da *sua* biblioteca não está na Wikipédia.

## E com modelos de linguagem grandes?
Tobias Eisenreich, Husein Jusic e Stefan Wagner testaram, em uma empresa alemã de transferência de arquivos, um roteiro de cinco passos que começa pela linguagem ubíqua, com três modelos comerciais. O glossário foi uma das partes que funcionaram bem, e as *perguntas* que o modelo fazia sobre os termos foram elogiadas. As ressalvas também são úteis: alguns termos saíram genéricos demais, e outros soaram artificiais perto de como o time fala [@eisenreich2026, p. 4].

A avaliação ouviu três especialistas da mesma empresa [@eisenreich2026, p. 4]. É um indício, e não uma prova. Os autores alertam que erros pequenos do primeiro passo se acumulam nos seguintes [@eisenreich2026, p. 7]. A aula acrescenta um risco: um glossário fluente, escrito sem ninguém discutir, produz exatamente a ilusão de acordo da parte da previsão.

## Quando separar foi o erro
::: limite Nem todo sotaque é fronteira
Separar tem preço: uma tradução para escrever, testar e manter, e uma chance nova de os dois lados divergirem. O sinal de que você separou demais é uma tradução que copia campo por campo, com os mesmos nomes. Antes de dividir, exija que a diferença apareça em uma **regra** ou em um **ciclo de vida**, e não só no vocabulário. Obra e volume passam no teste: a obra nunca é emprestada, e o volume é.
:::

O erro oposto tem defesa razoável. Stefan Tilkov, que recomenda não adotar um modelo de dados único para a empresa inteira, reconhece por que ele atrai: converter entre modelos parece desperdício, e padronizar parece óbvio. A objeção dele é sobre o processo. Todo mundo insiste no seu atributo, e o resultado é um modelo cheio de campos opcionais, de que ninguém gosta [@tilkov2015]. É a opinião de um consultor experiente, sem medição. Não encontramos nesta busca um estudo que compare as duas escolhas com dados.

# agora
::: exercicio Sinônimo, homônimo, forma ou vigência
Classifique cada par e diga o que fazer. (a) Vendas diz "pedido", e logística diz "ordem", com os mesmos dados e regras. (b) "Peso" em gramas em um sistema e em quilos em outro. (c) "Aluna ativa" é quem pagou, para o financeiro, e quem frequentou nos últimos 30 dias, para a coordenação. (d) Até março, "atraso" contava dias corridos; desde abril, conta dias úteis.
:::
::: solucao
(a) Sinônimo. Escolha uma palavra e renomeie.

(b) Mesma definição em forma diferente, a heterogeneidade contextual de Firat. Converta na entrada e ponha a unidade no nome ou no tipo.

(c) Homônimo, com definições diferentes. Uma aluna pode ser ativa em um sentido e não no outro, e nenhuma conta liga os dois. Dê dois nomes, "em dia" e "frequente", e mostre os dois números com rótulo.

(d) Mudança no tempo. A palavra continua uma só, com duas vigências. Guarde a data de início da regra e calcule cada atraso com a regra que valia no dia. Um gráfico que atravessa abril precisa dizer isso.
:::

::: exercicio Quantos contextos
Quatro áreas, A, B, C e D. Os conflitos são A com B, B com C, C com D e D com A. Quantos contextos são precisos? Quantas divisões mínimas existem? E se A e C também entrarem em conflito?
:::
::: solucao
O grafo é um quadrado. Duas cores resolvem, alternando: {A, C} e {B, D}. É a única divisão mínima, porque a cor de A obriga a de B e a de D, que obrigam a de C.

Com A e C em conflito, A, B e C ficam ligadas duas a duas e pedem três contextos. D conflita com A e com C, mas não com B. Então D fica com B: {A}, {C}, {B, D}. De novo há uma só divisão mínima.
:::

::: exercicio Onde mora cada campo
Um posto de saúde tem as palavras "vacina" (a do calendário) e "dose" (a que foi aplicada em alguém). Diga onde moram: fabricante, idade recomendada, data de aplicação, lote, intervalo mínimo entre aplicações. Qual tradução entre os dois contextos existe, e em que direção?
:::
::: solucao
Pergunte em que lado cada campo tem um só valor. Idade recomendada e intervalo mínimo têm um só valor por vacina do calendário. Data de aplicação e lote, por dose. Fabricante engana: se o calendário aceita mais de um, ele varia entre doses da mesma vacina e mora na dose, ou no lote, que talvez mereça ser um conceito próprio.

A tradução vai da dose para a vacina, porque cada dose é de uma vacina. O caminho inverso não é função: "a vacina tal" não aponta uma dose. Uma pergunta do calendário, como "esta criança está em dia?", precisa olhar as doses *através* da tradução.
:::

::: exercicio O limite é atingido?
O teorema da sala diz que $A^{n-1} \le \sum p_i^n \le A^{n/2}$. Encontre frações em que o lado esquerdo vira igualdade. O lado direito pode virar igualdade com $A < 1$ e $n > 2$?
:::
::: solucao
**Esquerdo.** Com $m$ sentidos iguais, $p_i = 1/m$. Então $A = 1/m$ e $\sum p_i^n = m \cdot m^{-n} = m^{-(n-1)} = A^{n-1}$. Para um dado $A$, o pior caso é não haver sentido dominante.

**Direito.** Não. A igualdade pede $q_i^n = q_i^2$ para todo $i$, ou seja, cada $q_i$ igual a 0 ou 1. Como $\sum q_i^2 = 1$, só um deles vale 1, e uma única fração é diferente de zero. As frações somam 1, logo ela vale 1 e $A = 1$. Para $A < 1$ o limite é só aproximado: com $p_1$ perto de $\sqrt{A}$ e o resto dividido em muitas partes pequenas, a contribuição do resto some quando o número de partes cresce.
:::

::: exercicio Nível de qualificação
Uma colega propõe: "Contexto é um grupo de áreas em que *toda* palavra comum tem o mesmo sentido. Vou juntar grupos dois a dois, sempre que não houver conflito entre eles, até não dar mais. Isso acha o número mínimo de contextos." Mostre que a definição está certa e que o procedimento pode errar por quanto você quiser.
:::
::: solucao
A definição coincide com "livre de homônimos", pelo teorema: um conflito em um grupo sempre aparece em um par.

O procedimento pode parar cedo. Tome $m$ áreas $a_1, \ldots, a_m$ e $m$ áreas $b_1, \ldots, b_m$, com conflito entre $a_i$ e $b_j$ sempre que $i \ne j$. Dois contextos resolvem: todas as $a$ e todas as $b$. Mas $a_1$ e $b_1$ não têm conflito, e o procedimento pode começar juntando as duas, depois $a_2$ com $b_2$, e assim até $a_m$ com $b_m$. Agora $\{a_1, b_1\}$ e $\{a_2, b_2\}$ não podem se juntar, porque $a_1$ conflita com $b_2$. O mesmo vale para quaisquer dois grupos. Ele para em $m$, e o ótimo é 2.

Lição para o método: a ordem em que você visita as áreas muda as fronteiras que você encontra. Comece por mais de um lugar.
:::

## Um roteiro de pesquisa que cabe em um mês
**Pergunta.** Em uma organização, as palavras que pessoas de áreas diferentes definem de modo diferente aparecem em mais defeitos do que as outras?

**Método.** Escolha dez substantivos frequentes no código. Peça a duas pessoas de cada área, separadas, uma frase de noção e uma de impacto, e uma previsão de quantas colegas responderiam igual. Duas avaliadoras *que conheçam as áreas* marcam "mesmo sentido" ou "sentidos diferentes" sem saber de quem é a frase, e você calcula o kappa entre elas. Depois conte, nos registros de defeitos de um ano, quantos citam cada palavra, dividindo pelo número de arquivos em que ela aparece.

**Ameaças à validade.** Palavras frequentes têm mais sentidos e mais defeitos, e a divisão por arquivos corrige só em parte. Dez palavras são poucas: trate o resultado como estudo de caso. E perguntar já muda a linguagem, então colha as definições antes de falar do objetivo.

# lembrar
::: debate Uma linguagem ou várias?
**Uma por conceito.** Deissenboeck e Pizka mostram que a mistura de homônimos e sinônimos obriga quem lê a considerar todos os conceitos possíveis de todos os sinônimos do nome [@deissenboeck2006, p. 267-268].

**Uma por contexto.** Evans argumenta que vários modelos são inevitáveis em projetos grandes, e que o dano vem de juntar código feito sobre modelos diferentes [@evans2015, p. 2].

**Uma parte firme, o resto livre.** Rashidah Kasauli e colegas usam a noção de *objeto de fronteira*, criada por Susan Leigh Star e James Griesemer: algo maleável o bastante para cada grupo usar do seu jeito e robusto o bastante para manter a identidade entre os grupos [@kasauli2020, p. 2]. Com profissionais de quatro empresas grandes de engenharia, montaram um catálogo desses objetos, de histórias de usuário a normas [@kasauli2020, p. 3-8].

As três posições respondem a escalas diferentes. Dentro do código de um time, a primeira tem razão. Entre times, a segunda. E o que atravessa a fronteira, como o código da obra, a etiqueta e o contrato de dados, funciona como objeto de fronteira: poucos campos firmes, muita liberdade em volta. Firat dá a versão técnica dessa escolha: dá para pôr tudo na definição comum ou deixar tudo no contexto de cada fonte, e os dois extremos são ruins. Ele prefere uma definição comum genérica e o detalhe no contexto [@firat2003, p. 42].
:::

::: aberto Dá para medir uma linguagem ubíqua?
Um estudo de 2026 classificou 2.502 repositórios públicos que usam domain-driven design. Os autores avisam que a mineração de código acha os *artefatos*, mas não o processo de combinar a linguagem, que acontece em conversas fora do repositório [@ozkan2026, p. 39]. Um quarto dos projetos (25,3%) nem deixa claro, na descrição, a que negócio serve [@ozkan2026, p. 31].

**Como investigar.** Pergunta: a distância entre as palavras das conversas e as do código prevê retrabalho? Dado: transcrições autorizadas de reuniões e o código do mesmo período. Método: comparar os dois vocabulários, mês a mês, e ver se a distância de um mês antecede as correções do seguinte. Ameaça: transcrever muda o que se fala, e times mais maduros têm as duas coisas melhores por outros motivos.

**O que mudaria a conclusão desta aula.** Um experimento em que times com modelo único e com modelos separados fizessem a mesma sequência de mudanças, com resultado igual, mostraria que o custo da tradução anula o ganho.
:::

::: aberto Os significados mudam com o tempo
Firat deixou a heterogeneidade no tempo como trabalho futuro em 2003 [@firat2003, p. 43]. Mais de vinte anos depois, a revisão de Chenxing Zhong e colegas, com 34 estudos e 63 profissionais consultados, ainda encontra grande variação no modo de entender os artefatos de modelagem do domínio e pede mais apoio para adquirir e *gerir* esse conhecimento [@zhong2024].

Falta um jeito barato de perceber que uma palavra começou a se dividir **antes** de o defeito aparecer. Um candidato, sugestão desta aula, é vigiar colunas opcionais: quando metade das linhas deixa um campo vazio, talvez já existam dois conceitos na mesma tabela. **Como testar:** tomar repositórios que dividiram uma classe em duas e olhar se a proporção de vazios subiu nos meses anteriores, contra classes parecidas que não se dividiram. **Ameaça:** campos também ficam vazios por preguiça de formulário.
:::
