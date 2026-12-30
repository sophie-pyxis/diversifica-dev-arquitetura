# ideia
## Explícito quer dizer visível no lugar onde alguém decide
A primeira passada mostrou um resultado que muda sem que a chamada mude. Falta uma definição que sirva para julgar casos menos óbvios: um decorador, uma variável de ambiente, um parâmetro com valor padrão. "Explícito" não é um jeito de escrever. É uma propriedade da relação entre o que o código usa e o que a pessoa consegue ver.

::: definicao Entrada escondida
Uma função recebe argumentos $a \in A$ e roda em um estado $s \in S$: variáveis globais, arquivos, relógio, configuração, tudo o que ela alcança sem receber. O resultado é $f(a, s)$. A função tem **entrada escondida** quando existem um argumento $a$ e dois estados $s \ne s'$ possíveis com $f(a, s) \ne f(a, s')$. Ela é **explícita no resultado** quando existe $g$ tal que $f(a, s) = g(a)$ para todo $a$ e todo $s$ possível.
:::

A palavra "possível" faz um trabalho importante. `FATIAS = 8` está fora da função e pode ser lida por ela. Se ninguém altera esse valor, só existe um estado possível, e a função continua explícita no resultado. É por isso que uma constante global não é um problema, e um dicionário global que muda é.

A definição também separa duas falhas que costumam vir juntas. **Ler** algo escondido faz o resultado variar. **Escrever** algo escondido faz o resultado dos outros variar. Uma função que só lê `config` é vítima; a que altera `config` é a causa. Achar a vítima é a parte mais rápida, porque é nela que o sintoma aparece.

## Quatro graus de visibilidade
Entre "está na chamada" e "é mágica" há uma escada. A classificação é desta aula, e a pergunta que a ordena é: **o que a pessoa precisa fazer para descobrir de que o resultado depende?**

```svg alt="Escada de quatro faixas: na chamada, ler a linha; na assinatura, abrir a definição; por busca, ler o corpo; só rodando, executar" legenda="À esquerda, onde a dependência aparece. À direita, o que a pessoa precisa fazer para encontrá-la. Descer um degrau é cobrar mais procura de quem lê."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><rect x="16" y="44" width="368" height="38" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" /><text x="30" y="69" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">na chamada</text><text x="374" y="69" font-size="15" fill="#e6edf3" text-anchor="end">ler a linha</text><rect x="46" y="90" width="338" height="38" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="60" y="115" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">na assinatura</text><text x="374" y="115" font-size="15" fill="#e6edf3" text-anchor="end">abrir a definição</text><rect x="76" y="136" width="308" height="38" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="90" y="161" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">por busca</text><text x="374" y="161" font-size="15" fill="#e6edf3" text-anchor="end">ler o corpo</text><rect x="106" y="182" width="278" height="38" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2" /><text x="120" y="207" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">só rodando</text><text x="374" y="207" font-size="15" fill="#e6edf3" text-anchor="end">executar</text><text x="16" y="28" font-size="15" fill="#a9b7c6" text-anchor="start">onde está o que decide o resultado</text><text x="200" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">cada degrau cobra mais procura</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M8 50V70L38 116L68 162L98 214"/></circle></svg>
```

| Grau | Exemplo | Como se descobre | Quem percebe a falta |
|---|---|---|---|
| Na chamada | `assar("bolo", graus=180)` | lendo a linha | quem lê |
| Na assinatura | `def assar(massa, graus=180)` | abrindo a definição | quem lê ou o verificador |
| Por busca | `config["graus"]` no corpo | lendo o corpo inteiro | quem procura |
| Só rodando | `globals()["preco_" + tipo]` | executando com aquele valor | quem depura |

Cada degrau acrescenta um custo de procura. O estudo das notações, linhagem iniciada por Thomas Green, tem um nome para isso: **dependência escondida**, a relação entre dois componentes em que um depende do outro e essa dependência não está toda visível. O custo dela cresce com o comprimento da trilha, com o número de ramificações e com o esforço de seguir cada ligação [@green1998, p. 17]. O exemplo favorito dos autores é a planilha: a célula mostra um número, e não mostra quais outras células o usam.

O mesmo tutorial faz uma ressalva que a frase "explícito vence mágico" apaga. Dependências escondidas são aceitáveis quando se escreve pela primeira vez ou se explora uma ideia pequena. Elas são prejudiciais quando se **modifica** [@green1998, p. 17]. A regra vale mais para o código que vai durar.

## De onde vem a frase, e o que ela não diz
"Explicit is better than implicit" é a segunda linha do Zen do Python, uma lista de aforismos escrita por Tim Peters [@pep20]. Aforismo não é regra. Na mesma lista, o autor diz que a praticidade vence a pureza, e que casos especiais não são especiais a ponto de quebrar as regras. As três frases convivem porque são conselhos para pesar.

A ideia é mais antiga e foi tratada de três modos.

- **Como problema de nomes.** Em 1978, John Reynolds descreveu a *interferência*: em linguagens com atribuição e procedimentos, dois identificadores diferentes podem se referir ao mesmo armazenamento, ou a procedimentos cujos efeitos se atrapalham. Ele propôs restrições de escrita para que a interferência entre nomes diferentes fosse proibida e, onde existisse, ficasse dentro de uma coleção com nome só [@reynolds1978]. O objetivo não era acabar com o estado. Era fazer com que ele aparecesse no nome.
- **Como problema de segurança.** Saltzer e Schroeder recomendaram em 1975 reduzir ao mínimo o mecanismo partilhado entre usuários, porque toda variável partilhada é um possível caminho de informação entre eles [@saltzer1975, princípio g].
- **Como problema de autoridade.** Mark Miller, em tese na Johns Hopkins, comparou dois comandos que copiam arquivos. Voltaremos a ela com código.

Os três concordam no diagnóstico e pedem remédios diferentes: Reynolds muda a linguagem, Saltzer e Schroeder mudam o sistema, Miller muda o modo de passar permissão. Python não adota nenhum dos três por completo. Nele, explícito é disciplina da equipe, com ajuda de ferramentas.

# imagine
## O forno acerta na memória e simplifica a descoberta
A analogia acerta no essencial: o forno guarda o que alguém fez antes, e quem chega depois herda. Ela simplifica dois pontos.

- **O botão do forno está à vista.** Célia poderia ter olhado. No programa, a temperatura escondida pode estar em outro arquivo, em uma variável do sistema ou no que um teste anterior deixou para trás. Ninguém sabe que existe um botão para olhar.
- **A padaria tem um forno e uma pessoa por vez.** Um servidor atende várias pessoas ao mesmo tempo com a mesma memória. Ali, Tadeu pode girar o botão enquanto o bolo de Célia está assando.

# preveja
## A previsão falha porque a memória guarda a chamada, e não o estado
Muita gente acerta a pergunta do bolo e erra a próxima. Uma equipe achou `magico` lenta e pôs um cache: na segunda chamada com o mesmo argumento, a resposta sai da memória. Depois a temperatura muda para 240. Quem mostra o valor certo?

```python rodar
from functools import lru_cache

config = {"graus": 180}


@lru_cache
def magico(massa):
    return f"{massa} a {config['graus']}"


@lru_cache
def explicito(massa, graus):
    return f"{massa} a {graus}"


print(magico("bolo"), "|", explicito("bolo", config["graus"]))
config["graus"] = 240
print(magico("bolo"), "|", explicito("bolo", config["graus"]))
```

A versão mágica respondeu 180 com o forno a 240. O cache usa os argumentos como chave. A temperatura não era argumento, então a memória não tinha como saber que algo mudou. A versão explícita recebeu 240, não achou essa chave e calculou de novo.

O caso ensina uma coisa geral. **Toda ferramenta que raciocina pela assinatura herda a mentira da assinatura.** Cache, verificador de tipos, teste com valores fixos, execução em paralelo, repetição de uma tarefa que falhou: todas supõem que o que está na chamada é o que importa.

## Três lugares em que o estado não parece estado
**Valor padrão que muda.** Preveja a segunda linha antes de ler a saída.

```python rodar
def anotar(pedido, lista=[]):
    lista.append(pedido)
    return lista


print(anotar("bolo"))
print(anotar("pão"))
print(anotar.__defaults__)


def anotar_novo(pedido, lista=None):
    lista = [] if lista is None else lista
    return lista + [pedido]


print(anotar_novo("bolo"), anotar_novo("pão"))
```

A lista do parâmetro nasce uma vez, quando a função é definida, e fica guardada nela. O terceiro `print` mostra onde: em `__defaults__`. A assinatura exibe `lista=[]`, que parece uma lista vazia a cada chamada. Aqui o estado está escrito na assinatura e mesmo assim engana. **Visível não garante entendido.**

**Relógio e sorteio.** `datetime.now()` e `random.random()` leem algo que muda sozinho. A função não tem parâmetro, e duas chamadas seguidas diferem. O conserto é o mesmo: receber o instante ou o gerador.

**Pasta atual.** `open("receitas.txt")` depende de onde o programa foi iniciado. Funciona na sua máquina, falha na tarefa agendada.

# rodar
## Uma ferramenta pequena lista o que a função não conta
Em Python, o corpo compilado de uma função guarda os nomes que ela busca fora. Dá para listá-los sem rodar a função.

```python rodar
import builtins

fonte = """
config = {"graus": 180}
FATIAS = 8
def assar_magico(massa):
    return f"{massa} a {config['graus']}"
def assar(massa, graus):
    return f"{massa} a {graus}"
def porcoes(bolos):
    return len(bolos) * FATIAS
"""


def escondidas(funcao):
    globais = funcao.__globals__
    return [n for n in funcao.__code__.co_names if n in globais and not hasattr(builtins, n)]


mundo = {}
exec(fonte, mundo)
for nome in ["assar_magico", "assar", "porcoes"]:
    lidas = [f"{n} ({type(mundo[n]).__name__})" for n in escondidas(mundo[nome])]
    print(nome, "lê", ", ".join(lidas) or "nada")
```

`assar_magico` lê um dicionário, que pode mudar. `porcoes` lê um inteiro, que não muda por dentro, mas cujo nome pode ser reapontado. `assar` não lê nada de fora. O tipo entre parênteses serve de triagem: dicionário, lista, conjunto e objeto merecem atenção primeiro.

A ferramenta tem limites, e eles ensinam. Ela não vê o que é lido por uma função chamada dentro da função. Não vê arquivo, relógio nem rede. Não vê nome montado com texto. Um resultado vazio quer dizer "nada encontrado por este método", e não "nada escondido".

## Uma variável global pode amarrar o programa inteiro
Quanto uma variável global custa? Binkley e outros mediram em 21 programas, com pouco mais de 50 mil linhas ao todo. Tiraram uma variável por vez da análise e viram quantas dependências entre trechos sumiam. Mais da metade dos programas tinha ao menos uma global com impacto grande. Em um quarto deles, uma **única** global era responsável por um aglomerado de dependência, isto é, um grupo de trechos em que todos dependem de todos [@binkley2010].

O dado muda a prioridade. Contar globais diz pouco. Uma ou duas costumam causar quase todo o estrago, e vale achá-las antes de sair trocando tudo.

O **singleton** é a versão bem vestida do mesmo problema: uma classe que só permite um objeto e o entrega a quem pedir. Ele tem nome, tipo e documentação. Também tem uma existência que ninguém recebeu por parâmetro, e um estado que sobrevive ao teste. O estudo de Zhang registra um caso de campo. Uma biblioteca do Eclipse permitia um só objeto de tela por vez. Testes que criavam a tela e não a descartavam faziam outros **49** falhar, todos pela mesma causa. O comportamento da biblioteca era o desejado; o engano estava em quem supôs a tela livre [@zhang2014, p. 388].

A pergunta útil sobre um singleton tem duas partes. O recurso é mesmo único, como uma tela ou uma impressora? Então a unicidade é um fato, e o objeto deve ser criado uma vez, na entrada, e entregue. É único só por conveniência? Então o acesso global está fazendo o papel de um parâmetro que ninguém escreveu.

## Quando a ordem importa, metade das ordens falha
O sintoma mais comum de entrada escondida em um projeto real é o teste que passa sozinho e falha junto. Dá para dizer quanto ele falha. São três papéis: o teste que **suja** o estado, o que **limpa** e a **vítima**, que supõe o estado inicial.

```python rodar
from itertools import permutations


def sujo(forno):
    forno["graus"] = 240
    return True


def limpo(forno):
    forno["graus"] = 180
    return True


def vitima(forno):
    return forno["graus"] == 180


def falhas(testes):
    ordens = list(permutations(testes))
    ruins = []
    for ordem in ordens:
        forno = {"graus": 180}
        if not all([teste(forno) for teste in ordem]):
            ruins.append([teste.__name__ for teste in ordem])
    return len(ruins), len(ordens), ruins


print(falhas([sujo, vitima])[:2])
print(falhas([sujo, limpo, vitima]))
```

Com dois testes, uma de duas ordens falha. Com um teste que limpa, duas de seis. A regra geral cabe em uma linha.

::: teorema Chance de a vítima falhar em ordem sorteada
Considere uma vítima, um teste que suja e $k$ testes que limpam, em ordem sorteada com chances iguais. Testes que não tocam o estado podem existir em qualquer número. A vítima falha com probabilidade
$$ p = \frac{1}{k+2}. $$
:::

::: demonstracao
Testes neutros não alteram o estado, então só importa a ordem relativa dos $k+2$ que restam, e todas as $(k+2)!$ ordens deles são igualmente prováveis. A vítima falha quando o último teste a tocar o estado antes dela é o que suja. Isso equivale a dizer que, na ordem relativa, o que suja vem imediatamente antes da vítima. Trate os dois, nessa sequência, como uma peça só. Restam $k+1$ peças, que se arrumam de $(k+1)!$ modos. A probabilidade é $(k+1)!/(k+2)! = 1/(k+2)$.
:::

```svg alt="Seis linhas, uma por ordem dos três testes. Em duas delas, suja vem imediatamente antes da vítima e a vítima falha" legenda="Cada linha é uma ordem possível, da esquerda para a direita. Só duas das seis falham. Quem roda sempre a mesma linha nunca descobre as outras."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><rect x="14" y="16" width="80" height="30" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="54" y="36.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">suja</text><rect x="102" y="16" width="80" height="30" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2" /><text x="142" y="36.5" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">vítima</text><rect x="190" y="16" width="80" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="230" y="36.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">limpa</text><text x="290" y="36.5" font-size="15" fill="#fb8b8b" text-anchor="start">falha</text><rect x="14" y="54" width="80" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="54" y="74.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">limpa</text><rect x="102" y="54" width="80" height="30" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="142" y="74.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">suja</text><rect x="190" y="54" width="80" height="30" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2" /><text x="230" y="74.5" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">vítima</text><text x="290" y="74.5" font-size="15" fill="#fb8b8b" text-anchor="start">falha</text><rect x="14" y="92" width="80" height="30" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="54" y="112.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">suja</text><rect x="102" y="92" width="80" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="142" y="112.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">limpa</text><rect x="190" y="92" width="80" height="30" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" /><text x="230" y="112.5" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">vítima</text><text x="290" y="112.5" font-size="15" fill="#34d399" text-anchor="start">passa</text><rect x="14" y="130" width="80" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="54" y="150.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">limpa</text><rect x="102" y="130" width="80" height="30" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" /><text x="142" y="150.5" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">vítima</text><rect x="190" y="130" width="80" height="30" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="230" y="150.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">suja</text><text x="290" y="150.5" font-size="15" fill="#34d399" text-anchor="start">passa</text><rect x="14" y="168" width="80" height="30" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" /><text x="54" y="188.5" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">vítima</text><rect x="102" y="168" width="80" height="30" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="142" y="188.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">suja</text><rect x="190" y="168" width="80" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="230" y="188.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">limpa</text><text x="290" y="188.5" font-size="15" fill="#34d399" text-anchor="start">passa</text><rect x="14" y="206" width="80" height="30" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" /><text x="54" y="226.5" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">vítima</text><rect x="102" y="206" width="80" height="30" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="142" y="226.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">limpa</text><rect x="190" y="206" width="80" height="30" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" /><text x="230" y="226.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">suja</text><text x="290" y="226.5" font-size="15" fill="#34d399" text-anchor="start">passa</text><text x="200" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">falha quando suja vem logo antes da vítima</text></svg>
```

Duas consequências práticas saem da fórmula.

**Repetir na mesma ordem não revela nada.** Se a ordem é fixa, a vítima sempre passa ou sempre falha. O defeito fica dormindo até alguém acrescentar um teste, renomear um arquivo ou dividir a execução em máquinas.

**Sortear a ordem revela depressa.** Em $r$ execuções com ordem sorteada, a chance de nunca ver a falha é $(1-p)^r$. Para que ela fique abaixo de 5%, são precisas 5 execuções sem nenhum teste que limpa, 8 com um e 29 com oito.

O modelo supõe um só teste que suja e uma só vítima. Com vários que sujam, a chance de falhar cresce.

A suposição de poucos envolvidos tem apoio. Entre 96 testes dependentes relatados em projetos Java, ao menos 82% se manifestam com dois testes ou menos [@zhang2014, p. 387]. Procurar pares resolve a maior parte.

## Há dois modos de depender da ordem, e o conserto é diferente
A pesquisa separa a **vítima**, que passa sozinha e falha depois de alguém, do teste **frágil**, que falha sozinho e só passa depois de alguém que prepara o estado [@gruber2021, p. 2]. Em Python, das 4.461 dependências de ordem encontradas, 3.168 eram vítimas e 738 eram frágeis; as demais não puderam ser analisadas [@gruber2021, tabela VII].

| | Vítima | Frágil |
|---|---|---|
| Rodando sozinho | passa | falha |
| O que o derruba | alguém sujou antes | ninguém preparou antes |
| Entrada escondida | um valor que supôs intacto | um valor que supôs pronto |
| Onde consertar | quem suja, ou a vítima cria o próprio estado | o próprio teste, que passa a preparar o que usa |

O diagnóstico custa uma execução: rode o teste sozinho. O mesmo raciocínio serve fora dos testes. Uma função que só funciona depois de `iniciar()` é frágil. Uma que funciona até alguém chamar `configurar()` é vítima.

# linhas
## Ser explícito equivale a poder lembrar
O exemplo do cache não foi um acidente. Ele é uma caracterização: uma função é explícita no resultado exatamente quando guardar respostas por argumento nunca engana.

::: teorema Cache correto e resultado explícito
Seja $f(a, s)$ uma função que não altera o estado, e seja $S$ o conjunto de estados possíveis, em que o estado pode passar de qualquer um para qualquer outro entre duas chamadas. Um cache que usa $a$ como chave devolve o valor certo em toda sequência de chamadas se, e somente se, $f$ é explícita no resultado.
:::

::: demonstracao
*Se é explícita, o cache acerta.* O valor guardado para $a$ foi $f(a, s) = g(a)$ em algum estado $s$. Em qualquer estado $s'$ posterior, o valor certo é $f(a, s') = g(a)$. São iguais.

*Se o cache sempre acerta, é explícita.* Fixe $a$ e dois estados $s$ e $s'$. Chame a função em $s$; o cache guarda $f(a, s)$. Mude o estado para $s'$ e chame de novo com $a$. O cache devolve $f(a, s)$, e por hipótese isso é o valor certo, $f(a, s')$. Logo $f(a, s) = f(a, s')$. Como $s$ e $s'$ eram quaisquer, $f$ só depende de $a$. Defina $g(a)$ como esse valor comum.
:::

O teorema dá um teste mental rápido. Pergunte: "eu poria um cache nesta função?". Se a resposta for "só se eu lembrar de limpá-lo quando tal coisa mudar", tal coisa é a entrada escondida. Ela deveria ser um parâmetro, ou parte da chave.

A mesma propriedade autoriza outras três operações: executar de novo depois de uma falha, executar em paralelo e trocar a ordem de duas chamadas. Todas dependem também da hipótese de **não alterar o estado**, que o enunciado separou. Uma função pode devolver sempre o mesmo e, ainda assim, sujar o forno para as outras.

## Receber o objeto é mais explícito do que receber o nome
Miller compara dois comandos do Unix. `cp foo.txt bar.txt` recebe dois textos e procura os arquivos com esses nomes. Para funcionar, precisa ter acesso a tudo o que a pessoa pode abrir. `cat < foo.txt > bar.txt` recebe dois arquivos já abertos. Os nomes foram resolvidos antes, por quem chamou, e o programa precisa de acesso a exatamente aqueles dois [@miller2006, p. 17-18].

```svg alt="À esquerda, cp recebe nomes e alcança todos os seis arquivos da pessoa. À direita, cat recebe dois arquivos abertos e só alcança esses dois" legenda="Os dois copiam o mesmo arquivo. O que recebe nomes precisa de acesso à pasta inteira. O que recebe os arquivos já abertos não consegue tocar nos outros."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><path d="M200 14V226" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 6"/><rect x="58" y="30" width="84" height="32" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="100" y="52" font-size="18" fill="#6aaeff" text-anchor="middle" font-weight="700">cp</text><path d="M24 110h30l14 12v26H24z" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M100 62L46 107" stroke="#fb8b8b" stroke-width="2.5"/><path d="M78 110h30l14 12v26H78z" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M100 62L100 107" stroke="#34d399" stroke-width="2.5"/><path d="M132 110h30l14 12v26H132z" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M100 62L154 107" stroke="#34d399" stroke-width="2.5"/><path d="M24 162h30l14 12v26H24z" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M78 162h30l14 12v26H78z" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><path d="M132 162h30l14 12v26H132z" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><rect x="258" y="30" width="84" height="32" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="300" y="52" font-size="18" fill="#6aaeff" text-anchor="middle" font-weight="700">cat</text><path d="M224 110h30l14 12v26H224z" fill="#17202c" stroke="#4b5563" stroke-width="2.5"/><path d="M278 110h30l14 12v26H278z" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M300 62L300 107" stroke="#34d399" stroke-width="2.5"/><path d="M332 110h30l14 12v26H332z" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M300 62L354 107" stroke="#34d399" stroke-width="2.5"/><path d="M224 162h30l14 12v26H224z" fill="#17202c" stroke="#4b5563" stroke-width="2.5"/><path d="M278 162h30l14 12v26H278z" fill="#17202c" stroke="#4b5563" stroke-width="2.5"/><path d="M332 162h30l14 12v26H332z" fill="#17202c" stroke="#4b5563" stroke-width="2.5"/><rect x="16" y="98" width="176" height="106" rx="10" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="104" y="226" font-size="15" fill="#fb8b8b" text-anchor="middle">alcança tudo</text><text x="300" y="226" font-size="15" fill="#34d399" text-anchor="middle">alcança dois</text><text x="100" y="21" font-size="15" fill="#a9b7c6" text-anchor="middle">recebe nomes</text><text x="300" y="21" font-size="15" fill="#a9b7c6" text-anchor="middle">recebe arquivos</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M300 62L300 106"/></circle></svg>
```

O mesmo raciocínio vale dentro de um programa.

```python rodar
from io import StringIO


def linhas_por_nome(caminho):
    with open(caminho) as arquivo:
        return len(arquivo.readlines())


def linhas(arquivo):
    return len(arquivo.readlines())


print(linhas(StringIO("bolo\npão\n")))
try:
    print(linhas_por_nome("receitas.txt"))
except FileNotFoundError:
    print("precisa de um arquivo de verdade para testar")
```

`linhas` recebe algo que se lê. O teste passa um texto em memória. `linhas_por_nome` recebe um nome, e por baixo recebe o sistema de arquivos inteiro, sem que a assinatura diga. Repare na diferença de grau: as duas têm um parâmetro, e só uma conta tudo.

Miller leva isso ao fim e tira do seu modelo as variáveis estáticas que podem mudar, como as de Java e Smalltalk, porque elas deixam dois objetos se comunicarem sem que um tenha recebido o outro [@miller2006, p. 63]. Esta aula não pede tanto. A pergunta dele, porém, é ótima para revisar código: **o que esta função conseguiria fazer que a assinatura dela não anuncia?**

## Contexto que viaja: escondido, mas com dono
Há valores que quase toda função de um servidor precisa: a pessoa da sessão, o identificador do pedido, o prazo. Passá-los por vinte assinaturas cansa. Um global comum falha assim que duas pessoas são atendidas ao mesmo tempo. O exemplo usa duas tarefas que se revezam.

```python rodar
import asyncio
from contextvars import ContextVar

atual = {"pessoa": None}
pessoa = ContextVar("pessoa")


async def atender(nome):
    atual["pessoa"] = nome
    pessoa.set(nome)
    await asyncio.sleep(0)
    visto = f"global {atual['pessoa']}, contexto {pessoa.get()}"
    return f"pedido de {nome}: {visto}"


async def loja():
    for linha in await asyncio.gather(atender("Célia"), atender("Tadeu")):
        print(linha)


asyncio.run(loja())
```

Célia guardou o nome dela no global, cedeu a vez, Tadeu guardou o dele, e Célia voltou lendo Tadeu. Em um sistema real, seria a sessão de outra pessoa. A variável de contexto manteve um valor por tarefa. A documentação do Python recomenda esse recurso, no lugar do armazenamento por *thread*, para que o estado não vaze para outro código quando há concorrência [@contextvars].

A variável de contexto continua sendo entrada escondida, pela definição do começo. O que ela conserta é o alcance: o valor vive em uma tarefa, e não no programa. Uma regra de uso razoável: ponha no contexto o que serve para registrar e rastrear, e passe por parâmetro o que muda o resultado. Se a pessoa da sessão decide quanto ela paga, a regra de preço deve recebê-la.

## Há linguagens em que o efeito entra na assinatura
A assinatura de Python não diz se a função altera estado, lê arquivo ou falha. Três linhas de pesquisa puseram isso no tipo.

**Mônadas.** Philip Wadler descreve com franqueza os dois lados de ser explícito. Em uma linguagem funcional pura, todo fluxo de dados aparece, e por isso trocar iguais por iguais é sempre válido. Esse fluxo também pode ser penosamente explícito: a essência do algoritmo fica enterrada sob o encanamento que leva cada dado de onde nasce até onde é usado [@wadler1995, p. 2]. Ele mostra um avaliador de expressões em três versões, uma que trata erros, uma que conta divisões e uma que registra os passos. Cada versão obriga a reescrever tudo. A mônada recolhe o encanamento em duas operações. O tipo passa de "devolve um inteiro" para "faz uma computação que devolve um inteiro", e o efeito fica à vista sem ser passado à mão [@wadler1995, p. 6-7]. O próprio autor diz que isso alivia a tensão entre o explícito e o breve, e não a elimina.

**Tipos com efeitos.** Na linguagem Koka, o tipo de uma função traz uma lista do que ela pode fazer: lançar exceção, não terminar, ler ou escrever estado, conversar com o mundo. O compilador deduz a lista. Uma função que eleva um número ao quadrado é *total*. Se alguém puser nela uma linha que mostra texto, o tipo muda sozinho [@leijen2014, p. 100-102]. E a lista é uma garantia: sem o efeito de exceção no tipo, a função não deixa escapar exceção.

**Efeitos algébricos.** Aqui o programa não executa o efeito. Ele **pede** uma operação, como ler ou mostrar, e um *tratador* em volta decide o que ela significa: ler do teclado, devolver sempre o mesmo valor, juntar tudo o que seria mostrado em um texto [@pretnar2015, p. 3-5]. O verificador pode então listar as operações que ainda ninguém tratou.

Python não verifica nada disso, mas a ideia dos tratadores cabe em um gerador. O programa pede com `yield`, e quem roda responde.

```python rodar
def pedir_bolo():
    graus = yield ("ler", "graus")
    yield ("mostrar", f"bolo a {graus}")
    return graus


def rodar(programa, ler, mostrar):
    resposta = None
    while True:
        try:
            operacao, valor = programa.send(resposta)
        except StopIteration as fim:
            return fim.value
        resposta = ler(valor) if operacao == "ler" else mostrar(valor)


forno = {"graus": 240}
print("valor:", rodar(pedir_bolo(), forno.get, print))

diario = []
print("valor:", rodar(pedir_bolo(), lambda nome: 180, diario.append))
print("diário:", diario)
```

`pedir_bolo` não lê o forno nem mostra nada. Na primeira execução, os pedidos foram ao forno de verdade e à tela. Na segunda, a leitura devolveu 180 e o texto foi para uma lista. Nenhum global foi trocado, e nenhum parâmetro atravessou a função. É uma imitação do mecanismo: aqui nada impede alguém de escrever um `print` escondido no meio.

| Técnica | O que fica visível | O que cobra |
|---|---|---|
| parâmetro | de que o resultado depende | encanamento pelo caminho |
| mônada | que existe um efeito, e de que tipo | outro modo de encadear passos |
| tipo com efeitos | cada efeito, deduzido pelo compilador | uma linguagem que tenha isso |
| efeito com tratador | cada operação pedida | saltos que o leitor precisa aprender a seguir |

## Injeção de dependência: quando a falta aparece
Martin Fowler comparou dois modos de um objeto achar o que precisa. No **localizador de serviços**, ele pergunta a um registro central. Na **injeção**, ele recebe pelo construtor. A diferença, segundo ele, é que com injeção você olha o construtor e vê as dependências, enquanto com o localizador precisa procurar no código as chamadas ao registro [@fowler2004].

```python rodar
servicos = {}


class CaixaMagica:
    def cobrar(self, valor):
        return servicos["banco"].debitar(valor)


class Caixa:
    def __init__(self, banco):
        self.banco = banco

    def cobrar(self, valor):
        return self.banco.debitar(valor)


caixa = CaixaMagica()
print("caixa mágica montada")
try:
    caixa.cobrar(40)
except KeyError as erro:
    print("falhou ao cobrar:", erro)
try:
    Caixa()
except TypeError as erro:
    print("falhou ao montar:", erro)
```

Fowler não conclui que a injeção vence sempre. Para ele, dentro de uma aplicação em que todas as classes são da mesma equipe, depender do localizador não é grande problema. A diferença pesa quando você entrega um componente a aplicações escritas por outras pessoas, que podem ter outro localizador. Ele também recusa o argumento mais repetido a favor da injeção, o dos testes: os dois modos permitem trocar o serviço por um substituto, desde que o localizador tenha sido feito para isso [@fowler2004, seção sobre a escolha entre os dois]. E aponta um preço da injeção: a inversão de controle costuma ser difícil de entender e de depurar.

De volta ao exemplo. As duas versões estavam erradas do mesmo jeito: faltava o banco. A explícita falhou na montagem, na linha de quem esqueceu. A outra montou sem reclamar e falhou na cobrança, talvez dias depois, diante de um cliente. **Ser explícito antecipa o erro**, e esse costuma ser o ganho que se percebe primeiro.

# quebre
## O que se mediu sobre estado escondido
**Em testes.** Três estudos olharam testes instáveis, os que passam e falham sem mudança no código, ou dependentes de outros, e chegaram a números diferentes para a dependência de ordem.

| Estudo | Como procurou | Dependência de ordem |
|---|---|---|
| Luo e outros, 2014 | leu 161 correções de testes instáveis em projetos abertos | 12% das correções [@luo2014, p. 5] |
| Gruber e outros, 2021 | executou 876.186 testes de 22.352 projetos Python | 59% dos 7.571 testes instáveis [@gruber2021] |
| Zhang e outros, 2014 | leu 96 testes dependentes relatados em cinco sistemas de registro | 61% deles por variável estática partilhada [@zhang2014, p. 387] |

::: debate Doze ou cinquenta e nove por cento?
Os dois primeiros números não se contradizem, porque contam coisas diferentes. Luo e colegas partiram do que alguém **percebeu e consertou**. Gruber e colegas executaram os testes, inclusive em ordem trocada, e encontraram o que **existe**, percebido ou não. Se a ordem do projeto é fixa, a dependência fica dormindo e nunca vira correção.

Há outra diferença: linguagem e tipo de projeto. O próprio estudo em Python destaca que as causas ali são diferentes das relatadas em Java [@gruber2021]. Com esses dados não dá para separar o efeito do método do efeito da linguagem. A frase segura é: no Python, com ordem trocada, a dependência de ordem foi a causa mais comum.
:::

A escala também importa. No estudo em Python, cada projeto rodou 200 vezes na mesma ordem e 200 em ordem trocada. Os testes instáveis eram 0,86% do total, em 4,5% dos projetos, e os projetos mais maduros tinham mais deles, em parte porque testam mais [@gruber2021, p. 5-7]. É um problema de poucos testes que atrapalha muitos dias.

O terceiro estudo acrescenta a gravidade. Quase todos os 96 casos eram alarme falso. Em dois, o teste **escondeu** um defeito que existia: uma biblioteca do projeto Apache lia uma variável estática antes de alguém a preencher, e outros testes a preenchiam por acaso. O defeito foi relatado em março de 2004 e resolvido em março de 2007 [@zhang2014, p. 388].

O que as equipes fizeram com esses testes diz muito. Em 38 casos houve conserto, e em 28 deles a solução foi **fixar a ordem** em um roteiro. Outros 49 ganharam um comentário avisando da dependência [@zhang2014, p. 387]. As duas saídas tornam a dependência explícita para quem lê e a mantêm no lugar. São razoáveis quando o estado partilhado é caro de recriar. Fora disso, adiam a conta.

Há ainda um limite de princípio. Determinar se um teste depende de outro, no caso geral que os autores definem, é um problema NP-completo [@zhang2014, p. 389]. Não há atalho conhecido que resolva todos os casos depressa. O caso comum, um que suja e um que sofre, é o que o sorteio de ordem pega.

**Em cadernos.** Pimentel e outros tentaram executar de novo cadernos Jupyter publicados no GitHub. De 863.878 tentativas, 24,11% terminaram sem erro e 4,03% deram o mesmo resultado [@pimentel2019, p. 1]. O estado escondido é uma das explicações: células executadas fora de ordem, editadas ou apagadas deixam na memória valores que o caderno já não mostra [@pimentel2019, p. 3]. Não é a única. Pacotes ausentes estão entre os erros mais frequentes. O número mede reprodutibilidade, e não o efeito isolado do estado.

**Em configuração.** Xu e outros analisaram um sistema comercial de armazenamento e seis servidores abertos. Encontraram 743 pontos em que uma configuração errada leva a uma reação ruim, e parte deles é silenciosa: o valor é ignorado ou alterado sem aviso [@xu2013, p. 1 e 8]. O título do artigo resume a posição: a culpa não é de quem configura. É a letra trocada do forno em escala de servidor.

## Mágica bem-sucedida existe, e tem preço conhecido
Seria cômodo concluir que tudo deve ir na chamada. A linguagem Scala oferece um contraexemplo com dados. Nela, um parâmetro pode ser marcado como implícito, e o compilador o preenche procurando um valor do tipo certo.

Křikava, Miller e Vitek analisaram 7.280 projetos: 98,2% usam o recurso, e perto de 27,2% das chamadas passam por ele [@krikava2019, p. 3]. A leitura desta aula é que a mágica pegou porque paga o que cobra: remove repetição, e o compilador recusa o programa quando não acha o valor. A resolução é escondida para os olhos e **verificada** pela ferramenta.

O preço também está documentado. Quando funciona, ninguém nota. Quando falha, a pessoa precisa entender de repente o código que o compilador acrescentou. Os autores citam um projeto que ficou cerca de mil vezes mais rápido ao descobrir uma conversão implícita que trocava coleções sem avisar [@krikava2019, p. 2 e 7].

Daí sai uma régua para mágica aceitável. São quatro perguntas, e a síntese é desta aula.

1. A regra é a mesma em todo o projeto, e está escrita?
2. Uma ferramenta mostra o que foi preenchido?
3. A falta aparece antes de o programa atender alguém?
4. Dá para trocar por uma versão explícita em um ponto, sem reescrever o resto?

`@app.get` de um framework web passa nas quatro. `globals()["preco_" + tipo]` falha em todas.

## O decorador que poupa três pessoas e trava a quarta
A régua das quatro perguntas julga a mágica. Ela não diz para **quem** aquilo é mágica. Quem escreveu enxerga através do atalho, e quem chegou ontem bate nele. A emissora, as pessoas e os números abaixo foram criados para a aula.

Em uma rádio, cada bloco da programação é uma função marcada com `@no_ar`. A marca reserva o estúdio, grava o registro e, se o bloco falhar, põe uma música no lugar. Betânia a escreveu depois de uma madrugada com quatro minutos de silêncio na transmissão. Em dois anos e 64 blocos, o silêncio não voltou. Três pessoas usam a marca sem pensar nela.

Gildo entrou em agosto. Betânia avisou a chefe, Otília, que o primeiro bloco dele sairia em dois dias. Saiu em nove, e errado: Gildo pediu 30 minutos, e foram ao ar 29. A marca desconta um minuto para os anúncios. Isso está em um manual de 40 páginas, na página 31.

"Está no manual", diz Betânia. "Vamos tirar essa mágica", escreve Gildo no canal do time.

### Passe a régua, e não a opinião
| Pergunta | `@no_ar` |
|---|---|
| A regra é a mesma em todo lugar, e está escrita? | sim, na página 31 |
| Uma ferramenta mostra o que foi preenchido? | não |
| A falta aparece antes de ir ao ar? | não, o bloco sai mais curto |
| Dá para trocar por uma versão explícita em um ponto? | sim |

São dois "não", e os dois caem sobre quem ainda não conhece a regra. Betânia tem razão em dizer que a marca protege a rádio. Gildo tem razão em dizer que ela mente sobre os minutos. O que cada um precisa ouvir do outro é justamente a metade que lhe falta.

Betânia teme voltar àquela madrugada. Se cada pessoa cuidar do próprio silêncio, alguém vai esquecer. Gildo teme parecer lento. Ele passou quatro dos nove dias tentando descobrir sozinho, porque a previsão de dois dias, dita em público, fez a pergunta parecer uma confissão.

### Por que quem sabe erra a previsão
Pamela Hinds pediu a especialistas, a usuários intermediários e a novatos que previssem quanto tempo novatos levariam em uma tarefa complexa. **Os que sabiam mais previram pior**, e resistiram às técnicas criadas para corrigir a subestimação. Os de nível intermediário talvez sejam os mais precisos [@hinds1999]. Lemos o resumo.

Jonathan Tullis e Brennen Feder encontraram algo parecido em outra tarefa. As mesmas pessoas estimaram quantas outras saberiam responder a perguntas de conhecimentos gerais, antes e depois de aprender as respostas. À medida que aprendiam, as estimativas pioravam. E a causa não parecia ser um peso exagerado dado à própria experiência: o que elas usavam como pista ficava menos informativo [@tullis2022]. Isso muda o conselho. Pedir a Betânia que "se ponha no lugar de Gildo" tende a render pouco, porque a pista que ela teria de usar já se apagou. Nenhum dos dois estudos olhou para programação, e essa aplicação é nossa.

### O que fica escondido e o que sobe para a chamada
Tirar a marca agradaria a Gildo e exporia 64 blocos. Deixar como está agradaria aos três e cobraria nove dias de cada pessoa nova. A aula já deu o critério, na parte sobre contexto: o que serve para registrar e proteger pode ficar escondido, e o que **muda o resultado** vai para a chamada.

A marca continua cuidando do estúdio, do registro e da música. O desconto passa a aparecer: `@no_ar(minutos_de_anuncio=1)`. Um comando novo mostra a grade do dia com os minutos que irão ao ar.

Ninguém sai de graça. São 64 linhas para alterar, dois dias de Betânia, e três pessoas que vão ler, todos os dias, um número de que não precisavam. Betânia aceita que a marca dela tinha um defeito, em público. Gildo aceita que ela fica. Daqui em diante, quem prevê o prazo da próxima pessoa nova é Gildo, que ainda se lembra.

::: exercicio Relate o tropeço
Você é a pessoa nova e perdeu dias em uma mágica do projeto. Escreva a mensagem ao time em até seis frases, sem pedir desculpa por não saber e sem atacar quem escreveu.
:::
::: solucao
Uma versão: "Levei nove dias no primeiro bloco, e quatro foram para uma pergunta só: por que pedi 30 minutos e saíram 29? A marca desconta um minuto de anúncio, e isso não aparece na chamada nem na saída. Entendi que ela existe para não haver silêncio no ar, e essa parte eu manteria escondida. Proponho mostrar na chamada o que muda a duração. Posso fazer a alteração nos 64 blocos, com alguém revisando. Quem usa todo dia vê algum motivo para o número ficar escondido?"

**Correção, de 0 a 5.** Diz o custo com número e isola a causa (1). Reconhece o que a mágica protege (1). Pede uma mudança do tamanho do problema, e não a retirada de tudo (1). Assume parte do trabalho (1). Pergunta a quem conhece a história, de um modo que admite resposta contrária (1). "Isto é confuso" vale zero: descreve quem lê, e não o código.
:::

**Um degrau acima.** Uma principal mede uma ferramenta interna por duas contas: o que ela evita e quanto custa a próxima pessoa. Otília só tinha a primeira. Ela celebrou dois anos sem silêncio e, no mesmo embalo, cortou a semana de acolhida, porque "a ferramenta já faz tudo". Os nove dias de Gildo são, em parte, essa semana cobrada depois.

## Reflexão e anotações: o que se perde e o que se ganha
**Reflexão** é o programa examinar e chamar a si mesmo por nomes montados na hora, como o `globals()["preco_" + tipo]` do desafio. Landman, Serebrenik e Vinju analisaram o uso em projetos Java abertos. Em 78% deles havia ao menos um uso das partes que as ferramentas de análise não conseguem resolver com certeza [@landman2017, p. 7]. O efeito não fica no ponto de uso. Uma única chamada dinâmica pode, em princípio, alcançar qualquer método do sistema, e isso borra o mapa de chamadas inteiro [@landman2017, p. 2]. É o mesmo motivo por que a busca por `preco_meia` não achava nada.

**Anotações** ficam no meio do caminho: a marca está à vista, e o comportamento, não. Yu e outros estudaram 1.094 projetos Java. Quase três quartos dos valores escritos em anotações, 73,71%, eram textos, que o compilador não confere. Entre as anotações removidas, 24,5% estavam erradas, com destaque para as de injeção de dependência e de mapeamento de dados. E, contra a intuição, código anotado tendia a ter **menos** defeitos, em uma relação pequena [@yu2021, p. 2]. Também eram as pessoas que mais conheciam o arquivo que mais anotavam, então parte do efeito pode vir de quem escreve.

E a leitura? Guerra e outros, em um grupo com várias universidades brasileiras, mostraram a 332 pessoas 15 pares de trechos equivalentes, com e sem anotação. Não houve consenso em nenhuma das cinco categorias de uso, nem quando se separou por experiência. Cerca de metade tinha preferência firme, por um lado ou pelo outro [@guerra2024, p. 1-3 e 22-23]. O estudo mede o que as pessoas acham mais legível, e não quanto tempo levam nem quanto erram.

Juntando os três, a discussão "decorador é feio" não se resolve com gosto. Pergunte o que a ferramenta ainda enxerga. Uma anotação com valor tipado continua verificável. Uma com texto livre virou reflexão com outro nome.

## A injeção de dependência foi medida, e o ganho é modesto
O argumento comum diz que injetar reduz o acoplamento. Razina e Janzen compararam 20 pares de projetos abertos parecidos, um com injeção e outro sem. Não acharam correlação com acoplamento nem com coesão, e notaram só uma tendência de acoplamento menor nos projetos com 10% ou mais de injeção [@razina2007].

Sun e outros voltaram à questão com 18 projetos e uma ferramenta própria. No subconjunto em que controlaram o tamanho, o acoplamento **subiu** com a proporção de injeção. A explicação deles é que a medida tradicional não distingue quem cria a dependência de quem a recebe [@sun2022, p. 7-10]. Eles propõem outra, que desconta as dependências injetadas. Repare no risco: uma medida que subtrai a injeção vai melhorar quando há mais injeção, por construção. Esta crítica é da aula.

O que sobra em favor da injeção não é o acoplamento. É o que o exemplo do caixa mostrou: a falta aparece na montagem, e a assinatura conta do que o objeto precisa. O custo está no catálogo de Laigner, logo abaixo, e na dificuldade de depurar que Fowler apontou.

## Dois incidentes em que o implícito custou caro
**Um sinal com dois significados.** Em 1º de agosto de 2012, a corretora Knight Capital perdeu mais de 460 milhões de dólares em cerca de 45 minutos. A ordem do órgão regulador dos Estados Unidos conta o mecanismo. O programa novo **reaproveitou** um sinalizador que antes ligava uma função antiga, abandonada anos antes e ainda presente no código. A instalação pulou um dos oito servidores. Nele, o mesmo sinalizador, com o mesmo valor, ligou a função velha [@sec2013, p. 5-6].

Leia com a definição do começo. O pedido era o mesmo. O resultado dependia de uma entrada que ninguém via: a versão instalada naquela máquina. A tentativa de conserto retirou o código novo dos outros sete servidores, e a função antiga passou a rodar em todos [@sec2013, p. 8]. O relatório aponta ainda a falta de uma segunda pessoa na revisão e de um freio automático. O sinalizador não foi a única causa.

**Uma consulta que contava com o que não dizia.** Em 18 de novembro de 2025, boa parte do tráfego que passa pela Cloudflare falhou por cerca de três horas. Uma consulta listava as colunas de uma tabela sem dizer em qual banco de dados. Funcionava porque a conta só enxergava um. Uma mudança de permissões tornou visível um segundo, a lista veio com linhas repetidas, e o arquivo de configuração gerado passou do limite de 200 itens que o programa aceitava [@cloudflare2025]. A consulta tinha uma entrada escondida, a permissão de quem a executava. Ironia do caso: a mudança existia para tornar **explícito** um acesso que era implícito.

Os números gerais apontam para o mesmo lado. Em 546 erros de configuração reais, entre 70,0% e 85,5% eram valores de parâmetro, e de 12,2% a 29,7% desses vinham de valores que não combinavam entre si. Mensagens que apontavam o erro encurtavam o diagnóstico de 3 a 13 vezes em relação a mensagens ambíguas [@yin2011, p. 1-2]. No Facebook, 16% dos incidentes graves de um trimestre tinham relação com configuração, e em 22% desses a configuração estava **certa**: ela expôs um defeito do código [@tang2015, p. 12].

Uma defesa barata é fazer a configuração dizer de onde veio cada valor e recusar nome desconhecido.

```python rodar
camadas = [
    ("linha de comando", {}),
    ("ambiente", {"graus": "240"}),
    ("arquivo", {"graus": "180", "grau_minimo": "100"}),
    ("padrão", {"graus": "160", "minutos": "40"}),
]
CONHECIDOS = {"graus", "minutos"}


def montar(camadas):
    final, avisos = {}, []
    for origem, valores in camadas:
        for nome, valor in valores.items():
            if nome not in CONHECIDOS:
                avisos.append(f"{nome} em {origem}: nome desconhecido")
            elif nome not in final:
                final[nome] = (valor, origem)
    return final, avisos


final, avisos = montar(camadas)
for nome, (valor, origem) in final.items():
    print(f"{nome} = {valor} ({origem})")
print(avisos)
```

A temperatura 240 veio do ambiente e venceu o arquivo. Sem a origem na tela, alguém passaria a tarde editando o arquivo. A letra trocada em `grau_minimo` virou aviso, em vez de silêncio.

## Excesso de explicitude também quebra
**A corrente de parâmetros.** Um valor atravessa cinco funções que não o usam, para chegar à sexta. Cada uma ganhou uma dependência que não é dela. O sintoma aparece quando o valor muda de tipo e seis assinaturas mudam. A saída é montar perto da entrada do programa um objeto que já tem o valor e entregar o objeto. A aula [aula:inverter] mostra como esse objeto é pedido por contrato.

**A assinatura de quinze argumentos.** Tudo está visível, e ninguém consegue ler. Se os argumentos andam sempre juntos, formam um conceito que merece nome.

**Injeção mal feita.** Laigner e outros, da PUC-Rio, catalogaram doze maneiras de errar com injeção de dependência. Entre elas: pedir pela injeção algo que nunca é usado, entregar dependências demais a uma classe e chamar o contêiner diretamente, o que devolve o localizador pela porta dos fundos [@laigner2022, p. 10]. Ao menos nove dos doze apareceram com frequência nos projetos analisados [@laigner2022]. Usar um framework de injeção não torna o código explícito.

**O objeto-contexto que carrega tudo.** `def cobrar(ctx)` tem um parâmetro, e a assinatura não conta nada. É um global com outro nome. Peça o que usa: `cobrar(banco, valor)`.

## Duas defesas contra a letra trocada, e o que cada uma não vê
O conserto da primeira passada foi `slots=True`, que recusa o atributo desconhecido na hora. O verificador de tipos faz o mesmo sem rodar. Quanto isso rende? Khan e outros acrescentaram anotações a código de 210 projetos Python e verificaram se o `mypy` teria acusado defeitos que chegaram a ser relatados: 15% deles poderiam ter sido evitados [@khan2022]. É um ganho real, e deixa 85% para outras defesas.

Nenhuma das duas acusa o global que muda. `config["graus"]` tem tipo certo, nome certo e valor errado. Para esse caso, a defesa é tirar o valor do global ou impedir que mude.

# agora
## Exercícios, do básico ao de qualificação
::: exercicio Classifique a entrada
Diga o grau de visibilidade de cada dependência e se ela é entrada escondida pela definição: (a) `def frete(peso, tarifa=12)`; (b) `IMPOSTO = 0.1`, lido por `def total(v)` e nunca alterado; (c) `os.environ["TARIFA"]`, lido dentro da função.
::: solucao
(a) Na assinatura. Não é escondida: o padrão é fixo e imutável, e o resultado só depende dos argumentos. Quem lê só a chamada `frete(3)` ainda não vê a tarifa; por isso o segundo grau existe. (b) Por busca, no corpo. Não é escondida enquanto o valor não muda, porque só há um estado possível. (c) Por busca. É escondida: o mesmo argumento dá resultados diferentes em máquinas diferentes. Leia a variável uma vez, na entrada do programa, e passe o valor.
:::
:::

::: exercicio Conserte o relógio
`def vencido(boleto): return boleto["dia"] < date.today()` falha no teste à meia-noite. Reescreva para que o teste não dependa do dia e diga quem passa a chamar o relógio.
::: solucao
`def vencido(boleto, hoje): return boleto["dia"] < hoje`. A borda do programa chama `date.today()` uma vez e entrega o valor. Há um ganho a mais: um relatório que percorre mil boletos usa o mesmo dia para todos, mesmo que comece às 23h59.
:::
:::

::: exercicio Quantas execuções?
Um projeto tem um teste que suja o estado, três que limpam e uma vítima. Quantas execuções em ordem sorteada são necessárias para que a chance de não ver a falha fique abaixo de 1%?
::: solucao
$p = 1/(3+2) = 0{,}2$. Queremos $(0{,}8)^r < 0{,}01$, isto é, $r > \ln 0{,}01 / \ln 0{,}8 \approx 20{,}6$. São 21 execuções. Note que os testes que limpam **escondem** o defeito: sem eles, sete seriam suficientes, porque $0{,}5^7 \approx 0{,}008$.
:::
:::

::: exercicio Vários que sujam
Generalize o teorema: $m$ testes que sujam, $k$ que limpam e uma vítima.
::: solucao
Olhe para a ordem relativa dos $m+k+1$ testes. Se a vítima vem primeiro, o que tem chance $1/(m+k+1)$, ela passa. Senão, o teste imediatamente antes dela é, por simetria, qualquer um dos $m+k$ com a mesma chance, e ela falha se for um dos $m$. Então
$$ p = \frac{m+k}{m+k+1}\cdot\frac{m}{m+k} = \frac{m}{m+k+1}. $$
Com $m = 1$, recupera-se $1/(k+2)$. Com $k = 0$ e $m$ grande, $p$ se aproxima de 1: quase toda ordem falha, e a equipe conclui que a vítima "está quebrada", quando o problema está nos outros.
:::
:::

::: exercicio Nível de qualificação: composição
Sejam $f$ e $h$ funções que podem ler e escrever o estado. (a) Mostre que, se as duas são explícitas no resultado e nenhuma altera o estado, a composição $h(f(a))$ é explícita e as duas chamadas podem ser guardadas em cache. (b) Dê um exemplo em que as duas são explícitas no resultado, uma altera o estado, e trocar a ordem de duas chamadas muda o resultado do **programa**. (c) O que isso diz sobre a definição?
::: solucao
(a) Existem $g_f$ e $g_h$ com $f(a,s) = g_f(a)$ e $h(b,s) = g_h(b)$. A composição vale $g_h(g_f(a))$, que não menciona $s$. Pelo teorema do cache, cada uma pode ser guardada, e a composição também.

(b) Seja `f(a)` a função que devolve sempre `a` e, antes, põe o forno a 240. Seja `h(b)` a que devolve sempre `b`. As duas são explícitas no resultado. O programa chama `f` e `assar_magico`, em ordens diferentes. `assar_magico` vê 240 em uma ordem e 180 na outra. O resultado de `f` nunca mudou; o do programa, sim.

(c) A explicitude do resultado protege **quem chama a função**. A ausência de escrita protege **todos os outros**. Uma assinatura completa contaria as duas coisas: do que o resultado depende e o que é alterado. A assinatura de Python não tem lugar para a segunda. A documentação da função precisa dizê-la.
:::
:::

## Um roteiro de pesquisa pequeno
**Pergunta:** no seu projeto, quantos testes dependem da ordem, e quanto tempo faz que isso existe?

1. Rode a suíte 20 vezes com ordem sorteada, guardando a semente de cada uma. Rode também 20 vezes na ordem original.
2. Separe os testes que falham só com ordem sorteada.
3. Para cada um, corte a lista de testes anteriores pela metade, repetidas vezes, até achar o que suja.
4. Classifique o estado partilhado: variável de módulo, cache, arquivo, banco, variável de ambiente.
5. No histórico, ache o dia em que o segundo dos dois testes entrou. A diferença até hoje é o tempo em que o defeito dormiu.

A ameaça principal: 20 execuções podem perder uma vítima protegida por muitos testes que limpam. Com $k = 8$, a chance de não ver é $0{,}9^{20} \approx 12\%$. Escreva esse número no relatório.

# lembrar
## O que ainda se discute
**A linguagem deveria obrigar?** Em Koka, o compilador deduz e confere os efeitos [@leijen2014]. Python deixa a decisão com a equipe. O argumento a favor da obrigação é o teorema do cache: a ferramenta passa a poder confiar na assinatura. O argumento contra aparece nos dados de Scala: quando a linguagem oferece um modo de omitir, quase todo projeto o usa [@krikava2019, p. 3]. Escrever tudo cansa, e o cansaço é um custo de verdade.

**Mágica para quem?** Um decorador é transparente para quem usa o framework todo dia e opaco para quem chegou ontem. O custo de procura depende da pessoa. A escada de visibilidade desta aula mede o que o **código** mostra, e não o que a pessoa já sabe. O estudo com 332 pessoas sobre anotações achou preferências firmes e opostas [@guerra2024], o que combina com essa leitura. Não encontramos, nesta busca, um estudo que meça o tempo de compreensão variando só o grau de visibilidade.

::: aberto Quanto custa, em tempo de leitura, cada degrau da escada?
*Pergunta:* achar de que um resultado depende demora quanto a mais em cada grau? *Método:* a mesma função em quatro versões, sorteadas entre participantes, com a tarefa de prever a saída depois de uma mudança. *Dado:* tempo e acerto. *Ameaça:* em programas de uma página, a busca custa quase nada, e o efeito real aparece em projetos grandes; o experimento precisa de código com dezenas de arquivos.
:::

::: aberto Que sinais do teste avisam que ele vai depender da ordem?
Iraneide Lima, em dissertação na Universidade Federal do Ceará, partiu de 82 projetos Java com testes instáveis para investigar se maus hábitos no código do teste influenciam a instabilidade, e registra que há poucos estudos sobre essa relação [@lima2024]. *Pergunta:* em Python, uma lista de nomes escondidos como a do nosso programa prevê quais testes dependem da ordem? *Método:* calcular a lista para cada teste e compará-la com o resultado do sorteio de ordem. *Ameaça:* o programa não vê o que as funções chamadas leem, e isso esconde justamente os casos mais difíceis.
:::

## O que faria esta aula mudar de ideia
- Uma medida, em projetos grandes, em que código com menos entradas escondidas não é nem mais rápido de modificar nem menos sujeito a testes instáveis. Sobraria só o argumento do cache e da repetição.
- Uma ferramenta que mostrasse no editor, ao lado de cada chamada, tudo o que ela lê e altera. O grau "por busca" passaria a valer quase tanto quanto "na chamada", e o parâmetro perderia parte da razão de existir.

Para o trabalho de amanhã, uma ordem de prioridade. Primeiro, tire do global o que **muda**. Depois, leia configuração, relógio e sorteio uma vez, na entrada. Só então se preocupe com as constantes. Elas quase nunca são o problema.
