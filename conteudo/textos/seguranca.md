# ideia
## O certo passa a ser o que existia ontem
Todo teste compara o que saiu com o que deveria sair. A parte que sabe a resposta esperada chama-se **oráculo**. Em um teste comum, o oráculo é a regra: alguém leu o contrato e sabe que 15 minutos não pagam. No código antigo, ninguém sabe a regra. A saída desta aula é trocar de oráculo: quem responde é o próprio programa, na versão de antes.

::: definicao Teste de caracterização
Seja $f$ uma função em uso, $X$ um conjunto finito de entradas e $O$ uma forma de observar o que acontece quando $f$ roda. A **foto** é o conjunto de pares $(x, O(f, x))$ para $x \in X$. Um **teste de caracterização** executa a versão nova $g$ nas mesmas entradas e falha se $O(g, x) \ne O(f, x)$ para algum $x \in X$.
:::

A definição, formulada para esta aula, expõe as três escolhas que decidem se a rede segura: **quais entradas** ($X$), **o que observar** ($O$) e **o que conta como igual** (o sinal $\ne$). A primeira passada tratou da primeira escolha. As outras duas causam boa parte dos problemas em sistemas reais.

## Quem deu nome a isso
Em 2002, Michael Feathers publicou um texto de doze páginas sobre código legado. Nele, o que separa código legado do resto não é a idade, é a falta de testes [@feathers2002, p. 1]. A proposta é uma *coberta de testes*: um conjunto que cria um invariante sobre uma área pequena do sistema. O comportamento correto passa a ser definido pelo que o código fazia ontem, e não por um padrão externo. Se a coberta revelar um resultado que o sistema não deveria dar, isso é tratado depois, em separado [@feathers2002, p. 2].

O livro que ele publicou em seguida trocou o nome para *characterization test* e o define, no glossário, como o teste escrito para documentar o comportamento atual e preservá-lo enquanto o código muda [@feathers2004]. Outras comunidades chegaram à mesma ideia por caminhos próprios:

| Nome | O que guarda | Onde se usa mais |
|---|---|---|
| Teste de caracterização | respostas escolhidas de uma parte do código | antes de mexer em código sem testes |
| *Golden master* | uma saída inteira, aprovada uma vez | relatórios, arquivos, compiladores |
| *Snapshot* | uma saída gravada pela ferramenta de teste | telas e respostas de API |
| Teste de regressão | qualquer teste antigo que ainda deve passar | a cada entrega |

## Onde ele fica no mapa dos oráculos
Barr, Harman, McMinn, Shahbaz e Yoo organizaram a pesquisa sobre oráculos em uma revisão de 2015. Eles separam o oráculo **especificado**, que vem de uma descrição formal, o **derivado**, que vem de outra fonte, como uma versão anterior ou um conjunto de execuções, o **implícito**, que reconhece falhas evidentes como uma queda, e o caso em que sobra para uma **pessoa** decidir. A comparação entre versões aparece entre os derivados [@barr2015, p. 7, 13].

A classificação explica um limite. Um oráculo derivado sabe se mudou. Não sabe se está certo, e nenhum capricho na escolha das entradas dará a ele esse conhecimento. Elaine Weyuker já tratava em 1982 dos programas para os quais não existe oráculo, ou para os quais verificar a resposta custa um tempo fora do comum [@weyuker1982]. Código herdado sem documentação costuma ser desse tipo.

## Vizinhos com que se confunde
**Teste de unidade da regra.** Diz o que *deveria* acontecer e serve de documento. A foto diz o que *acontece*. Se você conhece a regra, escreva o primeiro.

**Teste baseado em propriedade.** Verifica uma afirmação geral, como "a taxa nunca diminui com o tempo". Pode acusar um erro que a foto preserva. Os dois se completam.

**Execução lado a lado em produção.** As duas versões recebem os pedidos reais, e as respostas são comparadas. É a mesma definição, com $X$ escolhido pelos clientes. Ela faz parte da troca gradual, assunto de [aula:paralela].

# imagine
A restauradora ensina a regra mais difícil de seguir: registrar a pedra que parece errada *sem corrigi-la*. Quem conserta e desmonta ao mesmo tempo não sabe mais o que mudou por decisão e o que mudou por acidente.

A analogia engana porque o mosaico inteiro cabe em uma foto. Um programa, não. A função do estacionamento tem uma resposta para cada minuto possível, e a foto da aula guarda seis delas. É como fotografar seis pedras e torcer pelo resto. Quase tudo o que esta aula tem de difícil está em escolher as pedras.

Ela esconde ainda o que não aparece na superfície. A foto do mosaico não mostra a cola. A de uma função não mostra o e-mail que ela mandou, a linha que gravou no banco nem a ordem em que fez as duas coisas, a menos que você decida olhar para lá.

# preveja
## "Passou por todas as linhas" não quer dizer "protegido"
Há um palpite comum: se os testes executam 100% das linhas, a rede está fechada. O programa abaixo tira duas fotos da função da aula. Cada uma passa pelas cinco linhas de dentro. Depois ele troca `<=` por `<`, o engano da parte "Quebre de propósito", e pergunta quem percebeu.

```python rodar
import sys


def taxa(minutos):
    if minutos <= 15:
        return 0
    if minutos > 120:
        return 20
    return 5 + minutos // 60 * 3


def taxa_trocada(minutos):
    if minutos < 15:
        return 0
    if minutos > 120:
        return 20
    return 5 + minutos // 60 * 3


def linhas_visitadas(funcao, entradas):
    vistas = set()

    def espiar(quadro, evento, _):
        if quadro.f_code is funcao.__code__ and evento == "line":
            vistas.add(quadro.f_lineno - funcao.__code__.co_firstlineno)
        return espiar

    sys.settrace(espiar)
    for m in entradas:
        funcao(m)
    sys.settrace(None)
    return len(vistas)


for foto in ([10, 60, 200], [15, 16, 120, 121]):
    muda = [m for m in foto if taxa(m) != taxa_trocada(m)]
    print(foto, "linhas:", linhas_visitadas(taxa, foto), "de 5, acusa:", muda)
```

A cobertura é a mesma, e uma das redes tem um buraco do tamanho exato do defeito. Cobertura mede por onde a execução *passou*. Não mede se alguém *olharia* para um resultado diferente. Ela é confiável em uma direção: linha não visitada é linha sem rede.

## O que o dado diz sobre cobertura
Laura Inozemtseva e Reid Holmes montaram 31 mil conjuntos de testes para cinco sistemas Java, o maior com 724 mil linhas, sorteando testes entre os que já existiam. Mediram a cobertura e a capacidade de perceber defeitos plantados [@inozemtseva2014, p. 1, 4]. Sem controlar o tamanho do conjunto, a relação parecia forte. Em um dos sistemas, a correlação ficava entre 0,80 e 0,85, e caiu para praticamente zero quando se compararam conjuntos com o mesmo número de testes. Em outro, a queda foi menor, para algo entre 0,46 e 0,85 [@inozemtseva2014, p. 7]. A conclusão deles: cobertura baixa pode indicar rede insuficiente, cobertura alta não indica rede eficaz, e fixar um valor como meta dificilmente produz bons testes [@inozemtseva2014, p. 8].

É a armadilha do tamanho que você viu em [aula:cheiro], agora do lado dos testes: conjunto maior cobre mais *e* percebe mais.

## Doze anos depois, a resposta depende da pergunta
Em 2026, Zhao, Zhou e Cohen repetiram o estudo com mais de 100 mil testes escritos por onze modelos de linguagem. Chegaram a outro resultado: o tamanho quase não explicava a relação, e cobertura e mutação ajudavam a prever a descoberta de defeitos reais, *desde que* o código entregue ao modelo pudesse ser considerado correto. Quando o código já podia ter o defeito, a cobertura deixava de ser confiável [@zhao2026, p. 18].

Quem tem razão? Os autores apontam a diferença de método. O estudo de 2014 sorteava testes de um grande depósito, e um sorteio maior junta mais pedaços. No de 2026, cada conjunto nascia para um método só, e o tamanho seguia a necessidade [@zhao2026, p. 18-19]. A caracterização está mais perto do segundo caso: poucos testes, feitos para um trecho, tomando o presente como correto *por decisão*. Aqui a cobertura informa. Ela avalia a sua rede, e continua sem dizer nada sobre o sistema estar certo.

# rodar
## Quanto vale cada entrada
A aula diz que seis entradas bem escolhidas valem mais do que mil no meio. Dá para medir. Um **mutante** é uma cópia do programa com uma alteração pequena e proposital: um `<=` que vira `<`, um 15 que vira 16, uma soma que vira subtração. Uma foto percebe o mutante quando ao menos uma resposta muda. O programa cria todos os mutantes de uma lista de trocas e compara quatro fotos.

```python rodar
import ast
import random

FONTE = """
def taxa(minutos):
    if minutos <= 15:
        return 0
    if minutos > 120:
        return 20
    return 5 + minutos // 60 * 3
"""
TROCAS = {
    ast.LtE: [ast.Lt, ast.Gt],
    ast.Gt: [ast.GtE, ast.LtE],
    ast.Add: [ast.Sub],
    ast.Mult: [ast.Add],
    ast.FloorDiv: [ast.Mult],
}


def montar(arvore):
    espaco = {}
    exec(compile(ast.fix_missing_locations(arvore), "taxa", "exec"), espaco)
    return espaco["taxa"]


def mutantes():
    total = sum(1 for _ in ast.walk(ast.parse(FONTE)))
    for i in range(total):
        no = list(ast.walk(ast.parse(FONTE)))[i]
        if isinstance(no, ast.Constant):
            opcoes = [no.value - 1, no.value + 1]
        elif isinstance(no, ast.Compare):
            opcoes = TROCAS[type(no.ops[0])]
        elif isinstance(no, ast.BinOp):
            opcoes = TROCAS[type(no.op)]
        else:
            continue
        for nova in opcoes:
            arvore = ast.parse(FONTE)
            alvo = list(ast.walk(arvore))[i]
            if isinstance(alvo, ast.Constant):
                alvo.value = nova
            elif isinstance(alvo, ast.Compare):
                alvo.ops = [nova()]
            else:
                alvo.op = nova()
            yield montar(arvore)


def medir():
    original = montar(ast.parse(FONTE))
    lista = list(mutantes())
    sorteio = random.Random(5)
    fotos = {
        "seis nos limites": [15, 16, 59, 60, 120, 121],
        "seis sorteadas": sorteio.sample(range(1441), 6),
        "cem sorteadas": sorteio.sample(range(1441), 100),
        "todas as 1.441": range(1441),
    }
    for nome, foto in fotos.items():
        pegos = sum(any(original(m) != g(m) for m in foto) for g in lista)
        print(f"{nome:17} percebe {pegos} de {len(lista)} mutantes")


medir()
```

Seis entradas nos limites percebem todos os 21. Seis sorteadas percebem 4. Cem sorteadas ainda deixam 7 passarem. O sorteio não tem culpa: um limite deslocado de 1 minuto altera a resposta em **um** minuto entre 1.441, e é preciso acertar nele.

Feathers já recomendava as duas metades disso em 2002: começar pelos valores de limite e depois *alterar o código de propósito* para ver o que muda na saída, o que dá ideias de novos testes [@feathers2002, p. 10]. A ferramenta de mutação automatiza a segunda metade.

## A conta do sorteio
Se a versão nova difere em uma proporção $p$ das entradas, a chance de $n$ entradas sorteadas não perceberem nada é $(1 - p)^n$. Para perceber com 95% de confiança:

$$ n \ge \frac{\ln 0{,}05}{\ln (1 - p)} \approx \frac{3}{p} $$

A aproximação vem de $\ln 0{,}05 \approx -3$ e de $\ln(1 - p) \approx -p$ para $p$ pequeno. Lida ao contrário, ela responde à pergunta que se faz depois de comparar versões com pedidos reais: se $n$ pedidos deram respostas iguais, o que se pode afirmar? Que a proporção de pedidos diferentes é, com 95% de confiança, de no máximo cerca de $3/n$.

```python rodar
import math


def quantas(proporcao, confianca=0.95):
    return math.ceil(math.log(1 - confianca) / math.log(1 - proporcao))


for nome, p in {"1 em 20": 1 / 20, "1 em 1.000": 1 / 1000, "1 minuto dos 1.441": 1 / 1441}.items():
    print(f"diferença em {nome}: {quantas(p)} entradas sorteadas")
for n in [100, 1000, 100_000]:
    print(f"{n} iguais: diferença de até {1 - 0.05 ** (1 / n):.4%}")
```

```svg alt="Curva que sobe devagar de zero até 95 por cento em 4.316 entradas sorteadas. Um ponto verde no alto à esquerda marca duas entradas nos limites, que percebem sempre" legenda="Chance de perceber uma diferença em um único minuto entre 1.441. O ponto verde usa as duas entradas vizinhas do limite deslocado. A curva azul depende da sorte."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M56 30V190H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M56 47.5H376" stroke="#64748b" stroke-width="2" stroke-dasharray="5 5"/><polyline points="56,190.0 72,166.1 88,146.0 104,129.1 120,114.9 136,103.0 152,92.9 168,84.5 184,77.4 200,71.5 216,66.4 232,62.2 248,58.7 264,55.7 280,53.2 296,51.1 312,49.3 328,47.8 344,46.6 360,45.5 376,44.7" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="332" cy="47.5" r="6" fill="#facc15"/><text x="326" y="76" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">4.316</text><circle cx="59" cy="40" r="7" fill="#34d399"/><text x="72" y="32" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">2 nos limites</text><text x="48" y="54" font-size="15" fill="#a9b7c6" text-anchor="end">95%</text><text x="48" y="195" font-size="15" fill="#a9b7c6" text-anchor="end">0%</text><text x="160" y="115" font-size="15" fill="#6aaeff" text-anchor="start">entradas sorteadas</text><text x="56" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="216" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">2.500</text><text x="366" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">5.000</text><text x="216" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">número de entradas</text></svg>
```

Compare: 4.316 sorteios para o que duas entradas bem colocadas resolvem. O sorteio ganha em outra situação, quando você não sabe onde estão os limites. E a garantia do $3/n$ tem uma condição que se esquece com frequência: os pedidos do teste precisam vir da mesma mistura que os pedidos futuros. Cem mil pedidos de terça-feira não dizem nada sobre o fechamento do mês.

## Se der para fotografar tudo, fotografe
Repare na última linha da tabela de mutantes. O domínio inteiro da função tem 1.441 entradas, e percorrê-lo leva um instante. Antes de escolher com cuidado, conte quantas entradas existem. Sete dias da semana vezes três tipos de cliente vezes duas moedas são 42 casos. Não há motivo para amostrar 42.

O que obriga a escolher é a combinação: valores contínuos, textos livres, sequências de operações. Aí vale cruzar os métodos: limites para o que você consegue ler no código, sorteio para o que você não sabe, pedidos reais para o que ninguém imaginaria.

## De onde tirar as entradas reais
Um registro das chamadas que o sistema já recebe é a fonte mais rica. Em 2002, a sugestão era interceptar chamadas sem alterar o código, gravar os resultados, reorganizar e comparar de novo [@feathers2002, p. 12]. A tese de Gabriel Darbord, defendida na Universidade de Lille em dezembro de 2025, transforma essa ideia em ferramenta. Cada execução observada, com entrada e saída, vira um teste que repete a entrada e confere a saída, escrito como código legível. O parceiro industrial migrava sistemas Java sem testes, e a abordagem foi avaliada em Java e em Pharo [@darbord2025, resumo].

A tese faz uma crítica que vale para qualquer gerador que busca cobertura: testes feitos assim podem preservar comportamento incidental, que ninguém usa [@darbord2025, p. 13]. E declara os próprios limites: guardar objetos complexos e lidar com estado externo continua difícil, e a legibilidade foi avaliada por comentários informais da equipe parceira [@darbord2025, p. 74, 78].

Há um cuidado que a técnica não dispensa. Registro de produção contém dado de gente. Troque nomes, documentos e valores antes de guardar a foto no repositório, e confirme que a troca não apaga o caso que interessava. O tratamento desses dados é assunto de [aula:lgpd].

# linhas
## O que uma foto pode e não pode provar
Comece pelo que é impossível, porque a prova é curta e evita promessas.

::: teorema Nenhuma foto finita é suficiente sozinha
Seja $f$ uma função sobre um domínio com mais entradas do que a foto $X$. Existe $g \ne f$ que passa no teste de caracterização.
:::

::: demonstracao
Escolha uma entrada $z$ fora de $X$. Defina $g(x) = f(x)$ para todo $x \ne z$ e $g(z)$ igual a qualquer valor diferente de $f(z)$. Em $X$ as duas coincidem, e o teste passa. Fora de $X$ elas diferem em $z$.
:::

Alguém pode sugerir um verificador que analise os dois programas e decida se são equivalentes. Para programas quaisquer, ele não existe. É consequência do teorema de Rice, de 1953: nenhuma propriedade não trivial do que os programas calculam pode ser decidida por um procedimento geral [@rice1953]. "Calcula o mesmo que $f$" é uma dessas propriedades.

Então por que a rede funciona? Porque a versão nova não é uma função qualquer. Ela foi escrita por alguém que tentava fazer a mesma coisa. Se soubermos algo sobre a *forma* que ela pode ter, uma foto pequena volta a ser suficiente.

## Quando poucas entradas provam tudo
A taxa do estacionamento é uma função em degraus: fica parada e, de vez em quando, salta. Diga que há um **salto** em $m$ quando $f(m) \ne f(m + 1)$.

::: teorema A foto dos saltos
Sejam $f$ e $g$ funções sobre os inteiros de $0$ a $N$. Suponha que $f$ tem exatamente $k \ge 1$ saltos, e que $g$ tem no máximo $k$. Se $g$ e $f$ concordam nas duas entradas vizinhas de cada salto de $f$, então $g = f$ em todo o domínio.
:::

::: demonstracao
Em cada salto $m$ de $f$, temos $g(m) = f(m) \ne f(m+1) = g(m+1)$, e portanto $g$ também salta em $m$. São $k$ saltos distintos, e $g$ tem no máximo $k$, logo os saltos de $g$ são exatamente os de $f$. Entre dois saltos consecutivos, antes do primeiro e depois do último, as duas funções são constantes. Cada um desses trechos contém uma entrada vizinha de um salto, em que as duas concordam. Funções constantes que concordam em um ponto do trecho concordam nele todo.
:::

Com $k$ saltos, $2k$ entradas são suficientes, por maior que seja $N$. A hipótese sobre $g$ é a parte que você precisa defender em uma revisão: "a versão nova não inventou degraus". Olhando para ela, dá para conferir.

## A foto da aula tem um buraco
Agora aplique o teorema à foto que usamos. Ela tem seis entradas, e a função tem mais saltos do que os números escritos no código sugerem.

```python rodar
def taxa(minutos):
    if minutos <= 15:
        return 0
    if minutos > 120:
        return 20
    return 5 + minutos // 60 * 3


def por_tabela(minutos):
    if minutos <= 15:
        return 0
    if minutos < 60:
        return 5
    if minutos < 90:
        return 8
    return 11 if minutos <= 120 else 20


def achar_saltos(funcao, ate):
    return [m for m in range(ate) if funcao(m) != funcao(m + 1)]


foto = [15, 16, 59, 60, 120, 121]
print("a foto acusa:", [m for m in foto if taxa(m) != por_tabela(m)])
saltos = achar_saltos(taxa, 1440)
print("saltos depois de:", saltos)
completa = sorted({x for m in saltos for x in (m, m + 1)})
print("foto dos saltos:", completa)
print("ela acusa:", [m for m in completa if taxa(m) != por_tabela(m)])
```

Há quatro saltos, e não três. O código mostra 15, 60 e 120, mas a divisão `minutos // 60` salta em *cada múltiplo* de 60, e o 120 é um deles. A foto tem o 120 e não tem o 119. Assim, uma versão que cobra 11 a partir de 90 minutos, em vez de 120, passa pela rede e cobra errado de quem fica entre uma hora e meia e duas horas.

```svg alt="Degraus da taxa com seis pontos amarelos nas entradas da foto. Entre 90 e 119 minutos, uma faixa vermelha mostra a versão errada, cobrando 11 em vez de 8, sem ponto amarelo dentro. Um círculo vazio marca o 119" legenda="A linha azul é a função antiga, a vermelha tracejada é a versão errada. Nenhum ponto cheio cai na faixa, e por isso a foto não acusa. O círculo vazio, em 119, é a entrada que faltou."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M46 24V196H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="244" y="97" width="64" height="99" fill="#fb8b8b" fill-opacity=".22"/><path d="M46 196H79" stroke="#6aaeff" stroke-width="4"/><path d="M81 156H176" stroke="#6aaeff" stroke-width="4"/><path d="M178 132H308" stroke="#6aaeff" stroke-width="4"/><path d="M310 108H314" stroke="#6aaeff" stroke-width="4"/><path d="M312 36H376" stroke="#6aaeff" stroke-width="4"/><path d="M244 108H310" stroke="#fb8b8b" stroke-width="4" stroke-dasharray="7 4"/><circle cx="79" cy="196" r="6" fill="#facc15"/><circle cx="81" cy="156" r="6" fill="#facc15"/><circle cx="176" cy="156" r="6" fill="#facc15"/><circle cx="178" cy="132" r="6" fill="#facc15"/><circle cx="310" cy="108" r="6" fill="#facc15"/><circle cx="312" cy="36" r="6" fill="#facc15"/><circle cx="308" cy="132" r="7" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><text x="322" y="138" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">119</text><text x="266" y="89" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">faixa errada</text><text x="38" y="201" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="38" y="161" font-size="15" fill="#a9b7c6" text-anchor="end">5</text><text x="38" y="137" font-size="15" fill="#a9b7c6" text-anchor="end">8</text><text x="38" y="113" font-size="15" fill="#a9b7c6" text-anchor="end">11</text><text x="38" y="41" font-size="15" fill="#a9b7c6" text-anchor="end">20</text><text x="79" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">15</text><text x="178" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">60</text><text x="244" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">90</text><text x="310" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">120</text><circle cx="60" cy="240" r="6" fill="#facc15"/><text x="72" y="245" font-size="15" fill="#e6edf3" text-anchor="start">entradas da foto</text><text x="384" y="245" font-size="15" fill="#a9b7c6" text-anchor="end">minutos</text></svg>
```

O caso ensina duas coisas. A primeira: na parte anterior, essa mesma foto percebeu 21 de 21 mutantes. Nota máxima em mutação quer dizer que ela percebe *aquelas* alterações. Quem reescreve de outro jeito erra de outro jeito. A segunda: procure os limites no **comportamento**, e não só no texto do código. Se a função é barata, faça como o programa e peça a ela os próprios saltos.

Achar limites por medição é uma linha de pesquisa ativa. Dobslaw, Feldt e Gomes de Oliveira Neto propõem procurar pares de entradas muito próximas com saídas muito distantes e mostrá-los a quem testa. Em quatro programas, uma busca ampla com uma medida rápida já achava candidatos úteis [@dobslaw2023, p. 1-2]. Eles também resumem uma disputa antiga: um estudo inicial favorecia o sorteio, e trabalhos posteriores, entre eles o de Reid em um projeto real, viram os limites acharem mais defeitos [@dobslaw2023, p. 3]. O programa de mutantes mostra como os dois lados podem ter razão. Tudo depende de os defeitos morarem em um ponto ou em uma região larga.

## Escolher o que observar
O `return` é a parte visível do comportamento. Uma função que cobra um cartão faz coisas que importam mais do que o valor que devolve. O fotógrafo abaixo guarda três tipos de observação: o que saiu, o erro que subiu e as chamadas feitas para fora, na ordem.

```python rodar
def cobrar(cartao, valor, enviar, avisar):
    if valor <= 0:
        raise ValueError("valor inválido")
    if enviar(cartao, valor):
        avisar("pago")
        return True
    avisar("recusado")
    return False


def fotografar(funcao, casos):
    foto = {}
    for nome, (cartao, valor, resposta) in casos.items():
        chamadas = []

        def enviar(c, v):
            chamadas.append(("enviar", c, v))
            return resposta

        def avisar(texto):
            chamadas.append(("avisar", texto))

        try:
            saida = ("devolveu", funcao(cartao, valor, enviar, avisar))
        except Exception as erro:
            saida = ("falhou", type(erro).__name__, str(erro))
        foto[nome] = [saida, *chamadas]
    return foto


casos = {"aceito": ("A1", 50, True), "recusado": ("A1", 50, False), "zero": ("A1", 0, True)}
for nome, visto in fotografar(cobrar, casos).items():
    print(nome, visto)
```

Sem a lista de chamadas, uma versão que avisa "pago" antes de cobrar daria a mesma foto. Com ela, a troca de ordem aparece. O preço é a rigidez: quanto mais você observa, mais mudanças inofensivas derrubam o teste. Observe o que alguém de fora notaria. A ordem entre cobrar e avisar, sim. A ordem entre duas leituras do mesmo dado, em geral, não.

## Quando a resposta depende do que veio antes
Até aqui, cada entrada era uma chamada isolada. Muito código guarda estado: saldo, carrinho, contador. Para ele, a entrada da definição não é uma chamada, é uma **sequência** de chamadas. O exemplo é uma catraca. No programa antigo, cada recarga soma 2 passagens. Na versão nova, alguém trocou a soma por uma atribuição. O programa compara todas as sequências, das curtas para as longas.

```python rodar
from itertools import product


class Antigo:
    def __init__(self):
        self.saldo = 0

    def usar(self, acao):
        if acao == "carregar":
            self.saldo += 2
        elif self.saldo > 0:
            self.saldo -= 1
            return "abre"
        return "ok" if acao == "carregar" else "nega"


class Novo(Antigo):
    def usar(self, acao):
        if acao == "carregar":
            self.saldo = 2
            return "ok"
        return super().usar(acao)


def primeira_diferenca(ate):
    for tamanho in range(1, ate + 1):
        for passos in product(["carregar", "passar"], repeat=tamanho):
            a, b = Antigo(), Novo()
            if [a.usar(p) for p in passos] != [b.usar(p) for p in passos]:
                return tamanho, passos
        print(f"sequências de {tamanho}: iguais")


print(primeira_diferenca(6))
```

Todas as sequências de até quatro passos dão respostas iguais. A diferença só aparece na quinta ação: recarregar duas vezes e passar três. Quem fotografa cada operação "com saldo" e "sem saldo" cobre todas as linhas e não vê nada.

Dá para saber até que tamanho procurar? Para uma máquina com um número finito de estados, sim, e o argumento é bonito. Rode as duas versões juntas e acompanhe o *par* de estados. Se a versão antiga tem $a$ estados e a nova tem $b$, há no máximo $a \cdot b$ pares. Uma sequência mínima que revela a diferença nunca repete um par, porque o trecho entre as duas visitas poderia ser cortado e sobraria uma sequência menor com o mesmo final. Logo, se existe diferença, ela aparece em até $a \cdot b$ passos. O saldo da catraca não tem teto, e por isso o teorema não se aplica a ela como está. Limite o saldo a dez passagens e ele volta a valer.

## O que conta como igual
Resta a terceira escolha da definição. Com números quebrados, exigir igualdade exata produz alarmes por diferenças na última casa, e a saída usual é uma tolerância: aceite se a distância for de no máximo $\varepsilon$. Ela esconde uma armadilha.

::: lema A tolerância não passa adiante
"Estar a no máximo $\varepsilon$ de distância" não é transitivo. Se cada uma de $n$ versões seguidas fica a no máximo $\varepsilon$ da anterior, a última pode ficar a até $n\varepsilon$ da primeira.
:::

::: demonstracao
Pela desigualdade triangular, a distância entre a primeira e a última é no máximo a soma das $n$ distâncias, ou seja, $n\varepsilon$. O limite é atingido quando todas andam na mesma direção: tome respostas $0, \varepsilon, 2\varepsilon, \dots, n\varepsilon$.
:::

```python rodar
def versao(n):
    return lambda valor: round(valor * (1.10 + 0.004 * n), 4)


TOLERANCIA = 0.5


def perto(f, g, entradas):
    return all(abs(f(x) - g(x)) <= TOLERANCIA for x in entradas)


foto = [10, 50, 100]
original = versao(0)
for n in range(1, 5):
    anterior, atual = versao(n - 1), versao(n)
    print(
        f"versão {n}: perto da anterior? {perto(anterior, atual, foto)}, "
        f"perto da original? {perto(original, atual, foto)}, "
        f"em 100 dá {atual(100):.2f}"
    )
```

Cada versão passa quando comparada com a anterior. A segunda já falha contra a original, e a quarta cobra 1,60 a mais em cada 100. A consequência é uma regra de processo: compare sempre com a foto *original*, e não com a da semana passada. Em dinheiro, prefira guardar centavos inteiros e exigir igualdade. A tolerância fica para medidas físicas e cálculos em que a última casa não tem significado, com o motivo escrito ao lado do número.

## O lugar onde a rede se prende
Feathers define *seam*, o ponto de troca, como um lugar em que você pode alterar o comportamento do programa sem editar aquele lugar [@feathers2005]. No desafio da aula, a linha que escreve a hora ficou intacta, e a troca acontece na chamada.

```svg alt="Uma caixa chamada recibo com um encaixe amarelo do lado. Uma linha cheia liga o encaixe a um relógio de ponteiros, em produção. Outra, tracejada, liga a um relógio parado em 9 horas, no teste" legenda="A caixa é a mesma nos dois casos. O que muda é o que se liga ao encaixe amarelo: o relógio de verdade ou um parado."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="20" y="74" width="150" height="92" rx="10" fill="#16283d" stroke="#6aaeff" stroke-width="2"/><text x="95" y="110" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">recibo</text><text x="95" y="136" font-size="15" fill="#a9b7c6" text-anchor="middle">não muda</text><circle cx="184" cy="120" r="13" fill="#0f1419" stroke="#facc15" stroke-width="3"/><text x="170" y="58" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">ponto de troca</text><path d="M184 66V102" stroke="#facc15" stroke-width="2" stroke-dasharray="4 4"/><path d="M198 114C232 96 240 62 280 58" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M198 126C232 146 240 182 280 186" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="7 5"/><circle cx="318" cy="58" r="34" fill="#2a3139" stroke="#a9b7c6" stroke-width="2.5"/><path class="move" d="M318 58V36" stroke="#e6edf3" stroke-width="3" stroke-linecap="round"/><path d="M318 58H334" stroke="#e6edf3" stroke-width="3" stroke-linecap="round"/><circle cx="318" cy="180" r="34" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="318" y="186" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">09:00</text><text x="318" y="112" font-size="15" fill="#a9b7c6" text-anchor="middle">em produção</text><text x="318" y="236" font-size="15" fill="#34d399" text-anchor="middle">no teste</text></svg>
```

Em Python, três formas são comuns. Passar a dependência como parâmetro é a mais visível, e deixa a assinatura maior. Substituir o nome no módulo durante o teste não toca no código de produção, mas prende o teste ao *lugar* em que o nome foi importado. Herdar e sobrescrever o método que cria a dependência serve quando a classe constrói sozinha o que você quer trocar, e é o recurso que o texto de 2002 mostra em detalhe [@feathers2002, p. 7-8]. Prefira a primeira quando puder editar com segurança, e use as outras como andaime que será retirado. Inverter a dependência de vez é assunto de [aula:inverter].

Fica uma dúvida honesta: criar o ponto de troca já é mexer em código sem rede. Por isso ele deve ser a menor edição possível, daquelas em que comparar as duas versões na tela convence. E convém escolher bem onde. Feathers chama de **ponto de inflexão** uma interface estreita por onde passam todos os efeitos da área que vai mudar [@feathers2002, p. 3]. Uma rede presa ali dispensa dez pontos de troca. Ele observa um paradoxo simpático: esses pontos são mais comuns em código mal estruturado, que reaproveita pouco, e somem à medida que você o melhora [@feathers2002, p. 12].

O estado global é o adversário dessa escolha. Se a resposta depende de uma variável que outro teste alterou, a foto registra a ordem em que os testes rodaram [@feathers2002, p. 10]. Antes de fotografar, liste tudo o que a função lê e não recebe.

# quebre
## Um caso recente, do começo ao fim
Em dezembro de 2026, uma equipe holandesa publicou a troca de uma ferramenta em Visual Basic 6 que dimensiona máquinas para orçamentos. Não havia testes nem requisitos escritos, e poucas pessoas ainda sabiam explicar as regras. A equipe tinha o código e dez relatórios antigos. Os dez viraram testes de caracterização, e agentes de IA geraram a versão nova sob supervisão [@dovdon2026, p. 6-7, 9]. Dois acidentes do caso valem mais do que qualquer conselho.

**A foto em que dois valores coincidiam.** O programa antigo recebia uma temperatura pedida e, no relatório, imprimia a temperatura *alcançada*. A equipe classificou isso como defeito e fez a versão nova imprimir a pedida. Os testes passaram, porque nos dez relatórios as duas temperaturas eram iguais. O cliente percebeu, e pediu o comportamento antigo de volta. A decisão foi anotada, não foi feita, e escapou para a entrega seguinte. Só depois disso alguém criou um teste em que os dois valores eram diferentes [@dovdon2026, p. 8].

**A regra deduzida de poucos exemplos.** As capacidades dos equipamentos foram inferidas dos valores que apareciam nos dez relatórios. Uma faixa saiu subdimensionada, e só dezenove casos guardados para o fim, que ninguém tinha usado no desenvolvimento, revelaram o erro [@dovdon2026, p. 8].

As duas lições têm nome técnico. A primeira: uma entrada só separa dois comportamentos se neles as respostas *diferem*. Ao montar a foto, procure entradas em que quantidades parecidas tenham valores distintos: pedido e entregue, bruto e líquido, data da compra e data do pagamento. A segunda: guarde uma parte dos exemplos sem olhar. O que serviu para construir não serve para conferir. A análise de mutação feita no fim mostrou que mais de 1.500 testes verdes ainda deixavam passar esses dois erros [@dovdon2026, p. 8-9]. É um caso só, contado por quem o fez, e a equipe declara não ter medido o esforço.

## Quando a foto mente
**O relógio, o sorteio e a ordem.** Uma foto que muda sem o código mudar ensina o time a ignorar o alarme. Shamshiri e colegas geraram testes automaticamente para 357 defeitos reais de projetos Java, e 15,2% de todos os testes gerados eram instáveis: passavam ou falhavam conforme o ambiente [@shamshiri2015, p. 1]. O remédio é fixar o que varia no ponto de troca. Se não der, normalize antes de comparar: ordene a lista, troque o identificador por um rótulo. Cada normalização é um pedaço de comportamento que você declarou irrelevante. Escreva isso no teste.

**A foto grande demais.** Um arquivo de duas mil linhas percebe tudo e não explica nada. Quando falha, a pessoa vê trinta diferenças e aceita todas.

**A foto atualizada sem leitura.** Ferramentas de *snapshot* regravam a referência com um comando. É cômodo e perigoso. Se a versão nova regrava a foto na mesma entrega em que muda o código, a comparação deixa de existir. A regra que funciona é social: mudança de foto é mudança de comportamento e precisa de alguém que diga "sim, é isso".

## O verde ao lado do número errado
Uma foto pode registrar um erro de propósito e ainda assim incomodar, com razão, quem responde pelo resultado. A cena é composta e fictícia, com números inventados.

Um laboratório de análise de solo vai reescrever o cálculo que recomenda calcário. Ademir prepara a foto com 48 amostras antigas. Em quatro delas, todas com mais de 60% de argila, o programa recomenda 1,5 tonelada por hectare. O manual do laboratório pede 3. Ademir faz o que esta aula ensina: grava 1,5 como valor esperado e segue.

Ivone, a agrônoma, abre a revisão e vê quatro sinais verdes ao lado de um número que ela sabe estar errado. Escreve: "vocês estão assinando embaixo do erro". Ademir responde: "o teste não diz que está certo, diz que não mudou". Os dois repetem a frase três vezes, cada vez mais curta.

### O que cada um protege
Ivone assina os laudos com o registro profissional dela. Se um agricultor perder a safra, é o nome dela que aparece. Para ela, "esperado" quer dizer "aprovado".

Ademir já viu uma reescrita que consertava erros pelo caminho. Quando o total mudou, ninguém soube dizer se era conserto ou engano novo. Ele quer uma mudança de cada vez, e tem três semanas de prazo.

Socorro, que gerencia o laboratório, foi ao histórico e contou 212 laudos emitidos para solos assim, em dois anos. Ela não disse isso na revisão. Contou aos dois no corredor, depois.

### Deixar como está também é uma escolha
"Era assim antes" soa neutro. Uma metanálise de Yeung, Yay e Feldman, com 21 amostras, achou que o dano por omissão costuma ser julgado com menos rigor que o mesmo dano por ação. O efeito médio foi de 0,45, com intervalo de 0,14 a 0,77, maior em julgamentos de culpa do que em decisões, e com algum sinal de viés de publicação [@yeung2022]. Lemos o resumo. São julgamentos sobre situações descritas, e não equipes de software. A ponte é desta aula, e ela pede uma vigilância: antes da foto, ninguém ali sabia do erro. Depois dela, cada laudo novo com 1,5 sai **com** conhecimento.

| Caminho | Ganha | Perde |
|---|---|---|
| Corrigir dentro da reescrita | o número certo mais cedo | saber qual diferença é conserto e qual é engano |
| Gravar 1,5 e abrir um chamado | o prazo de Ademir | três semanas de laudos que a equipe sabe serem ruins |
| Gravar 1,5 com nome de erro conhecido, e tirar esses solos do cálculo automático | uma mudança por vez, sem laudo ruim novo | trabalho manual de Ivone |

Eles escolhem o terceiro. Chegam nove laudos desses por semana, e Ivone gasta 15 minutos em cada um. Em três semanas são 27 laudos, ou 6 horas e 45 minutos, que saem do tempo dela no campo. O teste muda de nome: os quatro casos vão para um grupo à parte, "erro conhecido", com a data, o valor do manual e o nome de quem decide. O verde continua lá, e já não se confunde com aprovação.

Na segunda semana aparece o que nenhum dos dois esperava. Uma nota de 2017 explica a metade: em solo muito argiloso, a dose era dividida em dois anos. O programa calculava a **primeira** aplicação, e uma troca de modelo do laudo apagou a frase "repetir no ano seguinte". O cálculo tinha um motivo. O documento é que mentia. Se Ademir tivesse dobrado o número na primeira tarde, o laudo passaria a mandar 3 toneladas de uma vez, contra a prática da casa.

Sobram os 212 laudos. Ivone quer avisar todo mundo. Socorro teme perder clientes, e avisa assim mesmo. Dois trocam de laboratório. A foto não causou essa perda. Ela tornou impossível continuar sem saber.

::: exercicio Escreva o que o teste não consegue dizer
A sua foto gravou um resultado que parece errado, e quem responde pela regra não é você. Escreva a mensagem a essa pessoa, em até seis frases.
:::
::: solucao
Uma versão: "Ivone, a foto do cálculo mostrou 1,5 tonelada para argila acima de 60%, e o manual pede 3. Gravei 1,5 porque preciso saber se a reescrita muda alguma coisa, e marquei como erro conhecido. Isso não é aprovação. Pode haver um motivo antigo que eu não achei; você conhece algum? Até você decidir, sugiro que esses laudos saiam do automático, e são uns nove por semana. Quem deve decidir sobre os que já foram entregues?"

**Correção, de 0 a 5.** Mostra os dois números e de onde vem cada um (1). Separa "registrado" de "aprovado" (1). Admite que o valor estranho pode ter motivo (1). Diz o que acontece com os casos novos enquanto a decisão não vem (1). Pergunta pelo que já foi entregue, em vez de esconder o assunto (1). Perde ponto quem corrige sozinho e avisa depois.
:::

**Um degrau acima.** Uma principal pede que todo valor esperado diga o que é: regra conferida, comportamento registrado ou erro conhecido com dono. Uma diretora olha para o corredor em que Socorro falou. Ela tinha pedido, em janeiro, "nenhuma surpresa até o fim da safra". Queria calma, e ensinou o laboratório a dar más notícias em voz baixa.

## O que se mediu sobre *snapshots*
Fujita e colegas estudaram 340 repositórios de JavaScript e ouviram 60 profissionais. Nos 249 em que deu para medir a cobertura, os testes comuns tinham mediana de 69,9%, os de *snapshot*, de 59,6%, e os dois juntos, de 86,7% [@fujita2026, p. 9]. Nos 51 em que deu para medir mutação, os dois tipos percebiam quantidades parecidas de mutantes, só que mutantes *diferentes*: 9,5% apenas pelo *snapshot*, 9,9% apenas pelos testes comuns, 12,4% pelos dois [@fujita2026, p. 10]. Entre as dificuldades, 28,3% citaram a revisão dos resultados, 21,7% os alarmes falsos, e 16,7% a facilidade de ignorar um problema e atualizar a foto por engano [@fujita2026, p. 18].

São repositórios com mais de 500 estrelas, em uma linguagem, e só 5,2% das pessoas convidadas responderam [@fujita2026, p. 2, 14]. O estudo apoia usar a foto *junto* com testes de regra. Não apoia trocar um pelo outro.

## Mutante serve de defeito?
Boa parte do argumento desta aula usa mutantes, então cabe perguntar se eles representam defeitos de verdade. Um grupo de três universidades verificou isso com 357 defeitos corrigidos em cinco programas Java e 230 mil mutantes. Perceber mutantes se correlacionou com perceber defeitos reais, mesmo descontando a cobertura. Em 73% dos defeitos havia um mutante ligado a eles [@just2014, p. 654-655].

Os outros 27% interessam mais. Em 63 dos 357 defeitos, nenhum operador de mutação conhecido serviria, e em 37 desses o motivo era o mesmo: o algoritmo estava errado, e o conserto foi refazê-lo [@just2014, p. 660]. É o buraco do 119 em outra escala. Outro tipo que escapa é familiar a quem reorganiza código: alguém cria uma função que já trata o caso vazio e esquece um lugar que continua usando o acesso direto [@just2014, p. 661]. Quem reescreve erra na estrutura, e a troca de um sinal não imita isso.

## Gerar a rede com uma ferramenta
Feathers escreveu em 2002 que estava ansioso para experimentar a geração automática, já que o objetivo é registrar o que existe [@feathers2002, p. 10]. Hoje há dados sobre isso, e eles pedem cautela. No estudo de Shamshiri, três geradores juntos perceberam 55,7% dos defeitos, mas só 19,9% das execuções, vistas uma a uma, perceberam algum, e nenhuma ferramenta sozinha passou de 40,6%. Dos defeitos que escaparam, 63,3% estavam em código *executado* pelos testes [@shamshiri2015, p. 1, 5]. Faltou olhar, e não passar.

A dissertação de Indy Silva, na UFCG, foi direto ao uso desta aula. Ela plantou 120 faltas em extrações de método feitas em três sistemas Java e gerou testes com duas ferramentas. Uma percebeu 50,8% das faltas e a outra, 64,2%. Quase um terço, 31,7%, escapou das duas [@silva2018, p. 24-28]. Entre os obstáculos estavam métodos não públicos e parâmetros complexos, ou seja, o código comum de qualquer sistema [@silva2018, p. 31].

Liu e colegas testaram modelos de linguagem em alterações de oito programas que leem formatos estruturados. Em menos de dois minutos, em média, o protótipo ficou melhor do que um buscador especializado para reproduzir defeitos e um pouco pior para achá-los. Usado como ponto de partida do buscador, superou-o. Sem saber qual era a alteração, caiu de 20 defeitos para 4 [@liu2025, p. 17]. O terreno favorecia o modelo: entradas legíveis, em formatos conhecidos. A sua regra interna de comissão não está nessa lista. A lição que se transporta é a última: conte à ferramenta *o que vai mudar*.

::: limite O que a rede não cobre
A foto compara respostas. Não percebe a versão nova que ficou dez vezes mais lenta, que usa mais memória, que falha só com dois pedidos simultâneos ou que abre uma brecha de segurança. Se a mudança pode afetar alguma dessas coisas, meça-a à parte.
:::

# agora
## Exercícios, do primeiro ao de qualificação
::: exercicio Contar antes de escolher
Uma função recebe o dia da semana, se é feriado e um de quatro planos. Quantas entradas existem? Vale a pena escolher limites?
:::

::: solucao
$7 \times 2 \times 4 = 56$. Fotografe todas. Escolher daria mais trabalho e menos garantia.
:::

::: exercicio Achar os saltos no papel
`frete(peso)` devolve `4 + peso // 5 * 2` para pesos inteiros de 0 a 20. Quantos saltos há, e qual é a menor foto que o teorema garante?
:::

::: solucao
`peso // 5` muda ao passar de 4 para 5, de 9 para 10, de 14 para 15 e de 19 para 20: quatro saltos. A foto é 4, 5, 9, 10, 14, 15, 19 e 20. Oito entradas, desde que a versão nova tenha no máximo quatro saltos.
:::

::: exercicio Separar valores que coincidem
Um recibo mostra "valor". O código usa `pago`, e alguém quer trocar por `cobrado`. Todos os exemplos da foto têm os dois iguais. O que falta, e como procurar outros pares assim?
:::

::: solucao
Falta um exemplo com `pago` diferente de `cobrado`: pagamento parcial, troco ou desconto no caixa. Para achar outros pares, liste as variáveis do mesmo tipo que a função usa e, para cada duas, pergunte se algum exemplo as separa. Dá para automatizar: troque uma pela outra no código e rode a foto. Se nada falhar, o par não está separado. É um mutante que as ferramentas comuns não costumam gerar.
:::

::: exercicio Quanto o silêncio garante
Você comparou as duas versões em 12.000 pedidos reais e não viu diferença. O sistema recebe 400 mil pedidos por mês. Quantos podem sair diferentes, no pior caso compatível com 95% de confiança?
:::

::: solucao
$3 / 12000 = 0{,}025\%$, e $400000 \times 0{,}00025 = 100$ pedidos por mês. Se cada um for um centavo de arredondamento, talvez você aceite. Se for uma cobrança em dobro, não. O número só vale se os 12.000 representam o mês inteiro.
:::

::: exercicio Fotografar o erro
A foto mostra que `desconto(-10)` devolve 3. Ninguém acha que isso faz sentido. Escreva o que você faz, em ordem.
:::

::: solucao
Guarde o 3 na foto, com um comentário: "comportamento observado, em dúvida". Procure quem chama com valor negativo, no código e nos registros. Se ninguém chama, combine com o dono do produto que valor negativo vire erro. Faça a mudança em outra entrega, com um teste que descreve a regra nova, e retire a linha da foto na mesma entrega. Se alguém chama, descubra o que essa pessoa faz com o 3 antes de tirá-lo dela.
:::

::: exercicio De qualificação
O teorema dos saltos supõe que $g$ tem no máximo $k$ saltos. Mostre que a hipótese é necessária. Depois, sem ela, diga quantas entradas são precisas para garantir $g = f$ quando se sabe apenas que cada trecho constante de $g$ tem comprimento de pelo menos $L$.
:::

::: solucao
**Necessidade.** Tome $f$ com um salto em 10, no domínio de 0 a 100. A foto é $\{10, 11\}$. Seja $g$ igual a $f$, exceto em 50, com outro valor. Ela tem três saltos, passa na foto e difere de $f$.

**Com trechos longos.** Chame de trecho um pedaço máximo em que a função não muda. Fotografe os $2k$ vizinhos dos saltos de $f$ e, dentro de cada trecho de $f$, também as entradas de $L$ em $L$ a partir do começo dele. Suponha que $g(z) \ne f(z)$ para algum $z$, e seja $T$ o trecho de $g$ que contém $z$, com ao menos $L$ entradas seguidas.

Se $T$ cabe inteiro em um trecho de $f$, ele contém uma entrada da grade, porque $L$ entradas seguidas sempre incluem um passo de tamanho $L$. Nessa entrada, $g$ vale $g(z)$ e $f$ vale $f(z)$: a foto acusa. Se $T$ não cabe, ele atravessa um salto de $f$, e $g$ tem o mesmo valor dos dois lados desse salto, onde $f$ tem valores diferentes: um dos vizinhos acusa.

O total é de no máximo $2k + (k + 1) + (N + 1)/L$ entradas. O preço de não conhecer o número de degraus é o termo $N/L$.
:::

## Um roteiro de pesquisa para um mês
**Pergunta.** No seu time, que tipo de rede percebe mais enganos reais de reescrita: limites, sorteio ou pedidos reais?
**Método.** Escolha quinze funções puras do sistema. Peça a colegas, ou a um modelo, versões novas de cada uma, sem mostrar os testes. Monte três fotos por função, com o mesmo número de entradas.
**Dado.** Use a comparação exaustiva, ou milhões de entradas sorteadas, para saber quais versões estão erradas de fato. Conte quantas cada foto percebeu.
**Ameaças.** Funções puras são as que menos dão trabalho. Quem escolhe os limites não pode ter visto as versões novas.
**O que mudaria a conclusão.** Se os enganos se concentrarem em regiões largas, o sorteio será suficiente, e a escolha cuidadosa terá sido desperdício.

# lembrar
## O debate de hoje
**Rede antes de tudo, ou nem sempre?** A versão popular do conselho é absoluta: nunca mexa sem testes. A de 2002 é mais fina. Para sistemas em uso, a coberta precisa ser cuidadosa, porque há gente que depende do que existe. Para um sistema que nunca foi entregue, Feathers admite reorganizar com certa liberdade, já que ninguém sabe se aquele código está correto e os defeitos introduzidos podem ser poucos perto dos que serão descobertos [@feathers2002, p. 2]. A diferença entre os dois casos é a existência de alguém que notaria.

**Guardar as fotos para sempre?** Uma posição diz que elas são andaime: quando a regra for entendida, troque a foto por testes que dizem o porquê. Outra diz que retirá-las joga fora proteção barata. O próprio Feathers alerta para um risco de mantê-las: com o tempo, as pessoas passam a acreditar que elas testam coisas que não testam [@feathers2002, p. 11]. Os dados sobre *snapshots* puxam para o outro lado, porque eles percebem mutantes que os testes comuns deixam passar [@fujita2026, p. 10]. Um critério que respeita os dois: mantenha a foto que ainda acusa algo com clareza, e apague a que ninguém consegue ler.

**Modelos de linguagem escrevem a rede?** Eles leem o código antigo e produzem testes em segundos. O risco está na origem do esperado. Se o modelo *deduz* o valor lendo o código, a foto é um palpite. Se o teste *executa* o código antigo e grava o que saiu, ela é um registro. Exija a segunda forma. No caso da ferramenta em Visual Basic, a regra foi que nenhum modelo avaliasse o próprio trabalho e nenhum teste fosse enfraquecido para passar [@dovdon2026, p. 5].

## Problemas em aberto
::: aberto Medir a rede contra enganos de reescrita
A mutação altera um sinal. Quem reescreve altera a estrutura, e os 63 defeitos fora do alcance dos mutantes já apontavam nessa direção [@just2014, p. 660]. **Pergunta:** versões escritas por modelos servem como mutantes mais realistas? **Método:** comparar, no mesmo conjunto de testes, a nota contra mutantes comuns, contra reescritas de modelo e contra defeitos históricos. **Ameaça:** o modelo pode ter visto o projeto durante o treino. **O que mudaria a conclusão:** as três notas ordenarem as redes da mesma forma.
:::

::: aberto Quando confiar em testes gerados
Zhao e colegas pedem avaliações que meçam o que importa, a descoberta de defeitos no código testado, e lembram que o resultado deles vem de Java e de um só tipo de instrução ao modelo [@zhao2026, p. 19-20]. **Pergunta:** os fatores que Silva identificou para a extração de método, como visibilidade e parâmetros complexos [@silva2018, p. 31], atrapalham também os geradores com modelos de linguagem? **Dado:** pares de versão antes e depois com defeito conhecido. **Ameaça:** defeitos plantados por quem pesquisa parecem uns com os outros.
:::

::: aberto Reduzir o alarme falso sem perder a rede
Quem usa *snapshots* reclama da revisão e dos alarmes falsos [@fujita2026, p. 18]. **Pergunta:** mostrar só o que mudou *no sentido*, ignorando formatação e ordem irrelevante, aumenta a atenção de quem revisa? **Método:** sortear a forma de apresentação e plantar diferenças reais. **Dado:** proporção de diferenças reais aceitas por engano. **Ameaça:** saber que é um experimento deixa todo mundo mais atento.
:::

## O que levar para o próximo código herdado
Antes de escrever o primeiro teste, responda a quatro perguntas em voz alta. *O que alguém de fora notaria se mudasse?* Isso define o que observar. *Onde a resposta salta?* Isso define as entradas. *Que valores coincidem nos meus exemplos por acaso?* Isso acha os buracos. *Quem pode dizer que uma diferença é bem-vinda?* Isso define o que fazer quando a rede apitar. A próxima aula, [aula:passos], usa a rede pronta para mudar a forma sem medo.
