# ideia
## Três autores, três motivos para a mesma linha
A palavra *agregado* costuma ser ensinada como "um grupo de objetos com um chefe". É pouco. Quem deu forma à ideia tinha problemas diferentes em mente, e cada problema puxa a fronteira para um lado.

Eric Evans parte da dificuldade de manter coerentes objetos ligados entre si. Ele pede uma raiz, regras definidas para o conjunto e uma decisão forte: a mesma fronteira governa as transações *e* a distribuição entre máquinas. Dentro dela, as regras valem na hora; através dela, as mudanças seguem de forma assíncrona [@evans2015, p. 16].

Vaughn Vernon aperta a definição. Para ele, agregado é sinônimo de fronteira de consistência transacional, e o desenho não deve ser guiado pela vontade de navegar por objetos ligados [@vernon2011a, p. 3-4]. Um agregado que não protege nenhuma regra perde o motivo de existir.

Pat Helland chega de outro lugar: sistemas que crescem sem limite previsível. Ele chama de *entidade* um conjunto de dados com uma chave única, que mora inteiro em um só escopo de serialização. O programa só pode contar com uma transação dentro de uma entidade, porque duas delas podem estar em máquinas diferentes amanhã [@helland2007, p. 134-136].

| Autor | O que define a fronteira | O que ele quer evitar |
|---|---|---|
| Evans | as regras do modelo | objetos surpreendidos por mudanças em suas partes |
| Vernon | as regras que precisam valer no mesmo instante | conflitos entre pessoas que não disputam nada |
| Helland | o que cabe sempre em uma máquina | programa que quebra quando os dados são repartidos |

Os três coincidem no caso comum e divergem na borda. Pense em um pedido com 50 mil itens e um limite de valor. Para Vernon, a regra do limite manda deixar tudo junto. Helland não impõe tamanho, desde que caiba em um escopo. Quem opera o sistema vai reclamar do tempo para carregar os 50 mil itens. A pergunta útil deixa de ser "qual é o agregado certo?" e passa a ser "qual regra estou protegendo, e quanto pago por isso?".

## Uma definição que dá para conferir
Para discutir sem depender de gosto, vale escrever a ideia com precisão. A formulação abaixo é da aula; ela junta as três leituras.

::: definicao Agregado
Seja $S$ o conjunto dos dados do sistema, dividido em partes disjuntas $A_1, \dots, A_n$. Uma **invariante** é uma condição sobre os dados que precisa ser verdadeira depois de toda transação confirmada. O **alcance** de uma invariante é o menor conjunto de dados que é preciso ler para saber se ela vale. A divisão é uma **divisão em agregados** para um conjunto de invariantes quando:

1. o alcance de cada invariante cabe em uma única parte;
2. cada transação altera no máximo uma parte;
3. cada parte tem uma identidade e uma raiz, por onde passa toda alteração.
:::

A condição 1 é a que se esquece. Ela diz que o agregado não é descoberto olhando os substantivos ("a viagem *tem* assentos"), e sim olhando o que cada regra precisa ler. A lotação precisa de todas as reservas de uma viagem, e por isso as reservas ficam com a viagem. O telefone da motorista não entra em regra nenhuma da viagem, e pode morar longe.

```svg alt="Duas caixas. V1 e V2 são viagens, e a regra da lotação cabe inteira dentro de V1. Uma linha vermelha tracejada liga V1 a V2: é a regra de que ninguém pode estar em duas viagens no mesmo horário, e ela atravessa as duas fronteiras" legenda="Cada moldura é um agregado. A regra verde lê dados de uma moldura só. A vermelha lê de duas, e nenhuma das raízes consegue garanti-la sozinha."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="16" y="16" width="162" height="140" rx="12" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="97" y="40" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Viagem V1</text><rect x="36" y="54" width="34" height="30" rx="6" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="80" y="54" width="34" height="30" rx="6" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="124" y="54" width="34" height="30" rx="6" fill="none" stroke="#6aaeff" stroke-width="2"/><rect x="28" y="98" width="138" height="46" rx="8" fill="none" stroke="#34d399" stroke-width="2"/><text x="97" y="117" font-size="15" fill="#34d399" text-anchor="middle">lotação</text><text x="97" y="136" font-size="15" fill="#34d399" text-anchor="middle">cabe aqui</text><rect x="222" y="16" width="162" height="140" rx="12" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="303" y="40" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Viagem V2</text><rect x="242" y="54" width="34" height="30" rx="6" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="286" y="54" width="34" height="30" rx="6" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="330" y="54" width="34" height="30" rx="6" fill="none" stroke="#6aaeff" stroke-width="2"/><rect x="234" y="98" width="138" height="46" rx="8" fill="none" stroke="#34d399" stroke-width="2"/><text x="303" y="117" font-size="15" fill="#34d399" text-anchor="middle">lotação</text><text x="303" y="136" font-size="15" fill="#34d399" text-anchor="middle">cabe aqui</text><path d="M97 160V196H303V160" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="3s" repeatCount="indefinite" path="M97 160V196H303V160"/></circle><text x="200" y="221" font-size="15" fill="#fb8b8b" text-anchor="middle">ninguém em duas viagens</text><text x="200" y="241" font-size="15" fill="#fb8b8b" text-anchor="middle">no mesmo horário</text><text x="200" y="261" font-size="15" fill="#a9b7c6" text-anchor="middle">quem garante?</text></svg>
```

## Identidade é uma decisão, e vem de antes do DDD
A separação entre entidade e valor é mais antiga que os padrões de projeto. Em 1982, Bruce MacLennan descreveu valores como abstrações fora do tempo, para as quais atualizar, compartilhar e criar cópias não têm sentido, e objetos como coisas que existem no tempo e podem ser criadas, copiadas, compartilhadas e alteradas [@maclennan1982]. Em 1986, Setrag Khoshafian e George Copeland trataram a identidade como a propriedade que distingue um objeto de todos os outros, e defenderam um identificador próprio, separado dos dados, tanto em linguagens quanto em bancos [@khoshafian1986].

Evans traz a pergunta para o negócio: é o modelo que precisa dizer o que significa ser a mesma coisa [@evans2015, p. 11]. Isso tem uma consequência que passa despercebida. **A mesma coisa do mundo pode ser valor em um contexto e entidade em outro.** Martin Fowler dá o exemplo do endereço: para quase todo sistema é um texto com igualdade por conteúdo; para um sistema de mapas, pode ser um objeto com identidade e ligações próprias [@fowlervalor]. Quem pergunta "endereço é entidade?" sem dizer *para quem* não tem como receber resposta.

O exemplo curto da aula declarou V1 igual a V1 mesmo com lotação diferente. Leia essa igualdade com cuidado: ela diz que as duas cópias falam da *mesma viagem*. Não diz que as cópias estão igualmente atualizadas. Confundir as duas leituras faz um teste automático passar quando a lotação está errada. Em testes, compare também os campos que importam.

## O que a raiz protege por dentro
Existe um segundo problema, que nada tem a ver com banco de dados: a referência que escapa. Se alguém guarda um atalho para uma parte interna, pode alterá-la sem que a raiz saiba. David Clarke, John Potter e James Noble descreveram esse defeito em 1998, com o nome de *aliasing*: o estado de um objeto composto muda por um caminho que ele desconhece. Eles propuseram tipos que registram quem é o dono de cada objeto e limitam quem pode enxergá-lo [@clarke1998].

Mike Barnett e colegas foram atrás de quando uma regra sobre um objeto *e suas partes* pode ser considerada verdadeira. A resposta deles tem dois ingredientes. A parte precisa ter um único dono enquanto a regra vale. E o objeto precisa declarar quando está "aberto", com a regra suspensa, e quando está "fechado" [@barnett2004, p. 34-36]. A raiz do agregado é a versão artesanal disso. Em Python, em Java ou em C#, nenhum compilador confere: a proteção depende de a equipe não devolver a coleção interna, como a parte "Quebre" mostra.

## Vizinhos que confundem
- **Contexto delimitado** separa *modelos*: onde a palavra "viagem" tem um só sentido. Um contexto contém muitos agregados. Veja [aula:contexto2].
- **Módulo** separa *código*. Dois agregados podem morar no mesmo módulo. Veja [aula:ocultar].
- **Tabela** separa *armazenamento*. Um agregado pode ocupar três tabelas, e o limite dele continua sendo a transação.
- **Consulta para a tela** não é agregado. Uma tela junta dados de dez agregados sem alterar nenhum, e tem aula própria: [aula:lerescrita].
- **Serviço de domínio** é o lugar da conta que precisa ler vários agregados. Khononov o recomenda para isso e avisa que ele não é licença para gravar em mais de um por transação [@khononov2021, p. 92-93]. A aula acrescenta um cuidado: se a decisão depende de um agregado *lido* cuja versão ninguém confere, ela cai na escrita torta que você verá em "Linha a linha".

# imagine
A van acerta em duas coisas. A motorista confere a lista inteira antes de responder, porque a lotação é uma regra sobre o conjunto. E cada van tem seu caderno, de modo que o movimento de uma não atrasa a outra.

Ela engana em uma terceira. Na van existe *uma* motorista, e ela atende uma pessoa por vez. Em um sistema, a "motorista" é um pedaço de código que roda em várias cópias ao mesmo tempo. Duas cópias leem o caderno no mesmo instante, as duas veem um lugar livre, e as duas dizem sim. A raiz organiza *por onde* se passa. Quem garante *um de cada vez* é outra peça: a versão conferida na gravação, uma trava, ou uma fila por agregado.

A analogia também esconde a pessoa que reservou nas duas vans. Nenhuma motorista está errada, e a regra foi violada mesmo assim. Boa parte do texto a seguir trata desse caso.

# preveja
## O palpite de que a conferência no código resolve
Quem lê o método `reservar` costuma prever que a lotação nunca será ultrapassada: a conferência está ali, uma linha antes da gravação. O palpite vale para uma cópia do programa. Com duas, cada uma faz dois passos, ler e gravar, e os passos podem se misturar. São só seis ordens possíveis, então dá para testar todas. Há um lugar, e duas pessoas, A e B. A primeira letra de cada uma é a leitura; a segunda, a gravação.

```python rodar
from itertools import combinations


def executar(ordem, confere_versao):
    ocupados, versao = [], 1
    lido, resultado = {}, {}
    for quem in ordem:
        if quem not in lido:
            lido[quem] = (versao, len(ocupados))
        else:
            versao_lida, quantos = lido[quem]
            pode = quantos < 1 and (not confere_versao or versao_lida == versao)
            if pode:
                ocupados.append(quem)
                versao += 1
            resultado[quem] = pode
    return len(ocupados)


ordens = []
for lugares in combinations(range(4), 2):
    ordens.append("".join("A" if i in lugares else "B" for i in range(4)))
for confere in [False, True]:
    print("com versão:" if confere else "sem versão:")
    print("  ", {o: executar(o, confere) for o in ordens})
```

Sem a versão, quatro das seis ordens vendem o lugar duas vezes. Só escapam as duas em que uma pessoa termina antes de a outra começar, que são exatamente as que aparecem quando você testa sozinha na sua máquina. Com a versão, as seis dão certo. O mecanismo é o assunto de [aula:corrida]; aqui interessa que o agregado diz *qual* versão conferir.

## O que se mediu em programas de verdade
Peter Bailis e colegas examinaram 67 aplicações abertas escritas em Ruby on Rails, um ambiente que incentiva escrever as regras no código, e não no banco. Encontraram em média 1,80 validação e 3,19 associações por modelo, contra 0,13 transação [@bailis2015feral, p. 4]. Depois perguntaram quais dessas regras resistem a duas cópias rodando juntas. Quando só há inclusões, 86,9% dos usos de validações prontas resistem. Com exclusões, 36,6% [@bailis2015feral, p. 6].

As que não resistem têm algo em comum: *precisam olhar outros registros*. "O nome não pode ser vazio" olha para um registro e está segura. "O nome não pode se repetir" olha para todos. Em um teste de esforço, com 64 pedidos simultâneos para a mesma chave, a validação reduziu as duplicatas de 6.300 para menos de 700. Só o índice único no banco levou a zero [@bailis2015feral, p. 8].

O estudo olhou programas abertos e um único ambiente, e os próprios autores avisam que sistemas comerciais grandes podem se comportar de outro jeito [@bailis2015feral, p. 4]. O raciocínio sobre as regras não depende da amostra: é lógica, e a parte "Linha a linha" o demonstra.

## O palpite sobre igualdade
Outro erro comum aparece quando a entidade vai parar em um conjunto ou vira chave de dicionário. O programa testa três classes: um valor congelado, uma entidade comparada pelo código e uma classe mutável comparada por todos os campos.

```python rodar
from dataclasses import dataclass


@dataclass
class PorTudo:
    codigo: str
    lugares: int


@dataclass(frozen=True)
class Valor:
    fila: int
    letra: str


class PorCodigo:
    def __init__(self, codigo, lugares):
        self.codigo, self.lugares = codigo, lugares

    def __eq__(self, outra):
        return isinstance(outra, PorCodigo) and self.codigo == outra.codigo

    def __hash__(self):
        return hash(self.codigo)


print("valor em conjunto:", len({Valor(1, "A"), Valor(1, "A")}))
v = PorCodigo("V1", 2)
grupo = {v}
v.lugares = 40
print("entidade ainda achada:", v in grupo)
try:
    {PorTudo("V1", 2)}
except TypeError as erro:
    print("comparada por tudo:", erro)
```

A terceira nem entra no conjunto. Python retira o `hash` de uma classe de dados mutável que define igualdade, porque um objeto cuja chave muda ficaria perdido lá dentro. O erro é uma dica de modelagem: ou a coisa é um valor e deveria ser imutável, ou é uma entidade e deveria ser comparada só pela identidade, que não muda.

# rodar
## Quantas gravações vão se atropelar
O tamanho do agregado tem um preço que se calcula antes de escrever o sistema. Suponha que os pedidos cheguem de modo independente, $\lambda$ por segundo, e se espalhem por igual entre $m$ agregados. Cada um leva $d$ segundos entre ler e gravar. Um pedido corre risco quando outro, no mesmo agregado, começou menos de $d$ segundos antes. A cada agregado chegam $\lambda/m$ pedidos por segundo, e a chance de haver ao menos um nesse intervalo é

$$ P = 1 - e^{-\lambda d / m} $$

É um teto para as recusas, porque o outro pedido pode, ele mesmo, ter sido recusado e não ter mudado a versão. O programa compara a fórmula com uma simulação. São 20 reservas por segundo, com um quarto de segundo entre ler e gravar.

```python rodar
import math
import random


def simular(por_segundo, janela, partes, segundos=4000):
    sorteio = random.Random(11)
    t, total, perdidos = 0.0, 0, 0
    fim_da_ultima = [-1.0] * partes
    while t < segundos:
        t += sorteio.expovariate(por_segundo)
        qual = sorteio.randrange(partes)
        total += 1
        perdidos += t - fim_da_ultima[qual] < janela
        fim_da_ultima[qual] = t
    return perdidos / total


print("agregados  simulado  fórmula")
for partes in [1, 10, 100, 1000]:
    conta = 1 - math.exp(-20 * 0.25 / partes)
    print(f"{partes:9}  {simular(20, 0.25, partes):8.2%}  {conta:7.2%}")
```

Com a frota inteira em um agregado, praticamente toda reserva encontra outra no caminho. Com cem viagens, uma em vinte. A conta confirma uma observação de H. T. Kung e John Robinson, que em 1981 propuseram trabalhar sem travas e conferir no fim: com $n$ objetos igualmente prováveis e dois processos, a trava só faria falta cerca de uma vez a cada $n$ transações [@kung1981, p. 214]. Eles também disseram em que condição a aposta falha, e é a que vem agora.

## Quando dividir não adianta
"Igualmente prováveis" é uma hipótese forte. Em um feriado, 30% das reservas vão para a mesma praia. A conta separa a viagem procurada das outras.

```python rodar
import math


def espera_conflito(total, janela, partes, parte_quente):
    quente = parte_quente * total
    fria = (1 - parte_quente) * total / (partes - 1)
    na_quente = 1 - math.exp(-quente * janela)
    na_fria = 1 - math.exp(-fria * janela)
    return na_quente, na_fria, parte_quente * na_quente + (1 - parte_quente) * na_fria


print("viagens  na quente  nas outras  no total")
for partes in [10, 100, 1000]:
    q, f, t = espera_conflito(20, 0.25, partes, 0.30)
    print(f"{partes:7}  {q:9.1%}  {f:10.1%}  {t:8.1%}")
```

De 10 para 1.000 viagens, as outras ficam livres de conflito. A viagem procurada continua com 77,7%, porque multiplicar agregados não muda nada dentro dela. O total estaciona perto de 23%, que é 30% de 77,7%. Quem só acompanha a média conclui que "a divisão ajudou". Quem comprou a passagem da praia discorda.

```svg alt="Gráfico da chance de encontrar outro pedido conforme o número de viagens. A curva das viagens comuns cai de 32 por cento, com 10 viagens, para perto de zero, com mil. A linha da viagem procurada fica parada em 78 por cento" legenda="Leia da esquerda para a direita: mais viagens, menos disputa. A linha rosa não desce, porque a disputa dela acontece dentro de um agregado só."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M60 24V210H372" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M60.0 152.0L67.5 157.8L75.0 163.1L82.5 167.9L90.0 172.2L97.5 176.1L105.0 179.6L112.5 182.8L120.0 185.7L127.5 188.3L135.0 190.6L142.5 192.6L150.0 194.5L157.5 196.1L165.0 197.6L172.5 198.9L180.0 200.1L187.5 201.2L195.0 202.1L202.5 203.0L210.0 203.7L217.5 204.4L225.0 205.0L232.5 205.6L240.0 206.0L247.5 206.5L255.0 206.9L262.5 207.2L270.0 207.5L277.5 207.8L285.0 208.0L292.5 208.2L300.0 208.4L307.5 208.6L315.0 208.7L322.5 208.9L330.0 209.0L337.5 209.1L345.0 209.2L352.5 209.3L360.0 209.4" fill="none" stroke="#34d399" stroke-width="3.5"/><path d="M60 70.1H360" stroke="#f472b6" stroke-width="3.5" stroke-dasharray="9 5"/><path d="M60.0 210v6" stroke="#a9b7c6" stroke-width="2"/><text x="60.0" y="233" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><path d="M210.0 210v6" stroke="#a9b7c6" stroke-width="2"/><text x="210.0" y="233" font-size="15" fill="#a9b7c6" text-anchor="middle">100</text><path d="M360.0 210v6" stroke="#a9b7c6" stroke-width="2"/><text x="360.0" y="233" font-size="15" fill="#a9b7c6" text-anchor="middle">1.000</text><text x="52" y="215" font-size="15" fill="#a9b7c6" text-anchor="end">0%</text><text x="52" y="125.0" font-size="15" fill="#a9b7c6" text-anchor="end">50%</text><text x="52" y="35" font-size="15" fill="#a9b7c6" text-anchor="end">100%</text><text x="212" y="257" font-size="15" fill="#a9b7c6" text-anchor="middle">viagens (escala de dez em dez vezes)</text><text x="210" y="60.139999999999986" font-size="15" fill="#f472b6" text-anchor="middle">viagem procurada: 78%</text><text x="130" y="150" font-size="15" fill="#34d399" text-anchor="start">as outras viagens</text></svg>
```

Restam quatro saídas para um agregado quente, e nenhuma é gratuita:

- **Encurtar $d$.** Ler e gravar em um comando só, sem esperar a pessoa pensar no meio. Costuma ser o maior ganho.
- **Pôr em fila.** Uma cópia do programa cuida daquele agregado, um pedido por vez. Sem recusas, com espera. O teto é $1/d$ pedidos por segundo, porque transações que disputam o mesmo dado não andam juntas [@bailis2014, p. 2].
- **Enfraquecer a regra.** Aceitar vender 2% a mais e indenizar.
- **Repartir a quantidade.** Dar a cada ponto de venda uma cota. A parte "Linha a linha" mostra até onde isso vai.

## O custo de carregar
O segundo preço é memória e tempo de leitura. Vernon conta o caso de um produto com listas de itens, versões e ciclos: para acrescentar *um* item, o sistema carregava milhares [@vernon2011a, p. 4]. O exemplo é fictício, criado para o ensaio, e a conta que ele faz depois é um bom modelo a imitar. A equipe estima 12 tarefas com 12 registros cada, 144 objetos. Em seguida pergunta quantos são carregados *em uma operação*, e chega a 25: o item, suas 12 tarefas e os 12 registros de uma delas [@vernon2011c, p. 12-13]. Vinte e cinco é pouco. A equipe decide não dividir.

O valor está no método, e não no número. Antes de separar, conte três coisas: quantos objetos a operação comum carrega, quantas pessoas mexem no mesmo agregado ao mesmo tempo e se a coleção tem fim. Uma viagem tem no máximo 50 lugares. "Todos os comentários de um vídeo" não tem máximo, e coleção sem máximo dentro de um agregado é um problema com data marcada.

# linhas
## Que regras obrigam alguém a esperar
Agora a pergunta de fundo. Toda regra exige que as cópias do sistema combinem antes de responder? Bailis e colegas provaram que não, e disseram exatamente quais exigem.

O modelo é este. Cada cópia do banco aceita transações sozinha, desde que a regra $I$ continue valendo *nela*. De tempos em tempos, as cópias juntam seus estados com uma operação de fusão, escrita $\sqcup$. No caso mais básico, a fusão é a união dos registros.

::: definicao Confluência de invariante
Um conjunto de transações é **confluente** em relação à regra $I$ quando, para quaisquer dois estados válidos $D_i$ e $D_j$ alcançados a partir de um mesmo estado inicial por passos válidos, a fusão $D_i \sqcup D_j$ também satisfaz $I$ [@bailis2014, p. 5].
:::

::: teorema Quando dá para não combinar [@bailis2014, p. 5]
Um sistema consegue executar um conjunto de transações mantendo $I$ em toda cópia, sempre respondendo, convergindo e sem comunicação durante a transação **se e somente se** o conjunto é confluente em relação a $I$.
:::

::: demonstracao Ideia da prova, com as palavras da aula
*Se é confluente, dá.* Cada cópia confere $I$ localmente antes de confirmar. Assim, todo estado criado por transação é válido. Todo estado criado por fusão também é, pela definição. Logo nenhuma cópia chega a um estado inválido.

*Se não é, não dá.* Existem então dois estados válidos $D_i$ e $D_j$, vindos do mesmo início, com $D_i \sqcup D_j$ inválido. Isole duas cópias uma da outra. Na primeira, execute as transações que levam a $D_i$; na segunda, as que levam a $D_j$. Sem comunicação, cada cópia vê uma história em que tudo está correto, e precisa responder: as duas confirmam. Quando a comunicação volta, convergir exige a fusão, que viola $I$. Uma das quatro promessas cai.
:::

O teorema troca opinião por um teste mecânico: *procure dois estados bons cuja soma é ruim*. O programa faz isso por força bruta, com três pessoas, três assentos e no máximo três fatos por estado.

```python rodar
from itertools import product

pessoas, assentos = ["Ana", "Rui", "Eva"], ["1A", "1B", "2A"]


def reservar(estado, pessoa, assento):
    return estado | {("reserva", pessoa, assento)}


def cadastrar(estado, pessoa):
    return estado | {("cadastro", pessoa)}


def reservas(estado):
    return [f for f in estado if f[0] == "reserva"]


regras = {
    "assento sem repetição": lambda e: len({r[2] for r in reservas(e)}) == len(reservas(e)),
    "no máximo 2 reservas": lambda e: len(reservas(e)) <= 2,
    "toda reserva tem cadastro": lambda e: all(("cadastro", r[1]) in e for r in reservas(e)),
    "assento começa por 1 ou 2": lambda e: all(r[2][0] in "12" for r in reservas(e)),
}
passos = [lambda e, p=p: cadastrar(e, p) for p in pessoas]
passos += [lambda e, p=p, a=a: reservar(e, p, a) for p, a in product(pessoas, assentos)]


def alcancaveis(regra):
    vistos, frente = {frozenset()}, [frozenset()]
    while frente:
        estado = frente.pop()
        for passo in passos:
            novo = frozenset(passo(estado))
            if novo not in vistos and len(novo) <= 3 and regra(novo):
                vistos.add(novo)
                frente.append(novo)
    return sorted(vistos, key=lambda e: (len(e), sorted(e)))


def procurar():
    for nome, regra in regras.items():
        validos = alcancaveis(regra)
        ruim = next(((a, b) for a in validos for b in validos if not regra(a | b)), None)
        print(nome, "->", "sem falha achada" if ruim is None else "precisa coordenar")
        if ruim:
            print("   ", sorted(ruim[0]), "+", sorted(ruim[1]))


procurar()
```

Leia as quatro respostas. Assento repetido e lotação têm contraexemplo, e o programa o mostra. "Toda reserva tem cadastro" não tem: cada cópia só aceita a reserva se o cadastro já estiver lá, e a união não apaga nada. A última olha um registro por vez, e a união não altera registros.

"Sem falha achada" em um espaço pequeno não é prova. Nesses dois casos, a prova existe no artigo, que classifica as regras comuns de um banco: incluir com chave estrangeira é confluente, excluir não é; escolher *um* número único qualquer é confluente, escolher *este* número não é [@bailis2014, p. 7]. Note a terceira regra com uma operação nova, "apagar cadastro". Ela deixaria de ser confluente. **A resposta depende da regra e das operações juntas**, nunca da regra sozinha.

| Regra da viagem | Operações | Precisa combinar? | Onde mora |
|---|---|---|---|
| assento sem repetição | reservar | sim | no agregado |
| lotação máxima | reservar | sim | no agregado |
| lotação máxima | cancelar | não | em qualquer lugar |
| reserva tem cadastro | reservar, cadastrar | não | pode atravessar |
| reserva tem cadastro | apagar cadastro | sim | troque apagar por desativar |

Há um limite sério, apontado pelo próprio Bailis em sua tese: a análise só protege as regras que alguém escreveu. A que ficou de fora é tratada como se não importasse, e a carga de lembrar de todas recai sobre quem programa [@bailis2015tese, p. 186].

Esta é a leitura que a aula propõe, juntando os dois mundos: **o agregado é o lugar das regras não confluentes.** As confluentes podem atravessar a fronteira sem perigo. Vernon fala em "invariantes verdadeiras" e recomenda descobri-las entendendo as regras do negócio [@vernon2011a, p. 3]. O teste acima não substitui essa conversa. Ele evita que uma regra inofensiva engorde o agregado.

Khononov chega à fronteira por outra pergunta: a regra levaria o sistema a um estado errado se trabalhasse com dado atrasado? Se levaria, o dado mora dentro [@khononov2021, p. 90]. Ela pega um caso que o teste dos dois estados deixa passar. Imagine a regra "na véspera, cancele a viagem com menos de cinco reservas". Com a contagem atrasada, o programa cancela uma van que já tinha seis. Nenhuma invariante foi violada, porque uma viagem cancelada com seis reservas é um estado possível. O errado foi a *decisão*. Use a pergunta da fusão para as condições que valem sempre, e a do atraso para as ações que o sistema toma sozinho. O exemplo e a comparação são da aula.

## Por que uma versão por agregado é suficiente
Falta ligar a definição ao banco. A receita comum é: leia o agregado com sua versão, decida, e grave só se a versão ainda for a mesma.

::: teorema A versão da raiz protege as regras de dentro
Suponha uma divisão em agregados, segundo a definição do começo da aula. Suponha que toda transação lê um agregado e sua versão $v$, calcula um novo estado que mantém as invariantes *daquele* agregado, e grava com uma operação atômica que só tem efeito se a versão ainda for $v$, trocando-a por $v + 1$. Então toda invariante do sistema vale em todo estado confirmado, qualquer que seja a ordem em que os passos se misturem.
:::

::: demonstracao
Indução no número de gravações confirmadas. No início, as invariantes valem por hipótese. Suponha que valem depois de $k$ gravações, e considere a gravação $k+1$, sobre o agregado $A$.

Ela teve efeito, logo a versão de $A$ era a versão $v$ lida. Toda gravação em $A$ muda a versão, e a versão só cresce. Então nenhuma gravação ocorreu em $A$ entre a leitura e agora, e o estado atual de $A$ é o estado lido. O novo estado foi calculado a partir dele e mantém as invariantes de $A$.

Seja $I$ uma invariante qualquer. Pela condição 1 da definição, o alcance dela cabe em um agregado. Se for $A$, acabamos de mostrar que vale. Se for outro, seus dados não foram tocados, pela condição 2, e ela continua valendo pela hipótese de indução.
:::

A prova mostra onde cada condição é usada, e por isso mostra o que quebra quando ela falta. Sem a condição 1, a última frase cai.

## A regra que atravessa
"Ninguém pode estar em duas viagens no mesmo horário" lê duas viagens. O programa executa dois pedidos de Ana ao mesmo tempo, cada um conferindo a versão da *sua* viagem.

```python rodar
def dois_ao_mesmo_tempo(guardas):
    agenda = {"V1": set(), "V2": set()}
    versao = {"V1": 1, "V2": 1, "pessoa Ana": 1}
    lidas = dict(versao)
    decisoes = []
    for viagem, outra in [("V1", "V2"), ("V2", "V1")]:
        if "Ana" not in agenda[outra]:
            decisoes.append(viagem)
    for viagem in decisoes:
        nomes = [viagem] + guardas
        if any(versao[n] != lidas[n] for n in nomes):
            print("  recusada em", viagem)
            continue
        for n in nomes:
            versao[n] += 1
        agenda[viagem].add("Ana")
    print("  Ana está em", [v for v in agenda if "Ana" in agenda[v]])


print("cada viagem com a própria versão")
dois_ao_mesmo_tempo([])
print("mais uma linha para a pessoa")
dois_ao_mesmo_tempo(["pessoa Ana"])
```

As duas versões estavam certas, e o resultado está errado. O nome técnico é **escrita torta** (*write skew*): duas transações leem um conjunto comum e escrevem em lugares diferentes. Berenson e colegas a descreveram em 1995, com o caso de contas que podem ficar negativas desde que a soma não fique [@berenson1995, p. 9]. Não é um problema só de quem usa versões. O nível "leitura repetível" do PostgreSQL também a permite, e o manual avisa que só o nível serializável a impede, ao custo de repetir transações recusadas [@pgisolamento].

```svg alt="Duas linhas do tempo. O pedido 1 lê V2 e grava em V1. O pedido 2 lê V1 e grava em V2. As leituras acontecem antes das duas gravações, e cada gravação confere só a versão da viagem em que grava" legenda="Siga cada linha. Cada pedido lê o que o outro vai alterar, e nenhum confere de novo. As gravações caem em lugares diferentes, e por isso não se esbarram."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="14" y="38" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Pedido 1</text><path d="M14 60H386" stroke="#6aaeff" stroke-width="2.5"/><circle cx="70" cy="60" r="8" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><text x="70" y="88" font-size="15" fill="#e6edf3" text-anchor="middle">lê V2: vazia</text><rect x="252" y="51" width="18" height="18" rx="4" fill="#6aaeff"/><text x="261" y="88" font-size="15" fill="#e6edf3" text-anchor="middle">grava em V1</text><text x="14" y="148" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">Pedido 2</text><path d="M14 170H386" stroke="#facc15" stroke-width="2.5"/><circle cx="96" cy="170" r="8" fill="#0f1419" stroke="#facc15" stroke-width="3"/><text x="96" y="198" font-size="15" fill="#e6edf3" text-anchor="middle">lê V1: vazia</text><rect x="278" y="161" width="18" height="18" rx="4" fill="#facc15"/><text x="287" y="198" font-size="15" fill="#e6edf3" text-anchor="middle">grava em V2</text><text x="200" y="118" font-size="15" fill="#a9b7c6" text-anchor="middle">ninguém lê de novo antes de gravar</text><rect x="30" y="218" width="340" height="38" rx="9" fill="#3a1d24" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="243" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">Ana em V1 e em V2</text></svg>
```

A segunda metade da saída mostra um conserto conhecido: criar uma linha que representa a regra, aqui "pessoa Ana", e obrigar os dois pedidos a passar por ela. Stephen Revilak, em sua tese, chama a técnica de materializar a restrição, e a ilustra com uma funcionária que recebe dez horas de tarefas em um dia com limite de oito [@revilak2011, p. 7]. Em termos de modelo, foi descoberto um agregado que faltava: a **agenda da pessoa**. Vernon chega à mesma ideia pela conversa: a vontade de alterar dois agregados juntos pode ser um conceito sem nome [@vernon2011a, p. 5].

São quatro respostas possíveis para uma regra que atravessa:

1. **Juntar** os dois agregados, se a regra for forte e a disputa, pequena.
2. **Nomear o agregado que falta**, e fazer dele o dono da regra.
3. **Pedir ao banco** o nível serializável, e tratar as recusas. Só serve enquanto tudo mora no mesmo banco.
4. **Aceitar o atraso**: gravar um, anunciar o fato e corrigir o outro. O anúncio é assunto de [aula:eventodominio], e a correção, de [aula:saga].

## A armadilha da versão no filho
Um erro discreto aparece quando cada parte tem sua própria versão. Um pedido tem limite de 100 e dois itens de 40. Duas pessoas aumentam itens *diferentes* em 15 cada uma.

```python rodar
def tentar(versao_na_raiz):
    itens = {"i1": {"valor": 40, "versao": 1}, "i2": {"valor": 40, "versao": 1}}
    raiz = {"limite": 100, "versao": 1}
    planos = []
    for item in ["i1", "i2"]:
        soma = sum(i["valor"] for i in itens.values())
        if soma + 15 <= raiz["limite"]:
            planos.append((item, itens[item]["versao"], raiz["versao"]))
    for item, versao_item, versao_raiz in planos:
        guarda, lida = (raiz, versao_raiz) if versao_na_raiz else (itens[item], versao_item)
        if guarda["versao"] != lida:
            print("  recusado:", item)
            continue
        guarda["versao"] += 1
        itens[item]["valor"] += 15
    print("  total:", sum(i["valor"] for i in itens.values()), "de", raiz["limite"])


print("versão em cada item")
tentar(versao_na_raiz=False)
print("versão na raiz")
tentar(versao_na_raiz=True)
```

Com a versão em cada item, ninguém se esbarra, e o total chega a 110. O alcance da regra é o pedido inteiro, e nenhum dos dois conferiu o pedido. A versão precisa cobrir o alcance da regra. Ferramentas que mapeiam objetos em tabelas costumam aumentar só a versão da linha alterada. No exemplo de Vernon, a equipe usa versões por entidade de propósito, porque a única regra muda um campo da raiz, e aí a versão da raiz avança [@vernon2011c, p. 12]. Quem copia a configuração sem copiar o raciocínio fica com o defeito.

## No banco, em um comando
Quando a regra cabe em números guardados na raiz, ler e gravar viram um comando só. O exemplo traz a condição da versão e a da lotação. Os dois pedidos leram a versão 7.

```sql rodar
create table viagem (codigo text primary key, lotacao int, ocupados int, versao int);
create table reserva (codigo text, assento text, pessoa text, primary key (codigo, assento));
insert into viagem values ('V1', 2, 1, 7);
insert into reserva values ('V1', '1A', 'Ana');

update viagem set ocupados = ocupados + 1, versao = versao + 1
where codigo = 'V1' and versao = 7 and ocupados < lotacao
returning 'Rui' as pessoa, ocupados, versao;

update viagem set ocupados = ocupados + 1, versao = versao + 1
where codigo = 'V1' and versao = 7 and ocupados < lotacao
returning 'Eva' as pessoa, ocupados, versao;
```

O primeiro `update` devolve uma linha; o segundo, nenhuma. **Zero linhas é a recusa.** Não aparece erro, e o programa que esquece de olhar quantas linhas foram alteradas informa sucesso a quem ficou sem lugar. A reserva em si seria incluída na mesma transação.

O banco ajuda em mais dois casos. A chave primária `(codigo, assento)` impede o assento repetido mesmo que o código erre. E o PostgreSQL oferece restrições de exclusão, que recusam duas linhas em conflito segundo operadores escolhidos, como dois intervalos de tempo que se sobrepõem. Há um limite declarado: uma restrição `CHECK` não pode depender de outras linhas. O manual avisa que ela pode *parecer* funcionar em testes e ainda assim deixar o banco chegar a um estado inválido [@pgrestricoes].

## Repartir a regra em cotas
E quando a regra é uma quantidade, e o agregado é quente? Em 1986, Patrick O'Neil propôs o método de *escrow*, ou reserva em garantia: em vez de travar o saldo, o sistema registra as retiradas prometidas e só aceita uma nova se ela couber qualquer que seja o destino das outras [@oneil1986, p. 409]. A versão mais direta divide o saldo entre os pontos de venda. Cada ponto vende da sua cota sem perguntar a ninguém, e só combina quando ela acaba. São 400 lugares em 4 pontos.

```python rodar
import random


def vender(lugares, pontos, pedidos, semente):
    sorteio = random.Random(semente)
    cota = [lugares // pontos] * pontos
    vendidos = combinados = recusados = 0
    for _ in range(pedidos):
        ponto = sorteio.randrange(pontos)
        if cota[ponto] == 0:
            combinados += 1
            sobra = sum(cota)
            cota = [sobra // pontos + (i < sobra % pontos) for i in range(pontos)]
            if cota[ponto] == 0 and sobra:
                rico = cota.index(max(cota))
                cota[rico] -= 1
                cota[ponto] += 1
        if cota[ponto]:
            cota[ponto] -= 1
            vendidos += 1
        else:
            recusados += 1
    return vendidos, combinados, recusados


for lugares, pedidos in [(400, 200), (400, 380), (400, 400), (400, 440)]:
    v, c, r = vender(lugares, 4, pedidos, 7)
    print(f"{pedidos} pedidos: {v} vendas, {c} combinações, {r} recusas")
```

Com metade da lotação vendida, nenhuma combinação. Com a casa cheia, 5 em 400 vendas. O custo se concentra no fim, quando sobra pouco para repartir. Na última linha, os 40 pedidos que chegam depois do último lugar ainda perguntam aos vizinhos. Se cancelamentos não existirem, um aviso de "esgotado" pode ser guardado em cada ponto e elimina essas perguntas.

Michael Whittaker e Joseph Hellerstein generalizaram a ideia. Eles dividem os estados válidos em *segmentos*; dentro de um segmento as cópias trabalham sozinhas, e só combinam para passar ao próximo. No protótipo deles, com pouca necessidade de combinar, a vazão foi de 10 a 100 vezes a de cópias que combinam sempre [@whittaker2018, p. 15]. É medição de protótipo de pesquisa, sem tolerância a falhas [@whittaker2018, p. 22], e não promessa para o seu sistema.

# quebre
## Três jeitos de errar a fronteira
**Grande demais.** Alguém lê "a empresa *tem* viagens" e põe tudo sob a empresa. Vernon chama as regras que justificam esse desenho de invariantes falsas: restrições que os programadores inventaram e o negócio nunca pediu [@vernon2011a, p. 2]. O sintoma é a recusa entre pessoas que não disputam nada. Uma cadastra uma viagem, outra muda o telefone da empresa, e uma das duas perde o trabalho.

**Pequeno demais.** O alcance de uma regra ficou dividido. O sintoma é pior, porque não há sintoma: nenhuma recusa, nenhum erro, e um dia aparecem três pessoas em dois lugares. Ele só é achado por quem procura, com uma consulta que confere a regra nos dados gravados. Escreva essa consulta no mesmo dia em que escrever a regra.

**Do tamanho certo, com a porta aberta.** É o caso do código acima. A regra existe, a fronteira está correta, e um caminho lateral altera os dados: a coleção devolvida, um script de correção, um relatório que "aproveita para acertar" um campo.

## O que os estudos encontraram
Chuzhe Tang e colegas estudaram 91 pontos, em 8 aplicações web populares, nos quais o próprio programa coordena o acesso ao banco, sem usar uma transação dele. Encontraram problemas de correção em 53, e as equipes confirmaram 33 [@tang2022]. Conferir versão na raiz é uma forma desse tipo de coordenação. Está certa no papel e é errada com frequência na prática: a versão não volta para a tela, o `update` esquece a condição, ninguém olha quantas linhas mudaram.

O programa Spree, de comércio eletrônico, dá um caso concreto. A contagem de estoque era protegida por versão. A proteção foi *retirada* porque as recusas atrapalhavam quem fechava a compra [@bailis2015feral, p. 4-5]. A decisão tem lógica: o estoque é um agregado quente, e a recusa apareceu no pior momento. O que ela descarta é a regra. A conta da parte "Rodar" oferece saídas intermediárias, como o comando único e as cotas.

Entre serviços diferentes, o quadro se repete. Rodrigo Laigner e colegas analisaram nove aplicações abertas de microsserviços e ouviram mais de 120 profissionais. Encontraram vários casos em que uma referência entre serviços precisava valer para o sistema estar correto, e nada no código a garantia, como um produto excluído que outro serviço ainda supõe existir [@laigner2021, p. 7]. É a linha "apagar cadastro" da nossa tabela.

## A recusa cai em alguém, e esse alguém dá um jeito
No Spree, quem mexeu na proteção foi a equipe do programa. Há uma versão mais silenciosa, em que o agregado continua perfeito e as pessoas passam por fora. A cena é composta e fictícia, com números inventados.

Uma distribuidora de cimento e ferro tem uma regra: a soma dos pedidos em aberto de um cliente não passa do limite de crédito dele. Ruan desenhou o agregado `Cliente` com os pedidos em aberto dentro e uma versão na raiz. O alcance da regra cabe na fronteira. Pela definição desta aula, está certo.

Osvaldo, do crédito, pediu a regra depois que uma construtora fechou devendo 410 mil reais. Cátia, de vendas, ganha comissão sobre o que fecha até o dia 30.

### O dia 30 visto pela fórmula
A tela lê a versão quando o pedido é **aberto**. Montar um pedido grande leva uns 6 minutos, ou 0,1 hora. Para a maior construtora, com sete obras, chegam em um dia comum 2 pedidos por hora. Nos dois últimos dias do mês, 20.

| Dia | $\lambda d$ | Chance de topar com outro pedido |
|---|---|---|
| comum | $2 \times 0{,}1 = 0{,}2$ | 18% |
| fim do mês | $20 \times 0{,}1 = 2$ | 86% |

É a conta de "Veja rodar", com $m = 1$. No pior dia, quase nove em cada dez pedidos terminam assim: a vendedora digita 40 linhas e lê: "pedido recusado, recomece". Três vezes, enquanto Cátia recomeçava, o cliente comprou do concorrente.

Na quarta vez, ela cadastra "Horizonte Obra Sul", com o mesmo dono e outro código. O pedido passa. Duas colegas aprendem. Em quatro meses há cinco cadastros da mesma construtora, cada um com o seu limite de 300 mil, e 780 mil em aberto.

Repare no que aconteceu com o modelo. A invariante vale em cada raiz, em todo estado confirmado, exatamente como o teorema promete. E a empresa está exposta a mais do que o dobro do que decidiu. **A identidade, que é a primeira decisão do agregado, passou a ser escolhida por quem queria fugir da recusa.**

### Duas recusas com a mesma cara
Osvaldo descobre e quer nomes. Do lugar dele, cinco cadastros parecem fraude. Cátia diz que "o sistema não deixa trabalhar". Do lugar dela, é verdade.

Ruan abre o registro do último fim de mês. Foram 64 recusas: 57 por versão antiga e 7 por limite estourado. A tela mostrava a mesma frase para as duas. As vendedoras aprenderam, com 57 provas, que "recusado" queria dizer "tente de outro jeito". Quando a recusa era a regra de Osvaldo falando, ela já tinha perdido a voz.

Ross Koppel e colegas estudaram algo parecido em cinco hospitais, onde um leitor de código de barras confirma o remédio e o paciente. Encontraram 15 tipos de contorno, entre eles colar a etiqueta do paciente no carrinho ou no batente da porta, e 31 tipos de causa: etiqueta amassada, bateria no fim, rede que cai [@koppel2008]. Lemos o resumo. Hospital não é venda de cimento, e a semelhança que apontamos é uma só: o contorno **satisfaz a conferência e esvazia o que ela protegia**, quase sempre por um motivo que se conserta.

### O que consertar primeiro, e o que fazer com quem contornou
A parte técnica é curta. A tela passa a ler a versão ao confirmar, em um comando só. O intervalo cai de 6 minutos para uns 0,2 segundo, e a chance no pior dia, de 86% para perto de 0,1%. As 57 somem. As 7 ganham texto próprio: "limite atingido; Osvaldo responde em até duas horas". O cadastro passa a exigir o número de registro da empresa, que é único.

Sobra a decisão que nenhum comando resolve. Osvaldo propõe punir as três. Seria coerente com a regra, e ensinaria todo o setor a esconder melhor. A gerente de vendas propõe esquecer. Seria gentil, e deixaria 780 mil em aberto sem que ninguém entendesse como.

Ruan leva o registro aos dois, e eles combinam duas semanas para qualquer pessoa declarar cadastros repetidos, sem consequência. A janela tem uma exceção escrita: cadastro criado **logo depois de uma recusa por limite** não é contorno de tela, e segue para apuração. Há um caso assim entre os cinco. Não é de Cátia.

O preço aparece dos dois lados. A janela perdoa alguém que talvez soubesse muito bem o que fazia. Juntar os cinco cadastros trava a construtora por dez dias, porque 780 passa de 300, e Cátia perde a comissão do mês que tentou salvar. Osvaldo passa a dever duas horas de resposta, inclusive no dia 30.

::: exercicio O aviso da janela
Escreva, em até seis frases, a mensagem que abre as duas semanas. Quem assina são Osvaldo e a gerente de vendas. Quem lê já ouviu falar em punição.
:::
::: solucao
Uma versão: "Até ontem, a tela recusava pedido por dois motivos e mostrava a mesma frase para os dois. Isso já mudou: cada recusa agora diz o motivo. No caminho, vários clientes ganharam mais de um cadastro, e precisamos juntá-los para saber quanto cada um deve de verdade. Até o dia 18, mande os que você conhece para Osvaldo; ninguém será cobrado por isso. A exceção são cadastros abertos depois de uma recusa por limite, que serão conversados um a um, com a gerente presente. Quando o limite travar uma venda sua, ligue: a resposta sai em até duas horas."

**Correção, de 0 a 5.** Reconhece a falha da tela antes de pedir algo (1). Explica para que serve juntar (1). Dá prazo e diz o que não vai acontecer (1). Diz a exceção com clareza, em vez de deixá-la como surpresa (1). Oferece um caminho melhor do que o contorno (1). Quem promete perdão geral e apura em segredo fica com 1.
:::

**Um degrau acima.** Uma principal, ao aprovar uma invariante, pergunta quem recebe a recusa, em que dia e com que saída. Uma diretora percebe que pagou os dois lados da briga: comissão pelo que fecha até o dia 30, em uma área, e cobrança pelo que não é pago, em outra. A tela foi o lugar em que as duas metas dela se encontraram.

## O que se sabe sobre o próprio padrão
Menos do que a popularidade sugere. Uma revisão sistemática de 2025 reuniu 36 estudos revisados sobre DDD e concluiu que faltam avaliações empíricas [@ozkan2025, p. 1]. O estudo que mais se aproxima do assunto é o de Susanne Braun e colegas. Eles deram a dois desenvolvedores um guia para classificar agregados e desenhar operações que podem ocorrer em paralelo. No primeiro modelo, a parcela de operações compatíveis foi de 0 em 2 para 4 em 4 e 2 em 3, nos dois redesenhos. No segundo modelo, foi de 21 em 22 [@braun2021, p. 8].

::: limite Como ler esses números
São dois desenvolvedores, em uma organização. Quem escreveu o guia também avaliou os resultados. Os participantes se declararam novatos em DDD e disseram que nunca tinham aplicado o padrão agregado [@braun2021, p. 10]. Os autores apontam essas ameaças. O estudo sustenta que o guia é aplicável. Não mede se agregados menores reduzem recusas ou defeitos em produção. Não encontramos, nesta busca, um estudo controlado que meça isso.
:::

Em 2026, os autores da revisão examinaram repositórios públicos e identificaram 2.502 que de fato praticam DDD, entre 11.742 candidatos [@ozkan2026, p. 1-3]. O trabalho mostra que o padrão é usado, e em quais linguagens. A triagem foi feita por um modelo de linguagem, com concordância substancial com especialistas em uma amostra de 50. Ele não diz se as fronteiras estão bem postas.

## Quando a regra "uma transação, um agregado" cede
Ela é uma recomendação, e quem a popularizou lista exceções: criar vários agregados de uma vez, quando isso equivale a criá-los um a um; falta de fila ou de tarefa em segundo plano; transações globais impostas pela empresa; e desempenho de consulta [@vernon2011b, p. 10-11]. A documentação da Microsoft descreve a escolha entre uma transação só e a consistência com atraso como controversa, e mostra as duas implementações [@mseventos].

Khononov fecha essa porta. Para ele, precisar confirmar mudanças em vários agregados juntos é sinal de fronteira errada [@khononov2021, p. 87]. Tome a frase como alarme, e não como prova: antes de aceitar a exceção, procure o conceito sem nome, como a agenda da pessoa.

Há uma saída anterior a todas. Para partes de regra simples, ele dispensa o agregado e indica um roteiro por transação ou um objeto por linha [@khononov2021, p. 161-162]. Ali, duas gravações ainda podem se atropelar, e a versão na linha continua valendo a pena.

Um critério ajuda a decidir. Alterar dois agregados na mesma transação *não quebra regras*, desde que as duas versões sejam conferidas (o exercício 5 pede a prova). O que se perde é outra coisa: a chance de recusa soma as duas disputas, e os dois agregados ficam presos ao mesmo banco. Se você tem um banco só, pouca disputa e nenhuma intenção de separar, uma transação com dois agregados é honesta e barata. Registre a decisão, como em [aula:dividaregistro].

# agora
## Exercícios
::: exercicio Valor ou entidade, depende de quem pergunta
Um teatro vende dois tipos de ingresso: cadeira numerada e pista. Para cada um, diga se o ingresso é valor ou entidade (a) para quem controla a entrada e (b) para a contabilidade, que soma a receita por tipo.
:::
::: solucao
(a) Para a entrada, os dois são entidades: o mesmo ingresso não pode entrar duas vezes, então importa *qual* é. A pista não tem lugar marcado, e mesmo assim cada ingresso precisa de um código. (b) Para a contabilidade, os dois são valores: dois ingressos de mesmo tipo e preço são intercambiáveis na soma. A pergunta "qual deles é?" tem resposta diferente conforme o contexto, e por isso cada contexto pode ter seu próprio modelo.
:::

::: exercicio Quantos agregados bastam
Um sistema recebe 50 gravações por segundo, espalhadas por igual, e cada uma leva 100 ms entre ler e gravar. (a) Quantos agregados são necessários para que a chance de encontrar outra gravação fique em até 1%? (b) O que acontece com a conta se um agregado recebe 10% das gravações?
:::
::: solucao
(a) $1 - e^{-\lambda d/m} \le 0{,}01$ equivale a $m \ge \lambda d / (-\ln 0{,}99)$. Com $\lambda d = 50 \times 0{,}1 = 5$, temos $5 / 0{,}01005 \approx 497{,}5$. São 498 agregados.

(b) O agregado quente recebe 5 gravações por segundo. A chance nele é $1 - e^{-5 \times 0{,}1} = 1 - e^{-0{,}5} \approx 39\%$, com qualquer $m$. Criar mais agregados não ajuda. Reduzir o intervalo de 100 ms para 5 ms leva a $1 - e^{-0{,}025} \approx 2{,}5\%$.
:::

::: exercicio A biblioteca e as duas regras
Uma biblioteca tem duas regras: um exemplar só pode estar com uma pessoa, e uma pessoa só pode ter 5 livros. Um empréstimo envolve uma pessoa e um exemplar. (a) Diga o alcance de cada regra. (b) Elas são confluentes para a operação "emprestar"? (c) Proponha agregados e diga o que protege cada regra.
:::
::: solucao
(a) A primeira lê os empréstimos ativos *daquele exemplar*. A segunda, os empréstimos ativos *daquela pessoa*.

(b) Nenhuma é. Duas cópias emprestam o mesmo exemplar a pessoas diferentes: cada estado é válido, a união não é. Duas cópias emprestam o quinto livro à mesma pessoa: a união tem seis.

(c) Os alcances se cruzam no empréstimo, então nenhuma divisão põe as duas regras inteiras em agregados diferentes sem repetir o dado. Uma solução: a **conta da pessoa** é o agregado, contém seus empréstimos e protege o limite de 5 com a versão da raiz. A regra do exemplar fica com uma restrição de unicidade no banco, sobre exemplar com empréstimo ativo. As duas são conferidas na mesma transação. Vale notar que a restrição de unicidade funciona como um segundo agregado, com uma linha por exemplar. Se pessoas e exemplares fossem para bancos diferentes, uma das regras teria de aceitar atraso. A candidata natural é o limite de 5, porque passar dele por alguns segundos não deixa ninguém sem livro.
:::

::: exercicio Dois agregados em uma transação
Mostre que o teorema da versão continua valendo se uma transação puder alterar dois agregados, desde que a gravação atômica só tenha efeito quando *as duas* versões forem as lidas, e que cada novo estado mantenha as invariantes do seu agregado. Depois diga se isso corrige a regra que atravessa.
:::
::: solucao
Na indução, considere a gravação $k+1$ sobre $A$ e $B$. Como as duas versões são as lidas, nenhuma outra gravação alterou $A$ nem $B$ desde a leitura. Os novos estados de $A$ e $B$ mantêm as respectivas invariantes. Os demais agregados não mudaram. Logo todas valem.

Sozinho, isso não corrige a regra que atravessa, porque ela não é invariante de $A$ nem de $B$. Passa a corrigir se a transação conferir a versão de *todo* agregado que ela **leu** para avaliar a regra, mesmo sem alterá-lo, e se o novo estado conjunto mantiver a regra. No exemplo de Ana, os dois pedidos conferem V1 e V2, e o segundo a gravar encontra uma versão mudada. É assim que se obtém a proteção sem criar um agregado novo, ao preço de mais recusas.
:::

::: exercicio Cotas são confluentes (nível de qualificação)
Um saldo $N$ é dividido em cotas fixas $q_1, \dots, q_s$, com $\sum_i q_i \le N$. O servidor $i$ mantém o total vendido $v_i$ e só confirma uma venda se $v_i + 1 \le q_i$. O estado de cada cópia é o vetor $(v_1, \dots, v_s)$, em que só o servidor $i$ altera $v_i$, e nunca o reduz. A fusão é o máximo, posição por posição. (a) Prove que a regra $\sum_i v_i \le N$ é mantida sem comunicação. (b) Mostre que, se os servidores puderem *transferir* cota entre si sem combinar, ela pode ser violada.
:::
::: solucao
(a) Considere a condição mais forte $J$: $v_i \le q_i$ para todo $i$. Ela implica a regra, pois $\sum_i v_i \le \sum_i q_i \le N$. Uma venda no servidor $i$ mantém $J$, porque é conferida antes. A fusão de dois estados que satisfazem $J$ também satisfaz: $\max(a_i, b_i) \le q_i$ quando $a_i \le q_i$ e $b_i \le q_i$. O estado inicial, com zeros, satisfaz $J$. Por indução, todo estado alcançável satisfaz $J$, e portanto a regra. A fusão também não perde vendas: como só o servidor $i$ altera $v_i$ e ele só cresce, o maior valor é o mais recente.

(b) Tome $N = 2$, $q_1 = q_2 = 1$. O servidor 2 decide sozinho passar sua cota ao servidor 1. Se ele avisa e continua vendendo antes de registrar a saída, o servidor 1 vende 2 e o servidor 2 vende 1: três vendas para dois lugares. A transferência precisa que o servidor 2 *primeiro* reduza $q_2$ de modo definitivo e só *depois* o servidor 1 aumente $q_1$. A ordem é uma forma de coordenação. A prova do item (a) usa cotas fixas no passo $\max(a_i, b_i) \le q_i$, e é ali que ela deixa de valer.
:::

## Um roteiro de pesquisa pequeno
**Pergunta.** No sistema em que você trabalha, as fronteiras de transação correspondem ao alcance das regras?

**Método.** Liste as regras escritas no código e no banco. Para cada uma, anote que dados ela lê e onde é conferida. Depois ligue o registro de comandos do banco em um ambiente de teste e agrupe as gravações por transação. Conte quantas alteram uma raiz, duas ou mais.

Para achar regras que ninguém escreveu, peça a quem conhece o negócio cenários do tipo "dado, quando, então". Eloisa Santos, em dissertação na UFSCar, combinou DDD com testes escritos assim e relata que a linguagem do domínio nos cenários ajuda todas as pessoas do projeto a entendê-los [@santos2015].

**O que esperar.** Três listas: regras cujo alcance não é coberto por nenhuma versão nem restrição; transações que alteram várias raízes sem uma regra que justifique; e agregados com muita recusa. A primeira é a urgente.

**Ameaças.** Regras que só existem na cabeça das pessoas não aparecem no código. O ambiente de teste não tem a disputa da produção. Uma regra conferida em dois lugares pode ter versões diferentes, e isso é um achado, não um erro de contagem.

# lembrar
## O que ainda se discute
::: debate Modelo primeiro ou disputa primeiro
Evans propõe que a fronteira nasça do modelo, e trata a dificuldade com transações como pista de que falta um conceito [@evans2015, p. 16]. Helland inverte: a fronteira é imposta pela escala, e o modelo se adapta a ela [@helland2007, p. 134]. Vernon fica no meio, com uma pergunta que atribui a uma conversa com Evans: *é tarefa desta pessoa deixar o dado coerente?* Se for, faça na hora; se for tarefa de outra pessoa ou do sistema, aceite o atraso [@vernon2011b, p. 9].

A leitura desta aula: os três descrevem etapas. Comece pelas regras. Meça a disputa. Se as duas entrarem em choque, a pergunta de Vernon decide qual regra pode esperar.
:::

::: debate Regra no código ou no banco
A comunidade estudada por Bailis defende manter as regras no código, para trocar de banco e testar com mais conforto [@bailis2015feral, p. 4]. Os autores mostram o preço, em duplicatas contadas. As posições têm menos conflito do que parece. O código dá a mensagem boa e a regra rica; a restrição no banco pega o que escapa. Repetir a unicidade nos dois lugares não é duplicação inútil, porque só um deles vê todas as cópias do programa.
:::

## Problemas em aberto
::: aberto Quem desenha os segmentos
O método de Whittaker e Hellerstein confere se uma divisão em segmentos é segura, mas não a inventa. Eles escrevem que esse trabalho pode ser penoso e deixam a sugestão automática para o futuro [@whittaker2018, p. 21]. **Como investigar:** partir de regras numéricas escritas como restrições, gerar divisões candidatas e comparar a quantidade de combinações sob cargas gravadas. **Ameaça:** regras reais misturam quantidades, prazos e permissões, e uma linguagem restrita pode excluir as que importam.
:::

::: aberto O efeito do tamanho, medido
A revisão de 2025 pede mais avaliações empíricas de DDD [@ozkan2025, p. 1]. Falta ligar tamanho de agregado a recusas e a defeitos. **Pergunta:** depois de dividir um agregado, as recusas caem quanto a conta prevê, e quantas regras ficam descobertas? **Método:** achar, no histórico de projetos abertos, mudanças que dividem uma raiz; reproduzir a carga antes e depois; conferir as regras nos dados. **Ameaça:** quem divide costuma mudar outras coisas junto. **O que mudaria a conclusão desta aula:** encontrar que a maior parte das recusas vem de intervalos longos entre ler e gravar, e não do tamanho. Nesse caso, o conselho "faça agregados pequenos" deveria vir depois de "encurte a transação".
:::

::: aberto Regras entre serviços
Laigner e colegas relatam que os sistemas de banco atuais não oferecem apoio adequado a restrições que atravessam microsserviços [@laigner2021, p. 1-2]. **Como investigar:** declarar a regra uma vez, fora dos serviços, e medir quanto tempo cada violação dura até ser corrigida. **Ameaça:** sem um relógio comum, a duração medida inclui o atraso da própria medição.
:::

## Três frases para levar
O agregado é definido pelo que uma regra precisa ler. A versão da raiz protege tudo o que está dentro e nada do que está fora. Uma regra que atravessa fronteiras pede uma decisão escrita: juntar, nomear o que falta, pagar pelo isolamento do banco ou aceitar atraso com correção.
