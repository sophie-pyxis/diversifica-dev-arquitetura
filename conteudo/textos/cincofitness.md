# ideia
## Uma verificação é um instrumento, e instrumento tem erro
A primeira passada tratou cada regra como uma comparação que dá verdadeiro ou falso. A comparação é a parte menor. Antes dela, alguém escolheu o que medir, onde, quando e com que limite. Depois dela, alguém precisa agir. Quando uma regra engana a equipe, o defeito quase nunca está no sinal de menor ou igual.

::: definicao Verificação, nesta aula
Uma **verificação** é um conjunto de quatro peças:
1. uma **coleta** $m$, que olha para o sistema e devolve um valor ou admite que não conseguiu olhar;
2. um **critério** $c$, que transforma o valor em *passa* ou *falha*;
3. um **alcance** $A$, a parte do sistema e o período sobre os quais o resultado pode falar;
4. uma **resposta** $r$, o que acontece em cada resultado, com o nome de quem responde.

O resultado tem três valores possíveis: **passa**, **falha** e **sem medida**.
:::

A definição é da aula. O terceiro valor é o que mais falta nas verificações que as equipes escrevem. Sem ele, "não olhei" e "olhei e está tudo certo" chegam ao painel com a mesma cor.

O que é uma *fitness function*, de onde veio o nome e por que uma regra de arquitetura merece virar teste estão em [aula:fitness]. Os tipos, por escopo e por momento, estão em [aula:tiposfitness]. Aqui o trabalho é outro: abrir cinco verificações concretas, rodá-las na sua máquina e achar o ponto em que cada uma mente.

## Cinco comunidades chegaram à mesma ideia sem se ler
As cinco regras do hemocentro parecem uma lista feita em uma tarde. Cada uma tem décadas de pesquisa, e quase nunca pelas mesmas pessoas.

**Camada.** Gail Murphy, David Notkin e Kevin Sullivan propuseram, nos anos 1990, comparar o mapa que a equipe tem na cabeça com as ligações que existem no código. Eles chamaram o resultado de modelo de reflexão [@murphy2001]. A comparação dá dois tipos de surpresa. **Divergência** é a ligação que existe e o plano não previa. **Ausência** é a ligação que o plano exige e o código não tem [@miranda2016, p. 4]. A regra "o domínio não importa o banco" só procura o primeiro tipo. Leonardo Passos, Ricardo Terra, Marco Tulio Valente e colegas brasileiros compararam em 2010 três técnicas para escrever essas regras: matrizes de dependência, linguagens de consulta ao código e modelos de reflexão [@passos2010].

**Tempo.** Quem mede desempenho aprendeu cedo que o mesmo programa dá números diferentes a cada execução. Andy Georges, Dries Buytaert e Lieven Eeckhout revisaram em 2007 as formas de avaliar programas em Java e mostraram que os métodos em uso podiam levar a conclusões erradas, porque a análise dos dados não tinha rigor estatístico [@georges2007].

**Custo.** É a mais nova. Daniel Feitosa e colegas procuraram sinais de preocupação com custo em repositórios públicos de infraestrutura escrita como código. De 152.735 repositórios, 2.010 traziam algum, e a equipe analisou 538 alterações e 208 tarefas [@feitosa2023, p. 1]. Perto de 70% das alterações analisadas registravam uma ação concreta para economizar [@feitosa2023, p. 7]. O próprio texto avisa que a pequena parcela de repositórios pode indicar que pouca gente se interessa pelo assunto, e que isso é especulação.

**Segurança.** O catálogo de controles do NIST, o instituto de padrões dos Estados Unidos, pede que o tráfego seja negado por padrão e liberado por exceção [@nist80053, controle SC-7(5)]. É uma regra sobre a forma da regra, e volta logo abaixo.

**Dado.** Sebastian Schelter e colegas, na Amazon, descreveram em 2018 um sistema em que se escrevem "testes de unidade" para dados: a pessoa declara como o dado deve ser, e o sistema calcula as medidas [@schelter2018, p. 1782]. No mesmo período, Eric Breck e colegas descreveram no Google um sistema parecido para os dados que alimentam modelos [@breck2019, p. 1].

As cinco comunidades chegaram ao mesmo incômodo: **o alarme falso**. Nenhuma delas começou preocupada com ele. Todas terminaram.

## O que as pessoas escrevem quando podem escrever qualquer regra
João Brunet fez a pergunta diretamente. Na tese de doutorado defendida na Universidade Federal de Campina Grande, ele reuniu 880 regras de arquitetura de três sistemas: a plataforma Eclipse, com 838, um sistema de arquivos distribuído, com 18, e um sistema de inquéritos da Polícia Federal brasileira, com 24 [@brunet2014, p. 58].

Três achados mudam o jeito de pensar a regra de camada.

O primeiro: **"não importar" é só uma das formas**. No Eclipse, 68% das regras falavam de herança: esta classe não pode ser estendida, esta interface não pode ser implementada. Usar podia; estender, não [@brunet2014, p. 59]. Uma verificação que só conhece o verbo "importar" não consegue nem expressar o que aquelas equipes queriam proteger.

O segundo: **a maior parte das violações encontradas não importava**. Entre 64% e 99% das violações, conforme o sistema e a versão, eram exceções aceitas ou nunca foram tratadas [@brunet2014, p. 64]. No sistema de arquivos, 53 das 101 exceções vinham de uma única classe, a que registra eventos, que precisava de acesso especial [@brunet2014, p. 65]. A regra estava escrita larga demais.

O terceiro: perguntados sobre o motivo de escrever código que viola a regra, os desenvolvedores citaram a facilidade 68 vezes, em 137 respostas; o desconhecimento da regra, 25; o prazo, 23 [@brunet2014, p. 67]. Se a causa principal é a facilidade, avisar tem efeito limitado. O caminho certo precisa ficar mais curto do que o errado.

::: limite O que esse estudo permite dizer
São três sistemas em Java, um deles muito maior do que os outros. As respostas vieram de quem aceitou conversar. Os percentuais descrevem aqueles projetos, e não a sua equipe. O que se transporta é a pergunta: das violações que a sua regra acha, quantas alguém corrigiu?
:::

## Proibir uma lista ou permitir uma lista
Há dois jeitos de escrever a mesma intenção.

- **Lista do que é proibido:** "o domínio não importa `sqlite3`".
- **Lista do que é permitido:** "o domínio importa `datetime`, `math` e nada mais".

As duas dão o mesmo resultado hoje. A diferença aparece no dia em que surge algo que ninguém previu. Alguém instala outra biblioteca de banco. A primeira regra passa, porque o nome novo não está nela. A segunda falha, e pede uma conversa.

Em termos formais, seja $U$ tudo o que pode ser importado e $P \subset U$ o que alguém já classificou. A lista de proibidos aceita todo o resto, $U \setminus P$. A lista de permitidos recusa todo o resto. **O que muda é a resposta para o desconhecido.** Na segurança, a resposta recomendada é recusar: negar por padrão, liberar por exceção [@nist80053, controle SC-7(5)].

No estudo de Campina Grande, a forma mais comum foi a de proibir. As duas equipes menores usaram também "só pode depender de", porque era mais fácil descrever as poucas ligações permitidas do que todas as proibidas [@brunet2014, p. 59]. É uma boa regra de bolso, e é delas: **escreva a lista mais curta**. A aula acrescenta uma condição. Se o erro do desconhecido for caro, escreva a lista de permitidos mesmo que ela seja a mais longa.

## As cinco lado a lado
| Regra | O que a coleta olha | O que ela não vê | Quando roda |
|---|---|---|---|
| Camada | O texto do código | Nomes montados durante a execução; duas partes ligadas pela mesma tabela | A cada mudança |
| Tempo | Uma amostra de pedidos | Os pedidos fora da amostra; a máquina de verdade | A cada mudança, por contagem; em ambiente estável, por relógio |
| Custo | A conta do mês ou o plano da infraestrutura | O volume que ainda não chegou | No plano e no fechamento |
| Segurança | O que foi declarado na configuração | O que alguém abriu à mão, fora da configuração | A cada mudança e por varredura diária |
| Dado | O catálogo e o conteúdo das tabelas | Se o dado é verdadeiro no mundo | A cada carga |

A terceira coluna é a mais importante da tabela. O resto da aula é sobre ela.

# imagine
## A cozinha enxerga; o programa recebe um relatório
A comparação com a cozinha da escola acerta em um ponto: poucas verificações, combinadas antes, com uma que para tudo. Ela engana em outro. Quem confere a geladeira está na frente da geladeira. Se o termômetro sumiu, a pessoa percebe. O programa só conhece o que a coleta entregou. Se a coleta não entregou nada, ele compara nada com o limite e, muitas vezes, aprova.

A cozinha também sugere que conferir melhora o resultado. A medicina testou essa ideia em grande escala, e a resposta foi incômoda. Em 2009, oito hospitais de oito cidades adotaram uma lista de 19 itens antes, durante e depois das cirurgias. As mortes caíram de 1,5% para 0,8%, e as complicações, de 11,0% para 7,0% [@haynes2009]. Quando a província canadense de Ontário incentivou a adoção em todos os hospitais, 101 deles somaram mais de 215 mil procedimentos em dois períodos de três meses. O risco de morte passou de 0,71% para 0,65%, e a diferença não foi estatisticamente significativa. O das complicações, também não [@urbach2014].

Os dois estudos comparam antes e depois, e nenhum prova sozinho uma causa. Lemos os resumos, e não os artigos inteiros. A lição que a aula tira é modesta: **a mesma lista, adotada por quem a escolheu e adotada por ordem geral, pode não ser a mesma lista**. O papel marcado é a parte visível. O que se queria era a conversa que ele provoca.

Para as suas cinco regras, a pergunta é parecida. Quando uma falha, alguém conversa, ou alguém procura o jeito mais curto de ela voltar a passar?

# preveja
## Três previsões que quase todo mundo erra
A primeira passada perguntou quantas regras falham. Estas três perguntas são mais traiçoeiras. Responda antes de ler.

**1. O sistema não mudou. A regra de custo pode voltar a passar?** Pode. Os 410 do mês têm uma parte que não depende do movimento. Suponha 250 fixos e 0,005 por doação: $250 + 0{,}005 \times 32\,000 = 410$. Com 36 mil doações, o custo por doação cai para 0,0119, abaixo do limite. Ninguém consertou nada. A regra mediu o movimento do mês.

**2. A regra de tempo olhou 20 medidas e passou. Quão ruim o serviço ainda pode ser?** Bastante. Se 10% dos pedidos forem lentos, o dobro do tolerado, a regra das 20 medidas ainda passa 39% das vezes. A conta está na próxima parte.

**3. A pasta `dominio` mudou de nome. O que a regra de camada responde?** Passa. Ela procura `sqlite3` em uma lista que agora está vazia, não encontra, e fica satisfeita. A verificação morreu, e o painel continua verde.

## Por que a intuição falha aqui
As três perguntas exploram o mesmo costume: ler *passa* como uma afirmação sobre o sistema. *Passa* é uma afirmação sobre a **coleta**. Entre as duas existe uma inferência, e ela tem premissas: a amostra é grande o bastante, a coleta olhou para o lugar certo, o que mudou foi o que se queria medir.

Um segundo costume atrapalha: achar que a regra que **falha** erra para o lado seguro. No hemocentro, a regra de custo falhou com o sistema saudável. Se isso se repetir a cada férias escolares, quando as doações caem, a equipe aprende que a falha não quer dizer nada. No dia em que quiser dizer, ninguém olha.

## A lei dos pequenos números
A segunda pergunta tem um capítulo próprio na psicologia. Em 1971, Amos Tversky e Daniel Kahneman perguntaram a psicólogos profissionais, gente com formação em estatística, sobre decisões de pesquisa. As respostas mostraram uma crença exagerada em que um resultado obtido uma vez se repetiria. Os autores deram ao costume um nome irônico: a crença na lei dos pequenos números, a de que uma amostra qualquer se parece com o todo em tudo o que importa [@tversky1971].

A regra das 20 medidas é essa crença transformada em código. O percentil 95 calculado com 20 valores **parece** uma propriedade do serviço, porque tem nome de propriedade. É o segundo pior valor de um punhado. Rode de novo e será outro. Quem estuda estatística também cai, e por isso a defesa não é prestar mais atenção: é escrever a conta ao lado do limite.

A mesma crença explica um hábito de equipe. A regra passou nas cinco entregas da semana, e alguém conclui que ela pode ser retirada. Cinco entregas boas dizem pouco sobre um defeito que aparece em uma de cada cem.

## Um aviso útil a cada cem

A equipe de desempenho do MongoDB viveu esse aprendizado e publicou os números. O sistema antigo avisava quando um resultado mudava mais de 10%. Em cinco meses, ele gerou 2.393 avisos. Uma pessoa os reduziu a 160. Desses, 24 eram úteis [@daly2020, p. 7]. É um aviso útil a cada cem. Os mesmos autores contam que o sistema era barulhento, doloroso e, ainda assim, melhor do que olhar gráficos a olho nu [@daly2020, p. 2]. As duas coisas são verdade ao mesmo tempo.

# rodar
As cinco verificações abaixo rodam na sua máquina, sem rede e sem nuvem. Cada uma tem três partes: o programa, o que ele prova e o que ele não vê. Os sistemas são miniaturas inventadas. O método é o mesmo para os grandes.

**Antes de rodar, crie uma pasta vazia só para esta aula** e rode tudo de dentro dela. Os dois primeiros programas gravam arquivos na pasta em que estão: `dominio/`, `util/`, `web/` e `regra_nova.py`. Dentro do repositório da equipe, eles se misturariam ao código de verdade e poderiam até acionar as verificações do projeto. No fim, apague a pasta.

## Camada: siga o caminho, e não a ligação direta
A regra da primeira passada pergunta se o domínio importa `sqlite3`. O programa monta cinco arquivos, lê o texto de cada um com o módulo `ast` e faz duas perguntas: a ligação é direta? Existe algum **caminho**?

```python rodar
import ast
from pathlib import Path

arquivos = {
    "dominio/doacao.py": "from util.datas import hoje\n",
    "dominio/triagem.py": "import math\n",
    "util/datas.py": "import datetime\nfrom util import cache\n",
    "util/cache.py": "import sqlite3\n",
    "web/tela.py": "import sqlite3\nimport dominio.doacao\n",
}
for nome, texto in arquivos.items():
    Path(nome).parent.mkdir(exist_ok=True)
    Path(nome).write_text(texto)


def importados(texto):
    for no in ast.walk(ast.parse(texto)):
        if isinstance(no, ast.Import):
            yield from (a.name for a in no.names)
        elif isinstance(no, ast.ImportFrom) and not no.level:
            yield no.module
            yield from (f"{no.module}.{a.name}" for a in no.names)


def grafo(raizes):
    g = {}
    for raiz in raizes:
        for p in sorted(Path(raiz).rglob("*.py")):
            modulo = ".".join(p.with_suffix("").parts)
            g[modulo] = sorted(set(importados(p.read_text())))
    return g


def caminho(g, inicio, alvo):
    fila, vistos = [[inicio]], {inicio}
    while fila:
        c = fila.pop(0)
        for prox in g.get(c[-1], []):
            if prox == alvo:
                return c + [prox]
            if prox not in vistos:
                vistos.add(prox)
                fila.append(c + [prox])


def regra():
    g = grafo(["dominio", "util", "web"])
    for m in g:
        if m.startswith("dominio"):
            print(m)
            print(
                "  direto:",
                "falha" if "sqlite3" in g[m] else "passa",
            )
            c = caminho(g, m, "sqlite3")
            print("  caminho:", " > ".join(c) if c else "nenhum")


regra()
```

Os arquivos do domínio passam na regra direta. `dominio.doacao` chega ao banco em três passos. Ninguém fez isso por mal. Alguém pôs uma memória temporária dentro do módulo de datas, e a memória usa um banco. Quem escreveu `doacao.py` só pediu a data de hoje.

```svg alt="Quatro caixas. Entre dominio e sqlite3 não há seta direta. Um caminho passa por util.datas e util.cache e chega a sqlite3" legenda="Leia pelas setas amarelas. A regra que olha só a ligação direta encontra o espaço vazio de cima e passa. A dependência existe pelo caminho de baixo."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><rect x="14" y="20" width="150" height="52" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="89" y="51" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">dominio</text><rect x="236" y="20" width="150" height="52" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="311" y="51" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">sqlite3</text><rect x="14" y="150" width="150" height="52" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="89" y="181" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">util.datas</text><rect x="236" y="150" width="150" height="52" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="311" y="181" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">util.cache</text><path d="M164 46H226" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="34" font-size="15" text-anchor="middle" fill="#a9b7c6">vazio</text><path d="M89 72V140M164 176H226M311 150V82" stroke="#facc15" stroke-width="3" fill="none"/><path d="M89 149l-7 -12h14zM235 176l-12 -7v14zM311 73l-7 12h14z" fill="#facc15"/><text x="200" y="114" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">a dependência dá a volta</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3.6s" repeatCount="indefinite" path="M89 72V176H311V76"/></circle></svg>
```

**O que ela prova.** Que, no texto lido, não há sequência de `import` do domínio até o alvo. É mais do que a regra direta oferece, e é o comportamento padrão de ferramentas prontas. O contrato `forbidden` da ferramenta Import Linter, para Python, conta também as ligações indiretas, a não ser que a pessoa peça o contrário [@importlinter]. O mesmo contrato, no arquivo de configuração do projeto, fica assim (trecho para leitura, não executado aqui):

```toml
[tool.importlinter]
root_packages = ["dominio", "util", "web"]
include_external_packages = true

[[tool.importlinter.contracts]]
name = "O domínio não chega ao banco"
type = "forbidden"
source_modules = ["dominio"]
forbidden_modules = ["sqlite3"]
```

**O que ela não vê.** O texto não conta tudo o que acontece. O próximo programa monta o nome do módulo durante a execução.

```python rodar
import ast
import subprocess
import sys
from pathlib import Path

Path("regra_nova.py").write_text(
    "from importlib import import_module\nbanco = import_module('sqlite' + '3')\n"
)

texto = Path("regra_nova.py").read_text()
nomes = [
    no.module if isinstance(no, ast.ImportFrom) else no.names[0].name
    for no in ast.walk(ast.parse(texto))
    if isinstance(no, (ast.Import, ast.ImportFrom))
]
print("lendo o texto:", nomes)

teste = "import sys, regra_nova; print('sqlite3' in sys.modules)"
saida = subprocess.run([sys.executable, "-c", teste], capture_output=True, text=True)
print("executando: carregou sqlite3?", saida.stdout.strip())
```

A leitura do texto encontra `importlib` e nada suspeito. A execução carrega o banco. As duas verificações discordam, e as duas estão certas sobre o que olharam.

Isso não é defeito do nosso exemplo pequeno. Um grupo de dez pesquisadores de análise de programas escreveu, em 2015, que não conhecia uma única ferramenta realista de análise de programas inteiros que não fizesse escolhas desse tipo de propósito. Eles pediram à comunidade que dissesse com clareza o que cada ferramenta ignora [@livshits2015, p. 1 e 2 do manuscrito]. Leo Pruijt e colegas mediram a consequência em ferramentas que conferem arquitetura. Dez delas foram postas diante de um código de teste com 34 tipos de dependência. Em média, relataram 77% das dependências [@pruijt2016].

Em linguagens dinâmicas, a perda tem outra forma. Sergio Miranda e colegas construíram na Universidade Federal de Minas Gerais uma ferramenta para Ruby que deduz tipos a partir do texto. Aplicada a três sistemas reais, achou 48 violações que os arquitetos não conheciam [@miranda2016, p. 2]. Um deles descobriu que funções ligadas a uma rede social já extinta, que ele julgava removidas, continuavam no código [@miranda2016, p. 18].

## Tempo: vinte medidas dizem pouco
A regra da primeira passada ordena 20 tempos e exige que o 19º fique em até 1.000 ms. Escrita de outro jeito: **no máximo 1 das 20 medidas pode ser lenta**. Nessa forma, ela vira um problema antigo da indústria.

Uma fábrica recebe um lote de parafusos e não tem como medir todos. Mede $n$ e recusa o lote se achar mais de $c$ defeituosos. O par $(n, c)$ se chama plano de amostragem. A curva que mostra a chance de aceitar o lote, conforme a proporção real de defeitos, é a principal ferramenta para saber quanto o plano vale [@nistsematech, seção 6.2.2]. A nossa regra é o plano $(20, 1)$. O programa desenha a curva em números.

```python rodar
from math import comb


def passa(n, aceita, lentos):
    """Chance de haver no máximo `aceita` pedidos lentos em n."""
    return sum(comb(n, k) * lentos**k * (1 - lentos) ** (n - k) for k in range(aceita + 1))


def severa(n):
    """Tolera o máximo sem aceitar 5% de lentos à toa."""
    c = 0
    while passa(n, c + 1, 0.05) <= 0.05:
        c += 1
    return c


print("medidas  tolera |    2%     5%    10%  de lentos")
for n, c in [
    (20, 1),
    (59, severa(59)),
    (200, severa(200)),
    (2000, severa(2000)),
]:
    chances = [passa(n, c, q) for q in (0.02, 0.05, 0.10)]
    print(f"{n:7} {c:7} |", *(f"{x:6.1%}" for x in chances))
print("com 58 medidas e nenhuma lenta:", f"{passa(58, 0, 0.05):.2%}")
print("com 59:", f"{passa(59, 0, 0.05):.2%}")
```

Leia a primeira linha. O serviço com 2% de pedidos lentos é bom, e passa 94% das vezes. O serviço com 10% é ruim, e passa 39,2% das vezes. Se a regra roda uma vez por dia, um serviço duas vezes pior do que o combinado passa em dois de cada cinco dias.

A segunda linha conserta um lado e estraga o outro. Com 59 medidas e nenhuma lenta permitida, o serviço ruim quase não passa. O serviço bom passa 30,4% das vezes: em sete de cada dez execuções, ele será acusado sem motivo. Com 200 medidas, o bom ainda é barrado em mais de um terço das vezes. Só com 2.000 a regra separa bem os dois.

```svg alt="Duas curvas da chance de a regra passar conforme a proporção real de pedidos lentos. Com 20 medidas a queda é lenta: 39% em um serviço com 10% de lentos. Com 2.000, a queda é quase vertical antes de 5%" legenda="Na horizontal, como o serviço é de verdade. Na vertical, a chance de a regra aprovar. A área vermelha é o serviço que deveria falhar: ali a curva boa fica rente ao chão."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="166" y="36" width="220" height="170" fill="#3f2529" opacity=".55"/><path d="M56 30V206H388" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M56.0 36.0L60.4 36.1L64.8 36.5L69.2 37.1L73.6 37.9L78.0 38.9L82.4 40.0L86.8 41.4L91.2 42.8L95.6 44.4L100.0 46.2L104.4 48.0L108.8 50.0L113.2 52.0L117.6 54.2L122.0 56.4L126.4 58.6L130.8 61.0L135.2 63.4L139.6 65.8L144.0 68.2L148.4 70.7L152.8 73.3L157.2 75.8L161.6 78.3L166.0 80.9L170.4 83.5L174.8 86.0L179.2 88.6L183.6 91.2L188.0 93.7L192.4 96.3L196.8 98.8L201.2 101.3L205.6 103.8L210.0 106.2L214.4 108.7L218.8 111.1L223.2 113.5L227.6 115.8L232.0 118.1L236.4 120.4L240.8 122.7L245.2 124.9L249.6 127.1L254.0 129.2L258.4 131.3L262.8 133.4L267.2 135.4L271.6 137.4L276.0 139.4L280.4 141.3L284.8 143.2L289.2 145.0L293.6 146.8L298.0 148.6L302.4 150.3L306.8 152.0L311.2 153.7L315.6 155.3L320.0 156.9L324.4 158.4L328.8 159.9L333.2 161.3L337.6 162.8L342.0 164.2L346.4 165.5L350.8 166.8L355.2 168.1L359.6 169.4L364.0 170.6L368.4 171.7L372.8 172.9L377.2 174.0L381.6 175.1L386.0 176.2" stroke="#facc15" stroke-width="4" fill="none"/><path d="M56.0 36.0L58.2 36.0L60.4 36.0L62.6 36.0L64.8 36.0L67.0 36.0L69.2 36.0L71.4 36.0L73.6 36.0L75.8 36.0L78.0 36.0L80.2 36.0L82.4 36.0L84.6 36.0L86.8 36.0L89.0 36.0L91.2 36.0L93.4 36.0L95.6 36.0L97.8 36.0L100.0 36.0L102.2 36.0L104.4 36.0L106.6 36.0L108.8 36.0L111.0 36.0L113.2 36.0L115.4 36.0L117.6 36.0L119.8 36.1L122.0 36.3L124.2 36.7L126.4 37.4L128.6 38.9L130.8 41.3L133.0 45.1L135.2 50.6L137.4 58.3L139.6 68.1L141.8 80.1L144.0 93.7L146.2 108.5L148.4 123.6L150.6 138.4L152.8 152.2L155.0 164.5L157.2 174.9L159.4 183.4L161.6 190.1L163.8 195.2L166.0 198.8L168.2 201.4L170.4 203.1L172.6 204.2L174.8 205.0L177.0 205.4L179.2 205.7L181.4 205.8L183.6 205.9L185.8 205.9L188.0 206.0L190.2 206.0L192.4 206.0L194.6 206.0L196.8 206.0L199.0 206.0L201.2 206.0L203.4 206.0L205.6 206.0L207.8 206.0L210.0 206.0L212.2 206.0L214.4 206.0L216.6 206.0L218.8 206.0L221.0 206.0L223.2 206.0L225.4 206.0L227.6 206.0L229.8 206.0L232.0 206.0L234.2 206.0L236.4 206.0L238.6 206.0L240.8 206.0L243.0 206.0L245.2 206.0L247.4 206.0L249.6 206.0L251.8 206.0L254.0 206.0L256.2 206.0L258.4 206.0L260.6 206.0L262.8 206.0L265.0 206.0L267.2 206.0L269.4 206.0L271.6 206.0L273.8 206.0L276.0 206.0L278.2 206.0L280.4 206.0L282.6 206.0L284.8 206.0L287.0 206.0L289.2 206.0L291.4 206.0L293.6 206.0L295.8 206.0L298.0 206.0L300.2 206.0L302.4 206.0L304.6 206.0L306.8 206.0L309.0 206.0L311.2 206.0L313.4 206.0L315.6 206.0L317.8 206.0L320.0 206.0L322.2 206.0L324.4 206.0L326.6 206.0L328.8 206.0L331.0 206.0L333.2 206.0L335.4 206.0L337.6 206.0L339.8 206.0L342.0 206.0L344.2 206.0L346.4 206.0L348.6 206.0L350.8 206.0L353.0 206.0L355.2 206.0L357.4 206.0L359.6 206.0L361.8 206.0L364.0 206.0L366.2 206.0L368.4 206.0L370.6 206.0L372.8 206.0L375.0 206.0L377.2 206.0L379.4 206.0L381.6 206.0L383.8 206.0L386.0 206.0" stroke="#6aaeff" stroke-width="4" fill="none"/><text x="322.2" y="117.6" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">20 medidas</text><text x="135.2" y="155" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">2.000</text><circle cx="276" cy="139.4" r="6" fill="#facc15"/><text x="276" y="54" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">serviço ruim</text><text x="56" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><text x="166" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">5%</text><text x="276" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">10%</text><text x="378" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">15%</text><text x="50" y="211" font-size="15" text-anchor="end" fill="#a9b7c6">0%</text><text x="50" y="126" font-size="15" text-anchor="end" fill="#a9b7c6">50%</text><text x="50" y="41" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><text x="220" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">pedidos lentos, de verdade</text><text x="8" y="20" font-size="15" text-anchor="start" fill="#a9b7c6">chance de a regra passar</text></svg>
```

**O que ela prova.** Com $n$ medidas independentes, colhidas nas mesmas condições, ela limita a chance de aprovar um serviço ruim. O limite é um número que você escolhe.

**O que ela não vê.** Três coisas. A primeira é a dependência entre medidas: 2.000 pedidos feitos no mesmo minuto, com a mesma memória quente, valem muito menos do que 2.000 espalhados. A segunda é a máquina. Aleksander Maricq e colegas colheram quase 900 mil medidas em 835 servidores durante dez meses, e o ponto de partida do estudo é que máquinas supostamente idênticas dão resultados diferentes [@maricq2018, p. 409]. A terceira é o que acontece depois da entrega, assunto de [aula:slo].

### Conte o trabalho em vez de medir o relógio
Existe uma verificação de tempo que não treme. Em vez de cronometrar, ela conta quantas vezes a tela consulta o banco. A contagem é igual em qualquer máquina.

```python rodar
import sqlite3

banco = sqlite3.connect(":memory:")
banco.executescript("""
create table doadora (id integer primary key, nome text);
create table doacao (id integer primary key, doadora integer);
""")
gente = [(i, f"pessoa {i}") for i in range(1, 51)]
banco.executemany("insert into doadora values (?, ?)", gente)
banco.executemany(
    "insert into doacao values (?, ?)",
    [(i, i) for i in range(1, 51)],
)


def uma_a_uma(limite):
    ids = banco.execute("select doadora from doacao limit ?", (limite,)).fetchall()
    sql = "select nome from doadora where id = ?"
    return [banco.execute(sql, i).fetchone()[0] for i in ids]


def juntas(limite):
    sql = """select nome from doacao
             join doadora d on d.id = doacao.doadora limit ?"""
    return [n for (n,) in banco.execute(sql, (limite,))]


def contar(tela, limite):
    vistas = []
    banco.set_trace_callback(vistas.append)
    tela(limite)
    banco.set_trace_callback(None)
    return len(vistas)


for tela in (uma_a_uma, juntas):
    custo = [contar(tela, n) for n in (1, 10, 50)]
    print(
        tela.__name__,
        custo,
        "passa" if max(custo) <= 3 else "falha",
    )
```

A primeira tela busca a lista e depois pergunta o nome de cada pessoa. Com 1 item são 2 consultas; com 50, são 51. A segunda faz uma consulta para qualquer tamanho. A regra não mede milissegundos. Ela mede a **forma do crescimento**, e isso pode ser conferido a cada mudança, em segundos, sem ambiente especial.

O limite é claro: uma consulta só pode ser péssima. A contagem pega um tipo de lentidão, talvez o mais comum em telas de lista, e deixa os outros para o relógio.

## Custo: separe o que é fixo antes de dividir
O custo por unidade liga o gasto a algo que o negócio entende, e a escolha da unidade tem aula própria: [aula:unitario]. A regra do hemocentro transforma essa medida em um corte: até 0,012. O programa mostra o que o corte mede de verdade.

```python rodar
FIXO, POR_DOACAO, LIMITE = 250, 0.005, 0.012


def unitario(doacoes, fixo=FIXO, variavel=POR_DOACAO):
    return fixo / doacoes + variavel


def ver(rotulo, valor):
    print(
        f"{rotulo:34} {valor:.4f}",
        valor <= LIMITE and "passa" or "falha",
    )


ver("hoje, 32 mil doações", unitario(32_000))
ver("mesmo sistema, 36 mil", unitario(36_000))
ver("mesmo sistema, férias: 24 mil", unitario(24_000))
ver(
    "20% mais caro por doação, 50 mil",
    unitario(50_000, variavel=0.006),
)
print("empata em", round(FIXO / (LIMITE - POR_DOACAO)), "doações")
```

São quatro meses possíveis. No segundo, o sistema é idêntico ao de hoje e passa. No terceiro, é idêntico e falha feio. No quarto, o gasto que cada doação acrescenta subiu 20%, e a regra aprova com folga. **A regra acerta por acaso.** Ela responde à pergunta "o movimento foi alto?".

```svg alt="Custo por doação cai com o volume. A curva azul cruza o limite perto de 36 mil doações. A amarela, de um sistema 20% mais caro por doação, já está abaixo do limite em 50 mil" legenda="As duas curvas descem só porque o volume cresce. O ponto azul falha e o amarelo passa, e o sistema pior é o amarelo."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><path d="M60 30V210H388" stroke="#94a3b8" stroke-width="2" fill="none"/><path d="M60 142H388" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="386" y="134" font-size="15" text-anchor="end" fill="#fb8b8b">limite 0,012</text><path d="M68.0 58.6L76.0 67.8L84.0 76.2L92.0 83.9L100.0 91.0L108.0 97.5L116.0 103.6L124.0 109.2L132.0 114.4L140.0 119.3L148.0 123.9L156.0 128.2L164.0 132.2L172.0 136.0L180.0 139.6L188.0 142.9L196.0 146.1L204.0 149.2L212.0 152.0L220.0 154.8L228.0 157.3L236.0 159.8L244.0 162.2L252.0 164.4L260.0 166.6L268.0 168.6L276.0 170.6L284.0 172.5L292.0 174.3L300.0 176.0L308.0 177.7L316.0 179.3L324.0 180.8L332.0 182.3L340.0 183.7L348.0 185.1L356.0 186.4L364.0 187.7L372.0 189.0L380.0 190.2" stroke="#6aaeff" stroke-width="4" fill="none"/><path d="M68.0 41.6L76.0 50.8L84.0 59.2L92.0 66.9L100.0 74.0L108.0 80.5L116.0 86.6L124.0 92.2L132.0 97.4L140.0 102.3L148.0 106.9L156.0 111.2L164.0 115.2L172.0 119.0L180.0 122.6L188.0 125.9L196.0 129.1L204.0 132.2L212.0 135.0L220.0 137.8L228.0 140.3L236.0 142.8L244.0 145.2L252.0 147.4L260.0 149.6L268.0 151.6L276.0 153.6L284.0 155.5L292.0 157.3L300.0 159.0L308.0 160.7L316.0 162.3L324.0 163.8L332.0 165.3L340.0 166.7L348.0 168.1L356.0 169.4L364.0 170.7L372.0 172.0L380.0 173.2" stroke="#facc15" stroke-width="4" fill="none"/><circle cx="156" cy="128.2" r="7" fill="#6aaeff"/><circle cx="300" cy="159.0" r="7" fill="#facc15"/><text x="150" y="158.4" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">hoje</text><text x="276" y="62" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">20% mais caro</text><text x="276" y="82" font-size="15" text-anchor="middle" fill="#facc15">por doação</text><text x="60" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="140" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><text x="220" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">40</text><text x="300" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">50</text><text x="380" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">60</text><text x="54" y="215" font-size="15" text-anchor="end" fill="#a9b7c6">0,008</text><text x="54" y="147" font-size="15" text-anchor="end" fill="#a9b7c6">0,012</text><text x="54" y="79" font-size="15" text-anchor="end" fill="#a9b7c6">0,016</text><text x="224" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">milhares de doações no mês</text><text x="8" y="18" font-size="15" text-anchor="start" fill="#a9b7c6">custo por doação</text></svg>
```

O conserto é medir as duas partes. Seja $F$ o gasto que existe com zero doações e $v$ o gasto a mais por doação. Então

$$ \text{unitário}(n) = \frac{F}{n} + v. $$

$F$ e $v$ são decisões de arquitetura. $n$ é o mundo. Uma regra que quer vigiar a arquitetura põe limite em $F$ e em $v$, separados, e deixa o unitário para a conversa com a direção.

**O que ela não vê.** O gasto que sobe em degraus, como a segunda máquina que entra quando a primeira enche. O custo das pessoas. E o futuro: antes de entregar, não há conta para ler. Para esse momento existem calculadoras que leem o plano da infraestrutura, e elas esbarram em um ponto. Feitong Qiao e colegas lembram que estimar o custo exige estimar o uso de cada peça, e que esse palpite é a parte frágil. A saída que propõem é usar as ligações entre as peças para calcular **limites** do uso, em vez de um número só [@qiao2024, p. 1 e 2]. Uma regra de custo honesta, antes da entrega, compara o limite com uma faixa: "entre 300 e 700 por mês, se houver até 60 mil doações".

## Segurança: a mesma porta tem vários nomes
A regra "só a porta 443 aberta" parece a mais direta das cinco. O programa compara a versão que quase todo mundo escreve primeiro com uma mais cuidadosa.

```python rodar
from ipaddress import ip_network

CASA = [ip_network("10.0.0.0/8"), ip_network("fc00::/7")]

regras = [
    {
        "nome": "site",
        "de": 443,
        "ate": 443,
        "origem": "0.0.0.0/0",
    },
    {
        "nome": "faixa",
        "de": 443,
        "ate": 450,
        "origem": "0.0.0.0/0",
    },
    {
        "nome": "banco",
        "de": 5432,
        "ate": 5432,
        "origem": "10.0.0.0/8",
    },
    {"nome": "ssh", "de": 22, "ate": 22, "origem": "::/0"},
    {
        "nome": "metade",
        "de": 22,
        "ate": 22,
        "origem": "0.0.0.0/1",
    },
]


def ingenua(r):
    aberta = r["origem"] == "0.0.0.0/0"
    return not aberta or r["de"] == 443


def larga(r):
    rede = ip_network(r["origem"])
    return not any(rede.version == casa.version and rede.subnet_of(casa) for casa in CASA)


def cuidadosa(r):
    return not larga(r) or (r["de"], r["ate"]) == (443, 443)


for r in regras:
    v = ["passa" if f(r) else "falha" for f in (ingenua, cuidadosa)]
    print(f"{r['nome']:7} {r['origem']:11}", *v)
```

A primeira versão deixa passar três das cinco regras de rede. A `faixa` começa em 443 e vai até 450: oito portas. A `ssh` está aberta para `::/0`, que é a internet inteira escrita em IPv6. A `metade` está aberta para `0.0.0.0/1`, que é metade dos endereços IPv4 do mundo e não é igual, letra por letra, ao texto procurado.

A versão cuidadosa inverte a pergunta. Ela não procura o texto da internet inteira. Ela pergunta se a origem está dentro da casa, e recusa tudo o que não está. É a lista de permitidos da seção anterior, aplicada a endereços.

**O que ela prova.** Que a configuração declarada não abre outra porta para fora.

**O que ela não vê.** A porta aberta à mão no painel da nuvem, que a configuração desconhece. O programa vulnerável atrás da porta certa. E a intenção: pode haver uma porta aberta de propósito, com motivo. Akond Rahman, Chris Parnin e Laurie Williams procuraram sinais de fragilidade em 15.232 arquivos de infraestrutura e registraram 21.201 ocorrências. Quando avisaram os donos de mil delas, receberam 212 respostas, e em 148 a equipe concordou em corrigir [@rahman2019]. Das respostas, três em cada dez não vieram com um sim. De quem não respondeu, nada se sabe.

## Dado: ter dono escrito é diferente de ter dono
A regra da primeira passada pergunta se o campo do dono está preenchido. A versão abaixo guarda o dono no comentário da tabela, dentro do próprio banco, e confere o nome com a lista de pessoas ativas. Depois faz duas perguntas sobre o conteúdo.

```sql rodar
create table pessoa (nome text primary key, ativa boolean);
insert into pessoa values ('Rute', true), ('Caio', true), ('Lia', false);

create table doacao (bolsa int, tipo text);
create table saida (bolsa int);
create table estoque (tipo text, bolsas int);
comment on table doacao is 'dono: Rute';
comment on table saida is 'dono: a definir';
comment on table pessoa is 'dono: Lia';

insert into doacao values (1, 'O-'), (2, 'O-'), (3, 'A+'), (4, 'A+');
insert into saida values (2), (9);
insert into estoque values ('O-', 1), ('A+', 1);

select t.table_name as tabela, t.comment as escrito,
       case when t.comment is null then 'falha: vazio'
            when p.nome is null then 'falha: ninguém com esse nome'
            when not p.ativa then 'falha: pessoa saiu'
            else 'passa' end as dono
from duckdb_tables() t
left join pessoa p on 'dono: ' || p.nome = t.comment
order by tabela;

select d.tipo, count(*) - count(s.bolsa) as deveria,
       any_value(e.bolsas) as registrado,
       count(*) - count(s.bolsa) = any_value(e.bolsas) as fecha
from doacao d
left join saida s using (bolsa)
left join estoque e on e.tipo = d.tipo
group by d.tipo order by d.tipo;

select s.bolsa as saiu_sem_ter_entrado
from saida s anti join doacao d using (bolsa);
```

Das quatro tabelas, três têm algum texto no lugar do dono. Uma passa. "A definir" é um texto. Lia é uma pessoa de verdade, que saiu.

A segunda consulta refaz o estoque a partir das entradas e saídas e o compara com o número registrado. Há uma bolsa A+ a menos no registro. A terceira acha uma saída sem entrada: a bolsa 9 foi entregue e nunca chegou. Nenhuma regra sobre donos encontraria isso.

Schelter e colegas separam as dimensões em completude, consistência e exatidão. A exatidão se divide em duas: a sintática, em que o valor pertence ao conjunto permitido, e a semântica, em que o valor corresponde ao mundo [@schelter2018, p. 1782]. O programa confere as duas primeiras e a metade da terceira. **Se a bolsa 3 é mesmo A+, só o laboratório sabe.**

Em um hemocentro de verdade, duas regras de dado viriam da lei antes de qualquer gosto da equipe. A norma sanitária brasileira para o ciclo do sangue manda guardar os registros por pelo menos 20 anos [@rdc34, art. 15]. Uma rotina que apaga registros antigos precisa de uma verificação que a impeça de chegar perto desse prazo. E dado de saúde ligado a uma pessoa é dado pessoal sensível, com registro obrigatório das operações de tratamento [@lgpd, arts. 5º e 37]. Uma tabela com esse conteúdo e sem dono conhecido é um problema antes de ser um campo vazio. A redação das normas foi lida em 29 de dezembro de 2026; em um caso real, confirme com a área jurídica e a vigilância sanitária.

## Quanto tempo as cinco podem tomar
Uma verificação cobra um preço que não aparece no resultado: a espera. Se as cinco levam 25 minutos e a equipe entrega oito vezes por dia, são 200 minutos de esteira ocupada, e alguém vai propor pular uma. O orçamento de tempo decide onde cada uma mora.

| Verificação | Tempo típico, a medir na sua máquina | Onde cabe |
|---|---|---|
| Caminho de importação | Segundos | Antes de cada mudança entrar |
| Contagem de consultas | Segundos | Antes de cada mudança entrar |
| Portas e origens no plano | Segundos | Antes de cada mudança entrar |
| Dono e consistência do dado | Conforme o volume | A cada carga, sobre o que chegou |
| Relógio com amostra grande | Minutos a horas | Toda noite, em máquina reservada |
| Custo fixo e variável | Um dia de atraso da fatura | Toda semana, e no plano antes da mudança |

A tabela é uma proposta da aula, e não uma medida. O critério por trás dela é dela também: **o que é rápido e não treme bloqueia; o que é lento ou treme avisa**. Repare que o tipo da regra não decide. O tempo aparece em duas linhas, porque a contagem é rápida e exata, e o relógio não é nenhuma das duas coisas.

Há um ganho escondido em pôr as rápidas primeiro. Quem errou recebe a resposta enquanto ainda se lembra do que fez. A equipe de análise de código do Google escolheu o momento da revisão por um motivo parecido: a pessoa já espera mudar alguma coisa, e está parada aguardando a colega [@sadowski2020].

## A verificação que mais mente é a que não encontrou nada
Falta um caso, e ele atravessa as cinco regras.

```python rodar
imports, tabelas = {}, {}
print("camada:", "sqlite3" not in imports.get("dominio", []))
print("dado:", all(tabelas.values()))


def dono(tabelas, pessoas):
    if not tabelas:
        return "sem medida"
    ok = all(d in pessoas for d in tabelas.values())
    return "passa" if ok else "falha"


ativas = {"Rute", "Caio"}
print(dono({}, ativas))
print(dono({"doacoes": "Rute", "estoque": "a definir"}, ativas))
print(dono({"doacoes": "Rute", "estoque": "Caio"}, ativas))
```

As duas primeiras linhas dão verdadeiro com **nada** para examinar. Não é defeito da linguagem. A documentação do Python diz que `all` devolve verdadeiro quando a coleção é vazia [@pyfuncoes], e a lógica concorda: "todas as tabelas têm dono" é verdade quando não há tabela alguma, porque não existe contraexemplo.

Na prática, a coleção fica vazia por motivos banais. A pasta mudou de nome. A credencial do coletor venceu. O arquivo passou a ser gravado em outro lugar. Em todos eles, a regra fica verde no exato momento em que parou de olhar.

O remédio é o terceiro valor. A função `dono` primeiro confere se há o que conferir. "Sem medida" não é passa nem falha. Para uma regra crítica, trate como falha. Para as outras, abra uma tarefa com prazo curto.

# linhas
## A regra direta e o caminho: o que a busca garante
Chame de $G$ o grafo em que cada arquivo é um ponto e cada `import` é uma seta. A regra direta confere se existe a seta $d \to b$, do domínio ao banco. A regra do caminho confere se $b$ é alcançável a partir de $d$.

::: teorema A busca não perde caminho que está no grafo
Se existe em $G$ um caminho de $d$ até $b$, a função `caminho` do programa devolve um. Se não existe, ela termina e não devolve nada.
:::

::: demonstracao
**Termina.** Cada ponto entra na fila no máximo uma vez, porque é marcado em `vistos` antes de entrar. Há um número finito de pontos.

**Encontra.** Suponha um caminho $d = x_0 \to x_1 \to \dots \to x_k = b$, e que a busca acabe sem devolver nada. $x_0$ entrou na fila. Quando um ponto $x_i$ sai da fila, todos os seus vizinhos são olhados: ou o vizinho é $b$, e a busca devolve, ou entra na fila se ainda não tinha entrado. Por indução, todos os $x_i$ com $i < k$ entram e saem da fila. Quando $x_{k-1}$ sai, $b$ é seu vizinho, e a busca devolve. Contradição.

**Não inventa.** Cada caminho guardado é estendido só por setas de $G$.
:::

O teorema fala de $G$. O programa de verdade tem outro grafo, $G^*$, com as ligações que acontecem na execução. Os dois erros possíveis vêm da diferença entre eles.

- Falta em $G$ uma seta de $G^*$: a regra pode **passar errada**. É o nome montado em texto.
- Sobra em $G$ uma seta que nunca acontece em $G^*$: a regra pode **falhar errada**. Um exemplo em Python é o `import` que só serve para anotar tipos. A ferramenta citada tem uma opção para ignorar esse caso [@importlinter].

Nenhum algoritmo de busca conserta isso. O teorema está certo e o alcance dele acaba na coleta. Essa é a forma geral das cinco regras: **a parte demonstrável começa depois da parte frágil**.

## De onde sai o número 59
O programa mostrou que, com 58 medidas e nenhuma lenta, um serviço com 5% de lentos ainda passa 5,10% das vezes. Com 59, 4,85%. A conta vale para qualquer percentil e qualquer confiança.

::: teorema Menor amostra que sustenta um percentil
Quer-se usar a regra "nenhuma medida acima do limite" para afirmar, com risco de erro de no máximo $\alpha$, que a proporção de pedidos acima do limite é menor que $q$. Com medidas independentes, é preciso e suficiente
$$ n \ge \frac{\ln \alpha}{\ln(1-q)}. $$
:::

::: demonstracao
Se a proporção real de lentos é $p \ge q$, a chance de nenhuma aparecer em $n$ medidas independentes é $(1-p)^n \le (1-q)^n$. O pior caso é $p = q$. O risco fica em no máximo $\alpha$ se, e somente se, $(1-q)^n \le \alpha$. Tome o logaritmo dos dois lados: $n \ln(1-q) \le \ln \alpha$. Como $\ln(1-q) < 0$, dividir inverte o sinal e dá o resultado.
:::

Para $q = 5\%$ e $\alpha = 5\%$, $n \ge 58{,}4$, ou seja, 59. Para o percentil 99, $q = 1\%$, a mesma confiança pede 299. Para o 99,9, pede 2.995. **Uma equipe que promete o percentil 99,9 e testa com 100 pedidos não testou a promessa.** Repare no que o teorema não usa: a forma da distribuição dos tempos. Ele vale para qualquer uma. O que ele exige é a independência, e essa é a premissa que o ambiente de teste quebra primeiro.

A regra de "nenhuma" é a mais barata em medidas e a mais injusta com o serviço bom. Permitir algumas lentas e aumentar $n$ aproxima a curva da vertical. O vocabulário da indústria ajuda a conversar com quem pediu o limite: há um nível de defeitos que você **quer aceitar** e um que você **não pode aceitar**, e o plano é escolhido por dois pontos, um para cada nível [@nistsematech, seção 6.2.2]. Pergunte os dois. Quem responde só um está pedindo uma linha onde existe uma faixa.

## Quando uma média consegue vetar, e por que não vale a pena
A primeira passada mostrou que "libera com 80% ou mais" deixa passar a falha de segurança. Um colega pode responder: "então dê mais peso à segurança". Ele tem razão em parte, e vale saber quanto.

Dê a cada regra $i$ um peso $w_i > 0$, com soma 1. Libere quando a soma dos pesos das que passam for pelo menos $\tau$. Chame de $C$ o conjunto das críticas e de $W$ a soma dos pesos das outras.

::: teorema Média com veto
A média ponderada bloqueia sempre que uma crítica falha, e nunca bloqueia só por falhas das outras, se, e somente se,
$$ w_i > 1 - \tau \ \text{ para toda } i \in C \qquad \text{e} \qquad W \le 1 - \tau. $$
:::

::: demonstracao
Se só a crítica $i$ falha, a soma é $1 - w_i$. Para bloquear, precisa ser menor que $\tau$, o que equivale a $w_i > 1 - \tau$. Outras falhas junto só diminuem a soma, então o bloqueio continua. Se todas as não críticas falham e as críticas passam, a soma é $1 - W$. Para liberar, precisa ser pelo menos $\tau$, o que equivale a $W \le 1 - \tau$. Com menos falhas, a soma é maior, e libera também.
:::

Com $\tau = 0{,}8$, duas críticas de peso 0,45 e três outras dividindo 0,10 cumprem as condições. A média, então, consegue imitar o veto. Só que ela virou um jeito obscuro de escrever "as duas críticas passam". Quem lê o painel vê 55% e não sabe por quê.

O caso dos pesos iguais é pior do que parece. Com $n$ regras de peso $1/n$ e $\tau = 0{,}8$, uma falha sozinha bloqueia se $1/n > 0{,}2$, isto é, se $n < 5$. **Com quatro regras, qualquer falha bloqueia, porque 75% é menos que 80%. Ao acrescentar a quinta, qualquer falha passa a liberar.** A equipe somou uma proteção e enfraqueceu as outras quatro, sem mexer em nenhuma.

O nome técnico do problema é **compensação**: um ponto fraco some atrás dos pontos fortes. O manual da OCDE e da Comissão Europeia para indicadores compostos trata disso com todas as letras. Na soma ponderada, a compensação é completa, e o desempenho ruim em um item pode ser coberto por valores altos nos outros. O exemplo do manual tem dois países com quatro indicadores, um com 21, 1, 1 e 1 e outro com 6 em todos. As médias são iguais. Os países, não [@ocde2008, p. 103 e 104]. O manual não proíbe a média. Ele manda decidir, antes, se a compensação é aceitável para aquele assunto. Para uma porta aberta, não é.

## Quantas vezes por semana o painel mente
Suponha que cada regra acuse sem motivo com probabilidade $\varepsilon$ em cada entrega.

::: teorema Alarme de um conjunto de regras
Com $k$ regras, a chance de pelo menos uma acusar sem motivo é no máximo $k\varepsilon$. Se elas errarem de modo independente, é exatamente $1 - (1 - \varepsilon)^k$.
:::

::: demonstracao
A chance de uma união é no máximo a soma das chances, o que dá $k\varepsilon$ sem supor nada sobre a dependência. Com independência, nenhuma acusa com chance $(1-\varepsilon)^k$, e o complemento é o resultado.
:::

```python rodar
def algum(regras, falso):
    return 1 - (1 - falso) ** regras


for regras in (5, 30):
    linha = [f"{algum(regras, f):6.1%}" for f in (0.01, 0.02, 0.05)]
    print(regras, "regras:", *linha)


def real(raridade, acha, falso):
    certo = raridade * acha
    return certo / (certo + (1 - raridade) * falso)


for falso in (0.05, 0.01, 0.001):
    parte = real(0.01, 0.9, falso)
    print(f"alarme falso {falso:.1%}: {parte:.0%} reais")
```

Com 2% de alarme falso por regra, que parece pouco, cinco regras incomodam sem motivo em 9,6% das entregas. Trinta, em 45,5%. A opção recusada na primeira passada, o catálogo pronto de trinta regras, tem agora um número ao lado: quase metade das entregas pararia para ouvir um engano, com uma taxa por regra que ninguém reclamaria isoladamente.

A segunda metade do programa olha para o alarme já tocado. Suponha que 1 em cada 100 entregas tenha o defeito, e que a regra o ache em 90% das vezes. Se ela erra 5% das vezes nas entregas boas, só 15% dos alarmes são verdadeiros. Se erra 0,1%, 90% são. A raridade do defeito manda na conta. Stefan Axelsson mostrou esse efeito para detectores de invasão: quando o ataque é raro, a taxa de alarme falso é o que limita o detector, e o valor necessário pode ser inalcançável [@axelsson2000].

A consequência para quem escolhe regras é prática. **Uma regra que acusa um defeito raro precisa ser muito mais precisa do que uma que acusa um defeito comum.** Se ela não consegue, não a ponha para bloquear.

A conta ainda é otimista, porque supõe que alguém atende a todos os alarmes. A psicologia da segurança mediu o que as pessoas fazem. Na tese de doutorado que defendeu na Universidade da Flórida Central, James Bliss deu a 138 estudantes uma tarefa principal e alarmes que diziam a verdade em 25%, 50% ou 75% das vezes. A maioria não atendia a todos: ajustava a frequência da resposta à frequência com que o alarme acertava [@bliss1993]. Em [aula:execpainel], esse resultado ajuda a escolher o que mostrar a uma diretoria. Aqui, ele muda o valor da regra.

Suponha que a equipe faça o mesmo, e atenda a uma parte dos alarmes igual à parte que é verdadeira. É uma extrapolação da aula: eram estudantes em laboratório, e não uma equipe de sistemas. A regra que acerta 15% das vezes acha 90 de cada 100 defeitos, e alguém atende a 14. A que acerta 90% acha os mesmos 90, e alguém atende a 81. **As duas têm a mesma detecção no papel.** A diferença inteira está no alarme falso, que quase ninguém escreve ao lado da regra. A detecção que vale é o produto das duas partes: achar e ser ouvida.

## Cinco regras, um coletor: as proteções que caem juntas
O teorema do alarme trata dos erros que acusam. Os erros que **calam** têm uma conta diferente, e mais perigosa. Suponha que cada regra deixe de olhar em 1 de cada 100 dias, por algum problema na coleta. Se os problemas forem independentes, a chance de duas regras ficarem cegas no mesmo dia é $0{,}01 \times 0{,}01$, uma em dez mil. A de as cinco ficarem, uma em dez bilhões. Parece uma muralha.

Agora suponha que as cinco usem a mesma credencial para ler o sistema. Quando ela vence, as cinco ficam cegas juntas. A chance de cegueira total deixa de ser uma em dez bilhões e volta a ser uma em cem.

::: teorema Causa comum
Seja $q$ a chance de a peça comum falhar e $s$ a de cada coleta falhar por motivo próprio, com tudo independente. A chance de as $k$ regras ficarem cegas ao mesmo tempo é $q + (1-q)\,s^k$, e ela nunca é menor que $q$, por maior que seja $k$.
:::

::: demonstracao
Ou a peça comum falha, com chance $q$, e todas ficam cegas; ou ela funciona, com chance $1-q$, e as $k$ precisam falhar cada uma por si, com chance $s^k$. Os dois casos não se sobrepõem, e as chances se somam. O segundo termo não é negativo.
:::

Acrescentar regras diminui o segundo termo e não toca no primeiro. Com $q = 0{,}01$, a sexta, a sétima e a trigésima regra não compram nada contra esse defeito. O que compra é separar: uma das críticas lê o sistema com outra credencial, em outro horário, a partir de outra máquina. E um aviso que não depende do coletor, disparado pelo **silêncio**: "nenhum resultado chegou hoje até as 9h".

## As regras também precisam de teste
Um programa tem testes. Os testes das regras são defeitos plantados de propósito. A ideia vem do teste de mutação: introduzem-se pequenas falhas artificiais no programa e mede-se quantas a bateria de testes percebe [@petrovic2021, p. 1]. Troque "programa" por "sistema" e "bateria de testes" por "conjunto de regras".

O programa abaixo guarda um sistema saudável, planta dez defeitos, um por vez, e aplica dois conjuntos: as regras da primeira passada e as que esta aula foi construindo.

```python rodar
from copy import deepcopy

SAUDE = {
    "imports": {"dominio": ["util"], "util": ["datetime"]},
    "tempos": [180] * 59,
    "fixo": 200,
    "variavel": 0.005,
    "doacoes": 32_000,
    "portas": [(443, "0.0.0.0/0")],
    "donos": {"doacoes": "Rute", "estoque": "Caio"},
}
PESSOAS = {"Rute", "Caio"}


def alcanca(g, de, alvo, vistos=()):
    return any(
        x == alvo or (x not in vistos and alcanca(g, x, alvo, (*vistos, x))) for x in g.get(de, [])
    )


def primeira(e):
    t = sorted(e["tempos"])
    unidade = e["fixo"] / e["doacoes"] + e["variavel"]
    return {
        "camada": "sqlite3" not in e["imports"].get("dominio", []),
        "tempo": t[int(len(t) * 0.95)] <= 1000,
        "custo": unidade <= 0.012,
        "seguranca": {p for p, o in e["portas"] if o == "0.0.0.0/0"} == {443},
        "dado": all(e["donos"].values()),
    }


def segunda(e):
    g, d = e["imports"], e["donos"]
    return {
        "camada": "dominio" in g and not alcanca(g, "dominio", "sqlite3"),
        "tempo": len(e["tempos"]) >= 59 and max(e["tempos"]) <= 1000,
        "custo": e["fixo"] <= 260 and e["variavel"] <= 0.0055,
        "seguranca": {p for p, _ in e["portas"]} == {443},
        "dado": bool(d) and set(d.values()) <= PESSOAS,
    }


def estraga(**mudancas):
    e = deepcopy(SAUDE)
    e.update(mudancas)
    return e


casos = {
    "sem defeito": estraga(),
    "domínio importa o banco": estraga(imports={"dominio": ["sqlite3"]}),
    "importa por meio de util": estraga(imports={"dominio": ["util"], "util": ["sqlite3"]}),
    "pasta mudou de nome": estraga(imports={"regras": ["sqlite3"]}),
    "2 lentas em 59 medidas": estraga(tempos=[180] * 57 + [1200] * 2),
    "doação 20% mais cara, volume 50 mil": estraga(variavel=0.006, doacoes=50_000),
    "porta 22 aberta": estraga(portas=[(443, "0.0.0.0/0"), (22, "0.0.0.0/0")]),
    "porta 22 aberta em IPv6": estraga(portas=[(443, "0.0.0.0/0"), (22, "::/0")]),
    "tabela sem dono": estraga(donos={"doacoes": "Rute", "estoque": ""}),
    "dono: a definir": estraga(donos={"doacoes": "Rute", "estoque": "a definir"}),
    "nome montado em texto": estraga(imports={"dominio": ["importlib"]}),
}


def relatorio():
    pegou = [0, 0]
    for nome, estado in casos.items():
        achados = []
        for i, regras in enumerate((primeira, segunda)):
            falhas = [k for k, ok in regras(estado).items() if not ok]
            pegou[i] += bool(falhas)
            achados.append(falhas[0] if falhas else "-")
        print(f"{nome:36} {achados[0]:10} {achados[1]}")
    print("defeitos pegos:", *pegou, "de", len(casos) - 1)


relatorio()
```

```svg alt="Tabela de dez defeitos plantados. O primeiro conjunto de regras pega três; o segundo pega nove; nenhum pega o nome montado em texto" legenda="Cada linha é um defeito plantado de propósito. Marca: o conjunto percebeu. Traço: passou em silêncio. A última linha é a mais honesta."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="246" y="22" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">primeira</text><text x="344" y="22" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">segunda</text><text x="12" y="50" font-size="15" text-anchor="start" fill="#e6edf3">importa o banco</text><path d="M237 45l7 8 13 -15" stroke="#facc15" stroke-width="4" fill="none"/><path d="M335 45l7 8 13 -15" stroke="#6aaeff" stroke-width="4" fill="none"/><text x="12" y="75" font-size="15" text-anchor="start" fill="#e6edf3">importa por um atalho</text><path d="M237 71h18" stroke="#7b8794" stroke-width="3"/><path d="M335 70l7 8 13 -15" stroke="#6aaeff" stroke-width="4" fill="none"/><text x="12" y="100" font-size="15" text-anchor="start" fill="#e6edf3">pasta mudou de nome</text><path d="M237 96h18" stroke="#7b8794" stroke-width="3"/><path d="M335 95l7 8 13 -15" stroke="#6aaeff" stroke-width="4" fill="none"/><text x="12" y="125" font-size="15" text-anchor="start" fill="#e6edf3">2 lentas em 59</text><path d="M237 121h18" stroke="#7b8794" stroke-width="3"/><path d="M335 120l7 8 13 -15" stroke="#6aaeff" stroke-width="4" fill="none"/><text x="12" y="150" font-size="15" text-anchor="start" fill="#e6edf3">20% mais caro</text><path d="M237 146h18" stroke="#7b8794" stroke-width="3"/><path d="M335 145l7 8 13 -15" stroke="#6aaeff" stroke-width="4" fill="none"/><text x="12" y="175" font-size="15" text-anchor="start" fill="#e6edf3">porta 22</text><path d="M237 170l7 8 13 -15" stroke="#facc15" stroke-width="4" fill="none"/><path d="M335 170l7 8 13 -15" stroke="#6aaeff" stroke-width="4" fill="none"/><text x="12" y="200" font-size="15" text-anchor="start" fill="#e6edf3">porta 22 em IPv6</text><path d="M237 196h18" stroke="#7b8794" stroke-width="3"/><path d="M335 195l7 8 13 -15" stroke="#6aaeff" stroke-width="4" fill="none"/><text x="12" y="225" font-size="15" text-anchor="start" fill="#e6edf3">sem dono</text><path d="M237 220l7 8 13 -15" stroke="#facc15" stroke-width="4" fill="none"/><path d="M335 220l7 8 13 -15" stroke="#6aaeff" stroke-width="4" fill="none"/><text x="12" y="250" font-size="15" text-anchor="start" fill="#e6edf3">dono “a definir”</text><path d="M237 246h18" stroke="#7b8794" stroke-width="3"/><path d="M335 245l7 8 13 -15" stroke="#6aaeff" stroke-width="4" fill="none"/><text x="12" y="275" font-size="15" text-anchor="start" fill="#e6edf3">nome montado em texto</text><path d="M237 271h18" stroke="#7b8794" stroke-width="3"/><path d="M335 271h18" stroke="#7b8794" stroke-width="3"/></svg>
```

A primeira versão pega 3 de 10. A segunda pega 9. Os dois conjuntos aprovam o sistema sem defeito, e essa linha importa tanto quanto as outras: um conjunto que acusasse tudo pegaria 10 de 10.

Três ressalvas, porque o placar engana quem quer ser enganado. Os defeitos foram escolhidos por quem já conhecia as regras; os de verdade não pedem licença. O número 9 não é uma taxa de acerto no mundo, é uma lista de casos cobertos. E a última linha ficou lá de propósito: o nome montado em texto escapa das duas. Um placar sem nenhuma linha perdida deveria deixar você desconfiado.

Guarde os defeitos junto com as regras e rode os dois. No dia em que alguém renomear a pasta `dominio`, a linha "domínio importa o banco" deixará de ser pega, e o teste das regras falhará. É assim que uma verificação cega se denuncia.

# quebre
## Caso 1: a máquina mudou, e o código levou a culpa
Em março de 2025, a equipe que mantém uma ferramenta de medição chamada MooBench notou que o programa Kieker tinha ficado mais lento. As medidas rodavam no serviço de integração do GitHub, em máquinas alugadas por minuto. A piora aparecia entre duas alterações do código. Nenhuma delas mexia no que era medido: só instalavam um pacote que a imagem nova do sistema tinha deixado de trazer [@yang2025, p. 2].

A primeira suspeita recaiu sobre a versão do sistema operacional. A equipe montou oito executores, quatro no GitHub e quatro próprios, com as duas versões, e repetiu as medidas a cada três horas. A conclusão foi outra: a piora vinha da mudança de versão do núcleo do Linux [@yang2025, p. 1 e 2].

O caso é pequeno e muito útil. A regra de tempo acertou: houve uma piora real e reproduzível. Ela errou o culpado, porque o alcance da medida incluía a máquina, e ninguém tinha escrito isso. **Uma regra de tempo que roda em máquina de terceiros mede também o terceiro.**

Há dois remédios conhecidos. O primeiro é medir as duas versões do programa na mesma máquina, em ordem sorteada. Christoph Laaber, Joel Scheuner e Philipp Leitner juntaram mais de 4,5 milhões de medidas em três nuvens. A variação entre execuções foi de 0,03% a mais de 100%, conforme o teste e a máquina. Com as duas versões lado a lado, nas mesmas instâncias, foi possível detectar pioras de 10% ou menos com alta confiança [@laaber2019]. O segundo é manter um teste sentinela, que não toca no seu programa e deveria dar sempre o mesmo resultado. Se ele muda, a suspeita é a máquina, e as outras medidas do dia não valem [@daly2020, p. 5].

## Caso 2: um limite para todos os testes
Volte ao MongoDB. O sistema antigo usava o mesmo corte de 10% para todos os testes. Os autores mostram por que nenhum número serviria: um teste tem um degrau pequeno e verdadeiro, menor do que o tremor normal de outro. Um corte que pega o primeiro acusa o segundo todos os dias [@daly2020, p. 2].

Eles trocaram a pergunta. Em vez de "mudou mais de 10%?", o sistema novo pergunta "a série tem um ponto em que passou a se comportar de outro jeito?". A técnica se chama detecção de ponto de mudança. O trabalho que ocupava uma pessoa o dia todo, e ainda assim ficava atrasado, passou a caber em parte do dia [@daly2020, p. 6].

O preço também está publicado. A técnica precisa de alguns resultados depois da mudança para reconhecê-la. No projeto principal, o aviso chegava em geral 5 ou 6 dias depois da alteração, e o método não diz nada sobre a última execução [@daly2020, p. 8]. Ele não serve para parar uma entrega. Serve para achar a culpada depois.

Outra equipe, da DataStax, adotou a mesma família de técnica e encontrou um problema de arquitetura dentro dela: o teste estatístico usava sorteio, e a mesma série dava resultados diferentes em execuções diferentes. Eles o trocaram por um que responde sempre igual [@fleming2023, p. 1]. Uma regra que muda de opinião sem que nada mude é o caso de [aula:instavel].

Na Universidade Federal de Pernambuco, Críssia Marcelino chegou a uma terceira saída, em um programa comercial de edição de imagens. A referência é a média de dez versões estáveis, e a margem é definida sobre ela. Versões com defeito confirmado ficam fora da referência. Em um dos cenários, a margem foi de 15%, e o consumo de memória da versão ruim passou do dobro do inicial. O método ainda achou um segundo problema, em um ponto anterior ao que havia sido relatado [@marcelino2026, p. 60 a 65]. É um estudo com um produto e poucos cenários, e as duas falhas eram grandes. Falta saber como ele se sai com uma piora de 3%.

## Caso 3: a mesma ferramenta, duas respostas
Nuno Saavedra e João Ferreira pegaram um trecho de configuração sem problema de segurança e o escreveram em três linguagens de infraestrutura. Uma ferramenta conhecida acusou uma senha exposta em uma delas. Na outra linguagem, a mesma ferramenta não acusou nada, porque o código que confere cada linguagem é separado [@saavedra2022, p. 1 e 2]. A resposta dependia do idioma em que a pergunta foi feita.

A precisão dessas ferramentas também varia por tipo de problema. No estudo de Rahman e colegas com arquivos de Ansible, a detecção de senhas escritas no código teve precisão de 0,7 em uma das avaliações: três em cada dez avisos eram enganos. A de endereço aberto a todos teve 1,0 na mesma amostra [@rahman2021, p. 19]. As amostras conferidas à mão eram pequenas. A lição, mesmo assim, se transporta: **não existe "a precisão da ferramenta"**. Existe a de cada regra, e você decide regra por regra quais podem parar uma entrega.

Quem pensa em trocar a regra por um modelo de linguagem encontra um padrão parecido. Ehsan Firouzi e colegas testaram dois modelos, GPT-4o e Gemini 2.0 Flash, em arquivos completos de projetos reais. Com um pedido genérico, mais da metade dos problemas passou despercebida. Com instruções passo a passo, eles acharam pelo menos 67%. Quando os modelos geraram a configuração a partir de 89 cenários vulneráveis, só 7% das versões saíram seguras [@firouzi2026, p. 1]. Lemos o resumo e a introdução, e o texto ainda é preliminar. Como segunda leitura, pode ajudar. Como a única regra, não.

## Caso 4: quando a regra de dado funciona
Um caso de uso em produção, para não parecer que tudo dá errado. No Google, uma amostra de mais de 700 fluxos de dados com validação mostrou o que dispara e o que é corrigido em 30 dias [@breck2019, p. 8 e 9].

| Problema | Fluxos em que disparou | Corrigidos, entre os que dispararam |
|---|---|---|
| Coluna nova, sem estar no contrato | 10% | 65% |
| Coluna que sumiu | 6% | 53% |
| Coluna quase vazia | 3% | 82% |
| Tipo errado | menos de 1% | 100% |

O tipo errado quase nunca acontece e é sempre corrigido. Os autores defendem manter a verificação mesmo assim. Ela é barata, e o acordo entre contrato e dado continua sendo conferido [@breck2019, p. 9]. É um bom contraponto a quem apaga toda regra que nunca falhou. **A pergunta não é quantas vezes ela falhou. É se ela falharia.** O defeito plantado responde.

Eles também tentam explicar o que ninguém corrige. Às vezes esperar resolve, porque o lote ruim sai da janela. Às vezes a pessoa de plantão não viu ou não deu conta [@breck2019, p. 9]. A segunda hipótese é deles, sem medida. Ela combina com o que Brittany Johnson e colegas ouviram de 20 desenvolvedores: todos achavam boas as ferramentas que analisam código, e os alarmes falsos e o jeito como os avisos aparecem eram barreiras ao uso [@johnson2013].

## O falso positivo que conta é o de quem lê
Um capítulo do livro de engenharia de software do Google dá um nome útil ao problema. O **falso positivo efetivo** é o aviso depois do qual a pessoa não fez nada de bom. Um aviso correto que ninguém entendeu entra na conta. Um aviso errado que levou alguém a melhorar o código fica fora [@sadowski2020].

A definição desloca a responsabilidade. Quem escreve a regra não pode se defender dizendo que ela está tecnicamente certa. A empresa relata que só aceita regra nova com menos de 10% de falsos positivos efetivos, e que a taxa geral ficava pouco abaixo de 5% [@sadowski2020]. São números da própria empresa, sobre as próprias ferramentas. O critério, porém, pode ser copiado amanhã, por uma equipe de três pessoas: conte, durante um mês, os avisos e o que cada um provocou.

Há uma tensão aqui, e ela não se resolve com cuidado. Reduzir o alarme falso costuma aumentar o que escapa. A escolha depende de qual erro custa mais. Um aviso à toa custa minutos de atenção. Uma porta aberta em um sistema de saúde pode custar a privacidade de milhares de pessoas, que não estavam na reunião em que se escolheu o limite.

## Exceção: a parte da regra que ninguém desenha
Toda regra que bloqueia vai encontrar o dia em que não deveria bloquear. Se não houver um caminho combinado, a equipe inventa um, e ele costuma ser apagar a regra. Foi o que a pesquisa viu acontecer de forma organizada: no Eclipse, 53 das 151 violações do tipo geral que existiam antes de uma versão foram resolvidas com exceções acrescentadas a três regras [@brunet2014, p. 65].

A ferramenta de importação separa dois tipos de exceção que a conversa mistura. A **permitida** faz parte do desenho: aquela classe pode mesmo passar. A **ignorada** é dívida: não deveria, e será consertada depois. O efeito sobre o resultado é idêntico, e o significado é oposto. A diferença aparece quando a exceção não corresponde mais a nada no código. A ignorada, por padrão, acusa erro: a dívida foi paga, apague a linha [@importlinter].

Um registro de exceção para o hemocentro, com os campos que a aula recomenda:

| Campo | Exemplo preenchido |
|---|---|
| Regra e item | Camada: `dominio.doacao` chega a `sqlite3` por `util.cache` |
| Tipo | Dívida |
| Por que agora | O aviso de reexame precisa sair hoje; separar a memória leva dois dias |
| Risco aceito | Trocar o banco vai exigir mexer no domínio |
| Quem aprovou | Rute, responsável pelo sistema |
| Vence em | 15 de janeiro de 2027 |
| O que acontece ao vencer | A regra volta a falhar sozinha |

A última linha faz o trabalho. Exceção sem vencimento é uma mudança de regra que ninguém assumiu. E há um número que vale acompanhar todo mês: **quantas exceções existem e quantas vêm do mesmo lugar**. Muitas, espalhadas, sugerem uma equipe sem apoio para cumprir a regra. Muitas, no mesmo ponto, sugerem uma regra escrita larga demais.

## Sexta, 16h40: a regra barrou quem não abriu a porta
O teleférico desta cena é fictício, e os números também. No fim de semana, 4.200 pessoas devem subir a serra. Na sexta, às 16h40, Iara envia uma mudança de texto: a tela da bilheteria passará a avisar quando o vento parar as cabines. No sábado passado, trezentas pessoas compraram bilhete com o teleférico parado.

A esteira responde: **bloqueado. Porta 8443 aberta para qualquer origem.**

Iara não mexeu em porta nenhuma. Leva vinte minutos para descobrir que foi a fornecedora do rádio, na terça, durante um reparo. A regra examina o estado inteiro da rede a cada entrega, e a dela foi a primeira depois disso.

Agora pare e responda: **se a entrega de Iara esperar até segunda, o que acontece com a porta?** Nada. Ela continua aberta. O bloqueio atingiu quem passava e não tocou no risco.

### Três pessoas razoáveis às cinco da tarde
Iara quer que ninguém compre bilhete à toa amanhã. Ela também prometeu isso à bilheteria, e o nome que a tela vermelha mostra é o dela.

Breno escreveu a regra. No ano passado, concedeu duas exceções "até segunda", e as duas viveram oito meses. Para ele, a sexta à tarde é o horário em que segurança vira favor. Se ceder hoje, acha que perde a regra.

Janaína, que pode aprovar exceções, está em um voo até as 21h. Ninguém foi nomeado no lugar dela, porque isso nunca tinha feito falta.

### Quem a tela acusa
Taher Ghaleb e colegas examinaram 350.246 execuções de 153 projetos abertos. Entre as que falharam, 33% tinham causa no ambiente, como erro no servidor, e 29% repetiam um defeito não corrigido de uma execução anterior. As categorias se sobrepõem em parte, e por isso não se somam. O achado seguinte interessa a quem julga pessoas: sem limpar esses casos, a análise ligava as falhas a características do desenvolvimento, como o papel de quem enviou a mudança. Depois da limpeza, essas ligações sumiam [@ghaleb2019].

Lemos o resumo. São falhas de construção em código aberto, e não regras de segurança em uma empresa. O paralelo é nosso: **um defeito herdado aparece com o nome de quem chegou depois**. Quem conta bloqueios por pessoa, sem separar a causa, mede quem entrega mais.

Breno fez essa separação na semana seguinte. Em doze semanas, houve 31 bloqueios. Em 19, a pessoa barrada não tinha tocado no item acusado: 61%.

### O que dava para fazer naquela sexta
- **Desligar a regra por uma hora.** Resolve o aviso, abre a passagem para tudo, e a próxima pessoa aprenderá o caminho.
- **Fechar a porta já.** Ataca o risco. Mas é por ela que a fornecedora ouve o rádio das duas estações, e testar isso com cabines cheias troca um perigo por outro.
- **Esperar segunda.** Cumpre a regra ao pé da letra. O preço cai em quem vai comprar bilhete no sábado, que não sabe que existe uma regra.
- **Exceção só para a mudança de Iara**, com a porta tratada como assunto separado.

Breno e Iara ligaram para o coordenador de operação, a pessoa de maior responsabilidade que atendeu. Ele autorizou a quarta saída. A mudança entrou às 17h50. A porta passou a aceitar só o endereço da fornecedora, depois que ela confirmou por telefone qual era, e o rádio foi testado com as cabines vazias, às 19h. O registro dizia quem autorizou, por quê, e que a exceção vencia na segunda, às 12h.

Houve custo. Breno trabalhou até as 20h. A decisão foi tomada por alguém sem alçada escrita, e Janaína poderia ter discordado ao pousar. E a saída só existiu porque a fornecedora atendeu. Se não atendesse, a resposta honesta seria um cartaz na bilheteria.

A regra mudou em dois pontos. Defeito **novo** barra a entrega que o traz. Defeito **herdado** chama o dono do item, com prazo de um dia, e deixa os outros passarem. Breno resistiu ao segundo: "aviso ninguém lê". Ele tem razão, e por isso aceitou com uma trava: herdado com mais de um dia volta a barrar todo mundo.

::: exercicio Reescreva a tela vermelha
A mensagem de hoje diz: "FALHA. Tabela sem dono: `cupons`. Entrega recusada." A pessoa barrada não criou a tabela. Reescreva a mensagem em até cinco linhas e diga, em mais duas, quem pode abrir exceção quando a responsável não estiver.
:::
::: solucao
Mensagem: "A tabela `cupons` está sem dono desde 3 de março. Sua mudança não causou isso. O time de Vendas foi avisado e tem até amanhã, às 10h. Sua entrega pode seguir. Se for urgente falar com alguém: canal do plantão." Exceção: "Quando Marta não responder em 30 minutos, decide quem estiver no plantão da operação. A exceção vale para uma mudança, vence em até três dias, e Marta a revê ao voltar."

**Correção, de 0 a 5.** Diz se a pessoa causou o problema ou o herdou (2). Aponta quem age e até quando (1). Nomeia substituta ou substituto para a exceção (1). A exceção tem alcance e fim (1). Perde 1 ponto quem resolve o caso tirando a regra.
:::

**Um degrau acima.** Uma principal trata o segundo nome na lista de aprovação como parte da regra, porque regra com uma aprovadora só tem horário de funcionamento. Uma diretora descobre algo sobre si: a meta que ela pôs para o time de Breno era "zero exceções". Com essa meta, a sexta de Iara era um problema de Iara. Uma meta sobre **quanto tempo o risco fica aberto** teria posto os dois do mesmo lado.

## O limite que vira meta
A primeira passada avisou: se a equipe escreve "a definir" para passar, a regra mede formulário. David Manheim e Scott Garrabrant organizaram os modos pelos quais uma medida deixa de representar o objetivo quando se faz pressão sobre ela [@manheim2018]. O assunto inteiro está em [aula:goodhart]. Nas cinco regras, ele aparece assim:

| Regra | O atalho de quem precisa passar hoje | O contramovimento |
|---|---|---|
| Camada | Criar um módulo `ponte` que importa o banco | Seguir o caminho, e não a ligação |
| Tempo | Aquecer a memória antes de medir | Medir também a primeira execução |
| Custo | Mudar o gasto para outra conta | Limitar o total das contas do sistema |
| Segurança | Abrir à mão e fechar antes da varredura | Varredura em horário sorteado, com registro de mudanças |
| Dado | Pôr a mesma pessoa em todas as tabelas | Limite de tabelas por pessoa e uma pergunta por mês a cada dono |

A última linha merece atenção. Uma pessoa que é dona de 38 tabelas não é dona de nenhuma, e será cobrada por todas. A regra passou o problema da tabela para alguém, em geral quem tem menos força para recusar. **Quando uma verificação aponta para um nome, pergunte se a pessoa aceitou, e se tem tempo e poder para agir.**

## Quem paga pela regra
As verificações distribuem trabalho, e quase nunca por igual. Quem escreve o limite raramente é quem é acordado por ele. A equipe que entrega mais vezes ouve mais alarmes falsos, porque passa mais vezes pela porta. Quem chegou há pouco recebe mais recusas, porque conhece menos exceções.

Isso não é argumento contra as regras. No estudo de Campina Grande, um desenvolvedor do Eclipse deu a melhor frase sobre o assunto: as regras existem para ajudar quem não sabe onde está pisando. A autoria da tese resumiu a conversa como uma observação: regras são criadas para guiar, e não para culpar [@brunet2014, p. 61]. Dá para conferir se a sua regra é assim lendo a mensagem que ela imprime. Uma mensagem que guia diz o que aconteceu, por que importa e qual é o caminho certo. A ferramenta de importação citada tem até um campo para esse texto [@importlinter].

# agora
## Antes dos exercícios: um roteiro para a segunda-feira
1. Escolha **uma** regra que a equipe já tem. Só uma.
2. Escreva, em quatro linhas, a coleta, o critério, o alcance e a resposta.
3. Esvazie a coleta de propósito: aponte para uma pasta que não existe. A regra passou? Conserte isso antes de qualquer outra coisa.
4. Plante um defeito que ela deveria pegar. Pegou?
5. Conte os últimos dez avisos dela. Em quantos alguém fez algo útil?
6. Decida em voz alta se ela bloqueia, avisa ou sai.

O roteiro cabe em uma hora. Se a regra não sobreviver ao passo 3, você acabou de ganhar o mês.

## As cinco, escritas por inteiro
Este é o cartão que a equipe do hemocentro teria depois desta aula. Copie as colunas e troque o conteúdo.

| Regra | Coleta | Critério | Sem medida quando | Resposta |
|---|---|---|---|---|
| Camada | Caminhos de `import` a partir de `dominio` | Nenhum chega a biblioteca de banco | Menos arquivos que ontem, com queda de um terço | Bloqueia; Rute decide exceção |
| Tempo | Consultas por tela, com 1, 10 e 50 itens | No máximo 3 em cada caso | A tela não abriu no teste | Bloqueia; corrige quem mudou |
| Tempo, à noite | 2.000 pedidos variados, em máquina reservada | Até 83 acima de 1.000 ms | Sentinela fora do normal | Avisa; Caio olha pela manhã |
| Custo | Fatura do mês, com o fixo separado | Fixo até 260; variável até 0,0055 | Fatura com mais de 3 dias de atraso | Avisa; conversa na sexta |
| Segurança | Plano da rede e varredura das duas contas | Só 443 aceita origem de fora | Uma das contas não respondeu | Bloqueia; Rute decide exceção |
| Dado | Comentário das tabelas, pessoas ativas, saldo refeito | Dono ativo e saldo que fecha | Nenhuma tabela encontrada | Separa a carga; o dono da tabela responde |

O cartão tem seis linhas porque o tempo virou duas regras. Os limites são inventados para o caso. A coluna do meio, "sem medida quando", é a que quase nunca aparece nos cartões de verdade. Se você só copiar uma coluna, copie essa.

A lista também mostra o que ficou de fora de propósito: nenhuma regra sobre documentação, cobertura de testes ou estilo. A equipe tem três pessoas. Cada linha a mais é uma linha que alguém precisa saber responder às 17h de uma sexta.

## Exercícios
::: exercicio 1. A regra que ficou feliz
Uma equipe tem a regra "nenhum arquivo em `telas/` consulta o banco diretamente". Ela passa há sete meses. No mês passado, a pasta `telas/` virou `interface/`. (a) O que a regra respondeu desde então? (b) Escreva o critério que a impediria. (c) O critério "a pasta existe" é suficiente?
:::

::: solucao
(a) Passou, com zero arquivos examinados. "Nenhum arquivo consulta" é verdade sobre um conjunto vazio.

(b) Se o número de arquivos examinados for zero, responda "sem medida". Como a regra é crítica, trate como falha.

(c) Não. A pasta pode existir com um arquivo esquecido, enquanto os outros 80 mudaram de lugar. Um critério melhor compara o número de arquivos examinados com o da última execução e pede explicação se cair mais do que, digamos, um terço. O número é um palpite inicial. O melhor de todos é guardar um defeito plantado: uma cópia do projeto com uma tela que consulta o banco. Se a regra passar nela, a regra morreu.
:::

::: exercicio 2. Quantas medidas para prometer
A equipe quer afirmar que menos de 1% dos pedidos passa de 2 segundos. (a) Com nenhuma lenta permitida, quantas medidas independentes dão risco de no máximo 5%? (b) E para afirmar que menos de 5% passa, com risco de 1%? (c) O ambiente de teste faz 1.000 pedidos em um minuto, sempre com a mesma pessoa e o mesmo produto. Eles servem?
:::

::: solucao
(a) $\ln 0{,}05 / \ln 0{,}99 = 298{,}07$, então 299.

(b) $\ln 0{,}01 / \ln 0{,}95 = 89{,}8$, então 90.

(c) A quantidade sobra e a independência falta. O segundo pedido encontra na memória o que o primeiro buscou. As 1.000 medidas descrevem um caso só, o mais favorável. Varie pessoa, produto e momento, e meça separadamente a primeira execução. Se não der, escreva o alcance: "vale para pedidos repetidos com memória quente".
:::

::: exercicio 3. Dois meses de conta
Em outubro, uma biblioteca digital gastou 1.400 com 25 mil empréstimos. Em novembro, 1.460 com 28 mil. O limite é 0,05 por empréstimo. (a) Separe o gasto em fixo e variável, supondo que nada mudou entre os meses. (b) A partir de quantos empréstimos a regra passa? (c) Uma mudança sobe o variável em 50%, e em dezembro há 60 mil empréstimos. O que a regra diz? (d) Que regra você escreveria? (e) Qual é a fraqueza do item (a)?
:::

::: solucao
(a) $v = (1460 - 1400)/(28\,000 - 25\,000) = 0{,}02$. $F = 1400 - 0{,}02 \times 25\,000 = 900$.

(b) $900/n + 0{,}02 \le 0{,}05$ dá $n \ge 30\,000$. Outubro e novembro falham: 0,056 e 0,0521.

(c) $900/60\,000 + 0{,}03 = 0{,}045$. Passa, no mês em que a parte variável de cada empréstimo subiu 50%.

(d) Fixo até 950 e variável até 0,022, conferidos em separado, com uma folga que a equipe consiga explicar. O unitário continua no relatório da direção.

(e) Dois pontos sempre cabem em uma reta. Os números não testam a hipótese de que o gasto é uma reta, nem a de que nada mudou. Com seis meses, dá para ver se os pontos se alinham. Com dois, é uma suposição.
:::

::: exercicio 4. A quinta regra
Quatro regras têm o mesmo peso, e a entrega é liberada com 80% ou mais. (a) O que acontece quando uma falha? (b) A equipe acrescenta uma quinta, com o mesmo peso. Mostre o que muda. (c) Proponha pesos para que segurança e camada vetem e as outras três nunca bloqueiem sozinhas, com o mesmo corte. (d) Você entregaria essa solução?
:::

::: solucao
(a) $3/4 = 75\% < 80\%$. Bloqueia, qualquer que seja a regra.

(b) $4/5 = 80\%$. Libera. As quatro primeiras perderam o poder de bloquear quando a quinta entrou.

(c) Cada crítica precisa de mais de 0,20, e as outras, juntas, de no máximo 0,20. Por exemplo, 0,41 e 0,41 para as críticas e 0,06 para cada uma das outras: soma 1,00. Se uma crítica falha, 59%. Se as três outras falham, 82%, e libera.

(d) Não. Ela funciona e ninguém consegue lê-la. "Bloqueia se segurança ou camada falhar" diz o mesmo em uma linha, e continua certo quando a sexta regra chegar.
:::

::: exercicio 5. O alarme tocou
Uma regra de segurança acha 95% dos problemas verdadeiros e acusa 8% das entregas boas. Dois por cento das entregas têm problema. (a) A regra acusou a entrega de hoje. Qual é a chance de o problema existir? (b) A equipe consegue baixar o alarme falso para 1% ou subir a detecção para 100%. O que escolher? (c) Um colega diz: "com 20% de chance, posso ignorar". Responda.
:::

::: solucao
(a) Em 1.000 entregas, 20 têm problema e 19 são acusadas. Das 980 boas, 78,4 são acusadas. $19 / 97{,}4 = 19{,}5\%$.

(b) Com alarme falso de 1%, são $19 / (19 + 9{,}8) = 66{,}0\%$. Com detecção de 100% e os mesmos 8%, $20/98{,}4 = 20{,}3\%$. Para a confiança no alarme, a primeira opção é muito melhor. A segunda acha um problema a mais em cada mil entregas. Se esse problema for o vazamento de dados de saúde, talvez ele valha mais do que a confiança. A conta não decide sozinha: ela mostra o que se troca.

(c) A chance antes do alarme era de 2%. Agora é dez vezes maior. Vinte por cento de chance de uma porta aberta justifica vinte minutos de conferência. O que ela não justifica é acordar três pessoas. O remédio é uma segunda verificação, mais cara e mais precisa, só para os casos acusados.
:::

::: exercicio 6. Qualificação: quatro hemocentros e uma sexta-feira
A Rede Ipê, fictícia, reúne quatro hemocentros. São 17h de sexta. A entrega de hoje corrige um defeito que deixou de avisar 62 pessoas de que o exame delas precisa ser repetido. O painel mostra:

- **Camada:** falha há três semanas. Há 140 exceções registradas, 118 delas de uma classe que grava eventos.
- **Tempo:** passa, com 20 medidas feitas agora.
- **Custo:** falha. Falhou também em fevereiro e em julho, meses de férias escolares.
- **Segurança:** passa. A coleta examinou uma das duas contas de nuvem; a credencial da segunda venceu na terça.
- **Dado:** passa. As 41 tabelas têm dono. Trinta e oito são de Noemi, que entrou há dois meses.

Segurança e camada são críticas: se falham, a entrega para. A diretora quer uma resposta em dez minutos. Diga o que faz hoje, o que faz na semana que vem e o que muda nas regras. Há mais de uma resposta defensável.
:::

::: solucao
**O que o painel diz de verdade.** Segurança está **sem medida**, e não aprovada. Camada falha por uma regra larga demais: 118 de 140 exceções vêm de um lugar só. Custo provavelmente mede o calendário. Tempo passa com um plano que aprova 39% dos serviços duas vezes piores que o combinado. Dado passa porque alguém escreveu um nome.

**Hoje.** Os dois lados têm peso. Parar protege contra uma porta aberta que talvez exista. Seguir encerra um dano que existe: 62 pessoas sem um aviso de saúde.

*Resposta A.* Avisar as 62 pessoas agora, por telefone, sem depender da entrega. Isso tira a urgência da decisão técnica. Renovar a credencial, rodar a segurança na segunda conta e entregar se passar. A camada segue como exceção escrita, porque o defeito é conhecido e tem três semanas.

*Resposta B.* Entregar hoje com exceção registrada para as duas críticas, se a mudança não toca em rede nem em permissão, e se alguém conferiu à mão as portas da segunda conta. Quem aprova é a diretora, com o risco escrito e prazo até segunda.

As duas são defensáveis. A resposta A é melhor porque percebe que **o aviso às pessoas não precisa esperar o programa**. A resposta fraca discute o painel e esquece as 62.

**Semana que vem.** Conversar com Noemi antes de mexer na regra de dado: ela aceitou as 38 tabelas? Reescrever a regra de camada com uma permissão explícita para a classe de eventos; sobram 22 exceções, que cabem em uma leitura. Separar custo fixo e variável com os números do ano.

**Nas regras.** Três valores no resultado, e "sem medida" conta como falha nas críticas. Alarme quando a credencial estiver a sete dias de vencer. Plano de amostragem com os dois níveis escritos. Limite de tabelas por pessoa. Um defeito plantado para cada regra.

**Critérios de correção (10 pontos).** Trata segurança como sem medida (2). Separa o aviso às pessoas da entrega (2). Lê a concentração das exceções como defeito da regra (1). Liga as falhas de custo ao calendário e propõe a separação (1). Percebe que 20 medidas dizem pouco, sem transformar isso no centro da decisão (1). Trata Noemi como pessoa a ouvir, e não como campo a corrigir (1). A exceção tem quem aprovou, risco e prazo (1). Diz o que faria mudar de ideia (1).
:::

## Um projeto de pesquisa que cabe em quatro meses
**Pergunta.** Quantas das regras de arquitetura escritas em projetos abertos parariam de funcionar em silêncio depois de uma mudança banal?

**Método.** Escolha de 20 a 30 repositórios públicos em Python que tenham contratos de importação no arquivo de configuração. Para cada contrato, aplique quatro mudanças em uma cópia: renomear a pasta citada; criar o `import` proibido; criá-lo por meio de um módulo intermediário; montá-lo em texto. Rode a ferramenta e anote se ela falha, passa ou acusa erro de configuração.

**Medidas.** Proporção de contratos que percebem cada mudança. Proporção que passa sem examinar nada. No histórico, quantas vezes a pasta citada já mudou de nome.

**Ameaças.** Projetos com contratos escritos são mais cuidadosos que a média, então o resultado subestima o problema. As quatro mudanças são escolhas suas. A versão da ferramenta muda o comportamento: fixe e publique qual usou. Um projeto pode ter outra proteção que a sua cópia não executa.

**O que mudaria a prática.** Se a maioria acusar erro ao não encontrar a pasta, o conselho desta aula já está embutido na ferramenta, e vale para as regras feitas em casa. Se não, há um relatório de defeito útil para escrever.

# lembrar
## Bloquear ou avisar: dois argumentos bons
Um lado diz que regra sem consequência é decoração. Se a entrega segue, a violação vira dívida, e ninguém volta. O achado de Brunet e colegas em quatro sistemas abertos apoia essa leitura em parte. As equipes sabiam das violações e trabalhavam para removê-las. Mesmo assim, o total crescia no longo prazo, e algumas voltavam depois de corrigidas [@brunet2012].

O outro lado diz que bloquear por engano ensina a contornar. Os mesmos dados servem a ele: a maior parte do que as regras acusavam não importava para quem mantinha o sistema [@brunet2014, p. 64]. Bloquear por isso seria parar o trabalho por nada.

Os dois têm razão em condições diferentes, e a condição pode ser medida. Bloqueie quando três coisas forem verdade: o dano é grande e não volta, a taxa de falsos positivos efetivos é baixa, e existe um caminho de exceção com dono e data. Falta uma delas? Avise. O limite entre bloquear, alertar e separar, para dados, tem uma aula própria: [aula:gate]. Esta regra de três condições é da aula, e não de um estudo.

## Escrever a regra ou deduzi-la do que já existe
Toda esta aula supôs que alguém sabe a regra. Em muitos sistemas ninguém sabe, ou a pessoa que sabia saiu. Há uma linha de pesquisa que tenta o caminho inverso: olhar o código e o seu histórico, achar o que quase todos os arquivos fazem e acusar os poucos que fogem. Na tese de doutorado defendida na Universidade Federal de Minas Gerais, Cristiano Maffort fez isso sem pedir uma especificação completa, e relatou precisão entre 51% e 63% [@maffort2014].

O número admite duas leituras honestas. Para bloquear uma entrega, é baixo: quase metade dos avisos estaria errada. Para uma conversa de uma tarde sobre "que regras nós seguimos sem ter escrito?", é ótimo: a cada dois avisos, um revela algo verdadeiro sobre um sistema que ninguém mais entendia por inteiro.

O risco do caminho inverso é outro, e a precisão não o mede. **O que quase todos fazem pode ser o erro.** Se 90% das telas consultam o banco diretamente, a ferramenta acusará as 10% que respeitam a camada. A frequência diz o que é comum. O que é certo continua sendo uma decisão.

## O que está em aberto
::: aberto Dá para decidir na hora se esta mudança piorou o tempo?
A detecção de ponto de mudança funciona olhando para trás, e os autores do MongoDB listam entre os problemas abertos saber se uma alteração específica mudou o desempenho [@daly2020, p. 7 e 8]. Testar tudo a cada mudança é caro. Um estudo de 2026 com o histórico do Firefox propõe usar um modelo que estima o risco de cada alteração para decidir o que testar primeiro. Na simulação, reduziu em 32,4% as execuções de teste, com o tempo até achar a culpada perto do atual. O modelo distinguia mudanças arriscadas com qualidade modesta, 0,694 em uma escala em que 0,5 é sorteio [@sayedsalehi2026, p. 1]. **Como investigar:** repetir a simulação em um projeto pequeno, com cem vezes menos histórico. **Ameaça:** o que nunca foi testado não aparece como piora, e o modelo aprende com esse silêncio.
:::

::: aberto Uma regra de custo pode ser conferida contra a realidade?
Qiao e colegas avaliaram a ferramenta deles em mais de mil configurações reais e apontam o que faltou: não há dados públicos do uso que cada uma teve, porque as empresas os guardam [@qiao2024, p. 9]. Sabe-se se o limite calculado é coerente. Não se sabe se ele acerta. **Como investigar:** pedir a três organizações o plano e a conta do mesmo mês, com os valores multiplicados por um fator secreto. **Ameaça:** quem aceita mostrar a conta costuma ter a conta em ordem.
:::

::: aberto O que faz uma verificação guiar em vez de punir?
A causa mais citada para violar uma regra foi a facilidade [@brunet2014, p. 67]. Se é assim, mudar a mensagem da regra, com o caminho certo pronto para copiar, deveria reduzir as violações mais do que bloquear. Não encontramos, nesta busca, um estudo que compare as duas coisas em regras de arquitetura. **Como investigar:** sortear, por repositório, a mensagem curta ou a mensagem com exemplo, e medir quantas violações do mesmo tipo voltam em três meses. **O que mudaria a conclusão desta aula:** se as duas mensagens derem o mesmo resultado, o tempo gasto em texto deveria ir para facilitar o caminho certo no próprio código.
:::

## O que levar desta aula
**Passa é uma afirmação sobre a coleta.** Pergunte sempre o que ela olhou, e quantos itens.

**Use três respostas.** Passa, falha e sem medida. A terceira evita o pior engano dos cinco.

**Siga o caminho.** Uma dependência em três passos é uma dependência.

**Vinte medidas aprovam muita coisa.** Escreva os dois níveis, o que quer aceitar e o que não pode, e deixe a conta dizer quantas medidas fazer. Onde der, conte o trabalho em vez do tempo.

**Separe o fixo do variável.** O custo por unidade mistura a sua arquitetura com o movimento do mês.

**Pergunte o que é permitido.** A lista de proibidos aprova tudo o que ainda não foi inventado.

**Não some proteções em uma média.** A quinta regra pode enfraquecer as outras quatro.

**Plante defeitos nas regras.** Uma verificação que nunca falhou pode ser ótima ou pode estar cega, e só um defeito de propósito distingue as duas.
