# ideia
## Capital não está guardado em lugar nenhum
A primeira passada disse que o capital aguenta perdas. Falta dizer onde ele fica, e a resposta surpreende: em lugar nenhum. Capital é uma **diferença**. É o que sobra quando se tira do valor de tudo o que o banco tem o valor de tudo o que ele deve.

Complete a folha do Banco Alameda com o que ela não mostrava. O banco é fictício, e os números, em milhões, são inventados. Ele tem 1.200 em ativos: 48 em dinheiro e títulos que se vendem depressa e 1.152 em empréstimos e outros bens demorados. Ele deve 1.090 a quem depositou e a quem emprestou para ele. A diferença é 110.

Procure os 110 no lado dos bens. Não há uma gaveta com esse nome. Uma parte virou empréstimo, outra virou prédio, outra virou título. Por isso Selma respondeu ao presidente que o dinheiro estava emprestado. A frase dela estava certa por um motivo mais fundo que o da pressa: o capital conta **quem fica com a perda**, e não **o que há no cofre**.

```svg alt="Duas colunas da mesma altura. À esquerda, o que o banco tem: uma faixa fina de 48 em caixa e 1.152 em empréstimos. À direita, quem pagou: 1.090 de credores e 110 de capital" legenda="Em milhões, inventados. As duas colunas têm sempre a mesma altura. Uma perda encurta a da esquerda, e a faixa roxa é a primeira a encolher à direita. Um saque encurta as duas, e a faixa roxa fica igual."
<svg viewBox="0 0 400 350" font-family="system-ui"><rect width="400" height="350" fill="#0f1419"/><text x="96" y="28" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">o que tem</text><text x="262" y="28" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">quem pagou por isso</text><rect x="20" y="42" width="152" height="14" rx="0" fill="#34d399" /><rect x="20" y="58" width="152" height="226" rx="0" fill="#1d3b5c" stroke="#6aaeff" stroke-width="2" /><text x="96" y="158" font-size="15" text-anchor="middle" fill="#e6edf3">empréstimos</text><text x="96" y="178" font-size="15" text-anchor="middle" fill="#e6edf3">e bens demorados</text><text x="96" y="204" font-size="20" text-anchor="middle" fill="#e6edf3" font-weight="700">1.152</text><rect x="186" y="42" width="152" height="220" rx="0" fill="#3a3216" stroke="#facc15" stroke-width="2" /><text x="262" y="138" font-size="15" text-anchor="middle" fill="#e6edf3">depositantes e</text><text x="262" y="158" font-size="15" text-anchor="middle" fill="#e6edf3">outros credores</text><text x="262" y="186" font-size="20" text-anchor="middle" fill="#e6edf3" font-weight="700">1.090</text><rect x="186" y="264" width="152" height="20" rx="0" fill="#c084fc" /><text x="262" y="280" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">capital: 110</text><text x="20" y="310" font-size="15" text-anchor="start" fill="#34d399">caixa: 48, a faixa fina no alto</text><text x="20" y="334" font-size="15" text-anchor="start" fill="#c084fc">capital: a diferença, e não uma gaveta</text></svg>
```

Daí saem duas palavras que o dia a dia mistura.

::: definicao Solvência e liquidez
Um banco é **solvente** quando seus ativos valem mais do que suas dívidas. A pergunta é de valor: se tudo fosse vendido com calma, sobraria algo?

Um banco é **líquido** quando consegue pagar cada dívida no dia em que ela vence, sem vender às pressas por um preço ruim. A pergunta é de tempo: o dinheiro chega antes da cobrança?
:::

A liquidez ainda se divide em duas. A **de captação** é a facilidade de conseguir dinheiro novo de quem empresta ao banco. A **de mercado** é a facilidade de vender um bem sem derrubar o preço. As duas costumam sumir no mesmo dia, e isso é metade da história desta aula. A medida detalhada da liquidez, com o LCR e o NSFR linha a linha, é assunto de [aula:liquidez]. Aqui eles entram como o outro lado da conversa.

## Três capitais com o mesmo nome
Quando três pessoas do banco dizem "o capital", podem estar falando de três números.

| Capital | Quem usa | Pergunta que responde |
|---|---|---|
| **Contábil**, o patrimônio líquido | Contabilidade e investidores | Quanto sobra, pelas regras do balanço? |
| **Regulatório**, no Brasil o Patrimônio de Referência | Supervisor | Quanto do que sobra absorve perda de verdade, e quando? |
| **Econômico** | Área de riscos | Quanto seria preciso para aguentar um ano muito ruim, segundo o nosso modelo? |

A distância entre o primeiro e o segundo ensina muito. A norma brasileira desconta do capital de melhor qualidade vários bens que o balanço aceita. Entre eles estão o ágio pago na compra de outras empresas, os créditos de imposto que só valem se houver lucro futuro e os **ativos intangíveis** [@cmn4955, art. 5º]. O motivo é o mesmo em todos: na hora da perda, esses bens valem pouco ou nada.

Repare no último item, porque ele mora perto de quem projeta sistemas. Software registrado como ativo é um intangível. No balanço, investir 10 milhões em um sistema próprio troca caixa por um bem, e o patrimônio fica igual. No capital regulatório, o bem sai da conta e os 10 milhões são descontados. A decisão de registrar o gasto como ativo, vista em [aula:ativo], tem no banco uma consequência que outras empresas não têm. O tratamento exato depende do tipo de ativo e da norma contábil: confirme com a contabilidade e com a área de capital do seu banco.

## Quatro vizinhos que são confundidos com capital
Em reuniões, quatro coisas diferentes recebem o apelido de "reserva do banco". Separá-las evita metade das discussões.

| Vizinho | O que é | Por que não é capital |
|---|---|---|
| **Provisão** | Valor já descontado do lucro por perdas que o banco espera | Cobre a perda **esperada**; o capital cobre a inesperada |
| **Compulsório** | Parte dos depósitos que fica recolhida no Banco Central | É dinheiro dos clientes, no lado dos bens; não absorve prejuízo |
| **Ativo líquido** | Dinheiro e títulos que se vendem depressa | Diz com que se paga, e não quem perde |
| **Fundo garantidor** | Fundo mantido pelos bancos que paga parte dos depositantes se um deles quebra | Está fora do banco e entra depois da quebra |

O compulsório é o mais brasileiro dos quatro. O Banco Central o usa também para acelerar ou frear o crédito. João Barroso, Rodrigo Gonzalez e Bernardus Van Doornik acompanharam quase todos os empréstimos a empresas privadas no país entre 2008 e 2015. Baixar o compulsório aumentou o crédito dos bancos atingidos, e subir teve o efeito contrário, com menos força [@barroso2017, p. 3]. Um banco pode ter muito compulsório, muita provisão e pouco capital. As três palavras não se somam.

## Nem todo capital absorve perda na mesma hora
Os três mínimos citados na primeira passada, 4,5%, 6% e 8%, correspondem a camadas. A diferença entre elas é o **momento** em que cada uma apanha.

| Camada | O que é, em geral | Quando absorve perda |
|---|---|---|
| **Capital principal** | Ações e lucros retidos | Todo dia, com o banco funcionando |
| **Capital complementar** | Títulos perpétuos que pagam juros apenas se houver lucro | Antes da quebra, se um gatilho disparar |
| **Nível II** | Dívida subordinada de prazo longo | Quando o banco já está perto do fim |

O gatilho é uma cláusula escrita no contrato. No Brasil, o título do capital complementar precisa prever a sua extinção, ou a conversão em ações, quando o capital principal cair abaixo de 5,125% dos ativos ponderados. Para o Nível II, a marca é 4,5% [@cmn4955, art. 15 e 20]. Quem comprou esses títulos recebeu juros maiores em troca desse risco.

A soma do principal com o complementar é o Nível I. Somado ao Nível II, dá o Patrimônio de Referência. Um banco com 14,5% de capital total pode ter 13% de capital principal ou 8%. O número da manchete é o mesmo, e a capacidade de atravessar um ano ruim, não.

## Os 8% nasceram de um acordo, e não de um teorema
Em 1988, os bancos centrais de um grupo de países ricos, reunidos na cidade suíça de Basileia, fecharam um padrão comum. O texto declara dois objetivos: fortalecer o sistema bancário internacional e diminuir uma fonte de desigualdade na concorrência entre bancos de países diferentes [@bcbs1988, p. 1]. O segundo costuma ser esquecido. Um banco de um país pouco exigente trabalhava com menos capital e cobrava menos que os outros.

O documento explica os pesos em muitas páginas. Já o número 8% aparece depois de "consultas e testes preliminares", como um nível compatível com índices sólidos ao longo do tempo, com metade em capital de melhor qualidade [@bcbs1988, p. 14]. Não há ali cálculo de probabilidade de quebra. É uma convenção negociada. Isso não a torna inútil: limite de velocidade também é convenção. Só impede que alguém defenda os 8% como se fossem uma lei da física.

Os pesos de 1988 carregam outra marca da mesa em que foram escritos. A dívida de governos dos países da OCDE, o clube das economias ricas, recebia peso zero. A de bancos de fora do clube, em prazos longos, recebia peso cheio [@bcbs1988, p. 10 e 21-22]. Quem não estava na sala apareceu na tabela como risco.

Daí em diante, cada versão respondeu à falha da anterior.

1. **Basileia I (1988).** Poucas categorias de peso. Um empréstimo a uma empresa sólida e outro a uma empresa quase falida pesavam igual. Emprestar para a segunda rendia mais pelo mesmo capital.
2. **Basileia II (2004).** Bancos grandes puderam usar modelos próprios para calcular os pesos, com autorização do supervisor. O peso ficou sensível ao risco e também a quem escreve o modelo.
3. **Basileia III (a partir de 2010).** Depois da crise de 2007 a 2009 vieram capital de melhor qualidade, adicionais, uma razão sem pesos como rede de proteção e, pela primeira vez, exigências de liquidez [@bcbs2022, p. 1].

O **Brasil** adotou os cinco grupos de peso de 1988 no ano do Plano Real. Logo depois, sem a receita que a inflação dava aos bancos, três instituições grandes e várias menores quebraram. Em 1997, a exigência brasileira subiu de 8% para 11%, acima do padrão internacional. A tese de João André Pereira, da Fundação Getulio Vargas, conta essa trajetória e a lê como resultado das crises vividas aqui [@pereira2011, p. 36]. Hoje o mínimo voltou a 8%, com adicionais por cima, como você verá em "Linha a linha".

## Um acordo que só vira lei quando alguém o copia
Muita gente diz "a regra de Basileia" como se fosse um tratado. O próprio texto de 1988 se apresenta de outro modo: um conjunto de autoridades nacionais combinou o que cada uma **pretende** pôr em prática no seu país, e convidou as demais a fazer o mesmo [@bcbs1988, p. 1]. Ninguém é multado por descumprir Basileia. O banco é punido por descumprir a norma do seu país.

No Brasil, quem transforma o padrão em obrigação é o Conselho Monetário Nacional, com base em leis brasileiras, a começar pela 4.595, de 1964, citada na abertura da resolução. O Banco Central detalha o cálculo e fiscaliza [@cmn4958]. A diferença tem três efeitos no trabalho.

1. **A norma local manda.** Quando o texto de Basileia e a resolução divergem em um detalhe, o sistema segue a resolução. Guarde os dois links, com a data de leitura.
2. **O país pode ser mais duro ou adaptar.** Os 11% de 1997 são um exemplo, e a escolha de quais bancos cumprem cada regra é outro.
3. **As datas não coincidem.** Uma versão pode valer na Europa e ainda estar em transição aqui. Um grupo com bancos em dois países calcula o mesmo índice de dois jeitos.

Há também uma questão de legitimidade. Em 1988, o acordo foi escrito por autoridades de doze países e oferecido ao resto do mundo. Quem propõe e quem obedece não eram as mesmas pessoas. O Brasil participa hoje do Comitê, e a tese de Pereira já descrevia esse lugar à mesa durante a construção de Basileia III [@pereira2011, p. 38]. Estar à mesa não garante que a voz pese igual.

## O banco solvente e sem dinheiro existe mesmo?
O caso do Alameda depende de uma ideia: um banco bom pode morrer por falta de caixa. Ela tem mais de um século e já foi declarada morta.

Walter Bagehot, jornalista e banqueiro inglês, escreveu em 1873 que, no pânico, o banco central deve emprestar muito, a juros altos e contra qualquer boa garantia. O motivo dele é psicológico: recusar um cliente com boa garantia espalha o alarme em um instante [@bagehot1873, cap. VII]. A tradição resumiu a lição em uma frase, a de socorrer quem é "ilíquido e solvente".

No fim do século XX, alguns economistas disseram que a distinção envelheceu. Bancos emprestam uns aos outros todos os dias. Se um banco é bom, os outros percebem e emprestam. Se ninguém empresta, é porque ele não é bom. Nesse mundo, solvente e ilíquido não coexistem.

Jean-Charles Rochet e Xavier Vives reconstruíram a ideia antiga com ferramentas novas. No modelo deles, quem empresta ao banco é profissional e bem informado, e cada um recebe um sinal um pouco diferente sobre a saúde do banco. Mesmo assim, há uma faixa de situações em que o banco é solvente e quebra, porque cada credor teme que os outros saiam primeiro [@rochet2001, p. 1 e 12-13]. A parte "Veja acontecer" refaz essa conta com os números do Alameda.

A discussão continua viva, e com dados. Em "Quebre de propósito" você encontra um estudo de 160 anos de quebras que dá razão, em grande parte, aos céticos.

## Por que é preciso uma regra
Nenhuma lei obriga uma padaria a ter 8% de capital. Por que obrigar o banco?

O ponto de partida é um resultado de 1958. Franco Modigliani e Merton Miller mostraram que, em um mercado sem imposto, sem custo de falência e com informação igual para todos, a mistura de dívida e capital não muda o valor da empresa. Nesse mundo não haveria motivo para fugir do capital nem para exigi-lo. O valor do teorema está em apontar onde procurar: se bancos preferem dívida, alguma hipótese falha. Pereira organiza as falhas próprias do banco em duas. A dívida vem de muita gente pequena, que não tem como vigiar o banco. E existe uma rede de proteção, com o seguro de depósitos à frente, que diminui o medo de quem empresta [@pereira2011, p. 18].

Junte as peças e aparece o que a economia chama de **risco moral**. Quem decide ganha com a aposta que dá certo e divide com outros a conta da aposta que dá errado. Com pouco capital, os donos têm pouco a perder. Anat Admati e colegas acrescentam o **excesso de dívida**: um banco já endividado evita emitir ações, porque o benefício vai primeiro para os credores, que passam a correr menos risco. Os donos pagam e outros recebem [@admati2010]. Por isso a falta de capital não se corrige sozinha.

A quebra ainda atinge quem não assinou contrato nenhum: a loja que perde a linha de crédito, o município que não recebe, o outro banco que emprestava ao primeiro. A regra existe por causa dessa gente. O capital exigido é a parte da perda que a sociedade decidiu que os donos precisam carregar.

# imagine
## O que a padaria mostra e o que ela esconde
**Onde acerta.** Patrimônio e dinheiro na hora são coisas diferentes, e uma pessoa pode ter muito de um e nada do outro. A dona do prédio quitado é solvente. No sábado de manhã, ela não é líquida.

**Onde engana.** A padaria deve a um fornecedor. O banco deve a milhares de pessoas que podem pedir tudo no mesmo dia. Se a farinha atrasa, o fornecedor liga e combina outra data. Se o banco atrasa um saque, a notícia corre, e quem não ia sacar resolve sacar. A falta de dinheiro da padaria não faz o prédio valer menos. A do banco faz: ele vende empréstimos com desconto, o desconto vira prejuízo e o prejuízo come o capital.

**O que esconde.** O dinheiro que a dona da padaria arrisca é dela. No banco do exemplo, 110 são dos sócios e 1.090 são de outras pessoas. Quem decide o risco decide quase sempre com dinheiro alheio. A analogia fala de aperto e não fala de poder.

# preveja
## Quatro previsões que parecem sensatas e falham
**"Mais capital quer dizer mais dinheiro disponível."** Vem da palavra. Capital, na conversa comum, é dinheiro para investir. A conta de "Veja acontecer" mostra que o índice de capital pode ficar parado enquanto o caixa some, e o contrário também.

**"Índice alto antes da crise protege da crise."** Òscar Jordà e colegas juntaram os balanços bancários de 17 países ricos entre 1870 e 2013. O capital médio do sistema não ajudou a prever crises. Quando apareceu alguma relação, foi na direção contrária: mais capital, mais risco de crise. A explicação que eles propõem é de causa invertida. Quando os bancos arriscam mais, o mercado e os supervisores exigem mais capital [@jorda2017, p. 2]. O mesmo estudo traz a outra metade. Quando a crise vem, os países com bancos mais capitalizados se recuperam melhor: a diferença chega a cerca de 5 pontos percentuais na renda por pessoa cinco anos depois [@jorda2017, p. 3]. O capital funcionou menos como alarme e mais como cinto de segurança.

::: limite O que esse estudo mede
São médias de países inteiros, por ano, com o capital do balanço dividido pelo total de ativos, sem pesos. Um sistema com média boa pode esconder um banco fraco. O estudo não diz que um banco com menos capital é tão seguro quanto outro com mais.
:::

**"Dois testes bons compensam um ruim."** Foi a ideia de Otto, e ela tem uma lógica escondida: a média supõe que uma sobra em um lugar pode ser levada para outro. A pergunta a fazer é se existe essa ponte. Para virar dinheiro neste mês, a folga de capital precisa que alguém compre um empréstimo ou uma ação nova neste mês. No dia calmo, a ponte existe. No dia do susto, é a primeira a cair. Quando cada requisito é necessário, quem decide é o menor deles, medido em relação ao próprio mínimo: 181%, 80% e 108%, no Alameda. O resumo honesto da folha é 80%.

**"Peso zero quer dizer risco zero."** O peso fala do risco de **não receber**. Um título público pode ter peso zero, ser pago até o último centavo na data combinada e, mesmo assim, valer bem menos hoje, porque os juros subiram. Quem não precisa vender espera. Quem precisa vender realiza a perda. Foi o que aconteceu com bancos dos Estados Unidos em 2023, e "Quebre de propósito" volta a isso.

## Pessoas informadas também demoram a ver
Seria confortável pensar que só iniciantes erram essas previsões. Sergio Correia, Stephan Luck e Emil Verner estudaram quebras de bancos nos Estados Unidos entre 1863 e 2024 e notaram que elas eram muito previsíveis com dados públicos dos balanços. Se era possível ver, por que as pessoas não saíram antes? Os autores apontam que depositantes e supervisores parecem reagir devagar à informação, e sugerem desatenção e pouco caso com perdas improváveis [@correia2025, p. 5].

A consequência para o seu trabalho é prática. Um painel com o número certo não garante que alguém aja. O alerta precisa de dono, limite e data, como em [aula:execpainel].

# rodar
## Cinco acontecimentos e três números que se mexem de jeitos diferentes
Pegue a folha completa do Alameda e faça uma coisa por vez. O programa abaixo guarda o balanço, aplica cada acontecimento e recalcula três índices: o de Basileia, o mesmo capital sobre os ativos **sem peso** e o LCR simplificado da aula.

```python rodar
# milhões; números inventados
def indices(b):
    ativos = b["caixa"] + b["outros"]
    return (
        100 * b["capital"] / b["rwa"],
        100 * b["capital"] / ativos,
        100 * b["caixa"] / b["saidas"],
    )


def mexer(b, **mudou):
    return {k: v + mudou.get(k, 0) for k, v in b.items()}


hoje = dict(caixa=48, outros=1152, rwa=760, capital=110, saidas=60)
corrida = mexer(hoje, caixa=-40, saidas=-40)
casos = {
    "hoje": hoje,
    "perde 20 em crédito": mexer(hoje, outros=-20, rwa=-20, capital=-20),
    "clientes sacam 40": corrida,
    "e vende 15 por 12": mexer(corrida, caixa=12, outros=-15, rwa=-15, capital=-3),
    "sócios põem 20": mexer(hoje, caixa=20, capital=20),
    "empresta mais 20": mexer(hoje, caixa=-20, outros=20, rwa=20),
}
print(f"{'':22}{'Basileia':>9}{'sem peso':>9}{'LCR':>6}")
for nome, b in casos.items():
    r, a, l = indices(b)
    print(f"{nome:22}{r:8.1f}%{a:8.1f}%{l:5.0f}%")
```

Leia linha por linha, comparando sempre com "hoje".

- **Perde 20 em crédito.** Os dois índices de capital caem. O LCR nem percebe. O prejuízo foi no papel: ninguém sacou nada.
- **Clientes sacam 40.** O índice de Basileia fica exatamente igual. O índice sem peso até **sobe**, porque o banco encolheu. Só o LCR mostra o perigo.
- **E vende 15 por 12.** O caixa volta, e o desconto de 3 sai do capital. É aqui que um problema de tempo vira um problema de valor.
- **Sócios põem 20.** Tudo melhora. Uma emissão paga em dinheiro traz caixa no dia em que entra. Depois que esse dinheiro for emprestado, sobra só o efeito no capital.
- **Empresta mais 20.** O índice de Basileia e o LCR pioram, sem prejuízo nenhum e sem nenhum saque.

::: experimento Mude um número por vez
Troque o desconto da venda: em vez de 12, receba 9 pelos mesmos 15. Depois troque 40 por 60 no saque. Antes de cada execução, escreva qual dos três índices vai mudar e para que lado. Se errar o lado, volte à definição daquele índice. O programa simplifica: aqui, todo empréstimo perdido ou vendido pesa 100%, e as saídas previstas caem no mesmo valor do saque.
:::

O primeiro caso difere da conta do desafio da primeira passada, que deu 11,8%. Lá, os ativos ponderados ficaram em 760, por prudência. Aqui, o empréstimo perdido saiu também do denominador, e o índice deu 12,2%. As duas contas aparecem em relatórios reais. Quando dois índices não baterem, pergunte primeiro o que cada um fez com o denominador.

## A faixa em que o banco é bom e quebra assim mesmo
Agora a pergunta da parte anterior: quanto o banco precisa perder para deixar de ser solvente, e quanto precisa perder para quebrar **se todos correrem**? A conta a seguir adapta a de Rochet e Vives [@rochet2001, p. 12-13] a um balanço com depósitos que ficam e depósitos que fogem. A adaptação é da aula.

Chame de $L$ tudo o que o banco deve, de $M$ o dinheiro em caixa e de $I$ o crédito pelo valor do balanço. Seja $R$ quanto cada real de crédito vale de fato: $R = 1$ quer dizer que vale o que está escrito. O banco é solvente se $RI + M \ge L$, isto é, se

$$ R \ge R_s = \frac{L - M}{I} $$

Agora $w$ foge antes da hora. Se $w$ é maior que $M$, falta $w - M$. Para obter esse dinheiro no mesmo dia, o banco vende crédito com desconto: cada real recebido custa $1 + \lambda$ reais de valor. A letra $\lambda$ mede a pressa do mercado.

::: teorema A faixa entre as duas linhas
Se $w > M$ e o banco consegue vender o bastante para pagar $w$, ele termina com valor suficiente para as demais dívidas se, e somente se,
$$ R \ge R_c = R_s + \lambda \, \frac{w - M}{I} $$
Entre $R_s$ e $R_c$, o banco é solvente e quebra se houver corrida.
:::

::: demonstracao
O banco usa todo o caixa $M$ e vende crédito que valeria $(1+\lambda)(w - M)$ para receber $w - M$. Resta crédito no valor de $RI - (1+\lambda)(w-M)$. Restam dívidas de $L - w$. Ele cumpre tudo se
$$ RI - (1+\lambda)(w - M) \ge L - w $$
Some $(1+\lambda)(w-M)$ aos dois lados. À direita fica $L - w + (w - M) + \lambda(w-M) = L - M + \lambda(w - M)$. Divida por $I$ e obtenha $R_c$. Como $\lambda > 0$ e $w > M$, $R_c > R_s$.
:::

Com os números do Alameda, suponha que 400 dos 1.090 possam fugir e que a pressa custe 25%.

```python rodar
def limites(dividas, caixa, credito, fogem, desconto):
    solvente = (dividas - caixa) / credito
    falta = max(0, fogem - caixa)
    corrida = solvente + desconto * falta / credito
    return solvente, corrida


casos = [
    ("banco de hoje", 1090, 48, 1152, 400, 0.25),
    ("mais 40 de capital", 1050, 48, 1152, 400, 0.25),
    ("mais 40 de caixa", 1090, 88, 1112, 400, 0.25),
    ("menos 40 que fogem", 1090, 48, 1152, 360, 0.25),
    ("mercado em pânico", 1090, 48, 1152, 400, 0.50),
]
print(f"{'':20}{'solvente':>9}{'corrida':>9}{'faixa':>7}")
for nome, *dados in casos:
    s, c = limites(*dados)
    print(f"{nome:20}{s:9.3f}{c:9.3f}{c - s:7.3f}")
```

O banco de hoje aguenta que seu crédito valha 90,5% do que está escrito. Se todos correrem, precisa que valha 98,1%. Um Alameda com crédito que vale 95% é um banco bom que depende da calma dos outros.

```svg alt="Quatro barras horizontais divididas em três zonas. Hoje a zona do meio vai de 0,905 a 0,981; com mais capital, de 0,870 a 0,946; com menos dinheiro que pode fugir, de 0,905 a 0,972; em pânico, de 0,905 a 1,057" legenda="Leia da direita para a esquerda: o crédito perde valor. Na zona do meio, o banco é solvente e só cai se todos correrem. Capital empurra a zona inteira para a esquerda; depósito estável a estreita; pânico a alarga. A ponta esquerda de cada barra é 0,80."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="20" y="38" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">banco de hoje</text><rect x="20" y="44" width="126.0" height="26" rx="0" fill="#7a2f35" /><rect x="146.0" y="44" width="91.2" height="26" rx="0" fill="#8a6d12" /><rect x="237.2" y="44" width="142.8" height="26" rx="0" fill="#1f7a57" /><text x="142.0" y="63" font-size="15" text-anchor="end" fill="#e6edf3">0,905</text><text x="268.0" y="63" font-size="15" text-anchor="start" fill="#e6edf3">0,981</text><text x="20" y="100" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">mais 40 de capital</text><rect x="20" y="106" width="84.0" height="26" rx="0" fill="#7a2f35" /><rect x="104.0" y="106" width="91.2" height="26" rx="0" fill="#8a6d12" /><rect x="195.2" y="106" width="184.8" height="26" rx="0" fill="#1f7a57" /><text x="100.0" y="125" font-size="15" text-anchor="end" fill="#e6edf3">0,870</text><text x="268.0" y="125" font-size="15" text-anchor="start" fill="#e6edf3">0,946</text><text x="20" y="162" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">menos 40 que podem fugir</text><rect x="20" y="168" width="126.0" height="26" rx="0" fill="#7a2f35" /><rect x="146.0" y="168" width="80.4" height="26" rx="0" fill="#8a6d12" /><rect x="226.4" y="168" width="153.6" height="26" rx="0" fill="#1f7a57" /><text x="142.0" y="187" font-size="15" text-anchor="end" fill="#e6edf3">0,905</text><text x="268.0" y="187" font-size="15" text-anchor="start" fill="#e6edf3">0,972</text><text x="20" y="224" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">mercado em pânico</text><rect x="20" y="230" width="126.0" height="26" rx="0" fill="#7a2f35" /><rect x="146.0" y="230" width="182.4" height="26" rx="0" fill="#8a6d12" /><rect x="328.4" y="230" width="51.6" height="26" rx="0" fill="#1f7a57" /><text x="142.0" y="249" font-size="15" text-anchor="end" fill="#e6edf3">0,905</text><text x="324.4" y="249" font-size="15" text-anchor="end" fill="#e6edf3">1,057</text><path d="M260.0 30V272" stroke="#e6edf3" stroke-width="2" stroke-dasharray="5 5"/><text x="260.0" y="290" font-size="15" text-anchor="middle" fill="#e6edf3">valor do balanço</text><rect x="20" y="304" width="12" height="12" rx="0" fill="#fb8b8b" /><text x="37" y="316" font-size="15" text-anchor="start" fill="#fb8b8b">insolvente</text><rect x="130" y="304" width="12" height="12" rx="0" fill="#facc15" /><text x="147" y="316" font-size="15" text-anchor="start" fill="#facc15">a corrida decide</text><rect x="268" y="304" width="12" height="12" rx="0" fill="#34d399" /><text x="285" y="316" font-size="15" text-anchor="start" fill="#34d399">aguenta corrida</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M380 57H146.0"/></circle></svg>
```

Compare as linhas do meio, porque elas respondem à pergunta de Amauri sobre capital e à de Selma sobre liquidez.

::: teorema O que cada remédio compra
Trocar dívida estável por capital, com o mesmo caixa e o mesmo crédito, baixa $R_s$ e $R_c$ no mesmo valor e **não muda a largura da faixa**. Diminuir $w$, o dinheiro que pode fugir, estreita a faixa e não mexe em $R_s$.
:::

::: demonstracao
A largura é $\lambda (w-M)/I$. O capital entra só em $L$: cada real a mais de capital é um real a menos de dívida, e $L$ aparece igual nas duas linhas. Logo elas descem juntas. Já $w$ aparece apenas na largura.
:::

O capital afasta o banco do buraco. A liquidez e a qualidade dos depósitos diminuem o pedaço do caminho em que o medo decide. Um não substitui o outro porque eles agem em partes diferentes da mesma conta. Isso vale dentro do modelo, que supõe um desconto fixo e uma quantidade de fugitivos escolhida de fora.

A última linha é a mais desconfortável. Quando o mercado inteiro está em pânico, o desconto sobe para 50% e a segunda linha passa de 1. Mesmo um banco cujo crédito vale tudo o que está escrito quebra se todos correrem. Nesse dia, nenhum índice próprio resolve, e sobra a pergunta de Bagehot: quem empresta contra boa garantia quando ninguém mais empresta?

## Quando a regra de um vira o prejuízo de todos
Até aqui, o Alameda estava sozinho. A regra de capital foi pensada banco por banco, e um banco que a cumpre pode piorar a vida do vizinho. O mecanismo cabe em uma conta curta, que é um modelo desta aula.

Suponha que o banco queira voltar ao índice $k$ depois de uma perda. A primeira passada mostrou que perder 20 tira cerca de 190 de espaço, porque $20/0{,}105 = 190$. Se ele não consegue capital novo, vende 190. Agora suponha que muitos bancos vendam a mesma coisa e que cada real vendido, ao derrubar o preço, cause uma perda de $\varphi$ real no que resta. A venda de 190 cria uma perda nova de $190\varphi$. Essa perda pede outra venda.

::: teorema A espiral para ou não para
Se a perda inicial é $p$, a perda total é
$$ p + p\,\frac{\varphi}{k} + p\left(\frac{\varphi}{k}\right)^2 + \dots = \frac{p}{1 - \varphi/k} $$
quando $\varphi < k$. Se $\varphi \ge k$, a soma cresce sem limite, e a venda não restaura o índice.
:::

::: demonstracao
Uma perda $p$ obriga a vender $p/k$. Essa venda causa a perda $\varphi p/k$. Repita o raciocínio com a perda nova: cada rodada multiplica a anterior por $\varphi/k$. É uma soma geométrica, que converge para $p/(1-\varphi/k)$ se a razão é menor que 1 e diverge caso contrário.
:::

Com $k = 10{,}5\%$, um efeito de 4% transforma a perda de 20 em 32. Um efeito de 8% a transforma em 84. A distância entre "ruim" e "catastrófico" é pequena e está fora do banco: depende de quantos outros têm os mesmos títulos e a mesma regra. A conta simplifica, porque supõe que ninguém compra pela pechincha e que a queda é sempre proporcional.

O resultado explica duas escolhas da regra atual. Os adicionais existem para serem gastos, de modo que o primeiro prejuízo não obrigue a vender. E o supervisor olha o sistema, e não só o banco. Uma revisão do Comitê de Basileia cita testes feitos na Áustria: esquecer o efeito da falta de liquidez sobre a solvência levou a subestimar as perdas em até 30%, quase tudo por não contar as vendas às pressas [@bcbswp30, p. 2].

## O que a reunião de Amauri deveria registrar
A frase que Otto copiou no caderno já é boa: "aguentamos perdas; em um mês de saques fortes, faltariam 12 milhões". O modelo sugere três complementos, e cada um pede um dado que o banco precisa saber buscar.

1. **Quanto o crédito pode perder de valor** antes de o capital acabar: 9,5%, na conta acima.
2. **Quanto dinheiro pode sair em poucos dias**, e de quantas pessoas ele depende. O número 400 foi inventado. No seu banco, alguém sabe o verdadeiro?
3. **Quanto se perde vendendo com pressa.** Quem já tentou vender aquela carteira, quando, e por quanto?

# linhas
## A linha 1 esconde uma pilha
"Mínimo: capital de 8%" resume uma pilha com até seis andares. Os três de baixo são mínimos. Os de cima são **adicionais**, feitos só de capital principal. A leitura abaixo é a da Resolução CMN 4.958, com as mudanças em vigor em 28 de dezembro de 2026.

| Andar | Quanto dos ativos ponderados | Quem cumpre |
|---|---|---|
| Capital principal | 4,5% | Todas as instituições alcançadas pela norma |
| Até o Nível I | 6% | Idem |
| Até o capital total | 8% | Idem |
| Adicional de conservação | 2,5% | Idem |
| Adicional contracíclico | de 0% a 2,5% | Idem; o Banco Central define |
| Adicional sistêmico | até 2% | Segmento S1, dos maiores bancos |

São os artigos 4º a 6º e 8º [@cmn4958]. As menores instituições, do segmento S5, seguem regra própria. O contracíclico estava em 0% para o Brasil nas decisões de maio e de agosto de 2026 [@bcb2026, p. 9], e uma elevação só passa a valer doze meses depois de anunciada.

```svg alt="Uma pilha: 4,5, 1,5 e 2 por cento formam o mínimo de 8; acima vêm 2,5 de conservação, até 2,5 de contracíclico e até 2 de sistêmico" legenda="Leia de baixo para cima. A linha vermelha separa dois tipos de punição. Os blocos tracejados variam: em outubro de 2026, o contracíclico estava em 0% no Brasil, e só os maiores bancos carregam o sistêmico."
<svg viewBox="0 0 400 396" font-family="system-ui"><rect width="400" height="396" fill="#0f1419"/><rect x="24" y="258.0" width="112" height="97.0" rx="3" fill="#1d5fa8" /><text x="80" y="311.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">4,5%</text><text x="150" y="311.5" font-size="15" text-anchor="start" fill="#e6edf3">capital principal</text><rect x="24" y="225.0" width="112" height="31.0" rx="3" fill="#7c4fb0" /><text x="80" y="245.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">1,5%</text><text x="150" y="245.5" font-size="15" text-anchor="start" fill="#e6edf3">até o Nível I: 6%</text><rect x="24" y="181.0" width="112" height="42" rx="3" fill="#0f766e" /><text x="80" y="207.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">2%</text><text x="150" y="207.0" font-size="15" text-anchor="start" fill="#e6edf3">até o total: 8%</text><rect x="24" y="126.0" width="112" height="53.0" rx="3" fill="#8a6d12" /><text x="80" y="157.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">2,5%</text><text x="150" y="157.5" font-size="15" text-anchor="start" fill="#e6edf3">conservação</text><rect x="24" y="71.0" width="112" height="53.0" rx="3" fill="#17202c" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="80" y="102.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">até 2,5%</text><text x="150" y="102.5" font-size="15" text-anchor="start" fill="#e6edf3">contracíclico</text><rect x="24" y="27.0" width="112" height="42" rx="3" fill="#17202c" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="80" y="53.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">até 2%</text><text x="150" y="53.0" font-size="15" text-anchor="start" fill="#e6edf3">sistêmico (S1)</text><path d="M14 180H386" stroke="#fb8b8b" stroke-width="2.5"/><text x="386" y="202" font-size="15" text-anchor="end" fill="#fb8b8b">fora da regra</text><text x="386" y="173" font-size="15" text-anchor="end" fill="#facc15">distribui menos</text><text x="200" y="382" font-size="15" text-anchor="middle" fill="#a9b7c6">parte dos ativos ponderados</text></svg>
```

Mínimo e adicional têm punições diferentes, e a diferença é o coração do desenho. Furar um mínimo é estar fora da regra. Furar um adicional é permitido, com um preço: o banco perde o direito de distribuir uma parte do que ganha.

| Quanto do adicional foi cumprido | Quanto fica retido de bônus e dividendos |
|---|---|
| menos de 25% | 100% |
| de 25% a menos de 50% | 80% |
| de 50% a menos de 75% | 60% |
| de 75% a menos de 100% | 40% |

A restrição alcança o bônus de diretores, os dividendos e a recompra de ações [@cmn4958, art. 9º]. Quem decide correr o risco é quem sente primeiro.

::: exemplo Dois bancos com 10,5% e só um pode pagar dividendo
Os dois bancos são inventados e têm capital total de 10,5%.

**Banco A:** 8,0% de capital principal, 0,5% de complementar, 2,0% de Nível II.

**Banco B:** 7,5% de capital principal, 0,5% de complementar, 2,5% de Nível II.

O Nível I exige 6%. Principal de 4,5% mais complementar de 0,5% dá 5%. Falta 1 ponto, e o capital principal cobre. Com isso, A usou 5,5 dos seus 8,0 e chega a 8% de capital total com o Nível II. Sobram 2,5 para o adicional: cumprido.

B também usa 5,5. Sobram 2,0. São 80% dos 2,5 exigidos, e o banco retém 40% do que iria distribuir.

O mesmo capital principal não conta duas vezes: o que foi usado para completar um mínimo não serve para o adicional [@cmn4958, art. 9º, § 3º]. Quem olha só o total não vê a diferença.
:::

## De onde vem o peso: a tabela
O divisor da linha 1, 760, também esconde trabalho. No Brasil, a maior parte do sistema usa uma tabela do Banco Central, a abordagem padronizada. Alguns pesos, lidos na redação vigente em 28 de dezembro de 2026 [@bcb229]:

| Exposição | Peso | Artigo |
|---|---|---|
| União e Banco Central | 0% | 23 |
| Casa financiada, dívida até 50% do valor do imóvel | 20% | 50 |
| Casa financiada, dívida entre 80% e 90% do valor | 40% | 50 |
| Cartão ou limite de varejo usado sem financiar a fatura no último ano | 45% | 47 |
| Varejo em geral | 75% | 46 |
| Empréstimo a pessoa fora das regras do varejo, sem imóvel | 100% | 48 |
| Crédito problemático com provisão abaixo de 20% | 150% | 66 |

Cada linha tem condições que a tabela acima não mostra. Repare em quantas dependem de **informação**, e não do tomador. O imóvel precisa estar concluído, com o documento que prova isso. O cartão precisa de doze meses de histórico. A ligação entre dado e capital é o assunto de [aula:capitalarq].

## De onde vem o peso: a fórmula
Bancos autorizados podem calcular o peso com um modelo. A fórmula assusta na primeira vez, e a ideia por trás dela cabe em uma frase: *imagine um ano tão ruim que só um em mil seja pior, veja quantos clientes deixariam de pagar nele e guarde capital para a parte que você não esperava*.

O caminho tem três passos, descritos em uma nota do Comitê de Basileia [@bcbsirb, p. 2-7].

**Primeiro, o cliente.** Cada um tem uma saúde financeira $A_i$, que mistura a economia inteira, $S$, e a sorte própria, $e_i$. As duas seguem a curva normal e são independentes:

$$ A_i = \sqrt{\rho}\, S + \sqrt{1-\rho}\, e_i $$

O número $\rho$ diz quanto a economia comanda. O cliente deixa de pagar quando $A_i$ cai abaixo de uma marca $c$. Se a chance média de calote é $PD$, então $c = \Phi^{-1}(PD)$, em que $\Phi$ é a função acumulada da curva normal.

**Segundo, o ano ruim.** Fixe a economia em $S = s$. O calote do cliente passa a depender só da sorte própria:

$$ \Pr[A_i < c \mid S = s] = \Phi\!\left( \frac{\Phi^{-1}(PD) - \sqrt{\rho}\, s}{\sqrt{1-\rho}} \right) $$

Com milhares de clientes pequenos, a sorte de um compensa a do outro, e essa chance vira a proporção de calotes da carteira. O pior ano em mil corresponde a $s = \Phi^{-1}(0{,}001) = -\Phi^{-1}(0{,}999)$. Coloque esse valor na conta e sai a taxa de calote do ano ruim.

**Terceiro, a parte inesperada.** Multiplique pelo que se perde em cada calote, $LGD$, e tire a perda média, que a provisão já deveria cobrir. O que resta é o capital por real emprestado. Multiplicado por 12,5, que é 1 dividido por 8%, ele vira peso. A fórmula oficial inclui ainda um ajuste de prazo.

```python rodar
from math import exp, log, sqrt
from statistics import NormalDist

Z = NormalDist()


def peso(pd, lgd=0.45, prazo=2.5, confianca=0.999):
    w = (1 - exp(-50 * pd)) / (1 - exp(-50))
    r = 0.12 * w + 0.24 * (1 - w)
    ruim = Z.inv_cdf(confianca)
    pd_ruim = Z.cdf((Z.inv_cdf(pd) + sqrt(r) * ruim) / sqrt(1 - r))
    b = (0.11852 - 0.05478 * log(pd)) ** 2
    ajuste = (1 + (prazo - 2.5) * b) / (1 - 1.5 * b)
    return pd_ruim, 12.5 * lgd * (pd_ruim - pd) * ajuste


print("calote médio  no ano ruim  peso")
for pd in (0.001, 0.005, 0.01, 0.02, 0.05):
    ruim, p = peso(pd)
    print(f"{pd:12.1%} {ruim:12.1%} {p:5.0%}")
```

Leia a terceira linha. Uma empresa com 1% de chance média de calote teria 14% de calotes no ano ruim, e o peso fica em 92%, perto dos 100% da regra antiga. Uma empresa com 0,1% pesa 30%. O programa usa a fórmula para empresas, com perda de 45% e prazo de dois anos e meio.

Três fragilidades ficam à vista quando se faz a conta à mão.

- **A curva normal.** Ela trata crises grandes como quase impossíveis. O 99,9% é uma promessa do modelo, e não uma medida do mundo.
- **Uma só economia.** O modelo tem um fator comum. Um banco que empresta tudo ao mesmo setor ou à mesma cidade é tratado como se fosse diversificado. A nota do Comitê reconhece o ponto e o deixa para a conversa com o supervisor [@bcbsirb, p. 4].
- **Um degrau pequeno na entrada muda a saída.** Se o banco estima 1% e a verdade é 1,5%, o peso deveria ser 106%, e não 92%. São 13% de capital a menos, e ninguém mentiu.

A perda esperada, que aqui saiu da conta, tem aula própria em [aula:bancocredito].

## Por que pouco capital convida a apostar
A parte "A ideia" falou em risco moral. Dá para ver o convite em uma conta.

O dono de um banco tem **responsabilidade limitada**: se os bens não cobrem as dívidas, ele perde o que pôs e nada mais. O que ele recebe no fim é $\max(A - L,\, 0)$, em que $A$ é o valor dos bens e $L$, o das dívidas.

Um banco com 100 em bens escolhe entre duas carteiras. A **calma** vale 102 no fim do ano, com certeza. A **aposta** vale 120 ou 80, com a mesma chance. Em média, a aposta vale 100: é pior para o conjunto.

| Capital | Dívida | Dono fica com, na calma | Dono fica com, em média, na aposta | O que ele escolhe |
|---|---|---|---|---|
| 4 | 96 | 6 | 12 | aposta |
| 10 | 90 | 12 | 15 | aposta |
| 20 | 80 | 22 | 20 | calma |

Com pouco capital, o dono prefere a carteira pior, porque metade da conta ruim vai para outra pessoa. A troca acontece quando $\tfrac12(120 - L) = 102 - L$, isto é, $L = 84$. Com 16 de capital ou mais, o interesse do dono volta a coincidir com o do conjunto.

::: teorema Mais incerteza vale mais para quem tem pouco a perder
Entre duas carteiras com o mesmo valor médio, em que a segunda é a primeira mais um sorteio de média zero, o dono nunca prefere a primeira.
:::

::: demonstracao
A função $f(A) = \max(A - L, 0)$ é convexa: é o maior entre duas retas. Seja $A_2 = A_1 + e$, com média de $e$ igual a zero para cada valor de $A_1$. Pela desigualdade de Jensen, a média de $f(A_1 + e)$, dado $A_1$, é pelo menos $f(A_1)$. Tire a média sobre $A_1$ e o resultado segue. Quando $L$ é tão baixo que nenhum resultado fica abaixo dele, $f$ é uma reta no trecho que importa, e as duas carteiras empatam.
:::

A última frase da prova é a defesa mais econômica do capital mínimo. Ele não serve só para pagar a perda. Serve para **mudar a decisão** antes da perda. O modelo tem limites claros: um período, dono e gestora com o mesmo interesse, nenhuma reputação a perder. E os números da tabela são inventados. A tese de Wesley Borges, na USP, usa a mesma família de modelos com dados de bancos brasileiros e conclui que a regulação de capital importa para a chance de quebra e precisa ser calibrada com cuidado [@borges2023].

## O peso e a rede sem peso
A conta sem peso, a **razão de alavancagem**, compara o Nível I com o total de exposições. No Brasil, vale para os segmentos S1 e S2. A regra atual, em vigor desde julho de 2026, mantém 3% para os bancos em base consolidada, com uma escada até 2028 para outros tipos de instituição [@cmn5223, art. 2º].

Qual das duas exigências aperta primeiro? Depende de quanto pesa, em média, cada real de ativo. Chame essa média de **densidade**, $d$: ativos ponderados divididos pela exposição total. Com adicional de conservação, o Nível I precisa ser 8,5% dos ponderados. Sem pesos, 3% de tudo. As duas empatam quando

$$ 0{,}085 \times d = 0{,}03 \quad\Rightarrow\quad d \approx 35\% $$

Acima disso, manda o peso. Abaixo, manda a rede. O Alameda da folha tem $760/1.200 = 63\%$. O outro Alameda, o do erro proposital da primeira passada, tinha 300 sobre 1.000, ou 30%. Para ele, a exigência sem peso é 30, contra 25,5 da ponderada. O banco cheio de títulos públicos é justamente o que a rede sem peso segura.

A consequência é incômoda e vale para qualquer sistema de metas: quem está preso pela regra sem peso pode trocar ativos seguros por arriscados sem precisar de mais capital, até chegar aos 35%. Cada regra sozinha tem um lado por onde se escapa. Juntas, o espaço diminui. O Comitê avaliou as duas em conjunto e concluiu que elas se apoiam, porque apertam em fases diferentes da economia e em modelos de negócio diferentes [@bcbs2022, p. 3].

## As linhas 2 e 3 em meia página
O LCR divide ativos fáceis de vender por saídas de 30 dias difíceis. O NSFR divide o dinheiro que tende a ficar um ano pelo que os ativos exigem. Os dois também têm pesos, tetos e tabelas, e quem os quiser por dentro os encontra em [aula:liquidez].

Para esta aula, o que interessa é o parentesco. Nos quatro testes, alguém escolheu um cenário, transformou o cenário em pesos e somou. O capital imagina clientes que não pagam. O LCR imagina clientes que sacam. A razão de alavancagem se recusa a imaginar. Um relatório que mostra os quatro lado a lado está mostrando quatro perguntas, e a frase do presidente, na linha 4, juntou todas em uma palavra.

## Quanto custa, para o banco, trocar dívida por capital
"Capital é caro" é a frase mais repetida nesse debate. A versão ingênua da conta é assim: quem compra ações quer 15% ao ano, quem deposita aceita 5%, logo cada real de capital custa 10 pontos a mais.

O erro está em supor que os 15% ficam parados. A ação de um banco com muita dívida é arriscada, porque uma perda pequena nos ativos vira uma perda grande para o dono. Com mais capital, a mesma perda se espalha, e quem investe deveria aceitar um retorno menor. Modigliani e Miller mostraram que, no mundo ideal deles, a queda compensa por inteiro.

David Miles, Jing Yang e Gilberto Marcheggiano mediram isso em bancos britânicos. O exemplo deles permite acompanhar com lápis [@miles2011, p. 18]. A dívida custa 5%.

| Situação | Capital sobre ativos | Retorno pedido | Custo médio do dinheiro |
|---|---|---|---|
| Antes | 1/30 | 14,85% | 5,33% |
| Capital dobra e nada mais muda | 1/15 | 14,85% | 5,66% |
| Capital dobra, com o efeito medido | 1/15 | 12,60% | 5,51% |
| Capital dobra, no mundo ideal | 1/15 | 9,93% | 5,33% |

As três primeiras linhas são do estudo; a última é conta da aula, com a fórmula de Modigliani e Miller. A compensação medida ficou em cerca de 45% da ideal. Dobrar o capital encareceu o dinheiro em 0,18 ponto, e não em 0,33. No conjunto, o estudo estima de 0,10 a 0,40 ponto para uma duplicação [@miles2011, p. 4].

Duas ressalvas pertencem à mesma página. Parte do custo restante é imposto: juros são abatidos do lucro, e dividendos, não. Para o banco é custo; para o país, é dinheiro que vai para o governo. E a conta é de longo prazo, com o capital já no lugar. Levantar capital no meio de uma crise é outra história, e a próxima parte trata dela.

## Quanto capital seria suficiente
Se 8% foi uma convenção, qual seria o número calculado? Os estudos comparam dois lados.

**O benefício** é evitar crises. O grupo de estudos do Comitê reuniu a experiência histórica: em cada país, uma crise bancária a cada 20 ou 25 anos, isto é, 4% a 5% de chance por ano. Somando os anos seguintes, a perda mediana foi de cerca de 60% da renda anual do país. Cada ponto a menos na chance anual vale, então, 0,6% da renda por ano [@bcbslei, p. 3].

**O custo** é o crédito mais caro. No mesmo relatório, cada ponto a mais no índice soma 0,13 ponto percentual ao juro dos empréstimos, na hipótese pessimista de que o banco repassa tudo [@bcbslei, p. 4].

O primeiro ponto a mais ajuda muito, e o décimo ajuda pouco. Passar de 7% para 8% reduz a chance de crise três vezes mais do que passar de 10% para 11% [@bcbslei, p. 3]. Em algum lugar os dois lados se encontram. Onde, depende de quem calcula.

| Quem calculou | Conclusão |
|---|---|
| Miles e colegas | De 16% a 20% dos ativos ponderados, em capital que absorva perda de verdade [@miles2011, p. 39] |
| Revisão do Comitê | Faixa parecida com a de Basileia III, contando os adicionais e a folga que os bancos já mantêm [@bcbswp30, p. 2] |
| Admati e colegas | Bem acima do proposto em 2010, com custo social pequeno ou nulo [@admati2010] |

A diferença entre as respostas vem quase toda de duas perguntas anteriores: quanto dura o estrago de uma crise e se o imposto a mais conta como custo. São perguntas sobre valores tanto quanto sobre números. Ao ler um estudo desses, vá primeiro à página das premissas.

# quebre
## O capital que só existia no papel
A falha da primeira passada estava no divisor: alguém esqueceu o peso. A mais grave mora no número de cima. O índice só vale o que vale o balanço.

O Banco PanAmericano, brasileiro, vendia parte dos seus empréstimos a outros bancos, uma operação comum chamada **cessão de crédito**. Em 2010, o Banco Central inspecionava esse mercado e achou uma diferença. Empréstimos já vendidos continuavam registrados como se ainda fossem do banco. Havia também parcelas de créditos vendidos que o banco tinha recebido e retido. O ajuste reconhecido em novembro de 2010, com data de junho, foi de R\$ 2,391 bilhões, somando ainda valores da operação de cartões [@meirelles2011, p. 38-39]. A nova administração atualizou essa conta para R\$ 3,238 bilhões e acrescentou outros R\$ 1,137 bilhão [@meirelles2011, p. 40].

Pense no efeito sobre as duas partes da divisão. Um bem que já é de outro banco inflava os ativos. A diferença entre ativos e dívidas, que é o capital, crescia junto. Nenhum peso, por mais refinado que seja, corrige um empréstimo que não está lá.

O desfecho interessa à liquidez. O controlador pôs dinheiro emprestado por um fundo mantido pelos próprios bancos. Segundo o Banco Central, não houve corrida nem gasto público [@meirelles2011, p. 37 e 39]. Um buraco de capital, descoberto e coberto depressa, não precisou virar fila.

::: limite Quem conta esta história
O relato é do regulador, em uma apresentação à Câmara dos Deputados, em um momento em que ele próprio era cobrado por não ter visto antes. Ele não traz o índice de capital que o banco publicava, e por isso a aula não o informa. O julgamento dos administradores e a discussão sobre os auditores são outra história, com outros documentos.
:::

A medida que veio depois interessa a quem desenha dados: o registro obrigatório das cessões em uma central [@meirelles2011, p. 45]. O mesmo empréstimo não pode ter dois donos se houver um só lugar que diga quem é o dono. É a ideia da fonte única, aplicada ao capital de um banco.

## Um banco dentro de todas as regras, em um fim de semana
No fim de 2022, o Credit Suisse, banco suíço, tinha 14,1% de capital principal. A autoridade suíça, a FINMA, escreveu depois que ele cumpria com folga a exigência consolidada e que os índices não pioraram de forma importante até meados de março de 2023 [@finma2023, p. 58]. Em 19 de março, o banco foi vendido ao concorrente UBS, com apoio do Estado.

O que faltou não foi capital, pela régua. Foi confiança, e a confiança se mede em saques. Em 1º de outubro de 2022, um boato em redes sociais dizia que um grande banco estava à beira do abismo. Só naquele mês saíram cerca de 92 bilhões de francos em depósitos. No trimestre, 138 bilhões [@finma2023, p. 67]. Na segunda onda, em março, o dinheiro que deveria durar 30 dias acabou em cerca de 10 dias úteis [@bcbs2023, p. 15].

```svg alt="Três painéis: capital em 14,1 por cento, sem queda importante; depósitos saindo, 92 bilhões em outubro e 138 no trimestre; um colchão previsto para 30 dias gasto em cerca de 10 dias úteis" legenda="Credit Suisse, com números da autoridade suíça e do Comitê de Basileia. A régua de cima quase não se mexeu enquanto as duas de baixo contavam outra história. Os dez dias úteis estão desenhados como duas semanas corridas."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="20" y="28" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">a régua do capital</text><rect x="20" y="38" width="300" height="28" rx="4" fill="#1d5fa8" /><text x="170" y="57" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">fim de 2022: 14,1%</text><text x="20" y="88" font-size="15" text-anchor="start" fill="#a9b7c6">sem queda importante até março de 2023</text><text x="20" y="128" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">depósitos que saíram (bilhões de francos)</text><rect x="20" y="138" width="147.20000000000002" height="26" rx="4" fill="#8a6d12" /><text x="93.60000000000001" y="157" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">92</text><text x="175.20000000000002" y="157" font-size="15" text-anchor="start" fill="#e6edf3">outubro de 2022</text><rect x="20" y="172" width="220.8" height="26" rx="4" fill="#8a6d12" /><text x="130.4" y="191" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">138</text><text x="248.8" y="191" font-size="15" text-anchor="start" fill="#e6edf3">trimestre inteiro</text><text x="20" y="236" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">quanto durou o colchão em março</text><rect x="20" y="246" width="360" height="26" rx="4" fill="#17202c" stroke="#94a3b8" stroke-width="2" /><text x="370" y="265" font-size="15" text-anchor="end" fill="#a9b7c6">30 dias previstos</text><rect x="20" y="246" width="168" height="26" rx="4" fill="#7a2f35" /><text x="104" y="265" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">10 dias úteis</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M20 280H188"/></circle></svg>
```

Quatro detalhes do caso valem mais que o resumo "faltou liquidez".

**O capital foi reposto muitas vezes, e isso assustou.** Desde 2011, o banco foi seis vezes ao mercado e levantou mais de 20 bilhões de francos, para cobrir perdas e reestruturações. A FINMA anota que isso turvou a confiança no futuro do banco [@finma2023, p. 58]. O índice mostrava o nível do balde. Quem olhava via também o furo.

**A média escondia a parte fraca.** O número de 14,1% era do grupo. O banco principal, dentro dele, tinha índices mais baixos do que os consolidados [@finma2023, p. 58]. Perdas aparecem em uma empresa específica, em um país específico, e o dinheiro de outra parte do grupo nem sempre pode atravessar a fronteira.

**A camada do meio não ajudou o banco vivo.** Os títulos de capital complementar deveriam aliviar o banco em dificuldade, com a suspensão dos juros. O banco continuou pagando cerca de 1 bilhão de francos por ano e trocando títulos antigos por outros mais caros, com medo de passar um sinal ruim. Os títulos só absorveram perda no fim, por decisão ligada à intervenção do Estado [@bcbs2023, p. 15-16]. No papel, é capital de quem continua funcionando. Na prática, só absorveu perda depois que a confiança já tinha ido embora.

**Usar a folga era vergonhoso.** O banco evitou ficar abaixo do LCR e pedir ajuda ao banco central por receio do que diriam [@bcbs2023, p. 15]. Uma reserva que ninguém ousa gastar cobre menos do que parece.

O Comitê de Basileia resume o ponto comum aos bancos que caíram em 2023: muita dívida, ativos longos difíceis de avaliar e depósitos que saem depressa tornam um banco vulnerável à perda de confiança na sua **solvência futura** [@bcbs2023, p. 2]. A palavra importante é "futura". O índice é uma foto do passado recente. Quem saca está votando no próximo ano.

## A perda que existe e o balanço não mostra
Os bancos americanos daquele mês tinham outra peça: títulos seguros, comprados com juros baixos, que perderam valor quando os juros subiram. Quando o banco declara que vai guardar um título até o fim, a contabilidade permite mantê-lo pelo valor de compra. A perda aparece em uma nota, e não no capital.

Enquanto ninguém saca, a escolha é defensável: o título será pago inteiro. Quando muita gente saca, o banco vende, a perda deixa de ser uma nota e sai do capital de uma vez [@bcbs2023, p. 26]. O mesmo título muda de valor conforme a paciência de quem depositou.

É a seta que liga os dois lados desta aula. O capital declarado supõe que haverá liquidez para esperar. A liquidez dos depositantes supõe que haverá capital quando a espera acabar. Cada um conta com o outro, e um relatório que os apresenta em páginas separadas esconde isso.

::: exemplo A pergunta que junta as duas páginas
O Alameda guarda 400 milhões em títulos longos pelo valor de compra. Se vendesse hoje, receberia 372. O caso é inventado. O índice de Basileia é 14,5%. Refeito como se a venda fosse amanhã, o capital seria $110 - 28 = 82$, e o índice, $82/760 = 10{,}8\%$. O número novo não substitui o oficial. Ele diz quanto do oficial depende de os depositantes ficarem calmos.
:::

## Pesos que caem enquanto o risco sobe
O peso por modelo promete ser mais exato. Três conjuntos de evidência pedem cuidado.

**A Alemanha depois de 2007.** Markus Behn, Rainer Haselmann e Vikrant Vig aproveitaram uma particularidade: os supervisores autorizaram os modelos aos poucos, carteira por carteira, e o mesmo cliente podia ter um empréstimo sob a regra nova e outro sob a antiga. Os modelos estimavam menos calotes do que houve, com erro de 0,5 a 1 ponto percentual. As carteiras com modelo tinham peso menor e perda maior. O detalhe mais revelador está no preço: os juros cobrados nelas eram **mais altos**. O banco parecia saber do risco quando cobrava e não sabia quando calculava o capital [@behn2016, p. 1-3].

**Trinta e dois bancos e a mesma carteira.** O Comitê deu a 32 grandes bancos uma lista igual de tomadores. A ordem do mais seguro ao mais arriscado saiu parecida. O tamanho do risco, não. Para 22 deles, a diferença mexeria no índice em até 1 ponto percentual, partindo de uma referência de 10%. Nos casos extremos, chegaria a 2 pontos para cima ou para baixo. No conjunto dos bancos, até três quartos da variação dos pesos vinham de carteiras realmente diferentes. O resto vinha do modo de calcular [@bcbs2013, p. 6].

**A regra simples foi melhor, e depois pior.** Andrew Haldane, então diretor do Banco da Inglaterra, comparou cerca de 100 bancos com mais de 100 bilhões de dólares em ativos, dos quais 37 quebraram ou foram socorridos na crise. O índice ponderado de 2006 não separava os dois grupos. A razão sem peso separava: os que caíram tinham, em média, 1,2 ponto a menos [@haldane2012, p. 10-11]. O trecho costuma ser citado até aqui. Na página seguinte da história, com 8.500 bancos americanos, quase todos pequenos, o índice ponderado previu bem, e a razão sozinha não [@haldane2012, p. 11 e 26].

As duas metades juntas ensinam mais que a primeira. O peso ajuda quando o banco faz poucas coisas e o risco se parece com o do passado. Ele atrapalha quando quem calcula tem milhares de escolhas e um interesse no resultado. Por isso ninguém sério propõe ficar com uma só das contas.

::: debate Simples ou sensível ao risco?
**A favor da conta simples:** é difícil de manipular, qualquer pessoa confere e não finge saber a chance de uma crise rara.

**A favor da conta com pesos:** sem ela, emprestar para o governo e para uma empresa quase falida custa o mesmo capital, e o banco tem motivo para preferir a segunda.

**O que decide:** a complexidade do banco, a qualidade dos dados e quem confere o modelo. Onde os três são fracos, o peso padronizado e a razão sem peso são mais honestos que um modelo bonito.
:::

## A maioria dos bancos que quebra já estava mal
Toda esta aula insiste que um banco solvente pode morrer de sede. Está na hora de ouvir quem discorda.

Correia, Luck e Verner montaram balanços de cerca de 37 mil bancos dos Estados Unidos, de 1863 a 2024, com mais de 5 mil quebras. Os bancos que quebraram vinham de anos de perdas crescentes, capital minguando e dinheiro cada vez mais caro. Quem estava entre os 5% piores em perda e em dependência de captação cara tinha mais de 25% de chance de quebrar em três anos [@correia2025, p. 2-3]. Antes do seguro de depósitos, as corridas eram comuns, e aconteciam sobretudo em bancos fracos. Pelas contas deles, corridas em bancos solventes explicam menos de 8% das quebras daquele período, ou 22% se supusermos que a própria quebra destrói um quinto do valor do banco [@correia2025, p. 4].

A leitura deles inverte a ordem usual: a corrida costuma ser o gatilho do fim, e não a sua causa.

Outro estudo, do mesmo banco central regional, aproxima a lupa. Marco Cipriani e colegas acompanharam pagamentos entre bancos em março de 2023 e encontraram 22 corridas, dez vezes o número de quebras. Poucos depositantes grandes comandaram a saída. Tanto a solvência quanto a liquidez, a concentração e os sinais públicos ajudam a explicar quem foi atingido [@cipriani2026].

Dá para reconciliar? Em parte, e a conciliação é desta aula. O primeiro estudo pergunta por que bancos **quebram** e olha as mortes. O segundo pergunta quem **sofre corrida** e olha também os sobreviventes. Uma corrida em banco são pode ser frequente e raramente fatal, em parte porque o banco central empresta. Isso também enviesa a contagem: se o socorro funciona, a morte por pura falta de caixa quase não aparece nos dados.

Para Amauri, a consequência é clara. "Só falta liquidez" é uma hipótese a testar, e não um consolo. A primeira pergunta diante de um LCR baixo é por que as pessoas querem sair.

## Exigir mais capital corta o crédito?
A resposta curta é "depende de como o banco cumpre". Há três maneiras de subir o índice: aumentar o capital, encolher os ativos ou trocar ativos pesados por leves. As três dão o mesmo número e fazem coisas diferentes com a cidade em volta.

| Estudo | O que aconteceu | O que encontrou |
|---|---|---|
| Gropp e outros, Europa | Em 2011, um grupo de bancos teve de subir o índice | Subiram cortando ativos ponderados, e não com mais capital; as empresas que dependiam deles investiram e venderam menos [@gropp2019] |
| Martins e Schechtman, Brasil | Em dezembro de 2010, o peso do financiamento longo de carro dobrou, de 75% para 150% | O juro adicional cobrado nesses contratos subiu ao menos 13% em relação aos demais [@martins2013, p. 3-4] |
| Bandeira e Ornelas, Brasil | Em 2020, o adicional de conservação baixou e os dividendos foram limitados | Bancos com pouca folga mantiveram o crédito, enquanto os outros reduziram [@bandeira2026, p. 7] |
| Comitê de Basileia | Bancos de vários países, até 2019 | Sem evidência robusta de queda do crédito total; alguma indicação de crescimento menor nos bancos que partiram de índices baixos [@bcbs2022, p. 3] |

A segunda linha merece atenção. No Brasil, uma mudança de peso chegou ao preço do contrato de uma pessoa comprando um carro. Quando a medida foi retirada, o juro caiu menos do que tinha subido [@martins2013, p. 3]. Regra de capital não é assunto só de diretoria.

Lidos juntos, os estudos sugerem que o **momento** pesa tanto quanto o nível. Pedir mais capital em ano bom, com lucro para reter, custa pouco. Pedir no meio da crise faz o banco encolher na pior hora. É a razão de existir um adicional que sobe na bonança e desce no aperto. O Brasil o manteve em zero até agosto de 2026, e por isso, em 2020, precisou baixar o outro.

## No Brasil, a pesquisa não concorda se mais capital traz menos risco
Os bancos brasileiros carregam bem mais capital do que o mínimo. Em junho de 2026, o índice total do sistema era de 17,0%, e a razão de alavancagem, de 8,0% [@bcb2026, p. 41]. Por quê, e com que efeito?

- **Mais capital, mais risco.** Luiz Alberto D'Ávila de Araújo e colegas examinaram o período de 2001 a 2005 e acharam relação positiva entre aumento de capital e risco assumido. Concluíram que a capitalização alta não garante um sistema mais robusto [@araujo2008, p. 459-460].
- **Pressão do supervisor, menos risco.** Pereira usou as notas dadas pelo próprio Banco Central aos bancos, um dado raro, entre 2001 e 2009. Os bancos pressionados ajustaram a alavancagem e, sobretudo, o risco para baixo [@pereira2011, p. 8].
- **O custo de ajustar pesa.** Vinícius Belém e Ivan Gartner, com 121 bancos de 2001 a 2011, acharam que levantar capital às pressas é caro aqui, e que bancos mais arriscados guardam folga maior [@belem2016, p. 113].

Os resultados não se anulam. Se o banco arriscado guarda mais folga, capital e risco andam juntos na foto, sem que um cause o outro. Se o supervisor aperta, o risco cai no filme. O primeiro tipo de estudo vê a foto e o segundo procura o filme. Nenhum dos três observou uma crise bancária severa no período. A tese de Rodrigo Gonzalez, na USP, testou os requisitos brasileiros contra choques e sugeriu, somando provisões, cerca de 17,5% para bancos grandes e 15,3% para pequenos [@gonzalez2012]. São números de um modelo, com dados de outra época, e não uma recomendação para hoje.

## Quando o seguro tira os olhos de quem poderia vigiar
O capital não é a única defesa. Quem empresta ao banco pode exigir juros maiores quando desconfia. É a **disciplina de mercado**. Ela funciona no Brasil?

Pereira, com dados de 2001 a 2009, achou que ela talvez não consiga aumentar a solvência dos bancos [@pereira2011, p. 8]. José Alves de Carvalho e José Alves Dantas, com 193 instituições de 2001 a 2017, acharam sinais dela em quase todos os canais que testaram: custo da captação, dívida subordinada, nota de crédito e ações em bolsa [@carvalho2021, p. 122]. O segundo período é mais longo e inclui mudanças de regra. Os dois trabalhos medem a vigilância por sinais indiretos, porque ninguém a observa de frente.

Há um canal em que a vigilância quase some por definição. Quem tem o depósito coberto por um seguro não precisa olhar o balanço do banco. O seguro acalma e, pelo mesmo motivo, permite que um banco fraco capte de muita gente pagando um pouco mais.

O regulador brasileiro escreveu isso com todas as letras. Desde 2023, uma resolução liga o volume de captação coberta pelo Fundo Garantidor de Créditos ao tamanho do patrimônio da instituição, para conter o crescimento agressivo e o risco moral. Em abril de 2026, veio outra exigência: mostrar que o dinheiro coberto foi aplicado em ativos de qualidade e transparentes. No teste com cerca de duzentas instituições, dez precisariam guardar títulos públicos por causa do novo critério [@bcb2026, p. 21].

Repare no que mudou. O capital pergunta quanto de perda o banco aguenta. A regra nova pergunta de onde vem o dinheiro **e** para onde ele foi, na mesma conta. É o reconhecimento, em norma, de que os dois lados do balanço precisam ser lidos juntos.

## Quem paga pela segurança e quem fica fora da conta
Uma regra de capital distribui custos. Vale dizer para quem.

**O peso escolhe quem recebe crédito.** Uma casa com entrada grande pesa 20%. Uma pessoa sem imóvel e fora do varejo pesa 100%. A diferença tem fundamento no risco e tem também um efeito: quem já possui patrimônio usa menos capital do banco, e tende a pagar menos. A regra não criou a desigualdade. Ela a traduz em preço, todos os dias, sem que ninguém precise ter má intenção.

**A folga tem dono.** Sobra de capital protege depositantes e o público e diminui o retorno por ação. Quem é pago por retorno sobre o capital tem motivo para achar a folga exagerada. Confira o que mede o bônus de quem apresenta o slide. No Credit Suisse, a autoridade registrou bônus altos ao lado de resultados instáveis [@finma2023, p. 58].

**Os pequenos carregam o custo fixo.** Um modelo interno exige equipe, dados e anos de histórico. Na Alemanha, só bancos grandes o adotaram, ganharam folga e cresceram à custa dos menores [@behn2016, p. 3]. Uma regra mais inteligente pode concentrar o mercado.

**Quem não aparece na folha.** A primeira passada mostrou o corte de limites não usados: melhora um índice e tira a segurança de milhares de pessoas. Nenhum dos quatro testes tem uma linha para isso. Se a decisão passa por ali, alguém precisa escrever essa linha à mão.

# agora
## Exercícios, da leitura à decisão

::: exercicio 1. Qual número se mexe?
Diga se cada fato muda o índice de Basileia, o LCR, os dois ou nenhum, e para que lado: (a) o banco reconhece uma perda em um empréstimo; (b) uma empresa deposita 30, e o banco guarda tudo em títulos públicos; (c) o banco paga dividendos em dinheiro; (d) a dívida de um cliente é reavaliada e passa de 75% para 150% de peso.
:::

::: solucao
(a) O capital cai, e o índice também. O LCR não muda no dia. (b) O índice de Basileia fica igual, porque o título público pesa 0%. O LCR sobe se a saída prevista para esse depósito for menor que 30; o depósito traz ativo líquido e traz também saída. (c) Os dois caem: o capital diminui e o dinheiro vai embora. É o único item da lista em que uma decisão da diretoria piora os dois de uma vez. (d) O índice cai, porque o divisor cresce. O LCR não muda.
:::

::: exercicio 2. A pilha
Um banco do segmento S2 tem 9,0% de capital principal, 0,2% de complementar e 0,9% de Nível II. Ele cumpre os três mínimos? Quanto do adicional de conservação ele cumpre? Pode pagar todos os dividendos?
:::

::: solucao
Total: 10,1%. Principal: 9,0, acima de 4,5. Nível I: 9,2, acima de 6. Total acima de 8. Os três mínimos estão cumpridos.

Agora o uso. O principal cobre 4,5. Para o Nível I faltam $6 - 4{,}5 - 0{,}2 = 1{,}3$. Para o total faltam $8 - 6 - 0{,}9 = 1{,}1$. O capital principal cobre as duas faltas: $4{,}5 + 1{,}3 + 1{,}1 = 6{,}9$. Sobram $9{,}0 - 6{,}9 = 2{,}1$. O adicional é 2,5, e $2{,}1/2{,}5 = 84\%$. O banco retém 40% do que distribuiria.

Um caminho barato existe: emitir 0,4 ponto de Nível II libera 0,4 de capital principal e completa o adicional. Ele resolve a regra e deixa o banco com a mesma capacidade de aguentar perda enquanto funciona. Diga as duas coisas.
:::

::: exercicio 3. A demonstração da ponte
Prove que, se dois requisitos são necessários e não há transferência entre eles, nenhuma média ponderada com pesos positivos serve de teste. Use $a$ e $b$, cada um dividido pelo seu mínimo.
:::

::: solucao
O banco passa se, e somente se, $a \ge 1$ e $b \ge 1$. Suponha que uma média $pa + (1-p)b$, com $0 < p < 1$, e um limite $k$ dessem sempre a mesma resposta. O banco com $a = b = 1$ passa, logo $k \le 1$. Tome agora $b = 0{,}5$ e $a = (1 - 0{,}5(1-p))/p$. A média é $1 \ge k$, e o teste aprova. O banco tem $b < 1$ e deveria reprovar. Contradição.

O mínimo $\min(a, b) \ge 1$ dá sempre a resposta certa. A hipótese que sustenta tudo é "não há transferência". Se o banco pudesse trocar capital por caixa sem custo e no mesmo dia, a média faria sentido.
:::

::: exercicio 4. A faixa do pânico
Um banco deve 900, tem 60 em caixa e 940 em crédito. Podem fugir 300. O desconto de pressa é 20%. Ache $R_s$ e $R_c$. O crédito vale 92% do balanço. O banco é solvente? Sobrevive a uma corrida? O que muda se 120 dos 300 passarem a ter seguro e não fugirem?
:::

::: solucao
$R_s = (900-60)/940 = 0{,}894$. $R_c = 0{,}894 + 0{,}20 \times 240/940 = 0{,}945$. Com 0,92, o banco é solvente e não sobrevive se todos correrem.

Com 180 que podem fugir: $R_c = 0{,}894 + 0{,}20 \times 120/940 = 0{,}919$. O banco passa a sobreviver, por pouco. A solvência não mudou em nada. O exemplo mostra por que o seguro de depósitos é, ao mesmo tempo, um remédio contra o pânico e uma razão para vigiar o capital: com menos gente atenta, alguém precisa olhar.
:::

::: exercicio 5. Quando a regra sem peso manda
Um banco tem exposição total de 2.000 e densidade de 28%. Qual exigência de Nível I aperta, a ponderada com adicional (8,5%) ou a de 3% sem peso? Quanto crédito de peso 100% ele pode pôr no lugar de títulos de peso zero sem precisar de mais capital?
:::

::: solucao
Ponderados: 560. Exigência ponderada: 47,6. Sem peso: 60. Manda a sem peso. As duas empatam com $0{,}085 \times P = 60$, isto é, $P = 705{,}9$. Ele pode trocar cerca de 146 de títulos por crédito sem que a exigência passe de 60.

O número responde à pergunta e levanta outra: o risco do banco subiu, e nenhum limite reclamou. É o tipo de fato que um relatório honesto traz em uma frase.
:::

## Um caso de qualificação: "só falta liquidez"
::: exercicio 6. O memorando para o conselho
O Banco Ipê é fictício. No mesmo mês, chegam ao conselho estes fatos, em milhões:

- capital total de 13,1%, com 9,4% de capital principal; ativos ponderados de 3.000;
- LCR de 96%, contra 131% seis meses antes;
- 600 em títulos longos guardados pelo valor de compra; valor de venda hoje, 545;
- dez empresas do mesmo setor respondem por 38% dos depósitos sem seguro;
- a inadimplência da carteira de capital de giro subiu de 3,1% para 4,6% no semestre, e a provisão não mudou;
- o diretor financeiro propõe captar 150 em depósitos de um ano, pagando 3 pontos acima do mercado, e escreve: "o banco é sólido; só falta liquidez";
- a diretora de riscos discorda e não foi ouvida na reunião anterior.

O conselho pede uma página: o problema é de liquidez ou de capital, e o que fazer nesta semana? Escreva.
:::

::: solucao Uma resposta defensável, comentada
**O que se sabe.** O capital publicado passa. Refeito com os títulos a valor de venda, o capital principal perde 55, e $282 - 55 = 227$ sobre 3.000 dá 7,6%. Continua acima do mínimo de 4,5% e fica perto do ponto em que os adicionais começam a faltar. Isso antes de qualquer provisão nova.

**O que não se sabe.** Se a provisão está atrasada. Inadimplência 50% maior com provisão parada é um sinal, e não uma prova. Sem essa resposta, ninguém pode escrever "sólido".

**Diagnóstico.** As duas coisas, com uma seta entre elas. O LCR caiu 35 pontos em seis meses. Uma leitura possível é que clientes informados já desconfiam. Dez empresas do mesmo setor conversam entre si.

**Nesta semana.** (1) Preparar garantias no banco central e testar o acesso, com um valor pequeno. (2) Revisar a provisão da carteira de giro em cinco dias, com a diretora de riscos à frente. (3) Falar com as dez empresas, com números que sejam verdade. (4) Suspender dividendos e bônus até a revisão. (5) Avisar o supervisor.

**Sobre a proposta de captar 150.** Ajuda o caixa. Pagar 3 pontos acima do mercado custa 4,5 por ano e avisa a todos que o banco tem pressa. Estudos de quebras mostram justamente captação cada vez mais cara antes do fim [@correia2025, p. 2-3]. Use uma parte, com preço normal e prazo variado, depois dos itens 1 e 2.

**A frase que substitui a do diretor:** "cumprimos os mínimos; não sabemos se a provisão é suficiente; se dez clientes saírem, precisaremos vender títulos com perda de até 55".

**Outra resposta também se sustenta:** pedir aos sócios uma emissão já, antes que o mercado desconfie. Capital novo pago em dinheiro melhora os dois lados de uma vez. O preço é a diluição, e o risco é o anúncio assustar. É preferível se a revisão da provisão indicar perda grande.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Diagnóstico | Escolhe um lado | Vê os dois | Mostra o mecanismo que liga um ao outro |
| Números | Repete os publicados | Refaz o capital com a perda dos títulos | Diz o que o número refeito não prova |
| Incerteza | "O banco é sólido" | Cita a provisão | Dá prazo e responsável para a resposta |
| Pessoas | Não aparecem | Cita os dez clientes | Traz de volta a diretora que não foi ouvida |
| Decisão | "Captar mais" | Ordem de ações | Preço, sinal para o mercado e alternativa |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Nos bancos brasileiros, uma queda do índice de capital vem antes, junto ou depois de uma piora da liquidez?

**Método.** Painel trimestral com os dados abertos do Banco Central por instituição. Para cada banco, calcule a variação do capital total, da razão entre crédito e depósitos e do custo da captação. Registre antes o que contará como piora. Compare a ordem dos acontecimentos com a de bancos parecidos em que nada ocorreu.

**Dado.** Demonstrações trimestrais públicas de pelo menos dez anos. O LCR individual é publicado por poucos bancos; use medidas aproximadas e diga que são aproximadas.

**Ameaças à validade.** Trimestre é um tempo longo: uma corrida cabe inteira entre duas datas. Bancos em dificuldade são vendidos e somem da base; procure o destino de cada um. Mudanças de regra mexem no índice sem mexer no banco: em janeiro de 2026, só a transição de normas tirou 0,60 ponto do índice total do sistema [@bcb2026, p. 41].

**O que mudaria a conclusão.** Se a liquidez piorar antes do capital na maioria dos casos, a frase "só falta liquidez" merece menos desconfiança do que esta aula recomendou.

# lembrar
## O que está em disputa hoje
**O que mata um banco.** De um lado, a tradição que vai de Bagehot a Rochet e Vives: um banco bom pode morrer do medo dos outros. De outro, o registro de 160 anos: quase sempre, quem morre já estava doente. A escolha tem consequência. Se o primeiro lado tem razão, o remédio principal é emprestar depressa. Se o segundo tem, emprestar depressa a um banco falido transfere o prejuízo para quem fica por último.

**O que o número de cima deve incluir.** O ano de 2023 reabriu duas perguntas. Uma perda que ainda não foi realizada deveria sair do capital na hora? A favor: o capital de hoje pode estar exagerado. Contra: o índice passaria a balançar com os juros, para baixo e também para cima, e os bancos venderiam na pior hora. A segunda pergunta é sobre os títulos de capital complementar, que não aliviaram o Credit Suisse enquanto ele estava vivo. O Comitê expôs os dois lados e não propôs mudança naquele relatório [@bcbs2023, p. 26-27].

**A folga que ninguém usa.** Os adicionais foram desenhados para serem gastos na crise. Bancos evitam gastá-los, com medo do sinal. Em 2020, o Brasil contornou isso baixando o adicional para todos ao mesmo tempo, de 2,5% para 1,25%, e suspendendo dividendos também para todos. Quando a permissão é geral, usá-la não acusa ninguém [@bandeira2026, p. 6-7].

## Três perguntas abertas e como investigar cada uma
::: aberto Corrida em banco são: rara ou bem socorrida?
**Por que está aberta:** Correia e colegas quase não a encontram entre as quebras. Cipriani e colegas contam 22 corridas para duas quebras em um único mês.
**Método:** seguir todos os bancos que sofreram saída forte, e não só os que quebraram, e comparar os que receberam empréstimo do banco central com os que não receberam.
**Dado:** pagamentos diários entre bancos e uso das linhas do banco central, em ambiente protegido do supervisor.
**Ameaça à validade:** o banco central escolhe a quem emprestar, e escolhe os melhores.
**O que mudaria a conclusão:** se bancos parecidos, recusados por motivo alheio à sua saúde, quebrarem com frequência, a corrida volta ao papel de causa.
:::

::: aberto Um adicional que os bancos aceitem gastar
**Por que está aberta:** Bandeira e Ornelas registram que o arranjo de 2020 foi improvisado e que o adicional contracíclico precisaria de desenho melhor para funcionar na queda [@bandeira2026, p. 3 e 6].
**Método:** experimento com tesourarias e investidores, em que o mesmo banco fictício usa a folga sozinho ou junto com os demais.
**Dado:** preço pedido para emprestar a ele em cada situação.
**Ameaça à validade:** em laboratório, ninguém perde o emprego por ser o primeiro.
**O que mudaria a conclusão:** se o preço for igual nos dois casos, o medo do sinal é hábito, e regra nova não o cura.
:::

::: aberto Quanto do índice depende da calma dos depositantes?
**Por que está aberta:** o relatório de 2023 discute se a perda de títulos guardados até o fim deveria aparecer no capital e na liquidez, e deixa a resposta para trabalho futuro [@bcbs2023, p. 26].
**Método:** recalcular o índice de um conjunto de bancos supondo que uma fração dos depósitos saia e que os títulos sejam vendidos na ordem em que o banco os venderia.
**Dado:** notas das demonstrações com o valor de mercado dos títulos e a parcela de depósitos sem seguro.
**Ameaça à validade:** os bancos podem tomar emprestado com os títulos em garantia, sem vendê-los.
**O que mudaria a conclusão:** se a ordem dos bancos, do mais forte ao mais fraco, for a mesma antes e depois da conta, o índice publicado é suficiente.
:::

## Leve isto para a segunda-feira
Da próxima vez que um índice de capital aparecer em um slide, faça estas perguntas:

1. **Data e base.** De que dia é? Vale para o grupo inteiro ou para a empresa que deve o dinheiro?
2. **Camadas.** Quanto é capital principal? Quanto sobra para o adicional depois de completar os mínimos?
3. **De onde veio a mudança.** O índice subiu por lucro, por ação nova, por menos crédito ou por peso menor?
4. **A conta sem peso.** Qual é, e ela conta a mesma história?
5. **Perda não mostrada.** Se precisássemos vender os títulos amanhã, quanto sairia do capital?
6. **O outro lado.** Quanto pode sair em cinco dias, e de quantas pessoas depende?

E escreva a conclusão com o verbo certo. "Cumpre o mínimo" é um fato. "Aguenta uma perda de 30 antes de cortar dividendos" é um cálculo. "Está seguro" é uma opinião, e precisa de um "contra o quê".

**Quando não usar.** Estes índices foram feitos para bancos. Uma fintech de pagamento, uma cooperativa pequena e uma loja que vende fiado têm regras próprias ou nenhuma, e copiar os 8% para lá não protege ninguém. Para decidir se **você** deixa dinheiro em um banco, comece pelo limite do seguro de depósitos, que é uma garantia, e não pelo índice, que é um indício. Esta aula explica regras e estudos. Ela não é aconselhamento financeiro nem jurídico, e decisões de capital de um banco real passam pela área responsável e pelo supervisor.
