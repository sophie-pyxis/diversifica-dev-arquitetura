# ideia
## Um banco vende tempo, e o tempo pode ser cobrado de volta
A primeira passada mostrou duas perguntas: o banco atravessa um mês ruim? E o dinheiro que o financia tende a ficar? Antes de medir, vale entender por que alguém montaria um negócio que precisa dessas perguntas.

O banco recebe de quem quer poder sacar hoje e empresta a quem só paga em anos. A essa diferença dá-se o nome de **transformação de prazos**. Parece imprudência. É o serviço.

Douglas Diamond e Philip Dybvig explicaram isso em 1983 com uma história curta, que o próprio Diamond recontou com números [@diamond2007, p. 191-193]. Cem pessoas têm 1 cada uma. O melhor investimento disponível vale 2 se ficar dois anos e só 1 se for desfeito no primeiro. Cada pessoa tem uma chance em quatro de precisar do dinheiro cedo e não sabe se será ela. Sozinha, quem der azar recebe 1. Quem der sorte recebe 2.

Um banco junta as cem e promete outra coisa: 1,28 para quem sair no primeiro ano e 1,81 para quem esperar. Se só 25 saem cedo, a conta fecha. Quem teve azar recebe mais do que teria sozinho. Quem teve sorte recebe um pouco menos. É um seguro contra a pressa, pago por quem não teve pressa.

::: definicao Criar liquidez
Um banco **cria liquidez** quando oferece um depósito que pode ser desfeito com perda menor do que a do bem que o sustenta. O dinheiro na conta é mais líquido que o empréstimo do outro lado do balanço.
:::

A última frase é a causa de tudo o que vem depois. Se todos quiserem sair, não há como: o bem de trás não vira dinheiro na mesma velocidade. A fragilidade não é um defeito de fabricação que uma boa gestora conserte. Ela vem junto com o serviço.

## O mesmo banco tem dois futuros possíveis
No modelo, há duas situações estáveis. Se cada pessoa acha que só 25 vão sair, quem não precisa fica, porque 1,81 é mais que 1,28. A previsão se confirma. Se cada uma acha que quase todas vão sair, o melhor é sair também, porque quem ficar por último não recebe nada. A previsão também se confirma. Diamond chama isso de profecia que se cumpre sozinha [@diamond2007, p. 196].

Repare no que **não** mudou entre os dois futuros: os empréstimos, a gestão, o capital. Mudou o que cada pessoa acha que as outras acham. O artigo traz um detalhe saboroso sobre bancos antigos: fazia sentido ter um saguão grande e caixas rápidos, porque uma fila até a calçada avisa quem passa que há uma corrida [@diamond2007, p. 197].

O modelo tem um limite que precisa ser dito cedo. Ele mostra que a corrida **pode** acontecer em um banco saudável. Não diz com que frequência acontece. A pesquisa histórica sugere que a maioria das quebras começa com perdas de verdade, e essa discussão está em [aula:bancocapital]. Aqui a pergunta é outra: dado que o dinheiro pode sair, como se mede e se prepara a saída?

## Por que não guardar tudo em caixa
A pergunta é antiga e séria. Se a fragilidade vem de emprestar o dinheiro dos depósitos, uma saída seria proibir isso. O banco guardaria cada real em caixa ou em títulos curtos do governo, e os empréstimos seriam feitos por outro tipo de empresa, com dinheiro de quem aceita esperar. A proposta tem nome, **banco estreito**, e volta a cada crise. David Miles e colegas a descrevem como o extremo de uma linha: um banco com 100% de liquidez em uma ponta, e um financiado só por capital na outra [@miles2011, p. 5].

O modelo das cem pessoas mostra o preço. Com tudo em caixa, ninguém corre, e ninguém recebe 1,28 nem 1,81. O seguro contra a pressa desaparece junto com o perigo. Quem precisa de dinheiro cedo volta a receber 1. A discussão, então, não é entre segurança e descuido. É sobre **quanto** desse seguro a sociedade quer comprar e quem paga quando ele falha.

O LCR é uma resposta no meio do caminho. Ele não proíbe a transformação de prazos. Cobra que o banco tenha à mão o suficiente para um susto de tamanho combinado. O NSFR limita quanto da transformação pode depender de dinheiro muito volúvel. Nenhum dos dois acaba com a corrida, e quem promete isso está vendendo outra coisa.

## Quatro relógios que recebem o mesmo nome
"Liquidez" aparece em conversas sobre horas, semanas e anos. Cada prazo tem uma medida, e uma não responde pela outra.

| Prazo | Pergunta | Medida usual |
|---|---|---|
| Hoje, hora a hora | Tenho saldo para o pagamento das 11h? | Posição **intradia** |
| Dias | Em que dia o dinheiro acaba, se a saída for rápida? | Prazo de sobrevivência, em teste próprio do banco |
| 30 dias | O que consigo vender cobre a saída líquida de um mês ruim? | **LCR** |
| Um ano | A fonte do dinheiro combina com o que ele financia? | **NSFR** |

O LCR não cobre a primeira linha. O próprio padrão avisa que o cenário deixa de fora as necessidades de liquidez dentro do dia, esperadas ou não [@bcbs238, § 41]. A segunda linha também escapa, como você verá em "Veja acontecer": dois bancos com o mesmo LCR podem ficar sem caixa em dias muito diferentes.

## As duas definições, com os símbolos no lugar
Escreva $H$ para o estoque de ativos de alta liquidez, já com os descontos da norma. Chame de $S$ a soma das saídas do cenário e de $E$ a das entradas.

$$ \text{LCR} = \frac{H}{S - \min(E,\; 0{,}75\,S)} \qquad\qquad \text{NSFR} = \frac{\text{dinheiro estável disponível}}{\text{dinheiro estável exigido}} $$

Cada letra é uma soma de saldos multiplicados por fatores. No LCR, o fator do depósito é a parte que **vai embora** em 30 dias. No NSFR, o fator é a parte que **fica** por um ano. Um depósito de varejo com seguro sai com 5% no primeiro e conta com 95% no segundo. Os dois números vêm da mesma ideia, vista de lados opostos.

As duas razões têm naturezas diferentes. O LCR fala de um **acontecimento**: um mês de estresse. O NSFR fala de uma **estrutura**, e o seu denominador não descreve crise nenhuma. Ele pergunta quanto dos ativos continuaria precisando de dinheiro ao longo do ano [@bcbs295, p. 2-3].

## Por que essas réguas só apareceram depois de 2010
O capital tinha padrão mundial desde 1988. A liquidez, não. A crise que começou em 2007 mostrou o preço da falta. O Comitê de Basileia escreveu que muitos bancos passaram apuros **mesmo cumprindo as exigências de capital**, porque não cuidaram da liquidez [@bcbs295, p. 1]. O dinheiro que parecia farto e barato sumiu em semanas.

O LCR entrou em etapas: 60% em janeiro de 2015 e mais 10 pontos a cada ano, até 100% em 2019 [@bcbs238, § 10]. O NSFR ficou para 2018.

O Brasil seguiu o mesmo degrau, começando em outubro de 2015 com oito bancos. A avaliação do Comitê deu às regras brasileiras a nota mais alta nos dois casos, depois de ajustes feitos durante a própria avaliação [@rcapbr2017, p. 6 e 8; @rcapbr2019, p. 3]. Ela traz também um fato que costuma passar despercebido: o Banco Central acompanhava a liquidez dos bancos **todos os dias desde 2002** [@rcapbr2017, p. 8]. A régua internacional chegou a um lugar onde já havia vigia.

O que muda agora é o alcance. A partir de 2027, as exigências chegam a bancos médios e, em versão simplificada, a parte dos pequenos. Por isso esta aula importa também para quem não trabalha em um banco gigante.

# imagine
## O que a caixa-d'água mostra e o que ela esconde
**Onde acerta.** Contar a chuva só em parte, e separar o que está guardado da fonte de um ano, é exatamente a divisão entre LCR e NSFR.

**Onde engana.** A família não abre as torneiras com mais força porque ouviu dizer que a água vai acabar. Depositantes fazem isso. A saída de água depende do consumo, e a saída de dinheiro depende também do boato sobre a saída de dinheiro. Além disso, a água guardada não perde volume quando muita gente usa ao mesmo tempo. Um título perde preço quando muitos bancos o vendem no mesmo dia.

**O que esconde.** A caixa-d'água não diz a que **horas** a torneira abre. Uma casa com água para um dia inteiro ainda fica seca às sete da manhã, se todos tomam banho juntos. O LCR tem o mesmo ponto cego: ele soma o mês e não olha o dia.

# preveja
## Cinco intuições que falham na conta
**"Se eu receber mais, o índice melhora."** Melhora até um ponto e depois para. No caso da primeira passada, as entradas aceitas pararam em 48,75. Se Dora conseguisse mais 20 de parcelas, o LCR continuaria em 92%. O teto corta todo o excesso.

**"Depósito grande é depósito bom."** A norma brasileira trata o tamanho como sinal de fuga, e não de força. Uma pessoa com menos de R\$ 1,5 milhão no banco, fora da faixa estável, entra com saída de 10%. Acima disso, a saída prevista dobra, para 20% [@circ3749, art. 13]. Quem tem muito a perder presta mais atenção e tem mais opções.

**"Trinta dias é o tempo que eu tenho para agir."** Trinta dias é o tamanho da soma. O relógio do caso real costuma ser outro. Em março de 2023, o Silicon Valley Bank perdeu 25% dos depósitos em um dia [@cipriani2026, p. 1].

**"Se eu pagar a dívida, meu índice melhora."** Depende. Usar caixa para quitar uma dívida diminui as duas partes da fração. A parte "Veja acontecer" prova quando o resultado sobe e quando desce, e a resposta explica um comportamento curioso dos bancos no fim do trimestre.

**"Se passo no NSFR, a fuga é improvável."** O NSFR do Credit Suisse estava em 117% no fim de 2022, com a primeira grande onda de saques já ocorrida [@bcbs2023, p. 24-25]. A razão nunca ficou abaixo de 100%. Ela mede a combinação das fontes em um ano comum, e não o medo de uma semana.

## Especialistas também empurram a saída para mais tarde
O teste interno do Silicon Valley Bank supunha que uma parte importante dos saques, em uma crise, só aconteceria entre o dia 31 e o dia 90. Os supervisores consideraram a hipótese mal sustentada: puxar essa parte para dentro dos 30 dias aumentava a saída prevista em até 27 bilhões de dólares [@barr2023, p. 58-59].

A suposição tinha um efeito conveniente. Um saque no dia 31 não aparece em nenhuma medida de 30 dias. Quando uma premissa melhora o número e ninguém consegue dizer de onde ela veio, trate-a como a primeira suspeita. Isso vale para previsão de custo, de prazo e de demanda, e é o assunto de [aula:premissas].

# rodar
## A corrida em cem pessoas, com o ponto exato da virada
Volte ao banco das cem pessoas. Ele promete 1,28 a quem sai agora. O que recebe quem espera depende de quantos saem.

```python rodar
PROMESSA = 1.28  # o que cada pessoa recebe se sair hoje
CRESCE = 2.0  # quanto vale amanhã cada 1 que fica


def quem_espera(saem, total=100):
    resta = total - PROMESSA * saem
    if resta <= 0 or saem == total:
        return 0.0
    return resta * CRESCE / (total - saem)


print("saem  quem espera recebe  melhor")
for saem in (25, 40, 56, 57, 70, 79):
    valor = quem_espera(saem)
    melhor = "ficar" if valor > PROMESSA else "sair"
    print(f"{saem:4} {valor:19.2f}  {melhor}")
```

Entre 56 e 57 pessoas, a melhor resposta muda. Abaixo disso, esperar rende mais. Acima, sair rende mais, e cada pessoa que sai torna a saída ainda mais sensata para a próxima.

::: teorema O ponto da virada
Se a promessa para quem sai cedo é $c$, com $1 < c < R$, e cada unidade que fica vale $R$ no fim, esperar é melhor do que sair enquanto a fração $f$ dos que saem for menor que
$$ f^{*} = \frac{R - c}{c\,(R-1)} $$
:::

::: demonstracao
De cada 1 depositado, sobra $1 - cf$ depois dos saques, que rende $R(1 - cf)$ para dividir entre $1 - f$. Quem espera recebe $\frac{R(1-cf)}{1-f}$. Isso é maior que $c$ quando $R - Rcf > c - cf$, ou seja, $R - c > cf(R - 1)$. Divida por $c(R-1)$, que é positivo.
:::

Com $R = 2$ e $c = 1{,}28$, dá 0,5625, o mesmo número do artigo [@diamond2007, p. 197]. A fórmula tem uma leitura útil. Quanto mais generosa a promessa para quem sai cedo, menor é a multidão necessária para o pânico. Um banco que oferece resgate imediato com rendimento cheio comprou um cliente e vendeu uma parte da própria calma.

```svg alt="Gráfico: o que recebe quem espera cai de 1,81, com 25 saindo, cruza 1,28 perto de 56 pessoas e chega a zero antes de 79" legenda="Leia da esquerda para a direita. A linha azul é o que sobra para quem espera. Enquanto ela fica acima da amarela, ninguém tem motivo para correr. Depois do ponto branco, cada pessoa que sai dá à próxima um motivo melhor para sair."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><rect x="128.5" y="24" width="103.125" height="206" rx="0" fill="#12302a" /><rect x="231.625" y="24" width="144.375" height="206" rx="0" fill="#33191d" /><path d="M46 24V230H380" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M128.5 104.6H376.0" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5"/><polyline points="128.5,52.3 136.8,54.8 145.0,57.5 153.2,60.4 161.5,63.6 169.8,66.9 178.0,70.6 186.2,74.6 194.5,78.9 202.8,83.7 211.0,88.9 219.2,94.7 227.5,101.1 235.8,108.2 244.0,116.3 252.2,125.5 260.5,135.9 268.8,148.0 277.0,162.1 285.2,178.7 293.5,198.6 301.8,223.0 303.8,230.0 372.7,230.0" fill="none" stroke="#6aaeff" stroke-width="3.5"/><text x="372.0" y="94.56" font-size="15" text-anchor="end" fill="#facc15">sai agora: 1,28</text><text x="135.1" y="42.620000000000005" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">espera</text><text x="179.98" y="216" font-size="15" text-anchor="middle" fill="#34d399">esperar ganha</text><text x="310.0" y="50" font-size="15" text-anchor="middle" fill="#fb8b8b">correr ganha</text><circle cx="231.6" cy="104.6" r="6" fill="#e6edf3"/><text x="128.5" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">25</text><text x="230.79999999999998" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">56</text><text x="368.0" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">100</text><text x="36" y="137" font-size="15" text-anchor="end" fill="#a9b7c6">1</text><text x="36" y="39" font-size="15" text-anchor="end" fill="#a9b7c6">2</text><text x="212" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">quantas pessoas saem hoje, em 100</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M128.5 52.6L231.6 104.6L303.7 230"/></circle></svg>
```

O seguro de depósitos age aqui de um jeito elegante. Se o valor de quem espera está garantido, a linha que cai deixa de cair, e ninguém tem motivo para correr. No caso perfeito, o seguro nunca é usado. Ele custa vigilância, porque quem está seguro para de olhar, e essa conta está em [aula:bancocapital].

## O mesmo LCR com três finais diferentes
Pegue a folha do Banco Alameda e dê a ele o conserto da primeira opção da aula: 18 em ativos líquidos. O LCR vai a 111%. Agora distribua as mesmas saídas e as mesmas entradas em dias diferentes.

```python rodar
def acaba_em(caixa, saidas, entradas):
    for dia, (sai, entra) in enumerate(zip(saidas, entradas), 1):
        caixa += entra - sai
        if caixa < 0:
            return f"acaba no dia {dia}"
    return f"chega ao fim com {caixa:.2f}"


def espalhar(total, dias=30):
    return [total / dias] * dias


calmo = espalhar(65)
rapido = [13.0] * 3 + espalhar(26, 27)
entra_aos_poucos = espalhar(48.75)
entra_no_fim = [0.0] * 29 + [48.75]

print(f"LCR: {18 / (65 - 48.75):.0%} nos três casos")
casos = [
    ("saída igual todo dia", calmo, entra_aos_poucos),
    ("saída rápida", rapido, entra_aos_poucos),
    ("entrada só no fim", calmo, entra_no_fim),
]
for nome, saidas, entradas in casos:
    print(f"{nome}: {acaba_em(18, saidas, entradas)}")
```

Os três bancos informariam o mesmo índice. Um atravessa o mês. Outro fica sem dinheiro no segundo dia. O terceiro aguenta pouco mais de uma semana, porque o dinheiro que deveria entrar só chega no fim.

O padrão conhece esse buraco. Ele pede que o banco observe os descasamentos **dentro** dos 30 dias e garanta ativos para cobrir cada um deles [@bcbs238, § 16]. É um pedido, e não entra na conta do índice. Quem lê só o índice não fica sabendo.

::: experimento Ache o dia em que o seu dinheiro acaba
Troque a velocidade: em vez de 13 por dia durante três dias, use 6 por dia durante cinco e espalhe o resto. Depois aumente o caixa até o banco rápido chegar ao fim. Quanto de caixa foi preciso? Que LCR ele daria? A distância entre esse número e 100% é o tamanho da confiança que o índice deposita na calma dos clientes.
:::

## A taxa média esconde quantas pessoas ela representa
A folha diz "sairiam 40%". O número vale para uma multidão de empresas pequenas e também para três empresas enormes. Os dois bancos têm o mesmo LCR e riscos bem diferentes.

Suponha que cada cliente tenha 20% de chance de sair no mês e que o banco tenha reserva para 25%. O programa calcula a chance de a saída passar da reserva em duas situações. Na primeira, cada cliente decide por conta própria. Na segunda, em um mês a cada dez, todos ouvem o mesmo boato, e a chance de cada um sair vai a 65%. A média continua em 20%.

```python rodar
from math import comb


def passar_de(limite, n, p):
    """chance de mais de `limite` dos n clientes saírem"""
    corte = int(limite * n + 1e-9)
    ate = sum(comb(n, k) * p**k * (1 - p) ** (n - k) for k in range(corte + 1))
    return 1 - ate


print("clientes  cada um por si  todos ouvem o mesmo boato")
for n in (10, 100, 1000):
    sozinhos = passar_de(0.25, n, 0.20)
    boato = 0.9 * passar_de(0.25, n, 0.15)
    boato += 0.1 * passar_de(0.25, n, 0.65)
    print(f"{n:8} {sozinhos:15.1%} {boato:26.1%}")
```

Na coluna do meio, a segurança vem do número. Com dez clientes, a reserva falha em um mês a cada três. Com mil, praticamente nunca. É a lei dos grandes números trabalhando de graça para o banco de varejo.

A última coluna desfaz a tranquilidade. Quando existe uma notícia que todos leem, passar de cem para mil clientes não ajuda quase nada. O risco para em 10%, que é a chance do boato. **Diversificar clientes protege contra azar, e não contra assunto comum.** Dez mil contas de empresas do mesmo setor, orientadas pelos mesmos investidores, podem se comportar como uma conta só.

Diamond já apontava a saída: fontes de dinheiro diversificadas ajudam se não houver uma mesma informação vista por grande parte delas [@diamond2007, p. 197]. Para medir isso, conte mais do que clientes. Conte **setores, assessores, regiões e canais** por onde a notícia corre.

## Quando pagar uma dívida piora o índice
Selma tem 1 milhão em caixa e pode quitar uma dívida de mesmo valor. O LCR sobe ou desce?

::: teorema A regra do inverso
Suponha entradas abaixo do teto. Um banco usa $x$ de seus ativos líquidos para quitar uma dívida cujo fator de saída é $\alpha$. O LCR sobe se, e somente se, antes do pagamento
$$ \text{LCR} > \frac{1}{\alpha} $$
:::

::: demonstracao
Antes, $\text{LCR} = H/N$, em que $N$ são as saídas líquidas. Depois, é $\frac{H - x}{N - \alpha x}$. O novo valor é maior quando $(H - x)N > H(N - \alpha x)$, isto é, $-xN > -\alpha x H$, ou $\alpha H > N$. Como $N > 0$, isso equivale a $H/N > 1/\alpha$.
:::

Dois casos contam a história inteira.

**Dívida que sai por completo** ($\alpha = 1$), como um empréstimo de outro banco que vence nesta semana. Se o LCR está acima de 100%, pagar **melhora** o índice. Se está abaixo, **piora**. Um banco folgado pode subir o número na véspera do relatório quitando esse tipo de dívida, e voltar a tomá-la na semana seguinte.

**Depósito de varejo** ($\alpha = 0{,}10$). O índice só subiria se já estivesse acima de 1.000%. Na prática, cada saque de cliente comum derruba o LCR.

Leia o segundo caso de novo. O ativo líquido existe para pagar saques. Pagar saques reduz o índice. Quanto mais o banco usa a reserva para o que ela serve, pior ele parece. O padrão prevê isso e diz que, em estresse, ficar abaixo de 100% é aceitável [@bcbs238, § 17]. A norma brasileira diz o mesmo [@cmn5296, art. 6º, § 2º]. Se alguém acredita nisso na hora do aperto é outra conversa, e ela está em "Quebre de propósito".

O Alameda da folha está acima do teto de entradas, e aí a conta muda: só um quarto de cada saída entra no divisor. O limite passa a ser $4/\alpha$. A mesma demonstração serve, com $\alpha/4$ no lugar de $\alpha$.

# linhas
## A linha 1 tem três níveis, descontos e dois tetos
"Ativos que viram dinheiro depressa: 15" parece um saldo. É o resultado de um filtro. A norma brasileira separa os ativos em níveis e desconta os que podem perder valor na venda [@circ3749, art. 6º a 9º].

| Nível | Exemplos | Quanto conta | Teto no total |
|---|---|---|---|
| **1** | Dinheiro, reservas livres no Banco Central, títulos públicos federais | 100% | sem teto |
| **2A** | Títulos de empresas com nota muito alta e negócio frequente | 85% | níveis 2A e 2B juntos: 40% |
| **2B** | Ações dos principais índices, títulos de empresas com nota média | 50% ou 75% | sozinho: 15% |

Os tetos existem porque títulos de empresas ficam menos vendáveis justamente quando o mercado se assusta. O efeito deles é forte e pouco lembrado. Se o nível 2 não pode passar de 40% do total, o total não pode passar de $N_1/0{,}6$, em que $N_1$ é o nível 1. Cada real de nível 1 "libera" no máximo 67 centavos de nível 2.

```python rodar
def estoque(n1, n2a, n2b):
    a, b = 0.85 * n2a, 0.50 * n2b
    b = min(b, 15 / 85 * (n1 + a), 15 / 60 * n1)
    a = min(a, 2 / 3 * n1 - b)
    return n1 + a + b


casos = [
    ("ponto de partida", 100, 40, 20),
    ("mais 40 de nível 2A", 100, 80, 20),
    ("mais 40 ainda de 2A", 100, 120, 20),
    ("mais 10 de nível 1", 110, 120, 20),
]
for nome, *saldos in casos:
    tem, conta = sum(saldos), estoque(*saldos)
    print(f"{nome:20} tem {tem:3}, conta {conta:5.1f}")
```

Compare a segunda linha com a terceira. O banco comprou mais 40 em bons títulos, e o estoque não se mexeu. Na quarta, 10 de nível 1 acrescentam 16,7. Uma tesouraria que não conhece o teto compra o ativo errado, com boa intenção e nota alta.

```svg alt="Três pilhas. No início, contam 144. Com mais 40 de nível 2A, contam 166,7 e uma pequena parte fica de fora. Com outros 40, continuam contando 166,7 e 45,3 ficam de fora" legenda="Valores depois dos descontos, do programa acima. O bloco azul decide a altura do resto: acima dele, no máximo dois terços do seu tamanho. A parte tracejada custou dinheiro de verdade e não acrescenta nada ao índice."
<svg viewBox="0 0 400 338" font-family="system-ui"><rect width="400" height="338" fill="#0f1419"/><rect x="24" y="135.0" width="92" height="113.5" rx="3" fill="#1d5fa8" /><text x="70" y="197.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">100</text><rect x="24" y="95.9" width="92" height="37.6" rx="3" fill="#0f766e" /><text x="70" y="120.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">34</text><rect x="24" y="84.4" width="92" height="10.0" rx="3" fill="#8a6d12" /><text x="70" y="272" font-size="15" text-anchor="middle" fill="#e6edf3">início</text><text x="70" y="292" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">conta 144</text><rect x="150" y="135.0" width="92" height="113.5" rx="3" fill="#1d5fa8" /><text x="196" y="197.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">100</text><rect x="150" y="69.8" width="92" height="63.7" rx="3" fill="#0f766e" /><text x="196" y="107.4" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">56,7</text><rect x="150" y="58.3" width="92" height="10.0" rx="3" fill="#8a6d12" /><rect x="150" y="45.3" width="92" height="11.0" rx="3" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="196" y="272" font-size="15" text-anchor="middle" fill="#e6edf3">+40 de 2A</text><text x="196" y="292" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">conta 166,7</text><rect x="276" y="135.0" width="92" height="113.5" rx="3" fill="#1d5fa8" /><text x="322" y="197.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">100</text><rect x="276" y="69.8" width="92" height="63.7" rx="3" fill="#0f766e" /><text x="322" y="107.4" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">56,7</text><rect x="276" y="58.3" width="92" height="10.0" rx="3" fill="#8a6d12" /><rect x="276" y="6.2" width="92" height="50.1" rx="3" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="322" y="37.2" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">45,3</text><text x="322" y="272" font-size="15" text-anchor="middle" fill="#e6edf3">+40 ainda</text><text x="322" y="292" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">conta 166,7</text><rect x="24" y="310" width="12" height="12" rx="0" fill="#1d5fa8" /><text x="41" y="322" font-size="15" text-anchor="start" fill="#e6edf3">nível 1</text><rect x="116" y="310" width="12" height="12" rx="0" fill="#0f766e" /><text x="133" y="322" font-size="15" text-anchor="start" fill="#e6edf3">2A</text><rect x="172" y="310" width="12" height="12" rx="0" fill="#8a6d12" /><text x="189" y="322" font-size="15" text-anchor="start" fill="#e6edf3">2B</text><rect x="228" y="310" width="12" height="12" rx="0" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" /><text x="247" y="322" font-size="15" text-anchor="start" fill="#fb8b8b">não conta</text></svg>
```

Há um filtro que nenhuma tabela mostra. Para contar, o ativo precisa estar **livre**, sem servir de garantia a outra operação. Precisa estar sob o comando de quem cuida da liquidez. E o banco precisa saber vendê-lo na prática, com sistemas e procedimentos prontos, e testar isso de tempos em tempos [@bcbs238, § 29-33]. O caso do Silicon Valley Bank, adiante, é a história de títulos excelentes que não chegaram a tempo ao lugar certo.

No Brasil, uma parte do compulsório também entra no nível 1, com limites próprios [@circ3749, art. 6º]. É um detalhe local importante: o dinheiro recolhido some do caixa do dia a dia e reaparece no índice.

## As linhas 2 e 3 perguntam quem é a pessoa, e não quanto ela tem
A taxa de saída é a parte mais discutida do LCR. A tabela junta a versão completa e a simplificada, que valerá para instituições menores a partir de julho de 2027. Foi lida em 28 de dezembro de 2026 e resume regras com muitas condições [@circ3749, art. 12 a 18; @bcb614, art. 8º e 12].

| De quem é o dinheiro | LCR | LCRS |
|---|---|---|
| Pessoa com seguro e vínculo forte com o banco | 5% | 6,5%, pelo seguro |
| Pessoa sem um dos dois | 10% | 13%, sem seguro |
| Pessoa com R\$ 1,5 milhão ou mais | 20% | 25% no que passar disso |
| Empresa que usa o banco para operar o caixa | 25% | sem linha própria |
| Outra empresa não financeira | 40% | 40% |
| Empresa toda coberta pelo seguro | 20% | 20% |
| Banco, fundo e demais | 100% | 100% |

"Vínculo forte" é definido com critérios que um sistema consegue verificar: conta há pelo menos três anos e uso de outro produto, ou recebimento de salário ou pensão ali [@circ3749, art. 12]. A norma transformou uma ideia de psicologia, a lealdade, em duas colunas de uma tabela. Se o cadastro não guarda a data de abertura da conta, o cliente fiel é tratado como infiel e custa o dobro de reserva.

De onde vêm os números? O padrão diz que o cenário reúne choques vividos na crise que começou em 2007 [@bcbs238, § 20]. São calibrações negociadas a partir de poucos casos, em bancos de outros países. Não são medidas da sua clientela. O próprio texto trata o índice como um mínimo e pede que cada banco construa os seus cenários [@bcbs238, § 21].

## A linha 4 cobra pela promessa
Um limite de crédito não usado é uma opção de compra dada de graça. Quem a tem decide a hora, e a hora ruim do cliente costuma coincidir com a do banco.

A norma separa dois tipos. **Linha de crédito** é o limite para gastar: 5% para varejo, 10% para empresa não financeira. **Linha de liquidez** é o limite para pagar outra dívida que está vencendo: 5% e 30% [@circ3749, art. 26]. O mesmo contrato pode mudar de categoria conforme a finalidade. Por isso a finalidade precisa estar no dado, e não só no texto do contrato.

Essas taxas alcançam os limites que o banco não pode cancelar quando quiser. Os que ele pode cancelar a qualquer momento, sem condição, entram com 2% [@circ3749, art. 27]. Antes de cancelar limites para melhorar o índice, como na terceira opção da primeira passada, descubra em qual grupo eles estão. Pode ser que o corte assuste milhares de clientes para economizar dois centavos por real.

## As linhas 5 e 6 garantem um piso
As parcelas que Dora defendia ainda passam por um desconto anterior ao teto. A norma só aceita empréstimos em dia e, no varejo, conta metade do que vence no mês, porque supõe que o banco vai continuar emprestando para não perder o cliente [@circ3749, art. 32 e 33]. Os 60 da folha já devem ser lidos depois desse corte. Sobre o que sobra, age o teto de 75%, que tem uma consequência que vale guardar.

::: teorema O quarto que ninguém tira
Se $\text{LCR} \ge 100\%$, então $H \ge 0{,}25\,S$. E, quando as entradas passam de 75% das saídas, uma entrada a mais não altera o índice.
:::

::: demonstracao
As entradas aceitas são $\min(E, 0{,}75S) \le 0{,}75S$. Logo as saídas líquidas são pelo menos $0{,}25S$. Se $\text{LCR} \ge 1$, então $H \ge 0{,}25S$. Se $E \ge 0{,}75S$, o mínimo vale $0{,}75S$ e não depende de $E$.
:::

O banco pode ter as melhores parcelas do mundo e, ainda assim, precisa guardar por conta própria um quarto do que pode sair. A regra protege contra um tipo específico de otimismo: o de que o dinheiro dos outros chega na hora.

A segunda metade do teorema serve de alarme de qualidade. Se o LCR de ontem e o de hoje são iguais e as entradas mudaram muito, o banco está no teto. Um painel que não avisa isso leva a equipe a perseguir parcelas que não contam.

## A folha inteira, com os fatores brasileiros
Junte as peças em um caso só. O banco é fictício, os saldos são inventados e em milhões, e os fatores são os da versão completa.

| Item | Saldo | Fator | Conta |
|---|---|---|---|
| Títulos públicos livres | 90 | 100% | 90,0 |
| Títulos públicos dados em garantia | 30 | não conta | 0,0 |
| Títulos de empresa, nível 2A | 20 | 85% | 17,0 |
| **Estoque $H$** | | | **107,0** |
| Pessoas, vínculo forte e seguro | 600 | 5% | 30,0 |
| Pessoas, demais, até R\$ 1,5 milhão | 300 | 10% | 30,0 |
| Pessoas com mais de R\$ 1,5 milhão | 100 | 20% | 20,0 |
| Empresas que operam o caixa ali | 80 | 25% | 20,0 |
| Outras empresas | 120 | 40% | 48,0 |
| Outros bancos | 10 | 100% | 10,0 |
| Limites de varejo não canceláveis | 200 | 5% | 10,0 |
| **Saídas $S$** | | | **168,0** |
| Parcelas de pessoas a vencer, em dia | 90 | 50% | 45,0 |
| A receber de outros bancos | 25 | 100% | 25,0 |
| **Entradas $E$**, abaixo do teto de 126 | | | **70,0** |

O índice é $107/(168 - 70) = 109\%$. Agora mexa em três células e veja o que cada uma vale.

**A garantia.** Os 30 em títulos presos levariam o índice a 140%, se fossem liberados. O maior ganho da folha não está em comprar nada. Está em soltar o que já é do banco.

**O cadastro.** Suponha que metade dos 600 do primeiro grupo não tenha a data de abertura registrada e precise ir para 10%. As saídas sobem 15, e o índice cai para 95%. Um campo vazio pôs o banco abaixo do mínimo.

**O cliente grande.** As pessoas de saldo alto e as empresas do fator de 40% somam 220. São 18% do dinheiro captado e respondem por mais de 40% das saídas. É ali que uma conversa rende mais do que uma campanha.

## Quanto guardar acima do mínimo
Cumprir 100% é a regra. Trabalhar com 100% exatos é imprudência, porque qualquer terça-feira ruim derruba o índice. Quanto a mais?

Títulos que se vendem depressa rendem menos do que empréstimos. A diferença, por real guardado, é o **custo de carregar**. Do outro lado está o custo de faltar: vender às pressas, tomar dinheiro caro, perder clientes.

::: teorema O tamanho da folga
Seja $c$ o custo de carregar cada real de reserva por um período e $k > c$ o custo de cada real que faltar. Seja $D$ a saída do período, incerta. A reserva $H$ que minimiza o custo médio satisfaz
$$ \Pr[D > H] = \frac{c}{k} $$
:::

::: demonstracao
Aumente a reserva em um real. O custo de carregar sobe $c$, com certeza. O custo de faltar cai $k$, mas só quando a saída passa de $H$, o que acontece com chance $\Pr[D > H]$. Vale a pena aumentar enquanto $k\,\Pr[D > H] > c$. Como a chance diminui quando $H$ cresce, o ponto de parada é a igualdade. Supomos $D$ contínua, para que a igualdade seja possível.
:::

É a conta clássica de quem decide quanto pão assar sem saber quantos clientes virão. Se carregar custa 1% ao ano e faltar custa 20%, a reserva ótima deixa a falta acontecer em 5% dos anos. Se a direção acha 5% demais, ela está dizendo que o custo de faltar é maior do que 20%. A fórmula transforma uma briga de temperamento em uma pergunta com número: **quanto custa, de verdade, um dia sem dinheiro?**

O modelo tem um limite que é também a justificativa da regra. O custo $k$ que o banco enxerga é o **dele**. Quando um banco falha, outros pagam. Quem calcula sozinho escolhe uma reserva pequena demais para o conjunto. O mínimo legal existe para cobrir essa diferença.

## O NSFR por dentro: a mesma soma, com o prazo no lugar do pânico
No NSFR, cada fonte ganha um fator de **disponível**, e cada ativo, um fator de **exigido**. Alguns valores do padrão internacional [@bcbs295, p. 4-10]:

| Fonte | Fica | Ativo | Exige |
|---|---|---|---|
| Capital e dívida acima de um ano | 100% | Dinheiro e reservas no banco central | 0% |
| Varejo estável, abaixo de um ano | 95% | Título público livre | 5% |
| Varejo menos estável | 90% | Empréstimo até um ano | 50% |
| Empresa não financeira, abaixo de um ano | 50% | Crédito imobiliário longo de baixo risco | 65% |
| Outro banco, abaixo de seis meses | 0% | Outros empréstimos longos sem atraso, em geral | 85% |

Os fatores do desafio da primeira passada saíram daqui, com arredondamentos.

Leia a tabela como uma lista de incentivos. Emprestar para uma empresa por onze meses exige 50. Por treze, exige 85. Trocar um depósito de empresa por um de varejo rende 40 pontos. O NSFR empurra o banco para prazos curtos no crédito e para gente comum na captação. O primeiro empurrão pode encarecer o investimento longo. É um efeito a vigiar, e o padrão diz que tentou calibrar os fatores para preservar o crédito à economia [@bcbs295, p. 3].

Faça a conta com o mesmo banco da folha acima. Ele captou 1.210 e tem 150 de capital. Do outro lado, além dos 140 em títulos, tem 300 em empréstimos de até um ano e 920 em empréstimos longos. Os títulos em garantia voltam em menos de seis meses, e por isso contam como livres. Todos os números são inventados.

- **Disponível:** $150 + 600 \times 0{,}95 + 400 \times 0{,}90 + 200 \times 0{,}50 + 10 \times 0 = 1.180$.
- **Exigido:** $120 \times 0{,}05 + 20 \times 0{,}15 + 300 \times 0{,}50 + 920 \times 0{,}85 = 941$.
- **NSFR:** $1.180/941 = 125\%$.

Agora compare duas mudanças. Na primeira, o banco troca os 300 em empréstimos curtos por longos. O NSFR cai para 113%, e o LCR quase não percebe no dia. Na segunda, perde 300 em depósitos de clientes fiéis e os substitui por dinheiro de outros bancos que vence no mês. O NSFR cai para 95%, e o LCR despenca de 109% para 28%. A primeira mudança é uma decisão de crédito, que aparece devagar. A segunda é uma troca de fonte, que aparece nos dois. Quem acompanha só um dos índices vê metade da história.

A versão brasileira vale para o segmento S1 e exige pelo menos 100% o tempo todo [@cmn4616, art. 2º e 3º]. Repare na diferença de redação: o LCR admite queda em estresse. O NSFR exige cumprimento permanente e, se faltar, um plano para voltar.

Vanessa Cardoso e colegas, da Universidade de Brasília, construíram uma medida parecida para 184 instituições brasileiras entre 2002 e 2014. A liquidez estrutural caía quando o juro básico e o risco do país subiam. Crescia com o compulsório [@cardoso2019, p. 252]. O dado é anterior à exigência e usa balanços, com menos detalhe do que o cálculo oficial. Ele sugere que a estrutura de um banco muda com o clima da economia, mesmo que ninguém na tesouraria decida nada.

## Quem precisa cumprir, e a partir de quando
A primeira passada trouxe as datas. Aqui está o que elas exigem, na redação de 28 de dezembro de 2026.

| Instituição | Medida | Mínimo |
|---|---|---|
| S1, a partir de 10% do PIB em porte, ou muito internacional | LCR | 100% |
| S2, de 1% a menos de 10% do PIB | LCR | 90% no 1º semestre de 2027; depois, 100% |
| S3 e S4 que captam do público | LCRS | 70% de julho de 2027 a junho de 2028; depois, 100% |
| S1 | NSFR | 100% |

A definição dos segmentos está na Resolução 4.553 [@cmn4553, art. 2º]. Os limites, na 5.296, já alterada em novembro de 2026 [@cmn5296, art. 6º e 8º]. A norma manda observar o limite **diariamente** e avisar o Banco Central de imediato se houver expectativa de não cumprir [@cmn5296, art. 6º, 8º e 9º]. Expectativa é uma palavra forte: o dever começa antes da queda.

Instituições do S3 e do S4 que hoje não captam do público podem ficar dispensadas do mínimo até o fim de 2029, se avisarem no prazo. Continuam obrigadas a **calcular** todos os dias [@cmn5296, art. 8º, § 4º e 5º]. Quem achou que estava fora do projeto de dados não está.

## Quem paga pela reserva dentro do banco
A reserva tem custo, e o custo tem causa. A causa é o tipo de dinheiro que cada área traz. Se ninguém cobra, a área que capta dinheiro volúvel parece mais barata do que é.

Seja $r$ a taxa paga ao cliente, $\alpha$ o fator de saída daquele depósito e $c$ o custo de carregar um real de ativo líquido. Cada real captado obriga a guardar cerca de $\alpha$ em ativos que rendem menos. O custo verdadeiro é

$$ r + \alpha\, c $$

Com $c = 2\%$ ao ano, compare duas propostas inventadas. Uma empresa aceita 10,0%, com fator de 40%: custa $10{,}0 + 0{,}8 = 10{,}8\%$. Um grupo de clientes de varejo pede 10,4%, com fator de 10%: custa $10{,}4 + 0{,}2 = 10{,}6\%$. O dinheiro que parecia mais caro é o mais barato. A ordem se inverte sempre que a diferença de taxa for menor que $c$ vezes a diferença de fator.

A mesma conta vale para o limite de crédito. Um limite de 1.000 que não pode ser cancelado, com fator de 5%, imobiliza 50. A 2% ao ano, custa 1 por ano, mesmo que o cliente nunca use. Se a área de produtos distribui limites como cortesia, alguém está pagando.

A conta simplifica: ignora o teto de entradas e trata $c$ como fixo. Serve para a conversa certa, que é entre quem vende e quem guarda. O nome técnico é **preço de transferência de fundos**. O efeito humano é que a tesouraria deixa de ser a área que só diz não.

## Ficar abaixo é permitido; ficar calado, não
O que acontece com quem não cumpre? A resposta surpreende quem espera uma multa automática.

A norma admite que o índice caia em período de estresse. Exige, em troca, uma sequência de explicações [@cmn5296, art. 9º a 11]. O banco avisa assim que **espera** a queda. Conta os motivos e separa os que são dele dos que são do mercado. Apresenta o plano de emergência, que já deveria estar pronto, e um plano de recuperação com prazo. A partir daí, manda um relatório **por dia** até voltar.

O Banco Central pode pedir a venda de ativos, a troca de captações, a redução de novos empréstimos ou um prazo para recompor. Pode fazer isso também em tempos normais.

Leia a lista como especificação de um sistema. Quem só consegue produzir o índice no fechamento do mês não consegue avisar "imediatamente". Quem não guarda a série por causa não consegue separar o que é próprio do que é do mercado. Uma obrigação escrita em linguagem jurídica define, sem dizer, a frequência, o histórico e o detalhe do dado.

## O índice é um problema de dados com prazo de um dia
A última pergunta da primeira passada foi onde a arquitetura entra. A resposta pode ser mais concreta. Para calcular o LCR de ontem hoje de manhã, estes campos precisam existir, completos, para cada contrato:

| Para decidir | O dado precisa dizer |
|---|---|
| Se o ativo conta | Onde está guardado, se está em garantia, quem pode vendê-lo, preço de mercado do dia |
| Se o depósito é estável | Valor coberto pelo seguro somando todas as contas da pessoa, data de abertura, se recebe salário |
| Se é varejo ou atacado | Receita da empresa, exposição total, empresas do mesmo grupo |
| Se o limite conta | Se pode ser cancelado, finalidade, valor não usado |
| Se a entrada conta | Vencimento, dias de atraso, provisão |

Três exigências fazem a diferença entre um relatório e um instrumento. **Somar por pessoa:** o seguro vale por cliente e por conglomerado, e não por conta, então o cadastro único vira peça da liquidez. **Voltar no tempo:** ao explicar o número de terça, o banco precisa do dado como estava na terça. **Refazer com outra hipótese** em horas, e não em semanas.

A terceira parece exagero até se ler o relatório suíço. No Credit Suisse, no meio da fuga de outubro de 2022, o banco levou **várias semanas** até conseguir calcular os cenários pedidos pela situação. Também tinha dificuldade para verificar, com precisão e a tempo, quais medidas já tinham sido executadas e quanto dinheiro haviam trazido [@finma2023, p. 67]. O saldo estava no sistema. A pergunta nova não cabia nele.

# quebre
## O banco que passava na régua que lhe deram
O erro da primeira passada foi esquecer o teto. Os erros caros costumam ser mais sutis: a conta está certa, e a pergunta é pequena demais.

O Silicon Valley Bank, dos Estados Unidos, quebrou em março de 2023. A autoridade que o supervisionava publicou uma autópsia de mais de cem páginas. Ela traz uma tabela que qualquer pessoa que faz painéis deveria ver [@barr2023, p. 84 e 88].

| Medida, em % | Mar 2022 | Jun 2022 | Set 2022 | Dez 2022 | Fev 2023 |
|---|---|---|---|---|---|
| LCR na versão reduzida, a que o banco responderia | 102,1 | 101,8 | 102,5 | 103,1 | 102,5 |
| LCR completo, estimado depois | 99,3 | 89,5 | 73,2 | 90,8 | 82,6 |

Regras de 2019 haviam aliviado a exigência para bancos daquele porte: a versão reduzida multiplica as saídas por 70%. O banco nem estava obrigado a ela ainda, por causa dos prazos de transição. Se estivesse, passaria todos os meses. Pela régua completa, faltariam cerca de 14 bilhões de dólares em ativos líquidos no último mês [@barr2023, p. 88].

Olhe de novo a primeira linha. Durante um ano de juros subindo, depósitos caindo e perdas crescendo, o número ficou entre 101,8 e 103,1. A segunda linha balançou 26 pontos. Uma leitura possível, que é desta aula e não do relatório, é que o banco administrava o índice, e não a liquidez. **Um indicador que não se mexe quando o mundo se mexe** merece uma visita.

O NSFR estimado ficou acima de 100% [@barr2023, p. 88]. A estrutura de um ano estava em ordem, e um quarto do dinheiro foi embora em um dia.

::: limite O que a tabela não prova
São estimativas feitas depois, com os dados que o banco enviava. O próprio relatório avisa que, se o banco estivesse sujeito à regra, talvez tivesse se comportado de outro modo [@barr2023, p. 84]. E um LCR completo de 100% não teria coberto a saída: ninguém guarda ativos para perder um quarto dos depósitos em uma quinta-feira.
:::

## Consertar o teste em vez do banco
O banco tinha um teste próprio, mais duro que o oficial, e estava reprovando nele. Em outubro de 2022, a administração mudou premissas sobre limites de crédito e sobre a necessidade de dinheiro dentro do dia. O buraco calculado diminuiu cerca de 13 bilhões de dólares, sem que entrasse um dólar. O relatório é seco: mudar as premissas do modelo, em vez de melhorar a posição, não é um modo adequado de voltar a cumprir o limite [@barr2023, p. 58].

A autoridade também diz que a **intenção** da mudança não fica clara nos documentos. Guarde essa cautela. Rever uma premissa pode ser correto. O que a torna suspeita é o momento, a direção e a falta de registro. Três perguntas separam uma revisão de um disfarce:

1. A mudança foi proposta antes ou depois de o limite estourar?
2. Quem aprovou tem o bônus ligado ao resultado?
3. O relatório mostra o número com a premissa velha ao lado do novo?

## Títulos excelentes no lugar errado
Na véspera do fim, o banco tinha bilhões em títulos de altíssima qualidade. Não conseguiu transformá-los em dinheiro a tempo. Tinha poucas garantias deixadas de antemão no banco central, não havia feito operações de teste e não conseguiu mover os títulos com rapidez de um custodiante para outro [@barr2023, p. 60].

A autoridade pondera que isso talvez não tivesse evitado a quebra. Teria permitido um fim menos desordenado.

Repare que nenhuma linha da folha de Selma mostra esse problema. O saldo estava certo. O que faltava era **caminho**: contrato assinado, conta aberta, formato de arquivo aceito, pessoa com senha às cinco da tarde. É o mesmo tipo de falha de uma cópia de segurança que ninguém tentou restaurar. O remédio também é o mesmo: ensaio, com data e valor pequeno.

## Quanto sai de verdade
As taxas do LCR podem ser comparadas com o que aconteceu. O Comitê de Basileia reuniu casos, com dados públicos [@bcbs582, quadro A].

| Banco | Parte dos depósitos que saiu | Em quantos dias |
|---|---|---|
| Silicon Valley Bank, 2023, com a saída esperada para o dia seguinte | 85% | 2 |
| Credit Suisse, 2023 | 25% | 7 |
| Signature, 2023 | 20% | 1 |
| Northern Rock, 2007 | 20% | 4 |
| Washington Mutual, 2008 | 10% | 10 |
| Taxas do LCR para varejo, pequenas empresas e empresas | de 3% a 40% | 30 |

```svg alt="Gráfico de dias contra parte dos depósitos que saiu. As taxas do LCR formam uma cunha que chega a 3 a 40 por cento no dia 30. Os casos reais ficam à esquerda, acima da cunha" legenda="A cunha azul espalha as taxas do LCR por igual nos 30 dias, uma escolha do desenho: a regra só dá o total. O que importa é o quanto os pontos estão à esquerda. O do SVB inclui a saída esperada para o dia seguinte."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><path d="M60 26V236H380" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M60 236L360 144.0V229.1Z" fill="#6aaeff" fill-opacity=".28" stroke="#6aaeff" stroke-width="2"/><text x="356" y="134.0" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">LCR: 3% a 40%</text><circle cx="80" cy="40.5" r="6" fill="#fb8b8b"/><text x="92" y="45.5" font-size="15" text-anchor="start" fill="#e6edf3">SVB</text><circle cx="130" cy="178.5" r="6" fill="#fb8b8b"/><text x="140" y="172.5" font-size="15" text-anchor="start" fill="#e6edf3">Credit Suisse</text><circle cx="70" cy="190.0" r="6" fill="#fb8b8b"/><path d="M70 190.0L90 132.5" stroke="#fb8b8b" stroke-width="1.5"/><text x="94" y="130.5" font-size="15" text-anchor="start" fill="#e6edf3">Signature</text><circle cx="100" cy="190.0" r="6" fill="#fb8b8b"/><text x="112" y="202.0" font-size="15" text-anchor="start" fill="#e6edf3">Northern Rock</text><circle cx="160" cy="213.0" r="6" fill="#fb8b8b"/><text x="170" y="227.0" font-size="15" text-anchor="start" fill="#e6edf3">WaMu</text><text x="60" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="160" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="260" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">20</text><text x="360" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><text x="52" y="195.0" font-size="15" text-anchor="end" fill="#a9b7c6">20%</text><text x="52" y="149.0" font-size="15" text-anchor="end" fill="#a9b7c6">40%</text><text x="52" y="103.0" font-size="15" text-anchor="end" fill="#a9b7c6">60%</text><text x="52" y="57.0" font-size="15" text-anchor="end" fill="#a9b7c6">80%</text><text x="220" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">dias</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M60 236L360 144.0"/></circle></svg>
```

O desenho mostra o que a tabela esconde. As taxas do padrão não são absurdas em **quantidade** para vários casos. Elas erram na **velocidade**. Um banco preparado para perder 20% em um mês precisa de gente e sistemas muito diferentes de um que perca 20% em um dia.

Antes de concluir que a regra está mal calibrada, leia as ressalvas do próprio quadro. São os bancos que deram errado, e não uma amostra de bancos. O período medido varia. Com exceção do Credit Suisse, nenhum dos casos de 2023 estava sujeito ao LCR. E o governo interveio no meio da contagem.

O Comitê registra os dois lados. Para uns, o LCR serve para **comprar tempo**, e o tempo comprado encolheu. Para outros, a regra é suficiente, e o que falta é aplicá-la bem, porque nenhuma exigência impede todas as corridas [@bcbs2023, p. 24-25].

## Quem corre primeiro
A folha separa pessoas de empresas. A pesquisa abre a categoria "pessoas".

Rajkamal Iyer, Manju Puri e Nicholas Ryan encontraram um caso raro: um mesmo banco indiano, com os registros de cada depositante, que passou por **duas** corridas. Em 2001, o banco era saudável, e o medo veio da fraude em outro. Em 2009, ele estava quebrado. Isso permite perguntar quem distingue um boato de um problema [@iyer2015, p. 3-5].

| Quem | Quando o banco era saudável | Quando estava quebrado |
|---|---|---|
| Quem tinha empréstimo ali | corria menos que os outros | corria mais |
| Funcionários | corriam menos | corriam mais, e antes da notícia |
| Quem passava do limite do seguro | corria mais | corria muito mais |
| Conta antiga | corria menos | corria menos |
| Quem movimentava muito a conta | corria mais | corria mais |

As duas primeiras linhas mudam de sinal. Quem conhecia o banco por dentro acertou nas duas vezes. As duas últimas não mudam: elas descrevem hábito, e não informação.

Houve ainda uma **corrida silenciosa**. Entre a auditoria do supervisor, que era sigilosa, e a notícia no jornal, funcionários, grandes depositantes e tomadores de empréstimo já estavam saindo [@iyer2015, p. 3]. As contas à vista caíram 16% antes de o público saber [@iyer2015, p. 10].

O estudo é de um banco cooperativo, em uma cidade, com seguro lento para pagar. Os números não se transportam. A ideia sim: o vínculo que a norma mede, "três anos de conta e outro produto", protege contra o boato. O vínculo de quem sabe demais funciona ao contrário no dia em que o problema é real.

No outro extremo, Marco Cipriani e colegas viram as corridas de março de 2023 pelos pagamentos entre bancos. O **valor** enviado pelos bancos atingidos quadruplicou, e o **número** de pagamentos subiu só 20%. Foram poucos clientes muito grandes. Bancos com depósitos concentrados corriam mais risco, mesmo com a mesma solvência e a mesma liquidez [@cipriani2026, p. 2]. Eles também descobriram como os sobreviventes sobreviveram: tomando emprestado de fontes públicas, e não vendendo títulos [@cipriani2026, p. 3]. A pergunta de Bruna, a empresa cliente da primeira passada, ganha um número: quantas Brunas cabem em metade dos depósitos?

## Fechar a porta funciona?
Se correr é o problema, por que não impedir a saída? A ideia é velha. Antes do seguro de depósitos, bancos suspendiam os saques com frequência para conter corridas [@diamond2007, p. 198].

No modelo das cem pessoas, a promessa de fechar funciona tão bem que nunca precisa ser cumprida. O banco anuncia: depois da pessoa de número 25, ninguém saca até o ano que vem. Quem não tem pressa faz a conta, vê que seus 1,81 estão protegidos e fica em casa. A ameaça elimina o medo.

O encanto depende de uma informação que ninguém tem: que são **exatamente** 25 os que precisam. Se em um ano ruim forem 40, o banco fecha a porta na cara de 15 pessoas com necessidade real. Diamond aponta esse custo, e o usa para explicar por que os países preferiram o seguro [@diamond2007, p. 198].

A Índia de 2009 mostra a porta fechando na prática. O supervisor restringiu os saques e, meses depois, limitou a retirada a mil rúpias por pessoa. O seguro existia e demorou a pagar [@iyer2015, p. 10]. Do ponto de vista da conta, a corrida parou. Do ponto de vista de quem tinha o salário ali, começou outra coisa.

A mesma discussão aparece com outros nomes em produtos de hoje: carência, prazo de resgate, limite diário de transferência. Cada um protege quem fica e pune quem precisa. A pergunta honesta para o desenho é quem, entre os clientes, cai em cada grupo, e se foi avisado **antes** de entrar.

## A reserva que ninguém ousa gastar
O Credit Suisse estava sujeito ao LCR completo e tinha 192% no terceiro trimestre de 2022 [@finma2023, p. 67]. É um dos casos em que a regra foi posta à prova inteira, e ela mostrou três buracos.

**O dia é mais curto que o mês.** Quando a confiança caiu, outros bancos e câmaras passaram a exigir garantias adiantadas e a pagar mais tarde. O banco quis manter os pagamentos na hora, para não alimentar o medo. As necessidades fora do LCR, sozinhas, chegaram perto de 100% das saídas líquidas que o índice previa para a empresa principal [@bcbs582, seção 2]. A reserva foi gasta com o que a conta não incluía.

**Dinheiro preso.** O índice do grupo soma reservas de empresas em vários países. Uma parte não podia atravessar a fronteira para onde faltava [@bcbs582, seção 2].

**Vergonha.** O banco evitou ficar abaixo de 100% e evitou tomar dinheiro do banco central, embora os testes estivessem prontos, por medo do sinal [@finma2023, p. 68]. A demonstração de "Veja acontecer" explica o aperto: usar a reserva derruba o índice, e o índice é público.

::: debate A folga deve ser um piso ou um amortecedor?
**Como piso:** se todos sabem que o banco nunca fica abaixo de 100%, o número tranquiliza. Mas então os 100% não podem ser gastos, e só o excedente protege.

**Como amortecedor:** o texto internacional e a norma brasileira dizem que, no estresse, é para usar. Mas o mercado pune quem usa, e o primeiro a usar parece o mais fraco.

**O que decide:** quem lê o número e o que ele acha que significa. Uma regra escrita não muda isso sozinha. O aviso público de que o supervisor aceita a queda ajuda, desde que venha antes, e não no dia.
:::

## A saída funciona no domingo, e a entrada não
O Credit Suisse mostrou que o dia pesa mais que o mês. No Brasil, o dia tem uma assimetria própria, e ela está escrita em duas normas diferentes.

O cliente pode transferir por Pix **24 horas por dia, todos os dias do ano** [@bcb1]. O sistema por onde os bancos movem as suas reservas para os outros funciona, no horário regular, das 6h30 às 18h30, em dia útil. Há uma janela adicional, depois do fechamento, para reforçar a conta que paga o Pix [@bcb105, art. 18]. A linha de liquidez imediata do Banco Central, automática e com prazo de até 45 dias úteis, é contratada durante o horário daquele sistema [@bcb374, anexo I, art. 2º, e anexo IV, art. 20].

Junte as três. Se o boato sai na sexta às oito da noite, os pedidos começam na hora. O dinheiro para o fim de semana precisa estar **na conta certa antes**. O banco com LCR de 140% e pouca reserva nessa conta tem um problema que o índice não mostra. O banco com 105% e o fim de semana planejado, não.

O exercício para a segunda-feira cabe em uma frase: quanto sairia por Pix, entre a noite de sexta e a manhã de segunda, em um fim de semana ruim? Compare com o saldo que costuma ficar lá. A conta usa o seu histórico de fins de semana normais e um fator de susto que alguém precisa assinar.

As normas foram lidas em 28 de dezembro de 2026. O Banco Central pode mudar horários em situação extraordinária, e pode haver outros instrumentos que esta aula não examinou. Confirme com a área que opera a conta.

## O Brasil de 2008, em que a água estava na casa do vizinho
A crise internacional chegou aqui como um problema de liquidez, e quase não chegou às pessoas. Benjamin Tabak e colegas, do Banco Central, contaram o que se passou por dentro [@tabak2012].

Bancos grandes tinham muitas agências e depósitos espalhados. Bancos menores dependiam de depósitos a prazo de clientes grandes. Os autores registram o ponto com clareza: a liquidez do sistema era boa e **não estava distribuída igualmente** [@tabak2012, p. 13]. Em 2007, investidores institucionais haviam levado cerca de R\$ 19 bilhões a bancos médios, atrás de taxas melhores, e deixado R\$ 3 bilhões nos grandes. No começo de 2008, o fluxo virou [@tabak2012, p. 14-15]. É o comportamento da coluna do boato: gente informada busca taxa na calma e tamanho no susto.

A resposta usou várias ferramentas ao mesmo tempo. O compulsório foi reduzido. O Banco Central ofereceu dólares e alongou o prazo dos empréstimos que faz aos bancos. Em 2009, surgiu um depósito a prazo com garantia especial do fundo garantidor. Entre março e maio, os depósitos a prazo dos bancos pequenos cresceram 24% [@tabak2012, p. 14].

Três lições saem daí. **O índice médio do sistema não diz quem está com sede.** **Quem devolve a liquidez, no fim, costuma ser público**, como Cipriani e colegas também viram nos Estados Unidos. E **o remédio cria hábito**: uma garantia nova ajuda na crise e, depois dela, permite captar sem que ninguém olhe o banco. A discussão sobre o seguro, em [aula:bancocapital], é a continuação desta história.

O relato vem de pesquisadores do próprio regulador, e mede o que voltou, e não o que teria acontecido sem as medidas. Trate a ligação entre a garantia e os 24% como provável, e não como provada.

## No Brasil, o dinheiro que chega por plataforma
Uma pessoa abre o aplicativo de uma corretora, vê uma lista de títulos de bancos e escolhe o que paga mais. Ela talvez nunca tenha ouvido o nome do banco. Tem seguro até o limite do fundo garantidor. Para o banco, esse dinheiro parece de varejo: é de gente comum e está segurado.

A norma publicada em 10 de dezembro de 2026 decidiu tratá-lo de outro modo. A partir de julho de 2027, a captação feita por plataforma de terceiros entra com saída de **100%**, tanto no LCR quanto no simplificado, se vencer em 30 dias ou puder ser resgatada antes [@bcb614, art. 14 e 36]. Uma pessoa com vínculo sai com 5% ou 6,5%. A mesma pessoa, pela plataforma, conta inteira. A diferença não está em quem ela é. Está em **quem fica com o relacionamento**.

O texto da norma não explica o motivo. A leitura desta aula usa o que já vimos: o vínculo protege contra o boato, e a plataforma vende justamente a ausência de vínculo. Com dois toques, o dinheiro vai para o próximo da lista.

O tema não é abstrato por aqui. Em 18 de novembro de 2025, o Banco Central decretou a liquidação do Banco Master. O ato cita o comprometimento da situação econômico-financeira, **com deterioração da liquidez**, e também infrações às normas do setor [@bcb1369]. A aula não tira do ato mais do que ele diz. Ele não atribui a quebra a uma forma de captação, e a história completa depende de processos ainda em curso. O que se pode afirmar é que a regra que veio depois separa o dinheiro com vínculo do dinheiro de passagem.

## O dinheiro que sai de um banco entra em outro
O LCR é calculado banco por banco. Some todos e aparece uma coisa curiosa: em uma corrida comum, o dinheiro não desaparece. Quem saca de um deposita em outro. Em março de 2023, os recursos foram sobretudo para os maiores bancos e, através deles, para fora do sistema bancário, em fundos de mercado monetário [@cipriani2026, p. 2].

Isso dá à crise de liquidez uma forma própria: **falta aqui, sobra ali**, e o que quebra é o encanamento entre os dois. Em tempos calmos, o banco que recebeu empresta ao que perdeu, e ninguém nota. Na crise, ele prefere esperar. A soma das prudências individuais produz a seca.

O padrão internacional reconhece um pedaço do problema quando pede que o supervisor evite respostas que piorem um aperto geral [@bcbs238, § 18]. A exigência em si não resolve. Se todos guardam mais no mesmo dia, o dinheiro para de circular justamente quando é mais necessário. É mais uma razão para o banco central existir, e para que o banco saiba usá-lo antes de precisar.

Se você olha dados de um setor inteiro, leve esta pergunta: a média esconde quem recebeu e quem perdeu? O gráfico certo mostra a distribuição, e não a linha do meio.

## Publicar o número acalma ou assusta?
Se o LCR mede o fôlego de um banco, parece óbvio que todos deveriam vê-lo, todos os dias. Três achados complicam a resposta.

**A favor da luz.** Paulo Bianchi, em dissertação de 2026 na Fundação Getulio Vargas, parte de uma lacuna: no Brasil, a divulgação pública do LCR se concentrou nos maiores conglomerados. Para os demais, ele precisou **estimar** o índice com modelos e dados abertos [@bianchi2026]. Quem deposita em um banco médio decide com menos informação justamente onde ela faria mais diferença.

**Contra o excesso de luz.** Rochet e Vives mostram, em modelo, que uma informação pública do banco central é diferente de uma informação privada: todos sabem que todos viram. Isso pode coordenar o pânico em vez de evitá-lo [@rochet2001, p. 6].

**Na prática.** Entre os bancos americanos atingidos em 2023, mais de 80% tinham ações em bolsa, contra menos de 40% dos demais. O preço da ação é um sinal que todos veem ao mesmo tempo. Ele antecipou as saídas nos dias de corrida, e o contrário não ocorreu [@cipriani2026, p. 3].

Dá para conciliar as três coisas com uma distinção entre **rotina** e **surpresa**. Um número publicado sempre, em data conhecida, com explicação, vira parte da paisagem. O mesmo número, publicado de repente no meio do boato, é o boato confirmado. A conciliação é desta aula. Se ela estiver certa, o momento de começar a publicar é quando ninguém está perguntando.

## O que a exigência faz com o resto do banco
Guardar mais títulos tem consequência. A dúvida é sobre quem recebe a conta.

Ryan Banerjee e Hitoshi Mio usaram uma regra britânica de 2010, parecida com o LCR, que valeu para alguns bancos e não para outros. Os obrigados aumentaram os ativos líquidos em 12 pontos percentuais do total. Cortaram quase o mesmo em empréstimos curtos **a outros bancos**. Não apareceu queda no crédito a empresas e famílias, nem juros maiores [@banerjee2014, p. 1 e 3]. É um estudo de bancos no Reino Unido, em anos de juros muito baixos, quando guardar dinheiro no banco central custava pouco.

Uma revisão do Comitê chega perto disso para o Reino Unido e a Holanda. Lembra, porém, que simulações apontam quedas de 3% a 26% no crédito, conforme as hipóteses [@bcbswp30, p. 2]. Quando medida e simulação discordam tanto, vale perguntar o que a simulação supôs sobre o comportamento do banco.

No Brasil, há um sinal antigo e parcial. Monique Liette recalculou o LCR de dez grandes bancos entre 2010 e 2015 com dados públicos. Em maio de 2015, todos estavam em 99% ou mais, antes de a regra valer [@liette2015, p. 41]. Bancos com muito varejo, como a Caixa, passavam com folga. Os de pouco varejo ficavam perto de 100%. A autora observa um efeito para o futuro: títulos de bancos menores perdem atrativo, porque não contam como ativo líquido de quem os compra [@liette2015, p. 42]. Uma regra feita para os grandes muda a vida dos pequenos sem citá-los.

## Quem carrega o prazo
Quando um banco reduz o risco de liquidez, o risco não some. Ele muda de lugar.

**O cliente de limite cortado** perde a segurança que o banco ganhou. **A empresa que precisa de crédito longo** encontra um banco que prefere onze meses. **O pequeno depositante** recebe pouco por um dinheiro que a norma considera precioso, porque é justamente a sua inércia que vale. A folha mostra que o saldo dele sai com 10% e o da empresa com 40%. Ela não mostra que a empresa negocia a taxa, e ele, não.

Vale também para quem projeta o aplicativo. Um botão de resgate escondido melhora o índice. A liquidez obtida por dificultar a saída é frágil, porque vira reclamação, processo e boato. A lealdade que a norma tenta medir com três anos de conta se constrói com o contrário: a certeza de que dá para sair.

# agora
## Exercícios, da leitura à decisão

::: exercicio 1. Que taxa se aplica?
Use a tabela brasileira da versão completa. Diga o fator de saída e o motivo: (a) Lia, conta há seis anos, salário no banco, R\$ 40 mil com seguro; (b) Téo, conta há dois meses, sem outro produto, R\$ 40 mil com seguro; (c) uma indústria com R\$ 8 milhões, que mantém ali só uma aplicação; (d) a mesma indústria, que paga funcionários e fornecedores por esse banco, com contrato, e o saldo é o necessário para isso; (e) um fundo de investimento.
:::

::: solucao
(a) 5%: seguro e vínculo forte. (b) 10%: o seguro existe, o vínculo não. (c) 40%: empresa não financeira, atacado. (d) 25%: depósito operacional, desde que o contrato e o saldo atendam às condições. O que passar do necessário volta para 40%. (e) 100%.

Lia e Téo têm o mesmo saldo e o mesmo seguro. A diferença é tempo e uso. Em (c) e (d), a mesma empresa muda de fator pelo que **faz** no banco.
:::

::: exercicio 2. O teto que ninguém lembrou
Um banco tem 60 de nível 1 e 80 de nível 2A. Quanto conta? A tesouraria quer trocar 10 de 2A por 10 de nível 1. Quanto passa a contar?
:::

::: solucao
O 2A com desconto vale $80 \times 0{,}85 = 68$. O teto do nível 2 é $\tfrac{2}{3} \times 60 = 40$. Contam $60 + 40 = 100$.

Depois da troca: nível 1 de 70. O 2A vale $70 \times 0{,}85 = 59{,}5$, e o teto sobe para 46,7. Contam 116,7. O patrimônio em títulos não mudou, e o estoque cresceu quase 17. O ganho veio de sair do lado errado do teto.
:::

::: exercicio 3. A promessa e a multidão
No modelo das cem pessoas, com $R = 2$, o banco reduz a promessa de quem sai cedo de 1,28 para 1,10. Quantas pessoas precisam sair para que correr seja a melhor resposta? Quanto recebe quem espera, se só 25 saem? Quem ganha e quem perde?
:::

::: solucao
$f^* = (2 - 1{,}10)/(1{,}10 \times 1) = 0{,}818$. São mais de 81 pessoas, contra 56 antes. Quem espera recebe $2(1 - 0{,}275)/0{,}75 = 1{,}93$.

O banco ficou mais difícil de derrubar. Quem tem azar recebe menos, e quem tem sorte recebe mais. O seguro encolheu. A calma foi paga por quem precisa do dinheiro cedo, que costuma ser quem tem menos escolha.
:::

::: exercicio 4. O índice na véspera
Um banco tem 130 de ativos líquidos e 100 de saídas líquidas, com entradas abaixo do teto. No último dia do trimestre, usa 40 para quitar uma dívida com outro banco que venceria na semana seguinte. Qual é o LCR antes e depois? Na semana seguinte, ele toma os 40 de volta. O que mudou para um depositante?
:::

::: solucao
Antes, 130%. Depois, $90/60 = 150\%$. Na volta, 130% de novo.

Para o depositante, nada melhorou. O relatório do trimestre mostra 150%. Pela regra do inverso, o truque só funciona porque o índice já estava acima de 100% e a dívida saía por inteiro. Um painel com o valor diário e a média do período desfaz o efeito.
:::

::: exercicio 5. Prove o teto do nível 2
Mostre que "nível 2 no máximo 40% do total" equivale a "nível 2 no máximo dois terços do nível 1". Depois mostre que "2B no máximo 15% do total" implica 2B de no máximo $\tfrac{15}{85}$ da soma de nível 1 com 2A.
:::

::: solucao
Seja $T = N_1 + N_2$. A condição $N_2 \le 0{,}4T$ é $N_2 \le 0{,}4N_1 + 0{,}4N_2$, ou $0{,}6N_2 \le 0{,}4N_1$, isto é, $N_2 \le \tfrac23 N_1$. Cada passo é uma equivalência.

Seja $T = N_1 + A + B$. De $B \le 0{,}15T$ vem $0{,}85B \le 0{,}15(N_1 + A)$, logo $B \le \tfrac{15}{85}(N_1 + A)$. O programa usa ainda um terceiro limite para o 2B, porque os dois tetos agem juntos: se o nível 2 inteiro está no máximo, $T = N_1/0{,}6$, e $B \le 0{,}15T = \tfrac{15}{60}N_1$.
:::

## Um caso de qualificação: o conselho gostou do 118%
::: exercicio 6. A cooperativa digital
A Vereda é uma instituição fictícia do segmento S3, com 420 mil clientes. O conselho recebe este quadro, em milhões:

- índice simplificado simulado de 118%, com mínimo de 70% a partir de julho de 2027;
- 45% das captações chegam por três plataformas de investimento, com vencimento médio de quatro meses; na simulação, foram tratadas como varejo com seguro, a 6,5%;
- 9% das captações por plataforma vencem nos próximos 30 dias;
- captação total de 2.000; ativos líquidos de 105; saídas líquidas da simulação de 89, com entradas abaixo do teto;
- 40% dos ativos líquidos são limite pré-aprovado em uma linha do banco central, que nunca foi usada;
- a área de dados calcula o índice uma vez por mês, em planilha, cinco dias depois do fechamento;
- a diretora comercial propõe oferecer resgate imediato para crescer 30% no ano.

O presidente escreve: "estamos muito acima do mínimo; podemos acelerar". Responda em uma página: o que o 118% significa, o que muda em julho de 2027, e o que fazer com a proposta comercial.
:::

::: solucao Uma resposta defensável, comentada
**O número está errado para a regra que vai valer.** Captação por plataforma de terceiros entra com 100% do que vence ou pode ser resgatado em 30 dias [@bcb614, art. 14]. Plataformas somam 900. Vencem no mês 9%, ou 81. A simulação contou $81 \times 6{,}5\% = 5{,}3$. Deveria contar 81. As saídas líquidas sobem de 89 para cerca de 165, e o índice cai para $105/165 = 64\%$. Fica **abaixo** de 70%.

**A proposta comercial multiplica o problema.** Com resgate imediato, os 900 inteiros passam a contar, e não só os 81. O índice iria para perto de 10%. Uma mudança de produto, decidida fora da tesouraria, desfaz o plano de liquidez.

**A linha do banco central.** Os 40% estão no limite máximo que a norma aceita para esse item [@bcb614, art. 4º]. Nunca foi usada. Faça um teste pequeno neste mês.

**O dado.** A norma pede observação diária. Uma planilha mensal com cinco dias de atraso não consegue avisar antes da queda. Este é o prazo que não depende do mercado: comece por ele.

**Recomendação.** Não oferecer resgate imediato em plataforma. Alongar vencimentos, para que menos de 5% vença em cada mês. Levar parte dos clientes para conta própria, com salário e outro produto. Projeto do cálculo diário com entrega em março, dois ciclos antes da vigência. Rever a meta de 30%.

**A frase para o presidente:** "o 118% usa um fator que não vale para 45% do nosso dinheiro; com o fator certo, hoje estaríamos em 64%".

**Outra resposta também se sustenta:** manter o crescimento por plataforma e comprar títulos públicos na mesma proporção. Custa a diferença entre o que se paga ao cliente e o que o título rende. Se essa conta for negativa, o crescimento é prejuízo com aparência de sucesso. Mostre a conta antes de recusar.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Regra | Aceita o 118% | Aponta o fator da plataforma | Refaz o índice e cita a data de vigência |
| Produto | Ignora | Diz que é arriscado | Mostra que o resgate imediato muda a base da conta |
| Dado | "Melhorar relatórios" | Pede cálculo diário | Liga o prazo do dado ao dever de avisar |
| Reserva | Soma tudo | Nota a linha nunca usada | Propõe teste com data |
| Alternativa | Não há | Recusa a proposta | Compara com crescer comprando títulos, com conta |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** O tratamento de 100% para captação por plataforma, anunciado em dezembro de 2026, muda o prazo que bancos pequenos e médios oferecem nesses canais antes de entrar em vigor?

**Método.** Antes e depois, com comparação. Colete, toda semana, os títulos oferecidos em plataformas abertas: emissor, prazo, taxa, possibilidade de resgate. Compare instituições que terão de cumprir o LCRS com as que já cumpriam o LCR ou estão dispensadas. Escreva as hipóteses e a data de corte antes de olhar os dados.

**Dado.** Ofertas públicas nas próprias plataformas, respeitando os termos de uso de cada uma, e os dados trimestrais abertos do Banco Central por instituição.

**Ameaças à validade.** O juro básico muda no mesmo período e mexe em todos os prazos. Outra regra de 2026, sobre o uso do dinheiro coberto pelo fundo garantidor, atua na mesma direção. As plataformas escolhem o que mostrar.

**O que mudaria a conclusão.** Se os prazos se alongarem igual nos dois grupos, a causa é o juro, e não a norma.

# lembrar
## O que está em disputa hoje
**Trinta dias ou cinco?** O Comitê de Basileia discute se faltam medidas de prazo mais curto, como a posição de caixa projetada para cinco dias úteis, um prazo de sobrevivência e uma razão de liquidez sem hipóteses de saída, parente da alavancagem no capital. A outra posição é que o padrão já pede tudo isso ao supervisor, e que o problema é de aplicação [@bcbs2023, p. 25]. No relatório de 2024, o Comitê resumiu as análises e deixou os próximos passos em aberto [@bcbs582].

**As taxas de saída.** Uma tabela pode ser atualizada depois de cada crise. O risco é preparar sempre a crise anterior. Subir a taxa de um tipo de depósito empurra os bancos para outro, até que o outro vire o problema. O Brasil escolheu, em 2026, subir a de um **canal**, o das plataformas, e a de saldos altos na versão simplificada.

**Acesso ao banco central como parte da reserva.** A versão brasileira simplificada aceita contar, até um limite, o crédito pré-aprovado com garantias já depositadas no Banco Central [@bcb614, art. 4º]. Isso incentiva a preparar o caminho antes, que foi o que faltou ao Silicon Valley Bank. Também aproxima a reserva privada do socorro público. Onde fica a linha entre as duas coisas é uma escolha política.

## Três perguntas abertas e como investigar cada uma
::: aberto A digitalização acelerou as corridas ou só as tornou visíveis?
**Por que está aberta:** o relatório de 2024 atribui parte da velocidade de 2023 ao acesso digital e às redes sociais, e avisa que é difícil generalizar, porque poucos países foram atingidos e os governos agiram cedo [@bcbs582, seção 2].
**Método:** comparar, dentro do mesmo banco, clientes que usam só o aplicativo com clientes parecidos que usam agência, no dia de uma notícia ruim.
**Dado:** registros de acesso e de saque, anônimos, em ambiente do próprio banco ou do supervisor.
**Ameaça à validade:** quem prefere o aplicativo já é diferente: mais jovem, mais informado, com mais contas.
**O que mudaria a conclusão:** se, com o mesmo saldo e o mesmo setor, os dois grupos saírem na mesma velocidade, a tecnologia é o meio, e não a causa.
:::

::: aberto O vínculo medido pela norma prevê quem fica?
**Por que está aberta:** Iyer e colegas mostram que conta antiga protege, e que outros vínculos mudam de sinal conforme a saúde do banco. O estudo é de um banco só [@iyer2015, p. 3-5].
**Método:** testar os critérios brasileiros, três anos e outro produto ou salário, contra saídas observadas em semanas de notícia negativa.
**Dado:** base de depósitos com histórico, em parceria com uma instituição.
**Ameaça à validade:** quase não há corridas para observar, e uma notícia ruim não é uma corrida.
**O que mudaria a conclusão:** se o saldo acima do seguro explicar quase tudo, o tempo de conta é um campo caro que informa pouco.
:::

::: aberto Uma exigência de liquidez no segmento médio encarece o crédito?
**Por que está aberta:** Banerjee e Mio não acharam efeito no Reino Unido, com juros muito baixos. Não encontramos, nesta busca, estudo equivalente para a ampliação brasileira, que ainda vai começar.
**Método:** comparar instituições pouco acima e pouco abaixo do limite de porte que separa os segmentos, antes e depois de julho de 2027.
**Dado:** taxas e volumes por instituição, publicados pelo Banco Central.
**Ameaça à validade:** bancos perto do limite podem crescer menos de propósito, para não mudar de segmento.
**O que mudaria a conclusão:** se o ajuste vier todo de empréstimos a outros bancos, o caso brasileiro repete o britânico.
:::

## Leve isto para a segunda-feira
Um relatório de liquidez de uma página responde a oito linhas. O exemplo é fictício.

| Linha | Exemplo preenchido |
|---|---|
| Índice de ontem e faixa dos últimos 90 dias | 109%; de 104% a 121% |
| O que mais mexeu desde a semana passada | Títulos dados em garantia: −6 pontos |
| Estamos no teto de entradas? | Não; faltam 56 milhões para chegar lá |
| Dia em que o caixa acaba, se a saída vier em três dias | Dia 9 |
| Dez maiores depositantes, e quantos do mesmo setor | 14% do total; seis de tecnologia |
| Reserva que depende de um caminho nunca testado | 22 milhões; teste marcado para dia 12 |
| Premissas mudadas neste trimestre | Uma; índice com a premissa antiga: 105% |
| Quem avisa o Banco Central, e a partir de que número | Selma; previsão abaixo de 103% |

A linha das premissas é a que mais falta nos relatórios reais. A do dia em que o caixa acaba é a que mais muda decisões.

**Quando não usar.** O LCR foi feito para quem recebe depósitos e empresta. Uma empresa comum tem um problema parecido e outra ferramenta: o fluxo de caixa projetado por semana, com a pergunta "e se os dois maiores clientes atrasarem?". Para a sua reserva pessoal, o raciocínio serve e os fatores não. E, quando a dúvida é se o banco **vale** mais do que deve, nenhuma medida de liquidez responde. Esta aula explica regras lidas em 28 de dezembro de 2026, que podem mudar. Ela não substitui a leitura da norma vigente nem a orientação da área responsável e de quem é habilitado para isso.
