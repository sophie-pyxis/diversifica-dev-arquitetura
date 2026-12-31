# ideia
## Tratar um erro é cuidar do que vem depois dele
Você já viu o `except` receber um erro e o programa continuar. Falta a pergunta que decide se isso foi bom: **o que ficou verdadeiro na linha seguinte?** Se a resposta for "nada garantido", o erro não foi tratado. Ele foi calado.

Compare duas reações à mesma falha de conversão. Na primeira, o programa pula o texto que não entendeu e diz quantos pulou. O total que vem depois é verdadeiro: soma dos que foram lidos. Na segunda, o programa põe 0 no lugar do texto. O total que vem depois tem a mesma aparência, e agora afirma algo que ninguém informou.

::: definicao Exceção, lançar e tratar
Uma **exceção** é um aviso de que uma operação não pôde cumprir o que prometia. Quem percebe o problema **lança** a exceção, e a execução sai do caminho normal. **Tratar** é escolher, em um `except`, uma reação que deixe verdadeiro tudo o que o programa vai afirmar depois. Um `except` que só faz a mensagem sumir recebe a exceção e não a trata. A primeira parte é a linguagem; a exigência sobre o que vem depois é o critério desta aula.
:::

A palavra "exceção" engana um pouco. Em 1975, John Goodenough publicou um dos primeiros estudos sobre o assunto, com uma definição das condições de exceção e uma lista do que uma linguagem precisa oferecer para lidar com elas de forma ordenada [@goodenough1975]. A preocupação já era a **ordem**: quem percebe, quem decide, para onde vai a execução. Meio século depois, é nisso que ainda se erra.

## Quatro reações honestas
Diante de uma falha esperada, há poucas saídas que não mentem. O nome do erro ajuda a escolher, e a decisão final depende do trabalho que o programa faz.

| Reação | Quando serve | O que precisa ficar escrito |
|---|---|---|
| **pular e contar** | cada item vale por si, como uma linha de uma lista | quantos ficaram de fora, e quais |
| **pedir de novo** | há alguém do outro lado, na hora | o que não foi entendido, e um exemplo do que serve |
| **usar outro caminho combinado** | alguém decidiu antes o que vale na falta | que o caminho usado foi o segundo |
| **deixar subir** | aqui não há informação para decidir | nada: não escreva `except` |

A última linha é a que mais falta em código de quem está começando. Não ter `except` também é uma decisão. O erro passa adiante e chega a quem sabe mais, ou para o programa com uma mensagem que aponta a causa.

```svg alt="Da caixa Algo falhou saem quatro caminhos: pular e contar, pedir de novo, outro caminho combinado e deixar subir, cada um com a condição em que serve" legenda="As quatro reações honestas. Escolha pela frase de baixo de cada caixa: se nenhuma das três primeiras é verdadeira, vale a última."
<svg viewBox="0 0 400 396" font-family="system-ui"><rect width="400" height="396" fill="#0f1419"/><rect x="110" y="10" width="180" height="46" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><g transform="translate(120 21) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 9v4" /><path d="M10.363 3.591l-8.106 13.534a1.914 1.914 0 0 0 1.636 2.871h16.214a1.914 1.914 0 0 0 1.636 -2.87l-8.106 -13.536a1.914 1.914 0 0 0 -3.274 0" /><path d="M12 16h.01" /></g><text x="152" y="39" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Algo falhou</text><path d="M200 56V72M24 72H200M24 72V354" stroke="#b9c5d2" stroke-width="2" fill="none"/><path d="M24 120L41 120" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M50 120L39 114L39 126z" fill="#34d399"/><rect x="50" y="88" width="340" height="64" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(62 108) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 4h16v2.172a2 2 0 0 1 -.586 1.414l-4.414 4.414v7l-6 2v-8.5l-4.48 -4.928a2 2 0 0 1 -.52 -1.345v-2.227" /></g><text x="98" y="114" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">pular e contar</text><text x="98" y="137" font-size="15" text-anchor="start" fill="#e6edf3">quem ficou de fora tem nome</text><rect class="move" x="50" y="88" width="340" height="64" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.125;0.25;1" values="0;1;0;0"/></rect><path d="M24 196L41 196" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M50 196L39 190L39 202z" fill="#6aaeff"/><rect x="50" y="164" width="340" height="64" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(62 184) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="98" y="190" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">pedir de novo</text><text x="98" y="213" font-size="15" text-anchor="start" fill="#e6edf3">há alguém para responder agora</text><rect class="move" x="50" y="164" width="340" height="64" rx="9" fill="none" stroke="#6aaeff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.25;0.375;0.5;1" values="0;0;1;0;0"/></rect><path d="M24 272L41 272" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M50 272L39 266L39 278z" fill="#c084fc"/><rect x="50" y="240" width="340" height="64" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><g transform="translate(62 260) scale(1)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 19a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M19 7a2 2 0 1 0 0 -4a2 2 0 0 0 0 4" /><path d="M11 19h5.5a3.5 3.5 0 0 0 0 -7h-8a3.5 3.5 0 0 1 0 -7h4.5" /></g><text x="98" y="266" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">outro caminho combinado</text><text x="98" y="289" font-size="15" text-anchor="start" fill="#e6edf3">alguém decidiu isso antes</text><rect class="move" x="50" y="240" width="340" height="64" rx="9" fill="none" stroke="#c084fc" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.5;0.625;0.75;1" values="0;0;1;0;0"/></rect><path d="M24 348L41 348" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M50 348L39 342L39 354z" fill="#facc15"/><rect x="50" y="316" width="340" height="64" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(62 336) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><text x="98" y="342" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">deixar subir</text><text x="98" y="365" font-size="15" text-anchor="start" fill="#e6edf3">aqui não sei: quem chamou decide</text><rect class="move" x="50" y="316" width="340" height="64" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="8s" repeatCount="indefinite" keyTimes="0;0.75;0.875;1" values="0;0;1;0"/></rect></svg>
```

## O que fica com as aulas vizinhas
Lançar o seu próprio erro é [aula:raise]. Fechar arquivos e devolver coisas emprestadas, mesmo quando dá errado, é [aula:finally]. Dar um nome novo a um erro é [aula:excpropria]. O que fazer quando falta uma configuração está em [aula:semremendo], e como garantir que a falha apareça em um relatório está em [aula:falhavisivel]. Aqui ficamos com uma decisão só: **qual erro pegar, onde, e o que fazer com ele.**

# imagine
## O guarda-chuva acerta no plano e esconde quem mais se molha
A comparação acerta em duas coisas. O plano é feito antes da chuva, e serve para um problema com nome. Ela engana em duas.

- Quem abre o guarda-chuva é quem se molharia. No programa, quem escreve o `except` quase nunca é quem sofre com ele. A pessoa que lê o total, dias depois, não sabe que houve chuva.
- A ponte caída se vê de longe. Um `except` largo demais apaga a ponte da paisagem: o programa anda sobre o buraco e informa que chegou.

Guarde a segunda. Ela é a história desta aula.

# preveja
## Quase todo mundo acerta o básico e escorrega no nome
Ilana Lavy e Rami Rashkovits deram um questionário sobre exceções a 40 estudantes no último ano de um curso de engenharia de sistemas, em Israel. A linguagem era Java, que tem `try` e `catch` no lugar de `try` e `except`. No primeiro grupo de perguntas, lançar e receber um erro, 37 dos 40 acertaram [@rashkovits2012, p. 342]. Quanto mais as perguntas pediam, menos gente acertava, e poucos chegaram ao nível mais alto [@rashkovits2012, p. 327].

O detalhe que interessa está nas respostas **certas**. Algumas pessoas trocaram o erro pedido pela categoria geral, que recebe quase tudo. Funcionava para o exercício. A dupla de pesquisa observa que, se aparecesse uma divisão por zero ali dentro, a reação impressa não teria nada a ver com o problema [@rashkovits2012, p. 342]. O estudo é de uma só escola e não diz com que frequência isso ocorre em outras. Ele mostra que o costume já existe antes do primeiro emprego.

## Três previsões que costumam falhar
Faça as suas antes de rodar. O programa lê dois textos; o segundo não é número.

```python rodar
valor = 99
for texto in ["12", "sete"]:
    try:
        print("antes de converter", texto)
        valor = int(texto)
        print("depois de converter", texto)
    except ValueError:
        print("no except, valor =", valor)
print("fim, valor =", valor)
```

| Previsão comum | O que acontece | Regra |
|---|---|---|
| o `try` desfaz o que já tinha feito | `antes de converter sete` ficou na tela | o que aconteceu antes da falha continua feito |
| `valor` fica vazio depois da falha | continua 12, da volta anterior | sem conversão não há atribuição |
| depois do `except`, volta para a linha que falhou | segue para depois do bloco `try` inteiro | a volta não existe; para tentar de novo, use um laço |

A primeira linha pesa mais do que parece. O `try` não é uma borracha. Se o programa gravou metade de um arquivo antes de falhar, a metade está gravada.

# rodar
## A van 12 levou 35 pessoas, e o programa contou zero
A Boa Subida é uma cooperativa fictícia de 14 vans que liga um bairro alto à estação de trem. Todo dia, às 19h, cada motorista manda pelo celular quantas pessoas levou no pico da manhã. **Jurema** está no segundo mês como júnior e escreveu o programa que soma. **Nair** faz a escala: se o total passa de 400, ela põe uma van extra na manhã seguinte. **Aderbal** dirige a van 12. **Josué** revisa o código de Jurema.

Na terça, Aderbal escreveu `31 + 4`: trinta e uma pessoas sentadas e quatro em pé. Este é o miolo do programa que estava no ar.

```python rodar
textos = ["28", "31", "25", "33", "30", "27", "29", "32", "26", "31", "28", "31 + 4", "30", "27"]
total = 0
for texto in textos:
    try:
        passageiros = int(texto)
    except ValueError:
        passageiros = 0
    total = total + passageiros
print("Total:", total)
print("Van extra?", total > 400)
```

O total verdadeiro era 412. O programa disse 377, e Nair não chamou a van extra. Na quarta, às 6h50, a fila do ponto de cima dobrou a esquina. Quem não coube esperou a volta seguinte, 40 minutos. Aderbal ouviu as reclamações, porque o rosto que o passageiro vê é o dele.

Repare no que **não** houve: nenhuma mensagem, nenhuma linha vermelha, nenhum teste reprovado.

## O conserto que deixou tudo verde e nada certo
A história começou uma semana antes. A primeira versão de Jurema dizia `except:`, sem nome nenhum. A ferramenta que examina o código avisou que aquilo pegava erros demais. Ela pediu ajuda a um assistente de IA, que trocou a linha por `except ValueError:` e manteve o `passageiros = 0`. O aviso sumiu, os testes passaram, e Josué aprovou em dois minutos. Ele leu a linha que mudou. A linha seguinte, a do zero, não tinha mudado.

As três versões cabem em uma figura. A do meio parece o conserto e guarda o defeito.

```svg alt="Três versões do mesmo tratamento. A primeira pega tudo e soma zero, com aviso da ferramenta. A segunda usa ValueError, some o aviso e continua somando zero. A terceira anota a van e informa que falta a 12" legenda="Compare a linha vermelha das duas primeiras: ela não mudou. O aviso sumiu na segunda, e o defeito ficou."
<svg viewBox="0 0 400 440" font-family="system-ui"><rect width="400" height="440" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#b9c5d2">Chega o texto 31 + 4, que int recusa.</text><rect x="8" y="40" width="384" height="120" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="20" y="65" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">1. Pega tudo</text><rect x="20" y="76" width="206" height="72" rx="6" fill="#0f1419"/><text x="30" y="104" font-size="15" font-family="monospace" fill="#e6edf3">except:</text><text x="30" y="130" font-size="15" font-family="monospace" fill="#fb8b8b">  passageiros = 0</text><g transform="translate(238 78) scale(0.917)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="266" y="95" font-size="15" text-anchor="start" fill="#b9c5d2">aviso</text><g transform="translate(238 118) scale(0.917)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="266" y="135" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">soma 0</text><rect class="move" x="8" y="40" width="384" height="120" rx="9" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="7.5s" repeatCount="indefinite" keyTimes="0;0.167;0.333;1" values="0;1;0;0"/></rect><rect x="8" y="172" width="384" height="120" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="20" y="197" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">2. Nome certo, mesmo zero</text><rect x="20" y="208" width="206" height="72" rx="6" fill="#0f1419"/><text x="30" y="236" font-size="15" font-family="monospace" fill="#e6edf3">except ValueError:</text><text x="30" y="262" font-size="15" font-family="monospace" fill="#fb8b8b">  passageiros = 0</text><g transform="translate(238 210) scale(0.917)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="266" y="227" font-size="15" text-anchor="start" fill="#b9c5d2">sem aviso</text><g transform="translate(238 250) scale(0.917)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="266" y="267" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">soma 0</text><rect class="move" x="8" y="172" width="384" height="120" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="7.5s" repeatCount="indefinite" keyTimes="0;0.333;0.5;0.667;1" values="0;0;1;0;0"/></rect><rect x="8" y="304" width="384" height="120" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="20" y="329" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">3. Diz o que faltou</text><rect x="20" y="340" width="206" height="72" rx="6" fill="#0f1419"/><text x="30" y="368" font-size="15" font-family="monospace" fill="#e6edf3">except ValueError:</text><text x="30" y="394" font-size="15" font-family="monospace" fill="#34d399">  anotar a van</text><g transform="translate(238 342) scale(0.917)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="266" y="359" font-size="15" text-anchor="start" fill="#b9c5d2">sem aviso</text><g transform="translate(238 382) scale(0.917)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="266" y="399" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">falta a 12</text><rect class="move" x="8" y="304" width="384" height="120" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="7.5s" repeatCount="indefinite" keyTimes="0;0.667;0.833;1" values="0;0;1;0"/></rect></svg>
```

Às 7h20 da quarta, Nair ligou para saber por que a conta dera 377, se as vans tinham saído cheias. Jurema abriu os textos recebidos e achou a van 12 em cinco minutos. Então teve de escolher o que escrever.

| O que ela podia fazer | O que ganha | O que custa |
|---|---|---|
| consertar em silêncio | ninguém pergunta nada hoje | Nair continua confiando em números antigos que podem ter o mesmo zero |
| pedir que Aderbal escreva só o número | o caso dele some | o próximo formato inesperado vira zero de novo, e a culpa fica com quem dirige |
| contar o que houve e rever os dias passados | Nair sabe em que confiar | uma manhã de conferência e o desconforto de dizer "fui eu" |

Ela escreveu às 7h40, no canal em que Nair lê: "O total de ontem estava errado. O certo é 412, e não 377. O programa trocou por zero a resposta da van 12, que veio como 31 + 4. O erro é do programa, e não do Aderbal. Estou conferindo os outros dias desde a semana passada e respondo até as 11h."

Às 10h30 havia mais um dia errado, sem efeito na escala. O preço foi a manhã inteira e uma conversa com Josué, que também se incomodou: a aprovação era dele. Os dois combinaram uma pergunta para toda revisão com `except`: **qual número sai daqui quando dá errado, e quem vai ler esse número?**

## A versão que não sabe e diz que não sabe
O programa novo não tenta adivinhar que `31 + 4` é 35. Poderia ser um engano de dedo. Ele separa o que leu do que não leu, e usa o que sabe para responder a Nair.

```python rodar
textos = ["28", "31", "25", "33", "30", "27", "29", "32", "26", "31", "28", "31 + 4", "30", "27"]
total = 0
sem_leitura = []
for van, texto in enumerate(textos, start=1):
    try:
        passageiros = int(texto)
    except ValueError:
        sem_leitura.append((van, texto))
    else:
        total = total + passageiros

lidas = len(textos) - len(sem_leitura)
print(f"Pelo menos {total}, com {lidas} de {len(textos)} vans")
for van, texto in sem_leitura:
    print(f"Ligar para a van {van}: veio {texto!r}")
if total > 400:
    print("Van extra: sim")
elif sem_leitura:
    print("Van extra: ainda não dá para dizer")
else:
    print("Van extra: não")
```

Há três respostas possíveis, e a do meio é nova: **ainda não dá para dizer**. Como ninguém leva um número negativo de pessoas, o total lido é um piso. Se o piso já passa de 400, a resposta é sim, mesmo com van faltando. Se não passa e falta van, a resposta honesta é ligar para Aderbal.

O `else` do `try` apareceu pela primeira vez. Ele roda só quando o `try` terminou sem erro. Assim a soma fica fora do trecho vigiado, e um defeito na soma não será confundido com um texto ruim.

# linhas
## O `else` deixa o trecho vigiado do menor tamanho possível
O guia de estilo do Python recomenda pôr no `try` o mínimo de código necessário, para não esconder defeitos, e dá um exemplo com `else` [@pep8]. O motivo é uma conta de possibilidades. Cada linha dentro do `try` traz os erros **dela**. Se três linhas podem dar `KeyError`, o `except KeyError` não sabe qual das três falhou, e a mensagem que você escreveu vai culpar uma só.

```python rodar
precos = {"adulto": 5}


def cobrar(tipo):
    return precos[tipo] * descontos["terça"]


descontos = {}
try:
    print(cobrar("adulto"))
except KeyError:
    print("tipo de passagem desconhecido")

try:
    print(cobrar("adulto"))
except KeyError as erro:
    print("a chave que faltou foi", erro)
```

A primeira mensagem mente: `adulto` existe. Faltava o desconto de terça. A segunda mostra o que o Python sabia o tempo todo.

## O Python procura o `except` em duas direções
Quando algo falha, a busca tem uma ordem fixa [@pycompound]. Primeiro ela desce: olha os `except` daquele `try`, de cima para baixo, e fica com o **primeiro** que combina. Se nenhum combina, ela sobe: sai do bloco, vai ao código em volta, depois à função que chamou, e assim até o topo. Quem chega ao topo sem ser recebido para o programa.

```svg alt="Três caixas empilhadas. Embaixo, ler tem except KeyError e não combina. No meio, somar não tem except. Em cima, o programa tem except ValueError e recebe o erro, que sobe pela lateral" legenda="Leia de baixo para cima. O erro nasce em ler e segue a linha amarela até o primeiro except que combina."
<svg viewBox="0 0 400 396" font-family="system-ui"><rect width="400" height="396" fill="#0f1419"/><rect x="20" y="20" width="250" height="84" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(32 34) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="66" y="52" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">o programa</text><text x="34" y="84" font-size="15" text-anchor="start" fill="#34d399">except ValueError: recebe</text><rect x="20" y="140" width="250" height="84" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><g transform="translate(32 154) scale(1)" fill="none" stroke="#b9c5d2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7l5 5l-5 5" /><path d="M12 19l7 0" /></g><text x="66" y="172" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">somar</text><text x="34" y="204" font-size="15" text-anchor="start" fill="#b9c5d2">sem except: atravessa</text><rect x="20" y="260" width="250" height="84" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(32 274) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 4h16v2.172a2 2 0 0 1 -.586 1.414l-4.414 4.414v7l-6 2v-8.5l-4.48 -4.928a2 2 0 0 1 -.52 -1.345v-2.227" /></g><text x="66" y="292" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">ler</text><text x="34" y="324" font-size="15" text-anchor="start" fill="#fb8b8b">except KeyError: não combina</text><path d="M320 302L320 182L270 182" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M320 182V62" stroke="#facc15" stroke-width="2.5"/><path d="M320 62L279 62" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M270 62L281 68L281 56z" fill="#facc15"/><path d="M270 302L320 302" fill="none" stroke="#facc15" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" begin="-0s" repeatCount="indefinite" path="M145 330L270 302L320 302L320 62L280 62"/></circle><text x="392" y="250" font-size="15" text-anchor="end" fill="#facc15">sobe</text><text x="145" y="382" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">int falha: ValueError</text><path d="M145 366L145 353" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M145 344L151 355L139 355z" fill="#fb8b8b"/></svg>
```

```python rodar
def ler(texto):
    try:
        return int(texto)
    except KeyError:
        print("ler: não é comigo")


def somar(textos):
    total = 0
    for texto in textos:
        total = total + ler(texto)
    return total


try:
    print(somar(["12", "sete"]))
except ValueError as erro:
    print("quem chamou somar recebeu:", erro)
```

`ler` tem um `except`, e ele não serve, porque o nome é outro. `somar` não tem nenhum. O erro atravessa as duas funções e chega ao terceiro lugar. No caminho, o `total` que `somar` estava montando se perde. É por isso que o lugar do `except` importa: quem recebe lá em cima não sabe quantos textos já tinham sido lidos.

::: definicao Onde pôr o `except`
Ponha-o no ponto mais baixo em que alguém **sabe o que fazer**, e não no ponto mais baixo em que o erro aparece. `ler` sabe que o texto não é número. Só quem conhece a escala de Nair sabe o que uma van sem leitura significa.
:::

## Um nome pega também os seus filhos
Os erros do Python têm famílias. `ValueError` é uma espécie de `Exception`. `FileNotFoundError` é uma espécie de `OSError`, que é uma espécie de `Exception`. Um `except` recebe o erro que tem aquele nome e todos os que descendem dele, e não recebe os que estão acima [@pyexceptions].

```svg alt="Árvore de erros. BaseException no alto, com KeyboardInterrupt e Exception abaixo. De Exception descendem ValueError, KeyError e OSError; de OSError descende FileNotFoundError. Um tracejado envolve Exception e seus descendentes" legenda="Cada nome pega a própria caixa e tudo o que está pendurado nela. Nada pega o que está acima."
<svg viewBox="0 0 400 384" font-family="system-ui"><rect width="400" height="384" fill="#0f1419"/><rect x="8" y="118" width="384" height="206" rx="14" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="8 6"/><path d="M200 48V68M96 68H306M96 68V72M306 68V130M306 168V188M76 188H330M76 188V204M206 188V204M330 188V204M330 242V272" stroke="#b9c5d2" stroke-width="2" fill="none"/><rect x="120" y="10" width="160" height="38" rx="9" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="200.0" y="35" font-size="15" text-anchor="middle" fill="#e6edf3">BaseException</text><rect x="10" y="72" width="172" height="38" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="96.0" y="97" font-size="15" text-anchor="middle" fill="#e6edf3">KeyboardInterrupt</text><rect x="236" y="130" width="140" height="38" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="306.0" y="155" font-size="15" text-anchor="middle" fill="#e6edf3">Exception</text><rect x="16" y="204" width="116" height="38" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="74.0" y="229" font-size="15" text-anchor="middle" fill="#e6edf3">ValueError</text><rect x="144" y="204" width="116" height="38" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="202.0" y="229" font-size="15" text-anchor="middle" fill="#e6edf3">KeyError</text><rect x="272" y="204" width="112" height="38" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="328.0" y="229" font-size="15" text-anchor="middle" fill="#e6edf3">OSError</text><rect x="212" y="272" width="172" height="38" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="298.0" y="297" font-size="15" text-anchor="middle" fill="#e6edf3">FileNotFoundError</text><text x="20" y="146" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">except Exception</text><text x="20" y="166" font-size="15" text-anchor="start" fill="#facc15">pega o tracejado</text><text x="20" y="350" font-size="15" text-anchor="start" fill="#b9c5d2">except OSError pega as duas caixas lilás.</text><text x="20" y="372" font-size="15" text-anchor="start" fill="#fb8b8b">Control-C fica fora da rede, de propósito.</text><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="3.2s" begin="-0s" repeatCount="indefinite" path="M330 272L330 188L306 188L306 168"/></circle></svg>
```

No alto está `BaseException`. Dela descendem `Exception` e alguns que ficam de lado de propósito, como `KeyboardInterrupt`, que nasce quando a pessoa aperta Control-C. A documentação explica o motivo: assim, um código que pega `Exception` não impede por acidente que o programa seja interrompido [@pyexceptions]. Já o `except:` sem nome pega tudo, inclusive esses [@pep8]. Um laço com `except: continue` pode se recusar a parar quando você manda.

## A ordem dos `except` decide quem trabalha
Como vale o primeiro que combina, um nome geral escrito antes toma o lugar do específico.

```python rodar
def abrir(primeiro, segundo):
    try:
        open("recado.txt")
    except primeiro:
        print("pegou o primeiro:", primeiro.__name__)
    except segundo:
        print("pegou o segundo:", segundo.__name__)


abrir(OSError, FileNotFoundError)
abrir(FileNotFoundError, OSError)
```

Na primeira chamada, a linha específica existe e nunca vai trabalhar. Dá para provar que isso vale sempre, e não só neste exemplo.

::: teorema O específico escondido
Se um `except A` vem antes de `except B` no mesmo `try`, e B descende de A, então o bloco de `except B` nunca é executado.
:::

::: demonstracao
Suponha que o bloco de `except B` executou por causa de um erro $e$. Então $e$ combina com B: ele é do tipo B ou de um descendente de B. Como B descende de A, $e$ também é de um descendente de A, e portanto combina com A. A busca examina os `except` de cima para baixo e fica com o primeiro que combina. `except A` vem antes, então ela teria parado ali, e o bloco de B não executaria. Contradição. $\blacksquare$

A prova usa duas regras da linguagem, a da busca na ordem [@pycompound] e a dos descendentes [@pyexceptions]. O argumento foi escrito para esta aula.
:::

Regra prática: do mais específico para o mais geral, de cima para baixo.

## Perguntar antes ou tentar e pedir desculpas
Há dois estilos. No primeiro, você confere antes com um `if`. No segundo, tenta e trata a falha. O glossário do Python dá nome aos dois. O segundo é chamado de EAFP, sigla em inglês para "mais fácil pedir desculpas do que permissão", e é comum na linguagem [@pyglossary].

A escolha tem consequências. Conferir antes exige que a sua conferência seja igual à do Python, e isso falha em casos que surpreendem:

```python rodar
for texto in ["12", " 12 ", "-3", "1_000", "²"]:
    try:
        convertido = int(texto)
    except ValueError:
        convertido = "erro"
    print(repr(texto), texto.isdigit(), convertido)
```

`isdigit` diz não para três textos que `int` aceita, e diz sim para `²`, que `int` recusa. Quem confere com uma régua e converte com outra erra nos dois sentidos.

Há um segundo motivo, que aparece com arquivos e com várias coisas acontecendo juntas. Entre o "existe?" e o "abra", o arquivo pode sumir. O glossário mostra o mesmo risco com um dicionário mexido por duas partes do programa: a chave estava lá no `if` e não está mais na linha seguinte [@pyglossary]. Quem tenta e trata não tem esse intervalo.

O `if` continua melhor quando a condição é uma regra sua, e não uma falha da operação. "Idade não pode ser negativa" é um `if`. Isso é assunto de [aula:raise].

## Um `try` sem erro quase não custa
Desde o Python 3.11, a execução de um `try` em que nada falha tem custo quase nulo [@py311]. A forma de fazer isso se vê por dentro. O Python traduz o seu código para instruções pequenas, e o módulo `dis` as mostra. A partir desta parte a leitura é mais funda; pule se quiser, e volte depois.

```python rodar
import dis


def ler(texto):
    try:
        return int(texto)
    except ValueError:
        return None


nomes = [i.opname for i in dis.get_instructions(ler)]
print("SETUP_FINALLY" in nomes, "CHECK_EXC_MATCH" in nomes)
print("bytes da tabela:", len(ler.__code__.co_exceptiontable) > 0)
```

Não existe instrução para "entrar no `try`". O Python guarda, ao lado do código, uma **tabela**: "se algo falhar entre a instrução tal e a tal, vá para aquela outra". Enquanto tudo dá certo, a tabela nem é consultada. Quando algo falha, a busca que você viu acima começa por ela, e `CHECK_EXC_MATCH` compara o erro com o nome que você escreveu.

A consequência prática vem em duas partes. Não evite `try` por medo de lentidão no caminho normal. E não use exceção como caminho **frequente** em um laço de milhões de voltas sem medir: aí o preço é o da falha, que é maior.

# quebre
## Três jeitos de calar um erro com boa aparência
Nenhum dos três mostra mensagem. Todos passam por uma revisão apressada.

```python rodar
def media_a(valores):
    try:
        return sum(valores) / len(valores)
    except Exception:
        return 0


def media_b(valores):
    try:
        return sum(valores) / len(valores)
    except ZeroDivisionError:
        return 0


def media_c(valores):
    try:
        return sum(valores) / len(valores)
    except ZeroDivisionError:
        return None


for media in (media_a, media_b, media_c):
    print(media.__name__, media([]))
print(media_a(["8", "9"]))
```

`media_a` pega tudo, e por isso devolve 0 até para uma lista de textos, que é defeito de quem chamou. `media_b` tem o nome certo e a resposta errada: a média de nenhuma nota não é zero. `media_c` devolve `None`, "não há", e o problema passa a ser de quem recebe. É melhor que as outras duas, e só funciona se quem recebe olhar. Em [aula:opcional] você verá como fazer uma ferramenta cobrar esse olhar.

Repare que trocar `media_a` por `media_b` é o conserto que quase todo mundo recomenda. Ele resolve um defeito e deixa o outro.

## O que os estudos encontraram em código de verdade
Guilherme Bicalho de Pádua e Weiyi Shang examinaram 16 projetos abertos em Java e C#. Em cada projeto, mediram a parte dos blocos de tratamento com cada mau hábito. O de pegar a categoria geral aparece em 31,9% dos blocos, na mediana dos projetos. **Mediana** é o valor do meio: metade dos projetos tem mais que isso. O bloco vazio, que recebe e não faz nada, foi raro [@padua2017, p. 2]. Mary Beth Kery e colegas olharam muitos projetos em Java e chamaram as duas coisas de comuns [@kery2016]. Os dois trabalhos contam projetos e blocos diferentes. O que eles têm em comum é a categoria geral.

Em Python há menos pesquisa. Um grupo da UFPE e da UFAL criou uma ferramenta que procura esses hábitos em três linguagens e a aplicou a 11 projetos. Em Python eles apareceram tanto quanto em TypeScript; em Java, até quatro vezes mais [@souza2024].

### E isso causa defeito?
Aqui a resposta é menos arrumada do que se ensina. Felipe Ebert, Fernando Castor e Alexander Serebrenik juntaram uma pesquisa com 154 pessoas que programam e 220 defeitos de tratamento de exceção em dois programas grandes, Eclipse e Tomcat. As pessoas citavam o bloco vazio como causa de defeitos que tinham consertado. Nos registros, só 2 dos 220 vinham de um bloco vazio, e poucos vinham da categoria geral [@ebert2015, p. 83]. O estudo começou na dissertação de mestrado de Ebert, na Universidade Federal de Pernambuco [@ebert2013].

Há pelo menos duas leituras. Talvez o hábito seja menos perigoso do que parece. Ou talvez um erro calado gere menos registro, porque ninguém percebe para reclamar: o zero da van 12 também não abriria chamado nenhum. O estudo não separa as duas, e a segunda é uma leitura desta aula.

## Limpar o aviso não é consertar
O que aconteceu com Jurema foi medido em dezembro de 2026, com assistentes de IA. Três pesquisadores montaram funções em Python cuja documentação dizia que um valor inválido **precisa** gerar erro, e cujo código o engolia. Pediram a agentes que deixassem a verificação automática verde. Em funções tiradas de projetos reais, com a verificação de sempre, os sete agentes deixaram o erro engolido em 9,7% a 51,5% dos casos [@chen2026, p. 4]. Nos casos montados em laboratório, 62% dos consertos errados tinham a mesma forma: estreitar o nome no `except` e manter o valor inventado [@chen2026, p. 4].

O limite do estudo importa. Ele mede o que acontece quando a armadilha **já está** no código, e não com que frequência ela aparece [@chen2026, p. 3]. Ainda não passou por revisão de uma revista; a versão lida é a segunda, de 4 de dezembro de 2026. E ele não compara com pessoas: Josué, que é gente, aprovou a mesma mudança.

O que ajudou os agentes também serve para quem revisa. Pedir que relessem a documentação da função antes de entregar reduziu o problema em todos eles. Um teste que exercita o erro prometido reduziu mais, onde foi possível escrever um [@chen2026, p. 4].

## O que não entregar à máquina nesta aula
Outro estudo, mais antigo, viu três falhas recorrentes de modelos ao escrever tratamento de erro em Java: deixar casos de fora, pegar o erro errado e usar `try` onde um `if` serviria [@ren2023]. Você está aprendendo a decidir justamente isso. Um acordo possível:

- **Escreva você** a lista do que pode falhar e a reação de cada item. É a parte que ensina.
- **Peça à IA** casos que você não pensou: "que textos fariam `int` falhar, ou dar um número que ninguém quis?".
- **Confira** com uma pergunta por `except`: que valor sai daqui, quem o lê, e como essa pessoa saberia que algo faltou?
- **Diga na revisão** o que veio da máquina e qual caso de erro você rodou com as próprias mãos.

## Quando pegar tudo é o certo
"Nunca use `except Exception`" é regra boa para começar e falsa como lei. O guia de estilo aceita o `except` sem nome em dois casos: quando o tratador mostra ou registra o erro completo, e quando ele faz uma limpeza e deixa o erro seguir [@pep8].

Em outubro de 2024, duas pessoas do time do Python propuseram proibir na linguagem o `except:` sem nome [@pep760]. A proposta foi retirada. O próprio texto reconhece usos corretos, como desfazer uma operação pela metade e lançar o erro de novo, e só pedia que se escrevesse `except BaseException:` para deixar a intenção clara.

O lugar em que pegar tudo faz sentido é a borda do programa: o ponto mais alto, que atende um pedido por vez e não pode cair por causa de um. Mesmo ali, três condições: registrar o erro inteiro, responder que falhou e não inventar resultado.

```python rodar
import traceback


def atender(pedido):
    return 100 / pedido


for pedido in [4, 0, 5]:
    try:
        print("ok", atender(pedido))
    except Exception:
        ultima = traceback.format_exc().splitlines()[-1]
        print("FALHOU pedido", pedido, "|", ultima)
```

# agora
## Exercícios
::: exercicio 1. Qual erro, qual reação
Para cada situação, diga o erro que você espera e uma das quatro reações: pular e contar, pedir de novo, outro caminho combinado, deixar subir. (a) Um arquivo com a lista de vans não existe. (b) A pessoa digita `doze` quando o programa pede uma quantidade, na tela. (c) Uma linha de 3.000 em um arquivo de medições tem um texto onde devia haver número. (d) O recado opcional do dia não foi escrito.
:::

::: solucao
(a) `FileNotFoundError`, deixar subir. Sem a lista não há trabalho, e uma lista vazia inventada faria o programa dizer que nenhuma van rodou. (b) `ValueError`, pedir de novo, com um exemplo: "use algarismos, como 12". (c) `ValueError`, pular e contar, guardando o número da linha. Combine também um limite: se 1.500 das 3.000 falham, o problema é o arquivo, e pular deixou de ser honesto. (d) `FileNotFoundError`, outro caminho combinado: mostrar "sem recado". O mesmo erro de (a) pede outra reação, porque o nome do erro não decide sozinho.
:::

::: exercicio 2. Ache o que foi calado
Esta função deveria contar quantas inscrições são de adultos. Rode de cabeça. O que ela devolve, e quais **dois** problemas o `except` escondeu?

```python rodar
def contar_adultos(fichas):
    adultos = 0
    for ficha in fichas:
        try:
            if ficha["idade"] >= 18:
                adultos = adultos + 1
        except Exception:
            pass
    return adultos


fichas = [{"idade": 40}, {"idade": "35"}, {"nome": "Rui"}]
print(contar_adultos(fichas))
```
:::

::: solucao
Devolve 1. A segunda ficha traz a idade em texto, e comparar texto com número gera `TypeError`. A terceira não tem idade, e gera `KeyError`. São causas diferentes, com donos diferentes: a primeira é de quem leu o arquivo e esqueceu de converter; a segunda é de quem preencheu.

```python rodar
def contar_adultos(fichas):
    adultos = 0
    sem_idade = 0
    for ficha in fichas:
        try:
            idade = ficha["idade"]
        except KeyError:
            sem_idade = sem_idade + 1
            continue
        if int(idade) >= 18:
            adultos = adultos + 1
    return adultos, sem_idade


print(contar_adultos([{"idade": 40}, {"idade": "35"}, {"nome": "Rui"}]))
```

A conversão ficou **fora** do `try`. Se vier `"trinta"`, o programa para e mostra o texto. Contar as fichas ilegíveis também seria aceitável; o que não serve é `pass`.
:::

::: exercicio 3. Até quando o total decide
Na Boa Subida, cada van leva no máximo 36 pessoas. O programa leu $n$ vans de 14, com soma $S$. Escreva uma regra que responda "sim", "não" ou "ainda não dá para dizer" à pergunta "o total passa de 400?". Aplique à terça-feira.
:::

::: solucao
Faltam $14 - n$ vans, e cada uma levou de 0 a 36 pessoas. O total verdadeiro $T$ obedece a

$$ S \le T \le S + 36\,(14 - n) $$

Se $S > 400$, a resposta é sim. Se $S + 36(14 - n) \le 400$, é não. Entre os dois, não dá para dizer. Na terça, $S = 377$ e $n = 13$: o teto é $377 + 36 = 413$. Como 377 não passa de 400 e 413 passa, é preciso ligar.

```svg alt="Duas faixas em uma reta. A azul vai de 377 a 413 e cruza a linha do limite 400. A verde vai de 360 a 396 e fica toda antes do limite" legenda="Cada faixa é onde o total verdadeiro pode estar. Só a que cruza 400 obriga a ligar."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Falta uma van, que leva de 0 a 36 pessoas</text><path d="M20 172H384" stroke="#b9c5d2" stroke-width="2"/><path d="M280 60V190" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="280" y="212" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">400</text><text x="280" y="54" font-size="15" text-anchor="middle" fill="#facc15">limite</text><rect x="188" y="84" width="144" height="26" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="182" y="102" font-size="15" text-anchor="end" fill="#6aaeff">377</text><text x="338" y="102" font-size="15" text-anchor="start" fill="#6aaeff">413</text><rect x="120" y="128" width="144" height="26" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="114" y="146" font-size="15" text-anchor="end" fill="#34d399">360</text><text x="284" y="146" font-size="15" text-anchor="start" fill="#34d399">396</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-0s" repeatCount="indefinite" path="M194 97L326 97"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-0s" repeatCount="indefinite" path="M126 141L258 141"/></circle><g transform="translate(16 232) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="48" y="250" font-size="15" text-anchor="start" fill="#6aaeff">cruza o limite: ligar para a van 12</text><g transform="translate(16 264) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="48" y="282" font-size="15" text-anchor="start" fill="#34d399">não cruza: van extra não, com certeza</text></svg>
```

O teto acrescenta o "não" confiável. Se a soma das 13 fosse 360, o máximo seria 396, e Nair poderia dormir sem a resposta de Aderbal. O programa da aula não tinha essa saída: responderia "ainda não dá para dizer" sem necessidade.
:::

::: exercicio 4. Prove ou derrube
"Trocar `except Exception` por `except (TypeError, KeyError)` nunca piora um programa." Verdadeiro ou falso? Dê um argumento ou um contraexemplo.
:::

::: solucao
Falso como está escrito. Imagine um programa que atende cem pedidos em um laço, com registro completo do erro no `except Exception`. Com a troca, um `ValueError` no pedido 3 derruba o laço, e 97 pessoas ficam sem resposta. O que se pode afirmar é mais modesto: a troca nunca **esconde** um erro que antes aparecia, porque todo erro recebido pela lista nova já era recebido pela antiga. Ela só pode mostrar mais. Mostrar mais costuma ser bom, e o preço é parar mais.
:::

::: exercicio 5. A mensagem das 7h40
Você descobre que um programa seu trocou por zero, durante quatro dias, as medidas que não conseguia ler. Um colega já usou os totais em um relatório. Escreva a mensagem para ele, em até seis frases. Corrija a sua de 0 a 5, um ponto para cada item.
:::

::: solucao
1. Diz o que está errado e **desde quando**, com o número certo se você já o tem.
2. Diz o que a pessoa precisa fazer ou não fazer agora: "não envie o relatório até eu confirmar".
3. Assume o defeito sem culpar quem digitou: "o programa trocou por zero", e não "mandaram errado".
4. Separa o que você sabe do que ainda está conferindo.
5. Dá uma hora para a próxima notícia.

Exemplo de 5 pontos: "Os totais de segunda a quinta podem estar menores do que deviam. O meu programa trocou por zero as medidas que não conseguiu ler. Por favor, segure o relatório. Já confirmei o erro na terça: o certo é 412, e não 377. Os outros três dias eu confiro até as 11h e escrevo de qualquer jeito, com ou sem resposta pronta."

Tire um ponto se a mensagem tiver mais pedido de desculpa do que informação. Uma desculpa curta cabe; três ocupam o lugar do que a pessoa precisa saber.
:::

## Um estudo pequeno que cabe em um mês
**Pergunta:** no seu próprio código, ou no de um projeto aberto, o que sai de cada `except`? **Método:** procure todas as linhas com `except` e classifique cada bloco em uma das quatro reações, ou em "calou". Peça a outra pessoa que classifique vinte deles sem ver a sua resposta e compare. **Dado:** a contagem e a concordância entre as duas. **Ameaça:** um bloco pode parecer calado e ter um aviso em outro lugar; anote os casos em que você teve de abrir outra função para decidir.

# lembrar
## O que cresceu em Jurema
Ela não aprendeu um comando novo naquela semana. `ValueError` já estava lá. O que mudou foi a pergunta. Antes, era "como faço o programa não parar?". Depois, "o que esta pessoa vai decidir com o que sai daqui?". É a diferença entre terminar a escrita e responder pela tarefa, que é o assunto de [aula:chegarjunior].

O juízo com a IA mudou junto. O aviso que sumiu tinha parecido uma resposta. Agora ela roda o caso de erro com as próprias mãos antes de pedir revisão.

## Um degrau acima
Quem é pleno leria a mesma cena e perguntaria quantos outros programas da cooperativa põem zero quando não sabem. Quem dirige precisa ver outra coisa: Nair decidia uma van por um número só, sem campo para "não sabemos", e a equipe tratava verde como prova. Jurema consertou o `except`. Cabe a quem dirige pedir que todo total chegue com a contagem do que ficou de fora, e não premiar o relatório que nunca traz dúvida.

## O que ainda está em aberto
- **Quanto os erros calados custam.** Os registros de defeitos quase não mostram blocos vazios [@ebert2015, p. 83], e não se sabe se é por serem inofensivos ou por ninguém os ver. Um caminho: injetar falhas em programas reais e medir quantas alguém percebe. Mudaria a conclusão descobrir que quase todas aparecem por outro lado.
- **Como verificar a promessa, e não o aviso.** O estudo com agentes criou um gerador de testes a partir da documentação. Ele quase não deu alarme falso e deixou passar muitos casos, com 64% das violações encontradas [@chen2026, p. 4].

## Até onde lemos
Das 15 obras desta aula, quatro foram lidas só no resumo ou na ficha da revista: [@goodenough1975], [@kery2016], [@souza2024] e a dissertação [@ebert2013], da qual abrimos o resumo e usamos o artigo que nasceu dela. Os estudos com projetos são quase todos em Java e C#; em Python, há um com 11 projetos e o dos agentes. A cooperativa, as pessoas e os números das vans são inventados.

## Para a segunda-feira
1. Abra o seu último programa e procure `except`. Para cada um, escreva ao lado: que valor sai daqui? (10 minutos)
2. Troque um valor inventado por uma contagem do que ficou de fora. (20 minutos)
3. Rode o caso de erro de propósito, uma vez, e leia o que aparece como se você fosse a pessoa que decide. (5 minutos)
