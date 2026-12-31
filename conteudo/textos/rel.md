# ideia
## Uma relação é um conjunto de fatos do mesmo tipo
A tabela da aula tem linhas e colunas, como uma planilha. O nome *modelo relacional* não vem de as tabelas se relacionarem. Vem de **relação**, uma palavra da matemática.

::: definicao Relação, esquema e instância
Um **atributo** é um nome de coluna, e o **domínio** dele é o conjunto de valores que ele pode ter. Um **esquema** $R(A_1, \dots, A_n)$ é um nome com uma lista de atributos. Uma **instância** de $R$ é um conjunto finito de linhas, em que cada linha dá um valor do domínio a cada atributo.
:::

Três consequências saem da palavra *conjunto*. Não há linha repetida. Não há primeira nem última linha. E cada linha é uma afirmação completa: `(1, 20)` em `matriculas` quer dizer "a pessoa 1 está matriculada no curso 20". Uma linha que não está lá também informa, desde que a tabela pretenda ser completa. O SQL afrouxa as duas primeiras, como mostra [aula:select].

Codd propôs o modelo em 1970 para separar o que os dados dizem de como a máquina os guarda. Ele mesmo separou duas palavras que o uso juntou. *Relação* tinha as colunas em ordem fixa. *Relacionamento* tinha as colunas identificadas pelo nome, e era com este que a pessoa devia trabalhar [@codd1970, p. 380]. O que hoje chamamos de tabela é, no vocabulário dele, um relacionamento.

## A chave é uma promessa sobre linhas que ainda não existem
::: definicao Superchave, chave candidata e chave primária
Um conjunto $X$ de atributos é **superchave** de $R$ se, em toda instância permitida, duas linhas diferentes nunca têm os mesmos valores em $X$. É **chave candidata** se nenhum atributo pode sair de $X$ sem perder essa propriedade. A **chave primária** é a candidata que se escolheu para identificar a linha.
:::

O trecho que decide é *em toda instância permitida*. Olhar os dados de hoje prova que uma coluna **não** é chave: duas linhas iguais resolvem a questão. Nenhuma quantidade de dados prova que ela **é**. Chave é uma regra sobre o mundo, dita por quem o conhece, que o banco passa a cobrar.

O artigo de 1970 já traz as peças. Uma relação pode ter mais de uma chave sem sobra, e uma delas é escolhida de forma arbitrária para ser a primária. E o conjunto de colunas cujos valores são chaves primárias de alguma relação, talvez a mesma, chama-se **chave estrangeira** [@codd1970, p. 380].

"Arbitrária" quer dizer que a teoria não prefere nenhuma. A prática prefere, e a parte linha a linha discute por quê.

## Quem decide o que é uma entidade
Em 1976, Chen propôs um passo antes das tabelas. O mundo teria **entidades**, coisas que se distinguem umas das outras, e **relacionamentos**, associações entre elas. Os dois podem ter atributos: a porcentagem do tempo que alguém dedica a um projeto não é da pessoa nem do projeto, é da ligação entre os dois [@chen1976, p. 10-12]. A tabela `matriculas` da aula é um relacionamento, e a data da matrícula moraria nela.

Uma nota de rodapé desse artigo merece mais atenção do que recebe. Chen reconhece que um casamento pode ser visto como entidade por umas pessoas e como relacionamento por outras. A resposta dele é que a decisão cabe a quem administra a organização, que deve definir o que convém ao seu ambiente [@chen1976, p. 10]. O fundador do método diz, no começo, que o desenho não está escrito na realidade.

::: debate Entidade e relacionamento são coisas diferentes?
**Não vale a pena separar**, para Codd. Ele nota que os bancos anteriores dividiam os dados em descrições de entidades e relações entre elas. Quando qualquer relação pode ter chaves estrangeiras, a divisão fica difícil de sustentar, e para quem usa o modelo não parece trazer vantagem [@codd1970, p. 380].

**Vale**, para Chen. O modelo relacional ganha independência dos dados, mas pode perder parte do significado do mundo real [@chen1976, p. 9].

**Os dois ficaram presos à ficha**, para Kent. Ele inclui o modelo de Chen entre os que partem de registros, e lista o que não cabe neles: coisas do mesmo tipo com campos diferentes, uma coisa com vários tipos, uma coisa com vários nomes [@kent1979, seções 2, 6 e 8].

**O problema é classificar cedo demais**, para Parsons e Wand. Supor que cada coisa pertence a uma classe seria a origem de boa parte da dificuldade de juntar e de mudar esquemas. Eles propõem guardar as coisas e suas propriedades em uma camada, e as classes em outra [@parsons2000].

Esta aula usa o desenho de Chen para conversar e as tabelas de Codd para guardar. A crítica de Kent fica como lista de sinais de que a tabela está forçada.
:::

## Descrever ou projetar?
Se o modelo descrevesse o mundo, duas pessoas competentes chegariam ao mesmo desenho. Simsion, Milton e Shanks compararam as duas visões com dados de quase 500 profissionais de três continentes. Concluíram que a modelagem, como é praticada, se parece mais com projeto: requisitos que se negociam, processo criativo, várias soluções que funcionam [@simsion2012]. Só vimos trechos do resumo, por isso não sabemos dizer como mediram.

A consequência prática é grande. Se é projeto, a frase "o modelo está errado" precisa vir com "para responder a qual pergunta". Guarde essa ideia: a parte sobre a escola com dois números depende dela.

## Vizinhos com que as palavras se confundem
- **Relação e junção.** A relação é a tabela. A junção é uma operação que usa as chaves para remontar a informação, tratada em [aula:join].
- **Chave e índice.** A chave é a regra. O índice é a estrutura que torna barato conferi-la. Veja [aula:indice].
- **Chave estrangeira e endereço.** A referência guarda um *valor* que aparece na outra tabela, e não a posição da linha no disco. Por isso a linha pode mudar de lugar.
- **Chave repetida e fato repetido.** O número 1 aparece duas vezes em `matriculas`, e isso não é a repetição que [aula:normal] combate. São dois fatos sobre a mesma pessoa.

# imagine
## A ficha da chapelaria acerta a identidade e esconde quem a dá
A chapelaria mostra duas coisas com precisão. O número não descreve o casaco, então nada no casaco obriga a trocar o número. E o caderno pode ser conferido: uma ficha escrita nele existe no cabide ou não existe.

Ela engana em três pontos.

**A ficha é devolvida e usada de novo.** Na noite seguinte, o 27 é o casaco de outra pessoa. Em um banco, reaproveitar número de quem saiu faz o histórico antigo apontar para quem chegou. Um guia de identificadores para dados de pesquisa em biologia, escrito a partir da experiência de quem os mantém, é direto: um identificador que já foi publicado pode ser aposentado, mas nunca apagado nem dado a outro registro [@mcmurry2017, lição 7].

**Na chapelaria, ninguém entrega dois números para o mesmo casaco.** Quem atende está vendo o casaco. No cadastro, quem atende vê um nome em uma tela, não acha, e cria outro. A ficha garante que o 27 é um só casaco. Ela não garante que o casaco tenha uma só ficha.

**O casaco está ali para tirar a dúvida.** No banco, só há fichas. Quando duas dizem coisas diferentes, alguém precisa sair da sala e perguntar.

# preveja
## "Mesmo nome e mesma data de nascimento, só pode ser a mesma pessoa"
Essa é a intuição que mais produz chaves ruins. Ela parece segura porque quase ninguém conhece duas pessoas assim. Mas um banco não compara você com seus conhecidos. Ele compara todo mundo com todo mundo.

Suponha $n$ pessoas com o mesmo nome completo e nascimentos espalhados por igual ao longo de $d$ dias. Há $n(n-1)/2$ pares, e cada par coincide com chance $1/d$. O número esperado de pares iguais é
$$ E = \frac{n(n-1)}{2d} $$

::: experimento Quantos pares de xarás nascem no mesmo dia
Antes de rodar: em um cadastro com 200 pessoas de mesmo nome e idades espalhadas por 40 anos, quantos pares você espera?
```python rodar
def pares_esperados(xaras, anos):
    pares = xaras * (xaras - 1) / 2
    return pares / (365 * anos)


print("xarás   nascidos em 1 ano   em 40 anos")
for xaras in (23, 50, 200, 1000):
    um = pares_esperados(xaras, 1)
    quarenta = pares_esperados(xaras, 40)
    print(f"{xaras:>5}{um:>17.2f}{quarenta:>15.2f}")
```
:::

O crescimento é com o quadrado: cinco vezes mais xarás, vinte e cinco vezes mais coincidências. A conta supõe datas espalhadas por igual, e nomes entram e saem de moda. Com nascimentos concentrados, há mais pares ainda.

Isso já custou caro fora do computador. Goel e colegas estudaram o cadastro nacional de eleitores dos Estados Unidos na eleição de 2012. Cerca de três milhões de pares de votos tinham o mesmo primeiro nome, o mesmo sobrenome e a mesma data de nascimento. Eles estimam que, entre os votos com essa coincidência, **97% eram de duas pessoas diferentes** [@goel2020, p. 456-457].

O detalhe que transforma estatística em política é este. Um estado mandou cancelar o registro mais antigo sempre que os três campos coincidissem com os de outro estado. Pelos dados dos estados que partilhavam também o final do número de seguro social, a regra eliminaria mais de 300 registros usados em votos aparentemente legítimos para cada voto duplo evitado [@goel2020, p. 457]. Uma chave mal escolhida tirou o direito de gente que não tinha feito nada.

## O que quem está aprendendo costuma errar
Abdelaziz e colegas leram 200 provas finais de um curso universitário de bancos de dados e contaram as ideias erradas [@abdelaziz2025, tabela 1]:

| ideia errada | provas em que apareceu |
|---|---|
| três relações de duas pontas equivalem a uma de três | 75% |
| errar a cardinalidade de uma relação de três pontas | 98% |
| confundir entidade fraca com participação obrigatória | 55% |
| onde escrever cardinalidade e participação no desenho | 30% |
| passar do desenho para as tabelas | 20% |

São provas de um só curso, lidas pelos próprios autores da ferramenta que o artigo propõe. As proporções não se transportam. A ordem ajuda: entidade com atributo quase todos acertam, e a dificuldade está nas **relações**.

Um experimento anterior, na Espanha, dá a mesma direção por outro caminho. Com 76 estudantes de computação, mais da metade não percebeu a relação de três pontas nos textos. Entre os que a desenharam, só 2%, em média, acertaram as cardinalidades. Quando a relação estava espalhada por várias frases do enunciado, quase ninguém a viu em um assunto pouco familiar: 1% [@castro2003, p. 193-194].

Esse último número é o mais útil. No trabalho, a relação **sempre** está espalhada, porque cada área conta um pedaço. A parte linha a linha mostra o que se perde quando ela passa despercebida.

# rodar
## Procurar chaves nos dados acha coincidências
Você recebeu uma tabela sem chave declarada. Dá para descobrir quais colunas identificam a linha? Dá para testar todas as combinações, com o cuidado de guardar só as que não têm sobra.

::: experimento Uma tabela sorteada, e as chaves que ela parece ter
A coluna 0 é um número sequencial. As outras seis são sorteios sem nenhuma regra, com 3 a 12 valores possíveis. Qualquer chave que não use a coluna 0 é acaso.
```python rodar
import random
from itertools import combinations


def unica(linhas, colunas):
    vistas = {tuple(li[c] for c in colunas) for li in linhas}
    return len(vistas) == len(linhas)


def chaves_minimas(linhas, total):
    achadas = []
    for tamanho in range(1, total + 1):
        for grupo in combinations(range(total), tamanho):
            contem = any(set(k) <= set(grupo) for k in achadas)
            if not contem and unica(linhas, grupo):
                achadas.append(grupo)
    return achadas


def sorteia(quantas):
    rng = random.Random(8)
    faixas = (12, 7, 7, 5, 5, 3)
    return [(n, *(rng.randrange(f) for f in faixas)) for n in range(quantas)]


print("linhas  chaves mínimas  sem o id")
for quantas in (5, 20, 80, 320, 1280):
    chaves = chaves_minimas(sorteia(quantas), 7)
    print(f"{quantas:>6}{len(chaves):>16}{len(chaves) - 1:>10}")
```
:::

Com 20 linhas, a tabela parece ter dez chaves além da verdadeira. Com 320, todas as falsas já tinham sido desmentidas por alguma linha. **Tabela pequena não desmente nada**, e é com tabela pequena que se começa um projeto.

O efeito aparece em dados reais. Köhler, Link e Zhou procuraram chaves em 130 tabelas de bancos públicos de biologia e saúde. Tiveram de deixar duas de fora da contagem: uma tinha mais de 100 mil chaves mínimas e a outra mais de duas mil, quase todas aparentemente por acaso [@kohler2015, p. 1127].

## Quantas chaves uma tabela pode ter
Uma tabela de $n$ colunas tem $2^n - 1$ conjuntos de colunas. Quantos deles podem ser chaves candidatas ao mesmo tempo?

::: teorema O teto de chaves candidatas
Uma relação com $n$ atributos tem no máximo $\binom{n}{\lfloor n/2 \rfloor}$ chaves candidatas.
:::
::: demonstracao
Nenhuma chave candidata contém outra, porque a maior teria sobra. Um grupo de conjuntos assim é chamado de anticadeia, e o teto dele é um resultado de Sperner, com esta prova por contagem.

Escreva todas as filas possíveis dos $n$ atributos: são $n!$. Diga que uma fila *começa por* $X$ se os primeiros $|X|$ atributos dela são exatamente os de $X$. Há $|X|!\,(n-|X|)!$ filas que começam por $X$.

Uma mesma fila não pode começar por duas chaves candidatas. Se começasse por $X$ e por $Y$, com $|X| \le |Y|$, então $X$ estaria dentro de $Y$. Logo, somando sobre todas as chaves,
$$ \sum_X |X|!\,(n-|X|)! \le n! \quad\text{e portanto}\quad \sum_X \frac{1}{\binom{n}{|X|}} \le 1 $$
O maior valor de $\binom{n}{k}$ ocorre em $k = \lfloor n/2 \rfloor$. Cada parcela é pelo menos $1/\binom{n}{\lfloor n/2 \rfloor}$, e por isso o número de parcelas não passa de $\binom{n}{\lfloor n/2 \rfloor}$.
:::

Para 7 colunas o teto é 35. Para 94, que é a largura de uma tabela usada no estudo de Heise e colegas, o número de combinações a testar é $2^{94} - 1$. Achar todas é um problema NP-difícil, e o conjunto de respostas também pode ser exponencial [@heise2013, p. 301-302]. O algoritmo deles escapa disso no caso típico, podando grandes partes da busca, e não no pior caso.

A lição para quem modela não é o tamanho do número. É que a busca devolve **candidatas a pergunta**. "Percebi que `(sala, horário)` nunca se repete. É regra ou sorte?" Só uma pessoa responde.

## Do desenho às tabelas, em quatro perguntas
Para cada relação entre $A$ e $B$, faça quatro perguntas, duas de cada lado: uma linha de $A$ pode ter mais de um $B$? Pode não ter nenhum? E o contrário?

| resposta | onde a referência mora | o que o banco garante |
|---|---|---|
| muitos cursos por professora, uma professora por curso | coluna em `cursos` | no máximo uma professora por curso |
| idem, e todo curso precisa de professora | a mesma coluna com `NOT NULL` | exatamente uma |
| uma para uma | coluna com `UNIQUE` em um dos lados | no máximo uma, dos dois lados |
| muitos para muitos | tabela própria, com o par como chave | nenhum par repetido |
| toda professora dá ao menos um curso | nenhum lugar na definição usual | nada: precisa de teste |

A última linha surpreende. A chave estrangeira aponta de *muitos* para *um*. Dizer que toda professora tem curso exigiria uma referência no sentido contrário, de `professoras.id` para `cursos.professora_id`, e essa coluna se repete, então não pode ser alvo. Um banco comum não aceita. O que sobra é uma consulta que roda depois da carga e espera zero linhas:

```sql rodar
CREATE TABLE professoras (id INTEGER PRIMARY KEY, nome VARCHAR);
CREATE TABLE cursos (
    id INTEGER PRIMARY KEY,
    professora_id INTEGER NOT NULL REFERENCES professoras (id)
);
INSERT INTO professoras VALUES (1, 'Iara'), (2, 'Bento');
INSERT INTO cursos VALUES (10, 1), (20, 1);
SELECT p.nome AS sem_curso
FROM professoras AS p
WHERE NOT EXISTS (
    SELECT 1 FROM cursos AS c WHERE c.professora_id = p.id
);
```

Antes de transformar isso em alarme, volte à pergunta. Bento foi contratado ontem? Então a regra "toda professora dá curso" era uma descrição da semana passada, e não uma regra.

# linhas
## `REFERENCES` é uma frase sobre dois conjuntos
A linha `aluno_id INTEGER REFERENCES alunos (id)` afirma que todo valor não nulo de `matriculas.aluno_id` está em `alunos.id`. A teoria chama isso de **dependência de inclusão** e escreve $\text{matriculas}[\text{aluno\_id}] \subseteq \text{alunos}[\text{id}]$. A chave estrangeira é uma inclusão cujo lado direito é chave.

O fato de ser uma inclusão, e não uma "ligação", explica quando o banco precisa trabalhar. Um conjunto deixa de estar contido no outro de duas maneiras: o da esquerda ganha um valor ou o da direita perde um. Então há quatro conferências:

| comando | em `matriculas` (aponta) | em `alunos` (é apontada) |
|---|---|---|
| inserir | procurar o aluno | nada |
| apagar | nada | procurar matrículas que ainda o usem |
| mudar a chave | procurar o novo aluno | procurar quem usava o valor antigo |
| mudar outra coluna | nada | nada |

A conferência ao inserir usa o índice da chave primária, que existe sempre. A conferência ao apagar procura no sentido contrário, em `matriculas.aluno_id`. O DuckDB cria um índice para cada chave estrangeira [@duckdbrestricoes]. O PostgreSQL não cria, e a documentação avisa que costuma ser boa ideia criá-lo [@postgresrestricoes, seção 5.5.5].

A conta mostra o tamanho do aviso. Apagar 3 mil alunos antigos com 2 milhões de matrículas, sem esse índice, compara $3.000 \times 2.000.000$ linhas: 6 bilhões. Com ele, são 3 mil buscas. Quem já ouviu que "chave estrangeira deixa o banco lento" muitas vezes ouviu a história desse índice.

A referência aceita `NULL`, que quer dizer "não há ligação" ou "não sei qual". Referência com várias colunas e um nulo no meio tem uma armadilha própria, explicada em [aula:null].

## Apagar é uma pergunta sobre o significado
Um aluno saiu da escola. O que acontece com as matrículas? O SQL padrão deixa escolher na criação da tabela, e o PostgreSQL implementa as opções [@postgresrestricoes, seção 5.5.5]:

| opção | o que faz com quem aponta | quando combina |
|---|---|---|
| recusar | nada, e o apagar falha | duas coisas independentes |
| apagar junto | some também | a parte não existe sem o todo, como item de pedido |
| pôr nulo | fica sem ligação | a ligação era opcional |

Rodamos no DuckDB 2.0.1: ele aceita só a primeira. Ao pedir para apagar junto, a tabela nem é criada.

A coluna do meio é a que mais precisa de conversa. "Apagar junto" numa tabela central pode levar centenas de linhas de áreas que ninguém consultou. E o histórico de quem saiu costuma ter prazo legal para ficar ou para sumir. Muitas vezes a resposta certa não é nenhuma das três: é uma data de saída no cadastro, e nada se apaga hoje.

## Se todo mundo precisa de um, alguém está em um ciclo
Uma tabela pode apontar para ela mesma. Cada pessoa da escola tem uma madrinha, que também é uma pessoa da escola. Alguém sugere tornar isso obrigatório: `madrinha_id INTEGER NOT NULL REFERENCES pessoas (id)`.

::: teorema A referência obrigatória para si mesma força um ciclo
Se em uma tabela finita e não vazia toda linha tem uma referência não nula a uma linha da mesma tabela, então existe uma sequência de linhas $p_1 \to p_2 \to \dots \to p_k \to p_1$, com $k \ge 1$.
:::
::: demonstracao
Comece em qualquer linha e siga a referência. Como ela nunca é nula e sempre encontra uma linha, dá para seguir para sempre. A tabela tem $n$ linhas. Entre as $n+1$ primeiras visitas, alguma linha aparece duas vezes, porque há mais visitas do que linhas. O trecho entre as duas aparições é o ciclo.
:::

```svg alt="À esquerda, quatro pessoas ligadas em uma corrente que volta a uma delas; à direita, a mesma corrente termina em uma pessoa sem madrinha" legenda="Com a referência obrigatória, a corrente tem de dar a volta. Aceitar um nulo no topo permite que ela termine. O ponto amarelo segue as setas."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="100" y="24" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">madrinha obrigatória</text><text x="300" y="24" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">aceita vazio</text><rect x="62" y="44" width="76" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="100.0" y="64.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Ana</text><rect x="262" y="44" width="76" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="300.0" y="64.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Ana</text><path d="M100 74V84" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M94 81l6 11 6-11z" fill="#a9b7c6"/><path d="M300 74V84" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M294 81l6 11 6-11z" fill="#a9b7c6"/><rect x="62" y="92" width="76" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="100.0" y="112.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Lea</text><rect x="262" y="92" width="76" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="300.0" y="112.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Lea</text><path d="M100 122V132" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M94 129l6 11 6-11z" fill="#a9b7c6"/><path d="M300 122V132" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M294 129l6 11 6-11z" fill="#a9b7c6"/><rect x="62" y="140" width="76" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="100.0" y="160.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Rute</text><rect x="262" y="140" width="76" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="300.0" y="160.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Rute</text><path d="M100 170V180" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M94 177l6 11 6-11z" fill="#a9b7c6"/><path d="M300 170V180" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M294 177l6 11 6-11z" fill="#a9b7c6"/><rect x="62" y="188" width="76" height="30" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="100.0" y="208.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Mia</text><rect x="262" y="188" width="76" height="30" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="300.0" y="208.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Mia</text><path d="M138 203H168V107H146" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M149 101l-11 6 11 6z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" begin="-0s" repeatCount="indefinite" path="M100 59V203H168V107H138"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0s" repeatCount="indefinite" path="M300 59V203"/></circle><text x="100" y="242" fill="#fb8b8b" font-size="15" text-anchor="middle">tem de dar a volta</text><text x="300" y="242" fill="#34d399" font-size="15" text-anchor="middle">pode terminar</text></svg>
```

Duas consequências práticas. Uma árvore, como a de cargos ou de categorias, **precisa** de uma linha com nulo, ou de uma que aponte para si mesma. E a primeira pessoa da tabela não consegue entrar sozinha: ainda não há quem apontar. Rodamos isso no DuckDB, e ele recusa até quando as duas pessoas de um par entram no mesmo comando. O padrão permite adiar a conferência para o fim da transação, e o PostgreSQL oferece isso para chaves estrangeiras.

A finitude trabalhou na prova, e não é um capricho. Abiteboul, Hull e Vianu mostram um caso em que chaves e inclusões, juntas, obrigam uma terceira regra a valer em toda tabela finita e não a obrigam se a tabela pudesse ser infinita [@abiteboul1995, p. 197-198]. Um dos exercícios refaz esse caso.

A mistura vai mais longe. Chandra e Vardi provaram que não existe algoritmo que decida, em geral, se um conjunto de dependências funcionais e de inclusão obriga outra a valer [@chandra1985]. Uma dependência funcional é a regra "este valor determina aquele", assunto de [aula:normal]. Quando toda inclusão envolve uma coluna só, volta a existir algoritmo, com tempo cúbico no caso das tabelas finitas [@cosmadakis1990]. Referência de uma coluna não é só mais curta de escrever. Ela mantém o esquema em uma região em que uma ferramenta consegue raciocinar por você.

## Três relações de duas pontas não fazem uma de três
A escola precisa guardar quem dá qual instrumento em qual sala. Alguém propõe três tabelas de pares: quem ensina o quê, o que cabe onde, quem usa qual sala. Parece até mais organizado.

::: experimento Uma aula que nunca existiu
São três aulas de verdade. As três tabelas de pares são tiradas delas, sem nenhum erro. Olhe a coluna `existia`.
```sql rodar
CREATE TABLE aulas (
    professora VARCHAR, instrumento VARCHAR, sala VARCHAR
);
INSERT INTO aulas VALUES
  ('Iara', 'violão', 'azul'),
  ('Iara', 'canto', 'verde'),
  ('Bento', 'violão', 'verde');
CREATE TABLE ensina AS
SELECT DISTINCT professora, instrumento FROM aulas;
CREATE TABLE cabe AS
SELECT DISTINCT instrumento, sala FROM aulas;
CREATE TABLE usa AS
SELECT DISTINCT professora, sala FROM aulas;
SELECT e.professora, e.instrumento, c.sala,
       EXISTS (
           SELECT 1 FROM aulas AS a
           WHERE a.professora = e.professora
             AND a.instrumento = e.instrumento
             AND a.sala = c.sala
       ) AS existia
FROM ensina AS e
JOIN cabe AS c ON c.instrumento = e.instrumento
JOIN usa AS u ON u.professora = e.professora AND u.sala = c.sala
ORDER BY e.professora, e.instrumento, c.sala;
```
:::

Iara dá violão. Violão cabe na sala verde. Iara usa a sala verde. As três frases são verdadeiras, e mesmo assim Iara nunca deu violão na sala verde. O fato original tinha três pontas ao mesmo tempo, e nenhum par as guarda juntas.

```svg alt="Um triângulo com Iara, violão e sala verde nas pontas; cada lado é verdadeiro por causa de uma aula diferente e o centro mostra uma aula que não existiu" legenda="Cada lado do triângulo vem de uma aula real diferente. O meio, tracejado, é a aula inventada pela junção."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><path d="M200 58L70 196" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M200 58L330 196" fill="none" stroke="#34d399" stroke-width="3"/><path d="M112 212H282" fill="none" stroke="#f472b6" stroke-width="3"/><rect x="150" y="26" width="100" height="36" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200.0" y="49.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">Iara</text><rect x="14" y="194" width="98" height="36" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="63.0" y="217.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">violão</text><rect x="282" y="194" width="106" height="36" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="335.0" y="217.0" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">sala verde</text><text x="64" y="108" fill="#6aaeff" font-size="15" text-anchor="middle">ela ensina</text><text x="64" y="126" fill="#6aaeff" font-size="15" text-anchor="middle">verdade</text><text x="338" y="108" fill="#34d399" font-size="15" text-anchor="middle">ela usa</text><text x="338" y="126" fill="#34d399" font-size="15" text-anchor="middle">verdade</text><text x="197" y="250" fill="#f472b6" font-size="15" text-anchor="middle">cabe ali: verdade</text><circle cx="200" cy="150" r="49" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="146" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">esta aula</text><text x="200" y="165" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">não houve</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" begin="-0s" repeatCount="indefinite" path="M200 62L70 194L112 212H282L330 194L200 62"/></circle></svg>
```

O teste a fazer com quem entende do assunto é uma frase: "Se eu souber os três pares, eu sei o trio?" Se a resposta for "depende do dia", a tabela tem três colunas de referência. Quando os pares *são* independentes, o contrário vale, e guardar o trio é que repete. Esse outro lado está em [aula:normal].

## Quando a coisa não tem identidade própria
A sala 2 existe em três unidades. O número 2 só identifica a sala **dentro** de uma unidade. Chen já tratava esse caso, e o nome que ficou é **entidade fraca**: a chave dela inclui a chave de outra. Em tabelas, vira `PRIMARY KEY (unidade_id, numero)`, com `unidade_id` apontando para `unidades`.

Mais da metade das provas do estudo citado acima confundia isso com participação obrigatória. As duas ideias se separam com uma pergunta. Toda matrícula precisa de um aluno, e nesse sentido a participação é obrigatória. Mas uma matrícula poderia ter número próprio e continuar sendo reconhecida sem o aluno. A sala 2 sem a unidade não se reconhece. **Obrigatória** diz que falta uma ligação. **Fraca** diz que falta o nome.

Kent mostra onde isso envelhece mal. Ele usa dependentes de funcionários, identificados pelo nome mais o número do funcionário. Se pai e mãe trabalham na empresa, a criança tem dois identificadores. Se um deles sai, a chave dela muda [@kent1979, seção 8.2]. Use a chave emprestada quando a coisa de fato não sobrevive à outra, como a sala e o prédio.

## Chave que descreve ou chave que só aponta
A chave **natural** é um dado que já existe no mundo, como um e-mail. A **substituta** é um número criado pelo sistema, sem significado. Kent deixou uma lista de perguntas que serve até hoje para julgar um identificador natural: todas as coisas daquele tipo têm? É único em todo o alcance do sistema, e não só no de um departamento? A mesma coisa pode ter dois? Pode mudar? [@kent1979, seções 3.1 e 8.1].

Passe três candidatos por elas:

| candidato | todos têm? | único? | um só por pessoa? | muda? |
|---|---|---|---|---|
| nome e nascimento | sim | não | não, há grafias | sim |
| e-mail | não, crianças | nem sempre, há e-mail de família | não | sim |
| CPF | não, quem veio de fora pode não ter | sim, por lei | sim, por lei | não, por lei |

A última linha mudou nos últimos anos. A Lei 14.534, de 2023, adotou o CPF como número único e suficiente para identificar cidadãos nos bancos de **serviços públicos**, e diz que ele é único e definitivo para cada pessoa [@brasil14534, art. 1 e 3]. O argumento "CPF muda" ficou fraco. Restam três que não dependem da lei: digitação errada, quem não tem, e o fato de ser um dado pessoal que se copiaria para toda tabela que apontasse para a pessoa. Como tratar esse dado é assunto de [aula:lgpd].

Wieringa e de Jonge lembram um limite que vale para qualquer escolha: um identificador de pessoa pode conflitar com a privacidade dela, e reconhecer a pessoa certa é um problema separado do de lhe dar um número [@wieringa1995]. Para dados de pesquisa, a recomendação publicada vai no mesmo sentido: evitar significado dentro do identificador e guardar o significado ao lado [@mcmurry2017, lição 4].

A substituta tem um custo que raramente se conta. Ela **aceita a duplicata em silêncio**:

```sql rodar
CREATE TABLE pessoas (
    id INTEGER PRIMARY KEY, nome VARCHAR, email VARCHAR
);
INSERT INTO pessoas VALUES
  (1, 'Nina Prado', 'nina@exemplo.org'),
  (2, 'Nina Prado', 'nina@exemplo.org');
SELECT email, count(*) AS cadastros, list(id ORDER BY id) AS ids
FROM pessoas
GROUP BY email
HAVING count(*) > 1;
```

O `PRIMARY KEY` cumpriu a promessa dele: não há dois números iguais. A promessa de que cada pessoa aparece uma vez ninguém fez. Por isso a prática mais segura é usar as duas: a substituta para apontar, e um `UNIQUE` sobre a melhor chave natural, quando houver uma em que se confie.

# quebre
## A restrição que foi embora em três etapas
Vassiliadis e colegas reuniram a história dos esquemas de vinte bancos de programas de código aberto. Quando foram olhar as chaves estrangeiras, tiveram uma surpresa: entre 13 sistemas de publicação de conteúdo, só dois as usavam. Os dois terminaram sem nenhuma [@vassiliadis2019, p. 6 e 15].

Um deles deixou o motivo nos comentários do código. Primeiro, 22 referências saíram porque os tipos das colunas não combinavam. Depois, mais 10, porque as tabelas usavam mecanismos de armazenamento diferentes. As últimas saíram porque algo falhava e não havia tempo de investigar. Uma delas falhava porque o instalador preenchia as tabelas em ordem alfabética, e a que apontava vinha antes da apontada. Outra, porque o programa gravava zero para dizer "nenhuma discussão" [@vassiliadis2019, p. 14-15].

Leia os dois últimos motivos de novo. A restrição estava **certa** nos dois. Ela tinha achado uma ordem de carga errada e um zero que fingia ser referência. O conserto era trocar a ordem e trocar o zero por nulo. Saiu o alarme, e o defeito ficou.

Os autores oferecem duas explicações: quem escreve a tela com uma lista de opções acredita que ela já garante os dados, e a conferência tem um custo que se prefere não pagar. São seis esquemas estudados a fundo, todos abertos, e o próprio artigo pede confirmação por outros grupos [@vassiliadis2019, p. 6 e 15]. Bancos internos de empresas podem ser diferentes, para melhor ou para pior.

Quanto custa confiar só no programa, quando duas pessoas gravam ao mesmo tempo, é medido em [aula:agregado].

## Quando não há restrição, reste o teste
Bancos analíticos e arquivos costumam não conferir referências. Se for o seu caso, escreva a conferência como consulta. Ela procura **órfãos**, linhas que apontam para o que não existe:

```sql rodar
CREATE TABLE alunos (id INTEGER, nome VARCHAR);
CREATE TABLE matriculas (aluno_id INTEGER, curso VARCHAR);
INSERT INTO alunos VALUES (1, 'Nina'), (2, 'Omar');
INSERT INTO matriculas VALUES
  (1, 'violão'), (9, 'canto'), (NULL, 'flauta'), (0, 'canto');
SELECT m.aluno_id, count(*) AS linhas
FROM matriculas AS m
WHERE m.aluno_id IS NOT NULL
  AND NOT EXISTS (SELECT 1 FROM alunos AS a WHERE a.id = m.aluno_id)
GROUP BY m.aluno_id
ORDER BY m.aluno_id;
```

O zero apareceu. Ele é o mesmo zero do caso acima. O nulo não apareceu, e está certo: ele não afirma ligação nenhuma. O que fazer com as linhas achadas, se bloquear ou separar, é decisão de [aula:gate].

## Achar as referências perdidas ajuda, e não decide
Um banco antigo chega sem nenhuma referência declarada. Rostin e colegas propõem começar por todas as inclusões que os dados mostram e depois classificar quais são referências de verdade. Em um banco de proteínas com 2.713 colunas, a primeira etapa achou 40.415 inclusões, quase todas sem significado [@rostin2009, p. 2]. Uma coluna com os números de 1 a 5 está contida em qualquer outra que vá de 1 a 1.000.

O classificador deles usa pistas como nome parecido, proporção de valores cobertos e tamanho das tabelas. Chegou a uma medida combinada de acerto acima de 80% em seis bancos, com frequência perto de 100% [@rostin2009, resumo]. Os autores são claros quanto ao limite: a inclusão se calcula com exatidão, e só uma pessoa que conhece o assunto pode promovê-la a referência [@rostin2009, p. 2]. Dá para economizar a leitura de quarenta mil pares. Não dá para economizar a conversa.

## Quantos alunos tem a escola?
A escola de música da aula cresceu. A Escola Ventania tem três unidades, e tudo nesta cena é fictício. Na terça, a diretora, Noêmia, perguntou por mensagem: "quantos alunos temos?". Era para um edital da prefeitura, que paga R\$ 40 por aluno para comprar instrumentos. O prazo era sexta.

Dalva, da recepção, respondeu 412. Ubirajara, do financeiro, respondeu 287. Os dois responderam em cinco minutos, com segurança, e os dois tiraram o número da mesma tabela de fichas.

```sql rodar
CREATE TABLE fichas (
    id INTEGER PRIMARY KEY, quem_toca VARCHAR, quem_paga VARCHAR
);
INSERT INTO fichas VALUES
  (1, 'Tom', 'Selma'), (2, 'Lia', 'Selma'), (3, 'Davi', 'Selma'),
  (4, 'Rosa', 'Rosa'), (5, 'Caio', 'Jurema');
SELECT count(*) AS recepcao,
       count(DISTINCT quem_paga) AS financeiro
FROM fichas;
```

Para Dalva, aluno é quem entra na sala. O número dela decide quantas cadeiras e quantas pessoas na recepção. Para Ubirajara, aluno é quem assina o contrato. O número dele vai para o banco que emprestou o dinheiro da terceira unidade. Selma, que nunca tocou uma nota, é aluna dele. Os três filhos dela são alunos de Dalva.

```svg alt="A palavra aluno no centro, ligada a crianças com instrumentos à esquerda, com 412, e a pessoas com carteira à direita, com 287" legenda="A mesma palavra, duas entidades. Cada número nasceu da pergunta que a própria área faz todo dia."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><rect x="140" y="22" width="120" height="40" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200.0" y="47.0" fill="#e6edf3" font-size="18" text-anchor="middle" font-weight="700">“aluno”</text><path d="M160 62L92 96" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M84 90l6 11 6-11z" fill="#6aaeff"/><path d="M240 62L308 96" fill="none" stroke="#34d399" stroke-width="3"/><path d="M304 90l6 11 6-11z" fill="#34d399"/><circle cx="44" cy="122" r="11" fill="#6aaeff"/><path d="M26 158q0-22 18-22t18 22z" fill="#6aaeff"/><circle cx="90" cy="122" r="11" fill="#c084fc"/><path d="M72 158q0-22 18-22t18 22z" fill="#c084fc"/><circle cx="136" cy="122" r="11" fill="#f472b6"/><path d="M118 158q0-22 18-22t18 22z" fill="#f472b6"/><path d="M20 176h142" stroke="#6aaeff" stroke-width="2"/><text x="91" y="198" fill="#6aaeff" font-size="15" text-anchor="middle">entra na sala</text><text x="91" y="232" fill="#6aaeff" font-size="28" text-anchor="middle" font-weight="700">412</text><circle cx="284" cy="122" r="11" fill="#34d399"/><path d="M266 158q0-22 18-22t18 22z" fill="#34d399"/><rect x="312" y="124" width="46" height="32" rx="4" fill="#f3ead2"/><path d="M318 134h30M318 142h34M318 150h18" stroke="#1d2630" stroke-width="2"/><path d="M240 176h142" stroke="#34d399" stroke-width="2"/><text x="311" y="198" fill="#34d399" font-size="15" text-anchor="middle">assina o contrato</text><text x="311" y="232" fill="#34d399" font-size="28" text-anchor="middle" font-weight="700">287</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0s" repeatCount="indefinite" path="M160 62L92 96"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-1.2s" repeatCount="indefinite" path="M240 62L308 96"/></circle><text x="200" y="150" fill="#fb8b8b" font-size="30" text-anchor="middle" font-weight="700">≠</text></svg>
```

Lorena, que mantém o banco, foi abrir as fichas antes de escolher um lado. Achou uma terceira coisa. Trinta e uma crianças apareciam duas vezes, porque a ficha da aula experimental nunca era ligada à da matrícula. Pessoas que tocam eram 381. **Nenhum dos dois números servia para o edital**, e o do ano passado tinha sido enviado com o mesmo defeito.

### O que cada um tinha a perder
Dalva criava ficha nova porque a tela exigia o documento de quem paga, e na aula experimental ninguém o tem à mão. Ela não era descuidada. Ela tinha uma fila. No estudo dos eleitores há um rastro parecido: 14% dos registros de voto tinham nascimento em um dia primeiro, quando o acaso daria uns 3%. Os autores contam que o dia primeiro às vezes é posto no lugar de uma data que falta [@goel2020, p. 459]. Campo obrigatório que a pessoa não consegue preencher não traz o dado. Traz um valor que passa.

Ubirajara tinha outra razão para não mexer. Quando o banco pergunta, o número dele precisa ser igual ao do mês passado, ou alguém liga.

E havia o que ninguém dizia em voz alta. Uma tabela `pessoas`, com cada pessoa uma vez, resolveria a questão. Lorena propôs. Os dois concordaram na hora, e cada um explicou por que o outro deveria cuidar dela. Quem cuida atende as ligações de "meu nome está errado", e nenhuma das áreas tinha hora sobrando para um trabalho que beneficia principalmente a outra.

### A escolha, em duas velocidades
Para sexta, Lorena não consertou o banco. Escreveu uma linha e pediu que os três assinassem embaixo: "**Praticante**: pessoa com ao menos uma aula assistida nos últimos 60 dias, contada uma vez. **Pagante**: pessoa com contrato em aberto". A palavra *aluno* saiu dos relatórios. O edital falava em pessoas atendidas, então valia o primeiro número.

Isso custou dinheiro e um constrangimento. São $31 \times 40 = 1.240$ reais a menos no pedido, e Noêmia precisou escrever à prefeitura que o número do ano anterior estava alto. Ela perguntou se dava para corrigir "só daqui para a frente". Dava. Lorena respondeu que, se a prefeitura comparasse os dois anos, veria uma queda que não aconteceu, e a explicação viria tarde. O aviso foi junto com o pedido.

Para depois, a tabela `pessoas` foi feita com a posse **repartida por coluna**. Nome e nascimento são da recepção, que vê a pessoa. Documento e contrato são do financeiro, que vê o papel. Lorena responde pela regra que impede a duplicata, e não pelo conteúdo. A aula experimental deixou de exigir documento, e com isso a recepção recuperou o tempo que gastaria na ligação das fichas.

O preço ficou com Ubirajara. Ele teve de explicar ao banco por que o relatório passou a se chamar "pagantes", com o mesmo número e outro nome. E a repartição por coluna tem um ponto fraco conhecido: se a mãe se casa e muda de nome no contrato, duas áreas precisam conversar. Eles combinaram o caso. Não eliminaram.

Lembre de Chen: quem administra define o que é entidade. E de Simsion e colegas: os requisitos se negociam. Na Ventania, a definição já tinha sido tomada, duas vezes, por pessoas que não sabiam que estavam definindo.

::: exercicio Escreva a definição que falta
Uma rede de bibliotecas quer saber quantos **leitores** tem. O balcão conta quem fez carteirinha (9.200). O acervo conta quem levou livro no ano (3.100). A área infantil conta crianças que vêm à roda de leitura e não têm carteirinha (cerca de 600). A secretaria vai usar o número para decidir o horário de sábado. Escreva em até oito linhas: a definição que você propõe, o que ela deixa de fora e quem perde com ela.
:::
::: solucao
Uma versão: "Para decidir o sábado, proponho **frequentador**: pessoa que esteve em uma unidade ao menos uma vez nos últimos três meses. Ela deixa de fora as carteirinhas paradas e quem lê só pelo aplicativo. O balcão perde: o número público cai de 9.200 para algo que ainda não sabemos, e parece fracasso. Por isso publico os dois, com nome e data, e explico a troca antes. As crianças da roda entram por contagem de presença, sem nome, porque não precisamos identificá-las para decidir horário. 'Leitor' sai do relatório, porque cada área usa a palavra para uma coisa."

**Correção, de 0 a 5.** Liga a definição à decisão que ela vai servir (1). Dá para conferir, com janela de tempo (1). Diz o que fica de fora (1). Reconhece quem perde e como avisar (1). Não coleta dado pessoal que a decisão não pede (1).
:::

**Um degrau acima.** Uma principal repara que a pergunta "quantos alunos?" foi feita por quatro anos sem o complemento "para decidir o quê?", e passa a pedir esse complemento antes de responder. Uma diretora olha para si. Noêmia elogiava quem respondia rápido, e recebeu dois números em cinco minutos. A resposta que ela precisava era "depende do edital, me dê uma hora", e na Ventania ninguém achava que podia dizer isso.

# agora
## Exercícios, do balcão à prova de qualificação
::: exercicio A mesma tabela, três regras
A tabela `emprestimos(livro, leitora, retirada, devolucao)` registra empréstimos por dia. Diga a chave candidata em cada caso: (a) cada livro sai no máximo uma vez por dia; (b) o livro pode sair e voltar várias vezes no mesmo dia, mas nunca duas vezes com a mesma leitora no mesmo dia; (c) nada impede a mesma leitora de pegar o mesmo livro duas vezes no dia.
:::
::: solucao
(a) `(livro, retirada)`. (b) `(livro, leitora, retirada)`. (c) Nenhum conjunto das três primeiras colunas serve. É preciso registrar algo a mais, como a hora ou um número do empréstimo.

As linhas de hoje podem ser iguais nos três casos. A resposta vem da regra, e não da tabela. Repare que `devolucao` não ajuda: ela é nula enquanto o livro está fora.
:::

::: exercicio Quanto custa apagar
Uma tabela `clientes` tem 500 mil linhas, e `pedidos`, 8 milhões, com referência a `clientes` e sem índice nela. Quantas comparações faz a limpeza de mil clientes sem pedido? E com um índice? O fato de esses clientes não terem pedido muda a conta?
:::
::: solucao
Sem índice, cada exclusão varre `pedidos` até achar alguém ou chegar ao fim: $1.000 \times 8.000.000 = 8$ bilhões de comparações. Com índice, são mil buscas.

Não ter pedido **piora**. Quando existe um pedido, a varredura pode parar no primeiro. Quando não existe, ela precisa ir até o fim para ter certeza da ausência.
:::

::: exercicio O teto é atingido?
O teorema diz que há no máximo $\binom{n}{\lfloor n/2 \rfloor}$ chaves candidatas. Construa uma tabela em que esse número aparece, para qualquer $n \ge 2$, e confira por programa.
:::
::: solucao
Seja $k = \lfloor n/2 \rfloor$. Comece com uma linha só de zeros. Para cada grupo $S$ de $k-1$ colunas, acrescente uma linha com zero nas colunas de $S$ e um número novo, exclusivo dela, nas outras.

A linha de $S$ concorda com a de zeros exatamente em $S$. Duas linhas acrescentadas, de $S$ e $T$, concordam em $S \cap T$, que é menor. Portanto um conjunto $X$ de colunas falha como chave se, e só se, cabe dentro de algum $S$, ou seja, se tem no máximo $k-1$ colunas. As chaves candidatas são todos os conjuntos de $k$ colunas, e há $\binom{n}{k}$ deles.
```python rodar
from itertools import combinations
from math import comb


def tabela(n):
    k = n // 2
    linhas = [[0] * n]
    for i, fixas in enumerate(combinations(range(n), k - 1), 1):
        linhas.append([0 if c in fixas else i for c in range(n)])
    return linhas


def chaves(linhas, n):
    achadas = []
    for tamanho in range(1, n + 1):
        for g in combinations(range(n), tamanho):
            distintas = len({tuple(li[c] for c in g) for li in linhas})
            sobra = any(set(a) <= set(g) for a in achadas)
            if distintas == len(linhas) and not sobra:
                achadas.append(g)
    return len(achadas)


for n in (4, 5, 6, 7):
    t = tabela(n)
    print(f"{n} colunas, {len(t):>2} linhas: {chaves(t, n):>2} chaves, teto {comb(n, n // 2)}")
```
:::

::: exercicio Contar resolve o que a lógica não resolve
Uma tabela finita $R(A, B)$ obedece a duas regras: cada valor de $A$ aparece com um só valor de $B$, e todo valor de $A$ aparece também na coluna $B$. Prove que todo valor de $B$ aparece na coluna $A$. Depois mostre uma tabela infinita em que isso falha.
:::
::: solucao
Chame de $a$ e $b$ os números de valores distintos nas duas colunas. Pela primeira regra, cada valor de $A$ leva a um valor de $B$, e todo valor de $B$ vem de alguma linha, então $b \le a$. Pela segunda, os valores de $A$ estão entre os de $B$, então $a \le b$. Logo $a = b$. Um conjunto finito contido em outro do mesmo tamanho é igual a ele, e as duas colunas têm os mesmos valores.

Na versão infinita, use as linhas $(1,0), (2,1), (3,2), \dots$ Cada $A$ tem um $B$, e todo valor de $A$ aparece em $B$, mas o zero só está em $B$. O passo que quebra é "mesmo tamanho, logo iguais". O resultado e o contraexemplo são de Abiteboul, Hull e Vianu [@abiteboul1995, p. 198].
:::

::: exercicio Nível de qualificação: juntar duas pessoas
Descobriu-se que as pessoas 1 e 2 são a mesma Nina. As duas têm matrícula em violão. Nove tabelas de quatro áreas apontam para `pessoas`.
1. Escreva a consulta que mostra as matrículas já unificadas, sem apagar nada.
2. Diga o que se perde ao trocar 2 por 1 em todas as tabelas e apagar a pessoa 2.
3. Proponha um desenho em que a fusão possa ser desfeita, e diga o preço.
:::
::: solucao
**1.** Uma tabela `fusoes` guarda quem sai e quem fica. A consulta troca o número na leitura e agrupa, porque as duas matrículas em violão viram uma.
```sql rodar
CREATE TABLE matriculas (
    pessoa_id INTEGER, curso VARCHAR, desde DATE
);
INSERT INTO matriculas VALUES
  (1, 'violão', DATE '2026-02-10'),
  (2, 'violão', DATE '2026-03-05'),
  (2, 'canto', DATE '2026-03-05'),
  (3, 'canto', DATE '2026-02-01');
CREATE TABLE fusoes (sai INTEGER PRIMARY KEY, fica INTEGER NOT NULL);
INSERT INTO fusoes VALUES (2, 1);
SELECT coalesce(f.fica, m.pessoa_id) AS pessoa, m.curso,
       min(m.desde) AS desde, count(*) AS linhas_juntas
FROM matriculas AS m
LEFT JOIN fusoes AS f ON f.sai = m.pessoa_id
GROUP BY pessoa, m.curso
ORDER BY pessoa, m.curso;
```
**2.** Perde-se a possibilidade de separar. Se depois se descobrir que eram mãe e filha com o mesmo nome, ninguém sabe qual matrícula era de quem. Também falham as cópias: relatórios, arquivos e outras áreas que guardaram o número 2. E a troca bate na chave `(pessoa, curso)`, porque violão já existe para a 1. Alguém precisa decidir qual data fica, e isso é uma regra do assunto, e não do banco.

**3.** Manter as linhas originais e a tabela de fusões, com data, motivo e quem decidiu. O número 2 nunca é reutilizado. Desfazer é apagar uma linha de `fusoes`. O preço: toda leitura passa por mais uma junção, e uma consulta que a esqueça conta duas Ninas. Uma visão com a pessoa já resolvida reduz o risco. Fusões em cadeia, 3 em 2 e 2 em 1, pedem uma regra: ou `fica` sempre aponta para o número final, ou a consulta segue a cadeia.

**Correção.** Uma resposta que apaga a pessoa 2 e não cita as cópias fora do banco vale no máximo metade. Uma resposta completa diz quem tem autoridade para declarar que duas pessoas são uma.
:::

## Um roteiro de pesquisa que cabe em quatro semanas
**Pergunta.** Em um banco que você pode ler, quantas referências existem de fato, quantas estão declaradas e quantas das não declaradas têm órfãos?

**Método.** Liste as referências declaradas no catálogo. Calcule as inclusões entre colunas de mesmo tipo, com amostra se for grande. Peça a duas pessoas de áreas diferentes que classifiquem, sem conversar entre si, cada candidata como referência, coincidência ou não sei. Meça quanto concordam. Só então rode a busca de órfãos.

**Dado e autorização.** Peça acesso por escrito, e trabalhe com contagens. Não é preciso copiar valores.

**Ameaças à validade.** Um banco é um caso. Referências violadas não aparecem como inclusão exata, justamente as que mais interessam: aceite uma pequena proporção de falhas e diga qual usou.

**O que mudaria a conclusão.** Se as não declaradas tiverem tão poucos órfãos quanto as declaradas, a declaração protege menos do que esta aula supõe, naquele banco.

# lembrar
## O que é prova, o que é medida e o que é escolha
- **Provado.** Uma tabela tem no máximo $\binom{n}{\lfloor n/2 \rfloor}$ chaves candidatas. Referência obrigatória para a própria tabela força um ciclo. Em geral, não há algoritmo que raciocine sobre dependências funcionais e de inclusão juntas.
- **Medido, em contextos específicos.** Nome e nascimento iguais eram de pessoas diferentes em 97% dos votos coincidentes de uma eleição. Em 13 sistemas abertos de publicação, dois tinham chaves estrangeiras, e as perderam. Estudantes erram relações de três pontas muito mais do que entidades.
- **Escolha.** O que é uma entidade, qual chave é a primária, o que acontece ao apagar, e o que a palavra *aluno* quer dizer.

**Até onde lemos.** Das obras desta aula, cinco foram lidas só no resumo: a dos profissionais de modelagem, a de Parsons e Wand, a de Wieringa e de Jonge e as duas provas sobre dependências de inclusão. Da primeira, vimos trechos do resumo na busca.

::: debate Chave natural ou substituta?
**Natural**, dizem os que seguem a teoria de perto. A chave deve identificar a coisa, e um número inventado não identifica ninguém fora do sistema. A substituta esconde a duplicata, como o exemplo da Nina mostrou.

**Substituta**, dizem os que já trocaram uma chave em nove tabelas. Kent observa que a chave precisa ser um fato que não muda, porque mudá-la obriga a mudar todo lugar que a usa [@kent1979, seção 8.1].

As duas posições respondem a perguntas diferentes. A natural responde "é a mesma pessoa?". A substituta responde "para onde aponto?". Um sistema precisa das duas respostas. O erro comum é criar o número e achar que a primeira pergunta foi respondida.
:::

## Problemas em aberto e como atacá-los
::: aberto Um modelo de linguagem consegue desenhar o esquema?
Pesquisadores da Universidade Federal de Campina Grande pediram a dois modelos de linguagem que criassem esquemas a partir de textos sobre um hospital, com três modos de pedir e três níveis de dificuldade. Os esquemas ficaram claros e bem apresentados, e incompletos: na melhor configuração, a nota média de completude foi 33 de 100. Uma configuração tirou 100 em clareza e zero em completude. As diferenças entre as configurações não foram estatisticamente significativas [@siqueira2026, p. 9-10].

O caso da nota zero é o alerta para quem revisa. **Um desenho limpo não é sinal de que nada falta.** **Pergunta:** que revisão humana acha as omissões com menos tempo? **Método:** dar o mesmo esquema a grupos com roteiros diferentes, um deles com as quatro perguntas de cada relação. **Ameaça:** modelos mudam rápido, e o estudo ainda está em avaliação.
:::
::: aberto Chaves quando faltam valores
A chave primária proíbe nulos. A restrição de unicidade do SQL os aceita e deixa de conferir as linhas que os têm. Köhler, Link e Zhou propõem um meio-termo, a **chave certa**: a que continuaria valendo qualquer que fosse o valor escondido em cada nulo. Em 130 tabelas públicas, acharam 43 dessas com coluna nula, contra 87 chaves sem nulos [@kohler2015, p. 1127-1128]. Os autores consideram o resultado qualitativo, porque muita chave ali pode ser acaso. **Pergunta:** quantas tabelas reais abandonaram a chave por causa de um campo que às vezes falta? **Mudaria a conclusão:** se quase sempre houvesse um campo completo ao lado, a proposta teria pouco uso.
:::
::: aberto Quem define a entidade, e com que efeito
Não encontramos nesta busca um estudo que compare organizações em que a definição de "cliente" ou "aluno" foi escrita e assinada com outras em que não foi. **Método:** acompanhar, por seis meses, quantas vezes dois números diferentes chegam a uma decisão. **Ameaça:** quem escreve definições pode já ser mais organizado em tudo.
:::

## Para a segunda-feira
Escolha a tabela mais importante que você usa. Escreva uma frase começando por "cada linha é...". Mostre a frase a alguém de outra área e pergunte o que ficou de fora. Depois procure duplicatas pela chave natural, e não pelo número.

Para continuar, leia o artigo de Codd até a seção 1.4, e o de Kent, que lista com exemplos curtos tudo o que a tabela não sabe dizer. A próxima parada natural é [aula:normal], que pega um esquema com as entidades certas e procura fatos guardados duas vezes. Quando a palavra muda de sentido entre áreas inteiras, o assunto passa a ser [aula:linguagem].
