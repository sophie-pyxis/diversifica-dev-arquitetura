# ideia
## Quatro comunidades chegaram ao mesmo lugar
O evento de domínio não estava no livro que deu nome ao DDD, de 2004. Ele aparece no resumo que Eric Evans publicou em 2015, marcado como termo novo [@evans2015, p. iii, 13]. A ideia, porém, já circulava em outros lugares, cada um com uma preocupação.

**A contabilidade** queria o fato, e não a conta. Em 1982, William McCarthy propôs guardar recursos, eventos econômicos e pessoas envolvidas, para que contadores e não contadores usassem os mesmos dados [@mccarthy1982]. Os lançamentos tradicionais são uma visão tirada desses fatos.

**As ferramentas de programação** queriam trabalhar juntas sem se conhecer. No começo dos anos 1990, isso ganhou o nome de *invocação implícita*: um componente anuncia, e o mecanismo chama quem se registrou. Kevin Sullivan e David Notkin mostraram, com três desenhos do mesmo sistema, que juntar ferramentas por chamadas diretas complica a evolução [@sullivan1992].

**Os sistemas distribuídos** queriam separar as partes. Patrick Eugster e colegas descreveram três separações: no espaço, quem publica não conhece quem assina; no tempo, os dois não precisam estar ligados juntos; na sincronização, ninguém fica parado esperando [@eugster2003, p. 116].

**O DDD** queria a *causa*. Evans observa que uma entidade guarda seu estado e as regras, e não explica como chegou ali. Trilhas de auditoria permitem rastrear, mas não costumam servir à lógica do programa [@evans2015, p. 13].

Juntas, essas origens explicam por que duas pessoas dizem "evento" e se desentendem. Uma pensa em um fato do negócio; a outra, em uma forma de entrega.

::: definicao Evento de domínio
Um registro imutável de uma ocorrência que **já terminou**, que **importa para quem entende do negócio**, e que traz identidade própria, o instante da ocorrência e a identidade das coisas envolvidas.
:::

A segunda condição separa o evento de domínio do evento de sistema. "Botão clicado", "conexão aberta" e "linha 512 alterada" são ocorrências reais, e nenhuma pessoa da secretaria as usaria para contar o próprio dia. Um teste rápido: leia o nome em voz alta para alguém da área. Se a pessoa perguntar "e daí?", é outra coisa.

## Entrada ou saída: onde Fowler e Evans se separam
O rascunho de Fowler, de 2005, costuma ser citado ao lado de Evans como se dissessem o mesmo. Lidos com atenção, os dois põem o evento em pontas opostas do programa.

Para Fowler, o evento captura algo que pode **provocar** uma mudança no sistema. Ele entra, é guardado, e um processador o lê e altera o estado. O exemplo é a compra em um restaurante, que chega pela operadora do cartão [@fowler2005]. Para Evans, o evento faz parte do modelo e representa algo que aconteceu no domínio, muitas vezes associado a uma mudança de estado dos *outros* objetos do modelo [@evans2015, p. 13]. No desafio desta aula, ele **resulta** da decisão do agregado.

A diferença decide quem pode dizer não. Um fato que chega de fora já ocorreu, e o sistema só escolhe como reagir: a compra foi feita, goste-se ou não. Um pedido de matrícula ainda não é fato, e a turma pode recusar. Só depois da decisão nasce "matrícula feita". Quem mistura os dois papéis acaba com um evento "matrícula feita" que uma reação tenta rejeitar.

## Que tipo de coisa é um evento
A aula [aula:agregado] separou entidade e valor. O evento não cabe em nenhuma das duas caixas, e há uma teoria sobre isso, feita em boa parte no Brasil. O grupo de Giancarlo Guizzardi, na Universidade Federal do Espírito Santo, formalizou a diferença entre coisas que *estão* no tempo e coisas que *acontecem* no tempo [@guizzardi2013, p. 2-3].

Uma pessoa está inteira em cada instante e pode mudar: pesava 80 quilos e pesa 68. Uma festa se estende: em cada instante, só parte dela está presente. O evento também depende de quem participa. Não existe matrícula sem aluna e turma. Já a aluna existe sem a matrícula.

| | Entidade | Valor | Evento |
|---|---|---|---|
| Tem identidade? | sim | não | sim |
| Muda? | sim | não | não |
| Depende de outros para existir? | em geral não | não | sim, dos participantes |
| Exemplo na escola | aluna | carga horária | matrícula feita |

João Paulo Almeida, Ricardo Falbo e Guizzardi tiram uma consequência que muda a modelagem. Se o modelo contém eventos passados, e eles são imutáveis e ligados aos participantes, então os participantes também se acumulam. O fim de uma coisa deixa de ser uma remoção e passa a ser uma mudança de fase [@almeida2019, p. 474]. Em termos práticos: quem guarda eventos não pode apagar a aluna que saiu da escola sem decidir o que fazer com as matrículas dela. Fabrício Rodrigues, em tese na UFRGS, trata de outro ponto da mesma teoria: as ontologias atuais impõem poucas restrições sobre qual sequência de situações forma um evento [@rodrigues2023].

## O que se confunde com ele
Martin Fowler relatou uma reunião em que pessoas experientes perceberam que usavam "orientado a eventos" para coisas bem diferentes [@fowler2017]. Separar ajuda:

- **Comando.** Pede algo e pode ser recusado. Fowler alerta para o comando disfarçado: quem envia espera uma ação específica, e deveria pedir, mas escreve o pedido como se fosse um fato [@fowler2017].
- **Notificação.** Avisa que algo mudou e traz quase só um identificador. Quem recebe pergunta o resto.
- **Transferência de estado.** O evento leva dados suficientes para quem recebe não perguntar nada.
- **Eventos como fonte da verdade.** O estado é calculado a partir deles. Veja [aula:sourcing].
- **Mudança de linha.** Um registro técnico do banco: "coluna `status` passou de 1 para 2". Falta o motivo.

Os três do meio são decisões sobre *entrega e armazenamento*. O evento de domínio é uma decisão sobre *significado*. Um mesmo fato, "matrícula feita", pode viver em uma lista na memória, ir por notificação ou levar o estado inteiro. A comparação entre sistemas é assunto de [aula:eventos].

Khononov traça a linha em outro lugar: para ele, evento de domínio, notificação e transferência de estado são três tipos, separados pela *intenção* [@khononov2021, p. 236-241]. Os dois últimos nascem para integrar. O evento de domínio nasce para descrever o negócio, e vale mesmo que ninguém de fora o escute [@khononov2021, p. 239]. A diferença aparece quando se usa um no lugar do outro. "Matrícula feita" conta tudo sobre aquele fato e não serve para manter uma cópia do cadastro da aluna, porque outros eventos mexem nos mesmos campos [@khononov2021, p. 240].

# imagine
O grupo da família acerta no principal: a mensagem conta, não manda. Quem lê decide. E uma prima que entrou no grupo ontem não obriga ninguém a mudar o jeito de escrever.

A analogia esconde três coisas. A primeira é a **ordem**. No grupo, todo mundo lê as mensagens na mesma sequência. Em um programa, a vizinha pode receber "a sopa chegou" antes de "Lina nasceu", como a próxima parte mostra. A segunda é o **silêncio**. Se a avó não respondeu, a família percebe. Quando uma reação deixa de acontecer em um sistema, ninguém nota, porque quem anunciou não sabe que ela existia. A terceira é a **privacidade**. O peso da criança foi para todas as pessoas do grupo, inclusive para quem só precisava saber que ela nasceu.

# preveja
## "Zero linhas mudaram" é verdade e engana
O palpite certo, zero, costuma levar a uma conclusão apressada: "então as partes não dependem mais uma da outra". Dependem. Antes, a matrícula conhecia o crachá. Agora, o crachá conhece `evento.aluna`. Renomeie esse campo e duas reações quebram, sem que a matrícula saiba. A dependência não sumiu: **virou de lado** e passou a apontar para o formato do evento. É o mesmo movimento de [aula:inverter].

```svg alt="Dois quadros. À esquerda, a matrícula tem três setas saindo para crachá, argila e cobrança. À direita, matrícula, crachá, argila e cobrança têm setas que apontam para o evento matrícula feita, no centro" legenda="A bolinha marca a ponta da seta. Conte: três de um lado, quatro do outro. O ganho não está na quantidade. Está em para onde elas apontam: à direita, nenhuma sai da matrícula para uma reação."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M196 20V250" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="4 5"/><text x="96" y="28" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">chamada direta</text><text x="298" y="28" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">evento</text><rect x="10" y="122" width="78" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="49.0" y="144.0" font-size="15" fill="#e6edf3" text-anchor="middle">matrícula</text><rect x="116" y="62" width="72" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="152.0" y="84.0" font-size="15" fill="#e6edf3" text-anchor="middle">crachá</text><path d="M88 139L114 79" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="112" cy="79" r="5" fill="#fb8b8b"/><rect x="116" y="122" width="72" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="152.0" y="144.0" font-size="15" fill="#e6edf3" text-anchor="middle">argila</text><path d="M88 139L114 139" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="112" cy="139" r="5" fill="#fb8b8b"/><rect x="116" y="182" width="72" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="152.0" y="204.0" font-size="15" fill="#e6edf3" text-anchor="middle">cobrar</text><path d="M88 139L114 199" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="112" cy="199" r="5" fill="#fb8b8b"/><rect x="254" y="44" width="88" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="298.0" y="66.0" font-size="15" fill="#e6edf3" text-anchor="middle">matrícula</text><rect x="230" y="112" width="136" height="50" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="298" y="133" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">matrícula</text><text x="298" y="152" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">feita</text><path d="M298 78V110" stroke="#34d399" stroke-width="2.5"/><path d="M292 101L298 110L304 101" fill="none" stroke="#34d399" stroke-width="2.5" stroke-linecap="round"/><rect x="204" y="206" width="60" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="234" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">crachá</text><path d="M234 206L250 166" stroke="#34d399" stroke-width="2.5"/><circle cx="250" cy="167" r="5" fill="#34d399"/><rect x="268" y="206" width="60" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="298" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">argila</text><path d="M298 206L298 166" stroke="#34d399" stroke-width="2.5"/><circle cx="298" cy="167" r="5" fill="#34d399"/><rect x="332" y="206" width="60" height="34" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="362" y="228" font-size="15" fill="#e6edf3" text-anchor="middle">cobrar</text><path d="M362 206L346 166" stroke="#34d399" stroke-width="2.5"/><circle cx="346" cy="167" r="5" fill="#34d399"/></svg>
```

Virar a seta vale a pena quando o fato é mais estável do que as reações. "Alguém se matriculou" vai continuar verdade daqui a dez anos; a cor do crachá, não. Se o fato ainda muda de forma toda semana, a seta aponta para areia.

## A ordem que ninguém prevê
Agora um palpite em que gente experiente erra. A matrícula tem duas reações, nesta ordem: o financeiro, que cria uma cobrança e *anuncia* isso, e um painel, que mostra tudo o que acontece. Em que ordem o painel vê os dois fatos?

```python rodar
from collections import deque


def rodar(em_fila):
    ouvintes, vistos, fila = {}, {"painel": []}, deque()

    def anunciar(evento):
        if em_fila:
            fila.append(evento)
        else:
            entregar(evento)

    def entregar(evento):
        for reagir in ouvintes[evento]:
            reagir(evento)

    def financeiro(evento):
        anunciar("cobrança criada")

    def painel(evento):
        vistos["painel"].append(evento)

    ouvintes["matrícula feita"] = [financeiro, painel]
    ouvintes["cobrança criada"] = [painel]
    anunciar("matrícula feita")
    while fila:
        entregar(fila.popleft())
    return vistos["painel"]


print("entrega na hora:", rodar(em_fila=False))
print("entrega em fila:", rodar(em_fila=True))
```

Com entrega na hora, o painel vê primeiro a cobrança e depois a matrícula que a causou. A explicação está na forma como funções se chamam. O anúncio da matrícula chama o financeiro; o financeiro anuncia; esse anúncio chama o painel *antes* de voltar. Só então chega a vez de o painel ouvir a matrícula. A consequência foi entregue antes da causa.

```svg alt="Passos numerados de cima para baixo. 1, matrícula anuncia. 2, financeiro reage. 3, dentro dele, cobrança é anunciada e o painel a recebe. 4, só depois o painel recebe a matrícula" legenda="Leia pelos números. O recuo mostra quem está dentro de quem: o passo 3 acontece dentro do 2, e por isso passa na frente do 4."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="12" y="14" width="376" height="42" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><circle cx="36" cy="35" r="13" fill="#6aaeff"/><text x="36" y="40" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">1</text><text x="58" y="40" font-size="15" fill="#e6edf3" text-anchor="start">matrícula é anunciada</text><rect x="44" y="72" width="344" height="42" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><circle cx="68" cy="93" r="13" fill="#facc15"/><text x="68" y="98" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">2</text><text x="90" y="98" font-size="15" fill="#e6edf3" text-anchor="start">financeiro reage e anuncia</text><rect x="76" y="130" width="312" height="42" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="100" cy="151" r="13" fill="#fb8b8b"/><text x="100" y="156" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">3</text><text x="122" y="156" font-size="15" fill="#e6edf3" text-anchor="start">painel recebe a cobrança</text><rect x="44" y="188" width="344" height="42" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><circle cx="68" cy="209" r="13" fill="#34d399"/><text x="68" y="214" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">4</text><text x="90" y="214" font-size="15" fill="#e6edf3" text-anchor="start">painel recebe a matrícula</text><path d="M26 56V209H42M58 114V151H74" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="251" font-size="15" fill="#a9b7c6" text-anchor="middle">a consequência chegou antes da causa</text></svg>
```

A segunda linha guarda os anúncios em uma fila e entrega um por vez, até o fim, antes do próximo. Três linhas a mais, e a ordem volta a fazer sentido. Kevin Sullivan e colegas esbarraram em um parente desse problema ao construir um sistema de planejamento de radioterapia: uma mudança avisava o outro lado, que mudava e avisava de volta. A saída foi um sinal de "atualização em andamento", que faz a segunda volta parar [@sullivan1996, p. 565].

## O que se mediu sobre entender esse código
Guido Salvaneschi e colegas pediram a 127 estudantes que respondessem perguntas sobre programas. Cerca de metade leu a versão com o padrão *Observer*, que é a lista de funções desta aula. A outra metade leu uma versão em que as dependências ficam escritas, a programação reativa. Quem leu a segunda acertou mais, com diferença estatística [@salvaneschi2017, p. 8]. O grupo aponta causas: registro dinâmico, efeitos dentro das reações e o controle que fica invertido [@salvaneschi2017, p. 1].

Leia o resultado com medida. São estudantes de uma universidade, em programas pequenos, lidos e não alterados. O estudo compara dois estilos de *reagir*, e não eventos com chamadas diretas. Ele sustenta uma cautela: a lista de reações cobra um preço de quem lê.

# rodar
## A conta de reagir na hora
Avisar cada interessado "um depois do outro, no mesmo processo" tem um custo que cresce com o número de reações. Suponha que a matrícula leve 30 ms, cada reação leve 40 ms e dê certo em 99,5% das vezes, de modo independente. Os números são inventados para a aula. Se todas precisam dar certo para a matrícula valer, a chance total é $0{,}995^n$.

```python rodar
print("reações  tudo dá certo  espera total")
for reacoes in [1, 3, 5, 10, 20]:
    certo = 0.995**reacoes
    espera = 30 + 40 * reacoes
    print(f"{reacoes:7}  {certo:12.1%}  {espera:9} ms")
```

Com 20 reações, uma matrícula em cada dez falha por causa de algo que *não é* a matrícula, e quem se inscreve espera quase um segundo. Ninguém decidiu isso. Cada time acrescentou uma linha, e nenhuma linha parecia cara. O desenho que facilita somar reações também facilita não perceber a soma.

A hipótese de independência é otimista em um sentido e pessimista em outro. Se dez reações usam o mesmo serviço de e-mail, elas falham juntas: a chance de falhar alguma é menor do que a conta diz, e o estrago, quando acontece, é maior.

## Três momentos para reagir, e o que uma queda deixa para trás
A parte "Quebre" mostra que o fato vem antes do anúncio. Resta escolher onde a reação entra em relação à **confirmação** da transação. Há três desenhos. O programa derruba cada um em todos os pontos possíveis e compara a matrícula com o crachá, uma reação que mexe fora do banco. No terceiro desenho, alguém relê as anotações quando o programa volta.

```python rodar
def executar(desenho, para_em):
    matricula = cracha = anotado = False
    pendente = {"matricula": False, "anotado": False}
    passos = {
        "reagir antes de confirmar": ["muda", "reage", "confirma"],
        "reagir depois de confirmar": ["muda", "confirma", "reage"],
        "anotar junto e reagir depois": ["muda", "anota", "confirma", "reage"],
    }[desenho]
    for n, passo in enumerate(passos):
        if n == para_em:
            break
        if passo == "muda":
            pendente["matricula"] = True
        elif passo == "anota":
            pendente["anotado"] = True
        elif passo == "confirma":
            matricula, anotado = pendente["matricula"], pendente["anotado"]
        else:
            cracha = True
    if anotado and not cracha:
        cracha = True
    return matricula, cracha


for desenho, n in [
    ("reagir antes de confirmar", 3),
    ("reagir depois de confirmar", 3),
    ("anotar junto e reagir depois", 4),
]:
    print(desenho)
    for para in [*range(1, n), None]:
        m, c = executar(desenho, para)
        aviso = "" if m == c else "  <- não combina"
        quando = "sem queda" if para is None else f"queda após {para}"
        print(f"  {quando:12} matrícula {m!s:5} crachá {c!s:5}{aviso}")
```

```svg alt="Três linhas do tempo com um traço vertical que marca a confirmação. Na primeira, a reação vem antes do traço: risco de crachá sem matrícula. Na segunda, vem depois: risco de matrícula sem crachá. Na terceira, uma anotação vem antes do traço e a reação depois: os dois combinam" legenda="O traço vertical é a confirmação no banco. O que está à esquerda pode ser desfeito junto com ela; o que está à direita pode não acontecer."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="214" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">confirmação</text><text x="12" y="54" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">reage antes</text><path d="M12 74H388" stroke="#a9b7c6" stroke-width="2"/><path d="M214 60V88" stroke="#e6edf3" stroke-width="5"/><circle cx="110" cy="74" r="8" fill="#facc15"/><text x="110" y="100" font-size="15" fill="#facc15" text-anchor="middle">reage</text><text x="388" y="100" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">crachá sem matrícula</text><text x="12" y="138" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">reage depois</text><path d="M12 158H388" stroke="#a9b7c6" stroke-width="2"/><path d="M214 144V172" stroke="#e6edf3" stroke-width="5"/><circle cx="310" cy="158" r="8" fill="#facc15"/><text x="388" y="184" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">matrícula sem crachá</text><text x="12" y="222" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">anota junto</text><path d="M12 242H388" stroke="#a9b7c6" stroke-width="2"/><path d="M214 228V256" stroke="#e6edf3" stroke-width="5"/><circle cx="310" cy="242" r="8" fill="#facc15"/><rect x="102" y="234" width="16" height="16" rx="3" fill="#c084fc"/><text x="110" y="268" font-size="15" fill="#c084fc" text-anchor="middle">anota</text><text x="388" y="268" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">combinam</text></svg>
```

Cada um dos dois primeiros tem um ponto em que a queda deixa os lados em desacordo, e os desacordos são opostos. O terceiro não tem, porque a anotação é confirmada *junto* com a matrícula. O preço é a repetição: se a queda vier depois de reagir e antes de riscar a anotação, a reação acontece de novo. Esse desenho tem aula própria, [aula:outbox].

O primeiro desenho muda de figura quando a reação só altera o *mesmo* banco. Aí ela entra na transação, e tudo vale ou nada vale. A documentação da Microsoft mostra as duas opções lado a lado, e avisa que a segunda exige lidar com o atraso e com ações de correção [@mseventos].

| A reação... | Lugar indicado |
|---|---|
| precisa valer junto com o fato e usa o mesmo banco | antes de confirmar, na mesma transação |
| pode se perder sem dano, como atualizar um contador na tela | depois de confirmar |
| não pode se perder e mexe em outro sistema | anotada junto e feita depois |

# linhas
## Quando uma reação nova é mesmo inofensiva
"Acrescentar uma reação não mexe na matrícula" é a promessa central do padrão. Ela é verdadeira para o *código*. Para o *comportamento*, precisa de condições, e dá para dizer quais.

::: lema Reações que não interferem
Sejam $M$ o estado de quem anuncia e $H_1, \dots, H_n$ os estados das reações, todos separados. Suponha que cada reação $h_i$:

1. lê só o evento e $H_i$, e escreve só em $H_i$;
2. termina, e seus erros são contidos por quem a chama;
3. não anuncia eventos que outra reação ouve.

Então, para qualquer ordem de execução, o estado final de $M$ é o mesmo que haveria sem reação nenhuma, e o estado final de cada $H_i$ não depende das outras reações.
:::

::: demonstracao
Pela condição 1, a execução de $h_i$ é uma função $f_i$ que recebe o evento $e$, que é imutável, e $H_i$, e devolve um novo $H_i$. Ela deixa $M$ e todo $H_j$, com $j \ne i$, como estavam. Pela condição 2, toda reação chega ao fim, com sucesso ou com falha anotada, e a próxima é chamada. Pela condição 3, não aparecem chamadas além das $n$ previstas.

Em qualquer ordem, cada $f_i$ é aplicada uma vez a $H_i$. Nenhuma outra reação alterou $H_i$ antes nem o altera depois. O resultado é $f_i(e, H_i)$, sem menção à ordem nem às demais. Como nenhuma função escreve em $M$, ele permanece igual.
:::

Repare no que o lema **não** promete: tempo. Quem anuncia ainda espera todas terminarem. E repare em onde a imutabilidade do evento entrou. Se uma reação pudesse alterar `evento.turma`, a seguinte leria outra coisa, e a prova cairia na primeira frase. É a razão do `frozen=True`.

O teste das condições pode ser feito por força bruta: rode as reações em todas as ordens e conte os estados finais.

```python rodar
from itertools import permutations


def cracha(estado):
    estado["crachás"] += 1


def argila(estado):
    estado["argila"] += 2


def vaga(estado):
    estado["vagas"] -= 1


def fila(estado):
    if estado["vagas"] == 0:
        estado["espera"] = "aberta"


def finais(reacoes):
    vistos = set()
    for ordem in permutations(reacoes):
        estado = {"crachás": 0, "argila": 0, "vagas": 1, "espera": "fechada"}
        for reagir in ordem:
            reagir(estado)
        vistos.add(tuple(sorted(estado.items())))
    return vistos


for grupo in [[cracha, argila, vaga], [cracha, argila, vaga, fila]]:
    nomes = ", ".join(r.__name__ for r in grupo)
    print(f"{nomes}: {len(finais(grupo))} estado(s) final(is)")
```

As três primeiras são independentes. A quarta lê `vagas`, que outra reação escreve, e quebra a condição 1. Agora o resultado depende de quem foi registrada primeiro, isto é, da ordem em que os módulos foram carregados. Esse tipo de defeito some quando alguém o investiga e volta depois de uma mudança sem relação. O remédio não é fixar a ordem. É perceber que "abrir a fila de espera" reage a *outro* fato, "turma lotada", que o agregado conhece e ninguém anunciou.

Raciocinar sobre esses sistemas é um problema antigo. Em 1998, David Garlan, Somesh Jha, David Notkin e Jürgen Dingel listaram perguntas difíceis de responder olhando um componente por vez: o que acontece ao anunciar este evento? Um componente novo quebra o que existe? Eles propuseram dividir o sistema em grupos independentes, provar cada um e juntar os resultados [@garlan1998, p. 1-2]. O lema acima é o caso mais modesto dessa ideia: grupos de tamanho um.

## O que vai dentro do evento
Evans sugere a descrição do fato, o instante em que ele ocorreu, a identidade das entidades envolvidas e, muitas vezes, um segundo instante: quando o fato foi *registrado*, e por quem [@evans2015, p. 13]. A matrícula feita no papel na sexta e digitada na segunda tem dois instantes. Quem calcula o prazo de desistência precisa do primeiro. Quem investiga por que o crachá atrasou precisa do segundo. Fowler recomenda, além disso, dar aos campos nomes que não deixem dúvida sobre qual é qual [@fowler2005].

Com os dois instantes, uma pergunta que parecia ter uma resposta ganha várias. "Quantas matrículas houve até domingo, 8 de março?" depende do dia em que se pergunta.

```sql rodar
create table eventos (aluna text, tipo text, ocorreu date, registrado date);
insert into eventos values
  ('Iara',  'matrícula feita',      '2026-03-05', '2026-03-05'),
  ('Davi',  'matrícula feita',      '2026-03-06', '2026-03-09'),
  ('Noemi', 'matrícula feita',      '2026-03-06', '2026-03-06'),
  ('Noemi', 'matrícula cancelada',  '2026-03-07', '2026-03-10');

select sabido_em,
       count(*) filter (tipo = 'matrícula feita') as feitas,
       count(*) filter (tipo = 'matrícula cancelada') as canceladas
from (values (date '2026-03-08'), (date '2026-03-09'), (date '2026-03-10')) d(sabido_em)
join eventos on registrado <= sabido_em and ocorreu <= '2026-03-08'
group by sabido_em order by sabido_em;
```

No domingo, a secretaria sabia de duas. Na segunda, de três, porque a ficha de Davi foi digitada. Na terça, apareceu um cancelamento de sábado. Nenhum relatório estava errado: cada um mostrava o que se sabia. Guardar só a data de registro faria Davi virar aluno de segunda-feira. Guardar só a de ocorrência faria o relatório de domingo parecer mentira quando alguém o refizesse.

Para circular entre sistemas, há uma especificação aberta, CloudEvents. Ela exige identificador, origem, tipo e versão da especificação, e pede que a dupla origem e identificador seja única. Quem recebe pode tratar dois eventos com a mesma dupla como repetidos [@cloudevents]. Dentro de um programa isso parece exagero. No dia em que o evento sair dele, ter identidade desde o nascimento poupa uma migração.

A escolha difícil é o resto: só o identificador da turma, ou também o preço? Pat Helland oferece um critério melhor que "pouco" ou "muito". Um dado enviado para fora deve ser **estável**: ter a mesma interpretação em qualquer lugar e em qualquer época. Tudo que se chama "atual" não é estável [@helland2005, p. 5]. Veja a diferença quando a tabela de preços muda entre o fato e a cobrança.

```python rodar
tabela = {"cerâmica": 90}
magro = {"tipo": "matrícula feita", "turma": "cerâmica"}
gordo = {**magro, "preco_combinado": tabela["cerâmica"]}

tabela["cerâmica"] = 120
print("cobrança pelo evento magro:", tabela[magro["turma"]])
print("cobrança pelo evento com o preço:", gordo["preco_combinado"])
```

O evento magro fez a cobrança pelo preço de hoje, e a aluna combinou outro. O preço combinado *faz parte do fato*, e por isso vai no evento. O telefone da aluna não faz parte do fato: quem precisar dele deve perguntar na hora, justamente para obter o atual. A regra que esta aula propõe: **leve o que era verdade por causa do fato; deixe de fora o que é verdade hoje.**

Isso também resolve boa parte da privacidade. Um dado pessoal copiado em um evento é copiado para todas as reações, presentes e futuras. Se alguém pedir a exclusão, será preciso achar todas. Entre 25 engenheiros entrevistados por Michiel Overeem e colegas, a privacidade apareceu como um dos cinco desafios de sistemas que guardam eventos. Uma das saídas relatadas é manter os dados pessoais fora do evento [@overeem2021, p. 1, 12-13]. A obrigação legal está em [aula:lgpd].

Falta decidir **quem pode ouvir**. Khononov separa eventos *privados*, de uso interno do contexto, de eventos *públicos*, desenhados para os outros, e aconselha usar com economia os de domínio para falar com quem está fora [@khononov2021, p. 140, 246]. O motivo é a seta virada. Se outro sistema ouve tudo o que a matrícula anuncia, cada detalhe interno vira contrato. Na escola, o financeiro ouve "matrícula feita", com o desconto e a regra que o gerou. A prefeitura, que paga parte das bolsas, recebe outro evento, "vaga ocupada", com turma e data. Uma função traduz o primeiro no segundo, e só ela conhece os dois. É a [aula:acl] vista do lado de quem publica.

## Trinta e três reclamações, doze eventos
Há um terceiro critério para o que vai dentro do evento, e ele não aparece no formato. Um fato anunciado conta a uma área o que aconteceu na outra. Às vezes, o que aconteceu foi um erro. A cena é composta e fictícia, com números inventados.

Em um aeroporto regional, o programa da rampa anuncia `MalaNaoEmbarcada` quando um voo sai sem uma bagagem. O atendimento reage e manda mensagem à pessoa antes de ela pousar. Um painel da diretoria também reage: conta por turno.

No mês da estreia houve 31 eventos e 31 reclamações. Três meses depois, 12 eventos e 33 reclamações.

Perla, que mantém os eventos, procura o defeito no código. A fila está inteira, nada se perdeu. Os fatos é que **deixaram de ser registrados**.

### O que o evento carregava
```json
{"tipo": "MalaNaoEmbarcada", "voo": "417", "mala": "B-2209",
 "ocorreu": "14:12", "turno": "tarde",
 "fechou_o_porao": "matrícula 3381", "motivo": "falha no carregamento"}
```

Cada campo tinha uma boa razão no dia em que entrou. Juntos, eles fazem outra coisa. A mensagem que chegava ao telefone da passageira dizia: "sua mala não embarcou por falha no carregamento". Quem escrevia "falha no carregamento" era a própria equipe da rampa, em uma lista de quatro opções, com o avião de portas fechadas e o próximo já no pátio. E o painel abria a reunião de segunda-feira com o turno da tarde em vermelho.

**Wandson** chefia a rampa da tarde, o turno com mais conexões curtas. Ele não mandou ninguém esconder nada. Disse "antes de registrar, procurem bem". Procurar leva quarenta minutos, e a essa altura a mala ou apareceu ou já virou assunto do dia seguinte.

**Irene** chefia o atendimento. Para ela, cada evento a menos é uma pessoa parada diante de uma esteira vazia, gritando com alguém da equipe dela que também não sabia.

A primeira ideia de Irene é cobrar o registro por ordem da diretoria. Daria certo por umas semanas.

### Por que mais cobrança traria menos fatos
Tahira Probst e Armando Estrada perguntaram a 425 pessoas de cinco setores de risco sobre acidentes de trabalho. Para cada acidente comunicado à empresa, havia em média 2,48 não comunicados. A diferença era maior onde o clima de segurança era pior ou a chefia aplicava as regras de modo inconsistente [@probst2010]. Lemos o resumo. São acidentes com o próprio corpo, contados pela memória, e uma mala é outra coisa. A direção ajuda: **o número de fatos registrados mede também o que acontece com quem registra.** Um painel que cai de 31 para 12 pode ser uma ótima notícia ou a pior delas, e só a contagem de fora, as reclamações, separa as duas.

### Dividir um fato em dois
A regra desta aula manda levar "o que era verdade por causa do fato". O motivo escolhido às pressas não passa. Às 14h12 ninguém sabia por que a mala ficou; havia um palpite com formato de dado. A matrícula é verdadeira, e nenhuma reação precisa dela.

Perla propõe:

- `MalaNaoEmbarcada` leva voo, mala, instante e o **próximo voo previsto** para a mala. É público, e Irene ouve.
- `CausaApurada` é outro fato. Acontece até dois dias depois, com a rampa e a manutenção à mesa, e só a operação ouve.
- A matrícula sai dos dois. Fica no registro de acesso, por 90 dias, para uma apuração que tenha motivo escrito.
- O painel deixa de contar malas por turno. Passa a mostrar em quantos minutos a passageira ficou sabendo.

A última linha muda quem aparece bem na segunda-feira. Registrar cedo, que era confessar, vira o que o painel elogia.

Irene não sai ganhando em tudo. No balcão, a pergunta "o que aconteceu?" agora tem uma resposta honesta e ruim: "ainda não sei; a mala segue no voo das 18h40". A diretora perde o gráfico de que mais gostava. E Perla sabe que uma falha repetida de uma mesma pessoa vai levar mais tempo para aparecer. Em dois meses, são 29 eventos para 30 reclamações, e a causa mais comum não estava na lista de quatro opções: a esteira do portão 3 parava com chuva.

::: exercicio Que campos, e que recado
Em uma lavanderia que atende hotéis, o evento `RoupaDevolvida` leva hotel, lote, hora, peça, "mancha não removida" e o nome de quem passou a peça. O comercial ouve o evento e avisa o hotel. As devoluções registradas caíram à metade, e as queixas, não. Diga que campos ficam, saem ou viram outro evento, e escreva três frases para a chefe da passadoria.
:::
::: solucao
Ficam hotel, lote, hora, peça e a previsão da nova entrega. "Mancha não removida" descreve a peça e pode ficar, se quem registra vê a mancha; se a lista mistura estado e culpa ("lavagem errada"), a causa vai para outro evento, depois de apurada. O nome sai.

À chefe: "O aviso ao hotel levava o nome de quem passou, e isso nunca foi necessário para refazer a peça. A partir de segunda, ele leva só o que o hotel precisa saber. Preciso da sua ajuda em uma coisa: a causa, vocês me contam na sexta, com calma, e ela fica entre nós e a manutenção".

**Correção, de 0 a 5.** Usa as queixas para mostrar que o fato sumiu, e não o problema (1). Separa estado observado de causa suposta (1). Tira o nome sem perder a possibilidade de apurar (1). Acrescenta o que ajuda quem recebe, como a nova data (1). O recado reconhece o efeito do desenho antigo, sem insinuar que esconderam (1).
:::

**Um degrau acima.** Uma principal lê a lista de quem ouve um evento como uma lista de quem fica sabendo dos erros de quem, e decide isso antes do formato. A diretora do aeroporto pediu o painel por turno para ajudar a rampa a melhorar. Na reunião de segunda, a primeira pergunta dela era sempre "o que houve com a tarde?". O painel fez exatamente o que ela ensinou que ele fazia.

## Quem cria, quem guarda e quem entrega
Entre a decisão do agregado e a reação há três papéis, e as bibliotecas os distribuem de modos diferentes.

| Desenho | Como fica o agregado | O que acontece no teste |
|---|---|---|
| chama um publicador global na hora | conhece o publicador | testar a matrícula dispara e-mails |
| guarda os eventos em uma lista | não conhece ninguém | o teste olha a lista |
| devolve os eventos como resultado | não guarda nada | o teste compara o valor devolvido |

O primeiro é o mais antigo na comunidade de DDD. É o que Vernon usa no ensaio de 2011 [@vernon2011b, p. 9]. A documentação da Microsoft descreve o que incomoda nele: as reações, com seus efeitos, rodam no meio do teste de uma classe que nada tem com elas, e por isso prefere o segundo [@mseventos]. O terceiro leva a ideia ao fim. A decisão vira uma função pura, que recebe o estado e o pedido e devolve fatos.

Os dois últimos têm uma vantagem que vai além do teste. Quem guarda ou devolve *não publica*, então existe um ponto único, depois da decisão, em que se escolhe entre os três momentos da parte "Rodar". No primeiro desenho, essa escolha já foi feita, dentro do agregado, para sempre "agora".

## O formato muda, o fato não
Um evento guardado ontem será lido por um programa de amanhã. Overeem e colegas estudaram 19 sistemas e reuniram cinco táticas: dar versão ao evento, aceitar um formato frouxo, converter na leitura, alterar no lugar e copiar tudo convertendo. Recomendam começar por versão e formato frouxo, e deixar as outras para quando fizerem falta [@overeem2021, p. 1-2]. Em 8 dos 19 sistemas, nenhum evento é alterado, nunca [@overeem2021, p. 7].

Converter na leitura (*upcasting*) preserva o original e concentra a mudança em um lugar. Cada função sobe *uma* versão, e o programa só conhece a mais nova.

```python rodar
def de_1_para_2(evento):
    nome, _, sobrenome = evento["aluna"].partition(" ")
    return {"versao": 2, "nome": nome, "sobrenome": sobrenome, "turma": evento["turma"]}


def de_2_para_3(evento):
    return {**evento, "versao": 3, "origem": evento.get("origem", "desconhecida")}


elevar = {1: de_1_para_2, 2: de_2_para_3}


def atualizar(evento):
    while evento["versao"] in elevar:
        evento = elevar[evento["versao"]](evento)
    return evento


guardados = [
    {"versao": 1, "aluna": "Iara Lima", "turma": "cerâmica"},
    {"versao": 2, "nome": "Davi", "sobrenome": "Reis", "turma": "cerâmica"},
    {"versao": 3, "nome": "Noemi", "sobrenome": "Sá", "turma": "dança", "origem": "site"},
]
for evento in guardados:
    novo = atualizar(evento)
    print(novo["versao"], novo["nome"], "|", novo["sobrenome"], "|", novo["origem"])
```

Duas coisas para notar. "Desconhecida" é uma resposta honesta: ninguém registrou a origem naquela época, e inventar "site" seria falsificar um fato. E a conversão do nome é um palpite. Partir "Maria da Penha Souza" no primeiro espaço dá sobrenome "da Penha Souza", que pode estar errado. A versão 1 não tinha essa informação, e nenhum conversor a cria.

## O fluxo que ninguém escreveu
Fowler aponta o risco maior: quando existe uma sequência lógica atravessando vários eventos, ela não aparece em nenhum texto de programa, e muitas vezes só é descoberta observando o sistema em funcionamento [@fowler2017]. Um remédio barato é declarar, junto de cada reação, o que ela anuncia. Com isso, o mapa pode ser calculado.

```python rodar
reacoes = {
    "matrícula feita": {"cobrar": ["cobrança criada"], "crachá": []},
    "cobrança criada": {"avisar por e-mail": [], "conferir desconto": ["desconto dado"]},
    "desconto dado": {"refazer cobrança": ["cobrança criada"]},
    "turma lotada": {"abrir fila": []},
}


def seguir(evento, caminho=()):
    if evento in caminho:
        volta = caminho[caminho.index(evento) :] + (evento,)
        print("CICLO:", " -> ".join(volta))
        return
    for reacao, saidas in reacoes.get(evento, {}).items():
        print("  " * len(caminho) + f"{evento} => {reacao}")
        for saida in saidas:
            seguir(saida, caminho + (evento,))


seguir("matrícula feita")
anunciados = {s for r in reacoes.values() for saidas in r.values() for s in saidas}
print("sem origem no mapa:", sorted(set(reacoes) - anunciados))
```

O programa achou um ciclo real de projeto: a cobrança leva ao desconto, que refaz a cobrança, que pode levar a novo desconto. Cada time vê só o seu pedaço, e cada pedaço está certo. Achou também uma linha para conferir: "turma lotada" tem reação e ninguém a anuncia. Ou falta quem anuncie, ou sobra código.

Um ciclo no mapa não é sempre um laço sem fim, porque a segunda volta pode decidir não anunciar. É uma pergunta que alguém precisa responder por escrito: *o que garante que isto para?*

## O mesmo mapa, tirado das pessoas
O mapa calculado mostra o que o código faz. Falta o que ele *deveria* fazer, e isso está com as pessoas. *Event Storming* é uma oficina em que o time cola fatos em uma parede, em ordem, antes de falar em telas ou tabelas. Marcos Santos resume a gramática: eventos em laranja, com sujeito e verbo no passado; comandos em azul, no infinitivo; em lilás, as políticas, que ligam um evento ao comando que ele provoca [@santos2025, p. 20].

A gramática é útil fora da oficina, porque obriga a separar três coisas que o código costuma misturar. "Turma lotou" é fato. "Abrir fila de espera" é comando. "Sempre que uma turma lotar, abrir a fila" é a **política**, e ela tem dona: alguém da escola pode mudá-la na semana que vem. No programa, a política é a linha que registra a reação. Mais um motivo para que ela fique em um lugar visível.

Compare as duas fontes. Uma seta que só existe na parede é trabalho por fazer. Uma seta que só existe no código é uma regra que ninguém lembra de ter pedido.

# quebre
## Um catálogo de defeitos conhecidos
Ingo Maier e Martin Odersky escreveram em 2012 uma crítica ao padrão *Observer* que continua útil como lista de conferência. Os itens que mais tocam nossa escola: as reações trabalham por efeitos colaterais; o tempo de vida de cada registro precisa ser cuidado à mão; e não há garantia de coerência quando uma reação lê algo que outra ainda não atualizou [@maier2012, p. 1-2]. O último é o caso da fila de espera que você viu.

O texto cita também que metade dos defeitos relatados em certo ciclo de produtos da Adobe estava no código de tratamento de eventos, que era um terço do total. Trate o número como ilustração. Ele vem de uma apresentação da empresa, de 2008, sobre programas de mesa, e não de um estudo publicado com método descrito.

Quatro defeitos aparecem com frequência em sistemas de negócio:

- **O comando com roupa de fato.** `EmailDeBoasVindasNecessario` parece passado e é uma ordem. Se só uma parte pode reagir, e o processo para sem ela, chame-a.
- **O evento anêmico.** `AlunaAtualizada` cobre mudança de endereço, de nome e de turma. Quem reage precisa comparar o antes e o depois para adivinhar o que houve.
- **O anúncio adiantado.** O objeto anuncia no meio do método, e a transação é desfeita depois. É por isso que o agregado *guarda* o evento e quem o salva publica, como no desafio desta aula.
- **A falha engolida.** O conserto da aula anota a falha em uma lista. Se ninguém lê a lista, ela só esconde. Uma falha anotada precisa de dono e de prazo.

## O que se mediu, e em que condição
Luan Lazzari e Kleinner Farias, da Unisinos, construíram a mesma aplicação de pedidos de duas formas, com eventos e com chamadas REST, e acrescentaram cinco funções, uma por vez. Com eventos, cada função ficou espalhada por menos classes: em média 3,2 contra 5,4. Já a média de dependências que entram e saem dos pacotes foi *maior*: 5,4 em cada sentido, contra 0,8 e 1,6 [@lazzari2023, p. 346]. O estudo confirma as duas metades do que você previu: as funções se separam melhor, e as dependências não somem.

::: limite O que esse estudo não decide
É uma aplicação só. A versão com eventos veio pronta, de um exemplo público, e a outra foi escrita por um dos autores, com mais experiência em REST [@lazzari2023, p. 345-346]. Usa Kafka e serviços separados, bem mais que uma lista de funções em memória. E convém ler as tabelas além do resumo. O resumo diz que a versão com eventos perdeu também em coesão; a tabela mostra o valor de coesão *maior* para ela, e o texto reconhece que esse resultado a favorece [@lazzari2023, p. 338, 348].
:::

Na mesma universidade, Hebert Cabane e Farias compararam uma aplicação com eventos e a mesma aplicação em um só programa. Pelo resumo, o programa único usou menos recursos e respondeu mais rápido [@cabane2024, p. 1]. Sobre o tempo de resposta, porém, o resumo e a conclusão do manuscrito não concordam, então só o gasto de recursos entra aqui como evidência. De novo, trata-se de eventos entre processos. O resultado é um argumento a favor do desenho desta aula: comece com eventos *dentro* do programa e pague pela rede só quando houver motivo.

A favor do padrão, o relato mais concreto que lemos é o do Prism, sistema de planejamento de radioterapia em uso clínico em hospitais de pesquisa. Os autores contam que separar as ligações em componentes próprios facilitou desenvolver e mudar o sistema, e avisam que o método exige experiência e esforço para ser aprendido [@sullivan1996, p. 563]. É um relato de quem propôs o método, sobre um caso.

## Onde ligar as reações
O Prism traz uma lição de desenho. Os autores separam quatro formas de integrar e criticam até a que se parece com a nossa: quando a parte interessada se registra *diretamente* em quem anuncia, ela precisa conhecê-lo, e o código da ligação fica misturado com o da tarefa. A proposta é um terceiro componente, o **mediador**, que conhece os dois lados e só cuida da ligação [@sullivan1996, p. 564-565].

Na escola de cerâmica, isso significa que `reacoes.append(...)` não deve morar no módulo do crachá nem no da matrícula. Deve morar em um arquivo de montagem, lido de cima a baixo, que diz "quando houver matrícula feita, faça isto e isto". É esse arquivo que devolve a visão do conjunto, perdida na troca.

# agora
## Exercícios
::: exercicio Fato, ordem ou ruído
Classifique: (a) `PagamentoRecusado`; (b) `EnviarBoleto`; (c) `LinhaAlterada`; (d) `VagaLiberada`; (e) `NotificacaoNecessaria`.
:::
::: solucao
(a) Fato. A recusa aconteceu e interessa ao negócio, mesmo sendo má notícia. (b) Comando, no infinitivo: pede algo que pode não acontecer. (c) Evento de sistema. Ocorreu, mas não diz nada a quem cuida da escola. (d) Fato, com muitos interessados possíveis. (e) Comando disfarçado. "Necessária" expressa o desejo de quem anuncia. Descubra o fato por trás, como `PrazoVencido`, e anuncie esse.
:::

::: exercicio Quantas reações cabem
Cada reação, feita na hora e obrigatória, dá certo em 99,9% das vezes, de modo independente. A escola aceita que no máximo 1% das matrículas falhem por causa de reações. Quantas cabem? O que muda se as reações passarem para depois da confirmação?
:::
::: solucao
É preciso $0{,}999^n \ge 0{,}99$, ou seja, $n \le \ln 0{,}99 / \ln 0{,}999 \approx 10{,}05$. Cabem 10.

Depois da confirmação, nenhuma matrícula falha por causa de reações, com qualquer $n$. Em troca, em média $n \times 0{,}1\%$ das matrículas geram uma reação que falhou e precisa ser refeita. Com 10 reações, cerca de 1 pendência a cada 100 matrículas. O problema não diminuiu: saiu da frente de quem se matricula e foi para uma lista com dono.
:::

::: exercicio Conserte a ordem sem fila
No programa da parte "Preveja", inverta a ordem de registro: painel primeiro, financeiro depois. O painel passa a ver a causa antes. Por que isso é um conserto fraco?
:::
::: solucao
O painel recebe a matrícula, depois o financeiro anuncia e o painel recebe a cobrança. A ordem fica certa *para esses dois*. Porém a correção depende da ordem em que as linhas de registro são executadas, que não está escrita como regra em lugar nenhum. Além disso, uma terceira reação, registrada antes do painel e que anuncie algo, traz o defeito de volta. A fila corrige para qualquer ordem de registro: um evento só é entregue depois que o anterior foi entregue a todas as reações, e um evento causado entra na fila depois do que o causou.
:::

::: exercicio A fila respeita a causa
Prove a última frase da solução anterior. Um evento $b$ é *causado* por $a$ se foi anunciado por uma reação durante a entrega de $a$. Mostre que, com uma fila única e uma entrega por vez, toda reação que ouve os dois recebe $a$ antes de $b$. Estenda para causas indiretas.
:::
::: solucao
Durante a entrega de $a$, ele já saiu da fila e está sendo entregue a cada reação. O anúncio de $b$ apenas o coloca no fim da fila. O laço só retira o próximo evento depois de entregar $a$ a *todas* as reações que o ouvem. Logo, quando a primeira entrega de $b$ começa, todas as entregas de $a$ terminaram. Em particular, a reação que ouve os dois já recebeu $a$.

Para causas indiretas, use indução no comprimento da cadeia $a \to c_1 \to \dots \to b$. O caso de um passo está provado. Se todas as entregas de $a$ terminam antes de começar a primeira de $c_k$, e todas as de $c_k$ terminam antes de começar a primeira de $c_{k+1}$, então as de $a$ terminam antes das de $c_{k+1}$.

A prova usa *uma* fila e *uma* entrega por vez. Com várias filas ou várias cópias do programa, ela deixa de valer, e a ordem entre causas vira um problema de [aula:relogio].
:::

::: exercicio Cancelar é outro fato (nível de qualificação)
A escola permite desistir em 7 dias, e as reações podem receber eventos **fora de ordem**. Uma reação mantém o conjunto de crachás ativos. (a) Mostre uma sequência em que a regra "feita, inclua; cancelada, retire" termina errada. (b) Proponha um estado para a reação que chegue ao mesmo resultado em qualquer ordem, mesmo com repetições, e prove. (c) O que muda se a mesma aluna puder se matricular outra vez?
:::
::: solucao
(a) Chega "cancelada(17)" e depois "feita(17)". A retirada não encontra nada, a inclusão coloca, e o crachá 17 fica ativo para sempre.

(b) Guarde dois conjuntos que só crescem: $F$, das matrículas feitas, e $C$, das canceladas. "Feita($m$)" faz $F \leftarrow F \cup \{m\}$; "cancelada($m$)" faz $C \leftarrow C \cup \{m\}$. Os ativos são $F \setminus C$. A união é comutativa, associativa e não muda com repetição. Portanto $F$ e $C$ finais dependem só de *quais* eventos chegaram, e não da ordem nem de quantas vezes, e o mesmo vale para $F \setminus C$.

(c) Se o evento identificar só a aluna, a segunda matrícula nunca fica ativa, porque o nome continua em $C$. O evento precisa identificar a *matrícula*, que é nova a cada vez. É a definição do começo da aula em ação: o fato tem identidade própria, diferente da identidade de quem participa. A construção se chama conjunto de duas fases, e reaparece em [aula:crdt].
:::

## Um roteiro de pesquisa pequeno
**Pergunta.** No sistema em que você trabalha, quantas pessoas conseguem dizer tudo o que acontece depois de um evento?

**Método.** Escolha três eventos. Peça a cinco pessoas que escrevam, sem consultar o código, todas as consequências. Extraia o mapa real, com um programa como o desta aula ou com registros de execução. Compare: o que foi esquecido e o que foi imaginado.

**Variação.** Repita depois de criar o arquivo único de montagem. Use também uma oficina de *Event Storming* como segunda comparação. Os três facilitadores entrevistados por Marcos Santos, em dissertação na UFS, contaram resistência inicial das equipes, então reserve tempo para explicar o exercício [@santos2025, p. 48].

**Ameaças.** Cinco pessoas não representam a empresa. Quem escreveu a reação lembra dela. E a segunda rodada melhora só por ser a segunda.

# lembrar
## O que ainda se discute
::: debate Reagir na mesma transação ou depois
A regra "uma transação, um agregado" leva a reagir depois. Vernon a recomenda, e pergunta às pessoas do negócio quanto atraso aceitam [@vernon2011b, p. 9]. A documentação da Microsoft trata a questão como controversa e mostra um exemplo em que os eventos são entregues antes de confirmar, na mesma transação [@mseventos].

As duas posições respondem a restrições diferentes. Com um banco só e reações que o alteram, a mesma transação elimina uma classe inteira de desacordos. O preço são as disputas somadas e a impossibilidade de separar os módulos depois. O erro comum é escolher sem saber que se escolheu, porque a biblioteca já vinha com um dos dois ligado.
:::

::: debate Evento magro ou evento cheio
Fowler descreve as duas pontas e seus custos: a notificação obriga a perguntar de volta; a transferência de estado espalha cópias [@fowler2017]. Helland desloca a pergunta para a estabilidade do que se envia [@helland2005, p. 5]. Pela leitura desta aula, a discussão sobre tamanho é secundária. Um evento cheio de dados "atuais" envelhece mal, e um magro sem o preço combinado perde o fato. Khononov usa a régua de quem lê: se é preciso o último valor gravado, um aviso curto e uma consulta; se atraso serve, o estado no evento [@khononov2021, p. 246]. As duas réguas se completam. O preço combinado é estável e vai no evento. A vaga que resta muda a cada minuto, e quem vai prometê-la deve perguntar.
:::

## Problemas em aberto
::: aberto O custo de entender
O experimento que lemos compara estilos de reação com programas pequenos e estudantes [@salvaneschi2017, p. 6]. Não encontramos, nesta busca, um experimento que compare chamada direta com evento interno em tarefas de *mudança*. **Como investigar:** dar a dois grupos o mesmo sistema nas duas formas e pedir duas mudanças, uma que acrescenta uma reação e outra que altera o fluxo inteiro. **Hipótese:** a primeira favorece eventos, a segunda favorece chamadas. **Ameaça:** a qualidade do arquivo de montagem pode decidir o resultado sozinha.
:::

::: aberto Que sequências formam um evento
A tese de Rodrigues aponta que faltam critérios para dizer que sequência de situações caracteriza um evento [@rodrigues2023]. O problema chega ao código quando um fato de negócio é composto. "Mudança de turma" é um evento ou são dois, "saiu" e "entrou"? **Como investigar:** coletar eventos compostos de sistemas abertos e verificar em quantos uma reação trata as metades como fatos separados. **O que mudaria a conclusão:** mostrar que a divisão não causa defeitos, desde que as metades tragam um identificador comum.
:::

::: aberto Mudar o formato com segurança
Overeem e colegas descrevem táticas a partir de entrevistas, e não medem qual falha menos [@overeem2021, p. 1]. **Como investigar:** no histórico de projetos abertos, achar mudanças de formato e verificar se os eventos antigos ainda são lidos pela versão atual. **Ameaça:** repositórios públicos quase nunca trazem os dados guardados, e será preciso gerá-los.
:::

## Três frases para levar
Um evento de domínio é um fato terminado, com identidade, que alguém do negócio reconhece. Acrescentar uma reação é inofensivo quando ela não lê nem escreve o que é das outras. O desacoplamento vira a seta de lado, e o formato do evento passa a ser o contrato.
