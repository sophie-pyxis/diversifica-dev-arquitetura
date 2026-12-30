# ideia
## As duas palavras só fazem sentido depois do corte
Um programa inteiro, sem divisão nenhuma, não tem coesão nem acoplamento. Ele tem peças e ligações entre as peças. As duas palavras nascem quando alguém traça uma linha e diz: isto fica junto, aquilo fica fora. A partir daí, cada ligação cai de um lado. Ou ela liga duas peças do mesmo grupo, ou atravessa a linha.

Lionel Briand, Sandro Morasca e Victor Basili deram a isso uma forma matemática que serve para funções, arquivos, tabelas ou serviços [@briand1996, p. 5].

::: definicao Sistema modular
Um sistema é um par $(E, R)$: um conjunto $E$ de elementos e um conjunto $R$ de relações entre eles. Um **sistema modular** acrescenta uma divisão $M$, que coloca cada elemento em um módulo e em um só. As relações internas a algum módulo formam o conjunto $IR$. As que cruzam a fronteira são as outras, $R - IR$.
:::

A **coesão** é uma medida feita sobre $IR$. O **acoplamento** é uma medida feita sobre $R - IR$. A mesma ligação muda de nome quando a linha muda de lugar, sem que ninguém edite o código. É por isso que mover uma função de arquivo pode melhorar um projeto em que nenhuma conta mudou.

A definição deixa duas escolhas para você: o que conta como elemento e o que conta como relação. Quase toda discussão sobre "este código está acoplado" é, no fundo, desacordo sobre a segunda escolha.

## Cinco relações diferentes usam o mesmo nome
| Relação observada | Como se mede | O que ela não vê |
|---|---|---|
| estrutural: um arquivo chama ou importa outro | lendo o código | a regra copiada nos três arquivos da aula |
| de execução: um chamou o outro enquanto o programa rodava | registrando as chamadas | o que não foi exercitado naquele período |
| evolutiva: os dois mudaram no mesmo commit | lendo o histórico | ligações que ainda não foram exercidas |
| de vocabulário: os dois falam das mesmas coisas | comparando palavras do código | regras iguais escritas com nomes diferentes |
| de trabalho: quem mexe em um precisa falar com quem mexe no outro | olhando tarefas e pessoas | conversas que não deixam registro |

A primeira é a mais antiga. O artigo de Stevens, Myers e Constantine sobre projeto estruturado, de 1974, é a referência que os trabalhos posteriores costumam citar quando tratam o acoplamento como força das ligações entre componentes [@stevens1974; @sousa2018, p. 26 do PDF]. Vinte anos depois, Chidamber e Kemerer propuseram seis medidas para projeto orientado a objetos e as coletaram em 634 classes de uma empresa e 1.459 de outra [@chidamber1993, p. 12 e 13]. Uma delas, a CBO, conta com quantas outras classes uma classe está acoplada.

A de execução existe porque o texto do programa nem sempre diz quem será chamado. A parte "Veja rodar" mostra um caso.

A evolutiva aparece em 1998. Gall, Hajek e Jazayeri analisaram 20 versões, cobrindo 21 meses, de um sistema de telecomunicações com mais de 10 milhões de linhas, sem olhar o código. Compararam em que versões cada programa tinha mudado. Depois abriram os relatos de mudança para conferir se o motivo era o mesmo, como um defeito com o mesmo número [@gall1998, seções 3 e 4]. Esse segundo passo costuma ser esquecido por quem copia o primeiro. A ideia ganhou vários nomes: acoplamento lógico, evolutivo, de mudança. São a mesma coisa. É a medida do desafio desta aula.

A de vocabulário foi posta à prova perguntando às pessoas. Bavota e colegas mostraram pares de classes de três sistemas Java a 76 participantes, entre estudantes, acadêmicos, profissionais e 12 desenvolvedores ativos daqueles sistemas. A medida baseada em vocabulário foi a que melhor acompanhou o que as pessoas chamavam de acoplado [@bavota2013]. Os autores explicam: parte da relação está nas palavras do código e não aparece nas chamadas.

A de trabalho é de Cataldo e colegas, que compararam três famílias de dependência em projetos de duas empresas, com 154 desenvolvedores e oito anos de atividade somados. Todas se associaram a mais falhas relatadas por clientes. As dependências lógicas explicaram a maior parte da variação, e as de fluxo de trabalho pesaram mais do que as sintáticas [@cataldo2009]. A relação que os programas de análise mostram com mais facilidade foi a que menos explicou.

## Copiar um número também é uma dependência
Gustavo Oliva e Marco Aurélio Gerosa, da USP, lembram a explicação que Meilir Page-Jones deu para dois trechos mudarem juntos: a *connascence*, algo como "nascer junto". Ela existe quando mudar um trecho obriga a mudar o outro, em alguma circunstância, para o programa continuar correto [@oliva2015, p. 287]. Isso acontece de dois modos: um depende do outro, ou os dois dependem de uma terceira coisa, como um requisito [@oliva2015, p. 288]. A oficina é o segundo modo. O balcão não depende do recibo. Os dois dependem da taxa.

O projeto espalhado e o reunido têm, os dois, três arquivos que dependem da taxa. A diferença está no que cada arquivo precisa saber:

- no espalhado, cada um sabe o **valor** da taxa e a **fórmula** que a aplica;
- no reunido, cada um sabe o **nome** `com_taxa` e a ordem dos argumentos.

O nome muda raramente, e um nome errado avisa: o Python para com `NameError` ou `ImportError`. O valor muda quando a oficina reajusta o preço, e um valor velho não avisa nada. A reunião não eliminou o acoplamento. Trocou uma dependência silenciosa e instável por outra barulhenta e estável.

## O número da aula é uma média sobre o futuro
"Quantos arquivos uma mudança toca" parece uma contagem. Para comparar projetos, ela precisa virar uma esperança matemática, isto é, uma média com pesos.

::: definicao Custo esperado de mudança
Seja $C$ o conjunto de mudanças que podem ser pedidas, $p(c)$ a chance de o próximo pedido ser $c$, e $T(c)$ o conjunto de arquivos que $c$ obriga a tocar. O custo esperado do projeto é
$$ K = \sum_{c \in C} p(c)\,\lvert T(c)\rvert $$
:::

Essa conta pode ser lida por arquivo. Trocando a ordem da soma, $K$ é a soma, para cada arquivo $f$, da chance de $f$ ser tocado: $K = \sum_f \Pr[f \in T(c)]$. Um arquivo tocado em quase toda mudança contribui com quase 1 sozinho. Dez arquivos que ninguém abre contribuem com quase 0. O tamanho do projeto some da fórmula, como a aula mostrou na prática.

A fórmula também mostra o limite da medida. $K$ depende de $p$, e $p$ fala do futuro. Não existe projeto pouco acoplado em abstrato. Existe projeto pouco acoplado **para as mudanças que vão chegar**. A aula [aula:ocultar] trata de como escolher essa aposta.

# imagine
## A ficha da entrada resolve a cópia e cria um ponto único
A oficina acerta no essencial: três cópias de um número são três chances de esquecer. A analogia engana em três pontos.

- **Papel velho continua circulando.** Trocar a ficha não recolhe os folhetos já entregues. Em software, isso é a versão antiga do aplicativo no telefone de alguém. Reunir a regra protege o que você controla.
- **A ficha errada erra para todos.** Com três cópias, um engano atinge um lugar. Com uma, atinge os três de uma vez. A cópia única pede mais cuidado, porque o alcance dela cresceu.
- **Ir até a ficha custa.** No balcão são dois passos. Entre dois serviços, é uma chamada pela rede, que pode demorar ou falhar. Reunir dentro de um programa e reunir atrás da rede são decisões com preços muito diferentes.

A analogia ainda esconde uma pergunta: quem pode escrever na ficha? Se o balcão quiser dar desconto às terças, a ficha comum vira assunto de reunião. Uma regra reunida precisa de dono.

# preveja
## Contar arquivos ou importações leva ao palpite errado
A pergunta da aula tem uma isca: o projeto reunido tem mais arquivos, logo daria mais trabalho. A mesma isca já apareceu em escala grande. MacCormack, Rusnak e Baldwin compararam versões de tamanho parecido do Linux e do Mozilla, com cerca de 1.680 arquivos cada uma. O Mozilla tinha **menos** dependências, 6.717 contra 9.110. Mesmo assim, uma mudança em um arquivo dele podia alcançar, em média, três vezes mais arquivos [@maccormack2006, tabela 1].

Quem olhasse só a quantidade de ligações escolheria o projeto errado. O que decide é por onde elas passam, e a parte "Veja rodar" mostra a conta.

## Procurar o número acha menos do que você imagina
O código da previsão procura `"1.10" in texto`. Funciona ali porque as três cópias foram escritas do mesmo jeito. Veja o que acontece quando cada pessoa escreve à sua maneira:

```python rodar
arquivos = {
    "balcao.py": "total = valor * 1.10",
    "site.py": "preco = valor * 1.1",
    "recibo.py": "linha = valor + valor / 10",
    "app.js": "const total = valor + taxa(valor, 10)",
}
for procurado in ["1.10", "1.1", "10"]:
    achados = [nome for nome, texto in arquivos.items() if procurado in texto]
    print(procurado, "->", len(achados), "de", len(arquivos), achados)
```

Os quatro arquivos cobram 10%. Nenhuma busca encontra os quatro. E a mais larga, por `10`, em um projeto de verdade traria também portas de rede, tamanhos de página e datas.

Copiar um trecho cria a dependência. Reescrevê-lo com outras palavras a esconde. Por isso o número de arquivos que você **encontra** é sempre um piso para o número de arquivos que a mudança **exige**.

## "Eu lembraria das outras cópias"
Essa previsão foi testada. Juergens e colegas examinaram cinco sistemas, quatro de empresas e um de código aberto, em busca de trechos copiados que tinham ficado diferentes entre si. Depois perguntaram a quem conhecia o código se a diferença era proposital [@juergens2009, seção 6].

| O que contaram | Grupos de cópias |
|---|---|
| todos os grupos | 1.427 |
| com alguma diferença entre as cópias | 724 |
| com diferença não intencional | 203 |
| com diferença não intencional que era defeito | 107 |

Das diferenças que ninguém quis criar, cerca de metade era defeito. O caso do recibo a 55 reais é dessa família. O estudo tem limites que os autores declaram: os sistemas não têm histórico completo, então não se sabe se cada diferença veio mesmo de uma mudança esquecida. Em um dos sistemas ninguém pôde ser consultado, e as diferenças dele foram contadas como intencionais [@juergens2009, seções 5 e 7].

## Quatro previsões comuns e o que as desmente
| Previsão | Por que falha |
|---|---|
| menos arquivos, menos trabalho | o custo é por mudança, e um arquivo enorme é tocado por quase todas |
| sem `import`, sem dependência | a cópia, a tabela e o formato comum também ligam |
| se mudaram juntos, um depende do outro | o commit pode ter misturado assuntos |
| coesão alta em uma medida, classe boa | a medida pode dar nota ruim a uma classe inteira e nota melhor a duas metades soltas, como a parte "Linha a linha" mostra |

# rodar
## Três cópias: reúna se mais de um terço das mudanças for comum
O projeto reunido ganhou na aula porque a mudança pedida valia para todos. Suponha outro pedido: só o site passa a cobrar 8%. No espalhado, você abre `site.py`. No reunido, abre `site.py` e também `taxa.py`, para criar a exceção.

Vamos pôr os dois tipos de pedido na mesma conta. São $k$ cópias da regra. Com chance $p$, a próxima mudança vale para todas. Com chance $1-p$, vale para uma só.

$$ K_{\text{separado}} = p\,k + (1-p) \qquad K_{\text{reunido}} = p + 2(1-p) $$

::: teorema Limiar da reunião
Nesse modelo, reunir toca menos arquivos em média se, e somente se, $p > 1/k$.
:::

::: demonstracao
Reunir ganha quando $p + 2(1-p) < p\,k + (1-p)$. O lado esquerdo é $2 - p$. O direito é $1 + p\,k - p$. Somando $p$ aos dois lados, sobra $2 < 1 + p\,k$, isto é, $p\,k > 1$. Os passos valem nos dois sentidos.
:::

```python rodar
from fractions import Fraction


def esperado(p, copias):
    separado = p * copias + (1 - p) * 1
    reunido = p * 1 + (1 - p) * 2
    return separado, reunido


for copias in [2, 3, 5]:
    print("cópias:", copias, "| limiar:", Fraction(1, copias))
    for p in [Fraction(1, 5), Fraction(1, 3), Fraction(1, 2), Fraction(9, 10)]:
        separado, reunido = esperado(p, copias)
        melhor = "empate" if separado == reunido else "reunir" if reunido < separado else "separar"
        print(
            f"  p={float(p):.2f}  separado={float(separado):.2f}  reunido={float(reunido):.2f}  {melhor}"
        )
```

```svg alt="Gráfico com duas retas. A do projeto separado sobe de 1 para 3 arquivos e a do reunido desce de 2 para 1. Elas se cruzam em um terço" legenda="Três cópias da regra. O eixo vertical conta arquivos tocados por mudança. À esquerda do cruzamento, deixar separado toca menos arquivos; à direita, reunir."
<svg viewBox="0 0 400 282" font-family="system-ui"><rect width="400" height="282" fill="#0f1419"/><rect x="56" y="30" width="106.66666666666666" height="198" rx="0" fill="#2b2114" stroke="none" stroke-width="2" /><rect x="162.66666666666666" y="30" width="213.33333333333334" height="198" rx="0" fill="#13291f" stroke="none" stroke-width="2" /><path d="M56.0 30.0L56.0 228.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M56.0 228.0L376.0 228.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><text x="44" y="217" font-size="15" fill="#a9b7c6" text-anchor="end">1</text><text x="44" y="137" font-size="15" fill="#a9b7c6" text-anchor="end">2</text><text x="44" y="57" font-size="15" fill="#a9b7c6" text-anchor="end">3</text><path d="M56.0 212.0L376.0 52.0" fill="none" stroke="#fb8b8b" stroke-width="4" /><path d="M56.0 132.0L376.0 212.0" fill="none" stroke="#6aaeff" stroke-width="4" stroke-dasharray="9 5"/><path d="M162.7 30.0L162.7 228.0" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="4 4"/><circle cx="162.7" cy="158.7" r="6" fill="#facc15"/><text x="109" y="50" font-size="15" fill="#facc15" text-anchor="middle">separe</text><text x="260" y="50" font-size="15" fill="#34d399" text-anchor="middle">reúna</text><text x="242" y="100" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">separado</text><text x="370" y="186" font-size="15" fill="#6aaeff" text-anchor="end" font-weight="700">reunido</text><text x="56" y="247" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="163" y="247" font-size="15" fill="#a9b7c6" text-anchor="middle">1/3</text><text x="376" y="247" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="216" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">chance de a mudança valer para todos</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M56 132L163 159L376 212"/></circle></svg>
```

Com duas cópias, mais da metade das mudanças precisa ser comum. Com cinco, um quinto já paga. Isso dá um motivo contável para o conselho de esperar a terceira cópia, que [aula:abstracao] discute a fundo.

O modelo é desta aula, não de um estudo, e tem hipóteses fortes. Cada arquivo custa o mesmo. Ninguém esquece cópia. Uma exceção sempre toca o arquivo comum. Se esquecer uma cópia custa caro, o limiar cai, e o exercício 4 pede essa conta.

## Uma dependência a mais pode ligar tudo a tudo
Contar os arquivos que mudaram olha para trás. Dá para olhar para a frente: se eu mexer neste arquivo, até onde o efeito **pode** chegar? MacCormack, Rusnak e Baldwin chamaram a resposta de custo de propagação [@maccormack2006, p. 12].

::: definicao Custo de propagação
Em um sistema de $n$ arquivos, seja $V$ a matriz em que $V_{ij} = 1$ quando $i$ alcança $j$ seguindo dependências, em qualquer número de passos, inclusive zero. O custo de propagação é a fração de casas preenchidas:
$$ PC = \frac{1}{n^2}\sum_{i,j} V_{ij} $$
:::

```python rodar
def alcance(grafo, inicio):
    vistos, pilha = {inicio}, [inicio]
    while pilha:
        for vizinho in grafo[pilha.pop()]:
            if vizinho not in vistos:
                vistos.add(vizinho)
                pilha.append(vizinho)
    return vistos


def custo(grafo):
    return sum(len(alcance(grafo, x)) for x in grafo) / len(grafo) ** 2


artigo = {"A": "BC", "B": "D", "C": "E", "D": "", "E": "F", "F": ""}
print("exemplo do artigo:", f"{custo(artigo):.1%}")

fila = {i: [i + 1] for i in range(9)} | {9: []}
anel = fila | {9: [0]}
estrela = {0: []} | {i: [0] for i in range(1, 10)}
for nome, grafo in [("fila", fila), ("anel", anel), ("estrela", estrela)]:
    ligacoes = sum(len(v) for v in grafo.values())
    print(f"{nome}: {ligacoes} dependências, propagação {custo(grafo):.0%}")
```

A primeira linha refaz o exemplo do artigo, que dá 42%. As outras comparam três formas com dez arquivos. A fila e a estrela têm as mesmas nove dependências, e uma propaga quase três vezes mais que a outra. No anel, uma décima dependência fecha o círculo e leva o custo a 100%.

```svg alt="Três desenhos de bolinhas ligadas por setas: uma fila com 55 por cento, uma estrela com 19 por cento e um anel com 100 por cento, com a seta que fecha o anel em destaque" legenda="As porcentagens são as do programa, com dez arquivos; o desenho usa seis para caber. A seta vermelha grossa é a que fecha o anel e faz todos alcançarem todos."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="68" y="28" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">fila</text><text x="200" y="28" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">estrela</text><text x="332" y="28" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">anel</text><path d="M68.0 60.0L68.0 61.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(68.0 60.0) rotate(90)"/><path d="M68.0 84.0L68.0 85.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(68.0 84.0) rotate(90)"/><path d="M68.0 108.0L68.0 109.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(68.0 108.0) rotate(90)"/><path d="M68.0 132.0L68.0 133.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(68.0 132.0) rotate(90)"/><path d="M68.0 156.0L68.0 157.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(68.0 156.0) rotate(90)"/><circle cx="68.0" cy="52.0" r="8" fill="#6aaeff"/><circle cx="68.0" cy="76.0" r="8" fill="#6aaeff"/><circle cx="68.0" cy="100.0" r="8" fill="#6aaeff"/><circle cx="68.0" cy="124.0" r="8" fill="#6aaeff"/><circle cx="68.0" cy="148.0" r="8" fill="#6aaeff"/><circle cx="68.0" cy="172.0" r="8" fill="#6aaeff"/><path d="M200.0 76.0L200.0 94.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(200.0 93.0) rotate(90)"/><path d="M234.2 100.9L217.1 106.4" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(218.1 106.1) rotate(162)"/><path d="M221.2 141.1L210.6 126.6" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(211.2 127.4) rotate(-126)"/><path d="M178.8 141.1L189.4 126.6" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(188.8 127.4) rotate(-54)"/><path d="M165.8 100.9L182.9 106.4" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(181.9 106.1) rotate(18)"/><circle cx="200.0" cy="68.0" r="8" fill="#34d399"/><circle cx="241.8" cy="98.4" r="8" fill="#34d399"/><circle cx="225.9" cy="147.6" r="8" fill="#34d399"/><circle cx="174.1" cy="147.6" r="8" fill="#34d399"/><circle cx="158.2" cy="98.4" r="8" fill="#34d399"/><circle cx="200.0" cy="112.0" r="11" fill="#facc15"/><path d="M338.9 72.0L356.2 82.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(355.4 81.5) rotate(30)"/><path d="M370.1 98.0L370.1 118.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(370.1 117.0) rotate(90)"/><path d="M363.2 138.0L345.9 148.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(346.7 147.5) rotate(150)"/><path d="M325.1 152.0L307.8 142.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(308.6 142.5) rotate(-150)"/><path d="M293.9 126.0L293.9 106.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M0 -5L9 0L0 5z" fill="#a9b7c6" transform="translate(293.9 107.0) rotate(-90)"/><path d="M300.8 86.0L318.1 76.0" fill="none" stroke="#fb8b8b" stroke-width="3.5" /><path d="M0 -5L9 0L0 5z" fill="#fb8b8b" transform="translate(317.3 76.5) rotate(-30)"/><circle cx="332.0" cy="68.0" r="8" fill="#c084fc"/><circle cx="370.1" cy="90.0" r="8" fill="#c084fc"/><circle cx="370.1" cy="134.0" r="8" fill="#c084fc"/><circle cx="332.0" cy="156.0" r="8" fill="#c084fc"/><circle cx="293.9" cy="134.0" r="8" fill="#c084fc"/><circle cx="293.9" cy="90.0" r="8" fill="#c084fc"/><text x="68" y="216" font-size="24" fill="#6aaeff" text-anchor="middle" font-weight="700">55%</text><text x="200" y="216" font-size="24" fill="#34d399" text-anchor="middle" font-weight="700">19%</text><text x="332" y="216" font-size="24" fill="#fb8b8b" text-anchor="middle" font-weight="700">100%</text><text x="68" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">9 ligações</text><text x="200" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">9 ligações</text><text x="332" y="238" font-size="15" fill="#a9b7c6" text-anchor="middle">10 ligações</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M332 68L370 90L370 134L332 156L294 134L294 90Z"/></circle></svg>
```

::: teorema Limites do custo de propagação
Para $n$ arquivos, $1/n \le PC \le 1$. O mínimo ocorre só quando não há dependência entre arquivos diferentes. O máximo ocorre só quando todo arquivo alcança todos os outros. Uma fila de $n$ arquivos tem $PC = (n+1)/(2n)$, e uma única dependência do último para o primeiro a leva a 1.
:::

::: demonstracao
Cada arquivo alcança a si mesmo, então a soma tem ao menos $n$ casas preenchidas e no máximo $n^2$. Dividindo por $n^2$, vêm os limites. A soma é $n$ exatamente quando ninguém alcança outro arquivo, o que equivale a não haver dependência entre arquivos diferentes. É $n^2$ exatamente quando todos se alcançam. Na fila, o arquivo $i$ alcança os arquivos de $i$ até $n$, que são $n - i + 1$. A soma de 1 até $n$ é $n(n+1)/2$, e a divisão por $n^2$ dá $(n+1)/(2n)$. Com a volta do último ao primeiro, qualquer arquivo chega ao fim da fila, pula para o começo e segue até onde quiser. Logo $PC = 1$.
:::

A consequência é prática. Um `import` novo não custa sempre a mesma coisa: em um ponto ele não muda nada, em outro fecha um ciclo que envolve o projeto inteiro. É por isso que tantas equipes proíbem ciclos em teste automático e toleram muitas outras dependências.

O caso real mais citado é o do Mozilla. Entre abril e dezembro de 1998, uma reforma feita para torná-lo mais modular derrubou o custo de propagação de 17,35% para 2,78% [@maccormack2006, p. 20]. O artigo mede a estrutura. Ele não mede se o trabalho ficou mais rápido.

## O texto diz quem pode ser chamado, e a execução diz quem foi
No código abaixo, a classe `Balcao` não escreve o nome de nenhuma taxa. Uma leitura do texto não acha ligação entre ela e `TaxaCheia`. Rodando, a ligação aparece, e com peso.

```python rodar
from collections import Counter

chamadas = Counter()


class Balcao:
    def cobrar(self, valor, regra):
        chamadas["Balcao", type(regra).__name__] += 1
        return regra.aplicar(valor)


class TaxaCheia:
    def aplicar(self, valor):
        return valor * 110 // 100


class TaxaZero:
    def aplicar(self, valor):
        return valor


def dia_de_trabalho():
    for cliente in range(1000):
        Balcao().cobrar(50, TaxaZero() if cliente % 100 == 0 else TaxaCheia())


dia_de_trabalho()
print("nomes de taxa escritos em Balcao: 0")
for (origem, destino), vezes in sorted(chamadas.items()):
    print(origem, "chamou", destino, vezes, "vezes")
```

Essa é a diferença entre acoplamento **estático**, lido no texto, e **dinâmico**, contado durante a execução. Henning Schnoor e Wilhelm Hasselbring perguntaram se os dois concordam. Eles instrumentaram um sistema comercial em uso real por quatro períodos de quatro semanas e registraram quase 4 bilhões de chamadas. Depois compararam as listas de classes ordenadas do maior para o menor acoplamento [@schnoor2019, seções 5 e 6].

A medida de comparação é a parte dos pares que aparece em ordem trocada: 0 quer dizer listas iguais, 0,5 é o esperado de duas listas ao acaso. Entre a leitura estática e a contagem com pesos, a média por classe ficou entre 0,39 e 0,41. Por pacote, entre 0,33 e 0,35 [@schnoor2019, tabelas 2 a 5]. As listas têm relação, e quatro em cada dez pares trocam de lugar. Quem escolhe o que separar olhando só para o texto pode errar o ponto mais movimentado do sistema. O estudo cobre um único programa, com alunos de um curso como usuários.

As duas réguas servem a perguntas diferentes. Para saber o que uma mudança pode quebrar, o texto. Para saber o que vai sofrer se uma chamada passar pela rede, a execução.

## Meça o seu próprio repositório
O experimento abaixo cria um repositório pequeno e conta quantos arquivos cada commit tocou. As três últimas linhas são as que interessam. Rode-as dentro de um projeto seu.

```shell rodar
git init -q oficina && cd oficina
echo 1 > taxa.py; echo 1 > site.py; echo 1 > recibo.py
git add . && git commit -q -m "primeira versao"
echo 2 > taxa.py; git commit -q -a -m "reajusta a taxa"
echo 2 > site.py; echo 2 > recibo.py; git commit -q -a -m "troca o rodape"
echo 3 > site.py; git commit -q -a -m "corrige o titulo"
git log --name-only --format=format:@ |
  awk '/^@/ {if (n) print n; n = 0; next} NF {n++} END {if (n) print n}' |
  sort -n | awk '{v[NR] = $1; s += $1} END {print NR " commits, media " s/NR ", maior " v[NR]}'
```

Ao ler o resultado do seu projeto, prefira a mediana e os percentis à média. Poucas mudanças enormes puxam a média para cima. No Mozilla, só 5,93% das correções alteravam mais de 11 arquivos, segundo um levantamento citado por Luciana Silva [@silva2015, p. 46]. Separe também o commit inicial e as formatações automáticas, que não dizem nada sobre acoplamento.

# linhas
## O que uma medida precisa respeitar para se chamar coesão ou acoplamento
A linha 13 da previsão conta arquivos em que um texto aparece. É uma medida honesta para aquele caso. Para saber se um número qualquer merece o nome de coesão ou de acoplamento, Briand, Morasca e Basili propuseram propriedades que ele deve cumprir [@briand1996, p. 15 a 19]. Em palavras:

| Propriedade | Coesão | Acoplamento |
|---|---|---|
| faixa | fica entre 0 e um máximo, para comparar módulos de tamanhos diferentes | nunca é negativo, e não tem máximo |
| zero | é 0 se não há ligação interna | é 0 se nenhuma ligação cruza a fronteira |
| ligação nova | uma ligação interna a mais não a diminui | uma ligação externa a mais não o diminui |
| fusão de módulos | juntar dois módulos sem relação entre si não a aumenta | juntar dois módulos não o aumenta; se não havia relação entre eles, ele é a soma dos dois |

Os autores avisam que o conjunto não é completo nem totalmente objetivo, e que outras escolhas seriam possíveis [@briand1996]. Mesmo assim ele já reprova medidas propostas a sério. Um exemplo do próprio artigo: usar a **mediana** do acoplamento entre pares como nota do sistema. Se você acrescenta uma ligação fraca, a mediana pode cair, e a nota melhora porque o projeto ficou mais ligado [@briand1996, p. 20].

## Acoplamento zero existe, e ele se chama um arquivo só
Das propriedades sai um resultado que muda o jeito de usar as duas palavras.

::: teorema Nenhuma das duas medidas escolhe o corte sozinha
Em qualquer sistema: (a) o corte que põe tudo em um único módulo tem acoplamento 0; (b) o corte que põe cada elemento no seu próprio módulo tem coesão 0, se nenhum elemento se relaciona consigo mesmo.
:::

::: demonstracao
(a) Com um módulo só, toda relação é interna, então $IR = R$ e $R - IR$ é vazio. Pela propriedade do zero, o acoplamento é 0, o menor valor possível. (b) Com um elemento por módulo, uma relação interna teria de ligar o elemento a ele mesmo. Como isso não ocorre, $IR$ é vazio, e a coesão é 0.
:::

Quem recebe a meta "reduza o acoplamento" pode cumpri-la colando os arquivos. Quem recebe "divida em partes menores" pode cumpri-la até destruir toda a coesão. Uma decisão de corte precisa das duas forças ao mesmo tempo, ou de um custo que as combine.

O experimento usa um custo inspirado no de MacCormack e colegas. Uma ligação dentro de um módulo custa o quadrado do tamanho do módulo. Uma ligação que atravessa custa o quadrado do tamanho do sistema [@maccormack2006, p. 14]. O sistema tem dois trios bem ligados e uma ponte entre eles, e o programa testa todos os cortes possíveis.

```python rodar
elementos = "abcdef"
ligacoes = ["ab", "bc", "ac", "de", "ef", "df", "cd"]


def particoes(itens):
    if not itens:
        yield []
        return
    primeiro, resto = itens[0], itens[1:]
    for p in particoes(resto):
        yield [primeiro] + p
        for i in range(len(p)):
            yield p[:i] + [primeiro + p[i]] + p[i + 1 :]


def fora(p):
    return sum(not any(a in m and b in m for m in p) for a, b in ligacoes)


def custo(p):
    total = 0
    for a, b in ligacoes:
        junto = [m for m in p if a in m and b in m]
        total += len(junto[0]) ** 2 if junto else len(elementos) ** 2
    return total


todas = list(particoes(elementos))
print("cortes possíveis:", len(todas))
print("menor acoplamento:", min(todas, key=fora), "com", min(map(fora, todas)))
print("menor custo:", min(todas, key=custo), "com", min(map(custo, todas)))
print("tudo junto custa", custo(["abcdef"]), "e tudo separado custa", custo(list(elementos)))
```

```svg alt="O mesmo grafo de seis letras cortado de dois jeitos. À esquerda, um bloco com tudo e custo 252. À direita, dois trios ligados por uma ponte e custo 90" legenda="O bloco único tem acoplamento zero e custa mais, porque cada ligação vive em um módulo de seis. Os dois trios pagam uma travessia, em amarelo, e custam menos."
<svg viewBox="0 0 400 196" font-family="system-ui"><rect width="400" height="196" fill="#0f1419"/><text x="100" y="22" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">um módulo só</text><text x="300" y="22" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">dois módulos</text><path d="M200.0 14.0L200.0 186.0" fill="none" stroke="#33414f" stroke-width="2" /><rect x="18" y="34" width="164" height="100" rx="14" fill="#1b2a3a" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="6 4"/><path d="M40.0 56.0L40.0 112.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M40.0 112.0L82.0 84.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M40.0 56.0L82.0 84.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M118.0 84.0L160.0 56.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M160.0 56.0L160.0 112.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M118.0 84.0L160.0 112.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M82.0 84.0L118.0 84.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><circle cx="40.0" cy="56.0" r="11" fill="#6aaeff"/><text x="40" y="61.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">a</text><circle cx="40.0" cy="112.0" r="11" fill="#6aaeff"/><text x="40" y="117.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">b</text><circle cx="82.0" cy="84.0" r="11" fill="#6aaeff"/><text x="82" y="89.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">c</text><circle cx="118.0" cy="84.0" r="11" fill="#6aaeff"/><text x="118" y="89.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">d</text><circle cx="160.0" cy="56.0" r="11" fill="#6aaeff"/><text x="160" y="61.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">e</text><circle cx="160.0" cy="112.0" r="11" fill="#6aaeff"/><text x="160" y="117.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">f</text><rect x="218" y="34" width="80" height="100" rx="14" fill="#13291f" stroke="#34d399" stroke-width="2" /><rect x="302" y="34" width="80" height="100" rx="14" fill="#13291f" stroke="#34d399" stroke-width="2" /><path d="M240.0 56.0L240.0 112.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M240.0 112.0L282.0 84.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M240.0 56.0L282.0 84.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M318.0 84.0L360.0 56.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M360.0 56.0L360.0 112.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M318.0 84.0L360.0 112.0" fill="none" stroke="#a9b7c6" stroke-width="2.5" /><path d="M282.0 84.0L318.0 84.0" fill="none" stroke="#facc15" stroke-width="4" /><circle cx="240.0" cy="56.0" r="11" fill="#6aaeff"/><text x="240" y="61.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">a</text><circle cx="240.0" cy="112.0" r="11" fill="#6aaeff"/><text x="240" y="117.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">b</text><circle cx="282.0" cy="84.0" r="11" fill="#6aaeff"/><text x="282" y="89.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">c</text><circle cx="318.0" cy="84.0" r="11" fill="#6aaeff"/><text x="318" y="89.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">d</text><circle cx="360.0" cy="56.0" r="11" fill="#6aaeff"/><text x="360" y="61.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">e</text><circle cx="360.0" cy="112.0" r="11" fill="#6aaeff"/><text x="360" y="117.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">f</text><text x="100" y="160" font-size="15" fill="#a9b7c6" text-anchor="middle">nada atravessa</text><text x="300" y="160" font-size="15" fill="#facc15" text-anchor="middle">uma ligação atravessa</text><text x="100" y="182" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">custo 252</text><text x="300" y="182" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">custo 90</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" repeatCount="indefinite" path="M294 84H306"/></circle></svg>
```

O menor acoplamento escolhe o bloco único. O menor custo encontra os dois trios. Repare na última linha: juntar tudo e separar tudo empatam no pior valor, 252. O expoente 2 é uma escolha. Os autores dizem que não há valor certo e recomendam testar se a conclusão resiste à troca [@maccormack2006, p. 14].

Com seis elementos há 203 cortes. O número cresce tão depressa que, em um sistema real, os programas procuram uma boa solução sem garantia de achar a melhor.

## O juiz automático discorda de si mesmo
Se um programa consegue testar todos os cortes de seis elementos, por que não deixar que ele divida o sistema? A ideia se chama agrupamento, e tem décadas. O programa procura o corte que dá a melhor nota. Então tudo depende da nota.

Uma nota muito usada, a TurboMQ, dá a cada módulo a fração $\mu/(\mu + \epsilon/2)$, em que $\mu$ são as ligações internas e $\epsilon$ as que saem ou entram. Depois soma. Como a soma favorece quem cria muitos módulos, Lutellier e colegas passaram a dividi-la pelo número de módulos [@lutellier2018, seção 5.5]. Veja as duas versões no nosso grafo:

```python rodar
ligacoes = ["ab", "bc", "ac", "de", "ef", "df", "cd"]


def fator(modulo):
    dentro = sum(a in modulo and b in modulo for a, b in ligacoes)
    fora = sum((a in modulo) != (b in modulo) for a, b in ligacoes)
    return dentro / (dentro + 0.5 * fora) if dentro else 0


for corte in [["abcdef"], ["abc", "def"], ["ab", "c", "d", "ef"]]:
    soma = sum(map(fator, corte))
    print(corte, f"soma {soma:.2f}, média {soma / len(corte):.2f}")
```

A soma prefere os dois trios. A média prefere o bloco único, com nota máxima. Os autores relatam o mesmo defeito em sistemas reais: juntar tudo garante 100% [@lutellier2018, seção 7.1]. É o teorema anterior, agora escondido dentro de uma ferramenta.

A outra forma de avaliar é comparar com o corte que as pessoas do projeto reconhecem como certo. Obter esse corte para o navegador Chromium levou dois anos de conversas com a equipe. Com ele em mãos, os autores compararam nove variantes de técnicas em cinco sistemas [@lutellier2018, seções 1 e 3].

| Sistema | Melhor técnica de agrupamento | Usar as pastas como estão |
|---|---|---|
| Bash | 59 | 57 |
| ITK | 68 | 59 |
| Chromium | 79 | 69 |
| ArchStudio | 78 | 88 |
| Hadoop | 41 | 63 |

Os números são de semelhança com o corte reconhecido, de 0 a 100, sempre na melhor configuração de cada técnica [@lutellier2018, tabelas 2 a 6]. Em dois dos cinco sistemas, a divisão em pastas que já existia ficou mais perto do que qualquer algoritmo. Há um desconto a fazer: em parte dos sistemas o corte de referência nasceu da própria estrutura de pastas, o que favorece a última coluna. E, com a outra medida de semelhança do mesmo artigo, as pastas ganham em um sistema só, o Hadoop [@lutellier2018, tabelas 7 a 11]. Até o juiz do juiz importa.

O tipo de dado também pesa. Trocar "este arquivo inclui aquele" por "este usa um símbolo daquele" melhorou quase todos os resultados [@lutellier2018, seção 6.1]. Um agrupamento feito com dependências mal extraídas mede a extração.

## O que a LCOM mede de fato
A medida LCOM, de Chidamber e Kemerer, quer dizer "falta de coesão entre métodos". Conte os pares de métodos que não têm nenhuma variável em comum, $\lvert P\rvert$, e os que têm, $\lvert Q\rvert$. O resultado é $\lvert P\rvert - \lvert Q\rvert$, ou 0 se a conta der negativa. Se nenhum método usa variável, a definição também dá 0. Os autores sugerem ler um valor alto como sinal de que a classe tenta fazer coisas demais e talvez deva ser dividida [@chidamber1993, p. 25 a 28].

O programa calcula a LCOM e outras duas medidas. "Pedaços" conta quantos grupos de métodos não têm ligação nenhuma entre si. "Densidade" é a fração dos pares que compartilham algo.

```python rodar
from itertools import combinations


def lcom(metodos):
    if not any(metodos):
        return 0
    pares = list(combinations(metodos, 2))
    com = sum(bool(a & b) for a, b in pares)
    return max(len(pares) - 2 * com, 0)


def pedacos(metodos):
    grupos = []
    for m in metodos:
        juntos = [g for g in grupos if g & m]
        grupos = [g for g in grupos if not g & m] + [set(m).union(*juntos)]
    return len(grupos)


def densidade(metodos):
    pares = list(combinations(metodos, 2))
    return sum(bool(a & b) for a, b in pares) / len(pares)


metades = [{"nome"}] * 5 + [{"preco"}] * 5
classes = {
    "corrente": [{i, i + 1} for i in range(10)],
    "duas metades": metades,
    "metades e construtor": metades + [{"nome", "preco"}],
    "nenhum atributo": [set()] * 4,
    "um só usa atributo": [{"nome"}] + [set()] * 3,
}
print("classe                 LCOM  pedaços  densidade")
for nome, c in classes.items():
    print(f"{nome:<22} {lcom(c):>4} {pedacos(c):>8} {densidade(c):>10.2f}")
```

```svg alt="Três desenhos. Uma corrente de métodos com LCOM 27. Dois grupos de métodos, cada um em volta da sua variável, com LCOM 5. Os mesmos grupos ligados por um construtor vermelho, com LCOM 0" legenda="Círculos são métodos e quadrados são variáveis, em versão reduzida; os valores são os do programa, com dez métodos, mais o construtor no terceiro caso. O construtor vermelho encosta nas duas variáveis e sozinho leva a nota a zero."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="68" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">corrente</text><text x="200" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">duas metades</text><text x="332" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">com construtor</text><path d="M92.0 50.0L44.0 70.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M44.0 70.0L92.0 90.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M92.0 90.0L44.0 110.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M44.0 110.0L92.0 130.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M92.0 130.0L44.0 150.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><circle cx="92.0" cy="50.0" r="8" fill="#6aaeff"/><circle cx="44.0" cy="70.0" r="8" fill="#6aaeff"/><circle cx="92.0" cy="90.0" r="8" fill="#6aaeff"/><circle cx="44.0" cy="110.0" r="8" fill="#6aaeff"/><circle cx="92.0" cy="130.0" r="8" fill="#6aaeff"/><circle cx="44.0" cy="150.0" r="8" fill="#6aaeff"/><path d="M154.0 56.0L170.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M186.0 56.0L170.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M170.0 84.0L170.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><circle cx="154.0" cy="56.0" r="8" fill="#6aaeff"/><circle cx="186.0" cy="56.0" r="8" fill="#6aaeff"/><circle cx="170.0" cy="84.0" r="8" fill="#6aaeff"/><rect x="161" y="111" width="18" height="18" rx="3" fill="#facc15" stroke="none" stroke-width="2" /><path d="M214.0 56.0L230.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M246.0 56.0L230.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M230.0 84.0L230.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><circle cx="214.0" cy="56.0" r="8" fill="#6aaeff"/><circle cx="246.0" cy="56.0" r="8" fill="#6aaeff"/><circle cx="230.0" cy="84.0" r="8" fill="#6aaeff"/><rect x="221" y="111" width="18" height="18" rx="3" fill="#c084fc" stroke="none" stroke-width="2" /><path d="M286.0 56.0L302.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M318.0 56.0L302.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M302.0 84.0L302.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><circle cx="286.0" cy="56.0" r="8" fill="#6aaeff"/><circle cx="318.0" cy="56.0" r="8" fill="#6aaeff"/><circle cx="302.0" cy="84.0" r="8" fill="#6aaeff"/><path d="M302.0 120.0L332.0 150.0" fill="none" stroke="#fb8b8b" stroke-width="3" /><rect x="293" y="111" width="18" height="18" rx="3" fill="#facc15" stroke="none" stroke-width="2" /><path d="M346.0 56.0L362.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M378.0 56.0L362.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><path d="M362.0 84.0L362.0 120.0" fill="none" stroke="#a9b7c6" stroke-width="2" /><circle cx="346.0" cy="56.0" r="8" fill="#6aaeff"/><circle cx="378.0" cy="56.0" r="8" fill="#6aaeff"/><circle cx="362.0" cy="84.0" r="8" fill="#6aaeff"/><path d="M362.0 120.0L332.0 150.0" fill="none" stroke="#fb8b8b" stroke-width="3" /><rect x="353" y="111" width="18" height="18" rx="3" fill="#c084fc" stroke="none" stroke-width="2" /><circle cx="332.0" cy="150.0" r="10" fill="#fb8b8b"/><text x="200" y="150" font-size="15" fill="#a9b7c6" text-anchor="middle">nada em comum</text><text x="68" y="196" font-size="19" fill="#fb8b8b" text-anchor="middle" font-weight="700">LCOM 27</text><text x="200" y="196" font-size="19" fill="#facc15" text-anchor="middle" font-weight="700">LCOM 5</text><text x="332" y="196" font-size="19" fill="#34d399" text-anchor="middle" font-weight="700">LCOM 0</text><text x="200" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">zero seria a nota perfeita</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M302 120L332 150L362 120"/></circle></svg>
```

Leia a tabela procurando a classe que você dividiria. É a segunda: metade cuida do nome, metade do preço.

- A **LCOM** acusa a corrente, que é uma peça só, com 27, e dá 5 às metades coladas.
- A **densidade** também se engana: 0,20 para a corrente e 0,44 para as metades.
- Os **pedaços** acertam, até alguém escrever um construtor. Ele toca as duas variáveis, liga tudo, e as três medidas passam a aprovar a classe. A LCOM vira 0.

As duas últimas linhas mostram o pior. Quatro métodos sem nenhuma variável recebem LCOM 0, a nota perfeita. Faça um deles usar uma variável, e a nota piora para 6.

::: teorema A LCOM não cresce com a falta de coesão
(a) Uma corrente de $n \ge 4$ métodos, em que cada um compartilha uma variável só com o vizinho, tem LCOM $(n-1)(n-4)/2$, que cresce sem limite, embora a classe seja uma peça só. (b) Existem classes em que acrescentar uma relação interna aumenta a LCOM.
:::

::: demonstracao
(a) Há $n(n-1)/2$ pares, e $n-1$ deles compartilham algo. Então $\lvert P\rvert - \lvert Q\rvert = n(n-1)/2 - 2(n-1) = (n-1)(n-4)/2$, que é positivo para $n > 4$ e cresce com o quadrado de $n$. (b) Tome uma classe com $n \ge 2$ métodos que não usam variável: a LCOM é 0. Faça um método usar uma variável. Agora existe uso, nenhum par compartilha nada, e a LCOM é $n(n-1)/2 > 0$.
:::

Nada disso é descoberta nossa. Briand, Daly e Wüst reuniram as medidas de coesão para classes e testaram cada uma contra as quatro propriedades. A LCOM falhou na faixa e na monotonicidade, com a mesma anomalia da parte (b). Eles citam também a corrente, proposta por Hitz e Montazeri, com os valores 2, 5, 9 e 14 para 5, 6, 7 e 8 métodos [@briand1998, p. 92 e 93]. A fórmula acima dá os mesmos quatro números. Só três famílias de medida cumpriram tudo, e cumprir as propriedades, dizem eles, ainda não prova utilidade [@briand1998, p. 90 e 91].

Então o que a LCOM mede? Uma mistura de três coisas: quantos métodos a classe tem, porque os pares crescem com o quadrado; quantos deles só leem ou gravam uma variável, porque cada um vira par sem nada em comum; e, por último, a ligação entre os métodos. Em um estudo com sistemas de estudantes, ela foi a única das seis medidas sem relação significativa com defeitos. O motivo apontado foi o excesso de zeros [@briand1998, p. 103].

A conclusão prática é modesta. Conte os pedaços sem o construtor e sem os métodos de leitura e gravação. Se der mais de um, leia a classe. Se der um, a medida não disse nada sobre o motivo de as partes estarem juntas, que é a pergunta de [aula:srp].

## O par que muda junto: suporte, confiança e o que falta neles
O desafio da aula conta quantas vezes cada par mudou junto. Zimmermann e colegas transformaram essa conta em recomendação, no estilo "quem mudou esta função também mudou aquela" [@zimmermann2005]. Duas medidas ordenam as sugestões:

- **suporte**: em quantos commits os dois lados mudaram juntos;
- **confiança** da regra "se A mudou, B muda": suporte dividido pelo número de commits que mudaram A.

No desafio, `recibo` e `site` têm suporte 3. A confiança de recibo para site é $3/3 = 1$. A de site para recibo é $3/4$. A relação tem direção: o recibo nunca mudou sem o site, e o site já mudou sem o recibo.

Falta uma pergunta: esse resultado poderia ser acaso? O site mudou em 4 dos 5 commits. Quase qualquer arquivo pareceria ligado a ele. O **ganho** corrige isso ao dividir a confiança pela frequência normal de B. E a chance de um encontro assim por sorteio sai de uma contagem de combinações.

::: definicao Chance de coincidência
Em $N$ commits, o arquivo A mudou em $a$ e o B em $b$. Se os $b$ commits de B fossem sorteados sem olhar para A, a chance de ao menos $s$ encontros seria
$$ \Pr[X \ge s] = \sum_{k \ge s} \frac{\binom{a}{k}\binom{N-a}{b-k}}{\binom{N}{b}} $$
:::

```python rodar
from math import comb


def ao_acaso(commits, a, b, juntos):
    """Chance de ao menos `juntos` encontros se os commits fossem sorteados."""
    casos = sum(comb(a, k) * comb(commits - a, b - k) for k in range(juntos, min(a, b) + 1))
    return casos / comb(commits, b)


for commits, a, b, juntos in [(5, 4, 3, 3), (50, 4, 3, 3), (500, 40, 30, 3), (500, 40, 30, 15)]:
    confianca = juntos / b
    ganho = confianca / (a / commits)
    print(
        f"{commits} commits, {a} e {b} mudanças, {juntos} juntas: "
        f"confiança {confianca:.2f}, ganho {ganho:.2f}, acaso {ao_acaso(commits, a, b, juntos):.2g}"
    )
for arquivos in [3, 30, 300]:
    print("um commit com", arquivos, "arquivos cria", comb(arquivos, 2), "pares")
```

A primeira linha é o desafio da aula. A confiança é total, e ainda assim um sorteio produziria os três encontros em 40% das vezes. Os mesmos números em 50 commits já não parecem sorte. É por isso que a explicação do desafio diz "uma pista, e não uma prova": com cinco commits, nem a pista é forte.

Duas cautelas. Em um projeto com 1.000 arquivos há 499.500 pares, e alguns vão coincidir por azar mesmo com chance de um em mil. E commits não são sorteios independentes: na mesma semana, a mesma pessoa mexe no mesmo assunto. O cálculo é uma linha de base para desconfiar, e não um veredito.

As três últimas linhas da saída explicam uma regra de limpeza. Um commit que toca 300 arquivos cria 44.850 pares de uma vez. Zimmermann e colegas ignoraram mudanças com mais de 30 itens [@zimmermann2005, p. 432]. Silva descartou commits espalhados por mais de dez pacotes [@silva2015, p. 45]. Sem esse corte, uma única formatação automática domina o resultado.

## Duas réguas juntas acham mais do que a melhor sozinha
Mudar um arquivo e descobrir o que mais precisa mudar é o uso mais prático de tudo isto. Hassan e Holt compararam quatro fontes de sugestão em cinco sistemas abertos. O histórico achava 87% do que faltava, mas só 6% das sugestões estavam certas. Seguir só as chamadas do código foi pior [@oliva2015, p. 313].

Malcom Gethers, em tese de doutorado, juntou o histórico com a semelhança de vocabulário entre arquivos. No servidor Apache, em listas de 30 sugestões, o vocabulário achou 58% dos arquivos certos, o histórico achou 51%, e os dois juntos, 70% [@gethers2012, p. 112]. A explicação está em outra tabela: os acertos em comum nunca passaram de 46% [@gethers2012, p. 110]. As duas réguas enxergam ligações diferentes, como a tabela de cinco relações do início da aula previa.

O preço também aparece ali. Com 30 sugestões, só de 4% a 6% estavam certas, conforme a opção [@gethers2012, p. 114]. São uns dois acertos por lista. Para quem revisa uma mudança arriscada, vale ler a lista. Como alarme a cada commit, ninguém aguentaria.

# quebre
## Classe grande tem mais de tudo, inclusive defeito
Muitos estudos mostraram que classes mais acopladas têm mais defeitos. Em 2001, El Emam e colegas fizeram uma pergunta incômoda: e se as duas coisas crescerem só porque a classe é grande? Em um sistema de telecomunicações em C++, eles encontraram um efeito forte do tamanho e puseram em dúvida as validações anteriores [@elemam2001].

O experimento mostra como isso acontece. Os dados são sorteados para a aula, e neles o acoplamento **não** causa defeito nenhum. Os dois dependem só do tamanho.

```python rodar
import random
from statistics import correlation


def sortear(quantas, semente):
    sorteio = random.Random(semente)
    tamanho = [sorteio.randint(20, 1000) for _ in range(quantas)]
    acoplamento = [t / 50 + sorteio.uniform(-4, 4) for t in tamanho]
    defeitos = [t / 100 + sorteio.uniform(-3, 3) for t in tamanho]
    return tamanho, acoplamento, defeitos


tamanho, acoplamento, defeitos = sortear(2000, semente=13)
bruta = correlation(acoplamento, defeitos)
at, dt = correlation(acoplamento, tamanho), correlation(defeitos, tamanho)
parcial = (bruta - at * dt) / ((1 - at**2) * (1 - dt**2)) ** 0.5
print(f"acoplamento e defeitos: {bruta:.2f}")
print(f"a mesma relação, com o tamanho descontado: {parcial:.2f}")
```

A relação de 0,80 impressionaria em um relatório. Descontado o tamanho, sobra 0,02. Zhou, Leung e Xu repetiram a pergunta para a tendência a mudar, com dados do Eclipse. Encontraram o mesmo tipo de confusão: para muitas medidas, o tamanho explica toda a associação ou até inverte o sinal [@zhou2009].

```svg alt="Uma caixa de tamanho no alto manda setas para acoplamento e para defeitos. Entre os dois de baixo há só uma linha tracejada com 0,80" legenda="As setas amarelas são as únicas causas no experimento. A linha tracejada é a correlação que aparece para quem não mediu o tamanho."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><rect x="130" y="20" width="140" height="46" rx="6" fill="#3d3413" stroke="#facc15" stroke-width="2" /><text x="200" y="49" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">tamanho</text><rect x="14" y="140" width="150" height="46" rx="6" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="89" y="169" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">acoplamento</text><rect x="236" y="140" width="150" height="46" rx="6" fill="#43262a" stroke="#fb8b8b" stroke-width="2" /><text x="311" y="169" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">defeitos</text><path d="M168.0 68.0L109.4 132.1" fill="none" stroke="#facc15" stroke-width="3" /><path d="M0 -5L9 0L0 5z" fill="#facc15" transform="translate(110.1 131.4) rotate(132)"/><path d="M232.0 68.0L290.6 132.1" fill="none" stroke="#facc15" stroke-width="3" /><path d="M0 -5L9 0L0 5z" fill="#facc15" transform="translate(289.9 131.4) rotate(48)"/><path d="M168.0 163.0L232.0 163.0" fill="none" stroke="#a9b7c6" stroke-width="3" stroke-dasharray="6 5"/><text x="200" y="132" font-size="18" fill="#a9b7c6" text-anchor="middle" font-weight="700">0,80</text><text x="200" y="212" font-size="15" fill="#a9b7c6" text-anchor="middle">associados, sem um causar o outro</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M168 68L104 138"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M232 68L296 138"/></circle></svg>
```

A discussão não parou aí. Tahir, Bennin, Xiao e MacDonell refizeram a análise em 23 sistemas, contra o único sistema com 174 classes do estudo de 2001. O papel do tamanho apareceu de modo mais constante justamente no acoplamento entre classes, a CBO: em 13 dos 23 sistemas, no modelo que conta defeitos [@tahir2021, seção 4.2]. Os autores concluem que o efeito varia de sistema para sistema e deve ser examinado em cada conjunto de dados.

As tabelas dos dois sistemas que eles detalham trazem algo útil para a nossa pergunta. No Mylyn e no Xerces, depois de pôr o tamanho no modelo, a CBO **continuou** associada a defeitos, com efeito menor. A LCOM não: o que sobrava dela deixou de se distinguir de zero [@tahir2021, tabelas 5 e 6]. Esta leitura é da aula, sobre dois sistemas. Ela sugere que parte do sinal do acoplamento é própria dele, e que boa parte do sinal da LCOM era tamanho.

Uma correlação sem controle de tamanho, portanto, não serve de argumento. E com controle, a resposta não é "zero" nem "tudo".

## O que se sabe sobre mudar junto e quebrar
Kirbas e colegas olharam sete anos de dois sistemas industriais, um financeiro legado e um de telecomunicações, com 176 mil arquivos. Três resultados deles valem mais do que a manchete [@kirbas2017].

- **A força varia muito.** Entre os módulos, a correlação de mudança conjunta com defeitos foi de 0 a 0,8. Em parte deles não havia relação nenhuma [@kirbas2017, p. 11].
- **O efeito por arquivo é pequeno.** No modelo final, cada arquivo a mais que muda junto multiplica a razão de chances de defeito por 1,08. Cada desenvolvedor a mais a multiplica por 2,67 [@kirbas2017, p. 10].
- **O caminho do defeito é o desta aula.** Na leitura manual, eles acharam falhas em que uma mudança não chegou a todos os arquivos ligados, sem que houvesse ligação estrutural entre eles [@kirbas2017, p. 9].

O segundo item pede cuidado. As duas razões usam unidades diferentes, um arquivo e uma pessoa, e não formam um ranking direto. Ainda assim, combinam com o achado de Cataldo e colegas sobre dependências de trabalho [@cataldo2009]. Quem só olha para o código vê uma parte da história. A ligação entre desenho e organização é assunto de [aula:conway].

O mesmo desenho aparece em um projeto aberto. Igor Wiese e colegas, de universidades do Paraná e de São Paulo, seguiram seis versões do Apache Aries. Entre os pares que mais mudavam juntos, de 57% a 100% tinham ao menos um defeito ligado, conforme a versão, e a correlação geral foi moderada, 0,46 [@wiese2015, seção 3.1]. Essa correlação não desconta o tamanho, e o próprio conserto de um defeito cria o par. O exercício 9 pede que você desfaça esse nó.

## Copiar é sempre ruim? Dois estudos, duas respostas
::: debate Juergens e colegas, de um lado; Kapser e Godfrey, de outro
**Juergens e colegas (2009)** partiram das diferenças entre cópias e perguntaram quais eram defeito. Acharam 107 grupos defeituosos em cinco sistemas e concluíram que copiar importa [@juergens2009].

**Kapser e Godfrey (2008)** partiram das cópias e perguntaram quais faziam sentido como projeto. No servidor Apache, com trechos de 30 símbolos ou mais, 71% de 59 grupos foram julgados bons. No Gnumeric, na mesma condição, 33% [@kapser2008, seção 4.6]. Copiar para experimentar sem arriscar a parte estável, ou para atender duas plataformas, foi muitas vezes a melhor escolha.

Os dois podem ter razão, porque respondem a perguntas diferentes. Um mede o que acontece quando as cópias **deviam** ser iguais. O outro mostra que muitas **não deviam**. Os limites também diferem: no estudo de Kapser e Godfrey quem julgou cada caso foi um dos próprios autores, como eles mesmos avisam [@kapser2008, seção 4.7].
:::

A aula [aula:abstracao] entra nessa disputa com mais estudos. Aqui interessa a ligação com o modelo do limiar, que une os dois. Cópia que nasce para divergir tem $p$ baixo, e reunir custaria mais. Cópia que representa uma regra só tem $p$ perto de 1, e cada uma é um recibo a 55 reais esperando a vez.

## Reunir a regra também decide quem espera
O limiar $1/k$ conta arquivos. Ele não conta quem precisa pedir licença a quem. Quando três cópias viram uma, alguém ganha o direito de dizer "ainda não", e isso raramente aparece no desenho. A empresa, as pessoas e os números desta cena são fictícios.

Uma rede de estacionamentos dá alguns minutos de tolerância na saída. O número está em três programas: o da **cancela**, o do **caixa** e o do **aplicativo**. Em março, a tolerância passou de 10 para 15 minutos. O caixa ficou para trás e cobrou 12 reais, por engano, de 212 pessoas. O diretor Hermínio devolveu 2.544 reais e escreveu a todos: "essa regra passa a existir em um lugar só".

O histórico do ano parece lhe dar razão. A regra mudou 20 vezes, e 8 mudanças valiam para os três programas. São 40%, acima de um terço.

| Desenho | Arquivos tocados no ano | Quem aprova a mudança |
|---|---|---|
| Três cópias | $8 \times 3 + 12 = 36$ | cada equipe, a sua |
| Uma regra, na cancela | $8 + 12 \times 2 = 32$ | a equipe da cancela, sempre |
| Regra comum, e exceções em arquivo próprio | $8 + 10 + 2 \times 2 = 22$ | a cancela na regra, o aplicativo nas exceções |

### O que cada equipe está defendendo
Plínio cuida da cancela. Se o programa dele errar às 23h, há um carro preso, uma fila atrás e um telefone tocando, e o telefone é o dele. Por isso ele publica a cada 14 dias, depois de testar em uma cancela de verdade. Para Plínio, reunir a regra ali é pôr o número onde alguém cuida dele.

Zilda cuida do aplicativo. Das 12 mudanças próprias, 10 foram dela: 30 minutos perto do hospital, 25 em dia de jogo. Ela publica quando precisa. Com a regra na cancela, cada promoção espera a próxima publicação de Plínio, sete dias em média. Somando, são 70 dias de espera por ano que nenhuma contagem de arquivos mostra.

Zilda diz na reunião: "vocês estão centralizando por causa de um erro que não foi meu". Plínio responde: "e quando a sua promoção prender um carro, quem atende?". Os dois estão certos.

### A espera cresce com o número de pessoas
James Herbsleb e Audris Mockus mediram o atraso em uma organização que desenvolvia em vários lugares. Uma tarefa dividida entre locais levava cerca de duas vezes e meia o tempo de uma tarefa parecida feita em um local só. Os dados apontam para um mecanismo: a tarefa dividida envolve **mais gente**, e o número de pessoas anda junto com o tempo de calendário. O resultado se repetiu em outra organização [@herbsleb2003].

Lemos o resumo. O estudo fala de locais diferentes, e as equipes de Plínio e Zilda dividem um andar. Aplicar a ideia à fronteira entre duas equipes é inferência desta aula. Ela sugere uma pergunta que falta no modelo do limiar: **a cada mudança, quantas pessoas precisam dizer sim?**

### A saída tem preço para os dois
Eles escolhem a terceira linha da tabela. A tolerância comum mora em um arquivo da cancela. As exceções moram em outro, do aplicativo, e a cancela as lê. Zilda publica sozinha qualquer exceção entre 15 e 30 minutos. Fora dessa faixa, a cancela recusa o valor e usa o comum.

Plínio perde a última palavra sobre o que a cancela faz, dentro da faixa. Zilda perde a liberdade de anunciar uma hora grátis no sábado sem combinar. O projeto ganha um arquivo a mais, e a conferência da faixa é código novo, que alguém terá de testar. Hermínio não recebe o "lugar só" que pediu. Recebe dois lugares, cada um com um dono e um assunto.

A cópia do caixa some, e esse era o defeito de março. Repare que ele se resolvia com a segunda linha também. O que a terceira acrescenta é não cobrar de Zilda o erro do caixa.

::: exercicio Quem pode mudar sem perguntar
Escreva o trecho do registro desta decisão que responde a quem pode mudar o quê. Use até seis frases e inclua o que acontece quando a regra é violada.
:::
::: solucao
Uma versão: "A tolerância comum é da equipe da cancela, que avisa as outras com cinco dias. Exceções por local e data são da equipe do aplicativo, entre 15 e 30 minutos, sem aprovação. Fora da faixa, a cancela ignora a exceção, usa o valor comum e avisa as duas equipes. Mudar a faixa exige as duas. O caixa lê os dois arquivos e não guarda número nenhum. Revemos em seis meses, com duas contagens: exceções recusadas e dias de espera."

**Correção, de 0 a 5.** Dá um dono a cada parte (1). Diz o que cada um faz **sem pedir** (1). Define o que o programa faz com o valor inválido, e não só o que as pessoas deveriam fazer (1). Diz como se muda a própria fronteira (1). Marca revisão com uma medida que pegue a espera, além dos arquivos (1). Texto que diz "as equipes devem se alinhar" não vale ponto: alinhar é o que elas já não conseguiam.
:::

**Um degrau acima.** Uma principal lê "um lugar só" e pergunta de quem é o lugar, porque toda reunião de código transfere uma decisão. Um diretor tem algo a notar em si mesmo. A mensagem de Hermínio nasceu de um prejuízo de 2.544 reais, em um dia ruim, e quase pôs dez decisões por ano na fila de outra equipe. Ninguém lhe disse isso, porque a frase já veio como solução. Se ele tivesse escrito o problema, "ninguém mais pode ser cobrado por uma regra velha", o desenho teria chegado antes.

## O histórico também mente
A mudança conjunta depende de como as pessoas fazem commits. Se alguém junta dois assuntos no mesmo commit, a medida inventa uma ligação.

- Herzig e Zeller examinaram cinco projetos Java e acharam até 15% das correções de defeito misturadas com outra coisa. Em média, ao menos 16,6% dos arquivos ficavam ligados a um defeito por engano [@herzig2013].
- Herbold e muitos colegas rotularam correções linha por linha, com quatro pessoas em cada linha. Estimam que só de 17% a 32% das alterações nesses commits consertam de fato o problema. Olhando só o código de produção, a faixa sobe para 66% a 87% [@herbold2022].

A diferença entre as duas faixas ensina a usar a medida: testes, documentação e configuração mudam junto por bons motivos. Decida antes se eles entram na conta.

O erro contrário também existe. Em um dos sistemas de Kirbas, as pessoas quase nunca enviavam mais de um arquivo por vez. Contar por commit não mostraria nada, e foi preciso agrupar pelo número do pedido de mudança [@kirbas2017].

O tamanho da limpeza assusta. Na tese de Luciana Silva, depois de retirar commits sem relato associado, juntar os que tratavam do mesmo assunto e descartar os misturados e os enormes, sobraram de 14,3% a 22,4% dos registros iniciais de quatro sistemas Java. E, dos pares encontrados, entre 64% e 81% tinham mudado juntos uma única vez [@silva2015, p. 46 a 48]. Toda lista de "arquivos mais acoplados" depende dessas decisões. Peça para vê-las antes de discutir a lista.

## O custo de um núcleo emaranhado, medido em uma empresa
Daniel Sturtevant, em tese de doutorado no MIT, seguiu oito versões de um produto comercial, com cerca de 12 mil arquivos em C++ por versão. Ele não usou contagem de vizinhos. Calculou até onde cada arquivo alcança e de onde é alcançado, como no custo de propagação, e separou quatro grupos: periferia, utilitário, controle e **núcleo**, onde quase tudo alcança quase tudo. Depois comparou os grupos descontando tamanho, idade, mudanças que não eram conserto e complexidade interna de cada arquivo [@sturtevant2013, p. 80, 105 e 106].

| O que comparou | Periferia | Núcleo | Quantos casos |
|---|---|---|---|
| consertos por arquivo típico, de baixa complexidade | 0,059 | 0,200 | 94.364 observações |
| linhas produzidas por pessoa, por versão | 5.359 | 3.594 | 478 observações, 178 pessoas |
| chance de a pessoa sair da empresa | 2% | 31% | 108 pessoas, 17 saídas |

As linhas vêm das simulações da tese [@sturtevant2013, tabelas 11, 21 e 27]. A primeira é a mais firme: 3,4 vezes mais consertos com o tamanho já descontado. É a resposta mais direta que encontramos para quem diz que "acoplamento é só tamanho".

As outras duas pedem leitura cuidadosa.

- **Produtividade.** O resumo fala em quedas de 50%. A tabela do trabalho típico, com novidades e consertos misturados, mostra 5.359 contra 3.594, uma queda de 33%. Só para consertos, 44%. O próprio texto diz "quase metade" [@sturtevant2013, p. 128 e 129]. O número citado por aí é o arredondamento mais forte. Além disso, produtividade foi medida em linhas, e escrever menos linhas pode ser virtude.
- **Saída de pessoas.** O resultado se apoia em 17 casos. Para quem trabalha só na periferia, a faixa de confiança vai de 0,03% a 14%. Para quem trabalha só no núcleo, de 15% a 51% [@sturtevant2013, tabela 27]. A diferença parece existir. O fator "dez vezes" não está medido com essa precisão.

O autor lembra que a complexidade também traz valor, que a tese não calcula os benefícios, e que uma empresa bem-sucedida só mostra o custo da complexidade mantida sob controle [@sturtevant2013, p. 151 e 152]. É um estudo de observação: arquivos difíceis por natureza podem ter ido parar no núcleo e também ter mais defeitos.

## Uma reforma de verdade que as medidas não reconheceram
Se coesão e acoplamento medem boa divisão, uma reforma feita por quem conhece o sistema deveria melhorar os números. Nicolas Anquetil e Jannik Laval testaram isso no Eclipse, em duas versões que passaram por reestruturação declarada e uma que não passou [@anquetil2011].

O resultado contrariou a expectativa. A coesão média dos pacotes **caiu** a cada versão: 0,099, 0,087, 0,081 e 0,076. O acoplamento médio quase não se mexeu. O maior ciclo de dependências entre pacotes cresceu de 16 para 66 pacotes. E nada distinguia as versões reformadas da versão comum [@anquetil2011, tabelas 3 e 5].

Parte da explicação é aritmética, e os autores a apontam. A coesão usada divide as ligações internas pelo quadrado do número de classes. Se cada classe tem em média o mesmo número de ligações, o numerador cresce como $n$ e o denominador como $n^2$. O módulo cresce, a nota cai, e ninguém piorou nada [@anquetil2011, seção V-B]. O exercício 7 refaz essa conta.

O outro lado é mais incômodo. A contagem simples de classes externas, que não tem esse problema, também piorou. Os autores preferem a hipótese de que quem reforma trabalha com conceitos que essas medidas não enxergam [@anquetil2011, seção VI]. Santos, Valente e Anquetil procuraram esses conceitos no vocabulário do código, em seis reformas de quatro sistemas. Quando um pacote era dividido, os novos costumavam ter palavras mais parecidas entre si do que o pacote original [@santos2014]. A intenção da reforma aparecia nos nomes, e não nas chamadas.

Dois cuidados. O Eclipse é um caso só. E "a equipe quis melhorar" não prova que melhorou.

## Quando o número sobe porque a cópia saiu
A dissertação de Matthew LaMantia mostra o engano inverso no servidor Tomcat. Da versão 4.0 para a 4.1.31, o custo de propagação caiu de 9,5% para 7,5%. Parece progresso. Examinando os pacotes, ele viu que classes utilitárias repetidas tinham voltado ao projeto. Cada parte dependia da sua cópia, e por isso o alcance diminuía. Na versão 5.0.28, a limpeza das repetições levou a propagação a 13,5% [@lamantia2006, p. 39 a 42].

É o dilema da oficina em um produto real. Reunir aumenta o alcance de um arquivo e reduz o número de lugares a lembrar. O custo de propagação só vê o primeiro efeito. O autor conclui que subir ou descer não é bom nem ruim por si, e que a medida serve para saber onde olhar [@lamantia2006, p. 42].

## Mudança que atravessa pastas pode ser o desenho certo
Se coesão é "o que muda junto fica junto", então todo grupo que muda junto deveria caber em uma pasta. Luciana Silva testou isso na tese de doutorado, na UFMG, com 1.802 grupos de arquivos que mudavam juntos em projetos populares do GitHub [@silva2015, p. 102 e 103].

| Forma do grupo | Parte dos grupos |
|---|---|
| polvo: um corpo em uma pasta e braços em outras | 48,33% |
| contido: ocupa as pastas que toca | 38,35% |
| espalhado: pouco em muitas pastas | 8,71% |
| sem forma definida | 4,61% |

A forma mais comum foi a que atravessa pastas. Ela também dá mais trabalho: com o tamanho do grupo no modelo, um polvo recebeu cerca de 308 commits, contra 112 de um grupo contido, e envolveu 29 pessoas em vez de 14 [@silva2015, p. 108 e 109]. Mesmo aí, o tamanho sozinho explicou a maior parte da variação. E as pessoas entrevistadas, em geral, viam os polvos como distribuição esperada, que seria trabalhosa de encapsular. Já os espalhados apareceram ligados a problemas de desenho em cerca de metade dos casos. Uma das pessoas resumiu que até um sistema bem dividido continua sendo um sistema, e nem toda mudança cabe em um pacote [@silva2015, p. 91]. A autora conclui que não conseguiu recomendar melhorias automáticas para essas duas formas [@silva2015, p. 121 e 122].

Um resultado do INPE aponta na mesma direção. Eduardo de Sousa comparou aplicações web feitas com três tipos de framework. Nos projetos com Spring MVC tradicional, 71% das mudanças ficavam em um único papel da arquitetura. Nos projetos com JSF, 57% [@sousa2018, tabela 4.5]. A leitura do código explica: no JSF, a página lê direto as propriedades da classe que a atende, e uma mudança nessa classe levou a página junto em cerca de 67% dos casos. Nos outros, o que passa entre as duas é um mapa de nomes e valores. O acoplamento contado é menor, e parte dele ficou escondida: o autor encontrou endereços repetidos dos dois lados, difíceis de localizar [@sousa2018, p. 75 a 79 do PDF]. Parte do acoplamento veio na caixa, com a ferramenta escolhida. O autor avisa que os grupos tinham maturidades bem diferentes, então a comparação é um indício.

## Entre serviços, o acoplamento muda de endereço
Dividir o sistema em serviços separados não apaga as ligações. Muda o lugar onde elas aparecem, e várias réguas param de funcionar. Se cada serviço tem o seu repositório, não há commit em comum para contar.

Xiaozhou Li e colegas propuseram contar pessoas. Dois serviços ficam ligados quando a mesma pessoa alterna entre eles e contribui bastante nos dois. Eles aplicaram a medida ao Spinnaker, com 12 serviços, 43.654 commits e 801 desenvolvedores [@li2023, seções 3 e 4]. Em 11 dos 12 serviços, a pessoa que mais contribuía era também contribuidora importante de outro. Os serviços Orca e Clouddriver formavam o par mais ligado. Entre 2018 e 2019 a medida desse par era 12.912, e entre 2021 e 2022 caiu para 738 [@li2023, p. 10 e 11].

Antes de festejar a queda, veja a fórmula. Ela usa o volume de linhas mudadas, sem dividir por nada. Se o projeto inteiro desacelera, a medida cai, e o desenho continua igual. As faixas de "muito acoplado" foram escolhidas pelos autores, e o artigo se apresenta como prova de conceito.

Três anos depois, Li e Andrea Janes mediram também a coesão das equipes, em seis outros projetos além desse. A expectativa clássica é que coesão alta ande com acoplamento baixo. A correlação foi fraca, -0,23, e trocou de sinal quando mudaram a forma de recortar o tempo [@li2026, seções 5 e 6]. As duas palavras vivem na mesma frase há cinquenta anos. Nos dados, uma diz pouco sobre a outra. É o mesmo que Anquetil e Laval viram no código, onde as duas caíam juntas.

As aulas [aula:chamardireto] e [aula:modular] tratam da decisão de separar ou não. Daqui, leve a pergunta certa: depois da divisão, **o que** ainda precisa mudar junto, e **quem** precisa combinar?

## Toda meta sobre este número pode ser burlada
| Se a meta for | Um jeito de cumprir sem melhorar nada | O que olhar junto |
|---|---|---|
| menos arquivos por mudança | juntar tudo em um arquivo enorme | tamanho dos arquivos e conflitos entre pessoas |
| menos arquivos por commit | partir a mudança em vários commits | agrupar por pedido, e não por commit |
| menor custo de propagação | acrescentar arquivos soltos que ninguém usa | número de dependências e tamanho do maior ciclo |
| LCOM baixa | fazer todos os métodos tocarem uma variável qualquer | ler a classe |

Zimmermann e colegas notaram a primeira linha no próprio trabalho: se todo o código coubesse em um arquivo, sugerir esse arquivo acertaria sempre e não serviria para nada [@zimmermann2005, p. 440]. A terceira aparece na dissertação de Matthew LaMantia, no MIT. Um produto passou de 18,7% para 10,3% de propagação depois de uma divisão, e o autor avisa que parte da queda pode vir das classes novas que entraram na conta [@lamantia2006, p. 52 e 53]. O exercício 5 mostra o truque com números.

# agora
## Exercícios, do caderno à banca
::: exercicio Ler uma saída
Um projeto tem três pedidos prováveis: mudar a taxa (chance 0,5), mudar o texto do recibo (0,3) e trocar o site inteiro (0,2). Eles tocam 3, 1 e 4 arquivos. Qual é o custo esperado? Depois de reunir a taxa, os toques passam a ser 1, 1 e 4. Quanto se ganha?
::: solucao
Antes: $0{,}5 \times 3 + 0{,}3 \times 1 + 0{,}2 \times 4 = 1{,}5 + 0{,}3 + 0{,}8 = 2{,}6$ arquivos por mudança. Depois: $0{,}5 + 0{,}3 + 0{,}8 = 1{,}6$. O ganho é de 1 arquivo por mudança. Agora o maior peso é a troca do site, e continuar mexendo na taxa não ajudaria.
:::
:::

::: exercicio Alcance na mão
Quatro arquivos: A depende de B, B depende de C, e D depende de C. Calcule o custo de propagação. Depois acrescente uma dependência de C para A e calcule de novo.
::: solucao
Alcances: A chega a A, B e C (3); B a B e C (2); C só a C (1); D a D e C (2). Soma 8, dividida por 16: 50%. Com C dependendo de A, fecha-se o ciclo A, B, C. Cada um dos três alcança os três, e D alcança todos os quatro. Soma $3 + 3 + 3 + 4 = 13$, e $13/16 = 81{,}25\%$. Uma ligação levou de metade a mais de quatro quintos.
:::
:::

::: exercicio Quando esquecer custa caro
No modelo das $k$ cópias separadas, suponha que toda mudança comum tenha chance $q$ de deixar uma cópia para trás, e que esse defeito custe o mesmo que tocar $d$ arquivos. No projeto reunido, isso não acontece. Qual é o novo limiar? Calcule para $k = 3$, $q = 0{,}1$ e $d = 20$.
::: solucao
O custo separado ganha a parcela $p\,q\,d$: $K = p\,k + (1-p) + p\,q\,d$. Reunir vence quando $2 - p < 1 - p + p\,(k + q\,d)$, isto é, $p > 1/(k + q\,d)$. O defeito esperado funciona como $q\,d$ cópias a mais. Com os números dados, $k + q\,d = 3 + 2 = 5$, e o limiar cai de $1/3$ para $1/5$.
:::
:::

::: exercicio Melhorar o número sem melhorar o projeto
Prove que acrescentar $m$ arquivos isolados, sem nenhuma dependência, a um sistema pode baixar o custo de propagação até perto de zero. Calcule o caso de uma fila de 10 arquivos com 10 isolados.
::: solucao
Seja $S$ a soma dos alcances no sistema original. Cada isolado alcança só a si mesmo, então a nova soma é $S + m$, e o novo custo é $(S+m)/(n+m)^2$. O numerador cresce como $m$ e o denominador como $m^2$, logo a fração tende a 0. Na fila, $S = 55$: o custo cai de $55/100 = 55\%$ para $65/400 = 16{,}25\%$, com todas as dependências antigas no lugar. Compare sempre sistemas de tamanho parecido, como fizeram MacCormack e colegas.
:::
:::

::: exercicio Coincidência ou ligação
Em 200 commits, o arquivo A mudou em 20 e o B em 10. Mudaram juntos em 4. (a) Quantos encontros você esperaria por sorteio? (b) A chance de 4 ou mais por sorteio é de cerca de 1,05%. O projeto tem 300 arquivos. Quantos pares com essa aparência surgiriam sem ligação nenhuma, se todos mudassem com essas frequências? (c) O que você faz com o par?
::: solucao
(a) A muda em 1 de cada 10 commits, então 10 mudanças de B encontram A em média 1 vez. O ganho observado é 4. (b) São $300 \times 299 / 2 = 44.850$ pares, e 1,05% deles dá perto de 470. Um resultado raro para um par é comum em uma lista de todos os pares. (c) Abra os dois arquivos e os relatos das 4 mudanças, como Gall e colegas faziam. Se o motivo for o mesmo, a ligação é real, com ou sem estatística.
:::
:::

::: exercicio Uma coesão que cai sozinha
Um módulo tem $n$ classes, e cada uma chama em média 3 outras do mesmo módulo. A coesão é o número de chamadas internas dividido por $n^2$. Calcule-a para $n = 10$ e $n = 40$. Proponha uma correção e diga o que ela perde.
::: solucao
São $3n$ ligações, e a coesão é $3n/n^2 = 3/n$: 0,30 com 10 classes e 0,075 com 40. O módulo quadruplicou, o padrão de cada classe é o mesmo, e a nota caiu para um quarto. Dividir por $n$ em vez de $n^2$ dá 3 nos dois casos e deixa de punir o crescimento. Em troca, o valor perde o máximo fixo: com $n$ classes ele pode chegar a $n$. A propriedade da faixa, que pedia comparação entre tamanhos, foi trocada por outra ideia de comparação. Não há versão que agrade às duas.
:::
:::

::: exercicio Uma demonstração publicada com furo
No artigo que propôs a CBO, os autores argumentam que juntar duas classes nunca deixa o acoplamento menor que o de cada uma delas. Encontre um contraexemplo e diga qual das duas propriedades, a deles ou a de Briand, Morasca e Basili, você quer que uma medida cumpra.
::: solucao
Tome P e Q que só se relacionam entre si. Então CBO(P) = CBO(Q) = 1. Juntas, não sobra classe externa, e o valor é 0, menor que 1. O argumento original supõe que a junção não elimina mais ligações do que uma das classes tinha [@chidamber1993, p. 21], e aqui ela elimina a de P e a de Q, duas no total. Briand, Morasca e Basili pedem o contrário: juntar **não pode aumentar** o acoplamento, porque ligações externas podem virar internas. Para decidir onde cortar, a segunda é a que serve. A primeira veio de propriedades pensadas para complexidade, em que juntar dois programas não simplifica nenhum.
:::
:::

::: exercicio Nível de qualificação
(a) Mostre, com exemplos, que uma dependência estrutural não é necessária nem suficiente para dois arquivos mudarem juntos. (b) Uma equipe afirma que "acoplamento evolutivo causa defeitos" porque achou correlação de 0,6 entre as duas coisas em 300 arquivos. Liste três explicações rivais e desenhe um estudo capaz de separá-las.
::: solucao
(a) Não é necessária: `site.py` e `recibo.py` com a taxa copiada mudam juntos sem nenhuma chamada entre eles. Não é suficiente: `balcao.py` chama `round`, da biblioteca padrão, e uma mudança do balcão não toca a biblioteca.

(b) Rivais: o **tamanho**, porque arquivo grande muda mais e tem mais defeitos; a **atividade**, porque quem muda muito aparece em mais pares e em mais correções; e a **contagem circular**, porque a própria correção do defeito gera o commit que cria o par. Um desenho possível: medir as mudanças conjuntas em um período e os defeitos no período **seguinte**, o que desfaz a circularidade; retirar da contagem os commits de correção; ajustar um modelo com tamanho, número de commits e número de pessoas; comparar cada par com a chance de coincidência; e descartar commits enormes. Mesmo assim, o resultado será associação controlada. Para falar em causa, falta uma intervenção, como reunir regras copiadas em módulos sorteados e acompanhar os defeitos depois. As ameaças que restam são o contágio entre módulos vizinhos e o fato de a equipe saber quais foram mexidos.
:::
:::

## Um roteiro de pesquisa que cabe em um mês
**Pergunta.** Em projetos como o seu, a parte das mudanças que vale para todas as cópias passa do limiar $1/k$?

1. Escolha três repositórios abertos com mais de 500 commits e uma linguagem em comum.
2. Ache grupos de trechos copiados com um detector público e guarde $k$, o tamanho de cada grupo.
3. Para cada grupo, siga o histórico e classifique cada mudança: tocou todas as cópias, ou só algumas?
4. Peça a uma segunda pessoa que classifique uma amostra de 50 e meça a concordância.
5. Calcule $p$ por grupo com intervalo de confiança e compare com $1/k$.

**O que pode enganar você.** Mudança parcial pode ser exceção legítima ou esquecimento, e só a leitura separa as duas. Grupos que já foram reunidos sumiram da amostra, e eram talvez os de $p$ mais alto. **O que mudaria a conclusão.** Se quase todos os grupos ficarem abaixo do limiar, o conselho "não repita" está sendo aplicado longe de onde compensa.

# lembrar
## O que está firme, o que é medido e o que é opinião
| Afirmação | Situação |
|---|---|
| minimizar só o acoplamento leva ao bloco único | provado a partir das propriedades |
| uma dependência pode levar a propagação ao máximo | provado, com exemplo |
| cópias que deviam ser iguais divergem sem ninguém notar | observado em cinco sistemas |
| a LCOM pode piorar quando a classe fica mais ligada | provado, com exemplo executado |
| arquivos que mudam juntos têm mais defeitos | associação frequente, de força muito variável |
| arquivos do núcleo recebem mais consertos, com o tamanho descontado | medido em uma empresa, com 94 mil observações |
| boa reforma melhora coesão e acoplamento medidos | não foi o que se viu no Eclipse |
| reduzir o acoplamento reduz defeitos | plausível; os estudos lidos aqui não a testam com intervenção |
| existe um valor máximo aceitável de acoplamento | nenhuma obra lida sustenta um |

A última linha merece destaque, porque muitas ferramentas trazem um limite pronto. Trate esse número como convite para abrir o arquivo.

## Problemas em aberto
::: aberto Avisar da mudança que falta
O sonho é uma ferramenta que diga "você esqueceu o recibo". Em 2005, com critérios rigorosos, o alerta de Zimmermann e colegas acertava em 66% das sugestões, mas só aparecia em 3% dos casos em que faltava algo [@zimmermann2005, p. 438]. Em 2016, Igor Wiese, em tese na USP, usou dados do contexto de cada tarefa, como linhas alteradas e discussão entre pessoas, e relatou precisão três vezes maior que a das regras de associação em dez projetos da Apache [@wiese2016]. Em 2026, um método que também compara o texto dos commits acertou algum local esquecido, entre dez sugestões, em 40,3% de 543 mudanças incompletas de 17 projetos. O melhor concorrente ficou em 32,2% [@kitabayashi2026].

**Como investigar.** Pergunta: o alerta muda o que a pessoa faz? Método: sortear, por mudança, se o alerta aparece. Dado: mudanças completadas antes da revisão. Ameaça: os 543 casos são esquecimentos que alguém corrigiu depois; os que ninguém percebeu ficam fora, como os autores dizem.
:::

::: aberto Medir acoplamento entre serviços
Quando cada parte vive em seu próprio repositório, o commit comum some, e com ele a medida. D'Aragona e colegas registraram em 2023 o plano de um estudo para validar uma medida de acoplamento lógico entre microsserviços. Eles observam que a versão anterior não percebia quando dois serviços deixavam de estar ligados [@daragona2023]. É um plano registrado, e não um resultado.

Contar pessoas que alternam entre serviços, como fazem Li e colegas, contorna a falta do commit comum e mede outra coisa: coordenação entre equipes [@li2026].

**Como investigar.** Pergunta: mudanças ligadas ao mesmo pedido, em repositórios diferentes, preveem entregas que precisam ser combinadas entre equipes? Dado: identificador do pedido e data de entrega. Ameaça: equipes que se coordenam bem deixam menos rastro.
:::

::: aberto Separar assuntos misturados
Todo este edifício depende de commits que tratem de um assunto. Um trabalho de 2026 montou um conjunto de commits misturados a partir de pedidos de integração. Com as regras de filtragem propostas, a parte de casos ideais subiu de 9,5% para 55% [@ueno2026]. Ou seja, mesmo filtrado, quase metade do material não é o caso ideal.

**Como investigar.** Pergunta: quanto a lista de pares mais acoplados muda quando os commits são separados? Se mudar pouco, a limpeza tem valor menor do que se imagina.
:::

::: aberto Agrupar pelo sentido, e não pela ligação
Se as medidas de estrutura não veem o conceito, um modelo de linguagem poderia ler o código e corrigir o agrupamento. Um trabalho de 2026 testou isso sobre o resultado de dez ferramentas, em nove projetos com corte de referência publicado, e relata melhora em todas as cinco medidas usadas [@zhang2026]. As medidas são de semelhança com a referência. Fica em aberto o que Lutellier e colegas já perguntavam: um corte com nota 90 ajuda alguém a fazer manutenção [@lutellier2018, seção 7.1]?

**Como investigar.** Pergunta: pessoas com o corte sugerido acham mais depressa todos os lugares de uma mudança? Método: tarefas reais já resolvidas, com o corte do modelo, o das pastas ou nenhum, sorteados. Ameaça: projetos famosos, com a arquitetura descrita na internet, podem ter estado no treinamento do modelo.
:::

## Um jeito de decidir na segunda-feira
1. Escreva os três pedidos de mudança mais prováveis dos próximos meses.
2. Para cada um, liste os arquivos que ele toca. Some com os pesos.
3. Olhe no histórico os pares que mudam juntos e descarte os commits enormes.
4. Abra os dois arquivos do par mais forte e procure a regra comum. Se não achar, deixe como está.
5. Se achar, compare a chance de mudança comum com $1/k$ antes de reunir.
6. Refaça a conta depois de alguns meses. Se o custo por mudança não caiu, a aposta sobre o futuro estava errada, e isso também é informação.

Dizer que um projeto está acoplado demais é começar a frase. Terminá-la exige dizer para qual mudança, medido como, e comparado com o quê.
