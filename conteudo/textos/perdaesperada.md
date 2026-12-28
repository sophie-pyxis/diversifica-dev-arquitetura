# ideia
## A provisão muda a data da perda, e não o tamanho dela
A primeira passada acompanhou a Lia por três degraus. O que muda de um degrau para outro é o **momento** em que o banco admite a perda. Se a Lia deixar de pagar e o banco recuperar 300 reais, a perda será de 700 em qualquer regra contábil do mundo. As regras discordam sobre quando esses 700 aparecem no resultado: aos poucos e antes, ou de uma vez e depois. O Federal Reserve diz isso com todas as letras ao explicar a norma americana: ela não altera o total de perdas que será reconhecido, e altera a antecedência [@loudis2021].

Parece pouco. A data importa porque decisões são tomadas no meio do caminho. Entre janeiro e maio, o Banco Alameda pode distribuir lucro, pagar bônus, emprestar mais para costureiras e dizer ao mercado que vai bem. Se a perda provável estiver fora das contas, todas essas decisões usam um número alto demais.

::: definicao Perda de crédito esperada
É a média das perdas possíveis, ponderada pela chance de cada uma e trazida a valor de hoje. Uma perda é a diferença entre o que o contrato prometia e o que o banco espera receber. Por isso existe perda mesmo quando se espera receber tudo, se for com atraso: o dinheiro de depois vale menos. É assim que a versão brasileira da norma internacional, o CPC 48, define o termo [@cpc48].
:::

A mesma norma avisa que a perda esperada em 12 meses costuma ser mal entendida. Ela não é o dinheiro que vai faltar nos próximos 12 meses, nem a perda dos clientes que o banco acha que vão parar. É a perda **da vida inteira** causada por calotes que comecem nos próximos 12 meses, multiplicada pela chance de eles começarem [@cpc48]. Na folha da Lia, os 60% perdidos em janeiro incluem tudo o que o banco deixaria de receber depois, por mais anos que a cobrança levasse.

## A provisão não é dinheiro guardado
A palavra "reserva" engana quase todo mundo, e a analogia do telhado ajuda a enganar. Quando Edna lança 18 reais de provisão, nenhuma nota vai para um cofre. Acontecem duas anotações: uma despesa de 18 no resultado e uma redução de 18 no valor pelo qual o empréstimo aparece no balanço. O crédito da Lia, que devia valer 1.000, passa a valer 982.

A consequência é prática. Provisão não paga conta. Um banco pode ter provisão enorme e nenhum dinheiro em caixa. A defesa contra a falta de caixa é outra, tratada em [aula:liquidez]. O que a provisão faz é impedir que o banco trate como lucro, e distribua, um dinheiro que provavelmente não virá. Ela protege contra o otimismo, e não contra a corrida aos caixas.

## Como o mundo passou a esperar a perda acontecer, e depois mudou de ideia
Até 2017, a norma internacional trabalhava com **perda incorrida**: o banco só reconhecia a perda depois de um fato que a comprovasse, como um atraso longo. A regra tinha uma boa intenção. Ela tirava das diretorias a liberdade de engordar provisões nos anos bons para usá-las nos ruins e apresentar lucros sempre lisos.

Kees Camfferman, historiador da contabilidade, foi aos documentos de 1998 a 2003, quando a regra nasceu. Segundo o resumo do artigo, quase ninguém enxergava ali uma escolha entre "incorrida" e "esperada". As duas palavras viraram bandeiras opostas mais tarde, e a confusão da época complicou o debate [@camfferman2015]. É um lembrete útil: a história de que os contadores "não pensaram no futuro" foi contada depois da crise, por quem já sabia o final.

A crise de 2007 a 2009 mostrou o outro lado. Os bancos americanos chegaram a ela com pouca provisão, aumentaram-na no meio da recessão, e o pico veio por volta de 2010, com a recessão encerrada [@loudis2021]. "Pouco e tarde demais" virou o resumo oficial do problema. A resposta foram duas normas:

- a **IFRS 9**, internacional, publicada em 2014 e válida desde 2018, com três estágios [@iasb2024, p. 6];
- a **CECL**, americana, válida para os maiores bancos desde janeiro de 2020, sem estágios: a perda da vida inteira entra no primeiro dia [@loudis2021].

O Brasil fez um terceiro caminho. Desde 2000, a Resolução 2.682 mandava classificar cada crédito em nove níveis, de AA a H, com percentuais de 0% a 100%. O atraso fixava o melhor nível que ainda se podia usar, e o banco devia considerar também a situação do cliente [@cmn2682]. Era um modelo misto: metade regra de atraso, metade julgamento. A Resolução CMN 4.966, de 2021, substituiu esse sistema a partir de janeiro de 2025 e aproximou o país da IFRS 9 [@cmn4966].

## A Espanha tentou uma terceira ideia, e ela foi medida
Entre "esperar acontecer" e "prever o que vem" existe outro caminho: guardar uma quantia fixa nos anos bons, sem prever nada, e soltá-la nos ruins. A Espanha fez isso a partir de 2000, com a **provisão dinâmica**. Todo ano o banco reconhecia uma perda média de longo prazo, houvesse calote ou não. Quando a crise chegou em 2008, quem tinha juntado mais usou mais.

Gabriel Jiménez, Steven Ongena, José-Luis Peydró e Jesús Saurina seguiram empresa por empresa no cadastro espanhol. Nos anos bons, a regra não fez diferença para as empresas, que trocavam de banco sem dificuldade. Na crise, fez muita. Um ponto percentual a mais de provisão acumulada correspondeu a um crédito cerca de 10 pontos maior, a mais emprego e a uma chance 1 ponto maior de a empresa sobreviver, na versão de trabalho de 2015 [@jimenez2017, p. 6]. A versão publicada revisou os números sem mudar a direção.

O caso tem dois lados. A provisão dinâmica suavizou o crédito. Não impediu a crise bancária espanhola, porque o que foi guardado era pequeno diante do que se perdeu em imóveis. E ela incomodava os contadores: reconhecer uma perda que não se liga a nenhum empréstimo tira do balanço a função de descrever os empréstimos. A norma internacional recusou esse caminho e escolheu a previsão. Ficou com um problema que a Espanha não tinha, o de que previsões pioram todas ao mesmo tempo.

## Quatro sistemas, uma mesma cliente
Vale ver a diferença sobre o mesmo empréstimo de 1.000 reais, sem garantia. Os valores da linha "modelo do Alameda" são os inventados da folha. Os outros saem das normas.

| Sistema | Em dia | 45 dias | 95 dias |
|---|---|---|---|
| Resolução 2.682, piso por atraso | 0 a 5 | 30 | 300 |
| Modelo próprio, três estágios | 18 | 108 | 700 |
| Piso simplificado, bancos menores | 19 | 150 | 534 |
| Piso para todos, já inadimplente | não há | não há | 500 |

A primeira linha supõe nível AA ou A quando em dia. A terceira e a quarta usam a carteira C5, de crédito pessoal sem garantia, da Resolução BCB 352 [@bcb352]. Três coisas chamam a atenção. O sistema antigo quase não reagia aos 45 dias. O modelo próprio é o que mais depende da opinião do banco. E o Brasil manteve um **piso**, que a norma internacional não tem: por melhor que seja o argumento, o crédito pessoal com mais de 90 dias não pode ter provisão abaixo de metade.

## O que a mudança melhorou, com evidência
Uma regra que pede previsão desperta desconfiança, com razão. Vale registrar o que a pesquisa encontrou a favor. Germán López-Espinosa, Gaizka Ormazabal e Yuki Sakasai estudaram bancos importantes de 74 países. Segundo o resumo, a provisão pela perda esperada prevê **melhor** o risco futuro do banco que a provisão pela perda incorrida. O mercado reagiu à informação: anúncios de impacto maior na adoção vieram com queda das ações. E a vantagem vem justamente da parte nova, a provisão sobre créditos que ainda não pararam de pagar [@lopez2021].

O achado combina com o papel do estágio 2. Quando funciona, ele é a única linha do balanço que fala do que ainda não aconteceu. A parte "Quebre de propósito" examina quantas vezes ele funciona.

## Para quem o balanço é escrito
Por trás da discussão técnica existe uma disputa sobre o leitor. O **contador** escreve para quem investe e quer saber quanto o banco vale hoje. O número deve ser neutro: errar para cima é tão ruim quanto errar para baixo. O **supervisor** cuida de quem depositou e prefere que o erro, se houver, seja para o lado da prudência.

Os dois leem a mesma provisão. Novotny-Farkas examinou essa convivência na Europa e deixou um aviso para cada lado. O supervisor ajuda quando cobra critério e consistência. Se intervém demais, põe um viés de prudência na contabilidade e estraga a informação de quem investe. E lembra que, nos países onde a regra antiga já dava liberdade para olhar o futuro, ela nem sempre foi usada para informar perdas esperadas: serviu para formar reservas [@novotny2016].

O Brasil resolveu a convivência empilhando as duas vontades. A estimativa do banco fala com o investidor. O piso fala com o supervisor. Vale a maior. Funciona, e tem um custo de leitura: quando a provisão é igual ao piso, o leitor não sabe se o banco concorda com ele ou se foi obrigado. Por isso a norma manda registrar em separado a parte que excede o piso [@bcb352]. É uma linha curta, no fim de uma nota longa, e talvez a mais informativa do balanço.

## Cinco vizinhos que respondem a outras perguntas
| Conceito | Pergunta | Onde estudar |
|---|---|---|
| Perda esperada | Quanto este crédito perde, em média? | [aula:bancocredito] |
| Provisão | Quanto disso já está no resultado? | esta aula |
| Capital | E se o ano for muito pior que a média? | [aula:bancocapital] |
| Preço | Quanto cobrar para a média compensar? | [aula:bancocredito] |
| Inadimplência | Quanto está parado há mais de 90 dias? | [aula:bancocredito] |

A confusão mais cara é entre as duas primeiras linhas e a última. A inadimplência olha para trás e conta. A provisão olha para a frente e estima. Um banco pode ter inadimplência estável e provisão subindo, porque percebeu alguma coisa. É exatamente para isso que ela existe.

# imagine
## O que o telhado mostra e o que ele esconde
**Onde acerta.** O telhado é o mesmo e o que se sabe dele mudou. A mancha não derrubou nada. Ela obrigou a família a olhar mais longe: do próximo ano para todos os consertos que podem vir. É a passagem do estágio 1 para o 2, em que o prazo da pergunta se estica.

**Onde engana, primeiro.** A família separa dinheiro de verdade. O banco registra uma despesa. Se a comparação fosse exata, a família escreveria em um caderno "esta casa vale menos do que eu dizia" e pararia de prometer a festa que pagaria com a diferença.

**Onde engana, depois.** Um telhado não sabe que foi classificado. A Lia sabe, ou sente. No estágio 2, o banco pode cortar o limite, recusar a renovação ou ligar oferecendo ajuda. Cada uma dessas atitudes muda a chance de ela pagar. A classificação mexe com o que está sendo classificado.

**O que esconde.** A família dona da casa vê a mancha e decide sozinha. No banco, quem vê a mancha é o Tobias, quem calcula é a Nadir, quem lança é a Edna, e quem prefere que ela seja pequena é a diretoria, no fim do trimestre. A história da provisão é também a história de um recado que precisa atravessar quatro mesas sem encolher.

# preveja
## O salto de 18 para 108 soma dois saltos
Quem erra a previsão da folha costuma responder 18 ou 700: "ela ainda não deixou de pagar" ou "já era". O 108 surpreende porque parece grande demais para 45 dias. Decompor o número tira a surpresa.

Suponha que o empréstimo dure três anos com saldo parado, e que em janeiro a chance de calote fosse 3% em cada ano. Olhando os três anos, a chance somada seria 8,7%, e a perda, 52 reais. Em março, com o atraso e o cliente perdido, as chances passam a 9%, 6% e 4%. A soma vai a 17,9%, e a perda, a 107. A folha arredondou.

| Passo | Provisão | O que mudou |
|---|---|---|
| Janeiro, um ano à frente | 18 | |
| O mesmo risco, vida inteira | 52 | O **prazo** da pergunta: mais 34 |
| O risco novo, vida inteira | 107 | O **risco**: mais 55 |

Mais de um terço do salto não vem de nada que a Lia tenha feito. Vem da regra, que troca o horizonte quando o risco sobe. Esse degrau tem nome na literatura, efeito penhasco, e volta na parte "Quebre de propósito".

## A média dos cenários não é o cenário médio
A segunda previsão que falha acontece na sala do comitê. A norma pede um valor ponderado pela probabilidade, considerando mais de um resultado possível [@cpc48]. A tentação é calcular a perda no cenário central e chamar de esperada. O programa compara, com números inventados.

```python rodar
cenarios = [("bom", 0.3, 0.02, 0.50), ("central", 0.5, 0.03, 0.60), ("ruim", 0.2, 0.09, 0.75)]
total = 0.0
for nome, peso, chance, parte in cenarios:
    perda = 1000 * chance * parte
    total += peso * perda
    print(f"{nome:8} perda {perda:5.1f} soma {peso * perda:5.1f}")
print(f"cenario central sozinho: {1000 * 0.03 * 0.6:.1f}")
print(f"media dos tres:          {total:.1f}")
```

O cenário central dá 18. A média dos três dá 25,5, ou 42% a mais. Ninguém exagerou. A perda cresce mais no cenário ruim do que diminui no bom, porque chance e parte perdida pioram juntas. Quando a perda é uma curva que acelera, a média das perdas fica acima da perda da média.

::: teorema Desigualdade de Jensen, no crédito
Se a perda $L(z)$ é uma função convexa do estado da economia $z$, então $\mathbb{E}[L(z)] \ge L(\mathbb{E}[z])$.
:::

::: demonstracao
Seja $m = \mathbb{E}[z]$. Uma função convexa fica acima de qualquer reta de apoio: existe uma inclinação $b$ tal que $L(z) \ge L(m) + b\,(z - m)$ para todo $z$. Tome a média dos dois lados. O último termo some, porque $\mathbb{E}[z - m] = 0$. Resta $\mathbb{E}[L(z)] \ge L(m)$.
:::

O Banco Central Europeu encontrou esse erro com roupa de modelo sofisticado. Alguns bancos resumiam riscos novos, como energia ou guerra comercial, em um ajuste do PIB futuro. O supervisor criticou o atalho: o PIB pode nem cair, e certas empresas exportadoras quebram assim mesmo. Tratar todos pela média ignora a curva e **subestima** a perda [@ecb2024, p. 9 e 11].

## A régua antiga continua na cabeça
Há uma terceira previsão, esta sobre pessoas. Quando a regra muda, o julgamento muda junto? José Alves Dantas, Matheus Soares e Denis Simões compararam 41 bancos brasileiros que publicavam contas nos dois padrões, de 2009 a 2020. Esperava-se que a perda esperada da IFRS 9 ficasse acima da provisão da regra brasileira. Ficou, e por uma diferença sem relevância estatística. Os autores sugerem um **efeito de ancoragem**: ao estimar livremente, os bancos pararam perto do número que a Resolução 2.682 já dava [@dantas2023].

A ancoragem é um velho conhecido da psicologia: o primeiro número visto puxa os seguintes. O estudo não observou ninguém decidindo, então a explicação é uma leitura dos autores, e outra é possível: a regra antiga talvez já fosse uma boa estimativa. Para quem chega em 2026, o teste custa pouco e quase ninguém faz. Peça a estimativa do modelo antes de mostrar o valor do trimestre passado.

::: experimento Meça a âncora na sua equipe
Prepare a ficha de um cliente fictício. Entregue a metade das pessoas com a frase "no trimestre passado, a provisão foi 40" e à outra metade com "foi 160". Peça a cada uma, em silêncio, a provisão de hoje. Compare as médias dos dois grupos. Se elas se afastarem, a frase inicial está trabalhando no lugar da ficha. Com dez pessoas o resultado serve para conversar, e não para concluir.
:::

# rodar
## A conta completa, ano a ano
A folha da Lia multiplicou três números. Para um contrato de vários anos, a multiplicação se repete a cada ano, com um cuidado: só pode deixar de pagar no segundo ano quem não deixou no primeiro.

Chame de $h_k$ a chance de calote no ano $k$, para quem chegou até ele. A chance de chegar é o produto dos anos sem problema, $S_{k-1} = (1-h_1)(1-h_2)\cdots(1-h_{k-1})$. Seja $\lambda_k$ a parte perdida, $E_k$ o saldo devido e $j$ a taxa de juros efetiva do contrato. Então:

$$ \text{PCE}_{\text{vida}} = \sum_{k=1}^{n} \frac{S_{k-1}\; h_k\; \lambda_k\; E_k}{(1+j)^k} \qquad\qquad \text{PCE}_{12\text{m}} = \frac{h_1\, \lambda_1\, E_1}{1+j} $$

A segunda fórmula é a primeira parcela da primeira. A norma manda descontar com a taxa efetiva do próprio contrato [@cpc48].

```python rodar
def perda(chances, parte, saldos, juros):
    vivo, linhas = 1.0, []
    for ano, (h, saldo) in enumerate(zip(chances, saldos), 1):
        cai = vivo * h
        valor = cai * parte * saldo / (1 + juros) ** ano
        linhas.append((ano, vivo, cai, valor))
        vivo -= cai
    return linhas


antes, depois = [0.03, 0.03, 0.03], [0.09, 0.06, 0.04]
iguais, parcelas = [1000] * 3, [1000, 667, 333]
casos = [("igual aos 1.000 da folha", iguais, 0.0), ("com parcelas e juros de 20%", parcelas, 0.2)]
for nome, saldos, juros in casos:
    a = [x[3] for x in perda(antes, 0.6, saldos, juros)]
    d = [x[3] for x in perda(depois, 0.6, saldos, juros)]
    print(nome)
    print(f"  12 meses, risco antigo:   {a[0]:6.1f}")
    print(f"  vida toda, risco antigo:  {sum(a):6.1f}")
    print(f"  vida toda, risco novo:    {sum(d):6.1f}")
```

O primeiro bloco repete a folha. O segundo traz o mundo real: a Lia paga parcelas, e o saldo cai de 1.000 para 667 e 333. A perda da vida inteira, com o risco novo, desce de 107 para 64. A folha estava certa no raciocínio e alta no número, porque supôs saldo parado e juro zero.

::: teorema A passagem ao estágio 2 nunca diminui a provisão, se o risco não cai
Com as mesmas chances, perdas e saldos, $\text{PCE}_{\text{vida}} \ge \text{PCE}_{12\text{m}}$. A diferença é zero quando o contrato termina em até 12 meses.
:::

::: demonstracao
Todas as parcelas da soma são maiores ou iguais a zero, porque chances, perdas, saldos e fatores de desconto não são negativos. A soma de todas é, portanto, maior ou igual à primeira. Se $n = 1$, a soma só tem a primeira parcela, e as duas coincidem.
:::

A segunda frase tem uso prático. Para cartão rotativo e capital de giro de seis meses, mudar do estágio 1 para o 2 quase não mexe na conta, a não ser pelo risco. Para um financiamento de imóvel de trinta anos, a troca do horizonte pode multiplicar a provisão. O penhasco cresce com o prazo.

```svg alt="Pares de barras: contrato de 1 ano, 18 e 18; de 3 anos, 18 e 52; de 10 anos, 18 e 158" legenda="Provisão para 1.000 reais. A distância entre as barras é o salto que a troca de estágio provoca sem que o risco mude."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">O mesmo risco, prazos diferentes</text><text x="200" y="48" font-size="15" text-anchor="middle" fill="#a9b7c6">chance de 3% ao ano, perda de 60%, saldo parado</text><path d="M40 232H380" stroke="#64748b" stroke-width="2"/><rect x="62" y="215.4" width="34" height="16.6" rx="3" fill="#34d399"/><text x="79" y="208.44" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">18</text><rect x="102" y="215.4" width="34" height="16.6" rx="3" fill="#facc15"/><text x="119" y="208.44" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">18</text><text x="99" y="252" font-size="15" text-anchor="middle" fill="#e6edf3">1 ano</text><rect x="174" y="215.4" width="34" height="16.6" rx="3" fill="#34d399"/><text x="191" y="208.44" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">18</text><rect x="214" y="183.8" width="34" height="48.2" rx="3" fill="#facc15"/><text x="231" y="176.79549599999996" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">52</text><text x="211" y="252" font-size="15" text-anchor="middle" fill="#e6edf3">3 anos</text><rect x="286" y="215.4" width="34" height="16.6" rx="3" fill="#34d399"/><text x="303" y="208.44" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">18</text><rect x="326" y="87.1" width="34" height="144.9" rx="3" fill="#facc15"/><text x="343" y="80.05811804600029" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">158</text><text x="323" y="252" font-size="15" text-anchor="middle" fill="#e6edf3">10 anos</text><text x="200" y="276" font-size="15" text-anchor="middle" fill="#34d399">verde: 12 meses</text><text x="200" y="296" font-size="15" text-anchor="middle" fill="#facc15">amarelo: vida inteira</text></svg>
```

## A mesma Lia sob três políticas
Ponha lado a lado o que Edna lançaria em cada mês, com os números da folha.

| Despesa do mês | Janeiro | Fevereiro | Março | Maio | Soma |
|---|---|---|---|---|---|
| Só depois do fato | 0 | 0 | 0 | 700 | 700 |
| Três estágios, esperando o atraso | 18 | 0 | 90 | 592 | 700 |
| Três estágios, com a ligação ouvida | 18 | 90 | 0 | 592 | 700 |

As três somam 700. A diferença entre a segunda e a terceira é um mês, e parece mínima. Só que a tabela supõe que a Lia vai parar de pagar de qualquer jeito. O valor de saber em fevereiro está em mudar a última coluna, e não em antecipar a do meio.

Se a carência oferecida a tempo funcionar, a linha passa a ser 18 em janeiro, 54 em fevereiro, com a chance em 12%, e depois **receita**: a provisão volta quando ela retoma os pagamentos e o risco cai. A reversão entra no resultado como ganho. Quem lê só o lucro acha que o banco teve sorte em agosto. Ele teve informação em fevereiro.

Um cuidado com a conta. A linha da carência descreve um caso que deu certo. Em um grupo de clientes como ela, alguns param de pagar apesar da ajuda, e a despesa deles chega mais tarde. A política se julga pela média do grupo, contra um grupo parecido que não recebeu a oferta.

## A mudança conta mais que o nível
Agora entre no ponto que mais confunde. O estágio 2 pergunta se o risco **aumentou desde a concessão**, e não se ele é alto.

::: exemplo Ana e Beto
Ana recebeu o crédito com chance de calote de 0,5% ao ano. Hoje, a chance dela é 2%. Beto recebeu com 6%, e continua com 6%. Os números são inventados.

Ana está no estágio 2: o risco dela quadruplicou. Beto está no estágio 1: o dele é o mesmo. A cliente **menos** arriscada tem a conta mais severa.
:::

Parece injusto e tem lógica. A taxa do Beto já foi calculada para 6%. Todo mês ele paga juros que cobrem esse risco, e nada de novo aconteceu. A taxa da Ana foi calculada para 0,5%. Os juros dela não cobrem 2%, e a diferença é uma perda econômica que surgiu depois do contrato. A norma compara o risco de hoje com o do início, durante todo o prazo esperado, e deixa claro que o critério é a mudança na chance, e não no valor da perda [@cpc48].

O preço dessa lógica é um requisito de dados pesado. O banco precisa guardar a chance estimada **no dia da concessão**, com o modelo da época, por toda a vida do contrato. Quem não guardou terá de reconstruir, e reconstrução é estimativa sobre estimativa. Edward Gaffney e Fergal McCann, do Banco Central da Irlanda, tiveram de fazer exatamente isso para 90% do mercado de hipotecas do país. Consideraram aumento significativo quando a chance atual passava de três vezes a original, quando havia de 31 a 90 dias de atraso ou quando o contrato tinha sido renegociado [@gaffney2019, p. 2-3].

## Quem decide o que é "significativo"?
A norma internacional não dá número. A brasileira dá gatilhos por atraso e uma lista mínima do que considerar: indicadores internos e externos, condições de negócio, reestruturação de outras dívidas e atraso [@cmn4966]. O resto é do banco. Arno Botha e colegas, da África do Sul, chamam a definição de ambígua por natureza e mostram o que ela esconde. Com dados reais de hipotecas, montaram 27 definições diferentes, variando três escolhas: quantos dias de atraso, por quanto tempo o atraso precisa persistir e com que antecedência prever. O método mais usado, comparar a chance atual com um limite arbitrário, foi pior como alarme antecipado que a melhor alternativa deles [@botha2025].

O resultado vem de uma base de dados e de um país. A pergunta que ele deixa serve em qualquer lugar: **quantas pessoas que pararam de pagar passaram antes pelo estágio 2, e com quantos meses de aviso?** Um alarme que dispara junto com o incêndio é uma campainha.

## Uma tabela de passagens faz a conta para a carteira inteira
Um banco não calcula as chances da Lia sozinha. Ele observa milhares de contratos e conta, a cada ano, quantos saem de um estágio e chegam a outro. Suponha estas passagens anuais, inventadas:

| De \ Para | Estágio 1 | Estágio 2 | Estágio 3 |
|---|---|---|---|
| Estágio 1 | 90% | 7% | 3% |
| Estágio 2 | 20% | 62% | 18% |

Comece com 1.000 contratos no estágio 1. Depois de um ano, 30 estão no 3. No segundo, chegam mais 27 vindos do 1 e quase 13 vindos do 2: são 70 no total. No terceiro, 113. A chance de calote em três anos é 11,3%, e não 3 vezes 3%, que daria 9%.

A diferença vem de quem passou pelo estágio 2. Um contrato em dia hoje pode piorar primeiro e parar depois. Um modelo que olha só a passagem direta do 1 para o 3 perde esse caminho. É também por isso que a perda da vida inteira não é a de um ano multiplicada pelo prazo.

A tabela tem uma fraqueza que os números escondem: ela foi contada em anos que já passaram. Se 2027 for diferente, as passagens mudam. Ajustá-las à economia prevista é a parte do trabalho em que a norma mais exige e os dados menos ajudam. Robson Simões, em dissertação na Fundação Getulio Vargas, relacionou a inadimplência brasileira das pessoas a PIB, inflação, desemprego e juros, e apontou o PIB como o fator de maior significância [@simoes2022]. O período vai de janeiro de 2019 a janeiro de 2022: três anos, com uma pandemia no meio e auxílio público. É pouco para separar o efeito do PIB do efeito do auxílio, e é o tamanho de amostra que muitos bancos têm.

## Como saber se a previsão estava certa
Um ano se passou. O modelo previa que 30 de cada 1.000 contratos do estágio 1 parariam de pagar, e 41 pararam. O modelo errou?

Se cada contrato tivesse destino próprio, o número de calotes oscilaria com desvio-padrão de $\sqrt{1.000 \times 0{,}03 \times 0{,}97} \approx 5{,}4$. A chance de ver mais de 40 seria de 3%. Pareceria um erro. Só que os destinos são ligados pela economia, como mostra [aula:bancocredito]. Com a ligação usada lá, de 0,15, noventa por cento dos anos ficam entre 3 e 89 calotes. O 41 não prova nada.

| Hipótese | Faixa de 90% dos anos | O 41 surpreende? |
|---|---|---|
| Destinos separados | 21 a 39 | Sim |
| Ligação fraca, de 0,05 | 11 a 60 | Não |
| Ligação de 0,15 | 3 a 89 | Não |

Isso traz uma notícia ruim para quem valida modelos. **Um ano só quase nunca reprova uma previsão.** Quem quer defender um modelo ruim tem sempre a economia para culpar. Quem quer condenar um bom também.

A saída é testar outras coisas. A **ordem**: os contratos que o modelo chamou de piores foram mesmo os que mais pararam? A ordem depende pouco do ano. O **lado do erro**: em oito trimestres, a previsão ficou abaixo do que aconteceu em sete? Se o modelo fosse neutro, acertar o lado sete ou oito vezes em oito seria raro, com chance de 3,5%. E a **surpresa por grupo**: os 11 calotes a mais vieram espalhados ou de uma cidade só? Espalhados sugerem economia. Concentrados sugerem um grupo malfeito.

## O caminho de volta tem regra própria
A escada também desce, e mais devagar. Do estágio 3 a pessoa não sai porque pagou uma parcela. A Resolução 4.966 exige as quatro condições: nada vencido; pagamentos em dia por tempo suficiente para mostrar melhora; cumprimento das outras obrigações; e evidência de que o resto será pago sem recorrer à garantia [@cmn4966]. Quem sai do 3 entra no 2, e só volta ao 1 se o risco cair ao nível do início.

A assimetria é proposital. Se entrar e sair fosse igual, uma renegociação bem agendada limparia o balanço no último dia do trimestre. O custo recai sobre quem se recuperou de verdade e continua marcado por meses. A norma não fixa quantos: o banco define e documenta. Tobias deveria poder responder à Lia quando ela perguntar "o que eu preciso fazer para isto acabar?".

## A folha que refaz qualquer mês
A última pergunta da primeira passada pediu os dados do motor de provisão. Eis a versão mínima de uma linha, para um contrato em uma data. Os campos são proposta desta aula.

| Campo | Exemplo da Lia | Sem ele, o que não dá para responder |
|---|---|---|
| Data-base e data do cálculo | 31/03, calculado em 02/04 | O que se sabia naquele dia? |
| Cliente único | 0412 | Os outros contratos dela mudaram? |
| Chance na concessão, com versão | 3%, modelo 7 | O risco aumentou em relação a quê? |
| Chance atual, por ano | 9%, 6%, 4%, modelo 9 | De onde vem o 108? |
| Motivo do estágio | perda de cliente, 10/02 | Foi atraso ou informação? |
| Parte perdida e origem | 60%, grupo G4 | A garantia entrou? |
| Cenários e pesos | 30, 50, 20 | A média pesou o ruim? |
| Ajuste manual, autor e validade | nenhum | Quem mexeu, e até quando vale? |

O teste de qualidade é um só: apague o resultado, rode de novo com os dados guardados e compare. Se não der 108, a provisão de março é uma lembrança, e não um cálculo. A ligação disso com o capital e com a agregação de risco está em [aula:capitalarq].

# linhas
## A Resolução 4.966 lida na ordem em que a Lia passou por ela
O texto abaixo foi lido em 28 de dezembro de 2026, já com as alterações da Resolução CMN 5.346, de novembro. Os artigos seguem o caminho do contrato, e não a ordem da norma [@cmn4966].

**Antes de tudo, a provisão nasce com o crédito (artigo 46).** Ela é constituída no reconhecimento inicial, como despesa. O dia mais lucrativo para o comercial, o da concessão, começa com um lançamento negativo.

**Janeiro: estágio 1 (artigos 37 e 47).** Entra aqui o contrato que não é problemático e cujo risco não aumentou de forma significativa. A provisão usa a chance de ele virar problemático em 12 meses, ou no prazo do contrato, se for menor.

**Fevereiro: a ligação (artigos 38 e 39).** O artigo 38 manda considerar mudanças nas condições do negócio, correntes **ou esperadas**, capazes de reduzir a capacidade de pagar. O artigo 39 manda rever o estágio sempre que fatos novos indicarem mudança significativa. A perda do maior cliente da Lia se encaixa nos dois. A anotação na gaveta do Tobias deixou o banco em falta com o próprio regulamento, vinte dias antes de o atraso denunciar.

**Março: 45 dias (artigo 38, parágrafos 7º a 9º).** Passados 30 dias de atraso, o aumento do risco é presumido, haja o que houver. Com evidência consistente e verificável, o banco pode usar até 60. Se perceber que o risco sobe antes de 30, deve usar menos. A porta abre para os dois lados.

**Maio: 95 dias (artigos 3º e 47).** O crédito é problemático, e a provisão trata o calote como certo. A chance vai a 100%, e resta estimar a recuperação, com os custos e os prazos da cobrança (artigo 40).

**Depois: a baixa (artigo 49).** Quando não é mais provável recuperar o valor, o crédito sai do balanço e continua sob controle por pelo menos cinco anos. O efeito disso sobre a taxa de inadimplência está em [aula:bancocredito].

## O arrasto tem uma exceção do tamanho do varejo
O desafio da Rita aplica o parágrafo 5º do artigo 37: se um contrato vai ao estágio 3, todos os da mesma pessoa vão junto, no balancete do mesmo mês. O parágrafo 6º abre uma exceção estreita, para contratos de risco muito inferior por natureza ou finalidade.

Há outra porta, bem mais larga, seis artigos adiante. O artigo 42 permite tratar em conjunto as operações de varejo, administradas de forma massificada, em **grupos homogêneos de risco**. E o artigo 43 diz que o arrasto do artigo 37 **não se aplica** a esses grupos [@cmn4966]. Cartão e crédito pessoal são o exemplo clássico de varejo. Então a Rita pode ficar com 158 reais de provisão, e não 840?

Pode ficar em um valor entre os dois. O mesmo artigo 42 exige que o grupo leve em conta o risco e o estágio dos outros contratos da pessoa. O banco que põe a Rita no grupo de quem está em dia **e** tem cartão com 95 dias de atraso, e mede quantos desse grupo param de pagar, chega a uma chance muito maior que 3%. Se 40 em cada 100 pessoas assim deixarem de pagar o segundo contrato, a provisão dele será $1.000 \times 40\% \times 60\% = 240$ reais, e a soma, 380. Os 40% são inventados.

As três respostas mostram que a informação é a mesma e o caminho muda. Quem leva a pessoa inteira ao estágio 3 usa uma regra. Quem trata em grupo usa uma estimativa, e precisa provar que o grupo é homogêneo. Só uma saída está fechada: ignorar o cartão. Para as três, o sistema precisa saber que os dois contratos são da Rita.

O Comitê de Basileia adota a mesma divisão. Para empresas, o problema de um contrato vale para o cliente todo. Para varejo, pode valer só para o contrato, desde que o estado dos outros seja considerado [@bcbs2017, p. 6-7].

## O piso brasileiro veio do imposto
A Resolução BCB 352 fixa provisões mínimas para créditos com mais de 90 dias, em cinco carteiras. A C1, com imóvel em garantia, começa em 5,5% e sobe 4,5 pontos por mês. A C5, de crédito pessoal sem garantia, começa em 50% e sobe 3,4 pontos [@bcb352]. De onde saíram números tão precisos?

A proposta que originou a regra conta. A Lei 14.467, de 2022, definiu quanto da perda com crédito o banco pode abater do lucro tributável: um fator "A" na entrada da inadimplência e um fator "B" a cada mês. O Banco Central adotou níveis convergentes com os da lei, para aproximar a contabilidade do imposto e reduzir a distância que gera créditos tributários no balanço dos bancos [@bcb2023; @lei14467]. Os números da lei são os do anexo: 0,055 e 0,045 para a primeira carteira, 0,50 e 0,034 para a quinta.

```svg alt="Três linhas de provisão mínima por meses de inadimplência: a de 1999 chega a 100 por cento no mês 3; crédito pessoal vai de 50 a 100 no mês 15; imóvel vai de 5,5 a 100 no mês 21" legenda="Provisão mínima, em % da dívida, pelas normas citadas no texto. A regra de 1999 está simplificada, em meses."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="200" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">O piso sobe mais devagar que o antigo</text><path d="M52 44V206H384" fill="none" stroke="#64748b" stroke-width="2"/><path d="M52.0 128.5L67.2 123.2L82.4 118.0L97.6 112.7L112.8 107.4L128.0 102.1L143.2 96.9L158.4 91.6L173.6 86.3L188.8 81.1L204.0 75.8L219.2 70.5L234.4 65.3L249.6 60.0L264.8 54.7L280.0 51.0L295.2 51.0L310.4 51.0L325.6 51.0L340.8 51.0L356.0 51.0L371.2 51.0" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><path d="M52.0 197.5L67.2 190.5L82.4 183.5L97.6 176.6L112.8 169.6L128.0 162.6L143.2 155.6L158.4 148.7L173.6 141.7L188.8 134.7L204.0 127.7L219.2 120.8L234.4 113.8L249.6 106.8L264.8 99.8L280.0 92.8L295.2 85.9L310.4 78.9L325.6 71.9L340.8 64.9L356.0 58.0L371.2 51.0" fill="none" stroke="#6aaeff" stroke-width="3.5" stroke-dasharray="9 5"/><path d="M52.0 159.5L67.2 128.5L82.4 97.5L97.6 51.0L371.2 51.0" fill="none" stroke="#a9b7c6" stroke-width="3.5" stroke-dasharray="3 5"/><text x="46" y="56.0" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><text x="46" y="133.5" font-size="15" text-anchor="end" fill="#fb8b8b">50%</text><text x="130" y="42.0" font-size="15" text-anchor="start" fill="#a9b7c6">regra de 1999</text><text x="112" y="130.05" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">pessoal</text><text x="228" y="171.9" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">imóvel em garantia</text><text x="52" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="280.0" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="371.2" y="226" font-size="15" text-anchor="middle" fill="#a9b7c6">21</text><text x="200" y="248" font-size="15" text-anchor="middle" fill="#e6edf3">meses desde que passou de 90 dias</text></svg>
```

Isso muda o que se pode concluir do piso. Ele é um mínimo de prudência com calibração fiscal. O texto da norma repete que o banco continua responsável por cobrir **toda** a perda esperada, mesmo acima do piso. Um banco que provisiona exatamente o piso em todas as faixas está dizendo que a sua perda coincide, mês a mês, com uma tabela de imposto. É possível, e merece uma pergunta.

O Banco Central observou outro efeito: em comparação com a regra de 1999, a provisão de um crédito já inadimplente passou a subir mais devagar. Antes, ela chegava a 100% três meses depois da entrada em inadimplência. Agora, na C5, pode levar quinze, e na C1, vinte e um [@rpm2025, p. 64]. O sistema novo é mais rápido antes dos 90 dias e mais lento depois.

## Bancos menores usam outra régua
Os três estágios não valem para todos. Instituições dos segmentos S4 e S5, as menores, devem usar uma **metodologia simplificada**, a menos que o Banco Central autorize a completa. Nela não há estágios: aos percentuais do anexo I soma-se uma provisão adicional por faixa de atraso, que começa em 1,9% para crédito pessoal em dia e chega a 38% entre 61 e 90 dias [@bcb352]. Cooperativas ligadas a sistemas maiores têm regra própria.

Quem projeta software para esse mercado precisa perguntar o segmento antes de desenhar o motor. E quem compara bancos precisa saber que um "salto de provisão" pode significar troca de régua, e não piora de cliente.

## Onze princípios, e o que cada mesa faz com eles
A norma contábil diz o que calcular. O Comitê de Basileia publicou em 2015 onze princípios sobre **como um banco deve se organizar** para calcular bem [@bcbs2015, p. 1]. Traduzidos para as mesas do Alameda, os que mais importam são estes.

| Princípio | Quem responde | A pergunta que ele faz |
|---|---|---|
| Responsabilidade do conselho | Diretoria | Vocês sabem explicar o número sem ler? |
| Método documentado | Nadir, risco | Outra pessoa chegaria ao mesmo valor? |
| Grupos com risco parecido | Nadir, risco | O que há de comum entre estes contratos? |
| Validação do modelo | Alguém que não o fez | Quando ele erra, erra para que lado? |
| Julgamento experiente | Comitê | O que vocês sabem que o modelo não sabe? |
| Dados comuns para risco e contas | Tecnologia | O número do risco é o mesmo da contabilidade? |
| Transparência | Edna, contabilidade | Quem lê entende o que mudou? |

O sexto é o que mais gera projeto de tecnologia. Se a área de risco usa uma base para decidir crédito e a contabilidade usa outra para provisionar, um dia as duas vão discordar sobre a mesma cliente, e o supervisor vai perguntar qual está certa. A regra brasileira acrescenta uma separação útil: chance e recuperação devem ser estimadas **uma de cada vez**, em percentual, e não como um número único de perda [@bcb352]. Com as duas à vista, dá para ver se um erro foi compensado por outro.

## O limite que ninguém usou também tem provisão
Rita tem um cartão com limite de 5.000 reais e usa 200. Quanto o banco pode perder? A norma manda contar também o que ela **ainda não gastou**: a base de cálculo inclui o valor presente da utilização estimada dos compromissos de crédito. Para contratos no estágio 1, a estimativa olha 12 meses. Nos outros, o prazo esperado [@cmn4966].

Suponha que clientes como ela, quando param de pagar, tenham usado metade do limite livre. A exposição é $200 + 50\% \times 4.800 = 2.600$. Com 3% de chance e 60% de perda, a provisão é 46,80 reais, e não 3,60. Os números são inventados. Treze vezes mais, por um dinheiro que ela talvez nunca toque.

A conta explica um comportamento que intriga clientes: o banco que corta o limite de quem não usa. Um limite parado custa provisão e capital. Explica também um risco de projeto. O sistema de cartões costuma guardar o saldo, e o limite mora em outra base, às vezes em outra empresa. Se a carga do limite falhar numa noite, a provisão cai, o resultado melhora, e ninguém reclama de uma boa notícia. Um controle que só dispara para números ruins deixa passar esse erro.

## O contrato do Davi e a taxa que apaga a perda
O Davi renegociou com desconto, e a primeira passada o levou ao estágio 3. Falta a outra metade: por quanto o contrato novo entra no balanço. O artigo 22 responde: pelo valor presente dos pagamentos combinados, descontados pela taxa **original** [@cmn4966].

::: exemplo A mesma promessa, duas taxas
O Davi devia 1.000 reais a 40% ao ano. O banco aceitou receber 1.050 de uma vez, daqui a um ano. Os números são inventados.

Pela taxa original: $1.050 / 1{,}40 = 750$. O banco reconhece 250 de perda hoje.

Pela taxa renegociada, de 5%: $1.050 / 1{,}05 = 1.000$. Perda de zero.
:::

As duas contas usam a mesma promessa e a mesma pessoa. A segunda não mostra a concessão, porque mede o desconto com a régua que o próprio desconto criou. Pois a segunda está **permitida por enquanto**. O artigo 71-A autorizava a taxa repactuada até o fim de 2026. A Resolução CMN 5.346, de 19 de novembro de 2026, estendeu o prazo até 31 de dezembro de 2027. Quem usar a faculdade deve ter, até 30 de junho de 2027, um plano aprovado pelo conselho para abandoná-la [@cmn4966].

O prazo tem razão prática, porque recalcular milhões de contratos pela taxa original exige dados que muitos sistemas perderam. Enquanto ele durar, a pergunta para qualquer balanço brasileiro é: "vocês usam a taxa original ou a repactuada nas reestruturações, e qual seria a diferença?".

## O primeiro dia dá prejuízo, mesmo quando o negócio é justo
Agora uma crítica teórica, com a conta. Em [aula:bancocredito] vimos a taxa que empata. Para custo de 12%, chance de 3% e perda de 60%, ela é 14,2%. Um empréstimo de 1.000 nessa taxa é justo: os juros a mais pagam, em média, os calotes. O valor dele é 1.000.

No mesmo dia, a norma manda registrar uma perda esperada de 18, sem desconto. O balanço passa a dizer 982. O banco fez um negócio justo e começou com prejuízo. Os 18 já estavam no preço, e agora estão também na provisão. A perda foi contada duas vezes no primeiro dia e será devolvida ao longo do contrato, quando os juros mais altos entrarem.

::: debate Contar a perda no primeiro dia é prudência ou erro?
**É erro:** dois bancos iguais, um que cresce e um que não cresce, terão resultados diferentes sem que nenhum tenha feito um negócio pior. O que cresce parece menos lucrativo do que é. A contabilidade pune o crédito novo, e pune mais o de maior risco, mesmo com preço correto.

**É prudência:** a promessa de juros futuros é incerta, e a chance de calote já existe. Um banco que cresce depressa com crédito arriscado é exatamente aquele que se quer frear. E medir se o preço estava certo é difícil: bancos em euforia também acham que cobraram o bastante.

**Onde cada um tem razão:** a crítica é correta para um contrato de preço justo. A defesa é correta para um sistema em que o preço erra para o mesmo lado em todos os bancos ao mesmo tempo. O estágio 1, com 12 meses, é um acordo entre as duas posições: conta-se uma parte. A norma americana escolheu contar a vida inteira, e o erro do primeiro dia fica maior.
:::

A intensidade desse acordo tem consequência medida em modelo. Jorge Abad, Daisuke Ikeda e Javier Suarez simularam um banco europeu que decide quanto emprestar sob cada regra. Em relação à perda incorrida, a carteira média cai 0,9% com a IFRS 9 e 13,5% com a regra americana [@abad2025, p. 4]. É um modelo calibrado, e não uma observação. A diferença de tamanho entre os dois números vem quase toda da decisão sobre o primeiro dia.

## Uma ligação de fevereiro vale quanto?
Volte à decisão sobre a ligação da Lia. A teoria permite pôr preço nela. Reconhecer em fevereiro custa 90 reais de despesa um mês antes. O que se ganha?

Suponha que, ao saber cedo, o banco ofereça três meses de carência, e que isso reduza a chance total de calote de 18% para 12%. A perda esperada cai de 108 para 72: 36 reais por cliente. Se a ligação custar 5 reais de tempo do Tobias e 10 de análise, vale a pena mesmo que só metade das ofertas funcione. Os números são inventados, e o raciocínio é o valor da informação: um dado vale o que muda na decisão.

O inverso também sai da conta. Se o banco receber a notícia, mudar o estágio e **não fizer nada diferente** com a cliente, a informação vale zero para a Lia e custa 90 no trimestre. É por isso que muitas agências guardam papéis em gavetas. A pessoa que conta a verdade entrega um custo, e quem colheria o ganho é outra área, em outro mês.

# quebre
## Metade dos calotes ainda estava no estágio 1 seis meses antes
O caso do Davi mostrou uma regra que olhava o campo errado. O estudo a seguir mostra o mesmo defeito em escala continental.

Markus Behn e Cyril Couaillier, do Banco Central Europeu, usaram o cadastro europeu de crédito a empresas, com cerca de 62 milhões de observações entre 2018 e 2022. Alguns bancos usavam a IFRS 9, e outros, as regras nacionais antigas. Muitas empresas tinham empréstimo nos dois tipos de banco. Isso permite comparar a provisão que dois bancos fazem **para a mesma empresa, no mesmo trimestre** [@behn2023, p. 11-19].

A norma nova fez diferença: provisões 0,34 ponto percentual maiores para a mesma empresa. E então veio a surpresa. Olhando as empresas que acabaram parando de pagar:

- dois trimestres antes do calote, cerca de 50% dos empréstimos ainda estavam no estágio 1;
- um trimestre antes, cerca de 35%;
- quem estava no estágio 1 às vésperas tinha 1,9% de provisão; quem estava no 2, 9,2%.

O grosso da provisão continuou a aparecer no dia do calote, quase como na regra antiga. O estágio 2, desenhado para ser o degrau do meio, ficou vazio para muitos dos que mais precisavam dele.

```svg alt="Duas faixas: seis meses antes do calote, cerca de 50 por cento no estágio 1; três meses antes, cerca de 35 por cento. Provisão de 1,9 por cento no estágio 1 e 9,2 no estágio 2" legenda="Empréstimos a empresas da área do euro, de 2018 a 2022, valores aproximados do estudo de Behn e Couaillier."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Onde estavam os que pararam de pagar</text><text x="20" y="62" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">6 meses antes</text><rect x="20" y="70" width="180.0" height="34" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="200.0" y="70" width="180.0" height="34" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="110.0" y="92" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">50% estágio 1</text><text x="290.0" y="92" font-size="15" text-anchor="middle" fill="#facc15">já fora dele</text><text x="20" y="136" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">3 meses antes</text><rect x="20" y="144" width="126.0" height="34" fill="#12302a" stroke="#34d399" stroke-width="2"/><rect x="146.0" y="144" width="234.0" height="34" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="83.0" y="166" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">35% estágio 1</text><text x="263.0" y="166" font-size="15" text-anchor="middle" fill="#facc15">já fora dele</text><text x="200" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">provisão às vésperas do calote</text><text x="110" y="232" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">estágio 1: 1,9%</text><text x="290" y="232" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">estágio 2: 9,2%</text></svg>
```

Zoltán Novotny-Farkas tinha escrito em 2016, antes de a norma valer, que a direção dos bancos poderia ser tentada a **adiar** a passagem ao estágio 2 para evitar o salto, e que a perda voltaria a ser reconhecida pouco e tarde [@novotny2016, p. 26-27]. O dado de 2023 é compatível com o aviso. É compatível também com uma explicação sem malícia: prever o calote de uma empresa com seis meses de antecedência é difícil. Os dois autores deixam as duas leituras abertas e mostram um fato que pende para a primeira.

## Parte do salto é aritmética, e nenhum modelo a elimina
Antes de condenar os modelos, faça uma conta que o debate costuma pular. Imagine um modelo **perfeito**: a chance que ele dá a cada grupo é exatamente a que se realiza. Quanto da perda já estaria provisionada às vésperas do calote?

::: teorema O limite do aviso
Se um grupo tem chance de calote $p$ no horizonte da provisão e parte perdida $\lambda$, um modelo perfeito tem, para cada membro que vier a parar, provisão de $p\lambda$ antes e de $\lambda$ depois. A parte antecipada é $p$.
:::

::: demonstracao
Antes do calote, o modelo não distingue quem vai parar de quem não vai: se distinguisse, seriam dois grupos. Todos recebem a mesma provisão por real, $p\lambda$. No calote, a chance vai a 1 e a provisão, a $\lambda$. A razão entre as duas é $p$.
:::

A Lia tinha 108 reais antes e 700 depois, com 60% e 70% de perda. Mesmo com a melhor análise do mundo, mais de quatro quintos da despesa chegariam em maio. Olhar só para quem quebrou e reclamar que a provisão era baixa é olhar para o bilhete sorteado e reclamar do preço da rifa.

O teorema muda a leitura do estudo europeu, e esta leitura é da aula. O salto no dia do calote não é, sozinho, sinal de falha. O sinal de falha está em dois outros números: a metade que não passou pelo estágio 2, porque ali o modelo não separou quem estava pior, e a diferença de provisão entre dois bancos para a **mesma** empresa, porque ali a chance verdadeira é uma só.

A medida correta é do grupo. De cada 100 reais provisionados para o estágio 2, quantos foram usados? Se a chance média era 18% e 18 em cada 100 pararam, o modelo acertou, embora tenha errado 100 vezes: 82 pessoas tinham provisão demais e 18 tinham de menos.

## Quem tem menos folga admite menos perda
O fato é este. Bancos com menos folga de capital provisionam **menos**, para a mesma empresa e no mesmo trimestre. Um desvio-padrão a menos de folga, cerca de 5,3 pontos, corresponde a 0,41 ponto a menos de provisão. Depois de um calote, os bancos com mais folga aumentam a provisão cerca de 4 pontos a mais que os outros, e a diferença aparece sobretudo nos que usam a IFRS 9 [@behn2023, p. 16 e 21].

Os autores chamam a estratégia de provisionar o quanto se pode pagar. O mecanismo é humano. A provisão reduz o lucro, o lucro alimenta o capital, e o capital tem um mínimo legal. Quem está perto do mínimo tem o maior motivo para ser otimista e o menor direito de sê-lo. Dá para esconder de dois modos: deixar o contrato no estágio 1, ou levá-lo ao 2 com uma perda pequena. O estudo encontrou os dois.

A versão final do trabalho saiu em revista em 2026, com um título que resume o achado: capital fraco, provisão fraca. Lemos a versão de trabalho de janeiro de 2023, e os números podem ter mudado.

::: limite O que esse estudo não permite dizer
São empréstimos a empresas, e não a pessoas. O período inclui a pandemia, com garantias públicas e adiamento de parcelas, que atrapalham qualquer termômetro. E os bancos que usam a IFRS 9 são maiores que os outros. Os autores refizeram as contas com amostras parecidas e sem os trimestres críticos, e o desenho geral se manteve.
:::

## O ajuste manual é onde o lucro conversa com a perda
Modelos não conhecem pandemia, guerra nem enchente. A norma permite que o banco some um **ajuste** ao resultado do modelo, desde que tenha fundamento. Na Europa, esses ajustes respondem por cerca de um quarto da provisão dos créditos ainda em dia ou no estágio 2. Esperava-se que diminuíssem depois da pandemia, e não diminuíram [@ecb2024, p. 4].

O supervisor europeu fez um teste elegante com os dados de 51 bancos. Separou a provisão que saía do modelo da que vinha do ajuste e comparou cada uma com o lucro antes das provisões. A do modelo não tinha relação com o lucro. A do ajuste tinha: nos bancos com mais lucro, mais ajuste [@ecb2024, p. 6-7]. Se o ajuste medisse só o risco, por que saberia quanto o banco ganhou?

O documento não condena os ajustes. Diz que ignorar um risco novo é a pior das opções e que forçá-lo dentro de um modelo sem dados é pior que ajustar por fora. O que ele cobra é método, e aponta uma contradição comum: bancos que consideram um risco sério o bastante para aumentar a provisão e não movem nenhum contrato para o estágio 2 por causa dele [@ecb2024, p. 14]. Em português claro: "estamos preocupados com as costureiras, e nenhuma costureira em particular nos preocupa".

Três perguntas separam o ajuste honesto do ajuste de resultado, e são sugestão desta aula. Quem propôs sabia o lucro do trimestre? O ajuste tem data para acabar e condição para sair? Ele já foi usado para diminuir a provisão, ou só para aumentar?

## A regra nova amortece a crise ou a empurra?
Se a provisão olha para a frente, ela sobe quando as notícias pioram, e isso acontece justo quando o banco precisa emprestar. É a acusação de **prociclicidade**: a regra aceleraria a queda. Os estudos discordam, e a discordância ensina.

| Estudo | Como fez | Resultado |
|---|---|---|
| Krüger, Rösch e Scheule (2018) | Aplicou as regras a títulos americanos de 1991 a 2013 | As regras novas reduzem o capital, e mais nas recessões [@kruger2018] |
| Buesa, Población e Tarancón (2019) | Hipotecas italianas de 2006 a 2018 | A IFRS 9 oscila menos com o ciclo que a regra antiga, e mais que a americana [@buesa2019] |
| Gaffney e McCann (2019) | Hipotecas irlandesas, com a regra aplicada para trás | O estágio 2 iria de 5% a 50% entre 2008 e 2012 [@gaffney2019, p. 22] |
| Abad, Ikeda e Suarez (2025) | Modelo de um banco que reage | A distância entre crédito na expansão e na crise vai de 6,9% para 7,4% [@abad2025, p. 4] |

Parte da discordância é de definição. Buesa e coautores medem o quanto a despesa acompanha o calote. Krüger e coautores medem o que sobra de capital. Abad e coautores deixam o banco **mudar de comportamento**, e os outros o mantêm parado. Parte é de regra: a americana reconhece tudo no início, então a despesa cresce quando o crédito cresce, nos anos bons. No modelo de Abad, porém, ela é a que mais amplia o ciclo, porque encarece o crédito novo na hora da crise.

E houve um teste real. A regra americana começou em janeiro de 2020, três meses antes da pandemia. Os bancos que a adotaram aumentaram as provisões em 76% no primeiro semestre, contra 32% dos que ainda usavam a antiga. A nota do Federal Reserve encontrou evidência limitada de que isso tenha reduzido o crédito [@loudis2021]. Aquele não foi um semestre comum: o governo cobriu boa parte da renda perdida e aliviou a regra de capital. O teste aconteceu, e com rede de proteção.

O Comitê de Basileia, segundo Abad e coautores, considerou em 2021 cedo demais para um veredito [@abad2025, p. 3]. A leitura desta aula é que a pergunta "é procíclica?" está mal feita. A resposta depende de quanto capital sobra ao banco no dia em que as notícias pioram. Com folga, a provisão antecipada é um aviso. Sem folga, é um empurrão.

## No Brasil, os estudos medem coisas parecidas e concluem coisas diferentes
Os bancos brasileiros maiores publicam contas em IFRS há anos, e isso rendeu pesquisa antes de a Resolução 4.966 valer.

Flávio Rocha, na Fundação Getulio Vargas, examinou 26 publicações de 2018, de 14 bancos internacionais e 6 brasileiros. No Brasil, a passagem para a perda esperada aumentou a provisão em 15%, em média, e o nível resultante era equivalente ao da regra local [@rocha2020]. Ana Criscuolo, na Universidade de São Paulo, comparou instituições brasileiras, europeias e asiáticas. Depois da mudança, a provisão internacional dos bancos brasileiros ficou **acima** da local [@criscuolo2022]. Dantas e colegas, com 41 bancos e doze anos, acharam a mesma direção e nenhuma relevância estatística [@dantas2023].

"Equivalente", "acima" e "acima, mas não dá para afirmar" descrevem quase o mesmo número com amostras diferentes. Com seis bancos, uma diferença grande pode não aparecer. Com 41, dominados em valor por cinco, a média simples conta uma história e a ponderada conta outra. Dos três, lemos os resumos, que não permitem decidir.

A dissertação de Manuela Boscia, na Universidade de Brasília, traz a contraprova europeia. Com 99 bancos de 18 países, entre 2015 e 2019, a adoção reduziu a folga de capital de forma estatisticamente significativa, e os bancos que usavam a abordagem padronizada de risco sentiram mais e por mais tempo [@boscia2021]. A leitura da autora é que faltava provisão antes. Quem perde folga por reconhecer a verdade não ficou mais fraco naquele dia. Descobriu que já era.

O primeiro teste brasileiro da regra nova, com os bancos em 2025 e 2026, ainda está sendo escrito. Pelo retrato oficial de outubro de 2026, a provisão constituída no sistema correspondia a 0,98 da perda estimada pelo Banco Central, e ia de 0,85 em um grupo de bancos privados menores a 1,15 nas instituições digitais, que carregam as modalidades de maior risco [@ref2026, p. 34].

## Um grupo homogêneo pode ser um bairro
Para tratar contratos em carteira, a norma manda formar grupos com características parecidas e cita, entre os aspectos possíveis, setor econômico e **localização geográfica** [@cmn4966]. Tecnicamente faz sentido: uma cidade que depende de uma fábrica tem um risco comum. O efeito merece cuidado.

Suponha que a Nadir junte as costureiras de um bairro da periferia. A chance do grupo é maior, a provisão sobe, o crédito para o bairro encarece, e a próxima costureira paga por vizinhas que ela não conhece. Ninguém escreveu "não emprestar ali". O mapa saiu da estatística. A história do crédito tem um capítulo sobre recusar bairros inteiros, contado em [aula:bancocredito], e o caminho de volta a ele pode ser feito com boas intenções e um agrupamento automático.

Há também o erro técnico oposto. A norma exige que o grupo tenha contratos suficientes para medir e proíbe concentrar demais. Se o grupo for grande e misturado, o risco de uns se dilui nos outros, e o aumento de chance de um bairro atingido some na média do estado. O supervisor europeu critica exatamente esse apagamento quando fala de riscos novos [@ecb2024, p. 11].

Dois testes cabem em uma tarde. Troque a variável "bairro" pela renda e pelo tipo de trabalho: se a previsão quase não piora, o bairro não fazia falta. E liste os grupos cuja provisão mais subiu, com a pergunta: "quem mora aqui?".

## Quando a enchente chega, a regra pede exceção
Em maio de 2024, o Rio Grande do Sul alagou. Bancos adiaram parcelas de lojas e famílias que tinham perdido tudo. Pela regra que entraria em vigor em janeiro, toda reestruturação por piora do cliente é indício de ativo problemático. Resultado: ajudar levaria o contrato ao estágio 3 e multiplicaria a provisão. A regra punia o banco que ajudasse.

O Conselho Monetário Nacional abriu uma exceção. As reestruturações feitas entre 1º de maio e 31 de dezembro de 2024, por causa dos eventos climáticos no estado, não contam como indício. Ficaram de fora os contratos que já eram problemáticos e os de quem não teria como pagar nem nas condições novas. O banco precisa guardar a análise por cinco anos [@cmn4966].

A exceção é sensata e tem a mesma forma da permissão indiana de 2008, contada em [aula:bancocredito]: aliviar a classificação para não punir quem ajuda. Lá, a permissão durou anos e virou abrigo de empresa insolvente. Aqui, o texto tem data para acabar, lugar, motivo, exclusões e prova. São cinco travas que transformam uma exceção em regra temporária. Se elas funcionaram, só os dados de 2025 em diante dirão, e não encontramos avaliação publicada nesta busca.

O episódio mostra um limite do modelo de três estágios. Ele supõe que piora de crédito é informação sobre a pessoa. Em uma catástrofe, é informação sobre a chuva.

## Nem todo risco sério cabe em três anos de dados
O calor que muda a safra, a enchente e a lei que encarece o carbono têm algo em comum: não estão no histórico. O supervisor europeu voltou aos mesmos bancos depois de um ano e viu a parcela que considerava risco climático na provisão passar de 16% para 55%. Um terço ainda não considerava nada [@ecb2024, p. 11 e 20].

O número mede quantos bancos fazem **alguma** conta, e não se a conta presta. Aqui a teoria da perda esperada chega ao limite dela. A perda esperada é uma média sobre futuros possíveis com chances conhecidas. Para o clima de 2045, ninguém tem as chances. Um contrato de crédito rural de um ano pode ser provisionado. Um financiamento de galpão por vinte anos, em área que alaga, põe na mesma soma um número medido e um palpite.

A saída honesta é separar os dois na ata. "Trinta milhões vêm do modelo. Doze vêm de um cenário de enchente que escolhemos, com esta fonte e esta chance suposta." Quem discordar saberá do que discorda.

## Quem paga a conta da prudência
A revisão da própria norma internacional, concluída em 2024, declarou que ela funciona como pretendido. Na lista de achados da pesquisa acadêmica que ela examinou aparecem três que contrariam o tom: mais espaço para administrar resultados, mais gasto com auditoria e alguma evidência de **menos crédito para pequenas e médias empresas** [@iasb2024, p. 21].

O terceiro merece um rosto. Uma empresa grande tem balanço auditado, analista e nota. A mudança no risco dela é percebida e medida. A Lia tem uma máquina de costura e um caderno. O modelo a põe em um grupo, e o grupo carrega a incerteza de todas as costureiras. Se a provisão da vida inteira encarece o crédito de quem é difícil de medir, ele fica mais caro para quem tem menos papel, e não necessariamente mais risco.

Há um segundo custo, que esta aula aponta sem ter achado estudo que o meça. Se avisar o banco leva ao estágio 2, e o estágio 2 leva ao corte do limite, a melhor estratégia da Lia é **não ligar**. A regra que premia a informação antecipada pode ensinar o cliente a escondê-la. A saída depende de uma promessa que o banco consegue cumprir: quem avisa cedo recebe uma proposta, e não um corte. A provisão sobe do mesmo jeito. O que muda é o que acontece no telefonema seguinte.

# agora
## Exercícios, do degrau ao comitê

::: exercicio 1. Qual estágio, e por quê?
Classifique e cite o motivo: (a) contrato novo, sem atraso; (b) 35 dias de atraso, por erro no débito automático, já corrigido; (c) em dia, mas a empresa pediu recuperação judicial ontem; (d) saiu do estágio 3 na semana passada; (e) em dia, com chance de calote que passou de 1% para 5%.
:::

::: solucao
(a) Estágio 1. (b) Estágio 2, pela presunção dos 30 dias. A norma internacional cita o descuido administrativo como exemplo em que a presunção pode ser afastada, com evidência; a brasileira aceita até 60 dias, também com evidência consistente. Se o atraso já foi pago, o caso se resolve na revisão mensal. (c) Estágio 3: o pedido de recuperação é indício de ativo problemático, sem depender de atraso. (d) Estágio 2. (e) Estágio 2: o risco quintuplicou desde a concessão.
:::

::: exercicio 2. O tamanho do penhasco
Dois contratos de 1.000 reais têm chance de 2% ao ano e perda de 50%, com saldo parado e sem desconto. Um dura 1 ano, e o outro, 5. Os dois passam ao estágio 2 por um motivo que não altera a chance. Quanto muda cada provisão?
:::

::: solucao
No de 1 ano, nada: 10 reais antes e depois. No de 5 anos, a chance acumulada é $1 - 0{,}98^5 = 9{,}61\%$, e a provisão vai de 10 a 48 reais. O mesmo carimbo quase quintuplica um e não toca no outro.

A lição para o desenho: um relatório que mostra só "contratos no estágio 2" soma coisas incomparáveis. Mostre também o prazo que resta.
:::

::: exercicio 3. A taxa que esconde
Uma loja devia 50.000 reais a 30% ao ano. O banco aceita 54.000 em um ano. Calcule a perda reconhecida hoje pela taxa original e pela repactuada. Até quando a segunda conta é permitida no Brasil, e o que o banco precisa ter?
:::

::: solucao
Pela original: $54.000 / 1{,}30 = 41.538$; perda de 8.462. A taxa repactuada é $54.000/50.000 - 1 = 8\%$, e o valor presente é 50.000: perda zero.

A Resolução CMN 5.346, de 2026, permite a segunda até 31 de dezembro de 2027. O banco que a usa precisa de um plano de adoção do método original até 30 de junho de 2027, submetido à auditoria interna e aprovado pelo conselho ou pela diretoria. Quem ler o balanço deve perguntar qual das duas foi usada.
:::

::: exercicio 4. Demonstração
Mostre que, se a chance anual $h$ é constante, o saldo também e não há desconto, a perda da vida inteira cresce com o prazo $n$ cada vez mais devagar e nunca passa de $\lambda E$. O que isso diz sobre um crédito de trinta anos?
:::

::: solucao
A chance acumulada é $1 - (1-h)^n$, porque os termos $S_{k-1}h = (1-h)^{k-1}h$ formam uma soma geométrica. A perda é $\lambda E\,[1-(1-h)^n]$. O acréscimo do ano $n$ é $\lambda E\, h (1-h)^{n-1}$: positivo e cada vez menor. Quando $n$ cresce, $(1-h)^n \to 0$, e a perda se aproxima de $\lambda E$ sem passar. $\blacksquare$

Com $h = 2\%$, trinta anos dão 45% de chance acumulada. O resultado parece absurdo para um financiamento de imóvel, e aponta as hipóteses que não valem: a chance não é constante, o saldo cai e a garantia faz $\lambda$ encolher. Os três efeitos trabalham juntos para que a perda real fique muito abaixo.
:::

::: exercicio 5. O ajuste do trimestre
O modelo do Alameda pede provisão de 420 milhões. O comitê acrescenta 60 "por incerteza". No trimestre seguinte, o lucro cai, o modelo pede 450, e o comitê retira os 60 "porque a incerteza diminuiu". O desemprego subiu no período. Escreva três perguntas para a ata e diga o que cada resposta mudaria.
:::

::: solucao
"Que incerteza era, em que carteira, e que número a mede?" Se a resposta for "geral", o ajuste nunca teve objeto e não pode ser avaliado. "Que condição, escrita na criação, permitia retirá-lo?" Se não havia, a retirada é uma decisão nova e precisa de defesa própria. "Qual era o lucro previsto antes e depois da retirada?" Se os 60 aproximam o resultado da meta, a coincidência deve constar da ata.

Nenhuma resposta prova má-fé. As três obrigam a separar a perda do lucro, que é o que o supervisor europeu encontrou misturado.
:::

::: exercicio 6. Sete vezes para o mesmo lado
Em oito trimestres, a provisão do Alameda ficou abaixo da perda que veio depois em sete. A área de risco diz que "a economia surpreendeu". (a) Se o modelo fosse neutro e os trimestres independentes, qual seria a chance de sete ou oito erros para baixo? (b) Os trimestres são independentes? (c) O que você pede?
:::

::: solucao
(a) $(8 + 1)/2^8 = 9/256 = 3{,}5\%$. (b) Não. Uma crise dura vários trimestres, e um só susto pode produzir quatro erros seguidos. A chance verdadeira é maior que 3,5%, e não sabemos quanto. (c) Peça a mesma contagem em um período sem crise e em outra carteira. Peça também a previsão macroeconômica usada em cada trimestre: se ela foi otimista sete vezes, o viés mora ali, e não no modelo de crédito.

A resposta fraca usa os 3,5% como prova. A boa usa como motivo para investigar.
:::

## Um caso de qualificação: o estágio 2 que encolheu
::: exercicio 7. O comitê de quinta-feira
Você assessora o comitê de risco do Banco Alameda, fictício. Os números são inventados. O material diz:

- O estágio 2 caiu de 11% para 7% da carteira em dois trimestres.
- A diretoria propõe anunciar "melhora estrutural da qualidade do crédito".
- No mesmo período, o critério de aumento significativo mudou: a chance atual precisa passar de três vezes a original, e não mais de duas.
- Dos contratos que pararam de pagar no último trimestre, 52% estavam no estágio 1 três meses antes. Um ano atrás, eram 38%.
- A entrada em mais de 90 dias subiu 9%.
- A folga de capital está a 0,6 ponto do mínimo que o conselho aceita.
- O pagamento do bônus anual depende do lucro deste trimestre.
- A área de risco sustenta que o critério antigo "gerava muito alarme falso": 80% dos que iam ao estágio 2 voltavam sem parar de pagar.

Em duas páginas, trate de: (1) o que explica a queda; (2) se o critério novo é defensável; (3) quanto a provisão pode estar baixa e como estimar; (4) o que recomendar; (5) o que dizer ao mercado.
:::

::: solucao Uma resposta defensável, comentada
**(1) A queda.** O critério ficou mais duro, e o estágio 2 encolheu por definição. Os dois termômetros independentes do critério pioraram: a entrada em 90 dias e a parte dos calotes que veio sem aviso. A hipótese de melhora não tem apoio nos dados.

**(2) O critério.** O argumento do alarme falso é sério. Com 80% voltando, o banco provisiona a vida inteira para muita gente que vai pagar. Só que "voltar" não prova que o alarme era falso: a pessoa pode ter estado em risco e escapado, talvez por ajuda do próprio banco. A troca reduziu os alarmes falsos e aumentou os calotes sem aviso, de 38% para 52%. É uma escolha entre dois erros, e alguém precisa dizer quanto custa cada um. O problema maior é o momento: um critério novo, com folga apertada e bônus em jogo, pede prova mais forte que a habitual.

**(3) A estimativa.** Rodar o critério antigo com os dados de hoje. A diferença entre as duas provisões é o efeito da troca. Suponha carteira de 60 bilhões, 4 pontos a menos no estágio 2, e provisão média de 9% no 2 contra 1,2% no 1: $60 \times 4\% \times 7{,}8\% \approx 0{,}19$ bilhão, ou 187 milhões. É teto, porque parte da queda pode ser genuína.

**(4) Recomendação.** Não anunciar melhora. Manter o critério antigo no balanço até que alguém de fora da área valide o novo, com dados de pelo menos um ano. Publicar as duas versões para o conselho. Tirar o bônus deste trimestre do alcance da provisão, por exemplo medindo-o pelo critério antigo. **Preço:** provisão maior agora e uma conversa difícil sobre capital. **Revisão:** em dois trimestres, ou antes, se os calotes sem aviso passarem de 55%.

**(5) Ao mercado.** "Mudamos o critério de aumento de risco. Pelo critério anterior, o estágio 2 seria de cerca de tantos por cento." É a frase que a diretoria menos quer escrever e a que protege quem a assina.

**Outra resposta também se sustenta:** adotar o critério novo já, com um ajuste manual de valor igual à diferença, que some à medida que a validação avance. Mantém a provisão e aceita o modelo. É mais elegante e mais frágil, porque ajustes têm o hábito de encolher em trimestres ruins.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Causa da queda | Aceita a melhora | Aponta o critério | Usa os dois termômetros independentes |
| Critério novo | "Está errado" | Vê os dois tipos de erro | Discute o que "voltar" prova e o momento da troca |
| Estimativa | Não faz | Faz uma conta | Declara hipóteses e diz que é teto |
| Incentivos | Não vê | Cita bônus ou capital | Redesenha o bônus |
| Comunicação | Silêncio | "Mudamos o critério" | Dá o número pelo critério antigo |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em bancos brasileiros, quanto do estágio 2 vem de atraso e quanto vem de informação que chegou antes do atraso?

**Método.** Estudo das notas explicativas de 2025 e 2026 de doze a vinte bancos. Registre, para cada um, o critério declarado, a parte do estágio 2 com menos de 30 dias de atraso e a parte dos calotes que passou por ele. Entreviste de seis a oito pessoas de risco e de agência sobre o caminho da informação.

**Dado.** Demonstrações públicas e entrevistas com consentimento, sem identificar banco nem cliente.

**Análise.** Ordene os bancos pela proporção de estágio 2 sem atraso. Compare com o critério declarado. A pergunta interessante é sobre os que dizem usar informação e mostram só atraso.

**Ameaças à validade.** A divulgação varia, e quem publica mais pode ser quem faz melhor. O segundo ano da regra ainda é adaptação. Entrevistado descreve o procedimento, e não o que ocorre na sexta à tarde: peça exemplos.

**O que mudaria a conclusão.** Se a proporção sem atraso for alta e os calotes sem aviso também, o banco usa muita informação e a informação errada.

# lembrar
## O que está em disputa
**Prever ou descrever.** A perda incorrida descrevia fatos e chegava tarde. A esperada chega antes e depende da opinião de quem prevê. As revisões oficiais dizem que a troca valeu [@iasb2024, p. 4]. Os dados de empréstimos dizem que boa parte do reconhecimento continua chegando no dia do calote [@behn2023, p. 17-18]. As duas frases são verdadeiras: melhorou, e menos do que a figura dos três degraus promete.

**Regra ou julgamento.** O Brasil ficou no meio do caminho, com modelo próprio e piso. O piso limita o otimismo e a comparação fica mais honesta. Em troca, vira âncora: o banco pode parar nele e chamar de estimativa. O estudo sobre a regra antiga sugere que esse risco já existiu uma vez [@dantas2023].

**Um horizonte ou dois.** Os Estados Unidos contam a vida inteira desde o início e dispensam a pergunta sobre o que é "significativo". Pagam com provisão maior e, no modelo de Abad e coautores, com menos crédito. O mundo da IFRS 9 mantém o penhasco e paga com a tentação de não empurrar ninguém para ele.

## Três perguntas abertas e como investigar cada uma
::: aberto A provisão antecipada reduz o crédito na crise?
**Por que está aberta:** estudos com desenhos sérios chegam a sinais opostos, e o levantamento do Comitê de Basileia considerou cedo para concluir [@abad2025, p. 3 e 6].
**Método:** comparar, na próxima piora, empresas que devem a bancos com folga e sem folga de capital, dentro da mesma regra.
**Dado:** cadastro de crédito, com estágio por contrato.
**Ameaça:** governos socorrem o crédito justamente nas crises, e o socorro esconde o efeito.
**O que mudaria a conclusão:** se só os bancos sem folga cortarem crédito, o remédio é capital, e não contabilidade.
:::

::: aberto Como definir "aumento significativo" sem número arbitrário?
**Por que está aberta:** Botha e colegas mostram que a definição usual é ambígua e perde como alarme antecipado, com dados de um tipo de contrato em um país [@botha2025].
**Método:** repetir as 27 definições em cartão, capital de giro e consignado.
**Dado:** histórico mensal de contratos brasileiros por pelo menos cinco anos.
**Ameaça:** a mudança de regra de 2025 altera o comportamento de quem renegocia.
**O que mudaria a conclusão:** se a melhor definição variar muito por produto, um critério único por banco é um erro de desenho.
:::

::: aberto Avisar o banco ajuda ou prejudica quem avisa?
**Por que está aberta:** a revisão da norma registra alguma evidência de menos crédito a empresas menores, e não diz o que acontece com quem comunica a dificuldade [@iasb2024, p. 21].
**Método:** acompanhar clientes que avisaram antes do atraso e clientes parecidos que não avisaram.
**Dado:** registro de contatos ligado ao contrato, com proposta recebida e resultado em doze meses.
**Ameaça:** quem avisa é diferente de quem não avisa, talvez mais organizado.
**O que mudaria a conclusão:** se quem avisa perde limite e não recebe proposta, o sistema ensina o silêncio.
:::

## O mesmo número contado a três pessoas
A provisão da Lia precisa ser explicada a gente diferente, e cada explicação ruim causa um estrago. Estes são modelos, para adaptar.

**À diretoria, em três frases.** "A provisão deste contrato subiu de 18 para 108. Um terço da alta vem da regra, que passou a olhar o prazo inteiro, e o resto vem da perda do principal cliente dela. Há uma proposta de carência que reduz a perda esperada para cerca de 72, e precisamos decidir até sexta."

**Ao Tobias, na agência.** "O que você anotou em fevereiro valia uma decisão, e nós não tínhamos onde recebê-la. Agora há um campo e uma pessoa que responde em dois dias. Avisar não conta contra a sua carteira."

**À Lia.** "Você nos avisou cedo, e isso abriu opções. Podemos dar três meses para retomar os pagamentos. A parcela passa a ser esta, o total passa a ser este. Se piorar de novo, ligue antes do vencimento." Ela não precisa saber em que estágio está. Precisa saber quanto vai pagar, até quando e o que acontece se não conseguir.

A terceira versão é a que mais muda a perda. É também a única que não costuma ter dono no projeto do motor de provisão.

## Leve isto para a segunda-feira
Para a próxima apresentação de provisão, sete perguntas:

1. Quanto da mudança vem do prazo, quanto do risco e quanto do critério?
2. Dos calotes do trimestre, quantos estavam no estágio 1 três meses antes?
3. Quais ajustes manuais existem, quem os pediu e quando acabam?
4. A média dos cenários está acima do cenário central? Se não, por quê?
5. Nas reestruturações, a taxa usada foi a original ou a repactuada?
6. Conseguimos refazer a provisão de um mês qualquer do ano passado?
7. O que acontece com o cliente que nos avisa que vai ter dificuldade?

A segunda custa uma consulta ao banco de dados e diz mais sobre o modelo que o relatório de validação. A sétima não tem número, e é a única que a Lia faria.

**Quando não usar.** Uma loja que vende fiado para trinta fregueses não precisa de estágios. Uma lista com nome, valor e o que se sabe de cada um chega à mesma decisão. Empresas comuns têm, na própria norma, um caminho simplificado para contas a receber. E esta aula explica a lógica da regra em 28 de dezembro de 2026. Ela não substitui a leitura da norma vigente nem a decisão de quem assina o balanço.
