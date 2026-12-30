# ideia
## Mudar a forma, e provar que foi só a forma
"Sem mudar o comportamento" parece claro até alguém perguntar: qual comportamento? A função nova demora mais, gasta outra quantidade de memória, escreve os registros em outra ordem. Alguma dessas coisas mudou, sempre. A definição útil precisa dizer o que conta.

::: definicao Refatoração
Seja $O$ o que se decidiu observar em um programa e $D$ o conjunto de usos permitidos. Uma transformação que leva $p$ a $q$ é uma **refatoração**, em relação a $O$ e $D$, quando $O(p, x) = O(q, x)$ para todo uso $x$ em $D$. Escrevemos $p \equiv q$.
:::

A definição é desta aula, e continua a de [aula:seguranca]: lá a comparação era feita em algumas entradas, aqui ela é exigida em todas. O teste confere uma amostra do que a definição promete. As duas letras são escolhas do time. Se o tempo de resposta faz parte do contrato, ele entra em $O$. Se ninguém pode chamar a função com lista vazia, esse uso fica fora de $D$.

Passos pequenos funcionam por causa de uma propriedade modesta.

::: teorema Passos certos se somam
Se $p_0 \equiv p_1$, $p_1 \equiv p_2$, e assim até $p_{n-1} \equiv p_n$, todos em relação aos mesmos $O$ e $D$, então $p_0 \equiv p_n$.
:::

::: demonstracao
Tome um uso $x$ em $D$. Então $O(p_0, x) = O(p_1, x) = \dots = O(p_n, x)$, porque a igualdade é transitiva. Como $x$ é qualquer, $p_0 \equiv p_n$.
:::

A prova é curta, e a condição escondida nela é a que falha na prática: *os mesmos* $O$ e $D$ em todos os passos. Quem afrouxa a comparação no terceiro passo ("a diferença é só de arredondamento") perde a soma. Você viu na aula anterior que tolerâncias não se encadeiam.

## De onde veio a palavra
A ideia é mais velha do que o nome popular. Em 1991, William Griswold defendeu na Universidade de Washington uma tese sobre reestruturar programas para facilitar a manutenção. O argumento continua atual: reestruturar à mão é caro e sujeito a erro, e, separando as mudanças de estrutura das outras, uma ferramenta pode manter o significado constante [@griswold1991]. No ano seguinte, a tese de William Opdyke, em Illinois, fixou o critério que a pesquisa usa até hoje. Para as mesmas entradas, as saídas devem ser as mesmas antes e depois, e cada transformação traz **precondições**, as condições que precisam valer para aplicá-la [@alomar2021, p. 3]. O livro de Martin Fowler levou a prática às equipes, com a imagem de uma série de transformações pequenas: cada uma faz pouco, e o sistema continua funcionando depois de cada uma [@fowler].

## O que as pessoas querem dizer quando dizem "refatorar"
Kim, Zimmermann e Nagappan perguntaram a engenheiros da Microsoft como definiam o termo. Responderam 328 pessoas que já tinham usado a palavra em alguma entrega. Quase metade, 46%, não mencionou preservar comportamento. Para 78%, refatorar é melhorar algum aspecto do código, como legibilidade, manutenção ou desempenho [@kim2012, p. 3].

| Palavra | O que promete | Como se confere |
|---|---|---|
| Refatorar | o comportamento combinado não muda | os testes de antes passam sem alteração |
| Otimizar | a mesma resposta, com menos tempo ou memória | os testes passam e a medida melhora |
| Corrigir | o comportamento muda, e para o certo | um teste novo falhava e passou |
| Reescrever | um programa novo ocupa o lugar do antigo | as respostas dos dois são comparadas |

O desencontro tem custo. Quando alguém escreve "refatoração" no título de uma entrega, quem revisa relaxa e procura menos defeitos. Se metade do time usa a palavra para "melhorei umas coisas", esse relaxamento é um risco. Combine o sentido, ou escreva no texto da entrega: "nenhum resultado muda".

# imagine
A escalada acerta no essencial: mover uma coisa por vez, com as outras firmes, para que um erro custe pouco. Acerta também em que o ponto de apoio precisa ser *testado* antes de receber o peso.

Ela engana em dois pontos. Na parede, os apoios são de pedra, e estavam lá antes de você. No código, quem dá firmeza são os testes, e alguém os escreveu. Um apoio frouxo se sente com a mão. Um teste que não verifica nada parece firme até o dia da queda.

E a parede tem topo. Refatorar não tem. A imagem esconde a pergunta mais importante, que é quando parar, e a resposta não está no código: está na próxima mudança que você precisa fazer.

# preveja
## Um passo pequeno erra menos, e a conta não é a que parece
O palpite comum é proporcional: se uma linha tem certa chance de erro, dividir o trabalho em pedaços elimina o risco. Purushothaman e Perry mediram isso no histórico de um sistema grande de telefonia. Menos de 4% das mudanças de uma linha causaram erro. Inserir uma linha errava em cerca de 2% dos casos, modificar uma, em perto de 5%. E mudanças de mais de 500 linhas tinham perto de 50% de chance de trazer ao menos um erro [@purushothaman2005, p. 6-7].

Compare com o que aconteceria se cada linha errasse por conta própria, com 4% de chance.

```python rodar
def ao_menos_um_erro(por_linha, linhas):
    return 1 - (1 - por_linha) ** linhas


for linhas in [1, 10, 50, 500]:
    print(f"{linhas:3} linhas, 4% cada, independentes: {ao_menos_um_erro(0.04, linhas):.0%}")
```

Com linhas independentes, 500 delas trariam erro quase com certeza, e o observado foi perto da metade. As linhas não erram por conta própria. Uma explicação possível, que é desta aula, é que os enganos se juntam: a mesma confusão estraga várias linhas de uma vez, e conta como uma mudança com erro. Tire daí uma lição sobre passos. Partir 500 linhas em cinquenta entregas de dez **não** reduz por si a quantidade de enganos. O que os passos reduzem é o *tempo que cada engano sobrevive* e o trabalho de achá-lo. A parte "Veja rodar" calcula quanto.

É um sistema só, e antigo, e uma mudança "causa erro" ali quando uma correção posterior aponta para ela. A forma da curva interessa mais do que os números.

## Nem toda refatoração tem o mesmo risco
Outro palpite trata todas as transformações como iguais. Di Penta, Bavota e Zampetti cruzaram 103 projetos Java e calcularam, para cada tipo, a razão entre as chances de o commit provocar uma correção depois. Acima de 1, o tipo aparece mais em commits que deram problema.

```svg alt="Cinco barras a partir de uma linha central no valor 1. Renomear método e extrair variável ficam em 0,54 e extrair método em 0,86, à esquerda. Extrair classe fica em 1,65 e extrair subclasse em 2,07, à direita" legenda="A linha tracejada vale 1. Barras à esquerda são tipos menos presentes em commits que depois precisaram de correção. À direita, mais presentes. Presença não é culpa."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M236 26V212" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 5"/><rect x="138" y="34" width="98" height="24" fill="#34d399" fill-opacity=".85"/><text x="148" y="51" font-size="15" fill="#0f1419" text-anchor="start" font-weight="700">0,54</text><text x="10" y="51" font-size="15" fill="#e6edf3" text-anchor="start">renomear método</text><rect x="138" y="70" width="98" height="24" fill="#34d399" fill-opacity=".85"/><text x="148" y="87" font-size="15" fill="#0f1419" text-anchor="start" font-weight="700">0,54</text><text x="10" y="87" font-size="15" fill="#e6edf3" text-anchor="start">extrair variável</text><rect x="212" y="106" width="24" height="24" fill="#34d399" fill-opacity=".85"/><text x="204" y="123" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">0,86</text><text x="10" y="123" font-size="15" fill="#e6edf3" text-anchor="start">extrair método</text><rect x="236" y="142" width="79" height="24" fill="#fb8b8b" fill-opacity=".85"/><text x="323" y="159" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">1,65</text><text x="10" y="159" font-size="15" fill="#e6edf3" text-anchor="start">extrair classe</text><rect x="236" y="178" width="115" height="24" fill="#fb8b8b" fill-opacity=".85"/><text x="359" y="195" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">2,07</text><text x="10" y="195" font-size="15" fill="#e6edf3" text-anchor="start">extrair subclasse</text><text x="228" y="230" font-size="15" fill="#34d399" text-anchor="end">menos correções</text><text x="244" y="230" font-size="15" fill="#fb8b8b" text-anchor="start">mais correções</text><text x="200" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">razão de chances, 1 = igual aos outros</text></svg>
```

Renomear um método fica em 0,54 e extrair uma variável também. Extrair um método, em 0,86. Extrair uma classe sobe para 1,65, e extrair uma subclasse, para 2,07 [@dipenta2020, p. 7]. O padrão combina com a ideia de passo: o que mexe em um lugar só é mais seguro do que o que redistribui responsabilidades. Guarde o número com cuidado, porque a parte "Quebre de propósito" mostra o que ele não prova.

# rodar
## Qual é o tamanho certo do passo?
A aula responde com um critério de sensação: pequeno o bastante para você preferir desfazer a investigar. Dá para chegar a ele com uma conta. Faça $k$ movimentos e só então rode os testes. Sejam $T$ o tempo dos testes, $p$ a chance de um movimento quebrar algo e $c$ o tempo gasto por movimento quando é preciso procurar a causa dentro do lote. Um lote falha com chance $1 - (1-p)^k$, que é cerca de $pk$ quando $pk$ é pequeno. O custo por movimento fica

$$ \text{custo}(k) \approx \frac{T}{k} + p \, c \, k $$

A primeira parcela cai quando o lote cresce, porque os testes são divididos por mais movimentos. A segunda sobe, porque lotes grandes falham mais e escondem melhor a causa. O mínimo está onde a derivada se anula, $-T/k^2 + pc = 0$:

$$ k^{*} = \sqrt{\frac{T}{p \, c}} $$

O programa compara a fórmula com uma simulação, com números inventados: 4% de chance de quebra e 3 minutos de procura por movimento.

```python rodar
import math
import random


def custo(lote, chance, teste, busca, rodadas=200_000):
    sorteio = random.Random(3)
    total = 0.0
    lotes = rodadas // lote
    falha = 1 - (1 - chance) ** lote
    for _ in range(lotes):
        total += teste
        if sorteio.random() < falha:
            total += busca * lote
    return total / (lotes * lote)


def comparar():
    CHANCE, BUSCA = 0.04, 3
    for teste in [0.2, 2, 20]:
        ideal = math.sqrt(teste / (CHANCE * BUSCA))
        medido = {n: custo(n, CHANCE, teste, BUSCA) for n in range(1, 31)}
        melhor = min(medido, key=medido.get)
        print(
            f"teste de {teste:4} min: fórmula {ideal:4.1f}, "
            f"simulação {melhor:2}, um por vez {medido[1]:.2f}, "
            f"trinta de uma vez {medido[30]:.2f}"
        )


comparar()
```

```svg alt="Três curvas. A do teste cai quando o lote cresce, a da procura sobe, e a soma das duas tem a forma de um vale com o fundo em quatro movimentos" legenda="Testes de 2 minutos. A curva amarela cheia é a soma das duas tracejadas. O fundo do vale é o melhor lote, e ele fica raso: errar por um ou dois movimentos custa pouco."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><path d="M50 24V196H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><polyline points="68,72.0 77,113.3 86,134.0 95,146.4 104,154.7 113,160.6 122,165.0 131,168.4 140,171.2 149,173.5 158,175.3 167,176.9 176,178.3 185,179.5 194,180.5 203,181.4 212,182.2 221,182.9 230,183.6 239,184.2 248,184.7 257,185.2 266,185.7 275,186.1 284,186.5 293,186.8 302,187.1 311,187.4 320,187.7 329,188.0 338,188.2 347,188.5 356,188.7 365,188.9 374,189.1" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="7 5"/><polyline points="68,188.6 77,184.8 86,181.1 95,177.4 104,173.7 113,170.0 122,166.2 131,162.5 140,158.8 149,155.1 158,151.4 167,147.6 176,143.9 185,140.2 194,136.5 203,132.8 212,129.0 221,125.3 230,121.6 239,117.9 248,114.2 257,110.4 266,106.7 275,103.0 284,99.3 293,95.6 302,91.8 311,88.1 320,84.4 329,80.7 338,77.0 347,73.2 356,69.5 365,65.8 374,62.1" fill="none" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="3 4"/><polyline points="68,64.6 77,102.2 86,119.1 95,127.8 104,132.3 113,134.5 122,135.2 131,135.0 140,134.0 149,132.5 158,130.7 167,128.6 176,126.2 185,123.7 194,121.0 203,118.2 212,115.3 221,112.3 230,109.2 239,106.1 248,102.9 257,99.7 266,96.4 275,93.1 284,89.7 293,86.4 302,83.0 311,79.6 320,76.1 329,72.7 338,69.2 347,65.7 356,62.2 365,58.7 374,55.2" fill="none" stroke="#facc15" stroke-width="3.5"/><circle cx="123" cy="135" r="7" fill="#facc15"/><path d="M123 145V196" stroke="#facc15" stroke-width="1.5" stroke-dasharray="3 4"/><text x="127" y="103" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">melhor: 4</text><text x="365" y="179" font-size="15" fill="#6aaeff" text-anchor="end">tempo de teste</text><text x="257" y="163" font-size="15" fill="#f472b6" text-anchor="start">tempo de procura</text><text x="68" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="122" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="194" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="266" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><text x="338" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">16</text><text x="215" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">movimentos por lote</text></svg>
```

Leia a coluna do meio de cima para baixo. Com testes de 12 segundos, o melhor é um movimento por vez. Com testes de 2 minutos, quatro. Com testes de 20 minutos, a conta empurra a pessoa para lotes enormes. A fórmula subestima o último caso porque, com lotes grandes, $pk$ deixa de ser uma boa aproximação.

A conclusão mais útil não é um número. **O tamanho do passo é consequência da velocidade dos testes.** Pedir disciplina a um time cuja suíte leva 20 minutos é pedir que ele pague 20 minutos por movimento em vez de 3. Quem quer passos pequenos começa por separar um conjunto rápido, que rode em segundos sobre o trecho em mudança.

## Quando quebra e você não viu
Às vezes o erro aparece dias depois, com sessenta commits no meio. Se cada um deles é pequeno e passa pelos testes que existiam, há uma saída barata: testar o do meio, descartar a metade inocente e repetir. O Git tem isso pronto, no comando `git bisect` [@gitbisect].

```python rodar
def bissecar(testar, bom, ruim):
    testes = 0
    while ruim - bom > 1:
        meio = (bom + ruim) // 2
        testes += 1
        if testar(meio):
            bom = meio
        else:
            ruim = meio
    return ruim, testes


print("quebrou no 45 e ficou:", bissecar(lambda c: c < 45, 0, 64))
vai_e_volta = {12, 13, 14, 40, 41, 64}
print("quebrou, voltou, quebrou:", bissecar(lambda c: c not in vai_e_volta, 0, 64))
```

```svg alt="Seis faixas empilhadas. Em cada uma, o trecho ainda suspeito é mais claro e tem metade do tamanho do anterior. Um círculo no meio mostra o commit testado, verde se bom e vermelho se ruim. Uma seta amarela aponta o commit 45" legenda="Leia de cima para baixo. O trecho claro é o que ainda pode conter a causa. Cada teste, no círculo, descarta metade dele."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="20" y="26" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">64 commits, 6 testes</text><rect x="20" y="42" width="358" height="18" rx="3" fill="#1c2632"/><rect x="20" y="42" width="358" height="18" rx="3" fill="#475569"/><circle cx="199" cy="51" r="8" fill="#34d399"/><path d="M195 51l3 4l5 -7" fill="none" stroke="#0f1419" stroke-width="2.2"/><rect x="20" y="68" width="358" height="18" rx="3" fill="#1c2632"/><rect x="199" y="68" width="179" height="18" rx="3" fill="#475569"/><circle cx="289" cy="77" r="8" fill="#fb8b8b"/><path d="M286 74l6 6m0 -6l-6 6" stroke="#0f1419" stroke-width="2.2"/><rect x="20" y="94" width="358" height="18" rx="3" fill="#1c2632"/><rect x="199" y="94" width="90" height="18" rx="3" fill="#475569"/><circle cx="244" cy="103" r="8" fill="#34d399"/><path d="M240 103l3 4l5 -7" fill="none" stroke="#0f1419" stroke-width="2.2"/><rect x="20" y="120" width="358" height="18" rx="3" fill="#1c2632"/><rect x="244" y="120" width="45" height="18" rx="3" fill="#475569"/><circle cx="266" cy="129" r="8" fill="#34d399"/><path d="M262 129l3 4l5 -7" fill="none" stroke="#0f1419" stroke-width="2.2"/><rect x="20" y="146" width="358" height="18" rx="3" fill="#1c2632"/><rect x="266" y="146" width="22" height="18" rx="3" fill="#475569"/><circle cx="278" cy="155" r="8" fill="#fb8b8b"/><path d="M275 152l6 6m0 -6l-6 6" stroke="#0f1419" stroke-width="2.2"/><rect x="20" y="172" width="358" height="18" rx="3" fill="#1c2632"/><rect x="266" y="172" width="11" height="18" rx="3" fill="#475569"/><circle cx="272" cy="181" r="8" fill="#fb8b8b"/><path d="M269 178l6 6m0 -6l-6 6" stroke="#0f1419" stroke-width="2.2"/><path d="M272 200l-6 10h12z" fill="#facc15"/><text x="272" y="228" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">o 45 quebrou</text><text x="20" y="250" font-size="15" fill="#34d399" text-anchor="start">✓ versão boa</text><text x="380" y="250" font-size="15" fill="#fb8b8b" text-anchor="end">✗ versão ruim</text></svg>
```

Sessenta e quatro commits, seis testes. O segundo caso é o que as pessoas não esperam: o defeito entrou no 12, foi consertado no 15, voltou no 40, sumiu no 42 e reapareceu no 64. A busca respondeu 64, e não 12. Isso está certo?

::: teorema O que a busca pela metade garante
Se a versão inicial é boa, a final é ruim e cada teste responde boa ou ruim, a busca termina em uma versão ruim cuja anterior é boa, depois de no máximo $\lceil \log_2 n \rceil$ testes para $n$ commits.
:::

::: demonstracao
A busca mantém dois marcos, um sempre bom e outro, mais adiante, sempre ruim. No começo é verdade. A cada teste, o marco do meio substitui o do seu tipo, e a afirmação continua verdadeira. A distância entre os marcos cai pela metade, arredondada para cima, e a busca para quando ela vale 1. Nesse ponto, os marcos são vizinhos: o primeiro bom, o segundo ruim.
:::

Ela garante *uma* passagem de boa para ruim, e não a primeira. Só há garantia de achar a origem se o defeito, depois de entrar, nunca saiu. Repare no que o teorema exige: **cada commit precisa poder ser testado**. Um commit intermediário que não roda não responde nem boa nem ruim. É o motivo prático para terminar cada passo no verde.

Zeller e Hildebrandt generalizaram a ideia para quando a falha depende de uma combinação de mudanças. No melhor caso, com uma só mudança culpada, o número de testes cresce com o logaritmo. No pior, cresce com o quadrado [@zeller2002, p. 6]. A diferença entre os dois casos é se as mudanças interferem umas nas outras, e isso você decide quando separa os assuntos em commits.

# linhas
## O exemplo da aula tem uma condição que ninguém escreveu
Olhe de novo para `passo_1`. A função `passo_0` percorria os itens uma vez. A nova chama `soma(itens)` duas vezes: uma para comparar, outra para devolver. Com uma lista, tanto faz. Agora entregue um **iterador**, um objeto que só pode ser percorrido uma vez, como um arquivo aberto ou o resultado de uma consulta.

```python rodar
def passo_0(itens):
    soma = 0
    for preco, quantos in itens:
        soma += preco * quantos
    if soma > 100:
        soma = soma - 10
    return soma


def soma(itens):
    return sum(preco * quantos for preco, quantos in itens)


def passo_1(itens):
    return soma(itens) - 10 if soma(itens) > 100 else soma(itens)


pedido = [(50, 2), (1, 1)]
print("lista:   ", passo_0(pedido), passo_1(pedido))
print("iterador:", passo_0(iter(pedido)), passo_1(iter(pedido)))
```

De 91 para −10. Os testes da aula passam, o movimento foi "só extrair", e o comportamento mudou para uma classe inteira de entradas. Foi um passo errado? Depende do que se combinou. Se `itens` é sempre uma lista, $D$ não inclui iteradores, e o passo é uma refatoração. Se alguém chama a função com um arquivo, não é. O código não dizia qual dos dois vale, e a extração tornou a pergunta visível.

Há uma segunda condição, mais discreta, no mesmo passo. Ele trocou um laço com `+=` por `sum`. Para números inteiros, os dois dão sempre o mesmo. Para números com fração, não.

```python rodar
def no_laco(itens):
    soma = 0
    for preco, quantos in itens:
        soma += preco * quantos
    return soma


def com_sum(itens):
    return sum(preco * quantos for preco, quantos in itens)


for nome, itens in {
    "centavos inteiros": [(10, 1)] * 10,
    "reais com fração": [(0.1, 1)] * 10,
}.items():
    print(f"{nome}: {no_laco(itens)!r} e {com_sum(itens)!r}")
```

Desde a versão 3.12, o `sum` do Python soma números de ponto flutuante com um método mais preciso [@pythonsum]. A troca *melhorou* o resultado, e por isso mesmo mudou o comportamento. Num relatório que compara totais com `==`, ou em um pedido cujo total fica bem no limite do desconto, a diferença aparece. Os testes da aula usam preços inteiros e não têm como ver. São dois avisos em um: escolha exemplos com o tipo de dado real, e guarde dinheiro em centavos.

## A condição, escrita por extenso
O que aconteceu foi trocar um valor guardado por várias avaliações da mesma expressão. Quando isso é seguro?

::: lema Trocar o nome pela conta
Seja $e$ uma expressão que, no trecho considerado, (a) sempre termina sem erro, (b) não altera nada que se observe nem nada de que ela mesma dependa, e (c) só depende de coisas que ninguém altera naquele trecho. Então guardar $e$ em um nome e usar o nome, ou escrever $e$ em cada uso, produz as mesmas observações, seja qual for o número de usos.
:::

::: demonstracao
Por (c) e (b), a cada avaliação de $e$ dentro do trecho, tudo de que ela depende tem o mesmo conteúdo que na primeira. Logo, cada avaliação dá o mesmo valor $v$. Por (a) e (b), avaliar não interrompe o programa nem deixa rastro observável. Trocar cada uso por $v$, então, não altera nada, tanto partindo da versão com nome quanto da versão com a conta repetida. As duas são iguais à versão com $v$, e portanto iguais entre si.
:::

`soma(itens)` com iterador quebra a condição (b): a primeira avaliação consome aquilo de que a segunda depende. Outros culpados comuns são ler o relógio, sortear, gravar no banco e tirar um elemento de uma lista. Note que o tempo ficou de fora: a versão com a conta repetida trabalha em dobro, e isso só importa se $O$ incluir tempo.

A última forma da aula, `passo_2`, avalia a soma duas vezes também. Um terceiro movimento resolveria: guardar `total = soma(itens)` e usar o nome. Pelo lema, esse movimento é seguro para listas, e ele *amplia* os usos permitidos, porque volta a percorrer os itens uma vez só.

## Por que as ferramentas também erram
Um editor que oferece "extrair método" precisa conferir precondições como essas sozinho. É mais difícil do que parece. A tese de Gustavo Soares, na UFCG, gerou programas Java pequenos de forma exaustiva, aplicou refatorações de ferramentas conhecidas e comparou o antes e o depois. Em 153.444 transformações, apareceram 63 falhas de comportamento e 57 de compilação [@soares2013, p. 1]. Ela achou também o erro oposto: 24 condições rígidas demais, que impediam transformações corretas [@soares2014, p. 108].

Onze anos depois, Wang e colegas analisaram 518 falhas registradas em três ferramentas. A maior parte se denuncia sozinha, com erro de compilação (242) ou queda da ferramenta (106). As que mudam o comportamento em silêncio são 66 [@wang2024, p. 3]. São a minoria e as mais caras.

Em Python o problema muda de cara, porque há menos o que conferir antes de rodar. Um grupo brasileiro aplicou 1.152 transformações automáticas em um projeto real, comparou o relatório de tipos antes e depois e chegou a 29 defeitos nas ferramentas, alguns presentes também em editores populares [@oliveira2025, p. 1, 5]. Um deles renomeava o método `__lt__` para um nome mais bonito. O programa reproduz esse caso e acrescenta um parente dele, criado para esta aula.

```python rodar
class Nota:
    def __init__(self, valor):
        self.valor = valor

    def __lt__(self, outra):
        return self.valor < outra.valor

    def exportar_csv(self):
        return f"{self.valor}"


class NotaRenomeada:
    def __init__(self, valor):
        self.valor = valor

    def menor_que(self, outra):
        return self.valor < outra.valor

    def exportar_planilha(self):
        return f"{self.valor}"


def tentar(rotulo, acao):
    try:
        print(rotulo, "->", acao())
    except Exception as erro:
        print(rotulo, "->", type(erro).__name__)


for classe in (Nota, NotaRenomeada):
    a, b = classe(7), classe(9)
    tentar(f"{classe.__name__}: menor de duas", lambda: min(a, b).valor)
    tentar(
        f"{classe.__name__}: formato vindo da configuração",
        lambda: getattr(a, "exportar_" + "csv")(),
    )
```

`__lt__` é o nome que o Python procura quando compara com `<` ou calcula um mínimo. Ninguém escreve uma chamada a ele, e por isso a busca por usos volta vazia. No segundo caso, o nome do método é montado a partir de um texto, e nenhuma ferramenta tem como ligar as duas pontas. Regra prática: antes de renomear algo público em Python, procure o nome *também como texto*, incluindo pedaços dele, em configuração, modelos de página, testes e documentação.

## Quando dá para provar em vez de testar
Um teste confere exemplos. Uma prova cobre todos. Vale fazer uma vez, para ver o que ela exige.

::: teorema As três versões da aula são equivalentes, dentro do combinado
Se `itens` é uma lista finita de pares de números inteiros, `passo_0`, `passo_1` e `passo_2` devolvem o mesmo valor.
:::

::: demonstracao
Seja $S$ a soma dos produtos de todos os pares. Em `passo_0`, afirme que, depois de $j$ voltas do laço, a variável `soma` contém a soma dos $j$ primeiros produtos. Com $j = 0$, ela vale 0, e é verdade. Se vale para $j$, a volta seguinte acrescenta o produto de número $j + 1$, e continua valendo. No fim, a variável contém $S$, e a função devolve $S - 10$ se $S > 100$ e $S$ caso contrário.

A função `soma` devolve $S$ para uma lista de inteiros, e percorrê-la não a altera. Pelo lema, cada chamada dá $S$. Então `passo_1` devolve $S - 10$ se $S > 100$ e $S$ caso contrário. Em `passo_2`, `desconto` devolve 10 se $S > 100$ e 0 caso contrário, e subtraí-lo de $S$ dá o mesmo resultado nos dois casos.
:::

Compare as hipóteses com as surpresas acima: "lista" exclui o iterador, "inteiros" exclui a fração. Uma prova não elimina as condições. Ela obriga você a dizê-las.

Há dois caminhos para levar isso além do papel. Borba, Sampaio, Cavalcanti e Cornélio, trabalhando entre Recife e Canterbury, escreveram um conjunto de leis para uma linguagem parecida com um pedaço de Java, provaram que cada lei preserva o significado e mostraram como derivar refatorações a partir delas. A linguagem deles não tem **compartilhamento**, o caso em que dois nomes apontam para o mesmo objeto [@borba2004, p. 1-2]. Em Python isso acontece o tempo todo, e é por onde muitas transformações inocentes falham.

O outro caminho é pedir a prova a uma máquina. Godlin e Strichman defendem que comparar duas versões próximas pode ser mais acessível do que provar que uma delas está certa, porque dispensa escrever a especificação: a versão antiga faz esse papel. Os dois problemas continuam indecidíveis no caso geral [@godlin2012]. É a ideia da foto, com uma prova no lugar dos exemplos, e ela fica mais viável quanto menor o passo.

## Nem toda mudança cabe em um catálogo
Se cada passo é uma transformação conhecida, dá para montar qualquer reorganização com as peças do catálogo? Someya e colegas testaram isso com pares de métodos Java que fazem a mesma coisa. Uma ferramenta que reconhece as refatorações clássicas explicou 33,9% das diferenças. Com 67 operações novas, definidas por eles, a parte explicada chegou a 77,5% [@someya2025, p. 1]. O restante inclui trocar o algoritmo.

É aí que o passo pequeno encontra seu limite. Substituir uma ordenação por outra não tem meio do caminho que seja verde. A saída é deixar as duas versões vivas, comparar as respostas e então trocar, o que é o assunto de [aula:paralela].

# quebre
## Dois assuntos no mesmo commit
O salto da aula juntou uma arrumação e uma mudança de regra. Herzig e Zeller chamaram isso de mudança **emaranhada** e foram medir. Classificaram à mão mais de 7 mil conjuntos de alterações em cinco projetos Java. Até 15% das correções de defeito traziam mais de um assunto. Pelas contas deles, ao menos 16,6% dos arquivos acabavam associados a defeitos com que não tinham relação [@herzig2013, p. 1].

O prejuízo não fica na pesquisa. Um commit emaranhado não pode ser desfeito pela metade. A busca pela metade o encontra e não diz qual dos assuntos é o culpado. E quem revisa precisa separar, linha a linha, o que era para mudar do que não era.

## A junção que não reclama
Há um tipo de quebra que nenhum dos dois autores consegue ver sozinho. Uma pessoa renomeia uma função em um ramo. Outra, no mesmo dia, cria em outro ramo um arquivo que usa o nome antigo. Cada ramo está certo. Veja a junção.

```shell rodar
git init -q -b main .
printf 'def soma(itens):\n    return sum(itens)\n' > conta.py
printf 'from conta import soma\nprint(soma([1, 2]))\n' > tela.py
git add . && git commit -qm "início"

git switch -qc renomear
sed 's/soma/total/g' conta.py > n && mv n conta.py
sed 's/soma/total/g' tela.py > n && mv n tela.py
git commit -qam "renomeia soma para total"

git switch -q main && git switch -qc recibo
printf 'from conta import soma\nprint("recibo", soma([5]))\n' > recibo.py
git add . && git commit -qm "cria o recibo"

git switch -q main
git merge -q renomear && git merge -q --no-edit recibo
echo "conflitos: $(git status --short | wc -l | tr -d ' ')"
echo "quem ainda usa o nome antigo:"
grep -n "soma" *.py
```

Nenhum conflito, e o programa junto está quebrado. O Git compara linhas, e nenhuma linha foi mexida pelos dois. Só rodar os testes *depois* de juntar revela o problema. É por isso que um passo pequeno termina integrado, e não guardado em um ramo por três semanas.

E os conflitos que aparecem? Mahmoudi, Nadi e Tsantalis examinaram quase 3 mil projetos Java. Refatorações estavam envolvidas em 22% das junções com conflito, e nesses casos o trecho em disputa era maior: mediana de 12 linhas, contra 7 nos demais [@mahmoudi2019, p. 6-7]. Em 2026, um grupo com pesquisadores brasileiros analisou 64 projetos e viu que a quantidade e a variedade de refatorações nos ramos aumentam, cada uma por si, o esforço de juntar [@oliveira2026, p. 1]. São associações: ramos que vivem muito acumulam refatorações *e* conflitos. O conselho sobrevive à ressalva, porque integrar cedo ataca as duas coisas. Avise antes de renomear algo que muita gente usa, faça a renomeação sozinha, em uma entrega de minutos, e só então volte ao resto.

## Refatorar causa defeitos?
O número parece responder: em Bavota e colegas, com 12.922 refatorações conferidas à mão em três sistemas, cerca de 15% das correções tinham sido provavelmente induzidas por refatorações, com destaque para as que mexem em hierarquias [@bavota2012, p. 1-2]. Oito anos depois, parte da equipe repetiu o estudo em 103 projetos, com outras ferramentas. Descontado o tamanho do commit, a presença de uma refatoração ainda multiplicava por 2,29 as chances de ele provocar uma correção [@dipenta2020, p. 7].

Então eles fizeram algo raro: abriram 384 desses commits e leram. Em 62% deles, não acharam sinal de que a refatoração fosse a causa. Ora o defeito estava em outras linhas do mesmo commit, ora já existia e só foi movido de lugar, ora os assuntos estavam tão misturados que não dava para dizer [@dipenta2020, p. 8]. O método automático acusa a última pessoa que tocou na linha, e refatorar é tocar em muitas linhas.

Nos outros 38%, a refatoração tinha culpa mesmo. Um dos exemplos é uma extração de método que perdeu de vista um valor nulo, consertada depois com uma verificação [@dipenta2020, p. 9]. O número honesto é menor do que o anunciado e maior do que zero.

Ferreira e colegas chegaram pelo outro lado. Em 12 projetos e 27.450 refatorações, o código refatorado se mostrou *menos* propenso a defeitos do que o não refatorado. Só que refatorar o mesmo elemento várias vezes não trouxe proteção adicional [@ferreira2025, p. 1]. Os estudos não se contradizem tanto quanto parece. Um pergunta se *o commit* que refatora traz risco. O outro, se *o trecho* refatorado fica melhor depois. As duas respostas podem ser sim, e nenhum dos desenhos separa causa de escolha: quem refatora pode estar escolhendo o código de que já cuida.

## Extrair nem sempre ajuda a ler
Outra promessa que merece medida é a de clareza. A tese de José Aldo da Costa, na UFCG, acompanhou os olhos de 32 iniciantes em Java enquanto resolviam tarefas com o método extraído ou com tudo no mesmo lugar. Em duas das oito tarefas, a extração reduziu o tempo em 70% a 78,8% [@costa2022]. Na tarefa de achar a maior nota e na de calcular um fatorial, os olhos voltaram muito menos no código. Na de somar números e na de verificar se um número é par, voltaram *mais* [@costa2022, p. 100].

As duas últimas são contas que se entendem de relance. Dar um nome e um lugar a elas obrigou a pessoa a ir até lá e voltar. A leitura que esta aula propõe é que extrair ajuda quando o nome *substitui* a leitura do corpo, e atrapalha quando o corpo era tão claro quanto o nome. Eram iniciantes, em programas curtos, e a tese aponta o estudo com pessoas experientes como trabalho futuro.

## Pedir a um modelo
Liu e colegas entregaram 180 refatorações reais a dois modelos de linguagem. Das 176 soluções de um deles, 63,6% ficaram comparáveis às de especialistas ou melhores, e 13 tinham defeito: mudavam o comportamento ou nem compilavam. No outro, 9 de 137 [@liu2024, p. 17]. Os testes automáticos pegaram apenas 4 dos 22 casos defeituosos, e o restante dependeu de leitura humana [@liu2024, p. 17]. É o argumento de [aula:seguranca] com outro nome: a rede precisa existir *antes* de o modelo entrar.

Os autores propõem um caminho engenhoso. Em vez de aceitar o código do modelo, detecta-se *qual* refatoração ele fez e aplica-se a mesma com a ferramenta do editor, já testada [@liu2024, p. 1]. O modelo escolhe o movimento, e a máquina confiável o executa. Em um conjunto mais difícil, de 2026, o acerto do melhor modelo em um só pedido ficou em 41,6%, e um agente que usava ferramentas chegou a 39,4% nas refatorações compostas [@xu2026, p. 1, 6]. Uma refatoração composta é uma sequência de movimentos. A receita para pessoas vale para eles: um por vez, com teste no meio.

::: limite O que estes números não dizem
Quase todos os estudos usam Java e projetos abertos, reconhecem refatorações por ferramenta e deduzem a origem do defeito pelo histórico. Uma refatoração feita e desfeita antes do commit não aparece. Uma conversa que evitou o defeito também não.
:::

# agora
## Exercícios, do primeiro ao de qualificação
::: exercicio Qual é o assunto?
Uma entrega (a) renomeia `calc` para `calcular_multa`, (b) troca `>` por `>=` no limite de dias e (c) apaga uma função sem uso. Em quantos commits você a divide, e em que ordem?
:::

::: solucao
Três. Primeiro (a) e depois (c), que não mudam resultado e podem ser conferidos pelos testes de antes. Por último (b), com um teste novo para o dia exato do limite. A ordem deixa a mudança de regra sozinha no fim, onde pode ser discutida e desfeita sem levar o resto. Antes de (c), procure o nome também como texto.
:::

::: exercicio É refatoração?
Diga se cada troca preserva o comportamento e em que condição: `x * 2` por `x + x`; `f() + f()` por `2 * f()`; `a and b` por `b and a`.
:::

::: solucao
A primeira preserva para números. Para textos também, por sorte: os dois repetem. Se `x` for uma chamada com efeito, a troca a executa duas vezes, e o lema não se aplica. A segunda exige que `f` devolva o mesmo valor nas duas chamadas e não deixe rastro: com `input` ou um sorteio, falha. A terceira muda duas coisas: a ordem de avaliação, que importa quando `a` protege `b`, como em `lista and lista[0]`, e o valor devolvido quando não são verdadeiro ou falso.
:::

::: exercicio Achar o tamanho
Seus testes levam 45 segundos, um movimento em cada 30 quebra algo, e procurar a causa custa 2 minutos por movimento do lote. Qual é o lote ideal? E se você reduzir os testes a 5 segundos?
:::

::: solucao
$k^{*} = \sqrt{0{,}75 / (0{,}0333 \times 2)} = \sqrt{11{,}25} \approx 3{,}4$. Com 5 segundos, $T = 0{,}0833$ minuto, e $\sqrt{1{,}25} \approx 1{,}1$: um por vez. Rodar os testes a cada três ou quatro movimentos já é razoável no primeiro caso.
:::

::: exercicio Guardar commits muda a conta
Suponha que, quando um lote falha, você não procura à mão: usa a busca pela metade nos $k$ commits guardados, com custo de $T \log_2 k$. Qual passa a ser o melhor lote?
:::

::: solucao
O custo por movimento fica perto de $T/k + p\,T \log_2 k$. Derivando: $-T/k^2 + pT/(k \ln 2) = 0$, e $k^{*} = \ln 2 / p$. O tempo dos testes sumiu. Com $p = 4\%$, dá cerca de 17. Duas leituras: com testes lentos, commits pequenos e guardados permitem rodar a suíte completa em lotes sem perder a causa. E isso só vale se cada commit puder ser testado sozinho.
:::

::: exercicio De qualificação
Uma equipe quer provar que a prática "um movimento, um teste, um commit" reduz defeitos. Ela compara, no próprio histórico, commits pequenos e grandes, e vê menos defeitos por commit nos pequenos. Critique e proponha um estudo melhor.
:::

::: solucao
**A unidade está errada.** Cem commits de cinco linhas e um de quinhentas fazem o mesmo trabalho. Defeitos *por commit* caem por divisão, mesmo que nada melhore. A comparação tem de ser por tarefa concluída.

**A escolha não é aleatória.** Tarefas simples geram commits pequenos. A dificuldade explica os dois lados.

**A detecção depende do tamanho.** Em um commit grande, é mais difícil atribuir o defeito, e a atribuição automática acusa quem tocou por último, como mostrou a leitura manual de Di Penta e colegas [@dipenta2020, p. 8].

**Um desenho melhor.** Escolha tarefas de manutenção reais, com uma suíte de aceitação que as pessoas não veem. Cada participante faz duas tarefas parecidas, uma em cada forma de trabalho, com a ordem sorteada. Na forma A, os testes rodam a cada movimento. Na B, só quando a pessoa quiser. Meça o tempo total, as falhas na suíte escondida e os minutos entre introduzir e perceber cada engano, com a tela gravada. O terceiro número é o mais informativo, porque é onde o mecanismo proposto age. Analise a diferença *dentro* de cada pessoa. Ameaças: aprendizado entre as tarefas, tarefas curtas demais para o efeito aparecer, e o fato de quem se oferece já gostar de testes. A conclusão mudaria se os enganos fossem percebidos mais cedo na forma A e o total de tempo e de falhas não mudasse: a prática seria confortável, e não eficaz.
:::

## Um roteiro de pesquisa para um mês
**Pergunta.** No seu time, quanto tempo um engano sobrevive, e isso depende do tamanho da entrega?
**Método.** Tome os últimos cinquenta defeitos corrigidos. Para cada um, use a busca pela metade para achar a versão em que ele entrou. Leia o commit e marque se ele misturava assuntos.
**Dado.** Dias entre a entrada e a correção, linhas alteradas, número de assuntos, e se havia teste que poderia ter acusado.
**Ameaças.** Só aparecem os defeitos corrigidos. Os antigos têm mais tempo para sobreviver. Uma só pessoa marcando os assuntos tende a ver o que espera: use duas e meça a concordância, como em [aula:cheiro].
**O que mudaria a conclusão.** Se entregas misturadas não durarem mais nem demorarem mais a consertar, o esforço de separar não está se pagando aqui.

# lembrar
## O debate de hoje
**Separar do trabalho normal, ou fazer junto?** Murphy-Hill, Parnin e Black distinguiram dois modos. No **fio dental**, a pessoa refatora um pouco enquanto faz outra coisa. No **tratamento de canal**, para tudo e arruma por um bom tempo. Ajustando a amostra, cerca de 30% dos commits do Eclipse misturavam refatoração com mudança de comportamento, e só 3% eram refatoração pura [@murphyhill2009, p. 7]. São 40 commits lidos à mão, de um projeto que faz ferramentas de refatoração.

A aula recomenda commits separados, e quase ninguém trabalha assim. Os dois lados têm razão em coisas diferentes. *Fazer* junto é natural: Silva, Tsantalis e Valente, na UFMG, perguntaram a 222 pessoas por que tinham refatorado, dias depois do fato. As respostas mais comuns eram terminar a tarefa em mãos, como reaproveitar um trecho ou acomodar um caso novo. Dos 11 motivos para extrair um método, só 2 falavam em eliminar cheiros [@silva2016, p. 6, 9-10]. A dissertação de Jalisson Henrique, na UFBA, confirma por outro caminho: em apenas 16% das extrações a mensagem do commit declarava a intenção de melhorar o código [@henrique2023]. *Guardar* separado é uma cortesia com quem revisa e com quem vai procurar um defeito. Dá para trabalhar misturado e separar antes de entregar.

**Nunca pedir um mês só para isso?** A resposta da aula para a entrevista é boa para a maioria dos casos e não é uma lei. No Windows, uma equipe dedicada reorganizou dependências entre módulos por anos, de cima para baixo, com ferramentas próprias e um bloqueio automático para novas violações. O objetivo tinha valor de negócio: reaproveitar partes do sistema em outros produtos [@kim2012, p. 6-7]. Os módulos mais refatorados tiveram uma redução de defeitos 12% maior do que o conjunto dos módulos alterados [@kim2012, p. 9]. Os autores avisam que é correlação, e que a experiência daquela equipe pode explicar parte do resultado [@kim2012, p. 9-10]. O que separa esse caso do "mês da faxina" é haver um destino definido, um dono e um jeito de medir a chegada.

**À mão ou com a ferramenta?** Em 2009, 89% das refatorações observadas no Eclipse não tinham rastro de ferramenta, mesmo quando havia uma [@murphyhill2009, p. 8]. Em 2016, 55% das pessoas disseram ter feito à mão, e a falta de confiança liderava os motivos [@silva2016, p. 8-9]. Com 66 falhas silenciosas catalogadas [@wang2024, p. 3], a desconfiança não é capricho. A combinação sensata é usar a ferramenta para o que ela sabe conferir, como renomear em linguagem com tipos, e rodar os testes do mesmo jeito.

## A data dita no palco e o trabalho que não aparece
O caso do Windows tinha destino, dono e medida. Muita refatoração tem outra companhia: uma promessa feita em público por quem não perguntou antes. A cena é composta e fictícia, com números inventados.

Em maio, em uma feira do setor, Leocádia, diretora de operações de uma viação, disse ao microfone: "em novembro, o passageiro compra em um sistema novo". O cálculo de tarifa tem onze anos e atende 84 linhas de ônibus. A equipe de Dimas decidiu mudar esse cálculo em passos pequenos, com os testes verdes. Em agosto eram 61 passos entregues. Todo relatório de sexta terminava igual: "nenhum resultado muda".

Leocádia lê o décimo segundo e pergunta: "o que vocês fizeram desde maio?". Depois pede que tudo seja trocado de uma vez em 1º de novembro, duas semanas antes do feriado mais cheio do ano.

### O que cada um está segurando
Leocádia falou no palco porque uma concorrente tinha acabado de lançar o site dela, e o conselho cobrava resposta. Voltar atrás custa a palavra dela diante de gente que ela vê todo mês. E, pelo que recebeu por escrito, nada aconteceu.

Dimas sabe que uma troca única de 84 linhas, na véspera do feriado, é o salto que esta aula manda evitar. Mas ele também tem uma parte no nó. Desde junho desconfiava de que "sistema novo em novembro" não caberia. Contou à própria equipe, e a ela, não. Escreveu "refatoração em andamento" e esperou que ela entendesse.

### Falar a data em voz alta muda a data
Stephanie Pezzo, Mark Pezzo e Eric Stone pediram a pessoas que previssem quanto levariam em uma tarefa. Umas disseram a previsão em voz alta, a um pesquisador conhecido. Outras responderam de forma anônima. As previsões faladas foram otimistas demais, e acompanharam pior o tempo real. As anônimas não mostraram o otimismo [@pezzo2006]. Lemos o resumo. É uma tarefa de laboratório, e não um sistema de meses. O estudo também não diz o que fazer com uma promessa já feita.

Dele sai uma suspeita razoável: a plateia pode ter ajudado a escolher novembro. E sai um cuidado que serve aos dois. A próxima estimativa será escrita por três pessoas, em separado, antes de alguém falar.

### Três respostas possíveis
| Caminho | Ganha | Perde |
|---|---|---|
| Trocar as 84 linhas em 1º de novembro | a frase do palco, inteira | a chance de achar a causa se algo quebrar no feriado |
| Dizer que novembro acabou | os passos seguem no ritmo | a confiança de Leocádia, que só soube em agosto |
| Levar 6 linhas ao novo cálculo e à nova tela em novembro, e as outras até março | algo verdadeiro para mostrar, com volta possível | cinco semanas de arrumação, o programa de pontos, e quatro meses com dois cálculos no ar |

Dimas recomenda o terceiro e começa pela parte que é dele: "eu desconfiava disso em junho e não contei a você. O erro foi meu". Só então mostra o que os 61 passos compraram. Em abril, incluir uma tarifa levava nove dias. As três últimas levaram quatro. Era isso que o relatório devia ter dito toda sexta.

Leocádia não gosta. Vai ter de dizer em público que são 6 linhas, e que o programa de pontos ficou para o ano seguinte. Ela aceita com uma condição: que qualquer dúvida sobre março chegue a ela na mesma semana. Dimas também paga. Os passos que faltavam param por cinco semanas, e os dois cálculos juntos exigem comparar respostas todo dia.

::: exercicio Conte passos pequenos a quem prometeu uma data
Você entregou dois meses de refatoração e nada mudou na tela. Escreva o relato, em até seis frases, a uma diretora que prometeu novidade em público.
:::
::: solucao
Uma versão: "Leocádia, o passageiro ainda não vê diferença, e isso é esperado nesta fase. O que mudou foi o preço da próxima mudança: incluir uma tarifa levava nove dias em abril e levou quatro nas três últimas. O sistema inteiro não fica pronto em novembro. Seis linhas ficam, com a tela nova, se o programa de pontos sair do escopo. Preciso da sua decisão até quinta. O que nessa data você não pode perder?"

**Correção, de 0 a 5.** Mostra o ganho por algo que ela pode conferir, e não por número de commits (2). Diz o que não vai caber, sem esconder no fim (1). Oferece um pedaço verdadeiro, com o que sai em troca (1). Pergunta o que a promessa protege (1). Perde ponto quem culpa o palco. Se "nove para quatro" vier de três casos escolhidos a dedo, o relato engana; use todos.
:::

**Um degrau acima.** Uma principal põe no plano de todo trabalho invisível uma medida mensal que alguém de fora entenda. Uma diretora faz outra pergunta: por que a dúvida de junho só chegou em agosto? No ano anterior, a pessoa que trouxe um atraso cedo foi trocada de projeto. A equipe viu, e aprendeu a escrever "em andamento".

## Problemas em aberto
::: aberto Conferir comportamento em linguagem dinâmica
O mapeamento de AlOmar e colegas conclui que há tipos de refatoração cuja preservação de comportamento foi pouco estudada, e que várias estratégias podem ser combinadas [@alomar2021, p. 1]. **Pergunta:** em Python, quanto se ganha somando análise de tipos, busca do nome como texto e execução dos testes? **Método:** aplicar renomeações automáticas em projetos com boa suíte e contar o que cada verificação acusa sozinha. **Ameaça:** projetos com boa suíte são os menos representativos.
:::

::: aberto Refatorações compostas que terminam
A tese de Ana Carla Bibiano, na PUC-Rio, parte de uma constatação: um movimento isolado raramente elimina um cheiro, e as sequências muitas vezes param antes ou criam problemas novos. Dos 21 desenvolvedores que avaliaram o catálogo proposto, 85% disseram que o usariam [@bibiano2023]. **Pergunta:** saber de antemão a sequência inteira faz mais pessoas chegarem ao fim? **Método:** a mesma tarefa, com e sem o roteiro. **Dado:** o cheiro sumiu, e apareceu outro? **Ameaça:** dizer que usaria não é usar.
:::

::: aberto Modelos que respeitam o passo
Nos dados de Xu e colegas, as refatorações compostas são a principal fonte de falha dos modelos [@xu2026, p. 1]. **Pergunta:** obrigar o agente a testar e guardar a cada movimento melhora o acerto, ou só o custo? **Método:** as mesmas tarefas, com o laço curto e com a entrega única. **Ameaça:** as tarefas públicas podem ter entrado no treino.
:::

## Quando parar
Volte à pergunta que a parede de escalada escondia. Um movimento a mais se justifica quando torna mais barata uma mudança que você *sabe* que vem. Se não consegue dizer qual, pare e guarde. Antes de sair, faça a última conferência, que cabe em uma linha do texto da entrega: "nenhum resultado muda, conferido por estes testes, para estes usos". Se essa frase for difícil de escrever, o passo ainda não terminou.
