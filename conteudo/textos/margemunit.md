# ideia
## "Este cliente dá lucro?" são quatro perguntas
Na primeira passada, a margem da academia foi o que ela paga menos o que custa lavar os quilos dela. A conta escondia uma escolha: que custos entram? Quatro respostas circulam nas reuniões, com o mesmo nome.

::: definicao Quatro margens do mesmo cliente
- **Margem bruta:** preço menos o custo direto do que foi entregue. Boa para comparar produtos.
- **Margem de contribuição:** preço menos tudo o que varia com aquele cliente. Boa para decidir se vale atender mais.
- **Margem depois do custo de servir:** desconta também entregas, pedidos, suporte, devoluções e cobrança. Boa para rever preço e forma de atender.
- **Diferença evitável:** o que a empresa ganharia ou perderia se o cliente saísse. Boa para decidir se ele sai.
:::

Um cliente pode ser positivo em três e negativo na quarta. Discussões longas acabam quando alguém pergunta de qual das quatro o outro está falando.

A última é a mais esquecida e a única que responde "devemos encerrar o contrato?". Ela não usa o custo que o cliente **consome**, e sim o que **deixa de existir** sem ele. A diferença entre os dois é a van que faz a mesma rota de qualquer jeito, já apontada na primeira passada. Adiante, ela inverte uma decisão.

## O custo de servir nasceu de uma briga com a média
Durante boa parte do século passado, as despesas indiretas foram repartidas por uma base única, em geral as horas de trabalho ou o volume. O resultado é uma média espalhada. Robin Cooper e Robert Kaplan popularizaram outra saída, o **custeio por atividades**: primeiro se pergunta que atividades consomem dinheiro, e depois quem as provoca. Morten Holm, em sua tese de doutorado na Escola de Negócios de Copenhague, mostra que a maior parte das análises de lucro por cliente publicadas usa alguma variação dessas duas etapas [@holm2012, p. 33].

A mudança que importa para esta aula é de olhar. Um pedido de 1.000 reais e dez pedidos de 100 trazem a mesma receita. O segundo cliente custa dez separações, dez notas e dez viagens. Custo de servir é o nome desse excedente. Ele não aparece no produto, nem na nota fiscal, e quase nunca na tela de quem vende.

Rakesh Niraj, Mahendra Gupta e Chakravarthi Narasimhan, citados na primeira passada, levaram a ideia ao cliente: o jeito de comprar muda o lucro que ele deixa. A pergunta deixa de ser "quanto ele compra?" e passa a ser "**como** ele compra?".

## Duas tradições, e cada uma esconde o que a outra mostra
A tese de Holm separa duas famílias que raramente conversam. Uma vem da contabilidade e olha para trás: soma receitas e custos de cada cliente em um período encerrado. A outra vem do marketing e olha para a frente: estima o valor futuro de cada um [@holm2012, p. 7].

| | Lucro do período | Valor futuro |
|---|---|---|
| Pergunta | Quanto este cliente deixou? | Quanto ele ainda vai deixar? |
| Força | Usa fatos, pode ser auditado | Enxerga quem está começando |
| Ponto cego | Condena o cliente novo, que ainda custa | Costuma ignorar o custo de servir |
| Onde está no curso | esta aula | [aula:saas] |

O ponto cego da direita é sério. Holm observa que os modelos de valor futuro, em geral, deixam de fora o consumo de capacidade de atendimento. Onde os clientes diferem muito no serviço que pedem, isso faz parecer atraente quem dá trabalho demais [@holm2012, p. 79]. O da esquerda também tem vítimas: em software, um cliente nos primeiros três meses quase sempre aparece no vermelho, porque a implantação foi paga agora e a mensalidade chega depois.

A saída prática é usar as duas, em ordem. Primeiro, o lucro do período mostra **quem** e **por quê**. Depois, o valor futuro diz se vale esperar.

## O que a pesquisa contou
Quantos clientes dão prejuízo? As respostas publicadas variam mais do que os slides admitem.

| Onde | O que se achou | Fonte |
|---|---|---|
| Distribuidora de gás, Rio de Janeiro, 428 clientes | 12,6% com margem de contribuição negativa; 18% dos clientes respondem por 82% do lucro | [@melo2022, p. 64, 78] |
| Revenda de presentes pela internet, Reino Unido, 5.852 contas | 11,4% no prejuízo, em um cenário de custo; de 1,7% a 38,0%, conforme o cenário | [@dandi2026, p. 8, 11] |
| Casos reunidos por Holm | uma cauda de 15% a 40% da base | [@holm2012, p. 33] |

O caso dos 40% é brasileiro: uma indústria de alimentos estudada por Reinaldo Guerreiro e colegas, segundo a tese de Holm. Sirlei Melo, autora do primeiro, trabalhou na PUC-Rio com dados reais multiplicados por um fator, para proteger a empresa. As proporções valem; os reais, não.

A segunda linha merece mais atenção que as outras. O autor tinha as notas fiscais completas e **não tinha os custos**. Aplicou uma tarifa suposta de separação, pedido e devolução. Trocou a tarifa nove vezes. A quantidade de contas no prejuízo foi de 1,7% a 38%. A lista de comportamentos que levam ao prejuízo não mudou em nenhuma das nove: pedidos muito picados e muita devolução [@dandi2026, p. 11-12].

Guarde a lição, porque ela organiza a aula inteira. **O tamanho do prejuízo depende do modelo de custo. A causa dele, muito menos.**

## Vizinhas que não são a mesma coisa
- **Custo por unidade.** Diz quanto custa um quilo, uma aula, um pedido. É a matéria-prima desta aula e tem a sua: [aula:unitario].
- **Repartir custo comum.** Aluguel, segurança, rede. A regra para dividir sem criar briga está em [aula:showback].
- **De quem é o gasto.** Achar a equipe dona de cada recurso é [aula:alocar].
- **Armadilha do percentual.** Projeto com ROI bom pode decidir mal: [aula:roiarmadilha].
- **Aqui:** achar o cliente que cresce e dá prejuízo, entender a causa e escolher o que fazer com ele.

# imagine
## O que o rodízio mostra e o que ele esconde
**Onde acerta.** O preço é um só e o custo tem o tamanho da fome de cada mesa. O caixa positivo da noite convive com a mesa sete no prejuízo.

**Onde engana.** No rodízio, dá para ver quem voltou doze vezes. Em um software, a pessoa que dispara dez mil consultas por hora tem o mesmo nome discreto na lista que a que entra uma vez por semana. Se o sistema não registrar o uso por cliente, a mesa sete não existe em relatório nenhum. E o apetite humano tem limite. O de um programa automático, não.

**O que esconde.** A mesa sete aceitou uma oferta que dizia "à vontade". Ela não enganou ninguém. Quem fez a oferta apostou que as outras mesas comeriam pouco, e recebeu delas mais do que serviu. O rodízio sempre teve quem paga demais. A história costuma ser contada do ponto de vista do dono, em que o problema é quem come. Do ponto de vista da mesa três, que pagou o mesmo e comeu uma fatia, a pergunta seria outra.

# preveja
## A empresa sente o cliente grande e não sente o caro
Peça a alguém da lavanderia que aponte o pior cliente. A resposta costuma ser o que paga menos, o que reclama mais ou o que negociou desconto. Os três sinais são visíveis. Nenhum mede custo.

O estudo da revenda britânica mostra o tamanho do engano. As contas com mais desconto eram, em geral, grandes compradoras, e só 5,1% delas davam prejuízo. As contas com pedidos mais picados pagavam o preço cheio, e entre elas 42,6% davam prejuízo [@dandi2026, p. 9, 12]. Quem julgasse pelo desconto protegeria o cliente errado e apertaria o certo.

A distribuidora de gás repete o padrão por outro caminho. O grupo mais caro de atender recebia três vezes mais visitas do que o mais barato, e custava quatro vezes mais [@melo2022, p. 65]. Ninguém tinha feito nada errado. Os tanques eram pequenos para o consumo, e o caminhão voltava.

::: exemplo Três palpites e o que os derruba
**"O maior cliente é o melhor."** Pode ser. Também é o que tem força para pedir entrega diária, relatório próprio e desconto.

**"Quem paga em dia dá lucro."** Pontualidade é da receita. O prejuízo mora no custo.

**"Se desse prejuízo, alguém já teria percebido."** O custo da academia está espalhado em sabão, energia, van e hora de gente. Nenhuma dessas quatro linhas tem o nome dela.
:::

## Cliente no prejuízo não vai embora sozinho
Existe a esperança de que a cauda se resolva: quem é mal atendido, ou paga pouco, acabaria saindo. Os dados britânicos não confirmam. Na conta bruta, quem deu prejuízo no primeiro ano voltou menos no segundo: 52% contra 66%. Só que essas contas eram menores e compravam menos vezes. Comparadas com contas lucrativas do mesmo tamanho e da mesma frequência, a diferença desapareceu [@dandi2026, p. 10-11]. Quem espera a cauda ir embora pode esperar para sempre.

Faz sentido: se o serviço custa mais do que o preço, o cliente está fazendo um bom negócio. É a última pessoa com motivo para sair.

## Três previsões para testar antes de seguir
1. *Se a academia sair, a sobra do mês sobe 200.* Foi o que a tabela sugeriu. A próxima parte mostra um caso em que ela **cai** 920.
2. *Uma tabela de custos mais detalhada é sempre mais precisa.* Quase sempre, e não sempre. Há um exemplo de bolso e uma simulação sobre isso.
3. *Cobrar por uso resolve.* Resolve a margem. Pode espantar justamente quem sustentava a casa.

# rodar
## A conta que parecia certa e a decisão que ela erra
Olga pensa em encerrar o contrato da academia. A planilha mostra −200, e a sala faz a conta de cabeça: sem ela, sobram 2.400 em vez de 2.200.

Agora abra os 4 reais por quilo. Suponha que 2,40 sejam sabão, água, energia e hora extra, que somem quando os quilos somem. O 1,60 restante é a van: 2.160 por mês, entre motorista, prestação e seguro, divididos por 1.350 quilos. A van passa na pousada e no restaurante de qualquer jeito.

| | Com a academia | Sem a academia |
|---|---|---|
| Mensalidades | 7.600 | 5.000 |
| Sabão, água, energia, hora extra | 3.240 | 1.560 |
| Van | 2.160 | 2.160 |
| Sobra | **2.200** | **1.280** |

A sobra **cai** 920. A academia paga 2.600 e faz desaparecer só 1.680. O cliente que "dava prejuízo de 200" contribui com 920 para pagar a van.

O pior vem depois. Sem ela, os 2.160 se dividem por 650 quilos. O custo por quilo salta de 4,00 para 5,72. A pousada, que tinha margem de 1.400, aparece com 711. O restaurante, com 569. Se alguém repetir a análise no mês seguinte e cortar "o pior", o próximo a cair é um cliente que não mudou nada.

```svg alt="Barras com e sem a academia: a receita cai de 7.600 para 5.000, o custo variável de 3.240 para 1.560, e a van continua do mesmo tamanho; a sobra cai de 2.200 para 1.280" legenda="Compare os blocos amarelos: a van não encolhe quando a academia sai. O verde perde mais do que o azul."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><text x="108" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">com a academia</text><text x="296" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">sem ela</text><rect x="44" y="53.599999999999994" width="60" height="182.4" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="112" y="158.24" width="60" height="77.76" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="112" y="106.4" width="60" height="51.84" rx="5" fill="#332c12" stroke="#facc15" stroke-width="2"/><rect x="232" y="116.0" width="60" height="120.0" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="300" y="198.56" width="60" height="37.44" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="300" y="146.72" width="60" height="51.84" rx="5" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="74" y="150" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">7.600</text><text x="142" y="200" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">3.240</text><text x="142" y="136" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">van</text><text x="262" y="180" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">5.000</text><text x="330" y="222" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">1.560</text><text x="330" y="176" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">van</text><path d="M30.0 236.0L376.0 236.0" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linejoin="round"/><text x="108" y="260" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">sobra 2.200</text><text x="296" y="260" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">sobra 1.280</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.5s" repeatCount="indefinite" path="M124.0 116.0L226.0 122.0L310.0 158.0"/></circle><text x="200" y="288" font-size="15" text-anchor="middle" fill="#a9b7c6">verde: recebe; azul: some junto; amarelo: fica</text></svg>
```

::: teorema Quando cortar piora
Seja $R$ o que o cliente paga e $E$ o custo que deixa de existir se ele sair. Encerrar o contrato melhora o resultado se, e somente se, $R < E$. O custo total atribuído a ele, $T = E + F$, em que $F$ é a parte rateada do custo que continua, não entra na condição.
:::

::: demonstracao
O lucro antes é $L$. Depois da saída, a receita cai $R$ e o custo cai $E$, porque $F$ passa aos outros sem mudar de tamanho. O novo lucro é $L - R + E$. Ele é maior que $L$ exatamente quando $E > R$. O valor de $F$ não aparece.
:::

Um cliente está na **zona do engano** quando $E < R < T$: a planilha diz prejuízo, e a saída dele empobrece a empresa. A academia está ali: 1.680 < 2.600 < 2.800.

Isso não quer dizer que ela esteja bem. Se a lavanderia tivesse fila de clientes esperando vaga, os 700 quilos teriam outro uso, e o custo de mantê-la seria o que se deixa de ganhar com o próximo. A regra tem uma condição escondida: **vale enquanto a capacidade sobra**. E vale por um prazo. Em um ano, a prestação da van acaba, o contrato do motorista pode mudar, e o que era fixo vira evitável. Quanto mais longo o prazo da pergunta, mais custo passa de $F$ para $E$.

::: limite O erro oposto também quebra empresas
Se todo contrato for aceito porque "cobre o custo que varia", ninguém paga a van. A soma dos clientes precisa cobrir tudo. A regra serve para decidir sobre **um** cliente, com os outros no lugar. Usada em todos ao mesmo tempo, ela aprova uma carteira que não se sustenta.
:::

## Quem subsidia quem, com um teste de dois lados
"O restaurante sustenta a academia." A frase da primeira passada tem uma versão exata, criada para serviços públicos. A economia da regulação perguntava se a tarifa de um grupo pagava o serviço de outro, e a referência é um artigo de Gerald Faulhaber, de 1975. Uma parte dessa literatura foi discutida em um texto da comissão de comércio dos Estados Unidos [@grawe1983, p. 3]. A ideia cabe em duas perguntas.

- **Teste de baixo:** o grupo paga pelo menos o custo que ele acrescenta?
- **Teste de cima:** o grupo paga no máximo o que custaria atendê-lo sozinho?

Quem falha no primeiro recebe subsídio. Quem falha no segundo paga subsídio. Entre os dois limites, há muitas divisões aceitáveis, e nenhuma conta escolhe a "verdadeira".

::: teorema Os dois testes são um só
Seja $C(S)$ o custo de atender um conjunto $S$ de clientes e $N$ o conjunto de todos. Se a receita total é igual ao custo total, um grupo $S$ paga menos do que acrescenta se, e somente se, os demais pagam mais do que custariam sozinhos.
:::

::: demonstracao
O custo acrescentado por $S$ é $C(N) - C(N \setminus S)$. Suponha $R(S) < C(N) - C(N \setminus S)$. Como $R(S) + R(N \setminus S) = C(N)$, segue que $C(N) - R(N \setminus S) < C(N) - C(N \setminus S)$, e portanto $R(N \setminus S) > C(N \setminus S)$. Todos os passos valem na volta.
:::

Aplique à lavanderia. A academia acrescenta 1.680 e paga 2.600: passa no teste de baixo. Pousada e restaurante, sozinhos, custariam 1.560 + 2.160 = 3.720 e pagam 5.000. Falham no teste de cima? A receita total é 7.600 e o custo é 5.400, então a hipótese do teorema não vale: há lucro. O que se pode afirmar é menos dramático do que "eles sustentam a academia". Os três contribuem para a van. A pousada e o restaurante contribuem **mais**.

A versão honesta da frase muda a conversa com o cliente. "Você nos dá prejuízo" é falso e ofende. "O seu preço por quilo está abaixo do que os outros pagam, e a diferença cresce quando você cresce" é verdadeiro e se negocia.

## O cliente novo no vermelho, e quanto tempo esperar
Nem todo negativo é problema. Imagine que a Água Clara conquiste um hospital. No primeiro mês, gasta 3.000 com carrinhos, etiquetas e treinamento. A mensalidade deixa 500 de margem. Na folha do mês, o hospital aparece com −2.500 e lidera a lista de piores clientes.

A folha está certa e a leitura está errada. Os 3.000 compram uma relação, e voltam em seis meses se nada mudar. A academia está no caso contrário: não há investimento nenhum para recuperar, e o buraco cresce com o tempo.

| | Hospital | Academia |
|---|---|---|
| Margem neste mês | −2.500 | −200 |
| Margem do próximo mês, se nada mudar | +500 | −200 ou pior |
| O tempo ajuda? | sim | não |
| Pergunta certa | ele fica mais de seis meses? | quem paga o próximo quilo? |

O conserto da folha é separar em duas colunas o que se paga **uma vez** e o que se paga **todo mês**. Sem essa separação, a lista de piores clientes será, em boa parte, a lista de clientes novos. O tempo de volta, com as saídas no meio do caminho, está em [aula:saas].

## A curva da baleia
Ordene os clientes do mais lucrativo ao menos lucrativo e some. A linha sobe depressa, passa de 100%, forma um dorso e desce até 100% no fim. O ponto mais alto é o que a empresa ganharia só com os clientes de margem positiva. A descida é o que ela devolve.

O programa usa uma carteira inventada de dez clientes da Água Clara. O custo tem duas causas: quilos e viagens da van.

```python rodar
# nome: (mensalidade, quilos, viagens da van)
carteira = {
    "Pousada": (3000, 400, 8),
    "Restaurante": (2000, 250, 8),
    "Academia": (2600, 700, 12),
    "Hotel": (6200, 900, 12),
    "Clínica": (1000, 120, 20),
    "Salão": (700, 60, 8),
    "Escola": (900, 110, 4),
    "Buffet": (1800, 380, 4),
    "Teatro": (800, 40, 2),
    "Pensão": (900, 230, 8),
}


def margens(por_quilo, por_viagem):
    lista = [(p - q * por_quilo - v * por_viagem, nome) for nome, (p, q, v) in carteira.items()]
    return sorted(lista, reverse=True)


def curva(por_quilo, por_viagem):
    lista = margens(por_quilo, por_viagem)
    total = sum(m for m, _ in lista)
    soma = 0
    for m, nome in lista:
        soma += m
        print(f"{nome:12}{m:7,.0f}{soma / total:8.0%}")


curva(por_quilo=3, por_viagem=37)
for q, v in ((4, 0), (3, 37), (2.5, 56)):
    ruins = [n for m, n in margens(q, v) if m < 0]
    print(f"{q} por quilo e {v} por viagem:", ", ".join(ruins))
```

As primeiras dez linhas são a baleia. O dorso chega a 103%, e os dois últimos clientes trazem a soma de volta. É uma baleia magra, parecida com a da revenda britânica, que subiu a 101% [@dandi2026, p. 8]. As curvas que aparecem em apresentações, com 150% a 300%, vêm de fabricantes que dão muito suporte sob medida a cada cliente, segundo o mesmo artigo.

```svg alt="Curva da soma do lucro de dez clientes: começa em 43% com o hotel, chega a 103% no oitavo e volta a 100% no décimo" legenda="Leia da esquerda para a direita. A subida mostra de quem a casa depende. A pequena descida no fim é o prejuízo."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><path d="M56.0 20.0L56.0 226.0L384.0 226.0" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linejoin="round"/><path d="M56.0 51.0L376.0 51.0" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linejoin="round" stroke-dasharray="5 5"/><path d="M56.0 226.0L87.5 151.2L119.0 114.4L150.5 91.0L182.0 76.2L213.5 63.6L245.0 53.3L276.5 47.8L308.0 46.4" fill="none" stroke="#34d399" stroke-width="4" stroke-linejoin="round"/><path d="M308.0 46.4L339.5 48.6L371.0 51.0" fill="none" stroke="#fb8b8b" stroke-width="4" stroke-linejoin="round"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M56.0 226.0L87.5 151.2L119.0 114.4L150.5 91.0L182.0 76.2L213.5 63.6L245.0 53.3L276.5 47.8L308.0 46.4L339.5 48.6L371.0 51.0"/></circle><circle cx="88" cy="151" r="7" fill="#facc15"/><text x="101.5" y="173.18186905428092" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">o hotel, sozinho: 43%</text><text x="50" y="56.0" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><text x="50" y="231" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="308.0" y="34.44627867935088" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">103%</text><text x="372" y="81.0" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">dois devolvem</text><text x="213.5" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">dez clientes, do melhor ao pior</text></svg>
```

O começo da curva merece tanta atenção quanto o fim. O hotel, sozinho, responde por 43% da sobra. Se ele sair, a lavanderia perde 3.056 por mês, trinta vezes o que perde com a clínica. E o hotel sabe disso, ou vai descobrir na próxima renovação. Uma reunião inteira sobre os dois clientes do fim da lista, que somam −186, é uma reunião que deixou de falar do hotel. **A curva da baleia é, antes de tudo, um mapa de dependência.**

As últimas três linhas são o experimento. As três tarifas repartem quase o mesmo dinheiro, perto de 12.770 por mês, e apontam clientes diferentes. Quando tudo vai para os quilos, a culpada é a academia. Quando a van ganha peso, a academia volta ao azul e aparece a clínica, que manda pouca roupa vinte vezes por mês. A pensão está no prejuízo nas três.

**É assim que se lê uma lista de clientes ruins.** Quem aparece em todos os modelos razoáveis merece uma conversa. Quem entra e sai conforme a tarifa merece, antes, uma medida melhor.

## Com preço fixo, quem usa pouco sai primeiro
O cinema ilimitado por mensalidade ajuda a ver outro mecanismo. O caso é inventado, e a próxima parte traz um de verdade. Cem pessoas pagam 10 por mês. Cada ingresso custa 9 para a empresa e vale 15 para quem vai. Trinta pessoas vão menos de uma vez por mês; dez vão seis vezes. A empresa descobre o prejuízo e sobe o preço para o custo médio. Quem acha que não compensa sai.

```python rodar
def quem_fica(preco, visitas, valor_da_visita=15):
    return [v for v in visitas if v * valor_da_visita >= preco]


visitas = [0.7] * 30 + [1] * 25 + [2] * 20 + [3] * 15 + [6] * 10
custo_do_ingresso = 9
preco = 10.0
for rodada in range(1, 5):
    visitas = quem_fica(preco, visitas)
    custo = custo_do_ingresso * sum(visitas) / len(visitas)
    print(f"mensalidade {preco:5.2f}: ficam {len(visitas):3}, custo médio {custo:5.2f}")
    preco = custo
```

O custo médio era 17,19. A empresa cobrou isso, e o custo médio subiu para 29. As 55 pessoas que saíram eram as que davam lucro: usavam pouco. As 45 que ficaram usam muito. **A média foi calculada sobre um grupo que a própria média desmanchou.**

A economia chama isso de seleção adversa, e ela aparece em seguros, em planos de saúde e em qualquer "à vontade". A lição para quem define preço: o custo médio de hoje não é o custo médio depois do reajuste. Antes de subir, pergunte quem vai achar caro. Se for quem usa pouco, o reajuste piora o problema que veio resolver.

# linhas
## Linha 1: "4 por quilo" é uma suposição com margem de erro
A primeira linha da folha é a que mais pesa e a que menos se discute. De onde veio o 4? Se veio do total do mês dividido pelos quilos, ele carrega a ociosidade do mês, os erros de lavagem e o conserto da máquina. Mude o 4 e a lista de culpados muda.

Pergunte primeiro quanto ele pode errar sem trocar o sinal da margem. O **custo de virada** de um cliente é o preço dividido pelas unidades.

$$ c^* = \frac{\text{preço}}{\text{unidades}} \qquad\qquad \text{folga} = \frac{c^*}{c} - 1 $$

| Cliente | Preço | Quilos | Custo de virada | Folga diante de 4,00 |
|---|---|---|---|---|
| Pousada | 3.000 | 400 | 7,50 | +88% |
| Restaurante | 2.000 | 250 | 8,00 | +100% |
| Academia | 2.600 | 700 | 3,71 | −7% |

O veredito sobre a pousada resiste a quase qualquer erro. O da academia depende de o 4 estar certo por 7%. Se o custo verdadeiro for 3,70, ela empata. **Antes de chamar o cliente para uma conversa dura, meça o custo dele melhor do que os outros.** É mais barato que refazer a tabela inteira.

A folga serve também para ordenar o trabalho. Clientes com folga acima de 50%, para cima ou para baixo, não precisam de custo mais fino. Os que ficam a menos de 15% da virada, sim.

Há um valor para essa medida, e ele cabe em um guardanapo. Suponha que você dê 60% de chance ao custo de 4,00 e 40% ao de 3,50, em que a academia deixaria 150. Medir custa um dia de trabalho, digamos 400 reais. Se a decisão for a mesma nos dois casos, propor a franquia, a medida não vale nada: economize os 400. Se a decisão mudar, por exemplo entre encerrar e manter, ela pode valer meses de margem. **Só meça melhor o que pode mudar o que você vai fazer.** A conta completa desse tipo de escolha está em [aula:roiarmadilha].

## O custo por unidade não é uma reta
Escrever "4 por quilo" sugere que cada quilo custa igual ao anterior. Dentro de uma faixa, é uma boa aproximação. Fora dela, há degraus. Suponha que as máquinas da Água Clara deem conta de 1.500 quilos por mês. Hoje são 1.350. Os 200 quilos da segunda sala da academia levam o total a 1.550.

| Total de quilos | O que acontece | Custo dos próximos quilos |
|---|---|---|
| até 1.500 | cabe no que existe | 2,40 cada um |
| de 1.501 a 1.550 | turno extra ou máquina alugada, 900 por mês | 2,40 e mais 900 |

Os últimos 50 quilos custam 1.020, ou 20,40 cada um. De quem é esse custo? Da academia, que chegou por último, ou de todos, que ocupam os 1.500 primeiros? As duas respostas somam certo. A ordem de chegada é um acidente, e culpar o último é a regra mais intuitiva e a mais frágil: se o restaurante tivesse crescido um mês depois, seria ele.

Para a decisão, a pergunta não é de culpa. É: *este pedido novo, com o degrau dentro, se paga?* A 6 por quilo excedente, os 200 quilos trazem 1.200 e custam 480 mais 900. Não se pagam, por 180. A proposta de 6 por quilo da primeira passada, que parecia folgada, deixa de ser quando a casa enche. **Antes de assinar preço por excedente, pergunte à operação onde fica o próximo degrau.**

## Tempo, em vez de entrevista
Como chegar a um custo melhor sem parar a lavanderia? O custeio por atividades clássico perguntava às pessoas que parte do dia gastavam em cada tarefa. As respostas somavam 100%, porque ninguém escreve "20% do tempo, nada". A ociosidade sumia dentro das taxas.

Robert Kaplan e Steven Anderson propuseram em 2004 uma versão com duas perguntas: quanto custa um minuto de capacidade e quantos minutos cada coisa leva [@kaplan2005]. No exemplo deles, um atendimento custa 560 mil dólares por trimestre e tem 28 pessoas. O tempo prático, cerca de 80% do teórico, dá 700 mil minutos. Cada minuto custa 0,80. Um pedido leva 8 minutos, uma dúvida 44, uma análise de crédito 50. Os clientes do período usaram 578.600 minutos, ou 83%. **Só 83% do gasto vai para eles.** O resto fica à vista, com o nome de capacidade ociosa.

Aplicada à Água Clara, a ideia evita uma injustiça. Se a máquina está parada um terço do mês, isso não é culpa de quem mandou roupa. Dividir o gasto inteiro pelos quilos que apareceram faz o custo por quilo subir justamente quando o movimento cai, e a tabela passa a mandar embora os clientes que restaram. É a espiral da parte anterior, com outra porta de entrada.

::: experimento Meia hora com um cronômetro
Escolha uma tarefa que se repete no atendimento. Meça dez casos de um cliente que parece caro e dez de um que parece normal. Anote também o que ninguém pediu: mensagem fora de hora, reenvio, correção. Multiplique pelos encargos de uma hora de trabalho. Com dez casos, a média é imprecisa. Em geral, já dá para saber se a diferença é de 10% ou de dez vezes. Meça a tarefa, e não a pessoa: o cuidado está em [aula:metricaspessoas].
:::

## Mais detalhe quase sempre melhora, e às vezes piora
É tentador concluir que cada refinamento da tabela aproxima da verdade. Eva Labro e Mario Vanhoucke testaram isso em simulação de sistemas de custeio em duas etapas. Melhorar uma parte costuma melhorar o todo. Há exceções: quando dois erros se compensavam, consertar um deles deixa o outro sozinho [@labro2007].

Um caso inventado mostra o mecanismo. A lavanderia subestima o sabão da academia em 300 e superestima a van dela em 300. O total está certo por sorte. Alguém corrige só o sabão. O custo da academia passa a estar errado em 300, e a tabela "ficou mais precisa".

O mesmo estudo traz duas orientações que se usam no dia seguinte. A segunda etapa, a que liga atividades a clientes, pesa mais no erro final que a primeira: gaste o esforço em contar pedidos, viagens e chamados, e não em repartir o aluguel. E os erros típicos têm forma: poucos itens grandes ficam caros demais no papel, e muitos pequenos ficam um pouco baratos demais [@labro2007]. O estudo fala de produtos. A leitura para clientes é da aula: **desconfie quando a tabela condena o maior e absolve todos os pequenos.**

## Linhas 2 e 3: a média alta e o cliente pequeno
A pousada e o restaurante não mudaram. Estão na folha como termo de comparação, e mostram duas coisas.

A primeira é que a margem em reais e a margem em porcentagem discordam. A pousada deixa 1.400, ou 47% do que paga. O restaurante deixa 1.000, ou 50%. Quem ordena por porcentagem põe o menor cliente no topo. Quem ordena por reais põe a pousada. Nenhuma das duas ordens diz qual dos dois merece a próxima hora de atenção. Se o que falta é tempo de máquina, a ordem certa é margem **por quilo**: 3,50 na pousada, 4,00 no restaurante. O recurso escasso escolhe o denominador. O raciocínio completo é o de [aula:restricao].

A segunda é que o cliente pequeno costuma ser condenado por um custo que é por **pedido**, e não por unidade. Na revenda britânica, com 12 libras por pedido, 1,50 por linha separada e 35% de margem bruta, um pedido só paga a própria papelada acima de 34 libras, e um pedido de vinte linhas precisa de 120 [@dandi2026, p. 13]. A conta geral cabe em uma linha:

$$ \text{pedido mínimo} = \frac{\text{custo por pedido} + \text{custo por linha} \times \text{linhas}}{\text{margem bruta}} $$

Confira: $(12 + 1{,}5 \times 20) \div 0{,}35 = 120$. Ela responde a uma pergunta que muita empresa resolve com exclusão: atender pequenos dá prejuízo? Dá, se cada um puder pedir de qualquer jeito. Com pedido mínimo, entrega semanal ou autosserviço, o mesmo cliente pequeno passa para o azul.

## Linha 4: dois números no tempo valem mais que dez números hoje
A academia tinha margem de 600 há um ano. Quem olhasse só aquele mês a chamaria de saudável. A linha que avisava era a do uso crescendo sob preço parado.

Dá para transformar o aviso em conta: com o ritmo dos últimos meses, em quanto tempo cada contrato empata?

```sql rodar
create table uso (
  mes integer, cliente text, quilos integer);
insert into uso values
  (1, 'Pousada', 400), (1, 'Academia', 500), (1, 'Pensão', 150),
  (2, 'Pousada', 410), (2, 'Academia', 560), (2, 'Pensão', 152),
  (3, 'Pousada', 395), (3, 'Academia', 610), (3, 'Pensão', 149);
create table contrato (cliente text, mensalidade integer);
insert into contrato values
  ('Pousada', 3000), ('Academia', 2600), ('Pensão', 580);
with mensal as (
  select cliente, max(mensalidade) as mensalidade,
    arg_max(quilos, mes) as quilos_hoje,
    regr_slope(quilos, mes) as quilos_por_mes
  from uso join contrato using (cliente) group by cliente)
select cliente,
  mensalidade - 4 * quilos_hoje as margem_hoje,
  round(quilos_por_mes, 1) as cresce_por_mes,
  case when quilos_por_mes >= 5 then
    ceil((mensalidade / 4.0 - quilos_hoje) / quilos_por_mes)
  end as meses_ate_o_empate
from mensal order by margem_hoje;
```

A pensão já está no vermelho, por pouco e sem crescer: reajuste simples na renovação. A pousada está longe. A academia ainda é **positiva** e, no ritmo atual, cruza a linha em um mês. Uma tela que ordena por margem de hoje põe a pensão no topo da lista de problemas. Uma que ordena por meses até o empate põe a academia, enquanto ainda dá para conversar sem prejuízo na mesa.

Três meses de dados são poucos para uma reta. A conta é um alarme, e não uma previsão. Ela só calcula o prazo quando o uso cresce pelo menos 5 quilos por mês, para que um sobe e desce qualquer não vire data marcada.

## Uma queda de 800, em três pedaços
"Trabalhamos mais e sobrou menos" pede uma decomposição. A sobra é a soma, cliente a cliente, de preço menos custo. Ela só pode cair por três motivos: preço, quantidade ou custo da unidade. Mude um de cada vez.

| O que mudou | Conta | Efeito na sobra |
|---|---|---|
| Quilos da academia | 200 × (0 − 4) | −800 |
| Preços | iguais | 0 |
| Custo por quilo | igual | 0 |

O zero dentro do parêntese é a receita do quilo a mais. É ali que mora o problema, e nenhuma tabela de margem por cliente o mostra: ela dá o resultado, e não o preço **do próximo quilo**.

Suponha agora que, no mesmo período, a energia tivesse levado o custo de 4,00 para 4,40. A sobra teria caído mais 540, que são 1.350 quilos vezes 0,40. Sem separar os pedaços, a lavanderia culparia a academia por 1.340, e a conversa com Wagner começaria com um número que ele derruba em dois minutos. **Leve à mesa só a parte que é do cliente.** Se a ordem das trocas muda o resultado, como acontece quando preço e quantidade mudam juntos, escolha uma ordem, escreva e mantenha.

## O contrato é quem decide quem paga pelo próximo quilo
A primeira passada comparou três propostas para Wagner. Elas são três respostas a uma pergunta de seguro: quando o uso varia, quem fica com o risco?

| Contrato | Quem paga o próximo quilo | O que incentiva | Quem não gosta |
|---|---|---|---|
| Mensalidade fixa | a lavanderia | usar mais | quem atende |
| Tudo por quilo | a cliente | usar menos, prever melhor | quem precisa de orçamento fechado |
| Franquia com excedente | a cliente, depois do limite | ficar perto do limite | quem passa dele sem saber |
| Fixo com faixa e data de revisão | dividido | conversar | quem esquece a data |

A preferência das pessoas não segue a conta. Anja Lambrecht e Bernd Skiera analisaram 10.882 clientes de um provedor de internet europeu e duas pesquisas de opinião. Muita gente prefere a mensalidade fixa mesmo quando pagaria menos por uso. As razões: segurança contra surpresa, o incômodo de ver o taxímetro correndo e a crença de que vai usar mais do que usa. E essa preferência não aumentou de modo significativo as saídas. A preferência oposta, por uso quando o fixo seria mais barato, aumentou [@lambrecht2006, p. 212, 214].

Isso explica por que o preço fixo sobrevive e por que ele é perigoso. Ele vende tranquilidade, e tranquilidade tem valor: parte da mensalidade é prêmio de seguro. Aviv Nevo, John Turner e Jonathan Williams mediram o que acontece quando há franquia. Com cerca de 55 mil assinantes de banda larga na América do Norte, estimaram, em uma versão de 2013, que a cobrança pelo excedente reduz o tráfego em 11%, com o resto do plano igual, e que o conteúdo cortado valia pouco para as pessoas. O provedor ganha, e as assinantes perdem um pouco. Quando se deixa o provedor reajustar os planos ilimitados, a conclusão muda: as assinantes ficam melhor com a cobrança por uso [@nevo2013, p. 4-5]. O resultado depende do que se mantém parado na comparação, como quase tudo em preço.

Uma medida desse estudo ajuda a calibrar a intuição. O uso médio foi de 40 gigabytes por mês. O mediano, 20. Quem estava no 1% do topo passava de 253 [@nevo2013, p. 8]. Uso é assim: poucos usam muito. Um preço único, nesse mundo, é um subsídio de muitos para poucos, e fica invisível até o custo do uso crescer.

## Em software, a margem por cliente é uma decisão de arquitetura
Em uma lavanderia, os sacos têm o nome da academia. Em um sistema em que todos os clientes dividem o mesmo banco e os mesmos servidores, a fatura da nuvem chega com um número só. A documentação da AWS para esse tipo de sistema começa pela mesma pergunta: como medir o consumo de cada cliente? E avisa que as etiquetas de custo, usadas em outros casos, deixam de funcionar quando o recurso é dividido [@awssaas].

Ela oferece uma escada, e o primeiro degrau é modesto:

1. **Contar chamadas por cliente** na porta de entrada. Aproxima, e às vezes é suficiente.
2. **Medir dentro de cada serviço** o que pesa: tempo de processamento, linhas lidas, bytes guardados.
3. **Juntar** com a fatura e com o preço do contrato.

Traz também um critério para parar: se um serviço é 1% da conta, medir o consumo dele por cliente vale pouco [@awssaas].

A VTEX, plataforma de comércio eletrônico nascida no Brasil, descreveu em público como fez, em um texto escrito com a própria AWS. São mais de 3.400 clientes na mesma infraestrutura. O projeto mede tráfego, armazenamento, processamento e vitrine de cada lojista. Uma medida combinada de volume e demora das chamadas representa o uso. O custo da nuvem e o preço de contrato entram na mesma base, e sai uma nota de saúde da margem por cliente, com alertas quando um limite é ultrapassado [@vtex2024]. O texto não informa quantos clientes estavam no prejuízo, nem quanto custou medir. Quem conta é a empresa e a fornecedora dela, e as duas ganham com uma boa história.

O que decidir no desenho, antes do primeiro cliente:

- **Todo pedido carrega quem é o cliente**, do começo ao fim, inclusive nas tarefas de fundo e nas filas. É o que mais dói acrescentar depois.
- **O registro de uso não derruba o serviço.** Se a medição falhar, o cliente continua atendido, e a falha fica anotada.
- **Uso de cobrança e uso de análise são registros diferentes.** O primeiro precisa resistir a uma contestação. O segundo pode ser amostra.
- **O custo não aparece com pessoa dentro.** Mostre a empresa cliente. Quem, dentro dela, usa muito é outro assunto e outra base legal: [aula:lgpd].
- **Limite técnico combinado com o contrato.** Um teto que o contrato não menciona é a história da próxima parte.

## O custo que ninguém anota: a atenção das pessoas
Sabão tem nota fiscal. Bento, não. Na conta dos 4 reais por quilo, a van está inteira, e falta o que Bento faz nela: esperar quinze minutos na recepção da academia porque ninguém separou os sacos, voltar porque esqueceram dois, atender o telefone no domingo. São custos de servir de verdade, e a folha não os tem porque ninguém os registra.

O efeito mais comum é o contrário do que se imagina. O cliente difícil não aparece caro. Aparece caro **atender todo mundo**, porque a hora perdida entra na média. E quem trabalha com ele se cansa primeiro. Quando a pessoa sai, a empresa perde o conhecimento e continua sem saber qual cliente a cansou.

Dá para captar sem vigiar ninguém. Uma vez por trimestre, pergunte à equipe inteira, por escrito: "quais três clientes tomam mais tempo do que deveriam, e fazendo o quê?". A pergunta fala do cliente e da tarefa, e não de quanto cada pessoa produziu. As respostas costumam apontar conserto barato: um horário combinado, um saco com etiqueta, um contato certo do outro lado. Use isso como pista para medir, e não como medida. A memória exagera o caso da semana passada.

## O indicador que junta margem e direção
Para uma reunião, quatro colunas dão conta. A primeira passada usou três delas.

| Cliente | Margem hoje | Meses até o empate | Folga do custo | O que fazer |
|---|---|---|---|---|
| Pensão | −16 | já passou, parada | −3% | reajuste na renovação |
| Academia | +160 | 1 | +7% | conversar já, com proposta de franquia |
| Pousada | +1.420 | sem prazo | +90% | nada; agradecer |

A coluna da folga diz se o diagnóstico é firme. A dos meses diz se há pressa. As duas juntas evitam os dois erros opostos: brigar por 16 reais e descobrir tarde os 200.

# quebre
## O "ilimitado" que passou a sabotar quem usava
Repartir o custo por igual, como na primeira passada, esconde o cliente caro. O que acontece quando a empresa o encontra tarde demais?

Em agosto de 2017, a MoviePass, dos Estados Unidos, relançou a assinatura de cinema com filmes ilimitados por 9,95 dólares ao mês. O anúncio falava em um filme novo por dia. No começo de 2018 eram cerca de 3,2 milhões de assinantes. A empresa pagava os ingressos. Entre setembro de 2017 e abril de 2018, a controladora informou um déficit médio de caixa de 21,7 milhões de dólares **por mês** [@ftc2021, itens 9-10].

A aritmética é a da mesa sete. Com um ingresso de 9 dólares, valor suposto pela aula, a segunda ida ao cinema no mês já dá prejuízo. Cada assinante novo e animado piorava a conta.

O que veio depois está em uma acusação da comissão federal de comércio. Segundo ela, a empresa não mudou o contrato. Atacou o uso:

- Invalidou as senhas dos 75 mil assinantes que mais iam ao cinema, alegando atividade suspeita. A troca de senha falhava com frequência [@ftc2021, itens 12-14].
- Exigiu foto do ingresso de cerca de 450 mil pessoas, os 20% que mais usavam, dizendo que tinham sido sorteadas [@ftc2021, itens 19-20].
- Criou limites secretos de gasto para grupos de quem via mais de três filmes por mês. Quando o grupo batia no teto, ninguém dele conseguia ingresso, às vezes já na porta do cinema [@ftc2021, itens 25-29].

O caso terminou em acordo, em 2021. Uma acusação aceita em acordo não é uma sentença depois de um julgamento, e é assim que se deve ler esta lista.

```svg alt="Barras do custo de 1, 2, 4 e 8 idas ao cinema, de 9 a 72, e a linha da mensalidade de 9,95: só a primeira barra fica antes dela" legenda="A linha tracejada é o que a pessoa paga. Tudo à direita dela é prejuízo. O preço do ingresso, 9, é suposição da aula."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="14" y="71" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">1 ida</text><rect x="86" y="52" width="36.9" height="26" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="130.9" y="71" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">9</text><text x="14" y="115" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">2 idas</text><rect x="86" y="96" width="73.8" height="26" rx="5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="167.8" y="115" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">18</text><text x="14" y="159" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">4 idas</text><rect x="86" y="140" width="147.6" height="26" rx="5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="241.6" y="159" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">36</text><text x="14" y="203" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">8 idas</text><rect x="86" y="184" width="295.2" height="26" rx="5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="371.2" y="203" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">72</text><path d="M126.8 36.0L126.8 226.0" fill="none" stroke="#facc15" stroke-width="3" stroke-linejoin="round" stroke-dasharray="6 5"/><text x="132.795" y="30" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">mensalidade: 9,95</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M126.8 40.0L126.8 222.0"/></circle><text x="200" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">custo dos ingressos no mês, a 9 cada um</text></svg>
```

Repare no que falhou. A empresa **sabia** quem dava prejuízo, com precisão de lista. A análise de margem por cliente funcionou. O que não existia era uma saída honesta: o preço tinha sido prometido, e o contrato dizia "ilimitado". Medir o cliente caro sem ter o que oferecer a ele cria uma tentação.

**A pergunta para o seu contrato:** se amanhã um cliente multiplicar o uso por dez, o que o texto permite fazer, dito em voz alta para ele?

## O mesmo problema, resolvido em público
Oito anos depois, a cena se repetiu com outra matéria-prima. O GitHub vendia o Copilot, assistente de programação com inteligência artificial, por mensalidade com uma cota de pedidos. Em abril de 2026, anunciou que o modelo não se sustentava: uma pergunta rápida e uma sessão autônoma de horas podiam custar o mesmo ao usuário. A empresa disse que vinha absorvendo boa parte do aumento do custo e que, a partir de 1º de junho, todos os planos passariam a créditos consumidos conforme o uso, sem mudar o preço de entrada [@github2026].

É a academia oferecendo toalha. O produto mudou, o uso por pessoa explodiu, e o preço continuava falando de outra coisa.

Compare os dois casos em quatro linhas:

| | MoviePass, segundo a acusação | GitHub |
|---|---|---|
| Avisou antes? | Não; alegou fraude e sorteio | Sim, cerca de um mês, com prévia da conta |
| Mudou o quê? | O acesso de quem usava | A regra de preço, para todos |
| Quem descobre o limite? | A pessoa, na porta do cinema | A pessoa, na tela de consumo |
| O que perdeu? | A confiança de quem mais gostava do serviço | O texto não diz; quem conta é a própria empresa |

O segundo caminho também tem custo. Quem construiu o trabalho em cima do preço antigo paga mais, e o aviso não muda isso. A diferença é que a pessoa pode decidir.

## Mil cartas de demissão
Em julho de 2007, a operadora Sprint, com 53 milhões de clientes, mandou cartas a pouco mais de mil deles encerrando o contrato. O motivo: ligavam demais para o atendimento. Segundo a empresa, de 40 a 50 vezes a média, juntos perto de 40 mil chamadas por mês, muitas sobre assuntos que ela considerava resolvidos. A porta-voz defendeu a decisão e não quis dizer a partir de quantas ligações alguém seria cortado [@nbc2007].

Faça a conta pelo lado da empresa. Mil contas em 53 milhões são 0,002% da base. Mesmo que cada uma custasse cem dólares por mês, o total seria pequeno para uma empresa daquele tamanho. O que ela comprou foi uma manchete nacional sobre "demitir clientes".

Faça pelo outro lado. Quem liga quarenta vezes sobre o mesmo assunto pode ser abusivo. Pode também estar com um problema que ninguém resolveu, e a carta trocou o diagnóstico pelo desligamento. O cliente mais caro do suporte é, às vezes, o melhor testador do produto. **Antes de medir quanto ele custa, leia dez chamados dele.**

O experimento de Haenlein e Kaplan, citado na primeira passada, mostra por que isso transborda: quem soube que a empresa dispensava clientes ficou mais inclinado a sair ou reclamar. É intenção declarada em um questionário, com 385 pessoas. Vale como alerta, e não como tamanho do estrago.

## Duas teorias que discordam sobre dispensar
::: debate Encerrar contratos com clientes caros aumenta o lucro?
**Pode aumentar, e até mais do que parece.** Jiwoong Shin, K. Sudhir e Dae-Hee Yoon montaram um modelo com um monopólio em dois períodos e clientes caros e baratos de atender. Quando a diferença de custo é grande, compensa dispensar parte dos caros, inclusive alguns que ainda davam lucro. O preço baseado no custo de cada um ajuda, mas clientes atentos adiam compras para não serem marcados como caros [@shin2012].

**Pode destruir uma defesa.** Upender Subramanian, Jagmohan Raju e John Zhang puseram um concorrente no modelo. O rival não sabe quem é caro. Se a sua base tem clientes caros misturados, atacá-la é arriscado, e ele ataca menos. Quem dispensa os caros deixa uma base limpa e atraente para ser roubada. Um cliente que dá prejuízo pode valer mais do que um lucrativo [@subramanian2014].

**Onde cada um tem razão.** A hipótese decide. Sem concorrente à espreita, vale o primeiro. Com um rival que compra listas e oferece desconto a todos, vale o segundo. São modelos, e não medidas. A pergunta que eles deixam para a sua reunião é concreta: *se tirarmos estes clientes, o que o concorrente enxerga quando olha para nós?*
:::

As duas teorias deixam espaço para a mesma prudência. Entre atender como hoje e encerrar existem degraus: cobrar pelo serviço que custa, oferecer um jeito mais barato de ser atendido, combinar um pedido mínimo, mudar a frequência. A ordem que esta aula recomenda é a da lavanderia: primeiro o contrato, depois o modo de servir, por último a porta.

## Quando cobrar igual é a decisão certa
Depois de tantos casos, parece que preço único é ingenuidade. Não é. Ele tem quatro defesas, e convém ouvi-las antes de medir cada quilo.

**Medir custa.** Balança, registro, conferência, contestação. Se a diferença entre os clientes é pequena, a cobrança por uso gasta em burocracia o que recupera em margem.

**A regra simples vende.** Quem compra entende em dez segundos quanto vai pagar. Uma tabela com sete variáveis exige que alguém do outro lado a defenda perante a própria chefia.

**Medir expõe.** Cobrar por uso obriga a guardar o que cada cliente faz, com data e hora. Uma biblioteca digital que cobra por página lida precisa saber o que cada pessoa leu. Às vezes o melhor motivo para o preço fixo é não querer saber.

**Dividir pode ser o propósito.** Uma cooperativa em que todos pagam igual e alguns usam mais pode estar fazendo exatamente o que combinou.

O teste para saber de que lado você está usa dois números que já apareceram. Quanto o uso varia entre os clientes? E quanto do custo segue o uso? Se os dois são altos, o preço único é uma aposta. Se um deles é baixo, pode ser a melhor escolha da casa. A academia só virou problema porque os dois subiram, e o contrato ficou igual.

## Quem vende é pago para não ver
O cliente que cresce e dá prejuízo raramente entra pela porta errada. Alguém o trouxe, comemorou e recebeu por isso. Se a comissão sai da receita, trazer a academia com 700 quilos a preço de 500 é um ótimo negócio **para quem vende**. O custo cai no orçamento de outra pessoa, que não estava na reunião.

O caso mais citado do custeio por tempo tem essa forma. Na Klein Steel, de Nova York, em que Kaplan e Anderson o aplicaram, segundo a dissertação de Melo, 25% dos clientes não davam lucro, e a equipe de vendas tinha passado anos se esforçando para aumentar o negócio com alguns deles [@melo2022, p. 21]. Ninguém agiu de má-fé. O sistema pagava por aquilo.

Trocar a comissão de receita para margem parece o conserto, e abre outra porta. A margem depende da tabela de custos, e quem vende passa a disputar a tabela em vez do cliente. Três cuidados reduzem o problema: usar na comissão só os custos que a pessoa consegue influenciar, como desconto, frequência de entrega e pedido mínimo; congelar a tabela por um ano; e mostrar o número do cliente **antes** da assinatura, e não no pagamento. O comportamento que uma medida provoca é o assunto de [aula:goodhart].

## Agradar o cliente grande com presente
Se o cliente grande deixa margem, faz sentido investir nele? Sander van Triest e colegas seguiram mais de 4.500 clientes de uma empresa de serviços de higiene por quatro anos. Cerca de um quarto recebia equipamento de graça, que custava em média 20% do que compravam. O presente ajudou a **manter** clientes grandes e aumentou o lucro com eles. Nos pequenos, não teve efeito: não os transformou em grandes [@vantriest2008, p. 125-126].

O achado corta uma justificativa comum. "Vamos dar mais um pouco, porque ele vai crescer" é a frase que acompanha a maioria dos descontos a clientes pequenos. Nesse caso, não cresceram. O estudo é de uma empresa, de um país, e a escolha de quem recebia não foi sorteada.

## Analisar faz bem à empresa? A melhor resposta é tímida
Se medir o lucro por cliente é tão útil, empresas que medem deveriam ir melhor. Holm perguntou a 1.545 das maiores empresas da Dinamarca e da Suécia. Responderam 17%. Encontrou associação positiva entre usar esses modelos e o resultado financeiro. A associação era mais fraca nas empresas centradas em produto e **diminuía com o tempo** [@holm2012, p. 7-8].

Leia com três cuidados. Quem responde uma pesquisa longa sobre medir clientes já é diferente de quem não responde. Empresa que vai bem tem gente e dinheiro para medir. E o efeito que some com os anos admite leituras opostas: a novidade cansou, ou os concorrentes copiaram.

Do lado da prática, Ralf Seifert e Richard Markoff ouviram executivos de cadeia de suprimentos e ouviram a mesma queixa. O custo de servir é intuitivo, e quase ninguém consegue mantê-lo funcionando. Os dados moram em sistemas separados. As áreas discordam sobre o que é custo. E o projeto morre quando sai a pessoa que acreditava nele [@seifert2018]. A solução técnica costuma ser a parte menor.

## A chave que faltava entre dois sistemas
Um mestrado da PUC-Rio registra a versão mais comum desse tropeço, em uma das maiores empresas do país. Lilian Miranda desenhou, em 2013, um modelo de custo para servir na logística da Petrobras. Mapeou atividades, escolheu a causa de cada custo e montou um protótipo. Na hora de juntar os dados de operação com os de finanças, faltavam campos em comum entre os documentos dos vários sistemas. Até a entrega do trabalho, não foi possível avaliar os resultados [@miranda2013, p. 87-88].

É raro uma dissertação contar isso com tanta clareza, e é a parte mais útil para quem desenha sistemas. O método estava pronto. A chave que ligaria a viagem à nota fiscal não existia, porque ninguém tinha precisado dela antes. Incluir a identificação do cliente em cada registro de operação custa pouco no dia em que o sistema nasce. Dez anos depois, vira projeto.

## Quando a margem por cliente vira exclusão
Troque "cliente" por "paciente" e releia a aula. A pessoa mais cara de atender é a mais doente. A que mais liga é a que não enxerga a tela. A que mora longe consome mais viagem. **O custo de servir mede uma relação entre a pessoa e o jeito como o serviço foi feito.** Um aplicativo que não funciona com leitor de tela transforma um cliente comum em um cliente caro, e a planilha põe a culpa nele.

A sociologia tem um nome para o que acontece quando muitas empresas fazem a mesma lista. Marion Fourcade e Kieran Healy estudaram o mercado de crédito dos Estados Unidos e mostraram que classificar e precificar pessoas por risco abriu a porta para quem estava fora e, ao mesmo tempo, criou degraus novos entre os que entraram. As notas saíram do crédito para o seguro, o aluguel e o emprego. As vantagens e as desvantagens se acumulam [@fourcade2013, p. 559]. Uma lavanderia que cobra mais de uma academia não muda a vida de ninguém. Dez setores que cobram mais da mesma pessoa, cada um com a sua razão contábil, mudam.

O mesmo artigo traz o avesso da lista de clientes ruins. No crédito rápido de curto prazo, o resultado das empresas muitas vezes depende de quem renova a dívida sem parar [@fourcade2013, p. 566]. O cliente **mais lucrativo** pode ser o que está em pior situação. Por isso, vale rodar a análise nos dois sentidos: pergunte também *quem está no topo da curva porque não entendeu o que assinou?*

A lei brasileira tira algumas dessas decisões da planilha. Os textos foram lidos em 28 de dezembro de 2026.

- **Planos de saúde individuais.** A operadora não pode suspender nem encerrar o contrato por conta própria, salvo fraude ou falta de pagamento acima do prazo da lei, e em nenhuma hipótese durante a internação do titular. Ninguém pode ser impedido de entrar em razão da idade ou por ter deficiência [@lei9656, arts. 13, 14].
- **Consumo em geral.** É abusivo recusar a venda a quem se dispõe a pagar à vista, e elevar preço sem justa causa [@cdc, art. 39, IX, X]. É nula a cláusula que deixa a empresa cancelar sozinha sem dar o mesmo direito ao consumidor [@cdc, art. 51, XI].
- **Conta bancária.** Há um pacote de serviços essenciais que o banco não pode cobrar de pessoas físicas, com cartão de débito, até quatro saques, duas transferências internas e dois extratos por mês [@cmn3919, art. 2º]. É razoável supor que parte dessas contas custe mais do que rende. A regra decidiu que elas existem mesmo assim.

Contratos entre empresas, como o da lavanderia, têm mais liberdade. A fronteira é assunto para o jurídico, e esta aula não o substitui.

Repare no que as três regras têm em comum. O legislador fez, com outro vocabulário, o teste de dois lados. Decidiu que um grupo pode pagar menos do que custa, e que os outros cobrem a diferença. Subsídio cruzado, nesses casos, é o objetivo. Uma análise que o apresenta como defeito errou a pergunta.

::: limite O que esta aula não sustenta
Não encontramos, nesta busca, um estudo com sorteio que tenha dispensado clientes de verdade e medido o lucro depois. O que existe são modelos, um experimento de intenção e casos contados pela imprensa. Quem afirmar que "cortar os 20% piores aumenta o lucro" está vendendo uma dedução, e a primeira conta desta aula mostrou como ela pode falhar.
:::

## Quando não fazer esta análise
- **Menos de dez clientes.** Converse com todos. A tabela não dirá nada que a conversa não diga.
- **Custo variável quase zero e capacidade sobrando.** Quase todo cliente que paga alguma coisa ajuda. O problema é vender mais.
- **Sem poder de mudar preço, contrato ou atendimento.** Medir e não agir ensina a equipe a tratar mal quem aparece em vermelho.
- **Primeiros meses de uma relação.** Use o tempo de volta do grupo, em [aula:saas], e não a margem do mês.

# agora
## A folha de um cliente, preenchida
Uma por cliente que levantou suspeita, e não uma por cliente da base. O exemplo é a academia.

| Campo | Preenchido |
|---|---|
| Cliente e período | Academia, dezembro de 2026, comparada a dezembro de 2025 |
| O que paga, e por quê | 2.600 fixos; o contrato não fala de quilos |
| O que causa o custo | 700 quilos, eram 500; toalha para quem treina |
| Custo que ele consome | 2.800, a 4,00 por quilo |
| Custo que some se ele sair | 1.680; a van continua |
| Margem e diferença evitável | −200 e +920 |
| Folga do custo | 7%: medir de novo antes da conversa |
| Direção | +200 quilos em um ano; segunda sala prevista, cerca de 900 |
| O que ele não sabe | que o peso importa |
| Proposta | franquia de 500 quilos, com excedente; revisão em seis meses |
| Se ele recusar | aceitar um preço de passagem com data, enquanto a van tiver espaço |
| O que faria mudar de ideia | um cliente novo querendo os mesmos 700 quilos |

A linha "o que ele não sabe" costuma resolver metade do caso. Muita gente muda o uso quando descobre que ele pesa.

## Uma conversa que não começa pelo prejuízo
O diálogo é inventado. Olga liga para Wagner depois de preencher a folha.

- **Olga:** "Wagner, no ano passado vocês mandavam uns 500 quilos por mês. Agora são 700. O que mudou por aí?"
- **Wagner:** "A toalha. Começamos a oferecer para quem treina. Está fazendo sucesso."
- **Olga:** "Fico contente. O nosso contrato foi feito para os 500 e não fala de peso. Erro nosso. Cada quilo a mais tem um custo que hoje ninguém está pagando."
- **Wagner:** "Isso é um aumento?"
- **Olga:** "É uma regra que falta. Até 500 quilos, nada muda. Acima, um valor por quilo. Se a toalha diminuir, a conta volta ao que era."
- **Wagner:** "E quando eu abrir a segunda sala?"
- **Olga:** "Você já sabe quanto vai custar, antes de abrir. E eu sei se preciso de outra máquina."

O que Olga **não** disse: "você nos dá prejuízo". A frase é falsa, como a parte da van mostrou, e transforma um problema de contrato em acusação. O que ela disse tem três partes que servem para qualquer cliente: um fato que os dois podem conferir, a responsabilidade por não ter escrito a regra, e um ganho para o outro lado, que é a previsibilidade.

## Quatro semanas para a primeira versão
Um roteiro que cabe em uma empresa pequena, com uma pessoa em tempo parcial. Os prazos são sugestão da aula.

**Semana 1: escolher a causa.** Liste os cinco maiores gastos que variam. Para cada um, escreva o que o faz subir: quilo, pedido, viagem, chamado, chamada de sistema. Fique com as **duas** causas que explicam a maior parte. Três já complicam sem ensinar muito.

**Semana 2: contar por cliente.** Junte seis meses dessas duas quantidades, cliente a cliente. É aqui que se descobre que o dado não existe. Se não existir, comece a registrar hoje e use uma amostra de duas semanas.

**Semana 3: calcular de dois jeitos.** Monte a tabela com duas tarifas de custo diferentes e defensáveis. Marque quem fica no vermelho nas duas. Separe o que some com a saída do cliente do que continua. Mostre a quem atende e pergunte o que parece errado.

**Semana 4: escolher um.** Um cliente, e não cinco. O que tem menos meses até o empate, e não o mais negativo. Preencha a folha, ensaie a conversa e ligue.

No fim do mês, a empresa terá um contrato melhor e uma tabela imperfeita. É o resultado certo. Um projeto que promete a tabela perfeita antes da primeira conversa costuma terminar sem nenhuma das duas.

## Cinco perguntas para a segunda-feira
1. Qual unidade faz o nosso custo subir, e nós a registramos por cliente?
2. Qual cliente mais cresceu em uso nos últimos seis meses, e o preço dele cresceu junto?
3. Dos clientes em vermelho, quantos continuam em vermelho se só contarmos o que some com a saída deles?
4. Quem foi pago por trazer cada um deles, e com que medida?
5. O que o nosso contrato diz sobre dez vezes mais uso?

## Exercícios, do aquecimento à qualificação

::: exercicio 1. A gráfica e os três clientes
Uma gráfica cobra 0,30 por folha. O papel e a tinta custam 0,12. Cada pedido custa 15 para preparar. A escola faz 2 pedidos de 1.000 folhas por mês; o advogado, 40 pedidos de 30 folhas; a igreja, 4 pedidos de 250. Ache a margem de cada um e o pedido mínimo para não perder dinheiro.
:::

::: solucao
Escola: 2.000 × 0,18 − 2 × 15 = 330. Advogado: 1.200 × 0,18 − 40 × 15 = 216 − 600 = −384. Igreja: 1.000 × 0,18 − 4 × 15 = 120. O pedido mínimo é 15 ÷ 0,18 = 83,3, ou 84 folhas.

O advogado imprime mais que a igreja e é o único no prejuízo. O problema é o jeito de pedir: com um pedido por semana, seriam cerca de 4 preparos, e a margem iria a 216 − 60 = 156.
:::

::: exercicio 2. Cortar ou não?
Uma academia de dança tem quatro turmas. A da manhã rende 900 por mês. O professor dela custa 600. O aluguel da sala, 2.400, é dividido por quatro. Alguém propõe fechá-la porque "perde 300". Calcule o efeito. O que mudaria a resposta?
:::

::: solucao
A turma paga 900 e evita 600 se fechar. Fechar piora o resultado em 300. O aluguel passa a ser dividido por três, 800 para cada, e outra turma pode aparecer no vermelho. Mudariam a resposta: alguém disposto a alugar o horário por mais de 300; a possibilidade de devolver a sala; ou o professor assumir uma turma mais cheia no mesmo horário.
:::

::: exercicio 3. O sinal da margem
Um cliente paga 1.200 e usa 260 unidades. O custo por unidade foi estimado em 4,50, com erro de 10% para cada lado. Você pode afirmar que ele dá lucro?
:::

::: solucao
Não. O custo de virada é 1.200 ÷ 260 = 4,62. A faixa do custo vai de 4,05 a 4,95. A margem vai de +147 a −87. A folga é de 2,6%, menor que o erro. Meça melhor ou diga "perto de zero". Decidir o reajuste desse cliente com base no sinal é jogar uma moeda.
:::

::: exercicio 4. Prove que a divisão igual não cria nem destrói lucro
Mostre que, repartindo o custo total $C$ em partes iguais ou por qualquer regra que some $C$, a soma das margens não muda. Depois explique por que isso torna o erro difícil de perceber.
:::

::: solucao
Seja $R_i$ a receita do cliente $i$ e $x_i$ o custo atribuído, com $\sum x_i = C$. Então $\sum (R_i - x_i) = \sum R_i - C$, que não depende dos $x_i$. Se um cliente recebe custo a menos, outros recebem a mais na mesma soma.

A conferência que todo mundo faz, "a soma bate com o balanço?", passa sempre. Ela testa a soma e não a divisão. Um teste que pega o erro compara duas regras e olha **quem muda de sinal**.
:::

::: exercicio 5. A curva que não passa de 100%
Uma empresa mostra a curva da baleia e ela nunca passa de 100%. O que se conclui? E se ela sobe a 400%?
:::

::: solucao
Nenhum cliente tem margem negativa naquele modelo de custo. Pode ser verdade, ou o modelo espalha o custo por igual e esconde a cauda.

Quatrocentos por cento quer dizer que os clientes no azul ganham quatro vezes o lucro final, e os demais devolvem três quartos disso. Antes de comemorar o "potencial", olhe o denominador: se o lucro total é quase zero, qualquer carteira produz porcentagens enormes. Uma empresa com lucro de 1 e perdas de 3 mostra 400% com três reais em jogo. Mostre reais ao lado da porcentagem.
:::

## Um caso com mais de uma resposta defensável

::: exercicio 6. A Lousa, caso de qualificação
Caso fictício. A Lousa vende uma plataforma de aulas para escolas por 1.000 reais ao mês, com uso livre. Um assistente que corrige redações com inteligência artificial entrou no plano em março. A diretoria quer saber o que fazer com "os clientes que dão prejuízo". Você recebe:

- **Finanças:** 400 escolas. Custo fixo da plataforma, 220 mil por mês. Cada redação corrigida custa 0,50. Em novembro foram 300 mil redações.
- **Dados:** 40 escolas fizeram 210 mil das 300 mil redações. As outras 360 fizeram 90 mil. Doze das 40 são redes públicas de municípios pequenos.
- **Vendas:** "As 40 são as nossas referências. Trouxeram metade dos clientes novos do ano."
- **Produto:** um modelo mais barato corrige a 0,20, com nota pior em textos de quem está começando a escrever.
- **Jurídico:** os contratos dizem "correção ilimitada" e vencem ao longo de 2027.

Faça as contas, diga o que falta medir e recomende.
:::

::: solucao
**As contas.** Receita: 400 mil. Redações: 150 mil. Sobra: 400 − 220 − 150 = 30 mil. As 40 usam 5.250 redações cada, 2.625 reais, e pagam 1.000: pela conta que varia, −1.625 cada, −65 mil juntas. As 360 usam 250 cada, 125 reais: +875 cada, +315 mil. Aqui a diferença evitável também é negativa, porque a redação some com a escola. É o caso oposto ao da academia.

**O que a repartição por igual diria.** Custo de 370 mil ÷ 400 = 925 por escola. Todas com margem de 75. O relatório atual pode ser esse.

**O que falta medir.** A direção: 210 mil é o topo ou o começo? Quantas das 360 estão a caminho? O empate é de 2.000 redações por mês. Quantas escolas vieram **de fato** por indicação das 40, com nome e data? Quanto a nota piora com o modelo barato, e para quem?

**Conflitos.** Vendas atribui às 40 um valor que a tabela não vê e que ninguém provou. O modelo barato resolveria 63 mil de custo só nas 40 e piora justamente a correção de quem mais precisa. O contrato promete ilimitado: limitar em segredo é repetir a MoviePass.

**Recomendações defensáveis.**

- *A. Franquia nas renovações.* 2.000 redações incluídas e preço por excedente acima do custo. Aviso já, com painel de uso. Até lá, a empresa paga o que prometeu: até 65 mil por mês, caindo conforme os contratos vencem.
- *B. Plano separado para quem usa muito,* com o assistente como serviço à parte, e desconto declarado para as doze redes públicas, aprovado pela diretoria como subsídio, com valor e prazo.
- *C. Escolha da escola entre os dois modelos,* com a diferença de qualidade explicada, e o mais barato só para rascunhos.

**Critérios de correção (10 pontos).** Separa custo que varia de custo fixo (1). Calcula −1.625 e o empate em 2.000 (2). Mostra que a divisão igual esconde o problema (1). Percebe que, ao contrário da academia, a saída melhora o caixa, e não conclui daí que se deve expulsar (1). Trata a indicação como hipótese a verificar (1). Respeita o contrato vigente (1). Diz quem perde com o modelo barato (1). Se subsidia as redes públicas, diz quanto e até quando (1). Recomenda com data e condição de revisão (1). Dispensar as 40 sem falar de contrato, reputação e concorrente perde a metade dos pontos.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Mostrar o uso ao cliente, sem mudar o preço, reduz o consumo dos que dão prejuízo?

**Método.** Uma empresa de software com preço fixo sorteia metade dos clientes para receber, por três meses, um resumo mensal do próprio uso, comparado ao de clientes parecidos. A outra metade não recebe nada. Comparar uso, chamados e renovação.

**Dado.** Registro de uso por cliente nos seis meses anteriores, para ajustar a comparação ao ponto de partida de cada um.

**Ameaças.** Poucos clientes concentram o uso, e o acaso pode pôr os maiores no mesmo grupo: sorteie dentro de faixas de uso. O resumo pode ter efeito contrário em quem usa pouco e descobre que está pagando demais: meça os dois lados. E três meses não mostram se o efeito dura.

**Ética.** Diga no contrato ou em aviso que o uso é medido. Compare empresas, e não pessoas.

# lembrar
## O que está em disputa agora
::: debate Cobrar por uso é mais justo?
**Sim:** cada um paga o que provoca, e quem usa pouco deixa de sustentar quem usa muito. O próprio GitHub apresentou a mudança como alinhamento entre preço e uso, e como forma de precisar barrar menos quem usa muito [@github2026].

**Não tão depressa:** a preferência pelo preço fixo é real e estável, e parte dela é seguro contra surpresa [@lambrecht2006, p. 212]. O taxímetro também inibe usos que valem a pena e que ninguém sabe justificar de antemão, como uma professora que experimenta.

**Onde cada um tem razão.** Depende de quem consegue prever e controlar o uso. Uma empresa com equipe de finanças lida bem com a variação. Uma escola com verba anual fechada, não. A franquia com aviso é um meio-termo antigo que continua sendo uma boa primeira proposta. A síntese é da aula.
:::

::: debate O número por cliente deve ficar visível para todos na empresa?
**A favor:** quem atende e quem vende decide melhor sabendo. **Contra:** o rótulo de "cliente ruim" vaza para o tom de voz, e o atendimento piora para quem já está mal servido. Não encontramos estudo que meça esse vazamento. Uma saída prudente é mostrar a causa, "este cliente pede entrega diária", e guardar a margem para quem pode mudar o contrato.
:::

## Problemas em aberto, e como investigar
::: aberto O que acontece com o lucro depois que os clientes são dispensados?
A literatura tem modelos que discordam [@shin2012; @subramanian2014]. Falta observar. **Dado:** empresas que encerraram grupos de contratos em uma data, com a base antes e depois. **Método:** comparar o lucro e as saídas dos clientes que **ficaram** com os de uma empresa parecida que não fez isso. **Ameaça:** ninguém dispensa clientes em um momento qualquer. Quase sempre há uma crise junto.
:::

::: aberto Quanto a lista de clientes no prejuízo depende de quem a calculou?
No estudo britânico, a cauda foi de 1,7% a 38% só com a tarifa de custo [@dandi2026, p. 11]. **Pergunta:** duas equipes, com os mesmos dados e sem combinar, apontam os mesmos clientes? **Método:** entregar a mesma base a várias equipes de controladoria e medir a concordância entre as listas. **Dado:** a base britânica é pública, com licença aberta. **Ameaça:** equipes treinadas na mesma escola concordam por hábito.
:::

::: aberto O uso que custa caro é o que cria valor?
Com inteligência artificial, cada uso tem custo visível de novo. O cliente que mais gasta pode ser o que mais recomenda, ou um programa em laço que ninguém desligou. **Método:** separar uso humano de uso automático e seguir renovação e indicação por um ano. **Ameaça:** a própria separação muda quando a empresa começa a cobrar.
:::

## O que faria esta aula mudar de ideia
- Um experimento em que dispensar clientes caros, escolhidos por sorteio dentro da lista, aumentasse o lucro sem aumentar as saídas dos outros. A ordem "contrato, modo de servir, porta" perderia força.
- Dados mostrando que listas feitas por modelos de custo diferentes coincidem quase sempre. A preocupação com a tarifa seria exagero.
- Evidência de que clientes no vermelho migram sozinhos para o azul com o tempo. Esperar voltaria a ser uma estratégia.

## O que levar
**Quatro margens, quatro perguntas.** Antes de discutir, diga qual. Para encerrar um contrato, só serve a diferença evitável.

**O prejuízo mora no jeito de usar.** Pedido picado, visita demais, uso sem preço. Quase sempre dá para mudar o jeito antes de mudar o cliente.

**O preço do próximo quilo é a linha que faltava.** Se ele é zero e o custo não é, crescer é o problema.

**Quem aparece em vermelho não fez nada de errado.** Aceitou uma oferta. O conserto começa por quem a escreveu.
