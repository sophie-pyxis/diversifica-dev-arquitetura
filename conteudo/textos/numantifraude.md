# ideia
## Um número só defende uma decisão quando traz junto o que o derruba
Cauê saiu da primeira passada com uma frase boa: 0,7 custa 225 mil, e muda se o atrito passar de 16,50. Repare no que essa frase tem que "o modelo pega 90%" não tem. Ela diz o valor, a decisão que ele sustenta e a condição em que a decisão cai.

::: definicao Número defensável, nesta aula
Um número é **defensável** quando quem o apresenta sabe dizer quatro coisas:

1. **Origem**: contado, medido em amostra, estimado ou combinado entre pessoas.
2. **Faixa**: entre que valores ele pode estar de verdade.
3. **Virada**: o valor a partir do qual a decisão muda.
4. **Bolso**: quem paga aquela parcela.
:::

As quatro perguntas são da aula. A terceira é a que mais rende em uma entrevista, porque compara as outras. Se a faixa inteira fica do mesmo lado da virada, a discussão acabou. Se a virada mora dentro da faixa, você achou o que medir. Nas contas de Cauê, o atrito foi estimado em 15 e a virada está em 16,46. A folga é de 9,8%. Pouca gente estima atrito com erro menor que 10%.

Daqui em diante, a aula faz três coisas com a folha dele. Mostra que quase toda a briga cabe em uma razão. Procura os números que faltaram: quantas pessoas são necessárias, quanto vale um minuto fora do ar, quantas vezes a mesma cliente é parada. E lê cada linha perguntando de onde veio.

## Três tradições escolhem o corte de três jeitos
Quem avalia antifraude discute "o melhor modelo" como se houvesse um critério só. Há pelo menos três, e eles discordam.

**Menor custo total.** É o da primeira passada. No grupo de Luxemburgo que a aula já citou, Alejandro Bahnsen e colegas criticaram a prática de supor que toda fraude perdida custa o mesmo, por exemplo cem vezes uma análise. Propuseram usar o valor da própria transação, porque as perdas vão de poucos a milhares de euros [@bahnsen2013, p. 2]. Sebastiaan Höppner e colegas chegaram à regra equivalente para transferências: agir quando a chance de fraude passa do custo da ação dividido pelo valor [@hoppner2020, p. 5].

**Teto para um dos erros.** Fixe quantos honestos aceita parar, e pegue o máximo de fraude dentro disso. É o critério de Neyman e Pearson, que Foster Provost e Tom Fawcett usam como exemplo: três modelos, três tetos, e um vencedor diferente em cada teto [@provost2001, p. 3].

**Capacidade fixa.** Fixe quantos casos a equipe consegue olhar. David Hand e colegas, estudando cartões, definiram duas medidas lado a lado: uma minimiza o custo total da empresa; a outra minimiza a fraude, dado o número máximo de investigações que ela pode pagar [@hand2008].

| Critério | O que é fixo | O que ele esquece se usado sozinho |
|---|---|---|
| Menor custo | O preço de cada erro | Se há gente para cumprir o plano |
| Teto | Honestos parados | Quanto a fraude que passa custa |
| Capacidade | Horas da equipe | Se a equipe tem o tamanho certo |

Os três se encontram quando os números batem. Um teto equivale a um preço, e uma capacidade também. A diferença está em quem consegue responder. Uma diretoria trava em "quanto custa uma pessoa honesta parada?" e responde na hora a "quantas por dia vocês aceitam?". Provost e Fawcett, no livro que escreveram para negócios, notam que pôr um limite de verba muda o ponto de operação **e** pode mudar qual modelo vence. O exemplo de nota de rodapé deles é uma equipe fixa de analistas de fraude [@provost2013, p. 213-214].

A regra de decisão pagamento a pagamento, a fila de analistas em dia comum e a resposta de quem frauda estão em [aula:bancocanais]. Aqui a pergunta é outra: **como defender os números diante de alguém que vai empurrá-los**.

A ideia de descontar um erro do outro é mais velha que o cartão de crédito. Vickers e Elkin atribuem a fórmula de ganho líquido, acertos menos alarmes falsos com peso, a Charles Peirce, lógico do século 19 [@vickers2006]. O que mudou foi o tamanho: hoje ela roda oito milhões de vezes por dia, e um peso mal escolhido se repete oito milhões de vezes.

## A quantidade ótima de fraude não é zero, e dizer isso exige cuidado
Em 1968, o economista Gary Becker abriu um artigo sobre crime e castigo com duas perguntas incômodas: quantos delitos devem ser permitidos, e quantos infratores devem ficar impunes? O raciocínio, como o reconstrói uma dissertação de direito da Universidade Federal de Santa Catarina, soma o dano do crime e o custo de preveni-lo. A melhor política é a que minimiza a soma, e nela sobra algum crime, porque a prevenção também consome recursos [@cardoso2018, p. 109, 152]. É a barra empilhada de Cauê, meio século antes.

A mesma dissertação mostra quem discorda. A tradição retributiva responde que o direito deve fazer o que é correto, e que o custo não decide o que é justo [@cardoso2018, p. 111]. Michel Foucault leu Becker por outro lado. Para ele, a pergunta deixou de ser "como punir" e passou a ser o que se tolera [@cardoso2018, p. 115]. É uma boa descrição do que um corte faz.

O modelo antifraude difere do de Becker em um ponto que pesa contra o banco. Em Becker, o custo de prevenir é da sociedade, em polícia e tribunal. No Pix, boa parte dele recai sobre **uma pessoa honesta sorteada pelo modelo**, que não votou na regra. Por isso a aula trata o atrito como dano, e não como despesa.

Na sala, a frase "aceito 100 fraudes por milhão" soa mal, e com razão, se parar aí. Complete: "aceito que passem, e tenho um caminho de devolução e de atendimento para quem perdeu". A aceitação é da estatística, nunca da pessoa.

## "Custo total" soma dinheiro de bolsos diferentes
A folha soma 90 mil de fraude com 135 mil de atrito. A soma supõe que as duas parcelas doem no mesmo lugar. Na Europa, elas não doem. A Autoridade Bancária Europeia e o Banco Central Europeu reuniram os relatórios de fraude de 2024: nas transferências, as pessoas e empresas que usam o serviço ficaram com cerca de 85% das perdas. Nos cartões, com 38% [@ecb2025, p. 35].

No Brasil, uma dissertação da Universidade de São Paulo sobre fraude em cartões registra a visão do próprio mercado: a fraude entra como custo operacional e é repassada a consumidores e à sociedade [@oliveira2015]. Se é assim, a perda que "o banco absorve" também volta, em tarifa e em juros.

No Reino Unido, desde outubro de 2024, a regra é outra. O regulador informa que, nos primeiros 21 meses, 89% do dinheiro perdido em golpes dentro do escopo voltou para as vítimas [@psr2026]. Os dois números medem populações e regras diferentes, então não servem para dizer quem é melhor. Servem para uma coisa: **a mesma fraude de 900 pode pesar 135 ou 800 no caixa de um banco**, conforme a regra do país. O que isso faz com o corte ótimo aparece em "Quebre de propósito".

## O que fica com as aulas vizinhas
- O desenho, o estado e a latência do caminho estão em [aula:sdantifraude].
- O que fazer quando a nota não chega a tempo, com as normas do Pix, está em [aula:fraudelinha].
- Por que um alerta bom erra tanto quando o caso é raro está em [aula:taxabase].
- Multiplicar faixas de erro é de [aula:ordemgrandeza]. A abertura da conversa e a divisão do tempo são de [aula:abrircaso] e [aula:metodosd].

# imagine
## O detector acerta nos dois erros e esconde três coisas
**Onde acerta.** O ajuste certo depende da casa. Uma cozinha industrial e um depósito de papel pedem sensibilidades diferentes, com o mesmo aparelho.

**Onde engana.** Quem ouve o alarme falso é a mesma família que perderia a casa. Ela sente os dois erros e regula bem o aparelho. No banco, quem escolhe o corte não é quem fica parado no caixa do mercado, nem quem perde a poupança.

**O que esconde.**

- **A pilha tirada é invisível para quem fabrica o detector.** A cliente que parou de usar o Pix daquele banco também não aparece em nenhum relatório de fraude.
- **O detector toca sozinho.** O alerta do banco chama uma pessoa, e pessoas acabam. Mil alarmes por dia não tocam mais alto: ficam sem resposta.
- **Fumaça não aprende.** Quem frauda testa o corte e muda de valor.

# preveja
## "Pega 90%" ancora a conversa no número errado
Antes de olhar a conta, tente dizer quantas pessoas honestas cada corte prende **por fraude a mais**. A folha dá os totais, e o olho compara os totais. A decisão mora na diferença entre um corte e o vizinho.

| De um corte para o seguinte | Fraudes a mais | Honestos a mais | Honestos por fraude |
|---|---|---|---|
| nenhum → 0,9 | 250 | 800 | 3,2 |
| 0,9 → 0,7 | 150 | 8.200 | 54,7 |
| 0,7 → 0,5 | 50 | 31.000 | 620 |

As primeiras 250 fraudes saem baratas. As 150 seguintes custam dezessete vezes mais, cada uma. As últimas 50 custam 620 pessoas paradas por golpe evitado. A média do corte 0,5, 89 pessoas por fraude, esconde que o último pedaço é sete vezes pior que ela.

```svg alt="Barras de honestos parados por fraude a mais: 3,2 do nada ao corte 0,9; 54,7 do 0,9 ao 0,7; 620 do 0,7 ao 0,5" legenda="Cada barra é um passo para um corte mais rígido. A última fatia de fraude custa quase duzentas vezes mais que a primeira."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">honestos parados por fraude a mais</text><text x="14" y="60" font-size="15" text-anchor="start" fill="#a9b7c6">nenhum → 0,9</text><rect x="14" y="68" width="4" height="24" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="28" y="86" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">3,2</text><text x="14" y="122" font-size="15" text-anchor="start" fill="#a9b7c6">0,9 → 0,7</text><rect x="14" y="130" width="26" height="24" rx="4" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="50.4677" y="148" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">54,7</text><text x="14" y="184" font-size="15" text-anchor="start" fill="#a9b7c6">0,7 → 0,5</text><rect x="14" y="192" width="300" height="24" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="324" y="210" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">620</text></svg>
```

Outra disciplina usa essa tabela todos os dias. A saúde pública compara tratamentos pelo custo de cada resultado **a mais**, e não pelo custo médio. Em voz alta, a versão para a entrevista é curta: "o 0,5 pega 50 fraudes a mais que o 0,7, e cada uma delas para 620 pessoas honestas". Quem ouve isso raramente pergunta de novo pelos 90%.

## O corte já diz quanto você acha que custa parar alguém
Andrew Vickers e Elena Elkin, em medicina, inverteram a pergunta do custo. Em vez de pedir a uma médica o preço de cada erro, perguntaram a partir de que risco ela trataria. Se ela hesita em 10%, está dizendo que deixar de tratar quem precisa é nove vezes pior do que tratar à toa [@vickers2006]. O limiar **é** a opinião sobre os erros, escrita de outro jeito.

Faça o mesmo com os cortes. Quem defende 0,5 está dizendo, sem perceber, que parar uma pessoa honesta custa menos de 1,45. Quem defende 0,9 diz que custa mais de 16,46. Em uma sala dividida, isso muda o tom. Em vez de "você é frouxo com fraude", a frase vira: "pelo seu corte, parar alguém por duas horas vale menos que um café. É isso mesmo?".

O direito faz a conta há séculos, sem calculadora. William Blackstone escreveu que é melhor dez culpados escaparem do que um inocente sofrer. O jurista Alexander Volokh colecionou as versões da frase e achou de tudo: um, cinco, cem, e mil culpados por inocente, este em Maimônides, para a pena de morte [@volokh1997]. O artigo é bem-humorado e o achado é sério: gente cuidadosa nunca concordou sobre o número. Um corte antifraude escolhe um $n$ todos os dias. Com 0,5, o último pedaço aceita 620 honestos por culpado, a razão de Blackstone virada do avesso. A comparação tem limite: reter um Pix por minutos é muito menos que prender alguém. Ela serve para lembrar que o número é uma escolha, e que precisa de dono.

## "Só 0,9% dos honestos" para quase um quarto deles em um mês
Nove mil em um milhão são 0,9%. Parece pouco. Preveja: uma pessoa que faz 30 Pix por mês passa quantos meses sem ser parada?

```python rodar
for retidos in (40_000, 9_000, 800):
    r = retidos / 1_000_000
    mes = 1 - (1 - r) ** 30
    ano = 1 - (1 - r) ** 360
    print(f"{retidos:>6} por milhão: {mes:5.1%} no mês, {ano:5.1%} no ano, {360 * r:.1f} vezes")
```

Com o corte 0,7, 23,8% dessas pessoas são paradas ao menos uma vez **no mês**, e 96% no ano. O número por transação esconde o número por pessoa. A conta supõe que cada Pix seja um sorteio separado, e aí ela erra em uma direção conhecida: o modelo não sorteia, ele olha hábitos. Quem foi parada uma vez tende a ser parada de novo. A maioria será menos incomodada do que a tabela diz, e uma minoria, muito mais.

Peça sempre os dois denominadores. "0,9% dos pagamentos" é verdade para a área de risco. "Uma em cada quatro clientes por mês" é o que o atendimento vai ouvir.

## Preveja quantas pessoas o corte barato pede
Última previsão, e a mais importante. O Banco Pitanga avalia 8 milhões de Pix por dia, como na aula [aula:sdantifraude]. O corte 0,7 retém para **análise**. Se cada analista confere 72 casos por dia, quantos analistas são? Escreva um palpite antes de seguir.

# rodar
## O corte de 225 mil precisa de mil pessoas
A folha de Cauê traz custo por milhão de Pix e nunca diz quantos milhões. O programa multiplica. Os 72 casos por pessoa são cinco minutos cada, em seis horas úteis. A última coluna supõe um passo antes do analista: a cliente confirma no próprio aparelho. Nela, 95% dos honestos se liberam sozinhos, e 40% das fraudes também passam, porque a vítima enganada confirma. Todos esses números são inventados.

```python rodar
import math

POR_DIA = 8_000_000
POR_PESSOA = 72
ALERTAS = {"0,5": (450, 40_000), "0,7": (400, 9_000), "0,9": (250, 800)}

print("corte  retidos/dia  pessoas  com confirmação")
for corte, (fraude, honesto) in ALERTAS.items():
    dia = POR_DIA / 1_000_000
    total = dia * (fraude + honesto)
    # 95% dos honestos confirmam sozinhos no aparelho
    # 40% das fraudes também passam pela confirmação
    sobra = dia * (0.60 * fraude + 0.05 * honesto)
    linha = (
        f"{corte}   {total:>10,.0f}"
        f"  {math.ceil(total / POR_PESSOA):>7,}"
        f"  {math.ceil(sobra / POR_PESSOA):>7,}"
    )
    print(linha.replace(",", ".").replace("0.", "0,", 1))
```

São 75.200 retidos por dia e **1.045 analistas**. O melhor corte da primeira passada não pode ser cumprido por quase nenhum banco. Até o 0,9 pede 117.

```svg alt="Analistas por corte: com tudo para análise, 4.495, 1.045 e 117; com confirmação antes, 253, 77 e 22" legenda="Vermelho: todo retido vai para uma pessoa. Verde: a cliente confirma primeiro no aparelho. A escala é a mesma."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">analistas necessários por dia</text><text x="14" y="74" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">0,5</text><rect x="56" y="44" width="270" height="22" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="334" y="61" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">4.495</text><rect x="56" y="72" width="15" height="22" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="79.1969" y="89" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">253</text><text x="14" y="142" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">0,7</text><rect x="56" y="112" width="63" height="22" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="126.77" y="129" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">1.045</text><rect x="56" y="140" width="5" height="22" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="68.6251" y="157" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">77</text><text x="14" y="210" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">0,9</text><rect x="56" y="180" width="7" height="22" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="71.0278" y="197" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">117</text><rect x="56" y="208" width="4" height="22" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="68" y="225" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">22</text><rect x="14" y="256" width="20" height="14" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="42" y="269" font-size="15" text-anchor="start" fill="#fb8b8b">tudo para análise</text><rect x="200" y="256" width="20" height="14" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="228" y="269" font-size="15" text-anchor="start" fill="#34d399">com confirmação</text></svg>
```

Olhe o que aconteceu com o argumento. Em dinheiro, talvez feche: 72 casos a 15 cada dão 1.080 por pessoa e por dia, o que paga um salário com folga. Em gente, não fecha: ninguém contrata e treina mil pessoas para uma regra que será revista no mês que vem. O custo diz se vale a pena. A capacidade diz se é possível. **As duas contas precisam aparecer na mesma folha.**

A confirmação automática muda a ordem de grandeza: 77 pessoas em vez de 1.045. Ela tem um preço, e ele não está na coluna. Como 40% das fraudes retidas também se confirmam, passam 260 fraudes, e não 100. São 234 mil de perda, mais 18 mil de confirmações a 2 cada, mais 7 mil de análises.

| Plano | Custo por milhão de Pix | Pessoas |
|---|---|---|
| 0,7, tudo para análise | 225 mil | 1.045 |
| 0,9, tudo para análise | 237 mil | 117 |
| 0,7, confirmação e depois análise | 259 mil | 77 |
| 0,9, confirmação e depois análise | 317 mil | 22 |

Leia a tabela de baixo para cima, procurando a primeira linha que a sua equipe **não** cumpre. Com 200 pessoas, o melhor plano possível é o 0,9 com análise. Com 80, é o 0,7 com confirmação. Com 40, é o último. A pergunta "qual é o melhor corte?" não tem resposta sem a coluna da direita.

A tabela também diz quanto vale contratar. De 22 para 77 pessoas, a conta cai 58 mil por milhão de Pix, ou 464 mil por dia: mais de 8 mil por pessoa e por dia. De 117 para 1.045, cai 12 mil por milhão, ou 96 mil por dia: uns 100 por pessoa e por dia, que não pagam o salário de ninguém. O primeiro reforço se paga muitas vezes, e o último, nunca.

O efeito da equipe aparece também fora do caso inventado. Um simulador do Pix feito por pesquisadores de Manaus, calibrado com dados abertos do Banco Central, cortou a equipe de análise pela metade e deixou o resto igual. Os alertas que venciam sem ninguém olhar foram de 2% para 77%. A vantagem de uma regra fixa sobre outra, que olhava o tamanho da fila, sumiu [@pixsim2026, p. 14]. É simulação, sem revisão por pares, e os tempos de análise são suposição dos autores. A direção é o que interessa: a melhor regra **depende** da equipe.

## Cada corte vence em uma faixa de preço
Agora a pergunta de Ingrid, "eu confiaria nisso?". Em vez de recalcular para cada atrito que ela inventar, calcule de uma vez onde cada corte vence.

```python rodar
CORTES = {"0,5": (450, 40_000), "0,7": (400, 9_000), "0,9": (250, 800), "nenhum": (0, 0)}


def custo(corte, atrito, fraudes=500, perda=900):
    pega, honestos = CORTES[corte]
    passam = fraudes * (1 - pega / 500)
    return passam * perda + honestos * atrito


def melhor(**k):
    return min(CORTES, key=lambda c: custo(c, **k))


def viradas(limite=400, passo=0.01, **k):
    antes, saida = None, []
    for i in range(int(limite / passo) + 1):
        agora = melhor(atrito=i * passo, **k)
        if agora != antes:
            saida.append((round(i * passo, 2), agora))
            antes = agora
    return saida


for preco, corte in viradas():
    print(f"a partir de {preco:>6.2f} por honesto: {corte}")
print()
for fraudes in (1000, 500, 456, 455, 300, 56):
    print(fraudes, "fraudes por milhão:", melhor(atrito=15, fraudes=fraudes))
```

O programa anda de centavo em centavo, e por isso mostra o primeiro valor depois da virada. A primeira parte é um mapa completo: até 1,45 vence o 0,5; daí até 16,46, o 0,7; até 281,25, o 0,9; acima disso, não reter ninguém. Uma defesa com esse mapa não trava em nenhum "e se o atrito for 30?".

```svg alt="Régua do custo por honesto retido: o corte 0,5 vence até 1,45; o 0,7 até 16,46; o 0,9 até 281; depois, nenhum. O 15 da folha e o 20 medido ficam de lados opostos da virada de 16,46" legenda="Ache o seu custo na régua e leia o corte. Os dois triângulos azuis estão perto um do outro e em faixas diferentes."
<svg viewBox="0 0 400 216" font-family="system-ui"><rect width="400" height="216" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">quem vence, conforme o custo do honesto</text><rect x="20" y="96" width="43" height="46" fill="#fb8b8b" stroke="#0f1419" stroke-width="3"/><text x="41.3246" y="125" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">0,5</text><rect x="63" y="96" width="97" height="46" fill="#facc15" stroke="#0f1419" stroke-width="3"/><text x="111.306" y="125" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">0,7</text><rect x="160" y="96" width="114" height="46" fill="#34d399" stroke="#0f1419" stroke-width="3"/><text x="216.809" y="125" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">0,9</text><rect x="274" y="96" width="106" height="46" fill="#a9b7c6" stroke="#0f1419" stroke-width="3"/><text x="326.828" y="125" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">nenhum</text><path d="M63 142v12" stroke="#e6edf3" stroke-width="2"/><text x="62.6491" y="172" font-size="15" text-anchor="middle" fill="#e6edf3">1,45</text><path d="M160 142v12" stroke="#e6edf3" stroke-width="2"/><text x="159.962" y="172" font-size="15" text-anchor="middle" fill="#e6edf3">16,46</text><path d="M274 142v12" stroke="#e6edf3" stroke-width="2"/><text x="273.656" y="172" font-size="15" text-anchor="middle" fill="#e6edf3">281</text><path d="M156 96l-6 -14h12z" fill="#6aaeff"/><text x="152.242" y="74" font-size="15" text-anchor="end" fill="#6aaeff">folha: 15</text><path d="M168 96l-6 -14h12z" fill="#6aaeff"/><text x="171.765" y="74" font-size="15" text-anchor="start" fill="#6aaeff">medido: 20</text><text x="200" y="200" font-size="15" text-anchor="middle" fill="#a9b7c6">custo por pessoa honesta retida (escala que multiplica)</text></svg>
```

A segunda parte costuma surpreender. O atrito continua em 15, e mudou a quantidade de fraude. Com 456 por milhão, vence o 0,7. Com 455, o 0,9. **Uma queda de 9% na fraude troca o corte**, sem que o modelo, a equipe ou o atrito tenham mudado.

O motivo é que os números da folha só entram na decisão por uma razão entre eles.

::: teorema Só uma razão decide
Seja $f$ o número de fraudes por milhão, $L$ a perda por fraude e $c$ o custo de um honesto retido. O corte $i$ pega uma parcela $a_i$ das fraudes e retém $e_i$ honestos. A ordem dos cortes por custo depende de $c$, $L$ e $f$ só por meio de
$$ k = \frac{c}{f L} . $$
:::

::: demonstracao
O custo do corte $i$ é $C_i = f(1-a_i)L + e_i c$. Como $fL > 0$, dividir todos os custos por $fL$ não muda qual é maior. Sobra $C_i/(fL) = (1-a_i) + e_i k$, que depende dos três números só através de $k$.
:::

Provost e Fawcett desenham a mesma ideia como retas de custo igual, cuja inclinação junta preço e raridade [@provost2001, p. 5]. A consequência prática é boa: dobrar o atrito, cortar a fraude pela metade e cortar a perda média pela metade são **a mesma pergunta**. Hoje $k$ vale $15/(500 \times 900)$, um honesto para cada 30 mil de fraude por milhão. A virada entre 0,7 e 0,9 está em $0{,}30/8200$. A folga é de 9,8% para o atrito subir, ou de 8,9% para a fraude ou a perda caírem. Quem decora esses dois números responde a qualquer variação de cabeça.

## Doze mil de diferença cabem no acaso, e mesmo assim é preciso escolher
A outra metade da pergunta de Ingrid é sobre sorte. A folha veio de **um** milhão de Pix. Outro milhão traria 480 fraudes, ou 525. A distância entre 0,7 e 0,9 vem de 150 fraudes contra 8.200 honestos. O programa sorteia de novo as duas quantidades, 200 vezes, com três formas de repartir as perdas. A média é sempre 900.

```python rodar
import random


def sorteio(s, media):
    # contagem de Poisson aproximada pela normal
    return max(0, round(s.gauss(media, media**0.5)))


def perda(s, n, cauda):
    # valores com média 900; cauda maior, mais desigual
    mu = -cauda * cauda / 2
    return sum(900 * s.lognormvariate(mu, cauda) for _ in range(n))


def disputa(cauda, meses, voltas=200):
    s = random.Random(11)
    vence = 0
    for _ in range(voltas):
        extra = perda(s, sorteio(s, 150 * meses), cauda)
        atrito = 15 * sorteio(s, 8200 * meses)
        vence += extra > atrito
    return vence / voltas


for nome, cauda in (("todas iguais a 900", 0.0), ("desiguais", 1.0), ("muito desiguais", 1.8)):
    partes = [f"{disputa(cauda, m):.0%}" for m in (1, 6)]
    print(f"{nome}: 0,7 vence em {partes[0]} (1 milhão), {partes[1]} (6 milhões)")
```

Com perdas todas iguais, o 0,7 ganha em 86% dos meses sorteados. Com perdas muito desiguais, em 56%, perto de uma moeda. Por quê? Porque a média de 900 passa a vir de poucos casos enormes, e em muitos meses nenhum deles cai entre os 150. Seis vezes mais dados ajudam bastante no primeiro cenário e menos no terceiro.

Perda desigual é o comum. Em uma base pública de comércio eletrônico, com 20.663 fraudes, o 1% de maior valor concentrava 10,6% de todo o dinheiro fraudado [@cuervo2026, p. 2].

O que fazer com 56%? A resposta instintiva é "então não dá para concluir". Vickers e colegas discordam, com um argumento que vale decorar. Alguém precisa pegar um ônibus para a estação. Uma linha chega a tempo em 70% dos dias, a outra em 67%, e a diferença não tem significância estatística. A pessoa deve pegar a de 70%, porque ficar parada na calçada não é uma opção. Quando a decisão é obrigatória, escolha o maior valor esperado. A incerteza serve para decidir **se vale medir mais**, e não para adiar [@vickers2023, p. 3, 6].

A frase de Cauê fica assim: "escolho 0,7, porque é o melhor palpite de hoje. A chance de eu estar errado é grande, então deixo o corte em uma configuração que muda em um dia e marco a revisão para daqui a 30". Escolher e duvidar cabem na mesma frase.

## O tempo também é uma conta de gente na fila
O pico é de 741 Pix por segundo, e o caminho de decisão leva 75 milissegundos em [aula:sdantifraude]. Quantas avaliações estão em andamento ao mesmo tempo? A lei de Little responde: chegada vezes permanência. São $741 \times 0{,}075 \approx 56$.

Suponha que o serviço aceite 200 avaliações simultâneas. Ele enche quando cada uma passa a levar $200/741 = 0{,}27$ segundo. Se uma dependência engasgar e responder em 2 segundos, seriam precisos 1.482 lugares. O sistema para, embora nada tenha "caído".

Essa conta justifica o limite de tempo sem falar em pressa: ele existe para a lentidão de um vizinho não ocupar todos os lugares. A lei e as suas condições estão em [aula:little]. O que decidir quando o limite vence está em [aula:fraudelinha].

## O mesmo ato tem dois preços na folha, e a banca vai notar
No corte 0,7, reter custa 15. No desafio da parada, reter custa 2. São a mesma palavra e dois atos. Quinze é uma ligação, uma espera e gente que vai embora. Dois é um pedido de confirmação na tela.

Se o ato de 2 existe na hora da pane, por que não usá-lo todo dia? A conta tenta: com 2 por honesto, o corte 0,7 custaria 90 + 18 = 108 mil, menos da metade dos 225. Falta o que a confirmação deixa passar. Chame de $s$ a parcela das fraudes retidas que ela segura mesmo. A perda passa a ser $450 - 360s$, em milhares, e o plano empata com a análise quando

$$ 450 - 360\,s + 18 = 225 \quad\Rightarrow\quad s = \frac{243}{360} = 67{,}5\% . $$

**Se a confirmação segura mais de 67,5% do que a análise seguraria, ela vence em dinheiro.** Abaixo disso, vence a análise, quando há gente para fazê-la. Quem descobre esse número na frente de Ingrid trocou a pergunta "qual corte?" pela pergunta "qual ação?", que costuma render mais. A resposta varia com o golpe: contra quem invadiu a conta, a confirmação no aparelho antigo separa bem; contra quem convenceu a vítima, quase nada.

# linhas
## "500 fraudes" já vem com o corte antigo dentro
Pergunte à folha: quem contou essas 500? O banco só vê com certeza a fraude que **passou** e virou reclamação. As que foram retidas nunca se completaram. Para chegar ao total, alguém somou as que passaram com as que "teriam sido", ou dividiu.

A divisão tem uma armadilha. Suponha que o corte em uso seja o 0,7 e que 100 fraudes por milhão passem. Se ele pega 80%, o total é $100/(1-0{,}80) = 500$. Se pega 75%, o total é 400, e a tabela de viradas já respondeu: com menos de 456, o melhor corte é o 0,9. **Cinco pontos de dúvida sobre o alcance trocam a decisão.** E o alcance é justamente a parte que ninguém consegue contar, porque exige saber quantos retidos eram fraude mesmo. Os limites do que se pode saber sobre quem foi recusado estão provados em [aula:fraudelinha].

Há ainda a pergunta de qual reclamação vale. No Pix de 2025, 0,030% das transações foram contestadas e 0,0056% tiveram a contestação aceita, com valor médio de 1.975 reais no segundo grupo [@pixsim2026, p. 6]. São 300 ou 56 fraudes por milhão, conforme a definição. Leve as duas para a conta de Cauê, com a perda de 1.975 e o atrito de 15:

| Definição | Fraudes por milhão | $fL$ em relação à folha | Custo com 0,7 | Custo com 0,9 | Vence |
|---|---|---|---|---|---|
| Contestada | 300 | 1,32 | 253 mil | 308 mil | 0,7 |
| Aceita | 56 | 0,25 | 157 mil | 67 mil | 0,9 |

Os cortes continuam fictícios, e o banco também. O que a tabela mostra é que **a definição de fraude escolhe o corte antes do modelo**. A contestada inclui arrependimento e engano. A aceita deixa de fora quem não conseguiu provar e quem nem reclamou. Nenhuma das duas é "a taxa de fraude". Diga qual usou.

## A taxa-base muda de país, de meio e de mês
Cauê usa 0,05%. É muito? Depende de com quem se compara, e as fontes medem coisas diferentes.

| Onde | Fraude sobre o número de transações | Fonte |
|---|---|---|
| Cartões emitidos na Europa, 2024 | 0,015% | [@ecb2025, p. 12] |
| Transferências na Europa, segundo semestre de 2024 | 0,003% | [@ecb2025, p. 11] |
| Pix contestado, 2025 | 0,030% | [@pixsim2026, p. 6] |
| Pix com contestação aceita, 2025 | 0,0056% | [@pixsim2026, p. 6] |
| Banco Pitanga | 0,05% | inventado |

O caso exagera a fraude, de três vezes em relação aos cartões europeus a nove em relação ao Pix aceito. Uma boa candidata diz isso antes que perguntem.

A taxa também anda. Nas transferências instantâneas da Europa, o número de operações cresceu 98% em três anos e o de fraudes, 175% [@ecb2025, p. 13]. A fraude por operação subiu, mesmo com o valor fraudado crescendo menos que o valor total. Quem acompanha só a taxa em dinheiro veria melhora; quem acompanha a taxa em número veria piora. As duas estão certas.

A lição para a entrevista: ao citar uma taxa-base, diga **sobre o quê** (número ou valor), **em que período** e **contada por quem**. São três palavras, e elas separam quem leu de quem ouviu falar.

## "Perda média de 900" quase nunca é a perda de alguém
A média serve para multiplicar pelo total. Ela falha quando você a usa para descrever um caso, ou para prever um mês. A simulação mostrou o segundo efeito. O primeiro tem uma consequência no corte: se 1% das fraudes leva 10% do dinheiro, pegar **aquelas** vale dez vezes mais que pegar outras quaisquer.

Milton Cuervo Ramírez e colegas, da Universidade de Antioquia, mediram quanto isso muda. Em 84 mil transações públicas, compararam um corte fixo de 0,5 com a regra que olha o valor, supondo 10 dólares por revisão. O corte fixo pegou 37% das fraudes e 23% do dinheiro. A regra por valor pegou 56% das fraudes e 78% do dinheiro, e o custo total caiu pela metade [@cuervo2026, p. 6-7]. O corte fixo achava as fraudes parecidas umas com as outras. O dinheiro estava em outras.

Guarde o preço dessa vitória para "Quebre de propósito": a regra por valor também parou 7,9% das compras honestas.

## Os 15 do atrito se montam em voz alta
"Quanto custa reter alguém honesto?" costuma receber um "não temos esse dado". Dá para responder melhor. Monte o número por partes, com uma faixa em cada uma, e diga qual parte domina. Os valores abaixo são inventados.

| Parte | Conta | Faixa |
|---|---|---|
| Atendimento | 5 minutos de analista | 3 a 6 |
| Ligação da cliente | 1 em cada 4 liga, a 8 cada | 1 a 3 |
| Pagamento perdido | margem do que não foi feito | 0 a 1 |
| Saída | 1 em cada 200 vai embora, e valia 1.500 | 2 a 20 |
| **Total** | | **6 a 30** |

A soma dá uma faixa que contém a virada de 16,46. A saída domina: ela sozinha tem mais incerteza que as outras três juntas. Então a pergunta de pesquisa já tem nome: **que parte de quem foi retida à toa deixa de usar a conta?**

O que a pesquisa sabe sobre isso é pouco. Florian Wallny notou que os estudos de custo de fraude não contavam a recusa errada, relatou que muitos donos de cartão passam a usá-lo menos depois dela e propôs um método para incluí-la [@wallny2022]. Lemos o resumo do trabalho, que não traz o tamanho da queda. Nas buscas desta aula, não encontramos um estudo que meça essa saída comparando pessoas parecidas, retidas e não retidas. Os números redondos que circulam vêm, em geral, de pesquisa de opinião feita por empresas que vendem o remédio.

Quando o número não existe, há uma saída honesta: **trabalhar de trás para a frente**. Mark Stewart e John Mueller fizeram isso com os escâneres de corpo inteiro dos aeroportos dos Estados Unidos. Ninguém sabe a chance de um atentado. Eles calcularam a chance mínima que faria os aparelhos se pagarem: em média, mais de um ataque a cada dois anos, partindo de aeroportos do país. Aí a pergunta vira "você acredita nisso?" [@stewart2011]. A versão de Cauê: "não sei o atrito. Sei que, para eu estar errado, ele teria de passar de 16,46. Com atendimento e ligação perto de 7, isso pede que uma em cada 160 pessoas retidas à toa vá embora. Vocês acreditam nisso?".

## Para escolher, vale a média do atrito, e a média mora mais acima
Cauê tem uma faixa de 6 a 30 e um palpite de 15. Qual valor ele põe na conta? A resposta parece óbvia e tem uma casca.

O custo de cada corte é uma reta em $c$. Quando a conta é uma reta, o custo esperado depende **só da média** de $c$, e não da faixa inteira. A largura da faixa diz quanto vale medir. Quem escolhe é a média.

A casca é que faixas de custo costumam ser tortas. Quase todo mundo custa pouco, e poucos custam muito. Suponha uma distribuição desse tipo, a lognormal, com 90% da chance entre 6 e 30. O valor do meio é 13,4, e a média, 15,1. O 0,7 vence por pouco. Agora mude só a ponta de cima, de 30 para 40. O valor do meio vai a 15,5, e a média, a **18,3**. A decisão virou, e o que mudou foi a opinião sobre os casos raros e caros.

Em uma reunião, as pessoas discutem o caso típico: "reter alguém custa uns 15". A decisão depende do caso ruim: a cliente antiga que saiu, a conta de luz que venceu, o processo. Pergunte pelos dois. "Quanto custa em geral?" e "quanto custou a pior do mês?". A segunda resposta puxa a média, e é a que ninguém traz.

## "Pega 400 e retém 9 mil" é uma medida, com erro de medida
As linhas 3 a 5 parecem propriedades do modelo. São contagens em uma amostra do passado. Minh-Triet Le e Phuong-Binh Vo examinaram o que acontece com cortes muito exigentes. Em uma base pública, fixar "no máximo 0,1% de recusa errada" deixava **57** transações honestas acima do corte. O corte inteiro dependia de 57 casos. Quando repetiram a escolha sorteando outros dias, a taxa real podia chegar a quase o dobro da prometida, sem nada de estranho ter acontecido [@le2026, p. 2-3].

Há um motivo a mais, e ele costuma ser esquecido. As notas do mesmo dia se parecem: uma promoção, uma pane, um golpe novo. Por isso, sessenta mil transações de um dia não valem sessenta mil observações independentes. No estudo, a variação do corte foi o dobro da que a conta de independência previa [@le2026, p. 3].

Aplique à folha. O corte 0,9 retém 800 honestos por milhão. É uma parte muito alta das notas, onde há pouca gente. Se a taxa real for o dobro, são 1.600, e o custo dele sobe para 249 mil. O 0,7 passa a vencer com folga. Desconfie mais do corte que retém pouco: ele é o que tem menos dados por trás.

## Onde uma melhoria rende mais
"Vocês investiriam em um modelo melhor?" A folha responde, se você calcular quanto vale uma unidade de cada coisa. Partindo do corte 0,7, por milhão de Pix:

| Melhoria | Conta | Vale |
|---|---|---|
| 1 ponto a mais de alcance | 5 fraudes × 900 | 4,5 mil |
| 10% menos honestos retidos | 900 pessoas × 15 | 13,5 mil |
| Atrito de 15 para 14 | 9.000 × 1 | 9 mil |
| 1 ponto a mais de pagamentos avaliados | 0,8 × 5 fraudes × 900, menos 90 honestos × 15 | 2,3 mil |

Baixar em 10% as retenções à toa vale três pontos de alcance. Baixar o atrito em um real, com uma mensagem melhor na tela, vale dois. A equipe que cuida do texto da tela pode render mais que a equipe do modelo, e raramente está na reunião. A 8 milhões de Pix por dia, cada mil da tabela são 8 mil por dia.

As contas são locais: valem para passos pequenos, perto do ponto de hoje. Diga isso, e diga que a coluna do meio é a que muda quando os números do caso mudarem.

## Sete números, e só três merecem os seus minutos
Em uma entrevista há uns cinco minutos para contas. Gastá-los no número errado é comum, porque alguns números são gostosos de calcular. Teste cada um: se ele errar em 30% para o lado ruim, a escolha entre 0,7 e 0,9 muda?

| Número da folha | Erro de 30% | A escolha muda? |
|---|---|---|
| Volume por dia | 5,6 ou 10,4 milhões | Não: os dois cortes crescem juntos |
| Pico de 741 por segundo | 963 | Não: são 72 avaliações ao mesmo tempo, em vez de 56 |
| Casos por analista | 50 por dia | Não o corte mais barato; muda quem cabe |
| Fraudes por milhão | 350 | **Sim** |
| Perda média | 630 | **Sim** |
| Atrito | 19,50 | **Sim** |
| Tempo do modelo | 52 ms em vez de 40 | Não |

O pico, que todo mundo calcula com capricho, dimensiona máquinas e não toca na decisão de risco. As três linhas que mudam tudo são as três que entram em $k$. Faça o pico em uma frase, "uns 700 por segundo", e guarde o tempo para elas.

A tabela é um hábito que serve para qualquer caso: **classifique os números pela decisão que mudam, e não pelo trabalho que dão**. Fazer isso em voz alta mostra critério melhor do que a terceira casa decimal.

## Recusar sozinho, chamar alguém ou deixar passar
A folha só conhece duas ações, reter e aprovar. Muitos sistemas usam três: nota altíssima recusa sozinha, nota alta chama uma pessoa, o resto passa. O estudo de Le e Vo mediu essa troca. Com 30 revisões por dia, a recusa automática poupou 54% das revisões. Em troca, apareceram recusas erradas que ninguém conferiu. O arranjo só saiu mais barato enquanto uma recusa errada custasse menos de **9,3 revisões** [@le2026, p. 2].

Traduza para o Pitanga. Se uma análise custa 5, a recusa automática só se paga quando recusar alguém honesto, sem apelo, custa menos de uns 46. Perder uma cliente que valia 1.500, uma vez em cada 30, já custa 50. O número 9,3 pertence àquela base e àquele modelo. A pergunta é que se leva: "quantas análises vale uma recusa errada?".

No Pix, a terceira ação tem ainda uma barreira que não é de custo. A norma separa a suspeita, que dá tempo para analisar, da fundada suspeita, que manda rejeitar. Se uma nota sozinha funda uma recusa está discutido em [aula:fraudelinha].

## Um corte entre dois outros pode nunca vencer
Pediram a Cauê para testar um 0,6. Os dados: pega 410 e retém 30 mil. Fica entre o 0,5 e o 0,7 nos dois números, com cara de meio-termo sensato. Vale a pena discutir o preço em que ele venceria?

::: teorema Quando o do meio tem vez
Sejam três cortes em ordem crescente de rigor, com alcances $a_1 < a_2 < a_3$ e honestos retidos $e_1 < e_2 < e_3$. O segundo é o melhor dos três para algum preço do atrito, sem empate, se e somente se
$$ \frac{a_2 - a_1}{e_2 - e_1} > \frac{a_3 - a_2}{e_3 - e_2} . $$
:::

::: demonstracao
Pelo resultado anterior, o custo relativo do corte $i$ é $(1-a_i) + e_i k$, com $k > 0$. O segundo vence o primeiro quando $(a_2 - a_1) > k(e_2 - e_1)$, ou seja, $k$ menor que a fração da esquerda. Vence o terceiro quando $k(e_3 - e_2) > (a_3 - a_2)$, ou seja, $k$ maior que a fração da direita. Existe um $k$ que cumpre as duas exatamente quando a da direita é menor que a da esquerda. Como a da direita é positiva, esse $k$ é positivo.
:::

Do 0,7 ao 0,6 ganham-se 2 pontos de alcance por 21 mil honestos. Do 0,6 ao 0,5, 8 pontos por 10 mil. O segundo passo rende mais que o primeiro, então a condição falha. **Não existe preço que faça o 0,6 vencer.** Em gráfico, é o ponto que fica abaixo da linha que liga os vizinhos. Provost e Fawcett chamam a linha de cima de envoltória convexa e concluem que só quem está nela pode ser ótimo em alguma condição [@provost2001, p. 5-6].

Na sala, isso economiza dez minutos: "o 0,6 não ganha em cenário nenhum; vamos comparar os que podem ganhar". Uma ressalva: o teorema usa os números medidos. Um ponto um pouco abaixo da linha pode estar lá por acaso da amostra.

## O número envelhece, e dá para saber em quantos dias
O corte foi escolhido com 500 fraudes por milhão e cai se elas passarem de 456 para menos. Quanto tempo o banco leva para notar?

Com 8 milhões de Pix por dia e o corte 0,7, passam 800 fraudes por dia. Uma contagem assim oscila, por puro acaso, uns 28 para cima ou para baixo. Uma queda de 9% são 72 a menos: mais de duas vezes e meia a oscilação. Em **um ou dois dias** o sinal já se separa do ruído.

O volume responde depressa. O calendário, não. A reclamação chega dias ou semanas depois do golpe, e o painel de hoje mostra a fraude de ontem ainda incompleta. Quem lê a queda dos últimos dias sem corrigir o atraso vai trocar o corte toda semana, sempre por engano. [aula:bancocanais] explica como essa maturação funciona.

Por isso, a cláusula de revisão da decisão precisa dizer três coisas: o número vigiado, a idade mínima do dado e quem troca o corte. "Rever todo mês" cumpre só a primeira metade. Uma versão completa: *fraude por milhão, contada com 30 dias de idade, abaixo de 460 por duas semanas seguidas; a gerente de risco troca para 0,9 em um dia*.

## Na pane, a regra por valor sai de uma divisão
O desafio dá pronta a regra "reter os 15% de maior valor". De onde sairia esse 15%?

Sem a nota, todo pagamento parece igual, menos no valor. A chance de fraude vira a taxa-base.

::: teorema O valor de corte sem nota
Suponha que a chance de fraude $\pi$ seja a mesma em todos os valores, que reter custe $c$ e evite a perda inteira. Reter um pagamento de valor $v$ compensa, em média, se e somente se $v > c/\pi$.
:::

::: demonstracao
Aprovar custa em média $\pi v$. Reter custa $c$. Reter é melhor quando $c < \pi v$. Como $\pi > 0$, isso equivale a $v > c/\pi$.
:::

Com $c = 2$ e $\pi = 0{,}0005$, o corte é 4.000. A regra da pane passa a caber em uma linha de código e em uma frase: "aprovar até 4 mil, confirmar acima". Se um ataque multiplicar a fraude por cinco, o mesmo raciocínio pede 800. Por isso o plano escrito traz **dois** valores, o de um dia comum e o de um dia de ataque, e o sinal que troca um pelo outro. A suposição de chance igual em todos os valores é fraca: costuma haver mais fraude nos altos. Com dados, troque $\pi$ pela taxa de cada faixa.

O manual de confiabilidade do Google dá um conselho que combina: o modo degradado deve ser simples, disparar raramente e ser exercitado de propósito, porque o caminho que nunca é usado é o que não funciona [@sre2016]. Uma divisão e dois números cumprem a primeira parte.

## O que uma parada custa é a diferença, e não o total
Quanto vale evitar vinte minutos fora do ar? A folha do desafio diz 347 mil, com a regra por valor. Muita gente levaria esse número para a diretoria. Ele está inflado.

```python rodar
def contas(minutos, por_segundo, atrito, taxa=0.0005, perda=900):
    n = minutos * 60 * por_segundo
    tudo = n * taxa * perda
    return {
        "aprovar tudo": tudo,
        "reter tudo": n * atrito,
        "regra por valor": 0.2 * tudo + 0.15 * n * atrito,
        "dia comum": n * 0.225,
    }


for minutos in (20, 120):
    c = contas(minutos, 741, 2)
    print(minutos, "min:", {k: round(v / 1000) for k, v in c.items()})

for atrito in (2, 2.67, 3, 15):
    c = contas(20, 741, atrito)
    c.pop("dia comum")
    print("atrito", atrito, "->", min(c, key=c.get))

ritmo = 8_000_000 / 86_400
for nome, meta in (("99,9%", 0.001), ("99,99%", 0.0001)):
    fora = 30 * 24 * 60 * meta
    c = contas(fora, ritmo, 2)
    a_mais = c["regra por valor"] - c["dia comum"]
    print(f"{nome}: {fora:.1f} min por mês, {a_mais / 1000:.1f} mil a mais")
```

Em vinte minutos de um dia comum, com o corte 0,7 funcionando, fraude e atrito já custariam 200 mil. A pane acrescentou 147. **O custo de uma falha é o que ela soma ao dia normal.**

```svg alt="Vinte minutos no pico: o dia comum já custaria 200; com pane e regra por valor, 347; com pane e tudo aprovado, 400" legenda="O azul existiria sem pane nenhuma. O vermelho é o que a pane custou."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="14" y="26" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">20 minutos no pico, em milhares</text><text x="14" y="58" font-size="15" text-anchor="start" fill="#a9b7c6">dia comum</text><rect x="14" y="66" width="125" height="24" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="147" y="84" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">200</text><text x="14" y="120" font-size="15" text-anchor="start" fill="#a9b7c6">pane, regra por valor</text><rect x="14" y="128" width="125" height="24" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="139" y="128" width="92" height="24" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="184.938" y="146" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">+147</text><text x="238.875" y="146" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">347</text><text x="14" y="182" font-size="15" text-anchor="start" fill="#a9b7c6">pane, aprovar tudo</text><rect x="14" y="190" width="125" height="24" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><rect x="139" y="190" width="125" height="24" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="201.5" y="208" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">+200</text><text x="272" y="208" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">400</text><rect x="14" y="236" width="20" height="14" rx="4" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="42" y="249" font-size="15" text-anchor="start" fill="#6aaeff">já existiria</text><rect x="200" y="236" width="20" height="14" rx="4" fill="#fb8b8b" stroke="#fb8b8b" stroke-width="2"/><text x="228" y="249" font-size="15" text-anchor="start" fill="#fb8b8b">a pane somou</text></svg>
```

As outras linhas respondem a três perguntas de banca:

- **"E se durar duas horas?"** Os três valores crescem juntos, e a ordem não muda. A regra continua a melhor. O que muda com o tempo é a fila: 133 mil confirmações em vinte minutos cabem em um sistema automático. Nenhuma equipe humana daria conta.
- **"E se reter custar 15, como no dia comum?"** Aprovar tudo vence já a partir de 2,40. A regra só faz sentido com a confirmação barata pronta **antes** da pane.
- **"Vale pagar por mais um nove?"** Com volume médio, sair de 99,9% para 99,99% de disponibilidade evita uns 36 mil por mês. Se a segunda região custar 90 mil, a conta de fraude não a paga sozinha. Pode haver outros motivos, como a norma e a confiança. Diga quais são, em vez de inflar o número.

A última resposta tem um limite sério. Ela usa a taxa de fraude comum, e a pane pode coincidir com um ataque. [aula:fraudelinha] mostra como o atraso e a fraude passam a andar juntos.

# quebre
## O banco que não contou quantas transações chegavam ao vigia
Em junho de 2016, o Metro Bank, do Reino Unido, ligou um sistema automático para vigiar transações suspeitas de lavagem de dinheiro. O alvo é diferente do nosso, e o defeito vale para qualquer antifraude. A história está na decisão pública do regulador, de novembro de 2024.

Os dados saíam de um banco de dados intermediário e entravam no vigia em lotes. Quando alguém abria a conta e fazia uma transação no mesmo dia, o cadastro da conta levava um carimbo de "dia mais um", e a carga procurava "dia menos um". O cadastro não ia. Sem cadastro, o vigia recusava a transação, e também as seguintes [@metro2024, p. 14-15].

O defeito durou quase três anos. Atingiu cerca de 166 mil contas. Com outros problemas de dados, mais de 60 milhões de transações, somando 51 bilhões de libras, ficaram sem vigilância até dezembro de 2020: perto de 6% de tudo [@metro2024, p. 2-3]. A multa foi de 16,7 milhões.

```svg alt="Do sistema de origem, 94 em cada 100 transações chegam ao vigia e ao painel, que mostra tudo normal; 6 em cada 100 ficam sem vigilância; a contagem diária que as revelaria só começou em dezembro de 2020" legenda="À esquerda, o caminho que o painel enxergava. À direita, o que faltava, e a conta que teria mostrado."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><rect x="20" y="14" width="150" height="52" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="95" y="45" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">sistema de origem</text><path d="M95 66V111" stroke="#a9b7c6" stroke-width="2.5"/><path d="M95 120l-7 -12h14z" fill="#a9b7c6"/><rect x="20" y="120" width="150" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="95" y="143" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">vigia</text><text x="95" y="163" font-size="15" text-anchor="middle" fill="#a9b7c6">94 em cada 100</text><path d="M170 40H290V111" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><path d="M290 120l-7 -12h14z" fill="#fb8b8b"/><rect x="210" y="120" width="170" height="56" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="295" y="143" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">não vigiadas</text><text x="295" y="163" font-size="15" text-anchor="middle" fill="#a9b7c6">6 em cada 100</text><path d="M95 176V217" stroke="#a9b7c6" stroke-width="2.5"/><path d="M95 226l-7 -12h14z" fill="#a9b7c6"/><rect x="20" y="226" width="150" height="52" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="95" y="247" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">painel de alertas</text><text x="95" y="267" font-size="15" text-anchor="middle" fill="#a9b7c6">tudo normal</text><rect x="210" y="226" width="170" height="52" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="295" y="247" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">contagem diária</text><text x="295" y="267" font-size="15" text-anchor="middle" fill="#a9b7c6">só em dez. de 2020</text><path d="M295 176V217" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="3s" repeatCount="indefinite" path="M95 66V120V176V226"/></circle></svg>
```

Três detalhes interessam a quem defende números.

**O painel do vigia não mostrava nada de errado.** Ele contava alertas, e os alertas continuavam saindo. O que faltava era uma conta entre dois sistemas: quantas saíram de lá, quantas chegaram aqui. O arquivo diário de contagem só começou em 17 de dezembro de 2020 [@metro2024, p. 4].

**As recusadas iam para uma pasta.** Havia registro do motivo de cada recusa. Não havia ninguém encarregado de ler [@metro2024, p. 22].

**Gente de nível mais baixo avisou.** Em 2017 e 2018, pessoas da equipe investigaram e tentaram levar o assunto para cima. Em janeiro de 2018, um comitê decidiu revisar o tema, e a decisão foi retirada da ata final [@metro2024, p. 5].

Agora volte à folha. "O corte 0,7 pega 80% das fraudes" quer dizer 80% **das que foram avaliadas**. Se 6% dos pagamentos nem chegam ao modelo, e a fraude neles é a de sempre, o alcance real é $0{,}80 \times 0{,}94 = 75\%$. Você já viu o que cinco pontos fazem. Se os que escapam são contas abertas no mesmo dia, como no caso, a fraude neles tende a ser **maior**. Esta última frase é inferência da aula, e a decisão do regulador não a afirma.

A defesa cabe em uma linha do desenho: *pagamentos autorizados menos pagamentos avaliados, a cada hora, com alarme e dono*.

## O menor custo para gente demais
O estudo da Universidade de Antioquia venceu em dinheiro nos seis cenários que testou. Leia a outra coluna. Com 10 dólares por revisão, a regra por valor gerou 8.081 alertas em 84.233 transações, contra 1.428 do corte fixo. Parou 7,91% das compras legítimas, contra 0,40% [@cuervo2026, p. 6-7]. Nos dados usados para ajustar, eram 5,78%. O próprio artigo avisa que uma instituição com pouca gente para revisar não poderia adotar o resultado sem incluir esse limite.

O defeito não está na matemática. Está na matriz de custos, que cobra 10 por alerta, seja o primeiro ou o oito milésimo. Na vida real, o alerta de número 8.081 espera atrás dos outros, e o custo dele cresce. Uma conta com preço fixo sempre recomenda mais trabalho do que a equipe tem, desde que cada unidade pareça barata.

O problema oposto também está publicado. Na Universidade Nove de Julho, Roger Leonardis comparou técnicas em uma base de cartões europeus com uma função de custo que contava só o valor das fraudes perdidas. Os custos administrativos ficaram de fora por serem cerca de cem vezes menores [@leonardis2023, p. 31]. A técnica campeã nesse custo ficou em **décimo segundo** lugar em uma medida que considera os dois erros [@leonardis2023, p. 62-63]. Cem vezes menor por caso não é cem vezes menor no total, quando os casos são mil vezes mais numerosos. É a métrica bonita da primeira passada, com outra roupa.

## "Economizamos metade" em relação a quê?
O corte 0,7 custa 225 mil. Aprovar tudo custaria 450. "Reduzimos o custo da fraude em 50%" é verdade. Comparado com o 0,9, que já estava pronto, a economia é de **5%**. Também é verdade.

A escolha do ponto de partida fabrica o número. O grupo de Höppner propõe uma régua fixa: comparar com a melhor das duas políticas sem inteligência nenhuma, aprovar tudo ou reter tudo [@hoppner2020, p. 6-7]. Ela impede o truque de escolher um adversário fraco. O estudo de Antioquia mostra os dois: a regra por valor economizou 60% contra aprovar tudo e 50% contra o corte fixo [@cuervo2026, p. 6].

Para uma banca, o adversário justo costuma ser outro: **o que já existe, com uma melhoria barata**. Um corte novo que ganha de "nada" por 50% e do corte atual por 5% é um projeto de 5%. Quem diz isso antes ganha crédito para o resto da conversa. Quem deixa a banca descobrir passa a ser conferido em cada linha.

## O teste com 22 fraudes
Um artigo de dezembro de 2026, de autoras da Coreia do Sul e do Vietnã, ainda sem revisão por pares, pergunta o que falta em quase toda comparação de modelos: quanta fraude cabe em um orçamento fixo de revisão. Revisando 1% das transações de uma base pública, um detector achou 78% das fraudes, e 6% dos alertas eram fraude. Revisando 0,1%, achou 68%, e mais da metade dos alertas eram fraude [@nguyen2026, p. 11].

É a tabela certa para levar a uma banca, porque o eixo é a capacidade. Agora leia a letra pequena, que as autoras publicam com honestidade: o período de teste tinha **22 fraudes** [@nguyen2026, p. 10]. Achar 16 ou 18 muda o alcance de 73% para 82%. Nesse tamanho, a diferença entre dois modelos quase sempre é a sorte de um punhado de casos.

Antes de comparar porcentagens, pergunte o número de baixo. Vale para artigo, para fornecedor e para o seu próprio slide.

## Quem paga muda o corte, sem que ninguém minta
Refaça a conta supondo que o banco só carregue parte da perda. É uma simplificação: um banco também perde nome, cliente e processo.

| Quem carrega a fraude | Peso no caixa do banco | Melhor corte para o caixa | Melhor corte somando todos |
|---|---|---|---|
| O banco devolve tudo | 900 | 0,7 | 0,7 |
| O banco devolve 89% | 801 | 0,9 | 0,7 |
| O banco devolve 15% | 135 | 0,9 | 0,7 |

A virada está em 820 de perda por fraude. Abaixo disso, com o mesmo atrito, a planilha do banco pede menos rigor do que a planilha da sociedade. Ninguém precisa agir de má-fé. Cada pessoa otimiza a parcela que chega ao seu orçamento.

O desvio vale dos dois lados. Se a perda pesa toda no banco e o atrito aparece só no humor das clientes, a planilha pede rigor demais, e quem paga é Josué, no caixa do mercado. Uma regra que obriga a devolver corrige um lado e pode piorar o outro. Os efeitos medidos no Reino Unido estão em [aula:bancocanais].

Diante de uma banca, a frase é: "esta conta soma perdas do banco e dos clientes. Se eu contar só o caixa do banco, a resposta muda para 0,9. Defendo a primeira, e quero que a diretoria assine sabendo das duas". Quem esconde a segunda planilha será perguntado por ela.

## O preço igual cai sobre pessoas diferentes
Quinze é uma média. Para quem tem outro cartão no bolso, ser retida por meia hora custa um suspiro. Para quem está na farmácia com um único meio de pagamento, custa o remédio. A conta soma as duas e divide.

O sorteio da previsão mostrou o segundo problema: a retenção se concentra. Três retenções por ano em média podem ser zero para muita gente e vinte para alguém que recebe de muitos pagadores, troca de aparelho e tem conta nova. A menor soma de custos aceita isso de bom grado, porque a soma não sabe contar pessoas.

Duas linhas consertam parte do problema, e as duas são restrições, e não preços. Um **teto por pessoa**: quem foi liberada duas vezes no mês não é retida de novo pelo mesmo motivo sem que alguém olhe. E uma **meta de saída**: o tempo até a pessoa saber o que houve e como resolver. As duas custam dinheiro, que a folha deve mostrar. A conta por grupo está em [aula:fraudelinha], e os seus limites aritméticos, em [aula:taxabase].

## Quando a conta não deve decidir
O menor custo é a ferramenta certa quando os dois erros podem ser desfeitos, quando os preços são de quem decide e quando ninguém tem direito a um tratamento mínimo. Em outros casos, ela informa e outra coisa decide.

- **Se a norma manda.** Prazo máximo, dever de rejeitar, direito a explicação: são limites do desenho, e não parcelas da soma.
- **Se um dos lados não tem voz.** Uma perda que cai sempre sobre as mesmas pessoas pede um teto.
- **Se a virada está dentro da faixa e mudar é caro.** Escolha a opção mais fácil de desfazer, mesmo que não seja a mais barata no papel.
- **Se não há número nenhum confiável.** Um valor inventado com duas casas decimais atrapalha mais que "não sabemos; a virada é esta".

# agora
## Noventa segundos para defender a conta
O roteiro inteiro cabe em seis frases. A ordem importa: ação, números, virada, gente, bolso, pane. É uma proposta da aula, para adaptar à sua voz.

::: exemplo Cauê, segunda tentativa
"Suponho uma equipe de 80 pessoas. Eu reteria a partir de 0,7, com confirmação no aparelho antes de chamar alguém.

Em um milhão de Pix, isso deixa passar umas 260 fraudes e incomoda 9 mil honestos, a maioria só pelo tempo de confirmar. São perto de 259 mil no total.

Há um plano mais barato, de 225 mil, que pede mais de mil analistas. Este pede 77.

Contra o 0,9 com a mesma confirmação, a escolha só cai se cada honesto custar mais de 9,90. Hoje estimo 2,75. O número que conheço pior é outro: quantas fraudes passam pela confirmação. É o primeiro que eu mediria.

Somei a perda do banco e a do cliente. Se só a do banco contar, o corte pode subir.

Se a avaliação cair, aprovamos até 4 mil e confirmamos acima. Quem assinou esse valor foi a área de risco, antes."
:::

Confira a virada nova. Com confirmação, o 0,7 deixa passar 90 fraudes a menos que o 0,9, ou 81 mil, e para 8.200 honestos a mais: $81.000/8.200 = 9{,}88$. Cada honesto custa 2 da confirmação, mais 15 nos 5% que vão à análise: 2,75. A margem, que era de 10% no plano com análise, agora é de mais de três vezes. **Trocar a ação deixou a decisão mais firme**, e não só mais possível.

Vale a pena admitir tanta dúvida? Anne Marthe van der Bles e colegas testaram, em cinco experimentos com 5.780 pessoas, o que acontece quando um número vem com a sua incerteza. A confiança no número e em quem o disse caiu pouco. A queda apareceu sobretudo quando a incerteza vinha em palavras, e não em números [@vanderbles2020]. Eram notícias lidas pelo público, e não entrevistas. Com essa distância, o conselho é: diga "entre 6 e 30", e evite "mais ou menos 15".

## A folha para levar pronta

| Pergunta | Como responder | No caso |
|---|---|---|
| Quantos por dia? | volume × parcela retida | 75.200 |
| Quem olha? | retidos ÷ casos por pessoa | 1.045, ou 77 com confirmação |
| Quanto custa? | perda que passa + atrito | 225 mil por milhão |
| Quando muda? | diferença de um ÷ diferença do outro | atrito 16,46; fraude 456 |
| De onde veio? | contado, amostra, estimado, combinado | fraude contada; atrito estimado |
| Quem paga? | bolso de cada parcela | banco, vítima, retido |
| Quantas vezes por pessoa? | parcela × pagamentos por ano | 3,2 |
| E se cair? | $c/\pi$ e a diferença para o dia comum | 4 mil; 147 mil em 20 min |

Oito linhas. Em uma conversa de 45 minutos, você dirá quatro. As outras existem para quando perguntarem.

## Cinco empurrões e como cada um se responde
- **"Seu atrito está errado, é 40."** "Então vence o 0,9, a partir de 16,46. O que o senhor viu que sugere 40?" Aceite o número, dê a consequência e pergunte a origem.
- **"Fraude é crime. Não se põe preço."** "O preço já existe: qualquer corte escolhe um. Prefiro que ele esteja escrito. Se há fraude que a senhora não aceita a preço nenhum, vira uma regra fixa, fora da conta."
- **"O concorrente pega 95%."** "Retendo quantos honestos, e 95% de quê?" As duas perguntas de sempre.
- **"Não dá para concluir com esses dados."** "Dá para escolher, e a dúvida diz como: com volta em um dia e revisão marcada."
- **"Você tem dez minutos a menos."** Corte a origem e o bolso. Mantenha ação, virada e gente.

## A mesma pergunta em três alturas
Ingrid pergunta: "qual é a taxa de falso positivo do seu sistema?". Três respostas corretas:

1. "É de 0,9%." Responde ao que foi perguntado.
2. "É de 0,9% dos pagamentos honestos. Como a fraude é rara, 96 de cada cem retidos são honestos." Liga a taxa ao que a analista vê.
3. "É de 0,9% por pagamento, ou uma em cada quatro clientes por mês, se elas fizerem 30 Pix. Aceitei isso porque o corte mais frouxo deixa passar 150 fraudes a mais por milhão. Eu revisaria essa troca se o atrito medido fosse maior, e poria um teto por pessoa, porque a média esconde quem é parada sempre." Diz a troca, a condição e quem fica de fora da média.

A terceira leva vinte segundos a mais. A diferença para a segunda está menos em saber estatística e mais em assumir a escolha: ela tem um "aceitei" e um "revisaria". Essa leitura é da aula. O que se sabe sobre como quem avalia pontua respostas está em [aula:metodosd].

## Exercícios

::: exercicio 1. O corte que ninguém pediu
O time mede um 0,8: pega 340 fraudes e retém 3 mil honestos por milhão. Calcule o custo com atrito 15 e 20. Em que faixa de atrito ele vence? O que isso faz com a discussão entre 0,7 e 0,9?
:::

::: solucao
Passam 160 fraudes: 144 mil. Com atrito 15, somam-se 45 mil: **189 mil**, menos que os 225 e os 237. Com 20, são 204 mil, menos que 270 e 241.

Viradas: contra o 0,7, 60 fraudes por 6 mil honestos, ou $54.000/6.000 = 9$. Contra o 0,9, 90 fraudes por 2,2 mil honestos, ou $81.000/2.200 = 36{,}8$. O 0,8 vence de 9 a 36,8, e a faixa do atrito ia de 6 a 30. Ele cobre quase tudo.

A discussão entre 0,7 e 0,9 era difícil porque os dois estavam nas pontas. Antes de brigar por um número incerto, peça mais pontos da curva. Às vezes a dúvida deixa de importar.
:::

::: exercicio 2. Mais que nada
Um fornecedor escreve: "nosso sistema tem 99,1% de acurácia". Ele descreve o corte 0,7. Confira a conta e ache um sistema mais "exato" que não faz nada.
:::

::: solucao
Acertos: 400 fraudes pegas e $999.500 - 9.000 = 990.500$ honestos liberados. São 990.900 em um milhão, ou 99,09%. Confere.

Um sistema que aprova tudo acerta 999.500, ou **99,95%**, e custa 450 mil em fraude. A acurácia dá o mesmo peso aos dois erros. Com um caso em dois mil, ela premia quem não faz nada.
:::

::: exercicio 3. A equipe que existe
O Pitanga tem 40 analistas, com 72 casos por dia cada, e 8 milhões de Pix por dia. Sem confirmação automática, algum dos três cortes cabe? Com ela, nos termos do programa, quais cabem? O que você recomenda?
:::

::: solucao
A equipe confere 2.880 casos por dia, ou 360 por milhão. O 0,9 já pede 1.050 por milhão. **Nenhum cabe.** Com confirmação, o 0,9 pede 22 pessoas e o 0,7, 77. Só o 0,9 cabe.

Recomendação defensável: 0,9 com confirmação agora. A perda sobe, porque passam 350 fraudes e não 260: 90 fraudes a mais, 81 mil por milhão, 648 mil por dia. Isso é o argumento para contratar 37 pessoas ou melhorar a confirmação, com número e prazo. Também é defensável 0,7 só para os pagamentos de maior valor, se os dados mostrarem que o valor concentra a perda.
:::

::: exercicio 4. Quem é pego também dá trabalho
A folha não cobra pelo atendimento das fraudes retidas. Cobre o mesmo $c$ de todo retido, honesto ou não. Escreva o novo custo, mostre que a decisão ainda depende só de $k = c/(fL)$ se $c/L$ for pequeno, e ache a nova virada entre 0,7 e 0,9.
:::

::: solucao
Custo: $C_i = f(1-a_i)L + (e_i + f a_i)c$. Dividindo por $fL$: $(1-a_i) + e_i k + a_i\,c/L$. O último termo depende de $c/L$, uma segunda razão. Com $c/L = 15/900 = 0{,}017$, ele muda o custo relativo em menos de 0,017, contra diferenças de alcance de 0,1 a 0,3. Pequeno, e não nulo.

Virada: $150 \times 900 = c\,(8.200 + 150)$, logo $c = 135.000/8.350 = 16{,}17$. Era 16,46. A primeira versão era simplificada e servia. É bom saber que você sabe disso.
:::

::: exercicio 5. Sem nota e com ataque
Na pane, há duas faixas de pagamento. Até 1.000, a chance de fraude é 0,02%. Acima, 0,3%. Confirmar custa 2 e segura tudo. Que regra você escreve? E se a confirmação segurar só metade das fraudes?
:::

::: solucao
Na faixa baixa, o valor de corte seria $2/0{,}0002 = 10.000$, fora da faixa: aprove todos. Na alta, $2/0{,}003 = 667$, abaixo de 1.000: confirme todos. A regra é "confirme acima de 1.000".

Se só metade é segura, o ganho cai para $\pi v/2$ e o corte dobra: 20.000 e 1.333. Entre 1.000 e 1.333, aprove. A regra vira "confirme acima de 1.333", e na prática se arredonda.
:::

::: exercicio 6. Qualificação: a Cooperativa Três Rios
A cooperativa, fictícia, processa 2 milhões de pagamentos por mês. A regra **atual** retém 6 mil honestos. A **proposta** retém 1,5 mil. O time de dados diz que a atual pega 60% das fraudes e a proposta, 45%. No mês passaram 240 contestações, das quais 96 foram aceitas. A perda média das aceitas é 1.500, e a mediana, 300. O marketing diz que reter alguém à toa custa 40. O atendimento diz 8. Há 3 analistas, com 72 casos por dia e 22 dias. A diretora quer a resposta hoje. Entregue uma recomendação, a conta e o que faria você voltar atrás.
:::

::: solucao Uma resposta defensável, comentada
**O denominador primeiro.** As 96 e as 240 são as que **passaram** pela regra atual, ou seja, 40% do total. O total de fraudes é $96/0{,}4 = 240$ no critério estrito e $240/0{,}4 = 600$ no amplo. Quem usar 96 como total chega a uma virada de 4,80 e decide com o número errado.

**A virada.** A atual pega 15 pontos a mais: 36 fraudes, ou 90 no critério amplo. Valem 54 mil ou 135 mil. Custam 4.500 honestos a mais. Viradas: **12** e **30**. O atendimento, com 8, defende a atual nos dois critérios. O marketing, com 40, defende a proposta nos dois.

**Gente.** Três analistas conferem 4.752 casos por mês. A regra atual gera mais de 6 mil. Ela **não está sendo cumprida**: mais de um quinto dos retidos vence sem análise. Então o alcance de 60% e o atrito de 8 descrevem um processo que não existe como foi desenhado.

**Acaso.** Trinta e seis fraudes com mediana 300 e média 1.500: o resultado de um mês depende de duas ou três.

**Duas saídas defensáveis.** (a) Adotar a proposta hoje, porque é a única que a equipe cumpre, e medir o que passou a escapar. (b) Manter a atual com confirmação automática antes da análise, se ela puder ser ligada em dias. **Voltar atrás** se, em 30 dias com dado amadurecido, a perda aceita subir mais que 4.500 vezes o atrito medido.

**Critérios de correção.** Corrigiu o denominador (3 pontos). Mostrou as duas viradas em vez de escolher um atrito (2). Notou a equipe (2). Tratou média e mediana (1). Deu decisão com condição de volta (2). Quem acertou a conta e não decidiu perde os dois últimos.
:::

## Uma pesquisa pequena que cabe em um semestre
**Pergunta.** Quando um corte é escolhido por custo em um mês, com que frequência ele ainda é o melhor no mês seguinte?

**Método.** Use a base pública IEEE-CIS, citada em dois estudos desta aula, em janelas sucessivas de tempo. Em cada janela, treine com o passado, escolha o corte de menor custo e registre a faixa de $k$ em que ele vence. Na janela seguinte, veja se ele continua vencendo e quanto custou não trocar. Sorteie **dias** inteiros, e não transações, para medir o acaso.

**Medida.** O arrependimento: custo do corte levado, menos custo do melhor corte daquela janela, dividido pelo segundo.

**Ameaças.** É uma base só, de comércio eletrônico, sem Pix. Os rótulos já chegam amadurecidos, o que o mundo real não oferece. Fixe por escrito, antes de abrir a última janela, os valores de custo que vai testar.

# lembrar
## O que está firme e o que é aposta
**Firme, porque é aritmética.** A ordem dos cortes depende de uma razão entre atrito, frequência e perda. Um corte abaixo da linha dos vizinhos não vence em preço nenhum. O custo de uma pane é o que ela acrescenta. Todas valem para os números que entraram.

**Bem apoiado.** Usar o valor do pagamento na decisão reduz o custo nos estudos que o testaram, em bases diferentes. A capacidade de análise muda qual regra vence, em simulação. Cortes muito exigentes se apoiam em poucos casos.

**Pouco sabido.** Quanto custa reter alguém honesto. Todo o resto da folha é mais firme que esse número.

**Da aula.** As quatro perguntas do número defensável, o roteiro de 90 segundos e a ordem das respostas. São práticas propostas, sem estudo que as compare.

## Os debates que continuam
::: debate Pôr preço ou pôr teto?
A favor do preço: ele obriga a comparar os dois erros, e todo teto esconde um preço. A favor do teto: o preço de uma pessoa parada é inventado, e uma soma aceita qualquer concentração de dano. Uma saída usada na prática junta os dois: menor custo **dentro** de tetos por pessoa e por dia. Quando o teto aperta, calcule o preço que ele revela e leve à diretoria.
:::

::: debate Escolher já ou medir mais?
Vickers e colegas recusam o teste de significância para decidir, porque ele atrasaria o que ajuda [@vickers2023, p. 5-6]. Le e Vo mostram o outro lado: um corte muito exigente, apoiado em 57 casos, promete uma taxa que não consegue garantir [@le2026, p. 3]. Os dois estão certos sobre coisas diferentes. O primeiro fala da **escolha**; o segundo, da **promessa**. Escolha com o que tem, e não prometa ao cliente ou ao regulador uma taxa que a amostra não sustenta.
:::

## Problemas em aberto
::: aberto Prometer uma taxa de recusa errada quando os dias se parecem
Os métodos que dão garantia supõem observações independentes. No estudo de Le e Vo, um deles diminuiu o excesso e não o eliminou, o que é coerente com notas agrupadas por dia [@le2026, p. 4]. **Como investigar:** simular dias com graus conhecidos de semelhança, aplicar o método e medir em que ponto a garantia falha. Ameaça: a semelhança simulada pode não ser a real.
:::

::: aberto Uma regra que olha a fila, com prazo e ação sem volta
O grupo de Manaus afirma que as ferramentas de controle para isso existem e não foram aplicadas a pagamentos, e deixou a teoria para outro artigo [@pixsim2026, p. 4]. **Como investigar:** no simulador aberto deles, comparar uma regra que sobe o corte quando a fila cresce com outra que chama reforço. Ameaça: os tempos de análise são supostos, e o resultado depende deles.
:::

## Para a segunda-feira
1. Ache a taxa-base do seu sistema e escreva ao lado: sobre o quê, em que período, contada por quem.
2. Multiplique os alertas por milhão pelo volume do dia e divida pela equipe. Se não couber, você encontrou a próxima reunião.
3. Calcule as viradas entre o corte atual e os vizinhos.
4. Compare, por uma hora, os pagamentos autorizados com os avaliados. A diferença deveria ser zero ou ter explicação.
5. Descubra quem assinou a regra da pane. Se ninguém souber, comece por aí.

## O que faria esta aula mudar de opinião
Um estudo que medisse a saída de clientes retidos à toa, com comparação justa, pode mostrar que o atrito é muito menor ou muito maior do que se supõe. Um efeito pequeno tornaria os cortes rigorosos defensáveis em mais lugares. Um efeito grande faria da recusa errada o assunto principal, e da fraude, a segunda parcela.

Também mudaria se a confirmação automática deixasse de separar gente honesta de golpe. Toda a economia de pessoas desta aula se apoia nela.
