# ideia
## Um dossiê é uma lista de promessas, e cada uma tem um dono
A primeira passada levou uma mudança do pedido ao ar com quatro números: pico de 3.000 por segundo, perda de uma zona, no máximo 0,5% de erro e volta em 20 minutos. Falta perguntar de onde cada número sai, o que ele supõe e quem o assina.

::: definicao Requisito, suposição e dono
Um **requisito** é uma desigualdade que se pode verificar: erro da versão nova $\le 0{,}5\%$; tempo de volta $\le 20$ minutos. Cada um depende de **suposições**, como "as falhas são independentes" ou "alguém atende em 5 minutos". O **dono** é a pessoa que pode mudar o número e que responde se ele não for cumprido. Requisito sem dono é um desejo com unidade de medida.
:::

O desenho técnico cuida das desigualdades. Este texto cuida também das suposições, porque quase todas são sobre pessoas: quem decide às 3h, quem abre um acesso, quem pede mais capacidade ao fornecedor, quem aceita um erro a mais para cumprir uma data.

## Seis pessoas e um pedido
O Banco Alameda é fictício, assim como as pessoas e os dois fornecedores, Nimbo e Cirro.

| Quem | O que faz | O que quer | O que teme |
|---|---|---|---|
| **Nadir** | é dona do projeto da plataforma de pagamentos; você trabalha com ela | uma plataforma que se sustente depois do lançamento | assinar números que não dependem dela |
| **Tadeu** | engenheiro; opera sistemas na Nimbo há oito anos e está na escala de plantão | a Nimbo, que ele conhece | voltar a ser iniciante, de madrugada, em um sistema de pagamentos |
| **Quitéria** | responde pela segurança | o Pix isolado, e acesso com prazo | um vazamento com o nome dela na aprovação |
| **Noemi** | cuida de compras e contratos | uma escolha que ela consiga justificar | assinar três anos sem saber sair |
| **Valdir** | coordena o plantão | gente descansada e um botão que funcione | um lançamento bonito que quebra o time |
| **Ingrid** | dirige a área de pagamentos | o lançamento em 1º de março | explicar ao conselho um segundo adiamento |

Leia a coluna do medo antes da coluna do pedido. Nenhum deles está errado, e os seis não cabem no mesmo desenho sem que alguém ceda.

## "Limite" quer dizer três coisas nesta sala
A palavra aparece em toda reunião do projeto, e cada pessoa ouve uma coisa. Separar as três evita metade das discussões.

| Limite | A pergunta | Quem pode mudar |
|---|---|---|
| **de capacidade** (cota) | quanto o fornecedor deixa usar? | o fornecedor, a pedido |
| **de erro** | quanto defeito aceitamos antes de voltar atrás? | quem responde pelo cliente e quem responde pela operação |
| **de acesso** | quem pode fazer o quê, onde e até quando? | a segurança, com quem pede |

Os três têm a mesma forma: um número, um dono e um custo dos dois lados. Apertado demais, trava quem trabalha. Folgado demais, deixa passar o que devia ter parado. Por isso se negociam. Só o que a norma fixa fica fora da mesa, e a próxima seção mostra que até isso precisa ser lido com cuidado.

## O que a norma tira da negociação
A Resolução CMN 4.893 pede, para a comunicação na rede do sistema financeiro, isolamento físico e lógico do ambiente Pix em relação aos demais sistemas, com instância dedicada e apartada quando se usa nuvem contratada. Pede também múltiplos fatores para acesso administrativo e veda que prestadores de serviço tenham acesso às chaves privadas usadas para assinar mensagens [@cmn4893, art. 3º-A].

Isso resolve uma discussão antes de ela começar: "colocar o Pix na conta que já existe" não é uma opção barata, é uma opção fora da regra. E abre outra: o que conta como "físico" em uma nuvem alugada é uma interpretação, e quem a faz é a área de conformidade, por escrito. A aula não é orientação jurídica. O hábito que ela ensina é separar em três listas o que é **exigido**, o que é **política da casa** e o que é **preferência**. Muita preferência se veste de exigência quando a reunião esquenta.

# imagine
## O ônibus não escolhe a garagem, e ninguém dirige sozinho
A linha nova da primeira passada acerta no essencial: medir, ensaiar vazio, começar com um ônibus só. Ela esconde três pessoas.

- **Quem vendeu os ônibus.** O modelo decide as peças, a oficina e quem sabe consertar. Trocar de fornecedor depois de três anos não é trocar de ônibus: é trocar de garagem.
- **Quem tem a chave do portão.** O ensaio das 5h só acontece se alguém abrir. Se o pedido chegar às 4h50, a culpa vai cair em quem guarda a chave.
- **Quem dirige na segunda semana.** O teste vazio mede a rua. Não mede o motorista no décimo dia seguido.

A analogia também engana em um ponto técnico. Um ônibus quebrado para em uma ladeira, e todo mundo vê. Uma versão ruim de software continua andando, com 1% de erro, e só aparece para quem contar.

# preveja
## "A nossa escolha foi técnica"
Pergunte a uma equipe por que escolheu uma tecnologia e virão atributos: desempenho, custo, escala. Klara Borowa e colegas perguntaram de um jeito mais aberto a 63 profissionais e entrevistaram 13. O motivo mais citado foi a facilidade de desenvolver, por 23 deles. Conhecimento prévio empatou com desempenho, com 14 cada, 22%. Portabilidade, que é poder sair, foi citada por 2 [@borowa2023, p. 8 e 9].

O estudo não trata a familiaridade como defeito. Ela é informação: quem conhece erra menos no começo. O problema é ela **não aparecer na ata**. Um critério que ninguém declara não pode ser pesado, nem contestado.

Há um segundo motivo que raramente se diz. Em outro levantamento, com 591 profissionais, 82% dos que tinham função técnica acreditavam que usar tecnologia em alta os torna mais atraentes para futuros empregadores, e 60% dos que contratam admitiram que a moda influencia as vagas [@fritzsch2021, p. 5]. É amostra de conveniência, e crença não é escolha. Repare, porém, no incentivo: a carreira de quem decide e o interesse da casa podem apontar para lados diferentes, sem má-fé de ninguém. No caso de Tadeu, o puxão é para o conhecido. No de outra pessoa, seria para o novo.

## "Um almoço não muda a minha opinião"
A Nimbo convidou Tadeu para um evento de três dias, com passagem e hotel, um mês antes da decisão. Ele contou a Nadir na mesma hora, e está convencido de que isso não pesa.

A medicina estudou uma versão pequena dessa cena. Entre quase 280 mil médicos dos Estados Unidos, quem recebeu **uma** refeição paga pelo fabricante de um remédio receitava aquele remédio mais do que os colegas. O valor médio da refeição era menor que vinte dólares. A razão de chances variou de 1,18 a 2,18 conforme o remédio [@dejong2016]. É associação: o fabricante pode convidar quem já receitava. Os autores dizem isso com todas as letras, e lemos só o resumo.

O estudo não prova que Tadeu será influenciado. Ele mostra que "eu não me deixo influenciar" não é uma medida. Como a dúvida não pode ser resolvida por dentro da cabeça de ninguém, resolva por fora: o banco paga a viagem, ou ela fica para depois da assinatura.

## "Vão dizer não"
Nadir adiou por duas semanas o pedido de acesso, porque tem certeza de que Quitéria vai recusar. A previsão tem um viés conhecido. Uma revisão de estudos em que participantes fizeram pedidos a mais de 14 mil desconhecidos encontrou que quem pede subestima em 48%, em média, a chance de ouvir sim. O motivo proposto é que quem pede não percebe como é incômodo recusar [@bohns2016].

Use com cuidado. Eram pedidos pequenos, cara a cara, e lemos o resumo. A tarefa de Quitéria inclui dizer não, o que muda a conta. E o próprio mecanismo traz um aviso ético: se as pessoas aceitam por constrangimento, **um sim arrancado na porta da sala vale pouco**. Peça cedo, por escrito, com espaço para a recusa. O que o estudo derruba é o adiamento por certeza.

## "Se der errado, a culpa vai ser de quem escolheu diferente"
Florian Artinger e colegas perguntaram a 950 gestores de uma administração pública sobre as dez decisões mais importantes do último ano. Em média, 2,5 delas tinham sido **defensivas**: a pessoa sabia qual opção era melhor para a organização e escolheu outra, que a protegia. A causa que mais se destacou foi o modo como a equipe trata o erro, procurando culpado ou procurando causa [@artinger2018]. Lemos o resumo. São respostas das próprias pessoas, em um só órgão público.

A escolha de fornecedor é o lugar natural desse fenômeno. Ficar com o mais conhecido raramente rende bronca. Por isso, a ata precisa de uma frase que torne a escolha defensável **em qualquer direção**: quais eram as opções, o que se sabia, quem decidiu e o que faria mudar.

# rodar
## Dezessete minutos na média, e vinte e dois por cento fora do prazo
O dossiê da primeira passada soma quatro etapas: perceber 5, decidir 5, crescer 4, conferir 3. Dá 17, e o limite é 20. Mas cada etapa varia, e o RTO é uma promessa sobre o dia ruim. Valdir fornece o que o plantão conhece de memória, em chances inventadas para a aula: em duas a cada dez vezes, decidir leva 12 minutos, porque é preciso achar alguém com autoridade.

Se as etapas são independentes, a distribuição do total é a **convolução** das distribuições: para cada total, somam-se os produtos das combinações que levam a ele. Com poucos valores, dá para fazer a conta exata.

```python rodar
from fractions import Fraction as F


def somar(a, b):
    c = {}
    for x, p in a.items():
        for y, q in b.items():
            c[x + y] = c.get(x + y, 0) + p * q
    return c


def dado(texto):
    """'3:5 5:3 11:2' = 3 min em 5 de 10 vezes, e assim vai."""
    pares = [t.split(":") for t in texto.split()]
    return {int(m): F(int(v), 10) for m, v in pares}


perceber = dado("3:4 5:4 9:2")
decidir = dado("2:5 5:3 12:2")
combinado = dado("1:8 3:2")
crescer = dado("3:5 4:3 6:2")
conferir = dado("2:4 3:4 5:2")


def relatorio(nome, etapas):
    total = {0: F(1)}
    for etapa in etapas:
        total = somar(total, etapa)
    media = sum(m * p for m, p in total.items())
    dentro = sum(p for m, p in total.items() if m <= 20)
    print(
        f"{nome}: média {float(media):.1f} min,",
        f"até 20 em {float(dentro):.1%},",
        f"pior {max(total)}",
    )


relatorio("alguém decide na hora", [perceber, decidir, crescer, conferir])
relatorio("decisão combinada    ", [perceber, combinado, crescer, conferir])
```

A média é a mesma do dossiê, perto de 17. E o prazo é cumprido em 77,8% das vezes. Uma soma de médias não informa o risco de estourar.

Agora a parte importante. O programa muda **uma** etapa, a decisão, e nada na infraestrutura. Se a autoridade para mudar de região for combinada antes, o prazo é cumprido em 98,6%. Nenhuma máquina nova compra isso.

```svg alt="Minutos até voltar, em quatro faixas. Decidindo na hora, 22% das vezes passam de 20 minutos. Com a decisão combinada antes, 1%" legenda="Barra cheia: alguém decide na hora. Barra vazada: decisão combinada antes. Olhe a última faixa, fora do prazo de 20 minutos. Chances inventadas."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M300 40V240" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="300" y="30" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">prazo: 20 min</text><path d="M16 212H384" stroke="#4b5b6b" stroke-width="2"/><rect x="22" y="172" width="34" height="40" rx="3" fill="#6aaeff"/><text x="39" y="166" font-size="15" text-anchor="middle" fill="#e6edf3">17%</text><rect x="64" y="99" width="34" height="113" rx="3" fill="#0f1419" stroke="#34d399" stroke-width="3"/><text x="81" y="93" font-size="15" text-anchor="middle" fill="#e6edf3">47%</text><text x="60" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">até 12</text><rect x="116" y="115" width="34" height="97" rx="3" fill="#6aaeff"/><text x="133" y="109" font-size="15" text-anchor="middle" fill="#e6edf3">40%</text><rect x="158" y="120" width="34" height="92" rx="3" fill="#0f1419" stroke="#34d399" stroke-width="3"/><text x="175" y="114" font-size="15" text-anchor="middle" fill="#e6edf3">38%</text><text x="154" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">13 a 16</text><rect x="210" y="163" width="34" height="49" rx="3" fill="#6aaeff"/><text x="227" y="157" font-size="15" text-anchor="middle" fill="#e6edf3">21%</text><rect x="252" y="180" width="34" height="32" rx="3" fill="#0f1419" stroke="#34d399" stroke-width="3"/><text x="269" y="174" font-size="15" text-anchor="middle" fill="#e6edf3">13%</text><text x="248" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6">17 a 20</text><rect x="304" y="159" width="34" height="53" rx="3" fill="#fb8b8b"/><text x="321" y="153" font-size="15" text-anchor="middle" fill="#e6edf3">22%</text><rect x="346" y="209" width="34" height="3" rx="3" fill="#0f1419" stroke="#fb8b8b" stroke-width="3"/><text x="363" y="203" font-size="15" text-anchor="middle" fill="#e6edf3">1%</text><text x="342" y="234" font-size="15" text-anchor="middle" fill="#fb8b8b">21 ou mais</text><rect x="40" y="258" width="16" height="16" rx="2" fill="#6aaeff"/><text x="62" y="271" font-size="15" fill="#e6edf3">decide na hora</text><rect x="212" y="258" width="16" height="16" rx="2" fill="#0f1419" stroke="#34d399" stroke-width="3"/><text x="236" y="271" font-size="15" fill="#e6edf3">combinado antes</text></svg>
```

O que separa a primeira linha da segunda é uma conversa de meia hora entre Valdir e Ingrid. Hoje, só ela pode autorizar a mudança de região, porque a volta custa caro e aparece para os clientes. Ela tem razão em querer controlar. Ele tem razão em não querer acordar uma diretora às 3h para confirmar o que o painel mostra.

O acordo que os dois fecham: a pessoa de plantão decide sozinha **quando três condições escritas forem verdadeiras** (duas zonas com erro acima do limite por 3 minutos, espera morna saudável, nenhuma mudança de dados em curso). Fora delas, liga. Ingrid recebe a mensagem no mesmo minuto e não questiona a decisão naquela noite. O custo é real: em algum momento, alguém vai mudar de região sem precisar, e a diretora terá de sustentar em público uma decisão que não tomou.

O modelo supõe etapas independentes. Em uma pane grande elas não são: quem demora a perceber costuma demorar a conferir. Trate os 98,6% como teto até o ensaio medir.

## Quantas zonas? A conta tem um fundo de vale
A primeira passada mostrou que três zonas, com capacidade para perder uma, pedem 50% a mais. De onde vem esse número, e por que não quatro zonas?

::: teorema A folga para perder uma zona
Com pico $P$ e $N \ge 2$ zonas iguais, cada zona precisa de $P/(N-1)$ para que as $N-1$ restantes atendam tudo. A capacidade ligada é $P\,\frac{N}{N-1}$, e a folga é $\frac{1}{N-1}$ do pico. Se cada unidade de capacidade custa $c$ e cada zona tem um custo fixo $f$, o custo $C(N) = cP\frac{N}{N-1} + fN$ tem mínimo, com $N$ tratado como número real, em $N^* = 1 + \sqrt{cP/f}$.
:::

::: demonstracao
Perdida uma zona, sobram $N-1$, e a condição $(N-1)\,x \ge P$ dá $x \ge P/(N-1)$. A folga é $\frac{N}{N-1} - 1 = \frac{1}{N-1}$. Para o mínimo, escreva $\frac{N}{N-1} = 1 + \frac{1}{N-1}$. Então $C'(N) = -\frac{cP}{(N-1)^2} + f$, que é zero quando $(N-1)^2 = cP/f$. A segunda derivada, $\frac{2cP}{(N-1)^3}$, é positiva para $N > 1$, e o ponto é um mínimo.
:::

```python rodar
from math import sqrt

PICO, POR_MIL, FIXO = 3000, 20, 9


def custo(zonas):
    """Milhares por mês: capacidade para perder uma zona,
    mais o fixo de cada zona."""
    ligada = PICO / (zonas - 1) * zonas
    return ligada / 1000 * POR_MIL + FIXO * zonas


for zonas in (2, 3, 4, 5, 6):
    sobra = zonas / (zonas - 1) - 1
    print(f"{zonas} zonas: folga {sobra:4.0%},", f"custo {custo(zonas):6.1f} mil")
A = PICO / 1000 * POR_MIL
print("mínimo da curva perto de", round(1 + sqrt(A / FIXO), 2))
```

Quatro zonas saem 1 mil mais baratas que três, menos de 1%. O fundo do vale é raso, e aí a conta deixa de mandar. A equipe já opera três, a região escolhida oferece três, e Valdir teria uma a mais para ensaiar. Fica em três, e o dossiê diz por quê: **quando a diferença é menor que o erro da estimativa, decida pelo que as pessoas conseguem operar**.

A capacidade precisa estar ligada antes da queda. A documentação da AWS chama isso de estabilidade estática e dá o motivo: criar máquinas no meio da falha depende do plano de controle, que pode estar com problema na mesma hora [@awsestatica2026].

## O limite de 0,5% de erro foi escolhido por quem?
Ingrid prefere um limite folgado, para o lançamento não parar à toa. Valdir prefere um apertado, porque quem atende a consequência é ele. A discussão andou uma semana em círculos, até alguém fazer a conta.

Uma versão boa erra 0,1% por motivos que não são dela. A ruim erra 1%. Olham-se $n$ pedidos, e a publicação para se os erros passarem do limite. Há dois jeitos de se enganar: parar uma versão boa e deixar passar uma ruim. Os dois saem da distribuição binomial.

```python rodar
from math import exp, lgamma, log


def ate(k, n, p):
    """Chance de no máximo k erros em n pedidos."""

    def um(i):
        return exp(
            lgamma(n + 1) - lgamma(i + 1) - lgamma(n - i + 1) + i * log(p) + (n - i) * log(1 - p)
        )

    return sum(um(i) for i in range(k + 1))


BOM, RUIM = 0.001, 0.010
print("pedidos | limite | para à toa | deixa passar")
for n in (200, 1000, 5000):
    for limite in (0.002, 0.005):
        k = int(n * limite)
        a_toa = 1 - ate(k, n, BOM)
        escapa = ate(k, n, RUIM)
        print(f"{n:7} | {limite:6.1%} | {a_toa:10.2%} |", f"{escapa:12.2%}")
```

Leia a tabela por par de linhas. Com 200 pedidos, qualquer limite é ruim: o de 0,5% deixa passar a versão defeituosa quatro vezes em dez. Com 5.000, os dois limites acertam quase sempre. **Eles estavam brigando pelo limite, e o que decidia era o número de pedidos observados.**

A célula da primeira onda recebe 150 pedidos por segundo no pico, e 5.000 levam 33 segundos. Às 4h, com 1% desse tráfego, levam perto de 56 minutos. O acordo muda de forma: o limite fica em 0,5%, como Ingrid queria, e a onda só avança depois de 5.000 pedidos, como Valdir precisava. O custo é a pressa: publicar de madrugada, que parecia mais seguro, ficou bem mais lento.

Dois avisos. O modelo supõe erros independentes, e erros reais vêm em rajada, então 5.000 pedidos informam menos do que parece. E alguns defeitos não são de erro, e sim de valor: uma cobrança em dobro responde "sucesso".

## Onda protege só de quem aparece a tempo
Quanto esperar entre as ondas? Depende de quando o defeito aparece.

```python rodar
CELULAS, PEDIDOS_MIN = 20, 180_000


def expostos(ondas, espera, demora):
    """Pedidos que passam por uma versão ruim até a volta.
    O defeito aparece `demora` minutos depois da primeira onda."""
    total = 0
    for i, celulas in enumerate(ondas):
        comeco = i * espera
        fim = min(comeco + espera, demora)
        if i == len(ondas) - 1:
            fim = demora
        if fim > comeco:
            total += (fim - comeco) * celulas / CELULAS
    return round(total * PEDIDOS_MIN)


for demora in (5, 45):
    print(f"defeito visível em {demora} min")
    for nome, ondas, espera in [
        ("tudo de uma vez   ", [20], 0),
        ("1-3-10-20, 10 min ", [1, 3, 10, 20], 10),
        ("1-3-10-20, 60 min ", [1, 3, 10, 20], 60),
    ]:
        n = f"{expostos(ondas, espera, demora):>9,}"
        print(f"  {nome} {n.replace(',', '.')}")
```

Se o defeito aparece em 5 minutos, a primeira onda resolve, e esperar mais não ajuda. Se ele leva 45 minutos, esperas de 10 deixam passar 3,96 milhões de pedidos, quase metade do que passaria sem onda nenhuma. Esperas de uma hora reduzem a 405 mil.

A Microsoft descreveu o sistema que decide sobre as publicações do Azure. A maioria dos problemas catastróficos aparecia na primeira hora, e o texto mostra um caso percebido mais de 32 horas depois. Por isso o sistema olha duas janelas, uma rápida e outra de 30 dias [@li2020, p. 5 e 6 do arquivo]. O artigo conta ainda como a confiança se formou: as equipes passaram de desconfiar das decisões da ferramenta a exigi-las, e os autores apontam o alarme falso como o que faz as pessoas deixarem de ouvir [@li2020, p. 3 do arquivo]. É o relato de quem construiu.

Uma espera de uma hora entre quatro ondas leva a publicação a três horas, mais a última observação. Ingrid pergunta se precisa de tudo isso em toda mudança. Não precisa: Nadir propõe esperas curtas para troca de texto e longas para o que toca em saldo. Quem classifica é quem publica, e uma segunda pessoa confere.

# linhas
## Pedir acesso como quem escreve um contrato
Para medir as ondas, Nadir precisa ler métricas e registros do ambiente de ensaio do Pix. O caminho oficial leva dez dias. O lançamento é em cinco semanas, e ela já perdeu duas esperando coragem.

| Caminho | O que ganha | O que custa |
|---|---|---|
| Pedir "acesso de administradora ao ambiente", que resolve tudo | um pedido só | Quitéria recusa, com razão, ou aprova e fica com um risco que ninguém dimensionou |
| Usar a conta de Valdir, "só hoje" | começa agora | o registro mente sobre quem fez o quê; se algo acontecer, a responsabilidade cai nele |
| Pedir ações, lugar e prazo exatos, com a prova de que o resto continua fechado | um pedido que Quitéria consegue ler em dois minutos | Nadir precisa descobrir antes o que realmente usa; se esquecer algo, pede de novo |

A segunda opção é a mais comum, e a aula é clara: não faça. Além de quebrar a regra da casa, ela tira de Valdir a proteção que o registro dá a ele.

O terceiro caminho cabe em um programa pequeno. Ele simula uma política e não é a de nenhum fornecedor.

```python rodar
from datetime import datetime, timedelta

INICIO = datetime(2027, 2, 1, 9, 0)
PEDIDO = {
    "quem": "nadir",
    "acoes": {"ler-metrica", "ler-registro"},
    "onde": "pix-ensaio/",
    "ate": INICIO + timedelta(hours=8),
}


def pode(pedido, quem, acao, recurso, quando):
    return (
        quem == pedido["quem"]
        and acao in pedido["acoes"]
        and recurso.startswith(pedido["onde"])
        and INICIO <= quando < pedido["ate"]
    )


as_11, as_18 = INICIO.replace(hour=11), INICIO.replace(hour=18)
casos = [
    (True, "nadir", "ler-metrica", "pix-ensaio/fila", as_11),
    (False, "nadir", "assinar", "pix-ensaio/fila", as_11),
    (False, "nadir", "ler-registro", "pix/fila", as_11),
    (False, "nadir", "ler-metrica", "pix-ensaio/fila", as_18),
    (False, "tadeu", "ler-metrica", "pix-ensaio/fila", as_11),
]
for espera, quem, acao, recurso, quando in casos:
    deu = pode(PEDIDO, quem, acao, recurso, quando)
    assert deu == espera, (quem, acao, recurso)
    print("sim" if deu else "não", quem, acao, recurso, f"{quando:%Hh}")
```

As quatro linhas do pedido são quem, o que, onde e até quando. O que o torna bom são as **quatro recusas** testadas: assinar, ler produção, usar depois das 18h, usar por outra pessoa. Quem pede mostra que já pensou no que poderia dar errado. Quem aprova não precisa imaginar sozinha.

O texto que acompanha é curto: "Quitéria, preciso medir as ondas do ensaio do Pix no dia 1º de fevereiro, das 9h às 17h. O pedido abaixo só lê, só no ensaio, e acaba sozinho. Testei quatro coisas que ele não deixa fazer. O que falta para você se sentir tranquila? Se for melhor eu olhar junto com alguém do seu time, também serve."

Quitéria responde com uma condição que Nadir não tinha visto: os registros do ensaio podem conter chaves Pix de funcionários que fizeram testes, e isso é dado pessoal. O acesso sai em um dia, com os campos mascarados. **A objeção melhorou o pedido.** Por isso ele começa pela pergunta, e não pela pressa.

## O que se sabe sobre as pessoas dos dois lados do balcão
**Do lado de quem pede.** Iacovos Kirlappos, Simon Parkin e Angela Sasse analisaram 118 entrevistas em uma empresa multinacional grande. Todas as pessoas mostravam saber que a informação do seu trabalho importa, e 108 contaram medidas que tomavam por conta própria para protegê-la. Quando a regra oficial não cabia no trabalho, inventavam outra, com participação da chefia direta. Os autores chamam isso de segurança na sombra. Ela não vem de descaso, e mesmo assim protege mal: cada time inventa a sua, e a área oficial não fica sabendo [@kirlappos2014, p. 3, 5 e 6].

**Do lado de quem aprova.** Jonas Hielscher e colegas entrevistaram 14 gestores e consultores de segurança, com vinte anos de experiência em média, ligados a organizações de língua alemã. Eles sabiam que a segurança atrapalha o trabalho e que isso cria risco. Quase não mediam esse atrito, e diziam não ter espaço para tratá-lo, porque são cobrados por conformidade [@hielscher2023, p. 1, 7 e 9]. O estudo não pode ser generalizado, e os próprios autores avisam. Ele muda a leitura da cena: quando Quitéria parece rígida, pode estar presa a um indicador que ninguém negociou com ela.

**O descontentamento é parte da segurança.** Rodrigo Hickmann Klein, em dissertação na PUCRS, encontrou relação entre o descontentamento de quem usa os sistemas e o comportamento seguro [@klein2014]. Lemos o resumo, que não diz o tamanho.

A consequência de desenho: o prazo de dez dias é um controle de segurança **ruim**, e isso se demonstra a Quitéria no idioma dela. Cada dia de fila empurra gente para a conta emprestada. Nadir propõe uma trilha rápida, de um dia, para pedidos que só leem, só no ensaio e expiram sozinhos, com revisão mensal por amostra. Quitéria aceita por dois meses, e diz que encerra se achar um pedido mal classificado. É justo.

## Dizer em voz alta "eu prefiro"
Agora o fornecedor. Noemi pede um placar. A equipe combina cinco critérios, com pesos antes das notas, e chega a isto.

```python rodar
from fractions import Fraction as F

NOTAS = {
    "volta em 20 min": (4, 4),
    "instância apartada": (4, 4),
    "custo em 3 anos": (3, 4),
    "sair em 6 meses": (2, 4),
    "time já opera": (5, 2),
}
PESOS = {
    "volta em 20 min": 30,
    "instância apartada": 25,
    "custo em 3 anos": 20,
    "sair em 6 meses": 10,
    "time já opera": 15,
}


def placar(pesos):
    soma = sum(pesos.values())
    return [F(sum(pesos[c] * NOTAS[c][i] for c in pesos), soma) for i in (0, 1)]


nimbo, cirro = placar(PESOS)
print(f"Nimbo {float(nimbo):.2f}  Cirro {float(cirro):.2f}")
for criterio in PESOS:
    outros = {c: p for c, p in PESOS.items() if c != criterio}
    a, b = placar(outros)
    ganha = NOTAS[criterio][0] - NOTAS[criterio][1]
    if ganha == a - b or (a - b) * ganha >= 0:
        print(f"{criterio:20} nenhum peso troca o primeiro")
        continue
    w = (b - a) / (b - a + ganha)
    print(f"{criterio:20} empata com peso {float(w):.0%}")
```

A Nimbo ganha por 3,75 a 3,70. Uma ata apressada escreveria "vencedora: Nimbo". Leia as linhas seguintes. Para cada critério, o programa pergunta: com que peso as duas empatariam, se os outros mantivessem a proporção entre si? O critério "o time já opera" pesa 15% e empata com 14%. **A decisão inteira está apoiada em um ponto percentual da familiaridade.** Como a conta funciona: se $D$ é a vantagem nos outros critérios e $G$ a vantagem no critério examinado, o placar é $(1-w)D + wG$, e ele vale zero em $w = D/(D-G)$.

```svg alt="Reta da vantagem da Nimbo conforme o peso da familiaridade. Abaixo de 14% ganha a Cirro; acima, a Nimbo. A equipe usou 15%" legenda="Ande para a direita: quanto mais peso para o que o time já opera, mais a Nimbo ganha. O ponto usado está colado ao empate."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="50" y="36" width="330" height="94" fill="#16304f" fill-opacity=".5"/><rect x="50" y="130" width="330" height="86" fill="#123a2e" fill-opacity=".6"/><text x="62" y="60" font-size="16" fill="#6aaeff" font-weight="700">ganha a Nimbo</text><text x="368" y="204" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">ganha a Cirro</text><path d="M50 130H380" stroke="#a9b7c6" stroke-width="2"/><path d="M50 201L380 44" stroke="#facc15" stroke-width="4"/><circle cx="199" cy="130" r="6" fill="#0f1419" stroke="#facc15" stroke-width="3"/><circle cx="215" cy="122" r="6" fill="#facc15"/><text x="189" y="120" font-size="15" text-anchor="end" fill="#facc15">empate: 14%</text><text x="225" y="152" font-size="15" fill="#e6edf3">usado: 15%</text><text x="50" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><text x="380" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">30%</text><text x="215" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">peso de “o time já opera”</text></svg>
```

Nadir poderia usar isso para vencer Tadeu na reunião. Em vez disso, mostra a ele antes: "a Nimbo ganha porque você a conhece. Isso é um motivo de verdade, e quero escrevê-lo assim. Me ajuda a pôr um preço nele?".

Tadeu relaxa um pouco. Ele esperava ouvir que era apegado. E põe o preço: "três meses até eu atender a Cirro de madrugada sem medo. E eu não quero ser a única pessoa que sabe". A segunda frase era a mais importante da semana, e ninguém a teria ouvido em um debate sobre qual nuvem é melhor.

Há uma técnica para isso, testada em pequena escala. Borowa e colegas treinaram arquitetos a listar desvantagens da própria solução, considerar mais de uma opção e nomear riscos. Em 16 pares comparados, a parcela de frases enviesadas caiu de 50% para 23%. O treino reduziu a fixação na primeira ideia e o otimismo; não reduziu de forma detectável a busca por confirmação. E em dois dos pares o resultado piorou [@borowa2025, p. 6 a 8 do arquivo]. A amostra é pequena, e cada par compara duas pessoas diferentes. Trate como indício.

Nadir aplica a versão de vinte minutos: Tadeu escreve o melhor argumento **pela Cirro**, e quem prefere a Cirro escreve o melhor pela Nimbo. Os dois assinam embaixo do texto que não queriam escrever.

## A decisão, e o que ela custou
O banco fica com a Nimbo, por três anos. A ata diz: "o que decidiu foi a experiência do time, que vale cerca de três meses. Nos critérios de custo e de saída, a Cirro foi melhor". Três condições transformam a fraqueza em trabalho com dono.

1. **A saída é testada.** Uma vez por trimestre, alguém que não é Tadeu restaura os dados e sobe o serviço mínimo fora da Nimbo. Se levar mais de seis meses de trabalho estimado, o assunto volta à diretoria.
2. **O conhecimento é dividido.** Duas pessoas acompanham Tadeu no plantão até junho.
3. **A viagem é paga pelo banco**, ou não acontece. Noemi escreve isso para todos os fornecedores, e não como recado a Tadeu.

**O que se perdeu.** O custo menor da Cirro nos três anos. A chance de outras pessoas aprenderem algo novo, que uma delas queria muito e disse isso. E Tadeu perdeu o conforto de ser indispensável, que ele não chamaria de conforto.

O tamanho da corda merece um número de fora. O regulador britânico da concorrência concluiu que menos de 1% dos clientes trocam de nuvem a cada ano, e apontou barreiras técnicas e as taxas para tirar os dados [@cma2025, p. 5]. Isso pode ser satisfação, e pode ser prisão; o número não separa os dois. Ricardo Ramos de Oliveira, em tese na USP, atacou uma fatia do problema: uma camada que permite trocar o fornecedor de testes sem reescrever os testes [@oliveira2017]. Camadas assim também prendem, só que a quem as mantém. A medida da corda, por tipo, está em [aula:lockin].

## A cota não aparece no desenho, e pode parar o lançamento
Faltam 4.500 por segundo de capacidade, e a conta nova nasce com permissão para 1.500, em números inventados. A folga para perder uma zona, que a teoria pediu, só existe se o fornecedor deixar ligá-la.

Aumentar uma cota é uma negociação com fila. Na AWS, por exemplo, a documentação diz que aumentos pequenos costumam ser aprovados de forma automática, que os grandes vão para o suporte e levam tempo, que podem ser negados ou aprovados **em parte**, e que não recebem prioridade [@awscota2026]. Outros fornecedores têm regras próprias, e a da Nimbo é ficção.

Quatro coisas fazem o pedido andar, na prática da autora:

- **O número com a conta ao lado.** "3.000 de pico, três zonas, perda de uma: 4.500", e não "precisamos de mais".
- **A data em que você precisa testar**, que é antes da data do lançamento.
- **O que faremos se vier metade.** Com 3.000 ligados, o banco lança sem folga para perder uma zona. É Ingrid quem aceita esse risco, e não a equipe em silêncio.
- **A mesma pergunta para a segunda região.** A espera morna cresce em 4 minutos no papel. Se a cota de lá for de 1.500, ela para em um terço.

Repare na última. O número de 4 minutos do dossiê supunha uma permissão que ninguém tinha pedido.

## A mesa: juntar os assuntos em vez de brigar por um
Na penúltima semana, tudo que falta depende de duas pessoas. Ingrid quer a data. Quitéria quer o isolamento terminado e revisado, e a revisão leva até 10 de março. Discutir só a data tem um vencedor e um perdedor. Nadir põe quatro assuntos na mesa.

| Assunto | Ingrid | Quitéria | O acordo |
|---|---|---|---|
| data | 1º de março, muito importante | depois da revisão | primeira onda em 1º de março, com uma célula e só funcionários; clientes a partir da revisão |
| isolamento | indiferente ao método | inegociável | conta própria pronta antes de qualquer pagamento |
| acesso ao ensaio | rápido | com prazo e registro | trilha de um dia, por dois meses |
| quem para a publicação | quer ser consultada | quer que qualquer um possa parar | parar é livre; retomar pede duas pessoas |

Ingrid tem o que contar em 1º de março. Quitéria não assina nada antes da revisão. A linha do isolamento não foi trocada por nada: **o que é exigência não entra como moeda**. A teoria da troca entre assuntos está em [aula:negociar].

Há uma dificuldade que a mesa entre áreas tem e a de duas pessoas não tem: cada uma responde a um grupo que não está na sala. Hillie Aaldering e Shirli Kopelman estudaram representantes com grupos que pediam cooperação ou dureza. Quando os dois grupos eram do mesmo tipo, os cooperativos chegavam a resultados melhores. Quando um representante de grupo cooperativo enfrentava um de grupo duro, ficava com menos [@aaldering2021]. São experimentos com pessoas em papel de representante, e não áreas reais de uma empresa.

Isso muda a preparação. Antes da reunião, Nadir pergunta a cada uma: "o que você vai precisar contar ao seu time quando sair daqui?". A Ingrid: que a data foi mantida. A Quitéria: que ninguém passou por cima da revisão. O acordo é escrito com essas duas frases dentro. Isso não é truque: as duas são verdadeiras. Se uma delas não fosse, a frase seria uma armadilha para a pessoa que a repetisse.

## Um degrau acima
Quem é **principal** nota que o projeto inteiro dependeu de três limites pedidos tarde. Ela propõe que toda iniciativa comece com uma página de limites: capacidade, erro e acesso, cada um com dono, número de hoje, número necessário e dias de espera. E cuida para que a preferência de quem opera tenha um lugar legítimo na decisão, para não precisar se disfarçar.

Quem é **diretora** olha para o prazo de dez dias e para o indicador de Quitéria. Se a segurança só é cobrada por conformidade e produto só por data, as duas vão se encontrar sempre no fim, cansadas. Ela põe uma meta comum às duas áreas e aceita, em público, que o plantão decida às 3h sem ligar para ela.

# quebre
## A rede estava fechada, e a porta era outra
O conserto da primeira passada tirou o Pix do hub, e o `assert` passou a vigiar as rotas. Duas semanas depois, Quitéria faz uma pergunta: "quem pode **publicar** no Pix?". O programa agora junta dois tipos de caminho: por rede e por papel, isto é, quem pode assumir a identidade de quem.

```python rodar
import networkx as nx

g = nx.DiGraph()
rede = [("cobranca", "hub"), ("relatorios", "hub"), ("entrada", "pix")]
papel = [("cobranca", "esteira"), ("esteira", "publicador"), ("publicador", "pix")]
g.add_edges_from(rede, por="rede")
g.add_edges_from(papel, por="papel")

so_rede = nx.DiGraph(rede)
print("pela rede:", sorted(nx.ancestors(so_rede, "pix")))
print("por tudo: ", sorted(nx.ancestors(g, "pix")))
caminho = nx.shortest_path(g, "cobranca", "pix")
for a, b in zip(caminho, caminho[1:]):
    print(f"  {a} -> {b} ({g[a][b]['por']})")
corte = nx.minimum_edge_cut(g, "cobranca", "pix")
print("arestas a cortar:", len(corte))
```

Pela rede, só a entrada alcança o Pix, como antes. Pelos papéis, a cobrança também alcança: ela dispara a esteira de publicação, a esteira assume o papel de publicador, e o publicador escreve no Pix. O teste antigo está verde e o isolamento está furado.

```svg alt="A cobrança não tem rota de rede até o Pix. Ela dispara a esteira, que assume o papel de publicador, que escreve no Pix" legenda="Linha cinza cortada: a rede, fechada. Linha vermelha: os papéis, abertos. O teste da primeira passada só olhava a cinza."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="14" y="34" width="110" height="40" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="69.0" y="60" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">cobrança</text><rect x="284" y="34" width="102" height="40" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="335.0" y="60" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Pix</text><rect x="14" y="160" width="110" height="40" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="69.0" y="186" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">esteira</text><rect x="230" y="160" width="130" height="40" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="295.0" y="186" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">publicador</text><path d="M126 54H186M222 54H280" stroke="#a9b7c6" stroke-width="3"/><path d="M194 42l20 24M214 42l-20 24" stroke="#34d399" stroke-width="4"/><text x="204" y="30" font-size="15" text-anchor="middle" fill="#a9b7c6">rede</text><path d="M69 76V152" stroke="#fb8b8b" stroke-width="3"/><path d="M69 158l-6-12h12z" fill="#fb8b8b"/><text x="80" y="122" font-size="15" fill="#fb8b8b">dispara</text><path d="M126 180H222" stroke="#fb8b8b" stroke-width="3"/><path d="M228 180l-12-6v12z" fill="#fb8b8b"/><text x="176" y="170" font-size="15" text-anchor="middle" fill="#fb8b8b">assume</text><path d="M332 158V84" stroke="#fb8b8b" stroke-width="3"/><path d="M332 78l-6 12h12z" fill="#fb8b8b"/><text x="322" y="122" font-size="15" text-anchor="end" fill="#fb8b8b">escreve</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M69 76V180H332V80"/></circle><text x="200" y="240" font-size="15" text-anchor="middle" fill="#e6edf3">sem rota, e com caminho</text></svg>
```

O que o programa calcula é o **fecho transitivo**: o conjunto dos nós com algum caminho até o alvo. Uma aresta que falta no modelo apaga caminhos sem deixar pista. Por isso, uma prova de alcance vale para o modelo, e o modelo precisa vir de uma fotografia completa da configuração, e não da memória de alguém. A AWS construiu uma ferramenta desse tipo para redes, que traduz a configuração em lógica e responde a perguntas como "alguma máquina é alcançável da internet por esta porta?" [@backes2019, p. 234]. Ela cobre a rede. Os papéis exigem outra especificação.

A última linha do programa diz que, para separar a cobrança do Pix, uma aresta é suficiente. Mas não diz **qual**, e aí volta a conversa entre pessoas. Cortar "cobrança dispara a esteira" atrasa o time da cobrança, que nem sabia do problema. Cortar "publicador escreve no Pix" para o Pix. Nadir propõe uma esteira separada para o Pix, com duas pessoas aprovando. O time da cobrança não perde nada, e a equipe do Pix ganha um trabalho a mais, para sempre. É o preço certo no lugar certo: paga quem tem o ambiente protegido.

E como contar? "A cobrança podia publicar no Pix" vira, no corredor, "a cobrança tentou publicar no Pix". A mensagem diz: "a nossa esteira compartilhada permitia isso desde o começo; não há sinal de uso, e o caminho foi fechado hoje".

## Um placar que chega ao resultado combinado
O placar pode ser usado de trás para a frente. Se alguém quer a Nimbo, acrescenta critérios parecidos com "o time já opera": "tempo até o primeiro ambiente", "ferramentas já compradas", "documentação interna". Cada um é verdadeiro. Os quatro medem quase a mesma coisa, e a familiaridade passa de 15% para 40% sem que ninguém escreva 40.

Três defesas, em ordem de custo. **Pesos antes das notas**, com data. **Critérios sem parentesco**: se dois sobem e descem juntos por construção, junte-os. **O limiar na ata**: a frase "empata com 14%" permite a qualquer leitor julgar a folga. A história de como pesos são construídos para favorecer alguém está em [aula:ponderar].

A falha oposta também existe. Uma equipe tão preocupada em parecer neutra que escolhe a opção que ninguém sabe operar, "porque o placar mandou". O placar não atende o telefone às 3h.

## Quando o não demora, aparece outro sim
Imagine que Nadir não tivesse insistido, e o acesso levasse os dez dias. Valdir, com boa intenção, exporta os registros do ensaio para uma planilha compartilhada. Nadir trabalha a semana inteira. As chaves Pix dos funcionários ficam em um arquivo que cinquenta pessoas podem abrir.

Ninguém foi irresponsável por desprezo. É o padrão das 118 entrevistas: a proteção inventada pelo time parece suficiente a quem a inventou, e ninguém de fora sabe que ela existe [@kirlappos2014, p. 6]. Se você achar uma dessas, **não comece pela bronca**. Feche o acesso ao arquivo, avise a segurança e a área de privacidade no mesmo dia, porque dado pessoal exposto tem regra e prazo, e só depois pergunte o que tornou o caminho oficial impossível. Se a primeira pergunta for "quem fez isso?", a próxima planilha terá um nome menos óbvio.

## O que esses estudos não garantem
Não encontramos, nesta busca, estudo que observe a escolha real de um fornecedor de nuvem e meça quanto a preferência pessoal pesou. O que há são questionários, entrevistas e um experimento pequeno com arquitetos. A ponte do almoço dos médicos para a viagem de Tadeu é da aula, assim como a dos pedidos a desconhecidos para o pedido a Quitéria. Os experimentos com representantes usam papéis distribuídos por quem pesquisa. E os números do programa das ondas saem de um modelo em que os erros são independentes, o que raramente é verdade em produção. Use a pesquisa para fazer perguntas melhores, e o ensaio para responder.

# agora
## Exercícios
::: exercicio 1. Perder duas zonas
Um serviço tem pico de 2.400 por segundo e quatro zonas. Quanto cada zona precisa ter ligado para aguentar a perda de uma? E de duas? Generalize para perder $k$ de $N$ e calcule a folga. Quem deveria decidir entre $k = 1$ e $k = 2$?
:::

::: solucao
Perder uma: $2400/3 = 800$ em cada, 3.200 no total, folga de 33%. Perder duas: $2400/2 = 1200$ em cada, 4.800 no total, folga de 100%. Em geral, cada zona precisa de $P/(N-k)$, e a folga é $\frac{N}{N-k} - 1 = \frac{k}{N-k}$. A conta é da engenharia. A escolha de $k$ é de quem responde pelo prejuízo de parar e pelo custo de não parar, porque troca dinheiro certo todo mês por um risco raro.
:::

::: exercicio 2. Onde comprar minutos
Duas etapas: perceber leva 4 minutos em metade das vezes e 10 na outra metade; restaurar leva 6 ou 12, também meio a meio. O limite é 18. Calcule a chance de cumprir. Você pode pagar para que perceber leve sempre 4, ou para que restaurar leve sempre 9. Qual escolhe?
:::

::: solucao
Os totais são 10, 16, 16 e 22, cada um com chance $1/4$. O prazo é cumprido em 75%. Perceber sempre em 4: totais 10 e 16, 100%. Restaurar sempre em 9: totais 13 e 19, 50%. A segunda opção **mantém a média** de 9 e piora o resultado, porque tirou a variação que ajudava. Olhe a chance de cumprir, e não a média da etapa.
:::

::: exercicio 3. O critério que segura a decisão
Duas opções, A e B. Nos outros critérios, com os pesos renormalizados, B vence por 0,30. No critério "contrato já assinado", A vence por 2,70. Com que peso as duas empatam? A equipe usou 12%. O que você escreve na ata?
:::

::: solucao
$w = 0{,}30/(0{,}30 + 2{,}70) = 10\%$. Com 12%, A vence. A ata: "A vence por causa do contrato já assinado; com peso abaixo de 10%, B venceria. O contrato acaba em 14 meses, e a comparação será refeita com 6 meses de antecedência". A segunda frase importa mais que a primeira: esse critério tem data para perder o valor.
:::

::: exercicio 4. Resposta escrita: o pedido de acesso
Você precisa investigar por que relatórios de um cliente saem com valores errados. A pessoa da segurança é ocupada e já recusou dois pedidos do seu time. Escreva o pedido, em até seis frases.
:::

::: solucao
Uma versão: "Preciso achar por que o relatório do cliente 214 sai com o total errado; ele tem reunião com a gente na quinta. O que peço é leitura de três tabelas, só as linhas desse cliente, sem as colunas de nome e documento, até quarta às 18h. Não preciso gravar nada nem ver outros clientes, e testei em uma cópia que a regra recusa os dois casos. Sei que dois pedidos nossos foram recusados; se o motivo se repetir aqui, me diga e eu mudo o desenho. Se for melhor alguém do seu time rodar as consultas e me passar o resultado, também resolve. Você consegue me responder até amanhã ao meio-dia, mesmo que seja 'falta isto'?"

**Correção, de 0 a 5.** Diz para que serve, com data real (1). Limita ação, lugar e prazo (1). Mostra o que fica de fora, com teste (1). Oferece um caminho em que você nem recebe o acesso (1). Reconhece o histórico e pede resposta com hora, sem ameaçar subir o assunto (1). Fica com no máximo 2 quem pede "acesso temporário de administração", ainda que com ótima educação.
:::

::: exercicio 5. Resposta falada: a sua própria preferência
Na reunião de escolha, alguém diz: "você só defende a opção B porque quer aprender B". É meio verdade. Responda em até 45 segundos.
:::

::: solucao
Uma versão: "Em parte, sim, eu gostaria de aprender B, e é bom isso estar dito. Então não use a minha nota sozinha. O que sustenta B sem mim são dois itens: o custo em três anos e o teste de saída, que a Lia fez. O que pesa contra é que ninguém aqui opera B, inclusive eu, e isso são uns quatro meses. Se vocês derem mais valor aos quatro meses, A é a escolha certa, e eu trabalho nela. Posso ler o melhor argumento a favor de A antes de votar?"

**Correção, de 0 a 5.** Admite a parte verdadeira sem se humilhar (1). Separa o que se sustenta sem a sua opinião (2). Diz o custo da própria opção (1). Mostra o que faria mudar e aceita perder (1). "Isso é um ataque pessoal" perde pontos, mesmo quando o tom foi ruim: o tom se conversa depois, em particular.
:::

::: exercicio 6. Resposta escrita: o limite entre duas áreas
A área comercial quer que a publicação só pare com 2% de erro; o atendimento quer 0,1%. Vocês têm 800 pedidos por hora na primeira célula. Escreva a proposta de acordo, em até seis frases.
:::

::: solucao
Uma versão: "Com 800 pedidos por hora, 0,1% é menos de um erro por hora, e uma falha qualquer pararia a publicação. Já 2% são 16 pessoas por hora com problema antes de alguém agir. Proponho parar com 0,5%, medido em pelo menos 2.400 pedidos, o que dá três horas na primeira célula. Se houver qualquer cobrança em dobro, paramos na primeira, sem esperar a conta. O comercial ganha uma publicação que não para por acaso, e o atendimento, a certeza de que um defeito real não chega à segunda célula. Revemos juntos depois de cinco publicações, com o número de paradas à toa e de defeitos que passaram."

**Correção, de 0 a 5.** Traduz os dois percentuais em pessoas ou pedidos (1). Mostra que a quantidade observada conta tanto quanto o limite (1). Trata separado o defeito que não admite tolerância (1). Diz o que cada área ganha e o que cede (1). Marca revisão com uma medida (1). A média entre 2% e 0,1%, sem explicação, vale zero nos dois primeiros itens.
:::

::: exercicio 7. Qualificação: a central de vagas
Caso fictício. Uma cooperativa de transporte escolar de 80 cidades vai trocar o sistema que distribui vagas e rotas. O prazo é o início das aulas, em nove semanas. Os fatos não combinam.

- **Heitor**, que opera o sistema atual, defende a nuvem X. Ele tem certificação paga pela X e contou isso quando perguntaram.
- O placar dá X 3,9 e Y 3,8. O critério "suporte em português" pesa 20%, e só foi incluído na segunda reunião, por sugestão de Heitor. As mães e os pais ligam para a cooperativa, e não para a nuvem.
- **Renata**, da segurança, exige revisão de seis semanas antes de qualquer dado de criança entrar. O contrato leva quatro.
- A cota inicial das duas nuvens cobre 30 cidades. Pedir aumento leva "de dias a semanas".
- **Otília**, presidente, prometeu às 80 cidades, em assembleia.

Entregue uma decisão, o plano das nove semanas e o que dizer a Heitor, a Renata e a Otília.
:::

::: solucao
**A decisão.** X e Y são defensáveis. O que não é defensável é o placar como está: o critério incluído depois mede algo que quase não toca quem usa. Retire-o ou reduza o peso, recalcule na frente de todos e escreva o limiar. Se X continuar na frente pelo conhecimento de Heitor, diga isso, com o preço em semanas: em nove semanas, saber operar vale muito. Se Y passar à frente, o ganho dela precisa pagar o aprendizado dentro do prazo.

**O plano.** Seis semanas de revisão e quatro de contrato, em fila, dão dez, e não cabem em nove. Em paralelo cabem, se a revisão começar com o desenho e dados inventados, antes da assinatura. Renata precisa dizer se aceita, e quais itens só fecham com o contrato na mão. O pedido de cota sai no primeiro dia em que houver conta, com a resposta parcial prevista: 30 cidades no início, as outras 50 no sistema atual, até a cota chegar. Isso exige manter dois sistemas, e o custo é de Heitor. Pergunte a ele.

**As conversas.** A Heitor, em particular e antes da reunião: "a certificação está na ata porque você contou, e isso ajuda você. O critério do suporte vai sair, e prefiro que você proponha". A Renata: "o prazo da revisão não está em discussão. A ordem está. O que você consegue ver sem o contrato?". A Otília: "80 cidades no primeiro dia depende de uma cota que não controlamos. Podemos prometer 30 com segurança, e uma data para as outras. Quer dar a notícia agora, com oito semanas de antecedência, ou esperar a resposta?".

**Correção, de 0 a 5.** Trata o critério tardio sem acusar Heitor (1). Percebe que seis mais quatro passam de nove e propõe o que pode andar em paralelo, com o aceite de Renata (1). Tem plano para cota parcial (1). Leva a má notícia a Otília cedo e com opção (1). Mantém os dados de crianças fora até a revisão, mesmo sob pressão da data (1). Este último item, quando falta, zera a questão.
:::

## Um estudo pequeno que cabe em dois meses
**Pergunta.** Declarar a preferência antes de dar notas muda o placar? **Método.** Prepare um caso fictício com duas nuvens e um dossiê de duas páginas. Metade das pessoas escreve primeiro "qual você prefere e por quê"; a outra metade vai direto aos pesos e às notas, e só depois diz a preferência. **Medida.** A distância entre as notas da opção preferida e da outra, e quantos critérios cada pessoa acrescenta. **Tamanho.** Com 50 pessoas por grupo, só uma diferença média, perto de meio desvio padrão, tem boa chance de aparecer. **Ameaças.** Escrever a preferência pode fixá-la em vez de moderá-la, e é um resultado possível, não um defeito. Sem consequência real, as pessoas se arriscam mais. **Ética.** Nada de fornecedores com quem os participantes tenham contrato, e nada de devolver notas individuais à chefia.

# lembrar
## O que ainda está em aberto
::: aberto Quanto da escolha é preferência?
Sabemos que arquitetos citam conhecimento prévio tanto quanto desempenho [@borowa2023, p. 8] e que muita gente acredita que tecnologia em alta ajuda na carreira [@fritzsch2021, p. 5]. Falta ligar o que se diz ao que se compra. **Como investigar:** reunir atas de escolha com os pesos e perguntar, antes do resultado, a preferência de cada votante. **Dado:** decisões reais, com autorização. **Ameaça:** quem aceita participar já tem atas boas. **O que mudaria esta aula:** ver que a preferência declarada prevê o vencedor melhor do que os critérios.
:::

::: aberto Medir o atrito da segurança
Gestores de segurança dizem que não medem o quanto a proteção atrapalha, e propõe-se que isso vire indicador [@hielscher2023, p. 1 e 7]. Que número usar sem criar um incentivo para aprovar tudo é uma pergunta em aberto. Dias de espera, sozinhos, premiam o carimbo. Uma saída a testar é um par: dias de espera e pedidos mal classificados na amostra.
:::

::: aberto Provar alcance quando a configuração muda toda hora
A lógica responde bem sobre uma fotografia da rede [@backes2019]. Uma nuvem com entregas diárias é um filme, com rede, papéis e segredos mudando juntos. A pergunta de projeto é onde pôr a prova: antes de cada mudança, com o risco de travar todos, ou depois, com o risco de abrir uma janela.
:::

## Para a segunda-feira
- Para cada número do dossiê, escreva quem pode mudá-lo e o que ele supõe.
- Some distribuições, e não médias, antes de prometer um prazo de volta.
- Procure a etapa que depende de achar alguém com autoridade. Combine a decisão antes da noite ruim.
- Faça o pedido de acesso com quatro recusas testadas, e comece pela pergunta "o que falta para você?".
- Declare a preferência, a sua primeiro, e calcule o peso com que ela decide sozinha.
- Peça a cota na semana em que o desenho nascer, com o plano para vir metade.
- Antes de negociar entre áreas, pergunte o que cada pessoa terá de contar ao próprio time.
