# ideia
## Uma identidade que não pode falhar e, por isso, não explica sozinha
A primeira passada mostrou que ROE é ROA vezes alavancagem. Essa frase nunca erra, e convém entender por quê antes de confiar nela.

::: definicao As três razões
Seja $L$ o lucro líquido de um período, $\bar A$ a média dos ativos e $\bar E$ a média do patrimônio líquido no mesmo período. Então $\text{ROA} = L/\bar A$, $\text{ROE} = L/\bar E$ e a alavancagem é $\lambda = \bar A/\bar E$.
:::

$$ \text{ROE} = \frac{L}{\bar E} = \frac{L}{\bar A} \times \frac{\bar A}{\bar E} = \text{ROA} \times \lambda $$

O termo $\bar A$ aparece em cima e embaixo e some. É uma **identidade contábil**: vale por construção, em qualquer banco, em qualquer ano, bem ou mal administrado. Uma identidade separa o número em partes. Ela não diz qual parte causou a outra, nem se uma delas pode mudar sem mexer nas demais.

Essa ressalva tem consequência prática. A primeira passada trocou 40 milhões de patrimônio por dívida e manteve o lucro em 15, avisando que ignorava os juros. No mundo real, a troca mexe no lucro, porque dívida nova paga juros. A decomposição da folha continua correta depois da troca. O que ela não faz é prever o novo ROA.

## Há dois ROAs, e a alavanca age sobre o que vem antes dos juros
O ROA da folha usa o lucro **depois** de pagar os juros aos depositantes. Ele já carrega um pedaço da escolha de financiamento. Para ver a alavanca funcionando, é preciso o rendimento dos ativos **antes** dos juros. Anat Admati, Peter DeMarzo, Martin Hellwig e Paul Pfleiderer escrevem a relação assim [@admati2010, p. 10]:

$$ \text{ROE} = r_A + \frac{D}{E}\,(r_A - r_D) $$

Aqui $r_A$ é o que os ativos rendem antes dos juros, $r_D$ é o custo da dívida depois do imposto, $D$ é a dívida e $E$ é o patrimônio. A fórmula diz algo que a multiplicação escondia: a dívida só ajuda a dona enquanto os ativos rendem **mais** do que a dívida custa. Se $r_A$ cair abaixo de $r_D$, o mesmo $D/E$ que ajudava passa a empurrar o ROE para baixo.

::: demonstracao De onde sai a fórmula
O lucro é o que os ativos rendem menos os juros: $L = r_A A - r_D D$. Como $A = D + E$, temos $L = r_A E + r_A D - r_D D = r_A E + D\,(r_A - r_D)$. Dividindo tudo por $E$, chega-se à expressão acima.
:::

Os dois elementos do título da aula se encontram nessa linha. O **custo de captação** é o $r_D$. O ROE depende dele com um peso de $D/E$, que em um banco costuma ser perto de dez ou mais. Um décimo de ponto no custo do dinheiro, com $D/E = 9$, move o ROE em nove décimos de ponto.

## A decomposição nasceu em uma fábrica de explosivos
A ideia de quebrar um retorno em partes que se multiplicam vem da indústria. Dale Flesher e Gary Previts atribuem a Donaldson Brown, funcionário da DuPont, a forma ampliada do retorno sobre o investimento, em 1914. O uso se espalhou pela General Motors, pela Ford e pelos cursos de administração, e virou uma medida nacional de desempenho nos Estados Unidos nos anos 1950 [@flesher2013].

Repare no que foi feito para uma fábrica e aplicado a um banco. Na fábrica, a dívida é um jeito de pagar a máquina. No banco, a dívida é também o produto: a conta-corrente que a cliente usa é, vista de dentro, dinheiro emprestado por ela. Mudar a alavancagem de uma fábrica é decisão de tesouraria. Mudar a de um banco muda quantas contas, depósitos e pagamentos ele oferece. A divisão em partes sobreviveu à viagem; a leitura precisa ser outra.

## Os bancos adotaram o ROE tarde, e há três explicações rivais
Quem trabalha em banco costuma achar que o ROE sempre foi a medida da casa. George Pennacchi e João Santos foram aos relatórios anuais e encontraram outra história. Os três grandes bancos americanos que eles leram falavam de lucro por ação, como qualquer indústria, e só passaram a destacar o ROE no fim dos anos 1970 [@pennacchi2018, p. 3-5]. Christophe Moussu recupera uma carta de fevereiro de 1979 em que o Bankers Trust explica a um supervisor que o recurso escasso é o patrimônio, e não os ativos, e que por isso prefere comparar negócios pelo retorno sobre o patrimônio [@moussu2018art, p. 3].

Por que a troca aconteceu? Três grupos olham os mesmos fatos e contam histórias diferentes.

| Quem | Por que os bancos gostam do ROE | O que isso implica |
|---|---|---|
| Pennacchi e Santos [@pennacchi2018, p. 1-3] | A concorrência reduziu o valor de ser banco. A resposta racional foi usar menos capital, e nessa situação o ROE fica mais bonito que o lucro por ação | Ninguém precisa estar enganado: a medida foi escolhida porque favorece a foto |
| Begenau e Stafford [@begenau2016, p. 3-4] | O mercado avalia bancos pelo ROE sem descontar a alavancagem, e isso premia quem se endivida | Há um erro coletivo de preço, e ele tem custo |
| Haldane [@haldane2011, p. 4, 9] | Quem manda é o acionista, que ganha com o risco e tem a perda limitada; o ROE é a medida desse interesse | O problema é de poder e de contrato, e trocar a planilha não resolve |

As três explicações não se excluem. Elas pedem remédios distintos: preço correto do seguro de depósitos, investidores mais atentos ou outra regra de remuneração e controle. Quem propõe "vamos parar de olhar o ROE" deveria dizer qual das três está combatendo.

## O "dono" da fórmula é uma figura jurídica, e a lei não manda servir só a ele
A letra $E$ no denominador diz de quem é o retorno: de quem tem ações. Num banco com alavancagem de 10, esse grupo põe um décimo do dinheiro e escolhe quem dirige. Haldane compara isso a uma falha geológica na governança dos bancos. Ele lembra que nem sempre foi assim. Até a segunda metade do século XIX, boa parte dos bancos britânicos tinha responsabilidade ilimitada: se o banco quebrasse, o acionista respondia com a própria casa. Na quebra do City of Glasgow Bank, em 1878, nenhum depositante perdeu dinheiro, e cerca de 80% dos acionistas foram à falência [@haldane2011, p. 2-3].

A responsabilidade limitada mudou a conta. O ganho do acionista continuou sem teto e a perda passou a ter um: o valor das ações. Nessa posição, um negócio mais arriscado pode valer mais para o dono sem valer mais para o banco. O ROE mede o lado do ganho.

A lei brasileira das sociedades por ações manda o administrador perseguir os fins e o interesse da companhia, respeitando o bem público e a função social da empresa [@lei6404, art. 154]. O texto não diz como pesar uma coisa contra a outra, e juristas discutem o alcance dele. Para esta aula, importa o que ele **não** diz: em lugar nenhum a lei pede que se maximize o retorno sobre o patrimônio. A meta de ROE é escolha de um conselho, e escolhas podem ser discutidas.

## Seis vizinhos que respondem a outras perguntas
O ROE divide espaço com medidas parecidas no nome e diferentes na pergunta.

| Medida | Conta | Pergunta que responde | O que continua escondido |
|---|---|---|---|
| ROA | lucro ÷ ativos médios | Quanto rende cada real aplicado? | Se os ativos são arriscados |
| ROE | lucro ÷ patrimônio médio | Quanto rendeu o dinheiro registrado de quem é dono? | Alavancagem e risco |
| ROTE | lucro ÷ patrimônio sem ágio e intangíveis | E sem contar o que foi pago a mais em compras de empresas? | O preço dessas compras |
| Retorno sobre ativos ponderados | lucro ÷ ativos ponderados pelo risco | Quanto rende cada unidade de risco, segundo a regra? | O risco que a regra não vê |
| Custo do capital próprio, $K_e$ | estimado, não medido | Quanto quem investe exige para correr este risco? | A própria estimativa é incerta |
| Lucro residual | $(\text{ROE} - K_e) \times E$ | Sobrou algo depois de pagar o risco? | Depende do $K_e$ escolhido |

O **lucro residual** merece atenção. Admati e colegas lembram que ele, ao contrário do ROE, considera a escala e o risco do que foi investido, e que uma simples mudança na estrutura de financiamento não o altera, no caso ideal [@admati2010, p. 12]. O **ágio**, ou *goodwill*, é a diferença entre o preço pago por uma empresa e o valor dos bens identificados dela. Ele volta na parte sobre o que dá errado, porque sozinho pode cortar um ROE pela metade.

## Custo de captação são quatro custos com o mesmo nome
Na primeira passada, Dario trocou a média simples pela média ponderada. A palavra "custo" ainda guarda quatro sentidos, e reuniões inteiras se perdem porque cada pessoa usa um.

::: definicao Quatro custos do dinheiro
**Médio de juros:** juros pagos no período divididos pelo saldo médio das fontes. Olha para trás.
**Marginal:** quanto custa o próximo real captado. Olha para a frente.
**Completo:** juros mais o gasto para manter as contas, menos as tarifas que elas pagam, dividido pelo saldo.
**De oportunidade:** quanto o banco ganharia colocando esse dinheiro na melhor aplicação de mesmo prazo e risco.
:::

Os quatro respondem a decisões diferentes. O médio explica o resultado do ano. O marginal diz se vale a pena fazer o próximo empréstimo. O completo compara canais e fontes. O de oportunidade diz se uma agência que só capta depósitos cria valor. A parte com as contas mostra os quatro no Banco Alameda, com quatro resultados diferentes: 4,9%, 14%, 7,4% e o que o mercado pagar.

Uma fronteira com as aulas vizinhas: a diferença entre o que o banco cobra e o que paga, e como ela chega ao resultado, é assunto de [aula:bancomargem]. Quanto capital a regra exige está em [aula:bancocapital]. O risco de a fonte ir embora em 30 dias está em [aula:liquidez]. Aqui interessa o **preço** da fonte e o que ele faz com o retorno de quem é dono.

# imagine
## O que os dois carros mostram e o que eles escondem
**Onde a analogia acerta.** Yara e Noemi têm o mesmo carro e o mesmo movimento. A diferença entre elas está só no financiamento. É o jeito mais limpo de ver que o retorno da dona mistura negócio e dívida.

**Onde engana.** A dívida de Noemi tem parcela, prazo e contrato. Boa parte da dívida de um banco pode ser pedida de volta hoje, pelo celular. Noemi quebra quando fica sem lucro por tempo suficiente. Um banco pode ter lucro e quebrar em dois dias, se quem emprestou desistir ao mesmo tempo.

**O que esconde.** Se Noemi não pagar, quem perde é o credor dela, que sabia do risco e cobrou por ele. No banco, parte dos credores tem um fundo garantidor e, por isso, não cobra pelo risco. A alavanca de Noemi encarece quando cresce. A de um banco pode ficar barata demais, e alguém fora da mesa segura a diferença.

# preveja
## Três previsões que quase todo mundo erra
A pergunta da primeira passada, sobre a perda de 3% dos ativos, costuma receber "3%" como resposta. A intuição segue o tamanho do choque e esquece o tamanho da base. A regra geral cabe em uma linha: uma perda de $x$ por cento dos ativos consome $x \times \lambda$ por cento do patrimônio, antes dos impostos. Com $\lambda = 20$, uma perda de 5% consome tudo.

Existem outras previsões erradas, com pesquisa por trás. Três delas cabem em frases que se ouvem toda semana.

**"Mais capital encarece o banco, porque o dono exige mais que o depositante."** A frase soma duas verdades e tira uma conclusão falsa. Capital próprio exige retorno maior que dívida. Mas o retorno exigido não é fixo: ele cai quando a alavancagem cai, porque o risco de cada real do dono diminui. Admati e colegas mostram isso com números redondos. Com 10% de patrimônio, os donos exigem 15% e a dívida custa 5%; o custo total é 6%. Com 20% de patrimônio, o risco do dono cai pela metade, ele passa a exigir 10%, e o custo total continua em 6% [@admati2010, p. 12-13]. O resultado é o teorema de Modigliani e Miller, de 1958, e depende de não haver imposto nem garantia pública. A próxima parte testa quanto dele sobra na vida real.

**"ROE alto é sinal de banco bem administrado."** Juliane Begenau e Erik Stafford olharam bancos americanos de capital aberto antes da crise de 2008. O valor de mercado acompanhava o ROE de perto, com $R^2$ de 0,69. Quando os autores separaram as partes, o preço quase não respondia ao rendimento dos ativos e respondia muito à alavancagem [@begenau2016, p. 23]. Quem investia via um número alto e pagava por ele, sem perguntar de onde vinha. O texto é uma versão preliminar, e a leitura de que o mercado erra é dos autores.

**"Dinheiro parado na conta-corrente sai de graça."** Ele não paga juros e custa caro para ser atraído. Itamar Drechsler, Alexi Savov e Philipp Schnabl calculam que os gastos de operação explicam uma queda de 2 a 3 pontos percentuais entre a margem de juros e o retorno sobre os ativos dos bancos americanos [@drechsler2019, p. 4]. Agência, aplicativo, segurança e atendimento são o preço de ter uma fonte que não reclama da taxa.

::: exemplo A mesma pessoa erra nos dois sentidos
Um gerente recusa um empréstimo a 8% porque "o dinheiro custa 14%", a taxa do último título emitido. No mesmo dia, aprova outro a 9% porque "nosso custo é 4,9%", a média. As duas frases usam números verdadeiros. Falta combinar, antes da reunião, qual custo vale para qual decisão. O caso é fictício.
:::

## Uma previsão que vale fazer antes de abrir qualquer relatório
Escreva três números antes de olhar: em que faixa você espera o ROE, qual alavancagem imagina e qual fração da captação não paga juros. Depois compare. O exercício custa dois minutos e protege contra a leitura que se ajusta ao que encontra. Se o ROE vier mais alto do que você previa, a primeira hipótese a testar é a alavancagem. A segunda é um ganho que não se repete. "O banco melhorou" é a terceira.

## Um ROE de 11,6% pode ser prejuízo disfarçado
Falta a previsão errada mais comum em país de juro alto: ler o ROE sem perguntar quanto rendia o dinheiro parado. O sistema bancário brasileiro teve ROE de 11,6% em 2016 e de 13,8% em 2017 [@bcb2018reb, p. 81]. O próprio Banco Central pôs ao lado do retorno do crédito uma aplicação simulada em renda fixa, com o rendimento da taxa básica e o imposto descontado [@bcb2018reb, p. 83]. A comparação ensina o que o número isolado esconde. Um retorno de dois dígitos, em ano de taxa básica também de dois dígitos, paga pouco pelo risco de ser dono de um banco.

O mesmo cuidado vale entre países. Um ROE de 8% onde o título público rende 1% paga um prêmio de sete pontos. Um de 15% onde ele rende 13% paga dois. O relatório situou o Brasil em posição **intermediária** entre os pares internacionais naquele ano [@bcb2018reb, p. 82]. Manchetes sobre "os bancos mais lucrativos do mundo" costumam somar três coisas: a taxa básica, a inflação e o prêmio por risco. Só a terceira diz algo sobre o banco.

# rodar
## O comitê viu um ponto; o risco está na inclinação
O folheto trouxe um ROE por banco. Um banco, porém, não tem um ROE: tem um para cada ano que pode acontecer. A fórmula com $r_A$ e $r_D$ desenha todos de uma vez, e o desenho é uma reta. A alavancagem é a inclinação.

O programa abaixo repete o exemplo numérico de Admati e colegas, com dívida a 5% e sem imposto [@admati2010, p. 10-11]. Mude o custo da dívida e veja onde as colunas se encontram.

```python rodar
juro = 5.0
print("ativos rendem   10% próprio   20% próprio")
for rende in (3, 4, 5, 6, 7):
    roe = []
    for proprio in (0.10, 0.20):
        divida = 1 - proprio
        roe.append((rende - juro * divida) / proprio)
    print(f"{rende:>10}% {roe[0]:>12.0f}% {roe[1]:>12.0f}%")
```

As duas colunas se igualam quando os ativos rendem exatamente o custo da dívida, 5%. Acima disso, o banco com menos capital mostra um ROE maior. Abaixo, mostra um ROE pior. Quem lê relatórios em anos bons só vê as linhas de baixo da tabela, em que os ativos rendem mais, e conclui que menos capital é melhor.

```svg alt="Duas retas do ROE conforme o rendimento dos ativos: com 10% de capital próprio vai de −15% a 25%; com 20%, de −5% a 15%; elas se cruzam em 5%" legenda="Quanto menos capital próprio, mais inclinada a reta. À direita do ponto amarelo, ela parece melhor. À esquerda, é a primeira a afundar."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M60 20L60 210" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M60 130L376 130" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 5"/><path d="M60 190L360 30" fill="none" stroke="#fb8b8b" stroke-width="4"/><path d="M60 150L360 70" fill="none" stroke="#34d399" stroke-width="4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.5s" repeatCount="indefinite" path="M60 190L360 30"/></circle><circle cx="210" cy="110" r="7" fill="#facc15"/><text x="298" y="34" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">10% próprio</text><text x="364" y="117" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">20% próprio</text><text x="222" y="156" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">empate: 5%</text><text x="54" y="55" font-size="15" text-anchor="end" fill="#a9b7c6">20%</text><text x="54" y="135" font-size="15" text-anchor="end" fill="#a9b7c6">0%</text><text x="54" y="195" font-size="15" text-anchor="end" fill="#a9b7c6">−15%</text><text x="60" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">3%</text><text x="135" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">4%</text><text x="210" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">5%</text><text x="285" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">6%</text><text x="360" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">7%</text><text x="210" y="258" font-size="15" text-anchor="middle" fill="#e6edf3">rendimento dos ativos, antes dos juros</text></svg>
```

Volte ao Alameda e ao Ipê. Eles têm o mesmo ROE porque foram fotografados no ponto em que as retas se cruzam. Em qualquer outro ano, estariam separados.

## Dois bancos com ROE de 15% e chances muito diferentes de prejuízo
A inclinação vira probabilidade quando se diz quanto o rendimento varia. Suponha que o ROA de cada banco oscile em torno do valor da folha, com desvio padrão de 0,5 ponto percentual. O desvio é inventado e igual para os dois, para isolar o efeito da alavanca.

| | Alameda | Ipê |
|---|---|---|
| ROA esperado | 1,50% | 0,75% |
| Desvio do ROA | 0,50 | 0,50 |
| Alavancagem | 10 | 20 |
| ROE esperado | 15% | 15% |
| Desvio do ROE | 5 pontos | 10 pontos |
| Chance de um ano no prejuízo | 0,1% | 6,7% |
| Distância até zerar o patrimônio | 23 desvios | 11,5 desvios |

O desvio do ROE é o do ROA multiplicado pela alavancagem. A chance de prejuízo usa a curva normal: o Alameda está a 3 desvios do zero e o Ipê, a 1,5. A última linha é o **z-score** contábil, uma medida comum na pesquisa: some o ROA esperado e o patrimônio sobre os ativos e divida pelo desvio do ROA. Diz quantos desvios de azar o banco aguenta.

$$ z = \frac{\text{ROA} + E/A}{\sigma_{\text{ROA}}} $$

::: limite O que a curva normal não vê
Perdas de crédito não se comportam como uma curva normal. Elas são pequenas por muitos anos e enormes em poucos, porque os clientes atrasam juntos. O desvio medido em anos calmos é menor do que o verdadeiro, e os dois z-scores saem otimistas. A comparação entre os bancos ajuda; o número absoluto não é uma chance de quebra.
:::

## Quanto do efeito da alavancagem os donos percebem
O teorema de Modigliani e Miller diz que o ganho médio de alavancar é exatamente pago pelo risco maior, e que o custo total do dinheiro fica igual. É um caso ideal. Quanto disso se vê em bancos?

David Miles, Jing Yang e Gilberto Marcheggiano, no Banco da Inglaterra, estimaram a relação entre o risco das ações dos grandes bancos britânicos e a alavancagem deles. Com alavancagem de 30, o retorno exigido pelos donos sai em 14,85%. Caindo para 15, sai em 12,6%. O custo médio do dinheiro sobe de 5,33% para 5,51%. Se os donos não percebessem nada, subiria para 5,66% [@miles2011, p. 17-18].

Refaça a conta: a subida observada é de 0,18 ponto, contra 0,33 no caso sem percepção. Perto de 45% do efeito previsto pelo teorema aparece. Em outra forma de estimar, os autores chegam a 75% [@miles2011, p. 19]. Nenhum dos dois é zero nem cem.

A leitura para a mesa de reunião tem dois lados. Quem diz "capital é caro, ponto" ignora perto de metade do efeito, na conta mais desfavorável ao teorema. Quem diz "capital não custa nada" ignora a outra metade. E há o detalhe de quem paga: parte da diferença vem do imposto e da garantia pública, que tornam a dívida mais barata. Admati e colegas insistem que esse pedaço é custo para o banco e não para a sociedade, porque o que o banco economiza o Tesouro deixa de receber [@admati2010, p. 15-17].

::: experimento Faça com um relatório público
Escolha dois bancos com relatório anual aberto. Anote lucro líquido, ativos e patrimônio no começo e no fim do ano. Calcule médias, ROE, ROA e alavancagem. Depois responda sem olhar o texto da administração: qual dos dois sofreria mais com uma perda de 2% dos ativos? Leia então a seção de riscos e veja se o relatório responde à mesma pergunta. O exercício é de leitura. Ele não diz se a ação está cara ou barata, e não serve de recomendação.
:::

## O que Samuel deveria pedir além dos três números
Na primeira passada, a ata passou a trazer ROE, ROA e alavancagem. Com o que esta parte mostrou, a folha de uma página ganha duas linhas:

1. **Cinco anos, e não um.** O pior ROE do período diz mais sobre o risco do que o último. Se os cinco anos foram bons, escreva isso ao lado do número: a amostra não tem ano ruim.
2. **O choque combinado.** "Se 2% dos ativos virarem perda, sobram quantos por cento do patrimônio?" É uma multiplicação, e muda a conversa.

Um conselho com pouco tempo consegue ler cinco números. O que ele não consegue é perguntar pelo número que ninguém mostrou.

# linhas
## A média do período não é detalhe
A linha 2 da folha avisou que ativos e patrimônio de um relatório real são médias. Veja o tamanho do erro quando alguém usa a foto do fim do ano.

Um banco começa o ano com 80 de patrimônio, recebe um aporte e termina com 120. Lucra 15. Pela média, 100, o ROE é 15%. Pelo começo, 18,75%. Pelo fim, 12,5%. São seis pontos de diferença sem que nada tenha mudado no banco. A média de dois pontos também é grosseira se o aporte entrou em dezembro: quase todo o ano foi trabalhado com 80. Quem tem os balancetes mensais usa a média dos treze saldos.

Há outra armadilha, a de **anualizar**. Multiplicar por quatro o lucro de um trimestre supõe que os quatro sejam iguais. O Banco Central Europeu avisa que o ROE dentro do ano tem efeito forte de época e engana quando é anualizado [@ecb2010, p. 22]. O Banco Central do Brasil prefere o acumulado de doze meses nos gráficos de rentabilidade [@bcb2026out, p. 40-41].

## Cinco peneiras entre a receita e o dono
O ROA de 1,5% ainda é um pacote fechado. O estudo do Banco Central Europeu abre o ROE em fatores que se multiplicam: quanto do resultado sobra depois das perdas, quanto da receita sobra depois das despesas, quanta receita cada real de ativo gera e a alavancagem [@ecb2010, p. 18]. Aqui entra também o imposto, para chegar ao lucro líquido.

Esta é a demonstração de resultado do Alameda, com números inventados que combinam com a folha. Valores em milhões.

| Linha | Valor | Conta |
|---|---|---|
| Juros recebidos | 130 | |
| Juros pagos | −44 | a captação da primeira passada |
| Tarifas e serviços | 24 | |
| **Receita** | **110** | 130 − 44 + 24 |
| Despesa administrativa | −62 | 56,4% da receita |
| **Resultado antes das perdas** | **48** | |
| Perdas de crédito | −23 | |
| **Resultado antes do imposto** | **25** | |
| Imposto | −10 | 40% |
| **Lucro líquido** | **15** | |

Cada peneira deixa passar uma fração:

$$ \text{ROE} = \underbrace{\frac{15}{25}}_{0{,}60} \times \underbrace{\frac{25}{48}}_{0{,}52} \times \underbrace{\frac{48}{110}}_{0{,}44} \times \underbrace{\frac{110}{1000}}_{0{,}11} \times \underbrace{\frac{1000}{100}}_{10} = 15\% $$

Lidas em ordem: o imposto deixa 60%; as perdas de crédito deixam 52%; as despesas deixam 44%; cada real de ativo gera 11 centavos de receita; e há dez reais de ativo por real do dono.

```svg alt="Quatro barras cada vez mais estreitas: receita 110, depois das despesas 48, depois das perdas 25, depois do imposto 15" legenda="Leia de cima para baixo, em milhões. A largura é o que sobrou. A peneira das despesas é a mais fina, e é a que a aula seguinte examina."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><rect x="24" y="16" width="352" height="36" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="200" y="40" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">receita: 110</text><text x="200" y="72" font-size="15" text-anchor="middle" fill="#a9b7c6">despesas levam 62</text><rect x="123.2" y="82" width="153.6" height="36" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="200" y="106" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">48</text><text x="200" y="138" font-size="15" text-anchor="middle" fill="#a9b7c6">perdas de crédito levam 23</text><rect x="160" y="148" width="80" height="36" rx="5" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="200" y="172" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">25</text><text x="200" y="204" font-size="15" text-anchor="middle" fill="#a9b7c6">imposto leva 10</text><rect x="176" y="214" width="48" height="36" rx="5" fill="#3d1f33" stroke="#f472b6" stroke-width="2"/><text x="200" y="238" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">15</text><text x="200" y="276" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">15 para quem pôs 100: ROE de 15%</text></svg>
```

A tabela permite perguntas que o ROE inteiro não permite. Se a despesa cair 5 milhões, o lucro sobe 3 depois do imposto, e o ROE vai a 18%. É a ponte com [aula:eficiencia], que trata da terceira peneira. Se as perdas subirem de 23 para 48, o lucro some, com a mesma eficiência e a mesma alavancagem. E se a receita por ativo subir, a primeira pergunta é se o banco passou a emprestar para quem tem mais chance de não pagar.

::: limite A decomposição ordena, não acusa
As peneiras não são independentes. Crédito mais arriscado aumenta a receita hoje e as perdas depois. Cortar a equipe de cobrança melhora a terceira peneira e piora a segunda. O próprio estudo europeu notou que, antes da crise, os fatores se moviam em direções diferentes e, durante ela, caíram quase todos juntos [@ecb2010, p. 18]. Uma decomposição mostra **onde** o número mudou. O **porquê** exige conversar com quem trabalha ali.
:::

## De onde veio a mudança do ano
Suponha que o Alameda passe de ROA 1,5% e alavancagem 10 para ROA 1,4% e alavancagem 13. O ROE sobe de 15% para 18,2%. A apresentação diz "melhoramos 3,2 pontos". Separe:

- **Efeito do ROA**, com a alavancagem antiga: (1,4 − 1,5) × 10 = −1,0 ponto.
- **Efeito da alavancagem**, com o ROA antigo: 1,5 × (13 − 10) = +4,5 pontos.
- **Efeito conjunto**: (−0,1) × 3 = −0,3 ponto.

Soma: +3,2. O negócio piorou e a dívida mais que compensou. Há mais de um jeito de repartir o efeito conjunto. Com logaritmos ele desaparece: a alavancagem responde por 136% da subida e o ROA por −36%. Escolha um método, escreva qual foi e não troque no trimestre em que o outro ficar mais bonito.

## O patrimônio da conta também é uma escolha contábil
O denominador do ROE parece um fato e é um conjunto de regras. David Norman, do banco central da Austrália, conta um caso limpo. Em 2008, dois bancos australianos se juntaram. Antes, tinham um ROE médio de 20% antes do imposto. A regra contábil mandou registrar 1,5 bilhão de dólares australianos de ágio, quase metade do patrimônio da empresa unida. O ROE caiu pela metade na hora [@norman2017, p. 55]. As agências, as pessoas e os empréstimos eram os mesmos.

O raciocínio vale ao contrário. Um banco que cresceu por conta própria criou marca e clientela, e a contabilidade não deixa registrar isso como ativo. O patrimônio dele fica pequeno no papel e o ROE, grande. Comparar o ROE de quem comprou com o de quem construiu é comparar duas regras de registro. Norman mostra que, sem o ágio, os dois bancos regionais com ação em bolsa tinham ROE parecido com o de um dos quatro grandes [@norman2017, p. 56].

Por isso analistas usam o ROTE. Ele resolve a comparação e cria outra cegueira: apaga o dinheiro que os donos de fato gastaram na compra. Uma diretoria que pagou caro por um banco fica com um ROTE ótimo e um ROE ruim. Os dois são verdadeiros. O primeiro fala da operação; o segundo, da decisão de comprar.

## ROE de 15% é bom? Falta o custo do capital próprio
A resposta depende do que quem investe exige para correr aquele risco, o $K_e$. Acima dele, o banco cria valor; abaixo, consome. O Banco Central do Brasil desenha essa comparação: no gráfico de ROE do Relatório de Estabilidade Financeira há uma faixa com a estimativa interna do custo de capital próprio das instituições [@bcb2026out, p. 40]. É uma **faixa**, e não uma linha. A escolha é honesta, porque esse custo ninguém observa.

Norman mostra duas razões para não usar o ROE no lugar do $K_e$: um usa o valor contábil do patrimônio e o outro, o valor de mercado; e o ROE olha o lucro passado, enquanto o $K_e$ depende do que se espera [@norman2017, p. 53]. Em um banco que não cresce, a razão entre os dois é o preço da ação sobre o valor contábil:

$$ \frac{\text{ROE}}{K_e} = \frac{P}{B} \quad \text{quando o crescimento é zero} $$

Volte à cooperativa. Na primeira passada, o Ipê estava 20% mais barato que o patrimônio. Se o ROE de 15% fosse durar e o banco não crescesse, um preço de 0,8 significaria que o mercado exige 15% ÷ 0,8 = 18,75% para ser dono do Ipê. Para o Alameda, vendido pelo valor contábil, exige 15%. O desconto é a diferença de risco escrita em outra moeda.

Agora o lucro residual, com $K_e$ de 14% para o Alameda e 18% para o Ipê, números inventados: (15% − 14%) × 100 = +1 milhão no Alameda; (15% − 18%) × 60 = −1,8 milhão no Ipê. O empate do folheto se desfaz em direções opostas.

Leandro Bernardelli fez algo assim com dados brasileiros, na Universidade Católica de Brasília. Ele acompanhou 67 bancos com carteira comercial entre 2009 e 2019 e pôs, ao lado do ROE e do ROA, uma medida de valor adicionado que desconta o custo de capital [@bernardelli2021, p. 8]. No painel maior, de 97 bancos, o ROE trimestral médio era de 0,67% e a medida com desconto, de −2,87% [@bernardelli2021, p. 70]. Lucro positivo e valor negativo cabem no mesmo banco. O autor estimou um único custo de capital para o setor, a partir dos bancos com ação em bolsa, e a média inclui valores muito extremos. Use a direção, e não a casa decimal.

## O ROE também diz a que velocidade o banco pode crescer
Existe um uso do ROE que quase nunca aparece nas apresentações e é o mais sólido de todos. Patrimônio cresce de dois jeitos: donos põem dinheiro ou o banco guarda lucro. O estudo europeu aponta o lucro retido como um dos principais motores do capital dos bancos [@ecb2010, p. 5].

::: teorema O limite de crescimento sem aporte
Se um banco retém a fração $b$ do lucro, não recebe aporte e mantém a alavancagem constante, os ativos podem crescer no máximo $g = b \times \text{ROE}$, com o ROE medido sobre o patrimônio do início do período.
:::

::: demonstracao
O patrimônio final é $E_1 = E_0 + b\,L = E_0\,(1 + b\,L/E_0)$, ou seja, cresce à taxa $b \times \text{ROE}$. Com a alavancagem constante, $A = \lambda E$, e os ativos crescem à mesma taxa do patrimônio. Se crescerem mais, $\lambda$ sobe.
:::

Um banco com ROE de 15% que distribui 40% do lucro retém 60% e pode crescer 9% ao ano. Se a carteira cresce 25%, uma de três coisas está acontecendo: os donos estão pondo dinheiro, a alavancagem está subindo ou o tipo de ativo mudou para um que a regra pesa menos. A pergunta leva um minuto e desmonta muito plano de expansão.

A mesma conta mede o tempo de cura. Depois de perder 30% do patrimônio, um banco que volta a ter ROE de 15% e retém tudo precisa de cerca de dois anos e meio para retornar ao ponto de partida. Com ROE de 8%, de quase cinco. É por isso que supervisores, que criticam a meta de ROE, também se preocupam quando ele é baixo demais: lucro fraco é defesa que se refaz devagar.

## Repartir o ROE entre áreas cria um número que ninguém mediu
Cedo ou tarde alguém pede o ROE do cartão, da agência ou do aplicativo. O lucro da área já é uma repartição. O patrimônio é outra, e mais difícil, porque patrimônio não fica guardado em área nenhuma: ele protege o banco inteiro.

Ralph Kimball, do Federal Reserve de Boston, mostrou o tamanho do problema com um banco montado a partir de três empresas reais: cartão, hipoteca e crédito de alto risco. Exigindo de cada uma a mesma segurança, sozinha, o patrimônio somado dava 10,6 bilhões de dólares. Exigindo a mesma segurança do banco inteiro, dava 4,3 bilhões [@kimball1998, p. 45-46]. A diferença existe porque os três negócios não vão mal ao mesmo tempo.

A quem pertencem os 6,3 bilhões economizados? Não há resposta neutra. Repartir na mesma proporção para todos favorece quem usa mais capital [@kimball1998, p. 47]. Repartir pela contribuição de cada área ao risco do todo faz a nota de uma equipe depender do que as outras fazem. O autor conclui, no resumo do artigo, que bancos precisam reconhecer a ambiguidade e aceitar mais de uma medida, conforme a decisão [@kimball1998, p. 35].

| Decisão | Que patrimônio usar |
|---|---|
| Fechar ou vender a área | O que o banco deixaria de precisar sem ela |
| Fazer crescer a área | O que o banco precisaria a mais |
| Comparar com um concorrente que só faz aquilo | O que a área precisaria sozinha |
| Pagar bônus à equipe | Nenhum dos três, sem conversa; a equipe não escolheu o método |

A tabela é da aula, a partir da discussão dele. Para a arquitetura, a consequência é direta: o ROE por área precisa guardar **qual método** gerou o patrimônio. Sem esse campo, duas apresentações do mesmo mês mostram números diferentes e ambos corretos.

## O próximo real custa mais do que a média
Dario já sabe que os 900 milhões do Alameda custam 4,9% em juros. Aparece um empréstimo de 100 milhões a 11%. Pela média, sobram 6,1 pontos. De onde viriam esses 100?

A conta-corrente não cresce porque o banco quer. Dos outros bancos, o dinheiro vem a 14%: o empréstimo perde 3 pontos. E pelo depósito a prazo? Para atrair mais 100, suponha que a taxa precise ir de 10% a 11% para todo mundo. O Alameda pagava 30 milhões sobre 300 e passa a pagar 44 sobre 400. Os 100 milhões novos custaram 14 milhões. A taxa do cartaz é 11% e o custo do próximo real é 14%.

::: definicao Custo marginal de uma fonte
Se $r(Q)$ é a taxa necessária para captar o volume $Q$, o juro total é $r(Q)\,Q$ e o custo do próximo real é $r + Q\,r'(Q)$. O segundo termo é o aumento que quem já estava no banco passa a receber.
:::

$$ 10 + 300 \times \frac{1}{100} = 13 \quad \text{e, no salto inteiro,} \quad \frac{44 - 30}{100} = 14\% $$

O 13 é o custo do primeiro real a mais; o 14 é a média dos cem milhões. O termo $Q\,r'(Q)$ explica um comportamento que parece má vontade: bancos demoram a subir a taxa do depósito, porque subir para quem chega custa o aumento de todos que já estão. Explica também as ofertas "só para dinheiro novo".

A prática ruim tem registro. Joel Grant, em um estudo para o instituto de supervisores do Banco de Compensações Internacionais, levantou 38 bancos de nove países [@grant2011, p. 3] e encontrou uma larga maioria usando o custo **médio** para cobrar internamente pelo dinheiro [@grant2011, p. 7]. A média é mais simples e dá menos trabalho para explicar às áreas. Ela também anda atrasada em relação ao mercado, faz empréstimos longos parecerem baratos e atrapalha a descoberta dos produtos que perdem dinheiro [@grant2011, p. 28-29]. O autor recomenda o custo marginal com prazo casado: o dinheiro de um empréstimo de cinco anos deve custar o que custa captar por cinco anos hoje [@grant2011, p. 30].

O preço interno que a tesouraria cobra das áreas chama-se **preço de transferência de recursos**. Para quem desenha sistemas, é um dado mestre: taxa por prazo, moeda e data, com histórico. Se cada produto calcula a sua, o banco terá tantos lucros quantos sistemas.

```svg alt="Quatro barras: custo médio de juros 4,9%; custo médio completo 7,4%; empréstimo novo rende 11%; próximo real captado custa 14%" legenda="A linha tracejada marca o que o empréstimo rende. As barras que param antes dela dizem que há lucro. A última diz que não há."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="20" y="28" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">médio, só juros</text><rect x="20" y="35" width="102.9" height="26" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="130.9" y="54" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">4,9%</text><text x="20" y="86" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">médio completo</text><rect x="20" y="93" width="155.4" height="26" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="183.4" y="112" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">7,4%</text><text x="20" y="144" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">empréstimo novo rende</text><rect x="20" y="151" width="231" height="26" rx="5" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="259" y="170" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">11%</text><text x="20" y="202" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">próximo real captado</text><rect x="20" y="209" width="294" height="26" rx="5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="322" y="228" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">14%</text><path d="M251 177L251 250" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><text x="200" y="268" font-size="15" text-anchor="middle" fill="#e6edf3">O empréstimo paga a média e não paga o próximo real.</text></svg>
```

## O custo completo devolve a conta do atendimento
O aviso da primeira passada era que dinheiro sem juros não é dinheiro sem custo. Falta pôr números, inventados: manter as contas-correntes custa 25 milhões por ano, e elas rendem 5 milhões de tarifas; os depósitos a prazo custam 3 milhões para operar; os outros bancos, zero.

| Fonte | Saldo | Juros | Operação menos tarifas | Custo completo |
|---|---|---|---|---|
| Conta-corrente | 500 | 0 | 20 | 4,0% |
| Depósito a prazo | 300 | 30 | 3 | 11,0% |
| Outros bancos | 100 | 14 | 0 | 14,0% |
| Total | 900 | 44 | 23 | 7,4% |

O custo do dinheiro sobe de 4,9% para 7,4%. A conta-corrente continua sendo a fonte mais barata, e a vantagem dela encolheu. Peter DeMarzo, Arvind Krishnamurthy e Stefan Nagel fizeram conta parecida para os Estados Unidos: despesas que não são juros, menos tarifas de depósito e o que pertence a outros negócios. Chegaram a perto de 2% dos ativos no banco mediano, em meados de 2021 [@demarzo2024, p. 20-21].

Cuidado para não contar duas vezes. Se a operação das contas entrou no custo de captação, ela não pode entrar de novo na despesa administrativa ao calcular o ROE. Os 62 milhões da tabela de resultado já contêm esses 23. O custo completo é uma lente para comparar fontes, e não uma linha nova do balanço.

## Quando o juro sobe, a mistura das fontes muda junto
A sensibilidade de um depósito ao juro básico tem nome, **beta do depósito**: quanto da subida é repassado. Beta zero, nada; beta um, tudo. O programa testa uma alta de 2 pontos no Alameda. A conta-corrente não repassa nada, o depósito a prazo repassa 90% e os outros bancos, tudo.

```python rodar
def conta(fontes):
    saldo = sum(f[1] for f in fontes)
    juros = sum(f[1] * f[2] / 100 for f in fontes)
    return saldo, juros, 100 * juros / saldo


hoje = [("conta", 500, 0.0), ("prazo", 300, 10.0), ("bancos", 100, 14.0)]
alta = [("conta", 500, 0.0), ("prazo", 300, 11.8), ("bancos", 100, 16.0)]
fuga = [("conta", 400, 0.0), ("prazo", 400, 11.8), ("bancos", 100, 16.0)]
base = conta(hoje)[2]
for nome, f in (("hoje", hoje), ("juro +2", alta), ("juro +2 e fuga", fuga)):
    s, j, c = conta(f)
    print(f"{nome:<15} juros {j:5.1f}  custo {c:.2f}%  subiu {c - base:.2f}")
```

Com a mistura parada, o custo sobe 0,82 ponto, 41% da alta. O banco parece protegido. Se 100 milhões saírem da conta-corrente para o depósito a prazo, atrás de rendimento, o custo sobe 2,13 pontos: **mais** que o juro básico. Nenhuma taxa passou do que o mercado paga. O que mudou foi o peso de cada uma.

Essa é a diferença entre o beta de um produto e o beta do banco. Quem estima o segundo com dados de um período em que ninguém trocou de conta mede a tranquilidade do período. O caso real da parte seguinte é de um banco que apostou nisso.

## Cada real de juro brasileiro, aberto em cinco pedaços
O Banco Central do Brasil calcula o **Indicador de Custo do Crédito**, o ICC, que estima quanto custa, em média, todo o crédito ainda em aberto, e reparte o valor. Em 2025, o ICC médio ajustado foi de 20,93%. O custo de captação respondeu por 8,32 pontos, a inadimplência por 4,61, as despesas administrativas por 2,89, tributos e fundo garantidor por 2,59 e a margem financeira por 2,52 [@bcb2026mai, p. 62-64].

```svg alt="Barras com a parte de cada componente do custo do crédito em 2025: captação 39,75; inadimplência 22,03; administração 13,81; tributos e fundo garantidor 12,37; margem 12,04" legenda="Dados do Banco Central do Brasil para 2025, em proporção do custo médio ajustado. O maior pedaço paga quem emprestou o dinheiro ao banco."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">de cada R$ 100 de custo do crédito</text><text x="134" y="62" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">captação</text><rect x="142" y="42" width="198.75" height="28" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="348.75" y="62" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">39,75</text><text x="134" y="102" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">inadimplência</text><rect x="142" y="82" width="110.15" height="28" rx="5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="260.15" y="102" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">22,03</text><text x="134" y="142" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">administração</text><rect x="142" y="122" width="69.05" height="28" rx="5" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="219.05" y="142" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">13,81</text><text x="134" y="182" font-size="15" text-anchor="end" fill="#c084fc" font-weight="700">tributos e fundo</text><rect x="142" y="162" width="61.85" height="28" rx="5" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="211.85" y="182" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">12,37</text><text x="134" y="222" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">margem</text><rect x="142" y="202" width="60.2" height="28" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="210.2" y="222" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">12,04</text></svg>
```

Três leituras com os limites ao lado. O dinheiro que o banco paga é o maior pedaço, perto de 40% [@bcb2026mai, p. 63]. A margem inclui a remuneração de quem é dono e também erros e omissões da estimativa [@bcb2026mai, p. 66]; chamá-la de "lucro do banco" é impreciso. E a média esconde dois mundos: no crédito livre, o custo foi de 29,30%, e no direcionado, com regras próprias, de 9,59% [@bcb2026mai, p. 64].

O relatório de maio de 2026 traz ainda uma assimetria importante. Quando a taxa básica sobe, o retorno do crédito também sobe, e mais devagar que o custo de captação, porque a maior parte da captação acompanha a taxa do dia e tem prazo médio mais curto [@bcb2026mai, p. 34]. Compare com os Estados Unidos dos estudos anteriores, onde os depósitos quase não acompanham o juro. O mesmo choque aperta a margem em um país e pode aliviá-la no outro. Conclusão pronta sobre "o que o juro faz com os bancos" precisa dizer de qual sistema fala.

## O imposto entra na escolha entre dívida e capital
Em muitos países, juro pago é despesa que reduz o imposto, e dividendo não é. Isso empurra as empresas para a dívida, e Haldane mostra que os bancos ganharam essa dedução cedo, no início do século XX, no Reino Unido [@haldane2011, p. 5-6]. A lei brasileira tem uma peça que quase não existe lá fora: os **juros sobre o capital próprio**. A empresa pode deduzir, dentro de limites, um juro pago aos próprios sócios, calculado sobre o patrimônio e limitado pela taxa de juros de longo prazo [@lei9249, art. 9º]. Quem recebe paga imposto na fonte, de 17,5% desde janeiro de 2026 [@lei9249, art. 9º, § 2º].

Para esta aula, o efeito é de leitura. Dois bancos iguais podem ter lucros líquidos diferentes conforme usam essa opção, e parte do ROE vem do imposto. Alíquota e limites mudam por lei, e a redação citada foi lida em 28/12/2026; antes de usar em uma conta real, confirme a regra do ano com a área tributária.

# quebre
## O banco que cumpriu a meta de 20% até quebrar
O HBOS nasceu em 2001 da união de dois bancos britânicos. A meta de ROE nos planos do grupo era de cerca de 20% [@hbos2015, p. 57]. Ele a cumpriu: relatou 19,6% ou 19,7% em quase todos os anos e passou de 20% em 2006 [@hbos2015, p. 63]. Em 1º de outubro de 2008, estava perto de não conseguir pagar o que vencia e pediu socorro ao Banco da Inglaterra [@hbos2015, p. 14].

O relatório dos dois supervisores britânicos, com mais de 400 páginas, dá à seção sobre a meta um título em forma de pergunta: um retorno de 20%, mas a que custo? O que ele descreve interessa a quem lê indicadores.

- A margem dos empréstimos caiu com a concorrência. Para segurá-la, cada área passou a aceitar mais risco: hipotecas especiais no varejo, negócios maiores e mais complexos nas empresas [@hbos2015, p. 65].
- Manter pouco capital era visto como administração eficiente, e não como aumento de risco [@hbos2015, p. 67].
- Desde a fundação, saíram cerca de 11 bilhões de libras em dividendos e recompras de ações. O pagamento final foi em maio de 2008 [@hbos2015, p. 68].
- Uma área que investia em empresas clientes exibia ROE de 51% e era tida como sucesso [@hbos2015, p. 240].

Agora o ponto que incomoda esta aula. A alavancagem do HBOS quase não mudou: 29 bilhões de ativos para cada bilhão de patrimônio no começo de 2005, 30 no fim de 2007 [@hbos2015, p. 151]. O relatório diz que ela não aumentou de modo importante o risco do banco no período. **ROE, ROA e alavancagem estavam estáveis.** A ata de Samuel, com os três números, não teria acendido nenhuma luz. O que piorou foi a qualidade dos ativos, e nenhum dos três a mede.

A conta que faltou aparece quando os supervisores refazem o passado com regras posteriores: mais 27 bilhões de libras de capital teriam cortado o ROE quase pela metade e obrigado o grupo a repensar o modelo de negócio [@hbos2015, p. 151]. A meta de 20% só parecia possível porque o risco não entrava no denominador.

::: limite O que o caso não prova
O HBOS teve muitas causas, entre elas a crise geral, a dependência de mercado para captar e uma supervisão que o próprio relatório critica. Outros bancos com ROE parecido sobreviveram. A meta criou pressão; ela não explica sozinha a quebra. É um caso só, contado depois do fim por órgãos que também respondem pela supervisão da época.
:::

## A captação barata que foi embora
O Silicon Valley Bank mostra o outro lado do título. Entre 2019 e 2021, o grupo triplicou de tamanho com depósitos de empresas de tecnologia, em época de juros muito baixos [@svb2023, p. 2]. A maior parte desse dinheiro não rendia juros [@svb2023, p. 63]. A captação parecia excelente.

O banco esperava ganhar com a alta dos juros, porque supunha que o beta dos depósitos seria baixo. A taxa subiu, os clientes sacaram o dinheiro sem juros, e o banco o trocou por depósitos remunerados e empréstimos de mercado, mais caros. A direção chegou a dizer que a troca tinha um lado bom, porque sobraria espaço para o custo cair no futuro [@svb2023, p. 63-64]. É o terceiro cenário do programa da parte anterior: o custo sobe pela mistura.

Dois detalhes ligam o caso ao ROE. Quando os limites internos de risco de juro foram ultrapassados, o grupo mudou uma hipótese do modelo, a duração dos depósitos, em vez de mudar o balanço [@svb2023, p. 63]. E a remuneração dos executivos por 2021 ficou presa ao ROE e ao retorno da ação, com alguns ajustes, embora eles não tivessem cumprido o objetivo de construir a gestão de riscos exigida [@svb2023, p. 74]. O número que pagava o bônus não enxergava o problema.

## Duas teorias sobre o valor dessa captação, e o que separa uma da outra
O caso reabriu uma disputa acadêmica que qualquer pessoa em tesouraria deveria conhecer.

**Primeira posição.** Drechsler, Savov e Schnabl defendem que emprestar por prazo longo com depósitos à vista *reduz* o risco do banco. O depósito que paga pouco e quase não acompanha o juro se comporta como dívida de taxa fixa. O gasto para manter agências e contas é a parte fixa do contrato, e o ganho com a taxa baixa é a parte variável. Ativos longos equilibram isso. A evidência é uma margem de juros estável por seis décadas nos Estados Unidos [@drechsler2019, p. 3-5].

**Segunda posição.** DeMarzo, Krishnamurthy e Nagel dizem que há um erro no passo do meio. Um ganho que sobe junto com o juro equivale a um título de taxa variável, e o **valor** dele hoje não muda quando o juro sobe. O que poderia dar proteção é o gasto fixo de operação, e, nos dados deles, o ganho fixo dos empréstimos é maior que esse gasto. O resultado é o oposto: o valor da relação com os clientes **caiu** com a alta de 2022, cerca de 2,2% dos ativos no banco mediano [@demarzo2024, p. 3-5].

::: debate Quem tem razão?
**Sobre o resultado do ano**, a primeira posição explica bem por que a margem balança pouco. **Sobre o valor do banco**, a segunda mostra que margem estável não garante valor estável. Os dois grupos olham o mesmo país e discordam sobre uma hipótese: o que acontece com os depósitos ao longo do tempo, se crescem ou se vão embora. Para quem decide, a pergunta prática é qual das duas coisas o banco quer proteger. O SVB protegeu a receita de juros e deixou o valor descoberto [@svb2023, p. 62-64]. A transposição para o Brasil, onde a captação acompanha mais a taxa do dia, é uma cautela desta aula: nenhum dos dois estudos usou dados daqui.
:::

## O ROE é um termômetro ruim de desempenho e um bom alarme
Se o ROE engana sobre desempenho, serve para alguma coisa? Serve, e a pesquisa mais interessante o vira do avesso.

O artigo citado na primeira passada, de Moussu e Petit-Romec, encontrou que o ROE de antes das crises de 1998 e 2008 estava associado ao risco dos bancos durante elas. Ben Meiselman, Stefan Nagel e Amiyatosh Purnanandam levantaram uma objeção séria a esse resultado. A amostra juntava 273 bancos de 28 países, dos quais 75 eram japoneses. O Japão vinha de anos de lucro baixo por razões próprias e sofreu menos com a crise americana. Só isso já cria uma ligação entre ROE baixo e perda pequena, sem que o risco de cada banco explique nada [@meiselman2023, p. 6].

Eles refizeram o teste dentro de um país só, os Estados Unidos, em três crises: a das associações de poupança, a de 2007 a 2010 e a de 2023, puxada pelo SVB. A última foi incluída depois da primeira versão pronta, o que a aproxima de um teste fora da amostra. Um desvio padrão a mais no ROE do ano anterior acompanhou retornos cerca de 0,30 desvio padrão piores nos dias ruins da crise [@meiselman2023, p. 3]. Parte vem da alavancagem, e uma parte importante continua depois de descontá-la. Os indicadores específicos de cada crise, como depósitos intermediados ou receita que não é de juros, funcionaram na crise que os tornou famosos e falharam nas outras [@meiselman2023, p. 4].

A lógica é a de um título de dívida: quem paga muito em tempo bom está sendo pago para correr risco em tempo ruim. Há uma condição. A regra vale em mercado competitivo. Se o ROE alto vier de poder de mercado, o alarme toca errado, e os autores dizem isso [@meiselman2023, p. 5].

::: debate Lucro alto protege ou expõe?
**Protege.** Quem lucra tem mais a perder, e por isso arrisca menos. Lucro retido é a primeira fonte de capital. Allen Berger encontrou, nos bancos americanos dos anos 1980, mais capital seguido de mais lucro, sobretudo porque quem emprestava sem seguro cobrava menos juros [@berger1995].

**Expõe.** Natalya Martynova, Lev Ratnovski e Razvan Vlahu montam um modelo em que o negócio principal lucrativo permite tomar mais dívida e apostar em atividades paralelas em escala maior. Citam instituições muito lucrativas que se arriscaram antes de 2008 [@martynova2019, p. 1-2].

**O que decide.** No mesmo estudo de Berger, a relação trocou de sinal no começo dos anos 1990, quando o risco e as regras eram outros. O modelo de Martynova diz que o segundo efeito pesa mais quando o limite de dívida é frouxo. As duas leituras concordam em um ponto: a pergunta "o que o banco faz com o lucro?" vale mais que "quanto lucrou?".
:::

## A medida criticada por todos continua pagando bônus
Depois de 2008, órgãos internacionais pediram remuneração ajustada ao risco. O Banco de Compensações Internacionais foi ver o que mudou, em um artigo de setembro de 2026. Nos bancos americanos e europeus de grande porte, o peso médio do ROE entre as medidas de desempenho **subiu**, de 12% em 2011 a 2013 para 22% em 2022 a 2024. O peso do valor econômico adicionado, que desconta o custo do risco, foi de 3% a zero. O das medidas de risco ficou entre zero e 2% [@gelos2026, p. 37]. Um ponto a mais de ROE veio acompanhado de cerca de 4% a mais de remuneração paga [@gelos2026, p. 38].

São 60 empresas na tabela, contando bancos e outras financeiras, e associação não é causa. O mesmo texto encontra algo que ajuda: adiar o pagamento por mais anos aparece junto com menos risco, e os testes em torno da regra europeia apontam na mesma direção. Sobre limitar o bônus, a evidência não conclui [@gelos2026, p. 32]. O **quando** se paga parece importar tanto quanto o **por quê**.

No Brasil, a participação nos lucros alcança muito mais gente que a diretoria. Sérgio Nogueira, em dissertação na Universidade Federal de Uberlândia, estudou bancos entre 2001 e 2011 e achou relação positiva entre o valor distribuído e o ROA [@nogueira2013, p. 141]. Ele escolheu o ROA, e não o ROE, como medida. O estudo não consegue separar se a participação melhora o banco ou se banco com mais lucro distribui mais, e quem usa o resultado para defender um programa precisa dizer isso.

## Quando nem o prejuízo mexe no bônus
O caso do Credit Suisse, absorvido por outro banco suíço em 2023, mostra o defeito oposto. O problema deixou de ser uma medida ruim e passou a ser medida nenhuma. O supervisor suíço concluiu que a remuneração variável seguia o que os concorrentes pagavam, e que o resultado do próprio banco tinha papel secundário. No papel, o contrato considerava risco; na prática, quase não pesava [@finma2023, p. 49]. Em um dos anos de perda grande, a soma paga ainda passou de 2 bilhões de francos suíços [@finma2023, p. 50]. O banco cumpria as exigências de capital, e isso não impediu a crise de confiança [@finma2023, p. 7].

Ponha os três casos lado a lado. No HBOS, a meta de ROE funcionou e empurrou para o risco. No SVB, o bônus ficou preso ao ROE enquanto os limites de risco eram ultrapassados. No Credit Suisse, o discurso era de pagar por desempenho e o dinheiro saía de qualquer jeito. Trocar a métrica resolve o primeiro, ajuda no segundo e não toca no terceiro. Lá faltou quem dissesse não.

## Captar caro com a garantia dos outros
O fundo garantidor muda o preço do dinheiro, e o Brasil tem um caso recente. Em novembro de 2025, o Banco Central liquidou instituições de um conglomerado pequeno, com 0,57% dos ativos do sistema [@bcb2026mai, p. 9]. A cobertura estimada do Fundo Garantidor de Créditos foi de 40,4 bilhões de reais, em valores de fevereiro de 2026 [@bcb2026mai, p. 21]. A liquidez do fundo caiu para 1,2% dos depósitos elegíveis, e as instituições associadas anteciparam contribuições mensais para recompô-la: sessenta só em março de 2026 [@bcb2026mai, p. 23]. O relatório que esta aula leu não atribui causa à quebra, e a aula também não atribui.

O mecanismo, porém, é conhecido e o regulador o nomeia: **risco moral**. A depositante coberta olha a taxa e não pergunta pelo ativo. O banco que quer crescer depressa oferece mais e encontra dinheiro. O preço do risco, que deveria aparecer no custo de captação, vai parar na conta de todos os que contribuem para o fundo.

A regra brasileira foi atrás disso em duas etapas. A Resolução CMN 5.114, de 2023, ligou o volume de captação garantida ao patrimônio. A 5.295 passou a olhar **onde** o dinheiro é aplicado, com um "ativo de referência" que precisa cobrir a captação garantida [@bcb2026out, p. 22]. No estudo de impacto, com cerca de duzentas instituições, dez ficariam sujeitas a recolhimento em títulos públicos. O peso dessa captação sobre os ativos vai de 8% no grupo dos maiores bancos a 27% no dos menores [@bcb2026out, p. 23].

Leia o último dado com justiça. Banco pequeno depende mais do fundo porque ninguém o conhece, e a garantia é o que permite que ele concorra. Se a regra apertar demais, protege o fundo e entrega o mercado aos grandes. O equilíbrio é político, e não sai de uma fórmula.

## Quem paga a captação barata
A conta-corrente sem juros é uma vantagem para o banco e uma renúncia para a cliente. O artigo de Drechsler, Savov e Schnabl de 2017, citado na primeira passada, mostra bancos americanos ampliando essa diferença quando o juro sobe. Quem fica com o dinheiro parado costuma ser quem tem pouco, quem não sabe da alternativa ou quem precisa do saldo amanhã. Um ROE sustentado por essa fonte transfere renda de quem tem menos escolha para quem tem ações. É uma leitura desta aula, e uma pergunta legítima para um conselho: quanto do nosso resultado depende de o cliente não saber?

A tecnologia mexe nisso. Sergey Sarkisyan usou a chegada do Pix no Brasil como experimento: onde ele foi mais usado, os depósitos se espalharam mais, com ganho dos bancos menores, que passaram a oferecer pagamento tão conveniente quanto o dos grandes. Os menores puderam então pagar **menos** juros em relação aos grandes [@sarkisyan2025, slide 2]. Stephanie Infante, em dissertação no Insper, encontrou outro movimento com as plataformas de investimento no celular, a partir de 2016: um aumento relativo da chamada margem do depósito, a distância entre a taxa de mercado e a que o banco paga, mais forte nos bancos pequenos e médios [@infante2024]. O resumo dela fala também em redução de custos para consumidores, e só lemos o resumo. Lidos juntos, os dois estudos desmentem a frase pronta de que "tecnologia aumenta a concorrência e melhora a taxa". Ela muda **em que** os bancos concorrem.

## Nem todo banco existe para maximizar o ROE
Uma cooperativa de crédito que devolve sobras aos associados ou cobra menos deles terá ROE menor por desenho. Um banco público que financia a safra em ano de quebra carrega perda que um privado evitaria: no primeiro semestre de 2026, o Banco Central ligou a queda da rentabilidade do segmento público ao crédito rural e pessoal [@bcb2026out, p. 40]. Dizer que esses bancos são "piores" pelo ROE é aplicar a eles o objetivo de outra instituição.

O contrário também é abuso. "Temos missão social" não explica perda por má análise de crédito. Um critério que separa as duas coisas: a instituição declarou **antes** quanto aceitava abrir mão, para quem e com que limite? Se declarou, o ROE menor é o preço de uma escolha. Se a missão só aparece depois do prejuízo, é desculpa.

## O mesmo ROE, lido por quem não estava na sala
Dois anos depois da folha de Samuel, a cooperativa comprou ações do Banco Alameda. Agora ela está do lado de fora, com milhares de outras pessoas, esperando o resultado do ano. Do lado de dentro, na véspera, quatro pessoas discutem uma frase. A companhia é fictícia, e os números são inventados, em milhões.

O lucro foi de 19, e o patrimônio médio, de 118. O ROE dá **16,1%**. No ano passado foram 17,5%, e a direção tinha falado em 18%. Dentro do lucro há 4 que vieram da venda de um prédio. Sem eles, 15 sobre 118 dá **12,7%**. (A conta ignora o imposto sobre a venda.) Além disso, a troca do sistema de contas atrasou nove meses.

Valdir, diretor financeiro, traz o texto pronto: "ROE resiliente de 16,1%, em ano de forte investimento em tecnologia". Cada palavra pode ser defendida.

| Quem | O que quer | O que teme |
|---|---|---|
| Valdir | Atravessar o dia sem susto | Que 12,7% vire a única manchete |
| Renata, que fala com investidores | Que acreditem nela no próximo trimestre | Ter de explicar em maio o que não disse em fevereiro |
| Iara, principal, dona do cronograma da troca | Que o atraso apareça como é, e não como culpa do time | Que "forte investimento em tecnologia" vire o nome do atraso |
| Helena, conselheira da cooperativa, do lado de fora | Saber se a reserva dos associados está bem guardada | Descobrir tarde |

### Cada leitora procura outra coisa no mesmo papel
| Quem lê | A pergunta | Onde procura |
|---|---|---|
| Quem controla | Continuo mandando, e recebo dividendo? | Lucro, patrimônio, política de distribuição |
| Quem tem pouco e por muito tempo | O negócio sozinho rende mais do que custa? | Resultado sem o que não se repete, cinco anos lado a lado |
| Quem compra e vende em semanas | Veio acima ou abaixo do que se esperava? | O número do trimestre, contra a previsão |
| Quem emprestou ao banco | Vou receber? | Capital, atrasos, dinheiro disponível |
| Quem trabalha lá | O que isto quer dizer para nós? | A frase sobre "eficiência" |

A tabela é da aula. Ela tem uma consequência para quem escreve: **não existe "o investidor"**. O texto de Valdir foi feito para a terceira linha. Helena está na segunda, e vai achar os 4 milhões na nota explicativa, às 23h, sozinha. A partir daí ela lê todo o resto com desconfiança.

### A regra é mais exigente que a frase
Textos lidos em 30 de dezembro de 2026. Decidir o que é obrigatório em cada caso cabe ao jurídico e à área de relações com investidores.

- A informação deve ser verdadeira, completa e consistente, não pode induzir a erro, e precisa ser escrita em linguagem clara. Chega a todo o mercado ao mesmo tempo [@cvm80, art. 15 a 17]. Contar os 12,7% por telefone a um fundo amigo é proibido, por mais gentil que pareça.
- Quem usa uma medida própria, como um "lucro ajustado", mostra o valor, faz a conciliação com as demonstrações auditadas e explica por que ela ajuda [@cvm80, Anexo C, item 2.5]. [aula:saas] mostra como uma medida dessas engana.
- Quem divulgou projeção compara, depois, o previsto com o que aconteceu e diz os motivos do desvio [@cvm80, Anexo C, item 3.2]. Os 18% voltam, queira Valdir ou não.
- Os riscos são descritos sem declaração genérica [@cvm80, Anexo C, item 4.1 e nota 70]. "Podemos sofrer atrasos em projetos" é genérico. "A troca do sistema de contas está nove meses atrasada" é um risco.
- Fato que possa mudar a decisão de comprar ou vender é comunicado de imediato. Se a divulgação puser em perigo um interesse legítimo da companhia, há um caminho para guardar o segredo por um tempo [@lei6404, art. 157, § 4º e 5º].

### Por que gente honesta escreve "resiliente"
John Graham, Campbell Harvey e Shiva Rajgopal ouviram 401 executivos de finanças. Para ter um lucro sem sobressaltos, 78% abririam mão de valor econômico. E 55% evitariam começar um projeto muito bom se ele fizesse perder a meta do trimestre [@graham2005]. São respostas a um questionário nos Estados Unidos, de vinte anos atrás. Ajudam a ler Valdir sem má-fé: ele tem medo de uma reação que já viu.

Do outro lado, há quem tente ouvir a mentira na voz. David Larcker e Anastasia Zakolyukina treinaram modelos com as palavras usadas em conversas com analistas, separando as empresas que depois tiveram de corrigir o balanço. Os modelos foram de 6% a 16% melhores que um palpite ao acaso. Nas falas ligadas a problemas havia mais emoção positiva extrema e mais referências ao que "todo mundo sabe" [@larcker2012]. Lemos o resumo. **O ganho é pequeno demais para acusar alguém por um adjetivo.** Serve para o contrário: antes de publicar, conte os adjetivos do seu texto e ponha um número no lugar de cada um.

### O que Iara leva à sala
| Caminho | A favor | O que se paga |
|---|---|---|
| Deixar a frase de Valdir | Nada muda hoje | Em maio, o atraso aparece no custo, e duas notícias ruins chegam juntas |
| Publicar os dois números e o atraso, com causa, custo e data | Uma leitora como Helena consegue fazer a conta | A ação pode cair no dia, e Iara vira assunto |
| Pôr tudo na nota 27 | É verdade, e está lá | A verdade escondida custa quase o mesmo que a omissão, quando alguém acha |

Iara não decide o que se publica. Ela pode levar três linhas que ninguém mais tem: o que atrasou, quanto custa no ano que vem (3 milhões) e que sinal, em junho, dirá se a nova data vale. Ela pede uma coisa em troca: que a frase não diga "investimento" onde o fato é "atraso". Vale a regra de [aula:doisdesenhos]: a folha curta não traz nenhuma afirmação que não exista no documento de origem. Os 4 milhões, por sua vez, são o caso de [aula:join] com o sinal trocado: um total que agrada é o que menos se confere.

O texto que sai: *"Lucro de 19 milhões, dos quais 4 da venda de um imóvel. ROE de 16,1%; sem a venda, 12,7%. Havíamos projetado 18%. A diferença vem da margem menor e do atraso de nove meses na troca do sistema de contas, que custará 3 milhões a mais no próximo ano. Em junho informaremos se a nova data se mantém."*

A ação caiu 6% naquele dia. Em maio não houve segunda notícia. O caso é inventado, e nem sempre termina assim: há anos em que a franqueza custa e ninguém devolve.

**Um degrau acima.** Uma principal sabe que "risco de tecnologia" no relatório público é um parágrafo dela, e o escreve antes que alguém o escreva por ela. Uma diretora olha para os 18% do ano passado e para quem os prometeu. Número dito em público vira meta por dentro no dia seguinte, com os efeitos que a parte sobre o HBOS mostrou. Antes da próxima projeção, a pergunta é: estamos prontas para voltar aqui e explicar o erro?

## Seis maneiras de subir o ROE sem melhorar nada
Uma lista para quem lê o relatório dos outros, ou o próprio:

1. Distribuir patrimônio ou recomprar ações. O lucro cai um pouco; o denominador cai muito.
2. Vender um prédio e registrar o ganho. Procure "itens não recorrentes".
3. Reduzir a provisão para perdas. O lucro de hoje sobe; a perda chega depois. O tema está em [aula:perdaesperada].
4. Trocar ativo de risco baixo por outro de risco alto com o mesmo peso na regra.
5. Baixar o ágio de uma compra ruim. O prejuízo suja um ano e melhora todos os seguintes, porque o patrimônio encolheu.
6. Cortar o que só faz falta depois: treinamento, manutenção de sistemas, controles.

O quinto item é o mais curioso. Reconhecer um erro grande **melhora** o indicador futuro. Quem assume um banco costuma limpar o balanço no primeiro ano, e o ROE dos anos seguintes agradece. A lista é da aula, montada com os mecanismos discutidos acima.

# agora
## Exercícios, da divisão à decisão
::: exercicio 1. O aporte de dezembro
Um banco fictício tem 200 milhões de patrimônio de janeiro a novembro e recebe 100 milhões em 1º de dezembro. O lucro do ano é de 30 milhões. Calcule o ROE pela média de início e fim e pela média dos doze meses. Qual você poria no relatório?
:::

::: solucao
Pela média de início e fim: (200 + 300) ÷ 2 = 250, e 30 ÷ 250 = 12,0%. Pela média mensal: (11 × 200 + 300) ÷ 12 = 208,3, e 30 ÷ 208,3 = 14,4%. A segunda descreve melhor o ano, porque o dinheiro novo trabalhou um mês. O relatório deve trazer a média mensal, dizer isso em nota e avisar que o próximo ano começa com 300: para repetir 14,4%, o lucro terá de ir a 43,2 milhões. A frase sobre o futuro é a que o conselho precisa ouvir.
:::

::: exercicio 2. O dia em que a dívida para de ajudar
Um banco rende 5,2% sobre os ativos antes dos juros, depois do imposto. Tem 8% de patrimônio e paga 4,5% pela dívida, também depois do imposto. Calcule o ROE. Depois, calcule de novo com o custo da dívida em 5,5%. O que mudou no papel da alavancagem?
:::

::: solucao
$D/E = 92/8 = 11{,}5$. No primeiro caso, ROE $= 5{,}2 + 11{,}5 \times (5{,}2 - 4{,}5) = 13{,}25\%$. No segundo, $5{,}2 + 11{,}5 \times (5{,}2 - 5{,}5) = 1{,}75\%$. Um ponto a mais no custo do dinheiro tirou 11,5 pontos do ROE. Com o custo a 4,5%, cada real a mais de dívida ajudava os donos. A 5,5%, atrapalha: um banco igual e sem dívida nenhuma renderia 5,2%. A alavancagem não é boa nem má. Ela aumenta a diferença que encontra, no sinal em que ela estiver.
:::

::: exercicio 3. Decomponha a comemoração
O ROE de um banco foi de 12% para 14%. O ROA passou de 1,0% para 0,9%. Ache as duas alavancagens e reparta a variação em efeito do ROA, efeito da alavancagem e efeito conjunto. Escreva a manchete honesta.
:::

::: solucao
Alavancagens: 12 ÷ 1,0 = 12 e 14 ÷ 0,9 = 15,56. Efeito do ROA: −0,1 × 12 = −1,2. Efeito da alavancagem: 1,0 × 3,56 = +3,56. Conjunto: −0,1 × 3,56 = −0,36. Soma: +2,0. Manchete: "Rendemos menos por real aplicado e usamos mais dinheiro emprestado; o retorno dos donos subiu dois pontos, e o risco deles também". Falta investigar por que o ROA caiu: margem, despesa, perdas ou uma mudança na mistura dos ativos.
:::

::: exercicio 4. O preço de um depósito novo
Um banco tem 600 milhões em depósitos a prazo, a 9%. Para captar mais 150, precisa pagar 9,5% a todos. O mercado entre bancos oferece os mesmos 150 a 11%. Qual fonte é mais barata? O que muda se o banco puder pagar 9,5% só para dinheiro novo?
:::

::: solucao
Hoje, o banco paga 54 milhões. Com 750 a 9,5%, paga 71,25. O dinheiro novo custa 17,25 ÷ 150 = 11,5%. O mercado entre bancos, a 11%, é mais barato em juros. Se só o dinheiro novo receber 9,5%, o custo cai para 9,5% e o depósito vence.

Duas considerações fora da conta. O depósito de clientes tende a ficar mais tempo que o empréstimo entre bancos, e isso tem valor, como mostra [aula:liquidez]. E a oferta "só para dinheiro novo" pune quem é fiel; clientes antigos descobrem, tiram o dinheiro e voltam como novos. O 9,5% exclusivo dura até a primeira conversa em família.
:::

::: exercicio 5. A tarifa que muda o custo
Uma conta digital tem 2 milhões de clientes, saldo médio de 300 reais e zero de juros. Manter cada conta custa 36 reais por ano e rende 12 reais em tarifas. Qual é o custo completo dessa captação? A partir de que saldo médio ela empata com um título a 10%?
:::

::: solucao
O custo líquido por conta é 36 − 12 = 24 reais. Dividido por 300, dá 8,0%. O saldo total é de 600 milhões. Para empatar com 10%, o saldo médio seria 24 ÷ 0,10 = 240 reais. Com saldo médio de 200, custaria 12% e o título sairia mais barato.

A conclusão apressada seria fechar as contas de saldo pequeno. A conta mostra o custo **médio** por cliente. O custo que some quando uma pessoa sai é muito menor, porque a maior parte do gasto é fixa. E há clientes que hoje têm 50 reais e amanhã recebem salário ali. Decidir por saldo exclui primeiro quem tem menos.
:::

## Um caso de qualificação: dois bancos, uma meta e um conselho dividido
::: exercicio 6. A meta de ROE do Banco Alameda
O conselho do Banco Alameda, fictício, vai votar uma meta de ROE de 18% e um bônus ligado a ela. Você tem dez dias para escrever um parecer de duas páginas. Dados, todos inventados, em milhões:

| | Ano 1 | Ano 2 | Ano 3 |
|---|---|---|---|
| Lucro líquido | 15 | 17 | 20 |
| Ativos médios | 1.000 | 1.250 | 1.600 |
| Patrimônio médio | 100 | 106 | 114 |
| Perdas de crédito sobre empréstimos | 3,0% | 2,4% | 1,9% |
| Conta-corrente no total captado | 56% | 47% | 36% |
| Crédito imobiliário para construtoras | 8% da carteira | 17% | 29% |

Outros fatos. Concorrentes do mesmo porte relatam 17% a 19%. A direção diz que as perdas caíram "porque o novo modelo de crédito é melhor". A diretora de riscos discorda, e diz que contrato novo ainda não teve tempo de atrasar. Um acionista com 30% pede a meta. O sindicato quer saber se a meta implica cortes. O regulador perguntou, por carta, como a remuneração considera o risco.

Trate destes pontos: (1) o que aconteceu com o ROE e por quê; (2) o que explica a queda das perdas; (3) o que a captação está dizendo; (4) você recomenda a meta? Com que condições?
:::

::: solucao Uma resposta defensável, comentada
**(1) ROE.** 15,0%, 16,0% e 17,5%. O ROA caiu: 1,50%, 1,36% e 1,25%. A alavancagem subiu: 10,0, 11,8 e 14,0. O retorno dos donos melhorou com o negócio rendendo menos por real. Dos 2,5 pontos ganhos em dois anos, o ROA tirou 2,5 e a alavancagem somou 6,1, com efeito conjunto de −1,0. Os 18% pedidos estão a meio ponto, e o caminho mais curto para eles é alavancar mais.

**(2) Perdas.** As duas explicações cabem nos dados. Carteira que cresce 25% a 28% ao ano tem sempre muito contrato novo, e o denominador cresce antes das perdas. Isso derruba a taxa sem que nada tenha melhorado. O teste é olhar cada **safra**: dos contratos feitos no ano 1, quantos atrasaram até o décimo segundo mês, e como isso se compara com os do ano 2 na mesma idade. Sem esse dado, "o modelo é melhor" é uma hipótese. A concentração em construtoras, de 8% a 29%, aponta para risco que ainda não apareceu, e lembra o caminho do HBOS.

**(3) Captação.** A fonte sem juros perde espaço todo ano. O banco cresce com dinheiro que cobra a taxa do dia. O ROA menor pode vir daí. Se o juro subir, a margem aperta. O crescimento está sendo comprado, e o comprador é o próprio balanço.

**(4) Recomendação.** Não aprovar a meta como está. Propor um conjunto: ROE acima de um custo de capital estimado em faixa, e revisto todo ano; ROA que não caia; limite de alavancagem e de concentração em construtoras; perdas medidas por safra. Bônus com parte adiada por anos e sujeita a redução se as safras piorarem. **Preço da escolha:** crescimento menor e um acionista contrariado, que pode vender. **Revisão:** em seis meses, com os dados de safra. Se eles mostrarem que o modelo melhorou, o argumento da direção ganha força, e a meta pode voltar à mesa.

**Outra resposta também se sustenta:** aprovar 18% com teto de alavancagem de 14 e concentração limitada. Obriga a direção a ganhar pelo ROA, que teria de ir a 1,29%. É mais fácil de negociar com o acionista e mais arriscada, porque uma meta com teto convida a procurar risco onde o teto não olha.

**Resposta fraca:** comparar 17,5% com os 17% a 19% dos concorrentes e concluir que o banco está na média.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Decomposição | Diz que o ROE subiu | Separa ROA e alavancagem | Quantifica cada efeito e liga à meta |
| Perdas | Aceita a melhora | Levanta a dúvida da diretora | Pede dados por safra e diz o que mudaria a conclusão |
| Captação | Não menciona | Nota a queda da conta-corrente | Liga a fonte ao ROA e ao risco de juro |
| Pessoas | Ignora o sindicato | Cita cortes | Mostra que a meta pode ser batida cortando o que protege o banco |
| Decisão | "Depende" | Recomenda com condição | Dá preço, revisão e alternativa defensável |

## Da folha ao microfone
::: exercicio 7. As três perguntas da ligação
Você é Iara e foi chamada para a conversa com analistas. Responda, em até três frases cada: (a) "o atraso é culpa da área de tecnologia?"; (b) "a data nova é garantida?"; (c) um analista escreve só para você: "extraoficialmente, passa de dez meses?". Depois, reescreva sem adjetivos: "seguimos com robusta execução da nossa inovadora jornada digital".
:::

::: solucao Uma resposta defensável, comentada
**(a)** "Subestimamos o número de regras do sistema antigo, e a decisão de seguir com aquele prazo foi da direção. Mudamos a forma de medir: agora contamos regras testadas, e não telas prontas." Nenhum nome, nenhuma área entregue.

**(b)** "Não. É a melhor estimativa, com 60% das regras testadas. Em junho vocês terão o número de novo, e o que faremos se ele estiver abaixo de 85%."

**(c)** "Não trato disso em separado. O que temos a dizer foi publicado para todos hoje." E avise Renata da mensagem, no mesmo dia. Responder "não, fique tranquilo" já seria dar uma informação só a ele.

**A frase.** "Concluímos 3 das 5 etapas da troca do sistema de contas. A quarta está nove meses atrasada."

**Critérios de correção (10 pontos).** Assume sem apontar um culpado (3). Dá uma estimativa com o que a sustenta e o que a derrubaria (3). Recusa a informação reservada e avisa quem cuida disso (3). Troca cada adjetivo por um fato (1).
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** No Brasil, o ROE de um banco antes de um período de estresse ajuda a prever a queda dele durante o estresse, depois de descontar a alavancagem?

**Por que vale.** O resultado de Meiselman e colegas é para os Estados Unidos. O Brasil tem juro mais alto, captação que acompanha a taxa do dia e forte presença de bancos públicos e cooperativas.

**Dado.** As demonstrações trimestrais que o Banco Central publica por instituição, no portal IF.data. Períodos de estresse definidos antes da análise: por exemplo, 2015 e 2016, 2020 e 2025.

**Método.** Para cada período, ROE médio dos quatro trimestres anteriores, ROA, alavancagem, tamanho e tipo de controle. Resultado: variação do ROA e aumento das provisões durante o estresse. Regressão dentro de cada período, com e sem a alavancagem. Registre o plano antes de abrir os dados.

**Ameaças à validade.** Bancos que quebraram ou foram comprados somem da base, e são justamente os que mais importam: inclua-os até a última data. Mudanças de regra contábil, como a de 2025 para perdas esperadas, quebram a série. Poucos episódios de estresse limitam a conclusão, por maior que seja o número de bancos.

**O que faria você mudar de ideia.** Se o efeito sumir ao controlar pelo tipo de instituição, o ROE está marcando modelo de negócio, e não risco.

# lembrar
## O que está em disputa
**O ROE deve sair da mesa?** Haldane propôs trocar a meta de ROE pela de ROA, que cobre o balanço inteiro e não é inflada pela dívida [@haldane2011, p. 13]. O estudo do Banco Central Europeu preferiu manter o ROE acompanhado de outras medidas e o descreveu como ferramenta de comunicação com o mercado, mais do que como referência de desempenho [@ecb2010, p. 6]. O mesmo estudo mostra o limite do ROA: nos bancos de investimento, ele subiu desde 2003 e também não avisou da crise [@ecb2010, p. 19]. O HBOS concorda com o segundo lado. Nenhuma razão entre lucro e balanço mede a qualidade do que está dentro do balanço.

**Quanto do lucro bancário é competência?** Lucro alto pode ser boa gestão, poder de mercado, risco ainda não cobrado ou proteção pública. O número não traz etiqueta. A separação exige olhar vários anos, incluindo um ruim.

**A captação barata vai continuar existindo?** Pagamento instantâneo e transferência pelo celular reduziram o trabalho de trocar de banco. Se a cliente passa a mover o saldo toda semana, a fonte sem juros encolhe, e com ela uma parte do ROE. Os estudos sobre o Pix e sobre as plataformas mostram movimentos diferentes, e nenhum fecha a questão.

## Três perguntas abertas e como investigar cada uma
::: aberto Como pagar quem dirige um banco sem premiar o risco?
**Por que está aberta:** o levantamento de 2026 encontrou evidência a favor do adiamento, evidência que não conclui sobre o limite de bônus e quase nenhum uso de medidas ajustadas ao risco [@gelos2026, p. 32, 37].
**Método:** comparar bancos obrigados a mudar o prazo de pagamento com bancos que já cumpriam a regra, antes e depois.
**Dado:** contratos de remuneração publicados e medidas de risco que não dependam do próprio banco.
**Ameaça:** bancos podem trocar bônus por salário fixo, e o risco muda por outro caminho.
**O que mudaria a conclusão:** se o efeito existir só onde a supervisão é forte, o mérito é da supervisão.
:::

::: aberto Quanto vale a relação com quem deposita?
**Por que está aberta:** duas equipes respeitadas chegam a sinais opostos para o efeito do juro sobre esse valor [@drechsler2019; @demarzo2024, p. 3-5].
**Método:** acompanhar, por conta e não por banco, quanto do saldo sai em cada alta de juro, separando quem tem alternativa no celular.
**Dado:** dados de contas com identidade protegida, com autorização e finalidade declarada.
**Ameaça:** clientes que saíram antes do início do estudo não aparecem.
**O que mudaria a conclusão:** se os depósitos encolherem de forma permanente depois de uma alta, a hipótese de crescimento da segunda equipe perde força.
:::

::: aberto O ROE avisa de crises em sistemas com pouca concorrência?
**Por que está aberta:** quem defende o ROE como alarme diz que o método é mais adequado a mercados competitivos [@meiselman2023, p. 5].
**Método:** repetir o teste em países com graus diferentes de concentração, sempre comparando bancos do mesmo país.
**Dado:** demonstrações públicas e retornos de ações nos dias ruins.
**Ameaça:** poucos bancos com ação em bolsa em cada país.
**O que mudaria a conclusão:** se o sinal sumir onde a concentração é alta, o ROE de um banco brasileiro grande diz menos sobre risco do que o de um americano médio.
:::

## Leve isto para a segunda-feira
Quando alguém mostrar um ROE, faça cinco perguntas, nesta ordem:

1. Sobre qual patrimônio: médio, do fim do ano, com ou sem ágio?
2. O que mudou, o ROA ou a alavancagem? Quanto de cada um?
3. Qual foi o pior ano dos últimos dez?
4. De onde vem o dinheiro, quanto custa o **próximo** real e quanto da fonte barata pode ir embora?
5. Quem ganha bônus com este número, e quando recebe?

Para quem cuida de dados, cada pergunta é um requisito: saldos médios mensais e não só o fechamento, ágio em campo próprio, histórico que não é reescrito, curva de custo marginal com data, e a definição de ROE guardada junto do número.

**Quando não usar.** O ROE não serve para avaliar uma equipe, um produto pequeno ou um canal: exige repartir patrimônio, e a repartição decide o resultado antes da análise. Não serve para comparar uma cooperativa com um banco comercial. E não serve para decidir onde pôr as economias de ninguém: esta aula ensina a ler um indicador, e a escolha de investimento pede uma pessoa habilitada, que conheça o caso.
