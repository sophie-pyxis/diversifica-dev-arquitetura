# ideia

## Quórum e consenso são duas ferramentas, e uma não substitui a outra

A primeira passada mostrou que duas maiorias se cruzam. Esse fato sozinho tem nome próprio e história própria, separada da história do consenso. Vale separar os dois antes de juntar.

::: definicao Sistema de quóruns
Seja $U$ um conjunto de $n$ servidores. Um **sistema de quóruns** sobre $U$ é uma coleção $\mathcal{Q}$ de subconjuntos de $U$ em que quaisquer dois se cruzam: $Q \cap Q' \ne \emptyset$ para todo $Q, Q' \in \mathcal{Q}$. Um **sistema de leitura e escrita** é um par $(\mathcal{R}, \mathcal{W})$ em que toda $R \in \mathcal{R}$ cruza toda $W \in \mathcal{W}$. Nada se exige entre duas leituras.
:::

A definição de par com leitura e escrita é a usada por Whittaker e outros, que avisam em nota que parte da literatura exige também o cruzamento entre duas escritas [@whittaker2021, p. 2]. A diferença não é de gosto. Sem o cruzamento entre escritas, duas escritas simultâneas podem terminar sem que nenhuma máquina tenha visto as duas, e quem decide a ordem passa a ser outra coisa, como um relógio.

::: definicao Consenso
Cada processo propõe um valor. Um protocolo de **consenso** garante três propriedades. **Acordo**: não há dois valores decididos diferentes. **Validade**: só se decide um valor que alguém propôs. **Término**: todo processo correto acaba decidindo.
:::

Lamport escreve as duas primeiras como exigências de segurança e, sobre a terceira, declara que não tentará especificá-la com precisão [@lamport2001, p. 1]. Essa reserva tem um motivo que a parte das linhas demonstra: no modelo sem limite de tempo, com uma única queda possível, as três juntas não podem ser garantidas.

A distinção que organiza a aula inteira é esta. Um quórum é uma **propriedade de conjuntos**. Consenso é um **problema**, e quóruns são uma peça da maioria das soluções. Com quóruns e nada além deles se constrói um registro compartilhado, isto é, uma variável que se lê e se grava. Attiya, Bar-Noy e Dolev mostraram que isso é possível em uma rede sem limite de tempo, desde que a maioria dos processadores funcione e continue conectada [@attiya1995]. Consenso, no mesmo modelo, é impossível [@fischer1985]. Logo, entre "gravar em uma variável replicada" e "escolher um entre dois candidatos" existe um degrau, e nenhuma escolha de R e W sobe esse degrau.

A consequência prática aparece em qualquer operação do tipo "grave se ainda estiver vazio". Ela escolhe um vencedor. É consenso. Uma equipe que tenta fazê-la com leitura em quórum seguida de escrita em quórum tem duas máquinas que leem "vazio" e gravam as duas.

## A ideia nasceu nos bancos de dados, com votos, e não nos protocolos de líder

Em 1979 saíram dois trabalhos. Thomas propôs um algoritmo de consenso por maioria para sincronizar atualizações de bancos com várias cópias, com controle distribuído e tolerância a quedas de comunicação e de servidor [@thomas1979]. Gifford propôs dar **votos** a cada cópia e exigir que a soma do quórum de leitura com o de escrita passe do total de votos [@gifford1979].

Gifford compara os dois no próprio artigo, e a comparação antecipa discussões atuais. Ele não exige que a maioria das cópias seja atualizada. Ele garante consistência serial também para as consultas que só leem, o que, segundo ele, o algoritmo de Thomas não faz. E usa pesos, que Thomas não usa [@gifford1979, p. 151]. Uma cópia com zero voto também é permitida: serve como cache local, sem participar da decisão.

Os pesos parecem um detalhe e não são. Garcia-Molina e Barbara compararam duas maneiras de definir quem pode agir: distribuir votos e exigir maioria deles, ou listar de antemão os grupos autorizados, todos se cruzando. Mostraram que as duas **não são equivalentes em geral** [@garciamolina1985]. Há listas válidas de grupos que nenhuma distribuição de votos reproduz. A parte do desafio traz uma, com demonstração, em um sistema de 7 servidores.

A linha dos protocolos com líder veio depois. A tese de Howard conta que o consenso surgiu na literatura no começo dos anos 1980, como generalização do problema de confirmar transações em bancos distribuídos, e que ficou conhecido por uma prova de impossibilidade [@howard2019, p. 14]. O Paxos de Lamport circulou antes de sair em revista, em 1998 [@lamport1998]. O Raft, de 2014, foi projetado com a facilidade de entender como critério de projeto [@ongaro2014].

## O número do termo é uma segunda ideia, e é ela que transforma quórum em decisão

O quórum garante que alguém em comum **estava lá**. Ele não diz o que essa pessoa deve fazer. É preciso uma regra para o servidor em comum, e a regra precisa de uma ordem entre tentativas. O número que cresce dá essa ordem. Ele aparece com nomes diferentes: *ballot* ou número de proposta no Paxos, *term* no Raft, *epoch* no texto de Howard.

São dois compromissos, e os dois são do servidor, não da líder:

1. **Não voltar atrás no número.** Depois de responder ao número $n$, o servidor recusa pedidos com número menor. É a linha 6 do programa da aula.
2. **Contar o que já aceitou.** Ao responder a um número novo, o servidor informa a proposta de maior número que já aceitou. O programa da aula não tem esse passo, e a parte seguinte mostra o que se perde sem ele.

O primeiro compromisso desmente a líder antiga. O segundo impede a líder nova de apagar o que a antiga conseguiu gravar. Um sistema com o primeiro e sem o segundo nunca tem duas líderes gravando no mesmo termo e, ainda assim, perde dado confirmado.

## Autores discordam sobre qual parte é essencial

::: debate O que é o núcleo do consenso?
**Ongaro e Ousterhout** colocam a líder no centro. No Raft as entradas só andam da líder para os seguidores, e só vira líder quem já tem tudo o que foi confirmado [@ongaro2014, p. 8]. O argumento deles é de engenharia: menos situações para entender e testar.

**Lamport** deriva o algoritmo das propriedades exigidas, sem líder. A líder entra depois, como otimização e para garantir progresso [@lamport2001].

**Howard** ataca a premissa comum aos dois. A prova do Paxos não usa toda a força do "quaisquer dois quóruns se cruzam", e por isso a exigência pode ser enfraquecida: só precisam se cruzar quóruns de fases diferentes [@howard2017, p. 5] e, em uma versão mais geral, só os de certas rodadas e fases [@howard2019, p. 83].

As três posições são compatíveis entre si como matemática. Elas discordam sobre o que ensinar primeiro e o que otimizar. Para quem opera um produto pronto, a de Ongaro ajuda a ler o que o sistema faz. Para quem escolhe onde pôr as cópias, a de Howard muda a conta.
:::

## Vizinhos com que o quórum é confundido

| Nome | O que garante | O que não garante |
|---|---|---|
| Quórum de leitura e escrita | A leitura encontra alguém que viu a última escrita terminada | Ordem entre escritas simultâneas; escolha de um vencedor |
| Consenso | Um único valor decidido, para sempre | Resposta em prazo fixo quando a rede não tem limite |
| Confirmação em duas fases | Todos os participantes confirmam ou todos desistem | Progresso quando a coordenadora some |
| Replicação assíncrona | Cópias acabam iguais se as escritas pararem | Qualquer limite de atraso |
| Eleição de líder | Um termo tem no máximo uma líder | Que a líder antiga saiba que perdeu |

A última linha é a que mais causa incidente. "No máximo uma líder por termo" não quer dizer "no máximo uma máquina que se acha líder agora". No programa da aula, a líder do termo 1 continua convencida depois que o termo 2 começou. O que o protocolo garante é que ela não consegue **confirmar** nada.

# imagine

A analogia do condomínio acerta no essencial: a pessoa em comum e o número da ata. Ela engana em três pontos.

Primeiro, conselheiras percebem contradição. Servidores não percebem nada. Uma pessoa que assinou a decisão A estranharia a decisão B pelo conteúdo. O servidor só compara números, e aceita B sem protestar se o número for maior. Quem evita a contradição é a líder nova, que pergunta antes o que já foi aceito.

Segundo, o conselho sabe quem está na sala. Em uma rede, silêncio não distingue ausência de lentidão. Toda a dificuldade do consenso mora nessa diferença, e a cena de uma reunião a esconde.

Terceiro, conselheiras lembram do que assinaram. Um servidor que perde o disco esquece a própria assinatura e pode assinar o contrário. A equipe do Google que construiu um banco sobre Paxos descreve esse caso: uma réplica com disco corrompido pode renegar promessas que já fez, e isso viola uma premissa do algoritmo [@chandra2007, p. 6].

# preveja

## O erro mais comum é contar quem respondeu, e não quem existe

Quem erra a previsão da aula costuma responder "5 aceitam", porque a líder antiga agora alcança todos. A intuição por trás é que o poder vem do alcance. No protocolo, ele vem do número, e o alcance só decide se há votos suficientes.

O erro gêmeo é calcular a maioria sobre as máquinas que estão no ar. Com 2 de 5 alcançáveis, "2 de 2" parece unanimidade. Se cada lado da partição recalculasse a maioria sobre os presentes, os dois lados teriam maioria. O grupo só pode mudar de tamanho por uma decisão registrada pelo próprio grupo, assunto que a parte das falhas retoma.

## Pessoas treinadas também tropeçam

O estudo que acompanha o Raft dá uma medida, com cuidado na leitura. Participaram 43 estudantes de duas universidades dos Estados Unidos. Cada um viu uma aula gravada de Raft e uma de Paxos e fez uma prova de cada, valendo 60 pontos. A média foi 25,7 no Raft e 20,8 no Paxos [@ongaro2014, p. 14]. O dado mais citado é a diferença de 4,9 pontos. O menos citado é o nível: nos dois casos, a média ficou abaixo da metade da prova, logo depois da aula.

Esta leitura é da aula, não do estudo: se estudantes de computação, com a explicação recente, acertam menos da metade, convém desconfiar da própria intuição sobre casos de borda e verificar por máquina. É o que o experimento da próxima parte faz.

## Três previsões para testar em você

Responda antes de ler a parte seguinte.

1. Com 4 servidores, dá para confirmar uma gravação com só 2 votos e continuar seguro?
2. Uma entrada de registro que está na maioria dos servidores está confirmada?
3. Mudar o grupo de 4 para 5 servidores e, ao mesmo tempo, de 4 para 3, um servidor por vez, é seguro?

As respostas são "dá, com uma condição", "nem sempre" e "não". As três contrariam a regra de bolso "maioria resolve".

# rodar

## O programa da aula tem metade do protocolo, e dá para ver o que falta

O programa da primeira passada recusa a líder antiga. Falta o segundo compromisso: contar o que já foi aceito. Imagine que a líder do termo 1 gravou "pagar" em 0, 1 e 2, confirmou à cliente e caiu. A líder do termo 2 alcança 2, 3 e 4. O servidor 2 aceita o termo 2, porque o número é maior. Se a líder nova não perguntar nada, grava "cancelar" com 3 votos. As duas gravações tiveram maioria. Nenhuma regra do programa foi violada, e a cliente do "pagar" foi enganada.

O protocolo completo, para uma decisão só, tem duas fases [@lamport2001, p. 5]:

1. **Preparar.** Quem propõe escolhe um número $n$ e pergunta a um quórum. Cada servidor promete não aceitar número menor que $n$ e devolve a proposta de maior número que já aceitou, se houver.
2. **Aceitar.** Se alguma resposta trouxe proposta, quem propõe é obrigada a repetir o valor da que tem o maior número. Só se nenhuma trouxe, usa o próprio valor. Cada servidor aceita se não prometeu a um número maior.

Repare na inversão. Quem chega depois não impõe seu valor: adota o do passado. O número maior dá o direito de continuar, e não o de reescrever.

## Um verificador pequeno testa todas as ordens possíveis

Testar um caso prova pouco, porque o defeito mora em uma ordem rara de mensagens. O programa abaixo explora **todas** as ordens, para duas rodadas concorrentes que querem valores diferentes, A e B. O tamanho do quórum de cada fase é um parâmetro.

```python rodar
from itertools import combinations


def explorar(n, q1, q2):
    # servidor: (maior número prometido, número aceito, valor aceito)
    # promessas[r][s]: o que s respondeu à rodada r; proposta[r]: valor escolhido
    inicio = (((0, 0, ""),) * n, ((None,) * n,) * 2, ("", ""), frozenset())
    vistos, fila = {inicio}, [inicio]
    while fila:
        serv, prom, prop, aceites = fila.pop()
        decididos = {prop[r] for r in (0, 1) if sum(k == r for _, k in aceites) >= q2}
        if len(decididos) == 2:
            return "duas decisões"
        proximos = []
        for r in (0, 1):
            numero = r + 1
            for s in range(n):
                visto, aceito, valor = serv[s]
                if visto < numero:  # promete
                    novo = serv[:s] + ((numero, aceito, valor),) + serv[s + 1 :]
                    linha = prom[r][:s] + ((aceito, valor),) + prom[r][s + 1 :]
                    proximos.append((novo, prom[:r] + (linha,) + prom[r + 1 :], prop, aceites))
                if prop[r] and visto <= numero and (s, r) not in aceites:  # aceita
                    novo = serv[:s] + ((numero, numero, prop[r]),) + serv[s + 1 :]
                    proximos.append((novo, prom, prop, aceites | {(s, r)}))
            respostas = [p for p in prom[r] if p is not None]
            if not prop[r]:  # escolhe o valor a propor
                for grupo in combinations(respostas, q1):
                    valor = max(grupo)[1] or "AB"[r]
                    proximos.append((serv, prom, prop[:r] + (valor,) + prop[r + 1 :], aceites))
        for estado in proximos:
            if estado not in vistos:
                vistos.add(estado)
                fila.append(estado)
    return f"no máximo uma decisão ({len(vistos)} estados)"


for n, q1, q2 in ((3, 2, 2), (3, 3, 1), (3, 1, 3), (3, 1, 2), (4, 3, 2), (4, 2, 2)):
    print(f"n={n} preparar={q1} aceitar={q2} soma={q1 + q2}:", explorar(n, q1, q2))
```

Leia a coluna da soma. Quando preparar + aceitar passa de $n$, nenhuma ordem produz duas decisões. Quando não passa, o programa acha uma que produz. A linha `n=4 preparar=3 aceitar=2` responde à primeira previsão: com 4 servidores, 2 votos confirmam uma gravação com segurança, **se** a troca de líder consultar 3.

::: limite O que esta exploração prova e o que não prova
Ela prova o resultado para 3 e 4 servidores e duas rodadas, no modelo escrito, em que mensagens atrasam ou se perdem e servidores não esquecem. Não prova nada sobre 5 servidores, três rodadas, disco corrompido ou o código de um produto. A generalização vem da demonstração na parte das linhas. As duas se completam: a máquina pega erro de raciocínio, e a prova cobre os tamanhos que a máquina não alcança.
:::

Howard, Malkhi e Spiegelman publicaram esse enfraquecimento e o verificaram em TLA+, com exploração limitada [@howard2017, p. 2]. Eles dão o exemplo de 10 servidores: confirmar com 3 e exigir 8 na troca de líder.

```svg alt="Dois grupos de quatro servidores. No primeiro, a fase de preparar cobre três e a de aceitar cobre dois, com um em comum. No segundo, cada fase cobre dois, sem servidor em comum" legenda="Quatro servidores em cada linha. Traço azul: quem respondeu à preparação da líder nova. Traço amarelo: quem aceitou a gravação da líder antiga. Em cima há um servidor nas duas; embaixo não há, e a líder nova não fica sabendo."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="16" y="28" font-size="16" fill="#e6edf3" font-weight="700">preparar 3 + aceitar 2 &gt; 4</text><circle cx="60" cy="80" r="20" fill="#222c38"/><circle cx="150" cy="80" r="20" fill="#222c38"/><circle cx="240" cy="80" r="20" fill="#f472b6"/><circle cx="330" cy="80" r="20" fill="#222c38"/><rect x="28" y="44" width="244" height="72" rx="34" fill="none" stroke="#6aaeff" stroke-width="3"/><rect x="208" y="50" width="156" height="60" rx="30" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5"/><text x="240" y="86" font-size="16" fill="#14181d" text-anchor="middle" font-weight="700">viu</text><text x="16" y="138" font-size="15" fill="#34d399">a líder nova descobre a gravação</text><text x="16" y="172" font-size="16" fill="#e6edf3" font-weight="700">preparar 2 + aceitar 2 = 4</text><circle cx="60" cy="214" r="20" fill="#222c38"/><circle cx="150" cy="214" r="20" fill="#222c38"/><circle cx="240" cy="214" r="20" fill="#222c38"/><circle cx="330" cy="214" r="20" fill="#222c38"/><rect x="28" y="184" width="154" height="60" rx="30" fill="none" stroke="#6aaeff" stroke-width="3"/><rect x="208" y="184" width="156" height="60" rx="30" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5"/><text x="16" y="262" font-size="15" fill="#fb8b8b">ninguém conta, e saem duas decisões</text></svg>
```

## Sem líder estável, duas propostas podem se atropelar para sempre

O verificador mostrou que nada errado acontece. Ele não mostrou que algo acontece. Duas máquinas teimosas podem alternar preparações, e cada uma invalida a anterior antes de ela chegar à segunda fase.

```python rodar
def duelo(passos, espera_de_b):
    prometido, numero, preparada = 0, {"A": 1, "B": 2}, {"A": False, "B": False}
    pausa = {"A": 0, "B": 0}
    for passo in range(passos):
        quem = "AB"[passo % 2]
        if pausa[quem] > 0:
            pausa[quem] -= 1
        elif preparada[quem] and numero[quem] == prometido:
            return f"{quem} decidiu no passo {passo + 1}, com o número {numero[quem]}"
        else:
            if preparada[quem]:
                numero[quem] = prometido + 1
                if quem == "B" and espera_de_b:
                    pausa[quem], preparada[quem] = espera_de_b, False
                    continue
            prometido = max(prometido, numero[quem])
            preparada[quem] = True
    return f"nenhuma decisão em {passos} passos, número já em {prometido}"


print("sem recuo:", duelo(1000, espera_de_b=0))
print("B recua:  ", duelo(1000, espera_de_b=2))
```

Mil passos, nenhuma mensagem perdida, nenhuma máquina caída e nenhuma decisão. O número só cresce. Quando uma das duas recua, a outra termina. Escolher uma líder e sortear a espera são maneiras de fazer alguém recuar. O programa modela os quóruns como um único número prometido, porque aqui os dois lados alcançam todos os servidores.

A parte das linhas mostra que esse comportamento não é defeito deste protocolo. Todo protocolo determinístico tem uma execução assim, se a rede não oferece limite de tempo.

## Quanto a maioria melhora a disponibilidade, com conta

Suponha que cada servidor esteja fora do ar com probabilidade $p$, de forma independente. O grupo para quando sobram menos que $m = \lfloor n/2 \rfloor + 1$:

$$ F(n,p) = \sum_{k=n-m+1}^{n} \binom{n}{k} p^k (1-p)^{n-k} $$

```python rodar
from math import comb


def parado(n, p):
    maioria = n // 2 + 1
    return sum(comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(n - maioria + 1, n + 1))


print("p     " + "".join(f"n={n:<9}" for n in (1, 3, 4, 5, 7)))
for p in (0.01, 0.1, 0.5, 0.6):
    print(f"{p:<6}" + "".join(f"{parado(n, p):<11.2e}" for n in (1, 3, 4, 5, 7)))
```

Três leituras. Com $p = 0{,}01$, passar de 1 para 3 servidores reduz a parada em cerca de 34 vezes, e de 3 para 5, em mais 30. O grupo de 4 é **pior** que o de 3 em todas as linhas: aguenta a mesma única queda e tem mais uma máquina para cair. E, com $p$ acima de 0,5, replicar piora. Maioria amplifica a tendência que já existe, boa ou ruim. Peleg e Wool trataram a disponibilidade de sistemas de quóruns como assunto próprio [@peleg1995].

A documentação do etcd dá o mesmo conselho sobre o 4, sem a conta: um membro a mais em um grupo ímpar aumenta o quórum e não aumenta as quedas toleradas [@etcdfaq].

## A independência é a premissa mais frágil

A fórmula acima supõe quedas independentes. Servidores na mesma zona compartilham energia e rede. Troque a premissa: cada zona cai com probabilidade $z$ e leva junto tudo o que está nela.

```python rodar
from itertools import product
from math import comb


def parado(zonas, p, z):
    n, total = sum(zonas), 0.0
    maioria = n // 2 + 1
    for caiu in product((0, 1), repeat=len(zonas)):
        chance = 1.0
        for c in caiu:
            chance *= z if c else 1 - z
        vivos = sum(tam for tam, c in zip(zonas, caiu) if not c)
        segue = sum(
            comb(vivos, k) * (1 - p) ** k * p ** (vivos - k) for k in range(maioria, vivos + 1)
        )
        total += chance * (1 - segue)
    return total


for zonas in ((5,), (3, 2), (1, 1, 1), (2, 2, 1)):
    print(zonas, f"{parado(zonas, p=0.01, z=0.001):.1e}")
```

Os valores de $p$ e $z$ foram inventados para a aula. O que importa é a ordem. Cinco servidores em uma zona só, ou em duas, ficam presos perto de $z$: nenhuma quantidade de máquinas compensa a zona. Três servidores em três zonas já são melhores que cinco em duas. O arranjo 2, 2 e 1 da decisão de arquitetura é o melhor dos quatro. Com duas zonas, uma delas tem a maioria, e a queda dela para tudo. Por isso a terceira zona vale mais que a quarta e a quinta máquina.

## A espera pela maioria é uma estatística de ordem

A líder conta com o próprio voto e espera mais $f = \lfloor n/2 \rfloor$ respostas entre $n-1$. Ela não espera a mais lenta: espera a $f$-ésima mais rápida. Se os tempos de resposta fossem independentes e exponenciais com média 1, a espera média seria

$$ \mathbb{E}\left[X_{(f)}\right] = \sum_{i=n-f}^{n-1} \frac{1}{i} $$

O motivo: com $i$ respostas pendentes, a próxima chega em média $1/i$ depois. Para $n = 3$ a soma é 0,5; para $n = 5$, 0,583; para $n = 7$, 0,617; e ela tende a $\ln 2 \approx 0{,}693$, a mediana da exponencial. A última resposta de todas, em comparação, cresce sem parar com $n$.

Essa conta explica dois fatos que parecem brigar. Consenso tolera bem **uma** máquina lenta, porque a maioria não espera por ela: Ongaro e Ousterhout dizem que um seguidor lento não afeta o desempenho [@ongaro2014, p. 8]. E consenso sofre quando **a mediana** é lenta, como em um grupo espalhado entre continentes, porque aí a resposta que fecha a maioria atravessa o oceano. Esperar todas as respostas, como em chamadas paralelas, é o assunto da aula sobre a cauda.

A vazão tem outro limite. Na conta clássica, se cada máquina processa $\alpha$ comandos por segundo, um sistema de maioria não passa de $2\alpha$, com qualquer número de máquinas [@whittaker2021, p. 1]. A demonstração está adiante.

## A mesma conta decide onde a líder deve morar

Volte à decisão de arquitetura: 5 servidores em 3 zonas, 2 em A, 2 em B e 1 em C. Falta decidir duas coisas: em que zona a líder fica melhor, e se vale usar um quórum de aceitar menor, já que a troca de líder é rara. O programa responde às duas com tempos de ida e volta **inventados para a aula**.

```python rodar
ida_e_volta = {("A", "A"): 0.5, ("B", "B"): 0.5, ("A", "B"): 1.2, ("A", "C"): 2.8, ("B", "C"): 2.5}
servidores = ["A", "A", "B", "B", "C"]


def espera(zona_da_lider, aceitar):
    outros = servidores.copy()
    outros.remove(zona_da_lider)
    tempos = sorted(ida_e_volta[tuple(sorted((zona_da_lider, z)))] for z in outros)
    return tempos[aceitar - 2]  # a líder já conta como um voto


def elege_sem(zona, preparar):
    return sum(z != zona for z in servidores) >= preparar


for preparar, aceitar in ((3, 3), (4, 2)):
    print(f"preparar {preparar}, aceitar {aceitar}")
    print("  espera por zona da líder:", {z: espera(z, aceitar) for z in "ABC"})
    print("  elege líder sem a zona:  ", {z: elege_sem(z, preparar) for z in "ABC"})
```

Com maiorias, a líder em A ou B espera 1,2 ms e em C, 2,5 ms: a zona sozinha é o pior lugar. Com quórum de aceitar 2, a espera em A ou B cai para 0,5 ms, porque o vizinho da mesma zona completa a conta. Parece ganho puro até a segunda linha. Sem a zona A sobram 3 servidores, e a troca de líder exige 4. O grupo para justamente no caso que motivou o desenho. E há algo pior: se a zona A se perder para sempre, a gravação confirmada só em dois discos de A se perde junto.

O par (4, 2) continua seguro no sentido do teorema. Ele viola a restrição do Banco Alameda, que é perder uma zona e seguir. Segurança do protocolo e adequação ao negócio são duas verificações, e a ferramenta de quóruns só faz a primeira. Uma exigência extra, como "o quórum de aceitar precisa cobrir duas zonas", devolve a proteção do dado e traz de volta a espera de 1,2 ms.

## Eleição: a sorte resolve o empate, e a sorte tem preço

No Raft, um seguidor que fica sem notícia da líder espera um tempo sorteado e então se candidata. O sorteio existe para que uma candidata saia na frente. Se duas saem quase juntas, os votos podem se dividir e a rodada se perde.

Quanto de sorteio é preciso? Suponha $s$ seguidores com espera uniforme em uma janela de largura $W$, e que um pedido de voto leve $L$ para chegar aos outros. Há risco de disputa quando a segunda espera termina menos de $L$ depois da primeira. A chance é

$$ \Pr[\text{disputa possível}] = 1 - \left(1 - \frac{L}{W}\right)^{s} $$

::: demonstracao
Chame $g = L/W$ e tome as esperas como $s$ pontos uniformes em $[0,1]$. Queremos $\Pr[X_{(2)} - X_{(1)} > g]$. Fixe qual ponto é o menor ($s$ escolhas) e seu valor $x$. Os outros $s-1$ precisam cair acima de $x+g$, com probabilidade $(1-x-g)^{s-1}$. Integrando, $s\int_0^{1-g}(1-x-g)^{s-1}\,dx = (1-g)^s$. O complemento é a fórmula.
:::

Para 4 seguidores, $L = 15$ ms e $W = 150$ ms, a chance é 34%. Dobrar a janela para 300 ms baixa para 19%. A fórmula é da aula e dá um **teto**: disputa possível não é empate, porque uma das candidatas ainda pode juntar a maioria.

A medição publicada segue a mesma forma. Com 5 servidores e sem sorteio, a eleição levou mais de 10 segundos por causa dos empates repetidos. Com 5 ms de sorteio, a mediana sem líder foi 287 ms. Com 50 ms, o pior de 1.000 ensaios foi 513 ms [@ongaro2014, p. 15]. Reduzir demais a espera tem o efeito contrário: a líder não consegue avisar que está viva antes de alguém se candidatar.

## Quóruns menores que a maioria: quanto se perde

Alguns bancos permitem R + W menor ou igual a N, para responder mais rápido. Com uma escrita aplicada a exatamente $W$ réplicas sorteadas e uma leitura em $R$ sorteadas, a chance de a leitura não achar a escrita é a de escolher $R$ só entre as $N - W$ que não receberam. Bailis e outros partem dessa conta e a estendem para as últimas $k$ versões, supondo escritas independentes [@bailis2012, p. 779]:

$$ p_k = \left[ \binom{N-W}{R} \Big/ \binom{N}{R} \right]^{k} $$

```python rodar
from math import comb

print("chance de ler uma das k versões mais novas")
for N, R, W in ((3, 1, 1), (3, 1, 2), (3, 2, 2)):
    falha = comb(N - W, R) / comb(N, R)
    print(f"N={N} R={R} W={W}:", {k: round(1 - falha**k, 3) for k in (1, 2, 3, 5, 10)})
```

Com $N=3$ e $R=W=1$, a chance de ver a mais nova é um terço. O modelo é pessimista, porque na prática a escrita continua chegando às outras réplicas depois de confirmada. Por isso os autores também medem em tempo. Em um dos ambientes de produção estudados, 99,9% das leituras ficavam consistentes esperando 45,5 ms com disco giratório e 1,85 ms com SSD [@bailis2012, p. 777]. O atraso dependia da média e também da variância da escrita: uma escrita irregular deixa as réplicas fora de passo por mais tempo. Prever a leitura antiga é assunto da aula de réplica; aqui interessa que "quórum parcial" é uma aposta com probabilidade calculável, e não uma versão fraca de consenso.

# linhas

## Por que a conta usa o tamanho do grupo

A linha 9 do programa compara com `len(visto) // 2`. O teorema por trás dela tem duas metades: a maioria funciona, e nada menor funciona se todos os servidores forem tratados igual.

::: teorema Tamanho mínimo
Seja um grupo de $n$ servidores em que qualquer conjunto de $q$ servidores vale como quórum. Dois quóruns quaisquer se cruzam se, e somente se, $q > n/2$. Com tamanhos diferentes por fase, $q_1$ e $q_2$, quóruns de fases diferentes se cruzam se, e somente se, $q_1 + q_2 > n$.
:::

::: demonstracao
Prove a segunda afirmação; a primeira é o caso $q_1 = q_2$. Se $q_1 + q_2 > n$ e os conjuntos fossem disjuntos, a união teria $q_1 + q_2 > n$ servidores, impossível. Na volta, se $q_1 + q_2 \le n$, pegue $q_1$ servidores e depois $q_2$ entre os $n - q_1 \ge q_2$ que restam. Os dois conjuntos são quóruns válidos e disjuntos.
:::

::: teorema Quantas quedas dá para aguentar
Nenhum registro replicado que use mensagens sem limite de tempo aguenta $f$ quedas com $n \le 2f$ servidores e continua respondendo e lendo sempre a última escrita terminada.
:::

::: demonstracao
Divida os servidores em dois lados, $E$ e $D$, cada um com no máximo $f$. Na primeira execução, $D$ inteiro cai no início. São no máximo $f$ quedas, então uma escrita de "x" precisa terminar só com $E$. Na segunda execução, $E$ inteiro cai antes da escrita, e uma leitura precisa terminar só com $D$, devolvendo o valor inicial. Na terceira, ninguém cai, mas as mensagens entre os lados, e entre cada cliente e o lado oposto, atrasam. A escrita termina falando com $E$, porque para ela tudo se passa como na primeira. Depois a leitura termina falando com $D$, porque para ela tudo se passa como na segunda, e devolve o valor antigo. Uma escrita terminada não foi vista.
:::

Esse é o motivo de "2 servidores com troca automática" ter sido recusado na decisão de arquitetura. Com $n = 2$ e $f = 1$, a conta não fecha para nenhum programa, por mais bem escrito que seja. O argumento de dividir os servidores em lados que não se veem é o mesmo que sustenta o teorema da aula de CAP.

## A prova de segurança, com quóruns diferentes por fase

O protocolo de duas fases mantém uma afirmação verdadeira em todas as rodadas. A demonstração abaixo é escrita pela aula. O resultado com maiorias é de Lamport [@lamport2001, p. 3], e com quóruns diferentes por fase, de Howard, Malkhi e Spiegelman [@howard2017, p. 9].

::: teorema Uma decisão só
Suponha que todo quórum de preparar cruza todo quórum de aceitar, que números de proposta nunca se repetem e que servidores não esquecem o que gravaram. Se $v$ foi decidido com o número $m$, toda proposta com número $n > m$ tem o valor $v$.
:::

::: demonstracao
Por indução em $n$. Suponha que toda proposta com número entre $m$ e $n - 1$ tenha valor $v$. Seja $P$ o quórum que respondeu à preparação de $n$ e $A$ o quórum que aceitou $(m, v)$. Existe $s \in P \cap A$.

O servidor $s$ aceitou $m$ **antes** de prometer a $n$. Se tivesse prometido antes, recusaria $m$, que é menor, e não estaria em $A$.

Logo, ao responder a $n$, $s$ informou uma proposta aceita com número pelo menos $m$ e menor que $n$. Seja $k$ o maior número informado por qualquer servidor de $P$. Então $m \le k < n$. Pela hipótese de indução, ou por ser a própria $m$, a proposta $k$ tem valor $v$. A regra obriga a proposta $n$ a repetir o valor de $k$. Portanto ela tem valor $v$.
:::

Confira onde cada hipótese entrou. O cruzamento deu $s$. A promessa deu a ordem dos dois eventos em $s$. A memória em disco deu a informação de $s$. O número único deu sentido a "a proposta $k$". Duas maiorias de preparação não precisaram se cruzar em lugar nenhum: é essa a folga que o Paxos original não aproveita.

A linha 7 do programa, `visto[servidor] = termo`, é a promessa. Se ela ficar só na memória e o servidor reiniciar, o passo "se tivesse prometido antes, recusaria" deixa de valer. Por isso o primeiro comentário da aula diz que o termo fica em disco.

## De uma decisão a um registro de pagamentos

O protocolo decide um valor. Um banco precisa de uma sequência. A solução é numerar posições e decidir uma por vez: posição 1, posição 2, e assim por diante. Toda cópia aplica as mesmas operações na mesma ordem e chega ao mesmo estado. A primeira fase pode ser feita uma vez só para todas as posições futuras, e a líder passa a gastar uma ida e volta por gravação [@howard2017, p. 4]. É a isso que o "termo" se refere: o período em que uma preparação continua valendo.

Um cuidado escapa a muitos desenhos. Se a líder confirma o pagamento e cai antes de responder, a cliente tenta de novo, e o pagamento é decidido **duas vezes**, em duas posições. O consenso funcionou nas duas. Ongaro e Ousterhout resolvem com um número de série por comando: a máquina de estados lembra o último de cada cliente e devolve a resposta guardada [@ongaro2014, p. 13]. Consenso garante uma ordem única, e não um efeito único por intenção. A intenção precisa de identidade própria.

## O Raft troca a pergunta pela escolha de quem pode ser líder

O Paxos deixa qualquer servidor liderar e o faz perguntar o que perdeu. O Raft pede o contrário: a candidata informa o termo e o índice da última entrada do seu registro, e o servidor nega o voto se o próprio registro for mais atual. Mais atual quer dizer último termo maior ou, com termos iguais, registro mais longo [@ongaro2014, p. 8]. Assim, quem ganha já tem tudo o que foi confirmado, e as entradas só andam em uma direção.

Howard e Mortier reescreveram um Paxos com o vocabulário do Raft para comparar os dois. Concluíram que a diferença está só na eleição: o Raft restringe quem pode ganhar, e o Paxos permite qualquer um, desde que atualize o registro depois [@howard2020, p. 1].

A restrição cria uma armadilha, que responde à segunda previsão. O programa refaz a situação descrita na figura 8 do artigo.

```python rodar
# cada registro é a lista dos termos de suas entradas
registros = {"S1": [1, 2], "S2": [1, 2], "S3": [1, 2], "S4": [1], "S5": [1, 3]}


def eleita(candidata, registros):
    dela = registros[candidata]
    votos = [s for s, r in registros.items() if (dela[-1], len(dela)) >= (r[-1], len(r))]
    return votos, len(votos) > len(registros) // 2


copias = sum(len(r) > 1 and r[1] == 2 for r in registros.values())
print("entrada do termo 2 está em", copias, "de 5 servidores")
print("S5 se candidata:", *eleita("S5", registros))

for s in ("S1", "S2", "S3"):
    registros[s] = registros[s] + [4]
print("S1 confirma uma entrada do termo 4 e cai")
print("S5 se candidata:", *eleita("S5", registros))
```

A entrada do termo 2 está em 3 de 5 servidores e, mesmo assim, S5 pode ganhar e apagá-la. A causa: a cópia para a maioria foi feita por uma líder **posterior** (a S1 do termo 4) sem mudar o termo da entrada, e o critério de voto olha o termo. A regra do Raft é só contar réplicas para entradas do termo atual. As anteriores ficam confirmadas junto, por consequência [@ongaro2014, p. 9].

```svg alt="Cinco linhas, uma por servidor. A entrada do termo 2 aparece em S1, S2 e S3; S5 tem uma entrada do termo 3 na mesma posição. À direita, uma entrada do termo 4 em S1, S2 e S3" legenda="Cada linha é o registro de um servidor e o número é o termo da entrada. Só com as duas primeiras colunas, S5 ainda vence a eleição. Com a coluna tracejada, do termo 4, ele perde."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><g font-size="16" fill="#e6edf3" font-weight="700"><text x="16" y="60">S1</text><text x="16" y="104">S2</text><text x="16" y="148">S3</text><text x="16" y="192">S4</text><text x="16" y="236">S5</text></g><g fill="#222c38"><rect x="56" y="38" width="60" height="34" rx="5"/><rect x="56" y="82" width="60" height="34" rx="5"/><rect x="56" y="126" width="60" height="34" rx="5"/><rect x="56" y="170" width="60" height="34" rx="5"/><rect x="56" y="214" width="60" height="34" rx="5"/></g><g fill="#6aaeff"><rect x="124" y="38" width="60" height="34" rx="5"/><rect x="124" y="82" width="60" height="34" rx="5"/><rect x="124" y="126" width="60" height="34" rx="5"/></g><rect x="124" y="214" width="60" height="34" rx="5" fill="#fb8b8b"/><g fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="7 4"><rect x="192" y="38" width="60" height="34" rx="5"/><rect x="192" y="82" width="60" height="34" rx="5"/><rect x="192" y="126" width="60" height="34" rx="5"/></g><g font-size="17" text-anchor="middle" font-weight="700"><g fill="#a9b7c6"><text x="86" y="61">1</text><text x="86" y="105">1</text><text x="86" y="149">1</text><text x="86" y="193">1</text><text x="86" y="237">1</text></g><g fill="#14181d"><text x="154" y="61">2</text><text x="154" y="105">2</text><text x="154" y="149">2</text><text x="154" y="237">3</text></g><g fill="#34d399"><text x="222" y="61">4</text><text x="222" y="105">4</text><text x="222" y="149">4</text></g></g><text x="268" y="80" font-size="15" fill="#34d399">sem o 4: S5</text><text x="268" y="100" font-size="15" fill="#34d399">ainda vence</text><text x="268" y="226" font-size="15" fill="#fb8b8b">3 &gt; 2, então</text><text x="268" y="246" font-size="15" fill="#fb8b8b">leva o voto</text></svg>
```

O Paxos não tem essa armadilha, porque a líder nova regrava as entradas antigas com o próprio número. É a troca que Ongaro e Ousterhout discutem no mesmo trecho: o termo original preservado facilita raciocinar sobre o registro e cobra uma regra a mais de confirmação.

## A folga vai além das fases

A demonstração usou o cruzamento uma vez só: entre o quórum que preparou $n$ e o que aceitou um número **menor**. Nada foi dito sobre números maiores. Howard explora isso na tese: a preparação da rodada $e$ só precisa cruzar os quóruns de aceitar das rodadas anteriores a $e$, e cada rodada pode ter os seus próprios quóruns [@howard2019, p. 142].

A primeira consequência é curiosa. A menor rodada possível não tem rodada anterior. Logo não precisa de preparação nenhuma, e quem a recebeu pode propor direto e decidir em uma ida e volta [@howard2019, p. 83]. A segunda é de projeto: as exigências crescem com o número da rodada, então dá para fazer o caminho comum barato e o caminho raro caro. A tese apresenta uma variante em que as primeiras rodadas pedem resposta de todos em uma volta só, e as seguintes caem no esquema de maioria em duas [@howard2019, p. 143].

A própria autora evita prometer demais: diz que o algoritmo generalizado não é solução para tudo, e que a troca entre desempenho no caso comum e no caso de falha passa a ser decisão de cada aplicação [@howard2019, p. 143-145]. Para uma arquiteta, essa frase é a parte útil. O tamanho do quórum deixa de ser um dado do produto e vira um parâmetro com dono.

## Sem líder: a ordem só importa entre comandos que se atrapalham

A líder tem três custos conhecidos: concentra trabalho, fica longe de parte das clientes e deixa um buraco quando cai. Moraru, Andersen e Kaminsky atacam os três com o Egalitarian Paxos. Qualquer réplica pode conduzir um comando. Se dois comandos mexem em objetos diferentes, a ordem entre eles não muda o resultado, e o protocolo não gasta mensagem para combiná-la [@moraru2013, p. 1].

O preço aparece no tamanho do quórum. Para confirmar em uma volta, a condutora precisa que respondam $F + \lfloor (F+1)/2 \rfloor$ réplicas, contando ela, em um grupo de $2F+1$ [@moraru2013, p. 3]. Se as respostas divergem sobre quais comandos se atrapalham, há uma segunda volta, com $F+1$.

| Quedas toleradas $F$ | Grupo | Maioria | Volta rápida |
|---|---|---|---|
| 1 | 3 | 2 | 2 |
| 2 | 5 | 3 | 3 |
| 3 | 7 | 4 | 5 |

Até 5 réplicas, a volta rápida custa o mesmo que a maioria. A partir de 7, custa mais. E toda a vantagem depende de os comandos se atrapalharem pouco. Um registro de pagamentos em que quase tudo toca a mesma conta de liquidação perde o benefício; um em que cada pagamento toca contas diferentes o mantém. O protocolo também cobra em complexidade, e a parte das falhas conta o que ela escondeu.

## O registro atômico: por que a leitura precisa escrever

O conserto da primeira passada grava a versão mais nova antes de responder. Agora a prova de que isso produz uma variável **linearizável**, isto é, em que cada operação parece ocorrer em um instante entre o pedido e a resposta [@herlihy1990].

::: teorema Leitura com regravação
Com uma única escritora, versões crescentes, escritas em maioria e leituras que consultam uma maioria, tomam a maior versão e a regravam em uma maioria antes de responder, o registro é linearizável.
:::

::: demonstracao
Ordene as operações pela versão que gravam ou devolvem. Dentro da mesma versão, a escrita vem primeiro e as leituras depois, pela ordem de início. Falta mostrar que essa ordem respeita o tempo real: se a operação $a$ terminou antes de $b$ começar, $a$ não vem depois de $b$.

*Escrita antes de leitura.* A escrita da versão $v$ terminou, então uma maioria tem versão pelo menos $v$, e versões não diminuem. A leitura consulta outra maioria, cruza com a primeira e devolve pelo menos $v$.

*Leitura antes de leitura.* A primeira devolveu $v$ depois de regravá-la em uma maioria. A segunda cruza com essa maioria e devolve pelo menos $v$. Se for igual, a ordem de início resolve.

*Leitura antes de escrita.* A leitura só devolve versão que já tinha começado a ser gravada. A escrita posterior tem versão maior.

*Escrita antes de escrita.* A escritora é uma só e usa versões crescentes.
:::

Tire a regravação e só o segundo caso cai. É exatamente o caso de Ana e Bento. Com várias escritoras, cada uma consulta antes uma maioria para descobrir a maior versão e usa a seguinte, com seu nome como desempate.

Repare no que essa prova **não** usou: eleição, líder, prazo. O registro responde sempre que a maioria está viva, mesmo com a rede sem limite de tempo. Trocar o verbo de "gravar" para "gravar se vazio" põe tudo a perder, e a próxima seção explica por quê.

## Consenso não pode ter garantia de término, e a prova cabe em uma página

Fischer, Lynch e Paterson mostraram que, sem limite de tempo para mensagens e processos, nenhum protocolo determinístico de consenso termina sempre, nem com uma única queda possível e nem com uma rede que entrega tudo exatamente uma vez [@fischer1985, p. 375]. Segue a ideia da prova, com palavras da aula.

Chame de **configuração** o estado de todos os processos mais as mensagens a caminho. Uma configuração é **indecisa** se, a partir dela, ainda se pode chegar a decidir 0 e também a decidir 1. É **comprometida** com 0 ou com 1 se só um dos dois resta.

::: lema Existe um começo indeciso
Todo protocolo que aguenta uma queda tem ao menos uma configuração inicial indecisa.
:::

::: demonstracao
Suponha que não. Liste as configurações iniciais mudando o valor de um processo por vez, de "todos 0" até "todos 1". Pela validade, a primeira é comprometida com 0 e a última com 1. Em algum ponto há duas vizinhas, uma comprometida com 0 e outra com 1, que diferem só no valor de um processo $p$. Tome uma execução em que $p$ está caído desde o início. Ela precisa decidir, e é idêntica nas duas. Então as duas decidem igual, contradição.
:::

::: lema A indecisão pode ser prolongada
A partir de uma configuração indecisa, dado qualquer evento $e$ pendente (a entrega de uma mensagem a um processo $p$), existe uma sequência que termina com $e$ e chega a outra configuração indecisa.
:::

::: demonstracao
Seja $\mathcal{C}$ o conjunto das configurações alcançáveis sem usar $e$. Suponha, por absurdo, que aplicar $e$ a qualquer uma delas dê sempre uma configuração comprometida. Os dois compromissos aparecem, porque a origem é indecisa. Andando passo a passo dentro de $\mathcal{C}$, há duas vizinhas $C_0$ e $C_1$, com $C_1$ obtida de $C_0$ por um evento $e'$, tais que $e$ leva $C_0$ a um compromisso com 0 e $C_1$ a um com 1 (ou o contrário, sem mudar o argumento).

Se $e'$ ocorre em outro processo, $e$ e $e'$ podem trocar de ordem e o resultado é o mesmo. Então de uma configuração comprometida com 0 se chega a uma comprometida com 1, impossível.

Se $e'$ ocorre no mesmo $p$, considere uma execução a partir de $C_0$ em que $p$ não dá passo algum. O protocolo aguenta uma queda, então ela decide, chegando a uma configuração $A$. Os passos dessa execução não envolvem $p$, logo podem ser trocados de ordem com $e$ e com $e'$. De $A$, aplicar $e$ leva a um estado comprometido com 0, e aplicar $e'$ e depois $e$ leva a um comprometido com 1. Então $A$ é indecisa, mas já tinha decidido. Contradição.
:::

::: teorema Impossibilidade
Nenhum protocolo determinístico de consenso, em um sistema sem limite de tempo, garante término se um processo puder cair.
:::

::: demonstracao
Comece na configuração indecisa do primeiro lema. Atenda os processos em fila, sempre escolhendo a mensagem pendente mais antiga do próximo. Pelo segundo lema, cada etapa pode terminar indecisa. Toda mensagem é entregue, ninguém cai, e nada é decidido para sempre.
:::

O centro está no segundo caso do segundo lema. Os outros não sabem se $p$ caiu ou está lento. Se esperam por $p$, podem esperar para sempre. Se não esperam, $p$ pode acordar com a informação que mudava o resultado. É a mesma dúvida da líder isolada.

A saída usada pelos protocolos reais é mudar a hipótese. Dwork, Lynch e Stockmeyer definiram o sistema **parcialmente síncrono**: existem limites de tempo, mas não se sabe quais, ou eles só valem a partir de um momento desconhecido. Nesse modelo há consenso tolerante a falhas [@dwork1988]. O desenho resultante separa duas promessas. **Nunca errar** não depende do tempo. **Responder** depende. O Raft declara isso como exigência: a segurança não pode depender de prazos, e a disponibilidade inevitavelmente depende [@ongaro2014, p. 10].

```svg alt="Uma linha horizontal de tempo com um trecho instável e um trecho estável. A faixa de segurança cobre os dois; a faixa de resposta só cobre o trecho estável" legenda="O tempo corre da esquerda para a direita. A rede se estabiliza em um momento que ninguém conhece de antemão. A barra verde é o que o protocolo garante sempre; a azul, o que só garante depois."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><path d="M20 60 L45 30 L70 72 L95 26 L120 66 L145 34 L170 60 L200 50 H380" fill="none" stroke="#facc15" stroke-width="3"/><text x="20" y="100" font-size="15" fill="#a9b7c6">atrasos sem limite</text><text x="220" y="100" font-size="15" fill="#a9b7c6">atrasos com limite</text><path d="M200 20V206" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 5"/><rect x="20" y="118" width="360" height="36" rx="6" fill="#34d399"/><text x="200" y="142" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">nunca duas decisões</text><rect x="200" y="166" width="180" height="36" rx="6" fill="#6aaeff"/><text x="290" y="190" font-size="17" fill="#14181d" text-anchor="middle" font-weight="700">decide</text><text x="20" y="190" font-size="15" fill="#fb8b8b">pode não responder</text></svg>
```

## Quanto trabalho sobra para a máquina mais ocupada

A **carga** de um sistema de quóruns é a fração das operações que passam pela máquina mais ocupada, escolhendo os quóruns da melhor maneira possível. A **capacidade** é o inverso dela [@naor1998].

::: teorema Limite inferior da carga
Se o menor quórum tem $c$ servidores entre $n$, a carga é pelo menos $\max(1/c,\; c/n)$, que nunca é menor que $1/\sqrt{n}$.
:::

::: demonstracao
Fixe uma maneira de sortear quóruns e chame de $\ell(x)$ a chance de $x$ ser usado. Somando sobre todos os servidores, $\sum_x \ell(x)$ é o tamanho médio do quórum sorteado, no mínimo $c$. Logo algum $\ell(x) \ge c/n$. Agora some só sobre um quórum $S$ de tamanho $c$: $\sum_{x \in S} \ell(x)$ é o tamanho médio do cruzamento com $S$, no mínimo 1, porque todos se cruzam. Logo algum $\ell(x) \ge 1/c$. Se $c \ge \sqrt n$, o primeiro limite dá $1/\sqrt n$; se $c \le \sqrt n$, o segundo dá.
:::

Para maiorias, $c > n/2$, e a carga passa de metade. Daí o teto de $2\alpha$ citado antes. Naor e Wool construíram sistemas com carga da ordem de $1/\sqrt n$ e disponibilidade alta, usando caminhos em uma grade [@naor1998].

Por que quase ninguém usa? Whittaker e outros respondem com experimento: a teoria ignora máquinas diferentes, carga desigual e latência, e sistemas ótimos no papel muitas vezes rendem menos na prática. No estudo de caso deles, escolher o sistema com uma ferramenta deu o dobro da vazão, ou um terço da latência, das maiorias comuns [@whittaker2021, p. 2]. É um estudo de caso com configuração escolhida pelos autores, e não uma média de sistemas em produção.

## Quando o servidor pode mentir

Até aqui servidores param, mas não mentem. Se até $f$ deles podem responder qualquer coisa, um servidor em comum não é suficiente, porque pode ser um dos mentirosos.

Com dados que se verificam sozinhos, por exemplo assinados, é preciso ao menos um servidor **correto** no cruzamento, isto é, $f + 1$ servidores. Com quóruns de tamanho $q$, o cruzamento tem pelo menos $2q - n$. E $q \le n - f$, porque $f$ podem não responder. Juntando: $2(n-f) - n \ge f + 1$, ou seja, $n \ge 3f + 1$. Sem assinatura, os corretos do cruzamento precisam ser mais numerosos que os mentirosos, o cruzamento sobe para $2f + 1$ e o grupo para $n \ge 4f + 1$. A dissertação de Dantas, na UFSC, deduz os dois casos e compara algoritmos dessa família em um mesmo ambiente de avaliação [@dantas2006, p. 19-20].

| Falha tolerada | Cruzamento exigido | Servidores para $f = 1$ |
|---|---|---|
| Parar | 1 | 3 |
| Mentir, com dado assinado | $f + 1$ | 4 |
| Mentir, sem assinatura | $2f + 1$ | 5 |

Para o registro de pagamentos do Banco Alameda, operado por uma equipe só, o modelo de parada é uma escolha, e precisa ser dita. Ela supõe que disco, memória e programa não respondem errado em silêncio. A parte seguinte mostra quando essa suposição quebra.

## Ler sem gravar também custa uma maioria

Uma líder que responde leituras com o que tem na memória pode já ter sido trocada. O Raft exige dois cuidados: confirmar uma entrada vazia no começo do termo, para saber até onde vai o confirmado, e trocar uma rodada de mensagens com a maioria antes de responder [@ongaro2014, p. 13]. A tese de Ongaro detalha a versão que agrupa leituras: a líder anota o índice confirmado, confirma a liderança, espera aplicar até aquele índice e responde [@ongaro2014tese, p. 73].

A alternativa é um prazo: enquanto ele vale, ninguém mais se elege, e a líder lê sozinha. O próprio artigo avisa que isso passa a depender do tempo para estar certo. O que acontece quando um prazo vence na hora errada é o assunto da aula sobre trava distribuída.

# quebre

## A soma R + W > N falha por mais caminhos do que a escrita em andamento

O programa quebrado da aula mostrou um caminho. Há outros quatro, e cada um viola uma hipótese diferente das provas acima.

**O quórum frouxo.** O Dynamo, para continuar aceitando gravações durante falhas, usa os primeiros $N$ servidores **saudáveis** da lista, que podem não ser os $N$ responsáveis pela chave. Um substituto guarda o dado com um bilhete dizendo a quem pertence e o devolve depois [@decandia2007, p. 8]. A gravação teve $W$ confirmações, a leitura teve $R$, a soma passou de $N$, e os conjuntos podem não se cruzar, porque saíram de grupos diferentes. O teorema fala de subconjuntos do **mesmo** conjunto.

**O relógio como juiz.** Quando duas gravações simultâneas sobrevivem, alguém escolhe. O artigo do Dynamo cita a regra "a última vence" como política disponível no próprio banco, ao lado da união feita pela aplicação [@decandia2007, p. 4]. Se "última" sai de um relógio, a gravação de uma máquina atrasada perde, embora confirmada por quórum.

**A gravação que falhou pela metade.** Uma escrita que chegou a 1 de 3 réplicas e devolveu erro não foi desfeita. Uma leitura pode vê-la, a seguinte não, e a regravação de leitura pode ressuscitá-la. Para a cliente, "erro" quer dizer "não sei", como na aula da resposta que nunca chegou.

**A réplica restaurada.** Um servidor que volta de um backup antigo confirmou a versão 9 e agora só conhece a 7. Ele quebra a frase "versões não diminuem", usada na prova do registro.

## Disco que esquece: a hipótese que mais produtos violam

Alagappan e outros examinaram o que sistemas de consenso fazem quando um pedaço do registro se corrompe no disco. A reação mais comum parece segura e não é: o servidor detecta o erro, corta o registro naquele ponto e pede o resto à líder. Se ele fizer isso e em seguida formar maioria com servidores atrasados, uma entrada confirmada some em silêncio. Os autores encontraram essa violação no ZooKeeper e no LogCabin, a implementação de referência do Raft [@alagappan2018].

O raciocínio cabe em uma linha: cortar o registro é esquecer um voto. Os autores separam duas famílias de reação. A que ignora o protocolo conserta o disco com o que o próprio servidor sabe, e perde dado. A que usa o protocolo distingue o que pode ser descartado, por não estar confirmado, do que precisa vir das outras cópias. Eles também separam corrupção de uma gravação interrompida por queda, que é normal, de defeito do disco, que não é. A lição de operação é mais curta. Um servidor que perdeu o disco não é o mesmo membro que volta. Ele deve entrar como membro novo, sem direito a voto até alcançar o grupo.

## Trocar o grupo é o ponto em que até o autor errou

A prova usa quóruns do mesmo grupo. Trocar de 3 para 5 servidores cria dois grupos, e durante a troca cada máquina pode acreditar em um. O artigo do Raft resolve com uma fase de transição que exige maioria nos dois grupos [@ongaro2014, p. 10-11].

A tese propôs algo mais curto: mudar um servidor por vez. O argumento parece fechado. Se dois grupos diferem em um servidor, uma maioria de um e uma maioria do outro sempre se cruzam.

::: demonstracao
Seja $G$ com $n$ servidores e $G' = G \cup \{x\}$ com $n+1$. Uma maioria de $G$ tem pelo menos $\lfloor n/2 \rfloor + 1$ e uma de $G'$, pelo menos $\lfloor (n+1)/2 \rfloor + 1$. A soma é $n + 2$, porque $\lfloor n/2 \rfloor + \lfloor (n+1)/2 \rfloor = n$. As duas vivem dentro de $G'$, que tem $n+1$. Logo se cruzam.
:::

A demonstração está certa, e o algoritmo estava errado. Em 2015, Ongaro publicou um contraexemplo achado por Huanchen Zhang, em um projeto de disciplina com Brandon Amos na Carnegie Mellon. Duas líderes, em termos diferentes, começam cada uma a **sua** mudança a partir do mesmo grupo. Cada mudança difere do original em um servidor, mas uma difere da outra em dois [@ongaro2015].

```python rodar
from itertools import combinations


def maiorias(grupo):
    return [set(m) for m in combinations(sorted(grupo), len(grupo) // 2 + 1)]


def disjuntas(g1, g2):
    return [(a, b) for a in maiorias(g1) for b in maiorias(g2) if not a & b]


base = {1, 2, 3, 4}
mais, menos = base | {5}, base - {1}
print("base e mais um:  ", len(disjuntas(base, mais)), "pares sem cruzamento")
print("base e menos um: ", len(disjuntas(base, menos)), "pares sem cruzamento")
pares = disjuntas(mais, menos)
print("um contra o outro:", len(pares), "pares, por exemplo", *map(sorted, pares[0]))
```

Responde à terceira previsão. O conserto proposto é de uma linha: a líder só começa uma mudança depois de confirmar uma entrada do **próprio** termo. Isso obriga as líderes concorrentes a passarem por uma maioria comum antes. A fase de transição do artigo não tem o problema [@ongaro2015].

O caso ensina mais do que o erro. O lema era verdadeiro. A falha estava na frase não escrita "e só há uma mudança em curso". O mesmo tipo de lacuna voltou anos depois, em outro sistema: a equipe do Confidential Consortium Framework, na Microsoft, achou no próprio protocolo uma eleição que somava votos sobre a **união** dos grupos ativos, e não em cada um [@howard2024, p. 10].

## O protocolo está certo e o sistema cai

**Cloudflare, novembro de 2020.** Um switch com defeito cortou a conversa entre dois dos três servidores de um etcd, e o terceiro continuou falando com ambos. Segundo o relato da empresa, o servidor isolado da líder se candidatava repetidamente, a votação empatava, e o grupo ficou sem gravar até o switch voltar, cerca de seis minutos depois. O estrago maior veio em cadeia: um gerenciador de bancos que dependia do etcd promoveu um banco reserva, e refazer as cópias levou horas. A indisponibilidade parcial durou 6 horas e 33 minutos [@cloudflare2020].

::: debate O que aconteceu na eleição da Cloudflare?
O relato da empresa explica a parada com o modelo do Raft do artigo. **Jensen, Howard e Mortier** reproduziram a mesma falha em um etcd emulado e observaram comportamento diferente do descrito, causado por otimizações do etcd que o modelo não tem. Eles apresentam um modelo mais completo e avaliam que a votação prévia, uma etapa em que a candidata sonda antes de aumentar o termo, poderia ter evitado o incidente [@jensen2021].

A lição é sobre método. Explicar um incidente com o artigo do protocolo, e não com o programa que rodava, leva a uma causa plausível e errada. Quem escreve o relato do próprio incidente deve reproduzir a falha antes de publicar a causa.
:::

```svg alt="Três servidores em triângulo. As ligações de A com B e de B com C funcionam; a de A com C está cortada" legenda="Partição parcial. A linha tracejada é a única ligação cortada. B enxerga todos, e por isso não existem dois lados. A não ouve a líder C e se candidata, embora o grupo inteiro esteja vivo."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><path d="M200 56L80 180" stroke="#34d399" stroke-width="4"/><path d="M200 56L320 180" stroke="#34d399" stroke-width="4"/><path d="M80 180H320" stroke="#fb8b8b" stroke-width="4" stroke-dasharray="10 8"/><circle cx="200" cy="52" r="30" fill="#6aaeff"/><circle cx="80" cy="180" r="30" fill="#facc15"/><circle cx="320" cy="180" r="30" fill="#f472b6"/><g font-size="19" font-weight="700" text-anchor="middle" fill="#14181d"><text x="200" y="59">B</text><text x="80" y="187">A</text><text x="320" y="187">C</text></g><text x="244" y="48" font-size="15" fill="#a9b7c6">fala com todos</text><text x="80" y="230" font-size="15" fill="#facc15" text-anchor="middle">se candidata</text><text x="320" y="230" font-size="15" fill="#f472b6" text-anchor="middle">era a líder</text><text x="200" y="172" font-size="15" fill="#fb8b8b" text-anchor="middle">cortada</text></svg>
```

**GitHub, outubro de 2018.** A ligação entre dois centros de dados caiu por 43 segundos. O orquestrador dos bancos usava Raft e decidiu corretamente: os nós do outro lado formaram quórum e elegeram novas primárias na costa oeste. O problema é que os **dados** eram replicados de forma assíncrona. A costa leste tinha gravações que nunca chegaram à oeste. O serviço ficou degradado por 24 horas e 11 minutos, e uma das bases mais movimentadas tinha 954 gravações a conciliar [@github2018].

Consenso sobre **quem manda** não é consenso sobre **o que foi gravado**. Sempre que um produto diz "usa Raft", pergunte o que passa pelo registro do Raft: os dados, ou só o nome da líder.

## A unidade certa, no lado errado da conta
Nos casos acima, a maioria decidiu e alguém ficou de fora. Vale ouvir quem fica de fora, porque a máquina dessa pessoa está perfeita. A fábrica de vidro, as pessoas e os números desta cena são fictícios.

São três unidades, com um servidor em cada uma. O registro de lotes passa por consenso, e lote sem número não sai do pátio: se um vidro estilhaçar em um carro, é o número que diz quais outros recolher.

**2h14.** O enlace do Litoral, a menor das três, cai. O servidor de lá está ligado e sem defeito, e é um contra dois. Para de confirmar. O forno despeja quatro toneladas por hora, seis lotes, e todo lote sem número vai para a sucata.

**2h31.** Abner, gerente da noite no Litoral, liga para Suzana, que está de plantão. "O servidor daqui funciona. Manda ele seguir sozinho. Eu sei que existe um comando, usaram no ano passado."

Existe. Ele diz a um servidor que o grupo agora tem um membro só. É a regra "conte quem existe, e não quem respondeu", desligada à mão.

### A resposta que acalma e a que é verdade
Suzana tem uma saída tentadora: "o sistema não deixa". A pesquisa até explica a tentação. John Shaw, Eric Wild e Jason Colquitt juntaram 54 amostras sobre o efeito de explicar decisões. Explicar ajuda muito, sobretudo quando a notícia é ruim. E ajuda mais quando toma a forma de **desculpa** ("não dependia de mim") do que de **justificativa** ("dependia, e escolhi assim por este motivo") [@shaw2003]. Lemos o resumo. O estudo mede a reação de quem ouve, e não se a desculpa era verdadeira.

Aqui ela seria falsa, e Abner sabe do comando. Suzana escolhe a frase mais cara: "O comando existe e eu não vou usar sozinha. Se eu rodar, as outras duas continuam numerando, e vocês começam a repetir números. Vou chamar o Heitor agora, com você na linha."

**2h40.** Heitor, o diretor industrial, atende. Os três põem as saídas na mesa:

- **Esperar.** Se o enlace voltar às 5h44, como o fornecedor promete, vão embora 14 toneladas, R\$ 8.680.
- **Forçar.** O forno segue, e 21 lotes nascem com números que as outras unidades também usaram. Desfazer isso leva um dia. Se um deles sair do pátio antes, um recolhimento futuro pode buscar os carros errados.
- **Produzir em quarentena.** O vidro segue para o pátio com etiqueta de papel e ganha número quando a rede voltar. Exige duas pessoas da embalagem, um pátio que lota em quatro horas e letra legível.

Heitor escolhe a terceira. Ela começa às 3h04, com cinco lotes já perdidos. Dos 16 seguintes, dois chegam à manhã com a etiqueta ilegível e são quebrados. O prejuízo fica em R\$ 2.893. Abner perdeu quase cinco toneladas e a noite, e disse que com o comando não teria perdido nenhuma. É verdade, naquela noite.

### Quem segura a chave quando o caso é raro
Katherine Klein e colegas estudaram a chefia em um centro de trauma: 33 entrevistas e cerca de 175 atendimentos observados. Na rotina, quem tem mais experiência recua e deixa a pessoa mais nova conduzir. Quando o caso é **urgente** ou **novo**, retoma o comando, e depois o devolve [@klein2006, p. 12, 13 e 26 do manuscrito]. Os autores ligam isso a uma hierarquia de competência que todos reconhecem [@klein2006, p. 42 do manuscrito]. É um hospital só, com gente presente na mesma sala, e nós trazemos a ideia para uma ligação de madrugada.

Dela sai um combinado que faltava. Religar um serviço é rotina, e Suzana faz sozinha. Mudar a conta da maioria é raro e difícil de desfazer: pede duas pessoas, uma delas com autoridade sobre as três unidades, e um telefone que alguém atende.

E o próximo corte? Cada unidade recebe, por turno, um bloco de 60 números reservado pelo consenso enquanto a rede está boa. O Litoral aguenta dez horas sozinho, sem repetir nenhum. O preço são buracos na sequência, que a auditoria não queria e passou a aceitar com uma linha de explicação por turno.

::: exercicio São 2h31 e o telefone tocou
Você está de plantão. A filial isolada de uma rede de laboratórios pede que você force o servidor dela, para continuar numerando amostras. Escreva o que diz, em até seis frases.
:::
::: solucao
Uma versão: "Entendi: as amostras estão chegando e vocês não conseguem numerar. O comando para forçar existe, e eu não vou usar agora, porque a matriz continua numerando e duas pessoas poderiam ficar com o mesmo código. Enquanto isso, recebam com etiqueta provisória, nome e hora, e não descartem nada. Estou chamando a diretora técnica na linha, porque essa troca não é só minha. Quantas amostras vocês aguentam guardar, e até que horas? Ligo de volta em quinze minutos, com ou sem novidade."

**Correção, de 0 a 5.** Admite que o comando existe (1). Diz o dano de forçar em termos de quem usa, e não de protocolo (1). Oferece algo que a filial pode fazer já (1). Chama quem tem autoridade sobre os dois lados (1). Pergunta pelo limite do outro e marca a volta (1). "O sistema não deixa" perde os dois primeiros pontos.
:::

**Um degrau acima.** Uma principal anota que o desenho dizia "tolera a queda de uma unidade" e ninguém perguntou **o que a unidade caída faz enquanto isso**. Heitor, como diretor, ouviu de Suzana por que ela hesitou nove minutos antes de ligar: da última vez, ele tinha reclamado de ser acordado. Esses minutos custaram um lote. Reclamar do telefonema também é uma decisão de arquitetura.

## O que os estudos de falhas dizem, e o que não dizem

Alquraan e outros analisaram 136 falhas causadas por partição de rede em 25 sistemas. Das estudadas, 80% tiveram efeito catastrófico, como perda de dado, e 90% foram silenciosas. A eleição de líder foi o mecanismo mais afetado, com 40%, e o defeito mais comum foi haver duas líderes ao mesmo tempo. Isolar um único servidor reproduzia 88% dos casos [@alquraan2018].

Um segundo estudo do mesmo grupo olhou só partições parciais, como a da Cloudflare: 51 falhas em 12 sistemas. As técnicas em uso ou remendavam um mecanismo específico ou desligavam o grupo todo, mesmo havendo caminho alternativo na rede [@alfatafta2020].

::: limite Como ler essas porcentagens
A amostra é de falhas relatadas, 88 delas em sistemas públicos de registro, 16 de relatórios Jepsen e 32 achadas pela ferramenta dos próprios autores [@alquraan2018, p. 53]. Falha sem efeito visível raramente vira relato. Então "80% são catastróficas" descreve as falhas **relatadas**, e não a chance de uma partição virar catástrofe. Os autores listam a representatividade como limite. O que o dado sustenta bem é o conselho de teste: isolar um servidor por vez, em um grupo de três, encontra muito.
:::

## Provar o algoritmo não prova o programa

O Egalitarian Paxos, publicado em 2013 com especificação formal e código, tinha um erro nos dois. Sutra mostrou que o protocolo usava uma variável onde precisava de duas para acompanhar rodadas, e que réplicas podiam divergir [@sutra2019, p. 1]. A especificação existia, e o erro também.

O próprio Raft foi publicado com uma propriedade demonstrada por máquina e o restante por argumento informal, e o artigo diz isso com clareza [@ongaro2014, p. 14]. A mudança de grupo com defeito foi publicada na tese, no mesmo ano.

Dá para tirar uma escala de confiança, que é leitura da aula. Um protocolo publicado e provado vale mais que um inventado. Uma implementação usada por muita gente e testada com falhas injetadas vale mais que uma nova. E nenhuma das duas dispensa o teste de falha no seu arranjo. O Jepsen avaliou o etcd 3.4.3 e concluiu que as operações de chave e valor pareciam estritamente serializáveis. Anos antes, a versão 0.4.1 permitia leitura antiga por padrão, por causa de uma otimização que lia da líder sem confirmar a liderança [@kingsbury2020]. O artigo do Raft já pedia essa confirmação.

## O estudo de compreensão do Raft tem limites que ele mesmo declara

O argumento "Raft é mais compreensível" se apoia no experimento com 43 estudantes. Quatro limites pesam. As aulas foram gravadas pela própria equipe do Raft. A prova mede perguntas no papel, logo após um vídeo. As pessoas podiam conhecer a hipótese, o que os autores reconhecem para as respostas de opinião. E o modelo estatístico que estima 12,5 pontos de vantagem não coincide com os 4,9 observados, diferença que eles atribuem à experiência prévia com Paxos [@ongaro2014, p. 14].

Um parecerista, citado na tese, queria outra medida: pedir que estudantes implementassem os dois e comparar tempo, tamanho e acerto [@ongaro2014tese, p. 108]. Howard e Mortier, depois de reescrever o Paxos no estilo do Raft, supõem que boa parte da clareza vem da apresentação do artigo, e não do algoritmo [@howard2020, p. 1]. É uma conjectura informada, sem experimento próprio.

# agora

Os exercícios vão de uma conta a uma questão que caberia em uma prova de qualificação. Escreva a resposta antes de abrir a solução.

::: exercicio Ler a configuração
Um banco usa $N = 5$, $W = 3$ e $R = 2$. A equipe afirma: "toda leitura vê a última escrita, e aguentamos 2 quedas". Verifique as duas partes.
:::

::: solucao
A soma é 5, igual a $N$. Logo existem uma escrita em $\{1,2,3\}$ e uma leitura em $\{4,5\}$ sem cruzamento, e a primeira parte é falsa. Com 2 quedas restam 3 servidores, suficientes para $W = 3$ e para $R = 2$, então a segunda é verdadeira. Para a primeira valer, use $R = 3$. As 2 quedas continuam cobertas. O custo é esperar a terceira resposta mais rápida em vez da segunda. E mesmo assim "última escrita" quer dizer a última **terminada**.
:::

::: exercicio Quatro servidores já comprados
A empresa tem 4 servidores e não terá o quinto neste ano. Com um protocolo de duas fases de quóruns flexíveis, quais pares (preparar, aceitar) são seguros? Quantas quedas cada par aguenta com líder estável e durante uma troca de líder?
:::

::: solucao
Seguro é ter soma maior que 4. Os pares mínimos são (4,1), (3,2), (2,3) e (1,4). Com líder estável, só importa aceitar: (4,1) aguenta 3 quedas, (3,2) aguenta 2, (2,3) aguenta 1 e (1,4) nenhuma. Durante a troca é preciso completar as duas fases, então manda a maior: 0, 1, 1 e 0.

O par (3,2) domina o (3,3) da maioria comum: a mesma tolerância na troca e uma queda a mais com líder estável. Howard e outros apontam esse ganho para todo grupo par [@howard2017, p. 6]. A condição é que o produto permita configurar as duas fases em separado. Mudar um número no arquivo de um produto que não foi feito para isso quebra a segurança.
:::

::: exercicio A eleição que não ajuda
Prove que, no Raft, dois servidores não podem ser eleitos no mesmo termo. Depois explique por que essa prova não impede que uma leitura feita na líder devolva um valor antigo.
:::

::: solucao
Cada servidor dá no máximo um voto por termo e guarda o voto em disco. Duas eleitas no termo $t$ teriam cada uma a maioria, e as maiorias teriam um servidor em comum, que teria votado duas vezes em $t$. Contradição.

A prova fala de um termo. Uma leitura antiga envolve dois. A líder do termo 1, isolada, responde com sua memória enquanto a do termo 2 já confirmou outra gravação. Cada uma é única no próprio termo. Para impedir, a líder precisa confirmar com a maioria que o seu termo ainda é o maior, ou contar com um prazo.
:::

::: exercicio Dimensionar o sorteio da eleição
Um grupo de 5 servidores tem mensagens de voto que chegam em até 20 ms. A equipe quer que a chance de disputa possível na primeira tentativa fique abaixo de 10%. Qual a janela mínima de sorteio? O que se perde com ela?
:::

::: solucao
Quatro seguidores disputam. Exija $1 - (1 - 20/W)^4 \le 0{,}1$, ou seja, $1 - 20/W \ge 0{,}9^{1/4}$.

```python rodar
L, seguidores, alvo = 20, 4, 0.10
janela = L / (1 - (1 - alvo) ** (1 / seguidores))
print(f"janela mínima: {janela:.0f} ms")
print(f"espera média até a primeira candidatura: {janela / (seguidores + 1):.0f} ms além do mínimo")
```

A segunda linha usa a média do menor de $s$ pontos uniformes, $W/(s+1)$. A janela grande aumenta o tempo sem líder em toda troca, para evitar uma disputa que muitas vezes se resolveria sozinha. Como a fórmula é um teto, o alvo de 10% é mais severo do que parece. Meça antes de adotar.
:::

::: exercicio Grupos que nenhuma votação descreve
Em 7 servidores, considere os 7 trios $\{1,2,3\}, \{1,4,5\}, \{1,6,7\}, \{2,4,6\}, \{2,5,7\}, \{3,4,7\}, \{3,5,6\}$. (a) Mostre que é um sistema de quóruns. (b) Mostre que nenhuma distribuição de votos dá a cada trio mais da metade dos votos. (c) Compare com a maioria de 7 em tamanho, carga e quedas toleradas.
:::

::: solucao
```python rodar
from itertools import combinations

trios = [{1, 2, 3}, {1, 4, 5}, {1, 6, 7}, {2, 4, 6}, {2, 5, 7}, {3, 4, 7}, {3, 5, 6}]
print("todos se cruzam:", all(a & b for a, b in combinations(trios, 2)))
print("trios por servidor:", [sum(s in t for t in trios) for s in range(1, 8)])


def aguenta(quoruns, n):
    for quedas in range(1, n + 1):
        for fora in combinations(range(1, n + 1), quedas):
            if not any(q.isdisjoint(fora) for q in quoruns):
                return quedas - 1


maiorias = [set(m) for m in combinations(range(1, 8), 4)]
print("quedas que aguenta: trios", aguenta(trios, 7), "| maioria", aguenta(maiorias, 7))
```

(b) Seja $w_s$ o peso de $s$ e $T$ a soma. Se cada trio tivesse mais de $T/2$, a soma dos 7 trios passaria de $7T/2$. Mas cada servidor está em 3 trios, então essa soma é exatamente $3T$. Como $3 < 3{,}5$, é impossível.

(c) O quórum cai de 4 para 3. Sorteando os trios por igual, a carga é $3/7 \approx 0{,}43$ contra $4/7 \approx 0{,}57$, e a capacidade passa de 1,75 para 2,33. Em troca, aguenta quaisquer 2 quedas em vez de 3: derrubar um trio inteiro bloqueia todos. Este é um exemplo concreto do resultado de Garcia-Molina e Barbara de que grupos e votos não são equivalentes [@garciamolina1985].
:::

::: exercicio Questão de qualificação
Um sistema tem $n = 2f + 1$ servidores que podem parar, em uma rede sem limite de tempo. Ele oferece o registro com regravação, linearizável. Um colega propõe construir sobre ele a operação "grave se vazio", correta, que sempre termina, para dois processos, com até $f$ quedas de servidores e uma queda de processo. Mostre que é impossível. Depois diga o que muda se cada processo puder sortear.
:::

::: solucao
Suponha que exista. Use-a para resolver consenso entre os dois processos. Cada um grava sua proposta em um registro próprio, chama "grave se vazio" com o próprio nome e lê o vencedor. Quem ganhou decide a própria proposta; quem perdeu lê a proposta da vencedora, que já foi gravada antes da chamada. O acordo vale porque só uma chamada vence, a validade porque se decide uma proposta feita, e o término porque todas as operações terminam.

O sistema inteiro, com servidores e processos, é então um protocolo determinístico, sem limite de tempo, que resolve consenso e aguenta a queda de um processo. Isso contradiz o teorema da impossibilidade [@fischer1985]. Um detalhe a cuidar: o teorema supõe que todos os participantes têm proposta. Dê aos servidores propostas que ninguém usa e faça-os decidir ao receber a decisão. Para a prova de impossibilidade, é suficiente exigir que **algum** processo decida.

Com sorteio, a hipótese "determinístico" cai. O teorema não se aplica, e passa a ser possível terminar com probabilidade 1, sem prazo fixo. A segurança continua absoluta. É a mesma separação da figura das duas barras: nunca errar não depende de sorte, responder sim. O sorteio do Raft é parente próximo, embora ele também conte com a rede se comportar.
:::

## Roteiro de pesquisa: a otimização mudou o modelo?

Um estudo pequeno, que uma pessoa faz em quatro a seis semanas em um computador só.

- **Pergunta.** Em uma partição parcial de um grupo de três, por quanto tempo o etcd fica sem confirmar gravações, com e sem votação prévia?
- **Por que vale.** Jensen e outros mostraram que o comportamento real difere do modelo do artigo [@jensen2021], e a versão do produto mudou desde então.
- **Método.** Três processos locais, regras de rede que cortam uma ligação por vez, uma cliente gravando em ritmo fixo. Fatores: votação prévia ligada ou não, qual ligação é cortada, duração do corte. Trinta repetições por combinação, em ordem sorteada.
- **Medida.** Maior intervalo entre duas gravações confirmadas e número de trocas de termo.
- **Ameaças.** Uma máquina só não tem o atraso de disco nem a variação de uma rede real. O corte por regra de rede é limpo, e o da Cloudflare foi de um equipamento que descartava parte do tráfego.
- **O que publicar.** O roteiro e os dados brutos, inclusive se não houver diferença.

# lembrar

## O que ficou de pé depois de tudo

Cinco frases resumem o que foi demonstrado nesta aula, com a hipótese de cada uma.

1. Quóruns de fases diferentes precisam se cruzar. Os da mesma fase, não. *Hipótese: o grupo é o mesmo.*
2. Quem chega com número maior adota o valor aceito anterior. *Hipótese: os servidores lembram.*
3. Um registro linearizável sai de maiorias e regravação, sem líder e sem prazo. *Hipótese: a maioria está viva.*
4. Escolher um vencedor não sai disso. Precisa de tempo, sorte ou uma peça mais forte.
5. Nunca errar e sempre responder são promessas diferentes, e só a primeira é incondicional.

## Onde a pesquisa está agora

A teoria de quóruns é madura. O que está em movimento é a distância entre ela e os produtos.

::: aberto Leituras rápidas sem perder disponibilidade
**O problema.** Confirmar a liderança a cada leitura custa uma rodada de mensagens. O prazo de liderança evita o custo e cria outro: depois de uma queda, a líder nova espera o prazo da antiga vencer.

**O estado.** Davis e outros, da MongoDB, afirmam que as descrições anteriores de prazo para o Raft são vagas e que implementações conhecidas têm erros abertos. Propõem usar o próprio registro como prazo. Em um teste deles, a líder nova pôde responder 99% das leituras na hora [@davis2025, p. 1]. O artigo está aceito para uma conferência de 2026.

**Por que importa.** O mesmo artigo dá uma rara medida de escala: cerca de 200 mil grupos em um serviço público de banco, metade com ao menos uma eleição por semana, e metade dessas eleições sem planejamento [@davis2025, p. 1]. Troca de líder é rotina.

**Como investigar.** Reproduzir com outra carga, sobretudo com chaves muito disputadas, já que o ganho depende de quais chaves foram tocadas pouco antes da queda. A ameaça central é o relógio: parte do ganho exige relógios com erro conhecido. **O que mudaria a conclusão:** mostrar que, com erro de relógio realista fora dos grandes provedores, a fração de leituras liberadas cai muito.
:::

::: aberto Manter prova e programa juntos
**O problema.** Protocolos provados viram programas modificados. O texto do Confidential Consortium Framework conta que as mudanças sobre o Raft, somadas, resultaram em um algoritmo sem prova.

**O estado.** A equipe ligou a especificação ao código por meio de registros de execução, conferidos a cada mudança, e achou seis erros antes de chegarem à produção [@howard2024, p. 1]. O método confere as execuções que aconteceram, e não todas as possíveis.

**Como investigar.** Pegar um projeto aberto com erros de consenso já corrigidos, reintroduzir cada um e medir quantos a conferência de registros acha, por hora de trabalho, contra teste com falhas injetadas. **Ameaça:** erros já conhecidos podem ser mais fáceis de achar que os desconhecidos. **O que mudaria a conclusão:** um método achar uma classe de erro que o outro nunca acha, em mais de um projeto.
:::

::: aberto Partição parcial sem desligar o grupo
**O problema.** Os limites conhecidos falam de lados separados. Em uma partição parcial há caminho entre todos, passando por um terceiro.

**O estado.** Alfatafta e outros propõem uma camada que desvia o tráfego por esse caminho, e testaram com seis sistemas [@alfatafta2020, p. 351]. Jensen e outros apontam para ajustes no próprio protocolo [@jensen2021].

**Como investigar.** Comparar as duas saídas no mesmo grupo, medindo tempo sem gravar e a sobrecarga no servidor que vira ponte. **Ameaça:** poucos dados públicos dizem com que frequência partições parciais acontecem. **O que mudaria a conclusão:** um levantamento mostrando que são raras o bastante para não justificar uma camada a mais.
:::

## Perguntas para a próxima reunião de arquitetura

Use com qualquer produto que diga ter "alta disponibilidade com consenso".

1. O que passa pelo registro de consenso: os dados, ou só o nome da líder?
2. A leitura padrão confirma a liderança? Se usa prazo, qual erro de relógio ele tolera?
3. O que acontece com um membro que volta com o disco vazio?
4. Como o grupo troca de tamanho, e duas trocas podem estar em curso?
5. Alguém já cortou **uma** ligação entre dois servidores e mediu quanto tempo o grupo ficou sem gravar?

A quinta é a que menos equipes respondem, e o estudo de Alquraan sugere que é a mais barata de descobrir antes do incidente.
