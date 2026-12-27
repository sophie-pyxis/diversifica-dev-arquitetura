# ideia
## A TIR é o juro que o projeto paga sobre o que ainda está dentro dele
"A taxa que zera o VPL" é uma definição correta e muda. Ela não diz o que a taxa mede. Há uma segunda forma de defini-la, equivalente, que explica quase todos os enganos desta aula.

::: definicao Taxa interna de retorno
Um projeto tem fluxos $f_0, f_1, \dots, f_n$. Uma taxa $\rho > -1$ é uma taxa interna de retorno se
$$ \sum_{t=0}^{n} \frac{f_t}{(1+\rho)^t} = 0 $$
De modo equivalente, defina o saldo $S_0 = -f_0$ e $S_t = S_{t-1}(1+\rho) - f_t$. Então $\rho$ é uma TIR se e só se $S_n = 0$.
:::

::: demonstracao As duas definições coincidem
Abrindo a recorrência, $S_n = -\sum_{t=0}^{n} f_t (1+\rho)^{n-t} = -(1+\rho)^n \sum_{t=0}^{n} f_t(1+\rho)^{-t}$. Como $(1+\rho)^n > 0$, o saldo final é zero exatamente quando o VPL é zero.
:::

Leia o saldo como a conta de um empréstimo. Você entrega 1.000 ao projeto. A cada ano ele lhe deve juros sobre o que ainda não devolveu, e o que ele paga abate a dívida. A TIR é a taxa de juros que faz essa conta fechar em zero no último dia. A tabela mostra um projeto comum, com entradas de 600 e 550, e a linha de triagem da Folha Nova.

O saldo novo é o antigo mais os juros, menos o que o projeto pagou.

| Fim do ano | Projeto comum, a 10% | Folha Nova, a 10% | Folha Nova, a 20% |
|---|---|---|---|
| hoje | 1.000 | 1.000 | 1.000 |
| 1 | 1.000 + 100 − 600 = 500 | 1.000 + 100 − 2.300 = −1.200 | 1.000 + 200 − 2.300 = −1.100 |
| 2 | 500 + 50 − 550 = 0 | −1.200 − 120 + 1.320 = 0 | −1.100 − 220 + 1.320 = 0 |

No projeto comum, o saldo começa em 1.000, cai para 500 e zera. O dinheiro está sempre *dentro* do projeto, e 10% é o rendimento dele. Repare na base: 10% de 1.000 no primeiro ano e 10% de **500** no segundo. A TIR não é o rendimento dos 1.000 durante dois anos.

Na Folha Nova, o saldo fica **negativo** no meio. Depois da entrada de 2.300, é você quem está com dinheiro do projeto, guardado para pagar o desmonte. No ano 1 você foi investidora; no ano 2, devedora. Uma taxa só está fazendo dois papéis opostos: o de rendimento, que se quer alto, e o de custo de empréstimo, que se quer baixo. É por isso que "a TIR é maior do que a exigida?" perde o sentido.

```svg alt="Dois gráficos de barras do saldo, com taxa de 10%. No projeto comum: 1.000, 500 e 0. Na Folha Nova: 1.000, menos 1.200 e 0" legenda="Uma taxa só, dois papéis. Cada barra é o saldo no fim do ano, a 10%. Verde, o projeto deve a você. Vermelho, você guarda dinheiro que terá de devolver ao projeto. No projeto comum a cor nunca muda, e a TIR é um rendimento. Na Folha Nova ela muda, e a mesma taxa vira custo."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="96" y="22" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">projeto comum</text><path d="M8 120H184" stroke="#a9b7c6" stroke-width="2"/><rect x="18" y="57" width="40" height="63" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="38" y="49" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1.000</text><text x="38" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">início</text><rect x="76" y="88.5" width="40" height="31.5" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="96" y="80.5" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">500</text><text x="96" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">ano 1</text><text x="154" y="112" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">0</text><text x="154" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">ano 2</text><text x="300" y="22" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Folha Nova</text><path d="M212 120H388" stroke="#a9b7c6" stroke-width="2"/><rect x="222" y="57" width="40" height="63" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="242" y="49" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1.000</text><text x="242" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">início</text><rect x="280" y="120" width="40" height="75.6" rx="4" fill="#40202a" stroke="#fb8b8b" stroke-width="2" /><text x="300" y="213.6" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">−1.200</text><text x="300" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">ano 1</text><text x="358" y="112" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">0</text><text x="358" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">ano 2</text><rect x="24" y="254" width="14" height="12" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="44" y="265" font-size="15" fill="#e6edf3" text-anchor="start">o projeto deve</text><rect x="212" y="254" width="14" height="12" rx="4" fill="#40202a" stroke="#fb8b8b" stroke-width="2" /><text x="232" y="265" font-size="15" fill="#e6edf3" text-anchor="start">você deve</text></svg>
```

## Três autores, três taxas com o mesmo apelido
A ideia tem mais de um pai, e eles não disseram a mesma coisa.

**Irving Fisher**, em 1930, tratou da taxa que iguala o valor presente de *duas alternativas*. Chamou-a de taxa de retorno sobre o custo. A pergunta dele era comparativa: quanto rende trocar um uso da terra por outro [@fisher1930]?

**John Maynard Keynes**, em 1936, definiu a eficiência marginal do capital como a taxa que iguala o valor presente dos rendimentos esperados de um bem ao preço de produzi-lo. Afirmou que a sua definição era idêntica à de Fisher [@keynes1936].

**Simon Keane**, em sua tese de 1975, discorda da identidade. A taxa de Keynes olha para dentro de um projeto; a de Fisher compara dois [@keane1975, p. 11].

A diferença parece detalhe de historiador e é a chave da parte "Agora você" desta aula. A TIR de cada projeto, 50% e 30%, é a de Keynes. A TIR do dinheiro *a mais*, 27,8%, é a de Fisher. A primeira não serve para escolher entre dois projetos; a segunda serve.

## Você já assinou um contrato com uma TIR
No Brasil, todo empréstimo a uma pessoa ou a uma pequena empresa precisa informar o **custo efetivo total**, o CET. Ele é uma taxa interna de retorno, vista pelo lado de quem paga. A Resolução CMN 4.881, de 2020, manda igualar o valor liberado, já sem as tarifas cobradas na frente, às parcelas descontadas por dias corridos sobre 365, com tarifas, tributos e seguros incluídos [@cmn4881, arts. 3º e 4º]:
$$ \sum_{j=1}^{N} \frac{FC_j}{(1+\mathrm{CET})^{(d_j-d_0)/365}} - FC_0 = 0 $$

Veja um caso inventado: 10 mil em doze parcelas, com juros de 2% ao mês, tarifa de 350 e seguro de 25 por mês.

Vamos por partes. A parcela que paga 10 mil em doze meses, a 2% ao mês, é 945,60. Com o seguro, 970,60. Com a tarifa, a pessoa não recebe 10 mil: recebe 10.000 − 350 = 9.650. O dinheiro sai em 15 de janeiro, e as parcelas vencem no dia 15 de cada mês, a partir de fevereiro.

Falta achar a taxa em que as doze parcelas, trazidas ao dia da liberação, somam 9.650. A primeira espera 31 dias: a 43,13% ao ano, ela vale 970,60 ÷ 1,4313 elevado a 31/365, que dá 941,5. As outras esperam mais. A planilha faz essa conta para cada parcela, e você testa a taxa.

| Taxa testada, ao ano | Soma das parcelas, no dia da liberação | O que concluir |
|---|---|---|
| 26,82%, os 2% ao mês do anúncio | 10.270 | passou de 9.650: a taxa é maior |
| 40% | 9.759 | ainda passa |
| 45% | 9.587 | ficou abaixo: a taxa é menor |
| 43,13% | 9.650 | achamos o custo efetivo |

O anúncio diz 2% ao mês, ou 26,8% ao ano. O custo efetivo é 43,1%. Aqui a TIR brilha, e vale entender por quê: o saldo devedor tem o mesmo sinal do começo ao fim, só há uma solução, e as ofertas comparadas costumam ter o mesmo valor e o mesmo prazo. **As condições que tornam a TIR confiável são as de um empréstimo comum.** O resto da aula mostra o que acontece quando elas faltam.

## Toda TIR tem um período e uma moeda, e quase nunca os diz
Uma TIR é por mês, por trimestre ou por ano, conforme o espaço entre os fluxos. Multiplicar por doze não converte: 2% ao mês são $1{,}02^{12} - 1 = 26{,}8\%$ ao ano, e não 24%. A norma do CET fecha essa brecha ao exigir taxa anual e prazo em dias. Um slide de projeto não tem norma, então pergunte.

A inflação cria uma segunda ambiguidade. Se os fluxos estão em preços de hoje, a TIR é real. Se incluem reajustes, é nominal.

::: teorema TIR real e TIR nominal
Seja $\pi > -1$ a inflação anual constante, $f_t$ o fluxo em preços de hoje e $F_t = f_t(1+\pi)^t$ o mesmo fluxo em preços da época. Se $\rho$ é uma TIR de $f$, então $(1+\rho)(1+\pi) - 1$ é uma TIR de $F$.
:::

::: demonstracao
$\displaystyle\sum_t \frac{F_t}{[(1+\rho)(1+\pi)]^t} = \sum_t \frac{f_t(1+\pi)^t}{(1+\rho)^t(1+\pi)^t} = \sum_t \frac{f_t}{(1+\rho)^t} = 0.$
:::

Com inflação de 4,5%, uma TIR real de 8% é a mesma coisa que uma nominal de 12,9%. Em uma reunião, "8%" parece reprovar diante de uma exigência nominal de 11%, e o projeto passa com folga. O contrário também acontece, e com mais frequência: a TIR nominal, maior, é a que vai para o slide.

## Vizinhas com nomes parecidos
**Taxa exigida**, ou taxa mínima de atratividade: vem de fora do projeto. É a régua, tema de [aula:vpl].

**TIR modificada**: a TIR de um fluxo que você alterou antes de calcular. Está em "Linha a linha".

**Retorno sobre o investimento**: ganho dividido por custo, sem datas. Está em [aula:payback].

**Taxa de crescimento de uma aplicação**: coincide com a TIR só quando nada entra nem sai no meio do caminho.

# imagine
A bola na janela acerta em mostrar que duas respostas podem ser corretas ao mesmo tempo. Ninguém errou a conta; a pergunta "em que momento?" é que supunha um só.

Ela engana de três jeitos. Primeiro, os dois momentos da bola são igualmente reais, e uma das taxas pode não ter leitura útil. Uma tese da PUC-Rio analisa um campo de petróleo com custo de abandono no fim e encontra duas taxas: 18,4% e **menos** 20,6% ao ano [@sampaio2014, p. 129]. A segunda resolve a equação e não ajuda ninguém a decidir.

Segundo, a bola sempre passa pela janela se subir o bastante. Um projeto pode não ter TIR nenhuma. Um serviço que cobra adiantado e nunca exige investimento só tem entradas, e não há taxa que zere uma soma de números positivos.

Terceiro, a imagem sugere que o problema é a bola fazer curva. O engano mais caro da prática acontece com fluxos bem-comportados, de uma TIR só, quando alguém compara dois percentuais de tamanhos diferentes. Nesse caso não há curva para avisar.

# preveja
## Contar os sinais avisa, mas exagera o alarme
A regra que se ensina é contar as trocas de sinal do fluxo. A regra de Descartes garante que o número de TIRs maiores do que −100% não passa do número de trocas. Duas trocas, no máximo duas taxas. Muita gente lê "no máximo" como "provavelmente", e aí descarta a TIR sem necessidade.

Há um teste melhor, também de cabeça: some os fluxos sem desconto.

::: teorema Duas trocas e soma positiva
Se $f_0 < 0$, o fluxo troca de sinal uma ou duas vezes e a soma simples $\sum f_t$ é positiva, então existe exatamente **uma** TIR positiva.
:::

::: demonstracao
Escreva $x = 1/(1+\rho)$ e $P(x) = \sum f_t x^t$. Taxas positivas correspondem a $0 < x < 1$. Nas pontas, $P(0) = f_0 < 0$ e $P(1) = \sum f_t > 0$. Um polinômio que começa negativo e termina positivo cruza o zero um número ímpar de vezes no intervalo, contando repetições. Pela regra de Descartes, há no máximo duas raízes positivas. Ímpar e no máximo dois: exatamente uma.
:::

O resultado é atribuído a William Jean, de 1968, em uma revisão de Magni [@magni2016, p. 6]. Aplique à Folha Nova: $-1.000 + 2.300 - 1.320 = -20$. A soma é **negativa**, e o teste não dá garantia. Se o desmonte custasse 1.250 em vez de 1.320, a soma seria 50 e haveria uma TIR positiva só, apesar das duas trocas de sinal.

Guarde a versão curta: **duas trocas com soma positiva não preocupam. Duas trocas com soma negativa pedem a curva inteira.**

## O teste de quem tem muitas trocas: some aos poucos
Projetos com reformas no meio trocam de sinal várias vezes. Há um teste que cobre a maioria deles.

::: teorema Norstrøm
Seja $X_t = f_0 + f_1 + \dots + f_t$ o fluxo acumulado, com $X_0 < 0$ e $X_n > 0$. Se a sequência $X_0, \dots, X_n$ troca de sinal uma única vez, existe uma única TIR positiva $\rho$, e $\mathrm{VPL}(r) > 0$ se e só se $r < \rho$, para $r > 0$.
:::

::: demonstracao
Com $x = 1/(1+r)$ e $0<x<1$, some por partes:
$$ \sum_{t=0}^{n} f_t x^t = (1-x)\sum_{t=0}^{n-1} X_t x^t + X_n x^n = (1-x)\sum_{t=0}^{\infty} X_t x^t $$
em que $X_t = X_n$ para $t > n$. O sinal do VPL é o sinal da série. Seja $m$ o primeiro índice a partir do qual $X_t \ge 0$, e divida a série por $x^m > 0$:
$$ g(x) = \sum_{t<m} X_t\,x^{-(m-t)} + \sum_{t\ge m} X_t\,x^{t-m} $$
Na primeira soma, $X_t \le 0$ e $x^{-(m-t)}$ diminui quando $x$ cresce, então cada parcela cresce ou fica igual. Na segunda, $X_t \ge 0$ e cada parcela também cresce ou fica igual. Como $X_0 < 0$ e $X_n > 0$, $g$ é estritamente crescente. Quando $x \to 0$, $g \to -\infty$; quando $x \to 1$, $g \to +\infty$. Logo há um único zero $x^*$, e $g > 0$ para $x > x^*$, isto é, para $r < \rho = 1/x^* - 1$.
:::

O resultado é de Carl Norstrøm, de 1972, na mesma revisão [@magni2016, p. 6]; a prova é da aula. Um exemplo: o fluxo −100, 50, −20, 90, 40 troca de sinal três vezes. O acumulado é −100, −50, −70, 20, 60, que troca uma vez. Existe uma TIR positiva, 19,6%, e ela pode ser comparada com a taxa exigida sem medo.

## Um percentual convence mais do que o mesmo fato em número absoluto
Por que 50% de 10 mil parece melhor do que 30% de 100 mil? Não encontramos, nesta busca, um experimento publicado e aberto que compare TIR e VPL com gestoras e gestores decidindo. A medicina tem o caso gêmeo, e bem estudado.

Um remédio que reduz o risco de infarto de 2% para 1% pode ser descrito de dois jeitos. "Corta o risco pela metade" é a redução relativa. "Evita um infarto a cada cem pessoas tratadas" é a absoluta. As duas frases dizem a verdade. Uma revisão sistemática da Cochrane, coordenada por Elie Akl, reuniu 35 estudos com profissionais de saúde e consumidores. O formato relativo não foi mais bem *compreendido* do que o absoluto. Mas o efeito pareceu **maior** e a mensagem foi mais **persuasiva**, com diferença padronizada de 0,66 e intervalo de 95% entre 0,51 e 0,81 [@akl2011].

O paralelo é nosso: a TIR está para o VPL como a redução relativa está para a absoluta. As duas primeiras escondem a base; as duas últimas a mostram. A mesma revisão ensina prudência. Nenhum dos estudos envolveu quem formula políticas, e ainda faltava evidência sobre mudança de *comportamento*, e não só de impressão [@akl2011]. O que se pode levar para a sala é a prática que a medicina adotou para se proteger: **mostrar os dois números juntos, com a base ao lado.**

## Com que frequência o problema aparece de verdade
Para esta aula, sorteamos projetos com seis anos de vida e um custo final que vai de zero a 80% de tudo o que entrou. Depois contamos quantas taxas zeram o VPL entre 0% e 200%.

Antes do sorteio, veja o que o custo final faz com um projeto só. Ele custa 1.000 e rende 300 por ano durante cinco anos, 1.500 ao todo. O custo final chega no ano 6. A tabela traz o VPL.

| Custo final | VPL a 0% | A 5% | A 10% | A 15% | A 20% | Taxas que zeram |
|---|---|---|---|---|---|---|
| nenhum | 500 | 299 | 137 | 6 | −103 | uma, logo acima de 15% |
| 300, ou 20% das entradas | 200 | 75 | −32 | −124 | −203 | uma, entre 5% e 10% |
| 600, ou 40% das entradas | −100 | −149 | −201 | −254 | −304 | nenhuma |

A curva desce inteira. Ela cruza o zero uma vez ou já começa abaixo dele. Para cruzar duas vezes, precisaria começar negativa, subir e descer de novo, como na Folha Nova.

Agora os sorteios: mil projetos para cada custo final, com cinco entradas entre 100 e 500 cada uma.

| Custo final, sobre as entradas | Nenhuma taxa | Uma taxa | Duas taxas |
|---|---|---|---|
| 0% | 2,5% | 97,5% | 0% |
| 20% | 19,2% | 80,8% | 0% |
| 40% | 74,8% | 25,2% | 0% |
| 60% | 100% | 0% | 0% |
| 80% | 100% | 0% | 0% |

Nenhum dos cinco mil tem duas. Os projetos passam de "uma taxa" para "nenhuma taxa" conforme o custo final cresce, sem parar no meio. O desenho dos sorteios pesa no resultado: entradas espalhadas, custo inicial fixo, um custo só no fim. Mas ele concorda com o que Moshe Ben-Horin e Yoram Kroll concluíram por outro caminho. Para eles, várias TIRs são raras e exigem oscilações de fluxo pouco realistas, o que pode explicar por que a prática convive bem com a TIR [@benhorin2012].

O contraponto está na tese da PUC-Rio: em petróleo, o custo de abandono pode ser enorme, e duas taxas aparecem [@sampaio2014, p. 129]. **O risco é do setor, e não da matemática.** Mineração, energia, aterros, contratos com multa de saída e migrações com desligamento caro merecem a curva inteira. Uma assinatura de software com custo de implantação, quase nunca.

## O caso de tecnologia em que as duas taxas aparecem: pagar para antecipar
Há uma exceção comum, e ela não parece exceção. Uma migração vai economizar 100 no ano 2. Alguém propõe pagar 21 hoje, em equipe extra, para que a economia chegue no ano 1.

A economia não aumenta; ela muda de data. O fluxo da *decisão de antecipar* é a diferença entre os dois planos: −21 hoje, +100 no ano 1 e −100 no ano 2. São duas trocas de sinal, e a soma é −21. O teste da soma já acendeu a luz.

Resolvendo $-21 + 100x - 100x^2 = 0$, saem $x = 0{,}7$ e $x = 0{,}3$, ou seja, TIRs de **42,9%** e **233,3%**. A planilha mostra a primeira. Com exigência de 12%, 42,9% parece ótimo.

O VPL a 12% é $-21 + 89{,}3 - 79{,}7 = -11{,}4$. A proposta destrói valor. A conta faz sentido sem fórmula: receber 100 um ano antes, quando o dinheiro rende 12%, vale perto de 10, e não 21. A antecipação só compensaria se o dinheiro rendesse mais de 42,9% ao ano. **Aqui a TIR se lê ao contrário**: ela é a taxa *a partir da qual* vale a pena.

Toda proposta do tipo "gaste mais para receber antes" tem esse formato. O valor que ela traz *além* da antecipação, como sair antes de um risco ou chegar antes de uma concorrente, precisa entrar no fluxo com número próprio. É o assunto de [aula:atrasocusto].

# rodar
## A planilha devolve uma das respostas e não conta que havia outra
Não existe fórmula geral para a TIR de um projeto longo. A planilha procura: parte de um palpite, calcula o VPL e a inclinação da curva, anda na direção do zero e repete. A função do Excel faz uma busca assim. A documentação diz que ela parte do palpite, usa 10% quando ninguém informa um, tenta 20 vezes e devolve um erro se não chegar a uma resposta estável [@exceltir].

Acompanhe a busca na Folha Nova, partindo de 0%. O VPL ali é −20, e a curva sobe 3,4 para cada ponto de taxa. Para chegar a zero nesse ritmo, faltam 20 ÷ 3,4 = 5,9 pontos. Uma busca desse tipo anda até 5,9%, mede de novo e repete, até o passo ficar minúsculo.

| Palpite | Primeiros passos da busca | TIR na tela |
|---|---|---|
| 0% | 5,9%, 8,9%, 9,9%, 10,0% | 10% |
| 10% | já está no zero | 10% |
| 14% | −1,2%, 5,2%, 8,6%, 9,8%, 10,0% | 10% |
| 16% | 25,9%, 21,3%, 20,1%, 20,0% | 20% |
| 30% | 22,6%, 20,4%, 20,0% | 20% |

Olhe os palpites de 14% e 16%. São vizinhos, e terminam em respostas diferentes. Perto do topo a curva é quase plana, e um passo ali vai longe.

Com palpite abaixo do topo da curva, sai 10%. Acima, 20%. A tela mostra um número com casas decimais, e nenhum aviso. Duas pessoas com a mesma planilha e palpites diferentes levam TIRs diferentes à mesma reunião.

Três hábitos resolvem:

1. Coloque ao lado da TIR o VPL em cinco taxas, de zero até o dobro da exigida.
2. Calcule a TIR com dois palpites distantes. Se mudar, há mais de uma.
3. Se der erro, não troque o palpite até "funcionar". Talvez não exista TIR, e o erro é a informação.

## Por que a taxa maior perde: a curva de cada projeto
Dois projetos custam 1.000. O Rápido devolve 700, 500 e 100. O Lento devolve 100, 400 e 1.000. As TIRs são 19,1% e 17,1%. O Rápido parece melhor.

| Taxa exigida | VPL do Rápido | VPL do Lento | Melhor |
|---|---|---|---|
| 0% | 300,0 | 500,0 | Lento |
| 5% | 206,6 | 321,9 | Lento |
| 10% | 124,7 | 172,8 | Lento |
| 12% | 94,8 | 119,9 | Lento |
| 15% | 52,5 | 46,9 | Rápido |
| 20% | −11,6 | −60,2 | nenhum |

As curvas se cruzam em 14,4%. Abaixo disso, o Lento vale mais; acima, o Rápido. Essa taxa de cruzamento é a de Fisher, e se acha pela TIR da diferença entre os dois fluxos: 0, −600, −100, 900.

```svg alt="Curvas do VPL de dois projetos conforme a taxa. O Lento começa em 500 e o Rápido em 300; elas se cruzam em 14,4%; o Lento zera em 17,1% e o Rápido em 19,1%" legenda="O melhor projeto muda no cruzamento, e não onde cada curva toca o zero. Na vertical, o VPL; na horizontal, a taxa exigida. À esquerda dos 14,4%, o Lento vale mais; à direita, o Rápido. As TIRs, onde as curvas cruzam a linha do zero, não mostram isso."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><path d="M56 30V226" stroke="#a9b7c6" stroke-width="2"/><path d="M56 196.0H380" stroke="#a9b7c6" stroke-width="2"/><path d="M272.4 177.3V226" stroke="#e6edf3" stroke-width="2" stroke-dasharray="5 5"/><path d="M56.0 41.0L59.0 43.4L62.0 45.8L65.0 48.2L68.0 50.5L71.0 52.9L74.0 55.2L77.0 57.5L80.0 59.8L83.0 62.0L86.0 64.3L89.0 66.5L92.0 68.8L95.0 71.0L98.0 73.2L101.0 75.3L104.0 77.5L107.0 79.6L110.0 81.8L113.0 83.9L116.0 86.0L119.0 88.0L122.0 90.1L125.0 92.2L128.0 94.2L131.0 96.2L134.0 98.2L137.0 100.2L140.0 102.2L143.0 104.2L146.0 106.1L149.0 108.1L152.0 110.0L155.0 111.9L158.0 113.8L161.0 115.7L164.0 117.5L167.0 119.4L170.0 121.2L173.0 123.1L176.0 124.9L179.0 126.7L182.0 128.5L185.0 130.3L188.0 132.1L191.0 133.8L194.0 135.6L197.0 137.3L200.0 139.0L203.0 140.7L206.0 142.4L209.0 144.1L212.0 145.8L215.0 147.5L218.0 149.1L221.0 150.8L224.0 152.4L227.0 154.0L230.0 155.6L233.0 157.2L236.0 158.8L239.0 160.4L242.0 162.0L245.0 163.5L248.0 165.1L251.0 166.6L254.0 168.1L257.0 169.7L260.0 171.2L263.0 172.7L266.0 174.2L269.0 175.6L272.0 177.1L275.0 178.6L278.0 180.0L281.0 181.5L284.0 182.9L287.0 184.3L290.0 185.7L293.0 187.1L296.0 188.5L299.0 189.9L302.0 191.3L305.0 192.7L308.0 194.0L311.0 195.4L314.0 196.7L317.0 198.0L320.0 199.4L323.0 200.7L326.0 202.0L329.0 203.3L332.0 204.6L335.0 205.9L338.0 207.2L341.0 208.4L344.0 209.7L347.0 210.9L350.0 212.2L353.0 213.4L356.0 214.7L359.0 215.9L362.0 217.1L365.0 218.3L368.0 219.5L371.0 220.7L374.0 221.9L377.0 223.1" fill="none" stroke="#6aaeff" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" /><path d="M56.0 103.0L59.0 104.2L62.0 105.5L65.0 106.7L68.0 107.9L71.0 109.1L74.0 110.3L77.0 111.5L80.0 112.7L83.0 113.9L86.0 115.1L89.0 116.2L92.0 117.4L95.0 118.6L98.0 119.7L101.0 120.8L104.0 122.0L107.0 123.1L110.0 124.2L113.0 125.4L116.0 126.5L119.0 127.6L122.0 128.7L125.0 129.8L128.0 130.9L131.0 132.0L134.0 133.0L137.0 134.1L140.0 135.2L143.0 136.2L146.0 137.3L149.0 138.4L152.0 139.4L155.0 140.4L158.0 141.5L161.0 142.5L164.0 143.5L167.0 144.6L170.0 145.6L173.0 146.6L176.0 147.6L179.0 148.6L182.0 149.6L185.0 150.6L188.0 151.5L191.0 152.5L194.0 153.5L197.0 154.5L200.0 155.4L203.0 156.4L206.0 157.3L209.0 158.3L212.0 159.2L215.0 160.2L218.0 161.1L221.0 162.0L224.0 163.0L227.0 163.9L230.0 164.8L233.0 165.7L236.0 166.6L239.0 167.5L242.0 168.4L245.0 169.3L248.0 170.2L251.0 171.1L254.0 172.0L257.0 172.9L260.0 173.7L263.0 174.6L266.0 175.5L269.0 176.3L272.0 177.2L275.0 178.0L278.0 178.9L281.0 179.7L284.0 180.6L287.0 181.4L290.0 182.2L293.0 183.1L296.0 183.9L299.0 184.7L302.0 185.5L305.0 186.3L308.0 187.1L311.0 187.9L314.0 188.7L317.0 189.5L320.0 190.3L323.0 191.1L326.0 191.9L329.0 192.7L332.0 193.5L335.0 194.3L338.0 195.0L341.0 195.8L344.0 196.6L347.0 197.3L350.0 198.1L353.0 198.8L356.0 199.6L359.0 200.3L362.0 201.1L365.0 201.8L368.0 202.6L371.0 203.3L374.0 204.0L377.0 204.8" fill="none" stroke="#facc15" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" /><circle cx="272.4" cy="177.3" r="7" fill="#e6edf3"/><text x="120" y="54" font-size="17" fill="#6aaeff" text-anchor="start" font-weight="700">Lento</text><text x="64" y="164" font-size="17" fill="#facc15" text-anchor="start" font-weight="700">Rápido</text><text x="276.36" y="126" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">14,4%</text><text x="56" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="131" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">5%</text><text x="206" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">10%</text><text x="281" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">15%</text><text x="356" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">20%</text><text x="214" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">taxa exigida</text><text x="50" y="46" font-size="15" fill="#a9b7c6" text-anchor="end">500</text><text x="50" y="123.5" font-size="15" fill="#a9b7c6" text-anchor="end">250</text><text x="50" y="201" font-size="15" fill="#a9b7c6" text-anchor="end">0</text></svg>
```

O custo inicial é igual, então não é o tamanho de sempre. O que muda é *quanto dinheiro fica dentro e por quanto tempo*. O Rápido devolve 700 no primeiro ano e passa a render sobre pouco. O Lento mantém quase tudo investido por três anos. A TIR mede a qualidade de cada real dentro do projeto; o VPL mede a qualidade vezes a quantidade.

::: teorema Quando a TIR ordena certo
Sejam $A$ e $B$ dois projetos e $d = f^A - f^B$ a diferença. Suponha que $d$ tenha uma única taxa $\phi > 0$ que zera seu VPL e que $\mathrm{VPL}_d(r)>0$ para $r<\phi$. Então $A$ é melhor do que $B$ se e só se a taxa exigida é menor do que $\phi$.
:::

::: demonstracao
O VPL é linear nos fluxos: $\mathrm{VPL}_A(r) - \mathrm{VPL}_B(r) = \mathrm{VPL}_d(r)$. Pela hipótese, essa diferença é positiva exatamente quando $r < \phi$.
:::

O teorema não menciona a TIR de $A$ nem a de $B$. **As taxas individuais não têm informação suficiente para decidir entre os dois**, e nenhuma regra feita só com elas pode acertar sempre. Só a taxa da diferença decide, e para calculá-la é preciso ter os fluxos na mão. Quem os tem pode calcular o VPL direto.

## Dívida aumenta a TIR sem melhorar o projeto
Existem duas TIRs no mesmo empreendimento. A **do projeto** olha todo o dinheiro investido. A **de quem é sócio** olha só a parte que saiu do bolso dos sócios, depois de pagar a dívida. Vendas e apresentações costumam trazer a segunda, que é maior.

::: teorema Alavancagem em um período
Um projeto custa 1, rende $\rho$ e é financiado com uma fração $d$ de dívida a juros $i$ e $1-d$ de capital próprio. O retorno do capital próprio é
$$ \rho_e = \rho + \frac{d}{1-d}\,(\rho - i) $$
:::

::: demonstracao
No fim, o projeto entrega $1+\rho$ e a dívida leva $d(1+i)$. Sobra $1 + \rho - d - di$ para quem pôs $1-d$. Então
$$ \rho_e = \frac{1+\rho-d-di}{1-d} - 1 = \frac{\rho - di}{1-d} = \rho + \frac{d(\rho - i)}{1-d} $$
:::

Um projeto custa 100 e devolve 112 em um ano, em média: 119 se for bem, 105 se for mal, com chances iguais. Os juros são de 10%.

| Dívida | TIR média dos sócios | Se for bem | Se for mal |
|---|---|---|---|
| 0 | 12% | 19% | 5% |
| 70 | 16,7% | 40% | −6,7% |
| 90 | 30% | 100% | −40% |

A primeira coluna de resultados é a que aparece no material de venda. As outras duas contam o preço: a dívida estica o bom e o ruim. Se 12% é a exigência justa para o risco do projeto, ele tem VPL zero nas três linhas. **A TIR foi de 12% para 30% e nenhum valor foi criado.** Quem compara os 30% com uma exigência de 12% cometeu um erro de régua: o risco do capital próprio subiu, e a exigência deveria subir junto.

As exceções existem e têm nome. A dívida pode criar valor pelo imposto que poupa, ou por juros abaixo do mercado. As duas coisas se calculam em reais, como mostra [aula:vpl]. Quando ouvir uma TIR alta, pergunte: "é do projeto ou dos sócios, e com quanta dívida?"

## A TIR prometida só vale para quem fica até o fim
Quem compra um título público prefixado vê uma taxa na tela. É uma TIR. Suponha um papel que paga 1.000 em três anos, comprado a 12% ao ano, por 711,8. Se você esperar os três anos, recebe exatamente 12% ao ano.

Agora suponha que precise vender depois de um ano. O preço será o que o mercado aceitar naquele dia, para um papel de dois anos.

| Taxa do mercado após um ano | Preço de venda | O que você ganhou no ano |
|---|---|---|
| 9% | 841,7 | 18,2% |
| 12% | 797,2 | 12,0% |
| 15% | 756,1 | 6,2% |

O papel é o mesmo, a TIR contratada é a mesma, e o resultado foi de 6% a 18%. A TIR descreve o plano inteiro. Ela não diz o que acontece com quem sai no meio.

Projetos de tecnologia são interrompidos o tempo todo. Uma TIR de cinco anos, para um sistema que a empresa costuma trocar em três, é uma promessa sobre um futuro que quase nunca chega. Calcule também a TIR, ou melhor, o VPL, supondo a saída em cada ano.

## A média das TIRs não é a TIR da média
Um projeto de 100 tem dois futuros igualmente prováveis. No bom, devolve 150 em um ano: TIR de 50%. No ruim, devolve 104 depois de quatro anos: TIR de 1%. Alguém tira a média e escreve "TIR esperada de 25,5%".

A média dos fluxos é outra coisa: −100, 75, 0, 0 e 52. A TIR dela é **12,0%**. E, a 15% de exigência, o VPL é −5,1: o projeto destrói valor em média.

A diferença não é arredondamento. Tirar a média de taxas dá o mesmo peso a um dinheiro que ficou um ano investido e a outro que ficou quatro. O VPL não tem esse defeito, porque é linear: a média dos VPLs, 30,4 e −40,5, dá os mesmos −5,1 do fluxo médio. Em uma simulação com muitos cenários, há ainda um problema pior. Alguns cenários não têm TIR, e a planilha os descarta sem avisar. Costumam ser os piores.

**Em simulações, colete VPLs.** Se alguém pedir uma TIR, calcule uma só, a do fluxo médio, e diga que é isso.

## Juntar projetos esconde o ruim
O percentual tem outra fraqueza: ele aceita misturas. Suponha dois projetos de um ano, cada um com custo de 100 e taxa exigida de 10%. O primeiro devolve 160 e o segundo, 105.

| Proposta | TIR | VPL a 10% |
|---|---|---|
| projeto bom | 60% | 45,5 |
| projeto ruim | 5% | −4,5 |
| os dois em um pacote | 32,5% | 40,9 |

O pacote tem uma TIR excelente, mais do triplo da exigida, e contém um projeto que destrói 4,5. O VPL do pacote também é positivo, e por isso ninguém percebe olhando só o total. A diferença é que os VPLs se somam: $45{,}45 - 4{,}55 = 40{,}9$. Quem recebe a conta por partes enxerga a parte ruim. Com a TIR não há como separar: 60% e 5% não se somam nem se dividem para dar 32,5% sem conhecer os tamanhos.

Diante de um pacote, pergunte o que acontece com o VPL se cada parte for retirada.

# linhas
## Por que a busca funciona nos projetos comuns
A planilha procura a TIR com tentativas. Para o projeto comum, dá para provar que a busca acerta, e saber de onde partir.

::: teorema Newton em um projeto convencional
Suponha $f_0 < 0$, $f_t \ge 0$ para $t \ge 1$, algum deles positivo, e TIR $\rho > 0$. O método que parte de $r_0 = 0$ e repete $r_{j+1} = r_j - \mathrm{VPL}(r_j)/\mathrm{VPL}'(r_j)$ sobe sempre e converge para $\rho$.
:::

::: demonstracao
Para $r > -1$, $\mathrm{VPL}'(r) = -\sum t f_t (1+r)^{-t-1} < 0$ e $\mathrm{VPL}''(r) = \sum t(t+1) f_t (1+r)^{-t-2} > 0$. A curva desce e é convexa, então fica acima de qualquer reta tangente a ela.

Se $r_j < \rho$, o VPL é positivo e o passo é para a direita: $r_{j+1} > r_j$. A tangente zera em $r_{j+1}$, e a curva está acima dela, logo $\mathrm{VPL}(r_{j+1}) \ge 0$ e $r_{j+1} \le \rho$. A sequência cresce e não passa de $\rho$, portanto converge para algum $L \le \rho$. No limite o passo tende a zero, o que exige $\mathrm{VPL}(L) = 0$. A TIR é única, e $L = \rho$.
:::

Tire uma saída negativa do fim e a prova quebra: a curva deixa de ser convexa e de descer sempre. É o que se viu na Folha Nova, em que a resposta dependia do lado do topo em que o palpite caía. A confiança na ferramenta vem do formato do fluxo, e não da ferramenta.

## O mito do reinvestimento, desmontado
Você vai ouvir esta frase: "a TIR supõe que os recebimentos são reinvestidos à própria TIR, e o VPL supõe que são reinvestidos à taxa de desconto". Ela está em livros, sites de ensino e teses. A tese da PUC-Rio citada acima a apresenta como a principal origem dos conflitos entre os dois métodos [@sampaio2014, p. 24]. Carlo Alberto Magni e John Martin a chamam de falácia, e dizem que a teoria já a tinha resolvido há muito tempo [@magnimartin2017, p. 1].

Quem tem razão? Volte à conta do saldo. Quando o projeto paga 600 no ano 1, esse dinheiro abate a dívida e **sai da conta**. Nenhuma linha acompanha o que você fez com ele. Você pode guardar, distribuir aos sócios ou perder na rua: a TIR do projeto será a mesma, porque mede o rendimento do que ficou, e não do que saiu.

::: demonstracao Nem o VPL nem a TIR precisam de reinvestimento
Suponha crédito à taxa $r$. No dia zero, tome um empréstimo de $V = \sum_{t\ge1} f_t(1+r)^{-t}$ e use cada recebimento $f_t$ do projeto para pagar o empréstimo. Ele quita exatamente no ano $n$. O resultado é $V + f_0 = \mathrm{VPL}$ hoje e zero em todas as outras datas. Não sobra recebimento para reinvestir, e o ganho é o VPL.

Para a TIR de um fluxo com $f_0<0$ e os demais positivos, o VPL diminui com $r$. Logo $\rho > r$ se e só se $\mathrm{VPL}(r) > 0$, condição que acabou de ser obtida sem reinvestimento algum. O argumento é de Magni e Martin [@magnimartin2017, p. 1-2].
:::

De onde veio a confusão? Nos anos 1950, autores propuseram *supor* um reinvestimento para que os dois métodos dessem a mesma ordem. Era uma condição **suficiente** para resolver o conflito. Com o tempo, ela passou a ser contada como uma hipótese **escondida** nas fórmulas [@magnimartin2017, p. 3-4]. Os autores voltaram ao tema em 2025, porque a frase continua circulando [@magnimartin2025].

::: debate O contraexemplo de Keane
Dois projetos custam 100 e só um pode ser feito. $A$ devolve 144 no ano 2. $B$ devolve 100 no ano 1 e 30 no ano 2. As TIRs são 20% e 24%; os VPLs a 10%, 19 e 16.

A defesa usual de $B$ diz: "e se os 100 do ano 1 puderem render 24% em outro projeto, $C$?". Então $B$ termina com $124 + 30 = 154$, mais do que os 144 de $A$. Keane responde: se $C$ é independente, quem escolheu $A$ também pode fazer $C$, tomando 100 emprestados a 10%. Termina com $144 + 124 - 110 = 158$. $A$ continua melhor [@keane1975, p. 50-52].

O destino do dinheiro só importa se $C$ depende de $B$ existir. Nesse caso, $C$ faz parte de $B$ e deve entrar nos fluxos dele.
:::

A resposta de Keane tem uma condição: poder tomar 100 emprestados a 10%. Quando o crédito acabou, o dinheiro que volta cedo vale mais, e o que se fará com ele passa a contar. O próprio Keane trata esse caso à parte e conclui que a TIR continua sem servir. O que muda é a taxa do VPL, ou a conta passa a comparar programas inteiros de investimento [@keane1975, p. 57-59].

Então o que dizer na próxima vez que ouvir a frase? "O conflito vem do tamanho e da duração do capital investido, e não de um reinvestimento. Se o nosso caixa é limitado, vamos escrever o que faríamos com o dinheiro que volta."

## A TIR modificada responde a outra pergunta
A TIR modificada leva os recebimentos para o último ano a uma taxa $z$, traz os gastos para hoje a uma taxa $k$ e calcula o rendimento entre os dois totais:
$$ \mathrm{TIRM} = \left(\frac{\sum_{f_t>0} f_t(1+z)^{n-t}}{\sum_{f_t<0} \lvert f_t\rvert (1+k)^{-t}}\right)^{1/n} - 1 $$

Ela sempre existe quando há gastos e recebimentos, e é única. Com as duas taxas iguais à exigida, concorda com o VPL.

::: teorema TIRM e VPL aceitam os mesmos projetos
Se $z = k$, então $\mathrm{TIRM} > k$ se e só se $\mathrm{VPL}(k) > 0$.
:::

::: demonstracao
Seja $P$ o valor presente dos recebimentos e $G$ o dos gastos, ambos à taxa $k$. O numerador é $P(1+k)^n$ e o denominador é $G$. Então $1+\mathrm{TIRM} = (1+k)(P/G)^{1/n}$, que supera $1+k$ se e só se $P > G$, ou seja, $\mathrm{VPL}(k) = P - G > 0$.
:::

Na Folha Nova, a 12%, a TIRM é 12,03%. Um pouco acima de 12%, como o VPL de 1,3 já dizia. Uma resposta só, e o problema parece resolvido.

O preço está na expressão $(P/G)^{1/n}$. A TIRM é o índice de valor por real gasto, **diluído pelo número de anos**. Projetos de prazos diferentes não se comparam por ela. E o tamanho continua fora: 15% sobre 10 mil ainda perde para 13% sobre um milhão.

Há um segundo preço. Se $z$ é escolhido à parte, ele decide. No campo de petróleo da tese, com 13% de taxa exigida, a TIRM vai de 11,7% a 15,1% conforme o reinvestimento suposto vai de 10% a 15% [@sampaio2014, p. 131]. O mesmo campo, com os mesmos barris, é recusado ou aprovado por uma suposição sobre *outros* projetos. Magni e Martin resumem bem: ela é a TIR de uma carteira que inclui o projeto, e não a do projeto [@magnimartin2017, p. 4].

No Brasil, ela é pouco usada. Entre 51 companhias da bolsa, 12% disseram usar a TIRM sempre ou muitas vezes, contra 61% para a TIR [@souza2016, p. 527].

::: debate Duas correntes que quase não conversam
A tese de Antonio Carlos Sampaio Filho separa os autores em dois grupos. Para o primeiro, o VPL é o método correto, e a TIR é problemática e deveria ser abandonada ou usada só em casos específicos. O segundo, que ele chama de corrente do investimento, quer levar em conta o que se fará com o dinheiro que volta e aceita taxas diferentes para aplicar, financiar e descontar [@sampaio2014, p. 53]. A tese segue o segundo grupo. Keane, Magni e Martin negam o ponto de partida dele.

O desacordo é menos sobre matemática e mais sobre o **mundo** que cada um tem na cabeça. No primeiro, há um mercado de capitais que recebe e fornece dinheiro a uma taxa, e o destino das sobras não importa. No segundo, a empresa vive do próprio caixa, e o que volta cedo decide o que ela poderá fazer depois.

As duas descrições servem a empresas reais. Uma companhia com crédito aberto está perto do primeiro mundo. Uma pequena empresa de tecnologia, sem garantias para oferecer, está no segundo. O erro que as duas correntes condenam é o mesmo: esconder a suposição dentro de um percentual. Se o reinvestimento importa, escreva o plano dele no fluxo, com data e valor.
:::

## A taxa média: escolha o capital, e a taxa aparece
Magni propôs outra saída. O problema da TIR é que ela não só mede a taxa: ela *inventa* o capital investido em cada ano, por meio do saldo. E se o capital viesse de fora, por exemplo do balanço?

::: teorema Taxa interna média
Escolha qualquer sequência de capitais $c_0 = -f_0, c_1, \dots, c_{n-1}$, com $c_n = 0$. O rendimento de cada ano é $i_t = f_t + c_t - c_{t-1}$. Com $v = 1/(1+k)$, defina
$$ C = \sum_{t=1}^{n} c_{t-1}v^{t-1}, \qquad \bar\imath = \frac{1}{C}\sum_{t=1}^{n} i_t\,v^{t-1} $$
Se $C \ne 0$, então $\mathrm{VPL}(k) = v\,C\,(\bar\imath - k)$.
:::

::: demonstracao
Como $f_t = i_t + c_{t-1} - c_t$ para $t \ge 1$ e $f_0 = -c_0$,
$$ \mathrm{VPL}(k) = \sum_{t=1}^{n} v^t(i_t + c_{t-1}) - \sum_{t=0}^{n-1} v^t c_t = \sum_{t=1}^{n}\left[v^t i_t + v^t c_{t-1} - v^{t-1}c_{t-1}\right] $$
Use $v^{t-1} = (1+k)v^t$. O colchete vira $v^t(i_t - k\,c_{t-1})$. Portanto
$$ \mathrm{VPL}(k) = v\left(\sum_{t=1}^{n} v^{t-1} i_t - k\sum_{t=1}^{n} v^{t-1}c_{t-1}\right) = v\,(\bar\imath\, C - k\,C) $$
:::

A fórmula separa o que a TIR mistura: **valor = tamanho × (rendimento − exigência)**. $C$ é o tamanho, e $\bar\imath - k$ é a qualidade. Um exemplo com a Folha Nova a 12% mostra a parte estranha.

| Capital suposto no ano 1 | Tamanho $C$ | Taxa média | VPL |
|---|---|---|---|
| −1.200 | −71,4 | 10,0% | 1,3 |
| −1.100 | 17,9 | 20,0% | 1,3 |
| 0 | 1.000,0 | 12,1% | 1,3 |
| 500 | 1.446,4 | 12,1% | 1,3 |

As duas primeiras linhas são as duas TIRs, 10% e 20%. Com 10%, o tamanho é negativo: no balanço geral você tomou emprestado, e pagar 10% quando o dinheiro custa 12% é bom. Com 20%, você investiu, e receber 20% quando se exige 12% também é bom. **As duas taxas dizem a mesma coisa**, desde que se saiba se elas falam de um investimento ou de um empréstimo. É a leitura que Gordon Hazen propôs em 2003, e que aparece na revisão desta aula [@hazen2003].

A tabela também mostra o limite. A mesma sequência de fluxos aceita infinitas taxas médias, uma para cada história sobre o capital. Magni reconhece isso e tira daí uma conclusão forte: os fluxos sozinhos não determinam uma taxa de retorno; ela só existe depois que alguém diz quanto capital estava investido [@magni2016, p. 2-3].

## Como usar uma TIR quando há duas
O teorema da taxa média dá um uso prático para qualquer raiz, mesmo quando há várias. Use como capital o próprio saldo que ela cria.

::: teorema Leitura de uma TIR qualquer
Seja $\rho$ uma TIR e $S_t$ o saldo que ela gera. Defina $C_\rho = \sum_{t=1}^{n} S_{t-1}(1+k)^{-(t-1)}$. Então
$$ \mathrm{VPL}(k) = \frac{C_\rho\,(\rho - k)}{1+k} $$
:::

::: demonstracao
Tome $c_t = S_t$ no teorema anterior. Pela definição do saldo, $S_t = S_{t-1}(1+\rho) - f_t$, então $i_t = f_t + S_t - S_{t-1} = \rho\,S_{t-1}$. O rendimento é $\rho$ em todos os anos, e a taxa média é o próprio $\rho$.
:::

O procedimento cabe em três linhas. Escolha uma das TIRs, a que quiser. Calcule $C_\rho$. Se for positivo, você está investindo, e quer $\rho > k$. Se for negativo, está tomando emprestado, e quer $\rho < k$. Qualquer raiz leva à mesma decisão, porque o VPL do lado esquerdo não depende de qual foi escolhida.

O teorema também mostra por que a discussão "qual das duas é a verdadeira?" não tem resposta. As duas são, com capitais diferentes. E mostra o custo do caminho: para usar a TIR com segurança, foi preciso calcular um valor presente. Quem já o tem pode parar por aí.

## A prova de que não há conserto perfeito
Tantos remendos sugerem que falta achar o certo. Em 2024, Mikhail Sokolov mostrou que não há. Ele lista propriedades que qualquer medida de rentabilidade deveria ter e prova que, fora o critério do VPL, toda medida desse tipo fica indefinida para alguns projetos. Não se pode estender a TIR a todos os projetos sem violar uma propriedade razoável. O mesmo vale para o payback e para o índice de lucratividade [@sokolov2024, p. 1-2].

O artigo traz também a melhor defesa da TIR que lemos. Cada medida serve quando uma incerteza específica domina. Se o que não se sabe é a **taxa de desconto**, a TIR é a escolha indicada, porque diz até onde a taxa pode subir sem que o projeto deixe de valer. Se o que não se sabe é a **duração**, o payback descontado responde melhor. Se é a **escala das entradas**, o índice de lucratividade [@sokolov2024, p. 3].

Isso dá um papel decente à TIR em um estudo: não o de nota do projeto, e sim o de margem de segurança. "O projeto cria valor com qualquer taxa até 17%" é uma frase correta, útil e que ninguém confunde com lucro.

## O que a crítica à TIR costuma esconder
É justo virar a lente. O VPL ganha as comparações desta aula porque recebe uma informação a mais: a taxa exigida. Se ela estiver errada, ele erra com a mesma firmeza. A TIR não pede essa informação, e por isso é a única parte da análise que duas pessoas em desacordo sobre a taxa podem calcular e obter igual.

Há um uso público dessa qualidade. Muitos países limitam os juros de empréstimos, e o limite se aplica à taxa efetiva, com tarifas incluídas. Para saber se um contrato é legal, a autoridade precisa calcular a TIR dos fluxos dele [@sokolov2024, p. 1]. Ninguém pergunta à devedora qual é a sua taxa de desconto. A medida interna é a certa porque a pergunta é sobre o contrato, e não sobre quem o assina.

Uma divisão de trabalho resume as duas seções. **Para descrever um fluxo, a TIR. Para escolher entre fluxos, o VPL.** Quase todos os erros desta aula são de quem usou a primeira para fazer o serviço do segundo.

## Quando a taxa exigida muda no caminho
A TIR é um número só. O custo do dinheiro, não. Um projeto custa 100 e devolve 60 em cada um de dois anos. A TIR é 13,1%. Suponha que o dinheiro custe 8% no primeiro ano e 18% no segundo. O VPL é
$$ -100 + \frac{60}{1{,}08} + \frac{60}{1{,}08\times 1{,}18} = 2{,}6 $$
Agora inverta a ordem, 18% primeiro e 8% depois: o VPL é −2,1. O projeto é o mesmo, a TIR é a mesma e a média das taxas é a mesma. A decisão mudou, e a TIR não tem como avisar, porque não há uma taxa com a qual compará-la.

Em países em que o juro básico varia muito em poucos anos, esse caso não é curiosidade. Com taxas diferentes por ano, use o VPL com o desconto de cada período.

# quebre
## A estrada que rendia o dobro do que custava
Quando uma TIR vai parar em um contrato público, os enganos desta aula ganham tamanho de país. Nas primeiras concessões de rodovias federais brasileiras, nos anos 1990, o governo modelou o pedágio máximo a partir de uma TIR. Minoru Ito, em dissertação na FGV, comparou essas taxas com o custo de capital que as concessionárias de fato tiveram, medido depois, a partir dos balanços [@ito2015, p. 95-97].

| Etapa | TIR usada no projeto | Custo de capital medido depois | Diferença |
|---|---|---|---|
| primeira, 6 concessões | 17,8% | 9,2% | 8,6 pontos |
| segunda, 8 concessões | 8,8% | 6,5% | 2,4 pontos |

As taxas são reais, ao ano, e são médias. Na primeira etapa, a maior chegou a 24,0% e a menor foi 13,0%.

```svg alt="Barras em pares. Primeira etapa: TIR de 17,8% e custo de capital de 9,2%. Segunda etapa: 8,8% e 6,5%" legenda="A distância entre a taxa prometida e o custo do dinheiro encolheu de uma etapa para a outra. Taxas reais ao ano, médias das concessões de cada etapa. Dados de Ito, páginas 95 e 97; o desenho é da aula."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><path d="M20 196H384" stroke="#a9b7c6" stroke-width="2"/><rect x="52" y="53.68" width="48" height="142.32" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" /><text x="76" y="45.68" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">17,8%</text><rect x="110" y="122.72" width="48" height="73.28" rx="4" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="134" y="114.72" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">9,2%</text><text x="105" y="217" font-size="15" fill="#a9b7c6" text-anchor="middle">primeira etapa</text><rect x="236" y="125.36" width="48" height="70.64" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" /><text x="260" y="117.36" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">8,8%</text><rect x="294" y="144.32" width="48" height="51.68" rx="4" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="318" y="136.32" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">6,5%</text><text x="289" y="217" font-size="15" fill="#a9b7c6" text-anchor="middle">segunda etapa</text><rect x="40" y="232" width="14" height="12" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" /><text x="60" y="243" font-size="15" fill="#e6edf3" text-anchor="start">TIR usada no projeto</text><rect x="40" y="254" width="14" height="12" rx="4" fill="#16283d" stroke="#6aaeff" stroke-width="2" /><text x="60" y="265" font-size="15" fill="#e6edf3" text-anchor="start">custo de capital medido depois</text></svg>
```

O que 8,6 pontos fazem com o pedágio? Uma conta nossa, bem simplificada: para cada 100 investidos no início, com receita igual por 25 anos, uma TIR de 17,8% pede 18,1 por ano. Com 9,2%, pediria 10,3. **O pedágio líquido fica cerca de 75% maior.** Uma concessão de verdade tem obras ao longo do tempo, tráfego que cresce e impostos, então o número exato seria outro. A direção, não.

Ito conclui que as taxas da primeira etapa permitiram ganhos extraordinários e um custo social para quem usava a estrada, e que o regulador aprendeu nas etapas seguintes [@ito2015, p. 96, 104]. Dois cuidados. O custo de capital "medido depois" também é uma estimativa, com betas e risco país escolhidos pelo autor. E quem investiu nos anos 1990 não sabia que o país ficaria mais estável: parte da diferença pode ser o preço justo de um risco que não se realizou. O estudo não separa as duas coisas.

## A taxa que não envelhece
Há um segundo capítulo. O contrato promete manter o equilíbrio econômico, e durante anos isso foi lido como manter a **TIR original**. Se o governo pedia uma obra nova mais de dez anos depois, ela era remunerada pela taxa combinada no começo.

Pense no que isso significa. A TIR é uma propriedade de um conjunto de fluxos no dia em que ele foi desenhado. Usá-la para remunerar um investimento novo é afirmar que o custo do dinheiro nunca muda. Quem paga pedágio financia a diferença.

A saída adotada foi separar as contas. Em 2011, a agência reguladora passou a calcular o **fluxo de caixa marginal**: só os gastos e receitas do evento novo, após decisão do Tribunal de Contas da União [@fgv2019, p. 52]. Em linguagem desta aula, trocou-se a TIR do pacote pela análise do dinheiro a mais. É o raciocínio da parte "Agora você", escrito em norma.

::: debate Pode-se mexer na TIR de um contrato assinado?
**A favor.** O TCU chegou a afirmar que rentabilidades entre 16% e 24% vinham de parâmetros já irrealistas, e que revisar a tarifa mantendo a mesma taxa *perpetuava* o desequilíbrio [@fgv2019, p. 67].

**Contra.** O jurista Fernando Vernalha Guimarães responde que a TIR pertence ao projeto inteiro e à data do leilão. Só no fim se sabe qual foi. Trocá-la no caminho puniria quem aceitou um risco que deu certo e encareceria os contratos seguintes, porque ninguém confiaria na taxa combinada [@fgv2019, p. 70].

Os dois argumentos são compatíveis com o fluxo de caixa marginal: a taxa antiga vale para o que foi leiloado, e a nova, para o que foi acrescentado. O que não tem defesa é usar a antiga para o novo. A regra de um contrato específico é assunto de advocacia especializada.
:::

O caso vale para qualquer contrato longo de tecnologia. Um fornecedor que propõe "manter a margem original" em cada aditivo está usando uma TIR antiga para precificar um trabalho novo.

## A taxa baixa também tem vítimas
A história não termina com "a taxa era alta, baixaram, ficou bom". Na terceira etapa, a partir de 2013, a TIR usada na modelagem caiu para 7,3%, na média de seis contratos [@ito2015, p. 95]. Quem usava a estrada pagaria menos. O que aconteceu com as obras?

Henrique Carvalho de Souza reúne os dados em uma dissertação de 2024 na FGV, a partir de uma auditoria do TCU. Dos 1.439 km de duplicação esperados até 2016 e 2017, foram feitos 447, ou **31%** [@hsouza2024, p. 39-41]. Dos oito contratos da etapa, cinco pediram para devolver a estrada e um foi extinto [@hsouza2024, p. 48-49].

| Etapa | TIR média da modelagem | O que se observou depois |
|---|---|---|
| primeira | 17,8% | retorno muito acima do custo de capital |
| segunda | 8,8% | retorno perto do custo de capital; 2 de 8 pediram devolução |
| terceira | 7,3% | 31% das duplicações no prazo; 5 de 8 pediram devolução |

A tentação é concluir que 7,3% era pouco. Os dados não autorizam. As concessionárias apontam a recessão, a queda do tráfego, a mudança no financiamento e a alta de insumos [@hsouza2024, p. 49]. Quem venceu o leilão também ofereceu tarifa *menor* do que o teto, e aceitou uma TIR própria que não aparece nesses números. A segunda etapa, com taxa parecida, atrasou obras do mesmo jeito: 32% das duplicações [@hsouza2024, p. 39].

O que o caso mostra com segurança é mais útil. **Uma TIR de projeto não é uma previsão, e fixá-la não fixa o resultado.** Ela depende de tráfego, custo e prazo que ainda não aconteceram. Quando um deles falha, a taxa bonita da planilha vira obra parada, e quem espera na pista simples não aparece em nenhuma das colunas.

## O fundo cuja taxa nunca muda
Fundos que compram empresas costumam divulgar a TIR desde o início das operações. Ludovic Phalippou, de Oxford, aponta algo curioso nos relatórios públicos de uma das maiores gestoras, a KKR. A TIR bruta era de 26,3% em 2007. Em 2019, depois de doze anos e muitos fundos novos, era de 25,6% [@phalippou2020, p. 19].

A explicação está na aritmética. Ganhos antigos e rápidos dominam a equação, porque o que vem depois é dividido por potências altas de $1+\rho$. Um exemplo inventado: um fundo transforma 100 em 250 em três anos, TIR de 35,7%. Dez anos depois do começo, um segundo fundo do mesmo tamanho transforma 100 em 130 em cinco anos, 5,4% ao ano. A TIR conjunta é **34,1%**. Metade do dinheiro rendeu pouco, e o número mal se mexeu. Mesmo com um segundo fundo três vezes maior, ela fica em 29,8%.

Phalippou calcula que fundos do setor renderam, desde 2006, perto do que renderam índices de ações [@phalippou2020, p. 1]. O artigo registra respostas da indústria em anexo e é obra de um crítico conhecido, que declara não receber dinheiro de empresas citadas. O argumento sobre a TIR não depende dessa disputa: ele se confere com lápis.

## Atrasar o dinheiro melhora a nota
Um fundo pode usar um empréstimo de curto prazo para pagar a compra e só depois pedir o dinheiro aos investidores. Nada muda na empresa comprada. Compare os dois jeitos, com valores inventados.

A compra custa 100 e é vendida por 180 no fim do ano 5.

**Sem a linha de crédito**, o investidor paga 100 hoje. Em cinco anos, 100 viram 180. A taxa que faz isso é a raiz quinta de 1,80, menos 1: 12,5% ao ano.

**Com a linha**, o banco paga os 100 e cobra 6% ao ano. Dois anos depois, o investidor quita 100 × 1,06 × 1,06 = 112,4. Para ele, 112,4 viram 180 em três anos. A taxa é a raiz cúbica de 180 ÷ 112,36, menos 1: 17,0% ao ano.

| | Sem a linha | Com a linha |
|---|---|---|
| o investidor paga | 100, hoje | 112,4, no fim do ano 2 |
| recebe no fim do ano 5 | 180 | 180 |
| ganho em dinheiro | 80 | 67,6 |
| múltiplo, recebido sobre pago | 1,80 | 1,60 |
| TIR | 12,5% | 17,0% |

O investidor ganha **menos** com a linha de crédito, porque alguém pagou os juros: 67,6 em vez de 80. A TIR sobe de 12,5% para 17,0%, porque o relógio dele começou dois anos depois.

James Albertus e Matthew Denes mediram o efeito em fundos da América do Norte iniciados entre 2005 e 2017. Dos 740 fundos da amostra, 364 usaram essas linhas. Nos que usaram, a TIR anual sobe 1,9 ponto percentual, e o múltiplo, que divide o total recebido pelo total pago, *cai* 0,02 [@albertus2025, p. 3, 13-14]. O uso cresce quando a gestora está captando o próximo fundo e quando se aproxima da taxa a partir da qual recebe bônus [@albertus2025, p. 4-6]. É um estudo observacional, e os autores encontram também um motivo inocente: pedir dinheiro menos vezes facilita a administração.

A lição para fora desse mercado: **quando a TIR vira meta, há um jeito barato de melhorá-la, que é mexer nas datas.** Pagar o fornecedor mais tarde, antecipar uma entrada, começar a contar depois do piloto. Peça sempre a TIR junto com o ganho em dinheiro. Quando os dois andam em direções opostas, o ganho é que está dizendo a verdade. O fenômeno geral está em [aula:goodhart].

## Quem paga quando a taxa engana
O dinheiro desses fundos vem, em boa parte, de fundos de pensão. Phalippou descreve uma transferência de centenas de milhões de participantes de planos de aposentadoria para alguns milhares de pessoas do setor, e aponta a TIR como uma das razões para que ela passe despercebida [@phalippou2020, p. 4].

Uma das grandes gestoras citadas, a Blackstone, respondeu por escrito, e o autor publicou a resposta no mesmo artigo. Ela contesta os cálculos, afirma ter entregado resultado muito acima da bolsa a milhões de aposentados e lembra que investidores profissionais olham vários indicadores, e não só a TIR desde o início [@phalippou2020, p. 32-34]. Leia os dois lados sabendo que ambos têm algo a ganhar: um vende fundos; o outro tem reputação construída como crítico.

O ponto que sobra não depende de quem está certo sobre o retorno. Uma medida difícil de contestar protege quem a escolheu. A pessoa aposentada não vai pedir os fluxos com data. Em uma empresa, o lugar dela é ocupado por quem usa o sistema, pela equipe que herdará a manutenção e pela área que não foi chamada para a reunião. **Escolher a medida é um ato de poder**, e mostrar os fluxos junto com a taxa é a forma mais barata de dividi-lo.

## Quando a TIR ajuda a decidir melhor
Seria cômodo terminar dizendo "nunca use a TIR". Há um argumento sério no sentido contrário. Elazar Berkovitch e Ronen Israel estudaram, com um modelo, empresas em que a gestora sabe mais do que a sede e tem interesses próprios. Nessas condições, exigir o maior VPL informado leva a escolhas ruins, e critérios como a TIR e o índice de lucratividade podem vencer [@berkovitch2004].

A intuição que tiramos do resultado, e que é nossa: a TIR tem um defeito, desprezar o tamanho. Se quem propõe tem o defeito contrário, gostar demais do tamanho, os dois se compensam em parte. Uma régua torta pode corrigir uma mão torta.

Isso ajuda a explicar por que a TIR resiste há décadas às aulas de finanças. Nas pesquisas, ela empata com o VPL: 75,7% contra 74,9% entre diretores da América do Norte [@graham2001, p. 197], 60,2% contra 62,8% no Brasil [@benetti2022, p. 7]. Quem usa as duas não está necessariamente confuso.

## Verba curta: ordenar por percentual também falha
Um conselho comum diz que o VPL serve quando há dinheiro para tudo, e que, com verba limitada, deve-se ordenar os projetos pela TIR e descer a lista até o dinheiro acabar. Parece razoável: mais retorno por real. Veja um caso de um ano, com exigência de 10% e verba de 100.

| Projeto | Custo | VPL | VPL por real | TIR |
|---|---|---|---|---|
| S | 10 | 8 | 0,80 | 98% |
| Q | 50 | 20 | 0,40 | 54% |
| R | 50 | 18 | 0,36 | 50% |
| P | 100 | 30 | 0,30 | 43% |

Descendo pela TIR, entram S e Q. Sobram 40, e R não cabe. O valor criado é 28. A melhor escolha é Q com R, que usa toda a verba e cria 38. A lista ordenada deixou de fora mais de um quarto do valor, e o projeto de maior TIR não está na solução.

O problema é o de encher uma mochila com objetos inteiros. A ordem por valor unitário só garante o melhor resultado se os projetos puderem ser cortados em pedaços. Com poucos projetos, liste as combinações que cabem e some os VPLs. Com muitos, há programas de otimização que fazem isso, e o tema segue em [aula:portfolio].

Antes de otimizar, pergunte por que a verba é de 100. Se há um projeto que cria valor e fica de fora, o limite tem um custo, e ele pode ser dito em reais: aqui, com 110, caberiam S, Q e R, e o valor iria de 38 para 46. **Dez a mais na verba criam oito de valor.** É uma informação melhor para a diretoria do que qualquer ordenação.

## O piloto de TIR espetacular
Um piloto custa 10 e poupa 15 por ano, durante três anos. TIR de 139%. A versão completa custa 300 e poupa 140 por ano. TIR de 19%. Alguém conclui que o piloto foi um sucesso e que "a escala estragou o projeto".

A 12%, o piloto vale 26,0 e a versão completa, 36,3. A versão completa cria mais valor. A TIR do piloto é alta porque o denominador é minúsculo, e bases minúsculas produzem percentuais enormes em qualquer direção. Se o piloto tivesse custado 12 em vez de 10, a TIR cairia para perto de 112%, por uma diferença que cabe no erro de apontamento de horas.

Há um segundo motivo para desconfiar. O piloto costuma usar servidores, licenças e pessoas que já estavam pagos por outra área. O custo não sumiu; foi para outra linha. Antes de comparar as taxas, reponha esses custos.

## Onde a TIR não deve entrar

| Situação | Por que falha | Use |
|---|---|---|
| escolher um entre vários | ignora tamanho e duração | VPL, ou a TIR da diferença |
| soma simples negativa com duas trocas de sinal | pode haver duas taxas ou nenhuma | curva do VPL |
| sem investimento inicial | não há taxa que zere só entradas | VPL |
| taxas diferentes por ano | não existe uma régua para comparar | VPL com desconto de cada período |
| obrigação legal | os fluxos são só custos | menor valor presente dos custos |
| avaliar pessoas e áreas | ensina a escolher projetos pequenos e curtos | valor criado, com contexto |

A última linha merece um cuidado extra. Uma área cobrada pela TIR média recusa um projeto de 20% porque a sua média é 30%, mesmo com exigência de 10%. O número da área melhora, e a organização fica mais pobre. Quem segue a regra não errou; quem escreveu a regra, sim.

# agora
## Exercícios, do aquecimento à qualificação

::: exercicio 1. O saldo ano a ano
Um projeto custa 1.000 e devolve 400, 400 e 400. A TIR é 9,7%. Monte a conta do saldo e diga quanto ele rendeu, em dinheiro, em cada ano.
:::

::: solucao
| Ano | Saldo no início | Rendimento a 9,7% | Recebido | Saldo no fim |
|---|---|---|---|---|
| 1 | 1.000,0 | 97,0 | 400 | 697,0 |
| 2 | 697,0 | 67,6 | 400 | 364,6 |
| 3 | 364,6 | 35,4 | 400 | 0,0 |

O rendimento total é 200, que é o ganho simples. Ele encolhe porque o dinheiro dentro do projeto encolhe. Quem disser "rende 97 por ano" confundiu a taxa com uma aplicação que não devolve nada até o fim.
:::

::: exercicio 2. Precisa da curva?
Classifique cada fluxo: TIR positiva única garantida, ou é preciso ver a curva? (a) −500, 300, 300, −50. (b) −500, 900, −420. (c) −100, 50, −20, 90, 40. (d) 200, 150, 100.
:::

::: solucao
(a) Duas trocas, soma 50, positiva: única garantida.

(b) Duas trocas, soma −20: veja a curva. A equação $-500 + 900x - 420x^2 = 0$ tem discriminante $810.000 - 840.000 < 0$. Não há TIR nenhuma, e o VPL é negativo em qualquer taxa.

(c) Três trocas, e o acumulado troca uma vez: única garantida, pelo teorema de Norstrøm.

(d) Nenhuma troca: não existe TIR. O VPL é positivo em qualquer taxa.
:::

::: exercicio 3. A diferença decide
Volte ao Rápido (−1.000, 700, 500, 100) e ao Lento (−1.000, 100, 400, 1.000). A taxa exigida é 12%, mas finanças avisa que pode chegar a 16% no ano que vem. O que você recomenda?
:::

::: solucao
O cruzamento é 14,4%. A 12%, o Lento vale 25,2 a mais. A 16%, o Rápido passa à frente. A decisão depende de a taxa passar de 14,4%, e isso é uma pergunta que finanças pode discutir.

Uma boa recomendação diz as duas coisas: "escolho o Lento a 12%; a escolha se inverte acima de 14,4%". Quem recomenda o Rápido porque 19,1% é maior do que 17,1% chega a uma resposta que só vale em um cenário que não é o de hoje, por um motivo que não vale em nenhum.
:::

::: exercicio 4. O pacote
Uma diretoria apresenta três iniciativas juntas, com TIR de 28% e exigência de 12%. Escreva as três perguntas que você faria antes de aprovar.
:::

::: solucao
1. Qual é o VPL de cada uma separada? Uma delas pode ser negativa e viajar escondida.
2. Alguma depende da outra? Se a segunda só existe por causa da primeira, elas se avaliam juntas, e isso precisa estar escrito.
3. Qual é o VPL do pacote sem a pior? Se sobe, a pior sai.

Pedir a TIR de cada uma ajuda menos: não dá para saber quanto valor cada percentual representa sem os tamanhos.
:::

::: exercicio 5. Uma prova curta
Mostre que, se todos os fluxos de um projeto forem multiplicados por um número positivo $\lambda$, a TIR não muda e o VPL fica multiplicado por $\lambda$. O que isso diz sobre comparar projetos pela TIR?
:::

::: solucao
$\sum \lambda f_t(1+r)^{-t} = \lambda \sum f_t(1+r)^{-t}$. O VPL é multiplicado por $\lambda$. Como $\lambda > 0$, a soma da esquerda é zero exatamente quando a da direita é zero, então as taxas que zeram são as mesmas.

Uma barraca e uma rede de mil barracas idênticas têm a mesma TIR. Qualquer regra que olhe só para a TIR é obrigada a ser indiferente entre as duas, embora uma valha mil vezes a outra. A cegueira ao tamanho é da definição, e nenhuma forma de calcular a cura.
:::

::: exercicio 6. A dívida que melhora a foto
Um projeto de um ano custa 1.000 e devolve 1.090. A exigência para esse risco é 11%. Alguém propõe financiar 80% a juros de 7% e apresenta uma TIR dos sócios de 17%. Confira a conta e diga se o projeto deve ser aprovado.
:::

::: solucao
A conta está certa: $\rho_e = 9\% + \frac{0{,}8}{0{,}2}(9\% - 7\%) = 17\%$.

A comparação está errada. Os 17% são de um capital que ficou muito mais arriscado, e os 11% são a exigência do projeto sem dívida. Na régua do projeto, a TIR é 9%, menor do que 11%, e o VPL é $1.090/1{,}11 - 1.000 = -18{,}0$. O projeto destrói valor.

Sobra uma pergunta boa: por que alguém emprestaria a 7% para um projeto cujo risco pede 11%? Ou há uma garantia que não está na conta, e ela tem custo, ou o empréstimo é subsidiado, e então o valor do subsídio se calcula à parte.
:::

::: exercicio 7. Real contra nominal
Um projeto tem TIR de 9% com fluxos em preços de hoje. A exigência é de 12% nominal, e a inflação esperada, 4%. Passa?
:::

::: solucao
A TIR nominal é $1{,}09 \times 1{,}04 - 1 = 13{,}4\%$, acima de 12%. Passa, se os preços do projeto acompanharem a inflação. Pela outra régua, a exigência real é $1{,}12/1{,}04 - 1 = 7{,}7\%$, menor do que 9%. As duas comparações concordam. A que não vale é 9% contra 12%.
:::

::: exercicio 8. Vale pagar para antecipar?
Uma equipe pode gastar 30 a mais hoje para que uma receita única de 200 chegue no ano 2, e não no ano 3. A exigência é 15%. Calcule o VPL da antecipação e o máximo que se deveria pagar. Sem calcular a TIR, diga se ela seria uma boa conselheira aqui.
:::

::: solucao
O fluxo da decisão é −30 hoje, +200 no ano 2 e −200 no ano 3. O VPL é $-30 + 151{,}2 - 131{,}5 = -10{,}3$. O máximo a pagar é 19,7: o valor de receber 200 um ano antes, a 15%, visto de hoje.

A TIR seria má conselheira. O fluxo troca de sinal duas vezes e a soma simples é −30. Pode haver duas taxas, ou nenhuma. Se a equipe acredita que chegar antes traz *mais* do que 200, por exemplo porque uma concorrente está perto, esse ganho é o argumento de verdade e precisa de um número.
:::

## Um caso com mais de uma resposta defensável

::: exercicio 9. A clínica Vale do Sol
A rede de clínicas é fictícia e os valores, em milhares de reais, foram inventados. Ela precisa trocar o sistema de prontuário e só pode fazer um dos dois projetos.

| Ano | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| **Essencial** | −800 | 300 | 400 | 400 | 300 | 0 |
| **Completo** | −2.000 | 500 | 800 | 1.000 | 900 | −300 |

O gasto do ano 5 no Completo é a migração dos dados para fora, exigida em contrato. O que se sabe:

- Finanças usa 10%, "que pode cair para 8% com o novo financiamento".
- O fornecedor do Completo destaca o maior ganho total. O do Essencial, a TIR de 26,6% contra 16,5%.
- A rede tem 2.000 disponíveis, e não há outro projeto na fila.
- Na última troca de sistema, os ganhos do primeiro ano vieram pela metade.
- A equipe de enfermagem diz que o Essencial não cobre duas tarefas que hoje são feitas em papel. Ninguém pôs isso em dinheiro.

Recomende, com números.
:::

::: solucao
**Os testes iniciais.** O Completo troca de sinal duas vezes, e a soma simples é 900, positiva. A TIR positiva é única. O argumento de tamanho invalida a comparação de 26,6% com 16,5%.

**O VPL.**

| Taxa | Essencial | Completo | Melhor |
|---|---|---|---|
| 8% | 358,8 | 400,0 | Completo |
| 10% | 308,7 | 295,5 | Essencial |
| 12% | 262,1 | 197,7 | Essencial |

**O dinheiro a mais.** A diferença entre os dois, −1.200, 200, 400, 600, 600 e −300, tem TIR de 9,5%. Os 1.200 extras rendem um pouco menos do que 10% e um pouco mais do que 8%. A decisão está em cima do muro.

**O histórico.** Com metade dos ganhos do ano 1, a 10%, o Essencial cai para 172,4 e o Completo para 68,2. O Essencial aguenta melhor. A 8%, eles ficam em 219,9 e 168,5: a ordem também se inverte.

Respostas defensáveis:

1. **Essencial.** Empata ou ganha a 10%, resiste melhor ao atraso e deixa 1.200 livres. Exige dizer o que será feito com as duas tarefas em papel.
2. **Completo**, se o financiamento a 8% estiver *assinado* e se o valor das duas tarefas for estimado e somar mais do que a perda. É preciso mostrar a conta.
3. **Adiar por prazo curto** para medir o tempo gasto nas tarefas em papel, se isso puder ser feito em semanas. A diferença entre os dois é pequena, e a informação que falta é barata.

Não se defende: escolher pela TIR; escolher pelo ganho sem desconto; ou usar 8% porque é a taxa que aprova o Completo.

**Como corrigir.** Dois pontos para cada item: verifica a unicidade da TIR; compara por VPL ou pela diferença; percebe que a escolha vira entre 8% e 10%; testa o histórico; trata a fala da enfermagem como dado que falta, e não como opinião. Perde dois pontos quem diz que a TIR "está errada": ela está certa e responde a outra pergunta.
:::

## Para usar na segunda-feira: seis perguntas a uma TIR
Quando alguém mostrar um percentual em um slide, siga a ordem. Pare na primeira resposta ruim.

1. **Mostre os fluxos com data.** Sem eles, não há o que discutir.
2. **Qual é a soma sem desconto, e quantas vezes o sinal troca?** Duas trocas com soma negativa pedem a curva inteira.
3. **Quanto isso vale em dinheiro, na nossa taxa?** O VPL ao lado do percentual, sempre.
4. **É uma escolha entre alternativas?** Então quero a TIR da diferença, ou os dois VPLs.
5. **As datas mudaram desde a última versão?** Se a TIR subiu e o ganho em dinheiro caiu, alguém mexeu no relógio.
6. **É real ou nominal, do projeto ou dos sócios?** Sem isso, não dá para escolher a régua.

Uma frase pronta, para usar sem constranger ninguém: "O percentual ajuda a ver a folga. Para escolher, vamos pôr o valor em reais ao lado?"

A aula ensina o raciocínio. Ela não recomenda investimento, e decisões de aplicação do seu dinheiro pedem profissional habilitado.

## Uma pesquisa pequena que dá para fazer
**Pergunta.** Ver a TIR antes do VPL muda a escolha entre dois projetos de tamanhos diferentes?

**Método.** Um experimento com 80 a 120 pessoas que aprovam orçamentos, ou estudantes de pós-graduação. Todas recebem os mesmos cinco pares de projetos. Por sorteio, um grupo vê primeiro a TIR, outro vê primeiro o VPL e o terceiro vê os dois lado a lado. A medida é quantas vezes escolhem o projeto de maior VPL. Peça também uma frase de justificativa.

**Análise.** Compare a proporção de acertos entre os grupos, com intervalo de confiança. Registre o plano antes de coletar.

**Ameaças à validade.** Casos no papel não têm chefe nem bônus. Quem estudou finanças reconhece a pegadinha; pergunte a formação e analise em separado. Cinco pares cobrem poucos formatos de fluxo.

**O que o resultado mudaria.** Se mostrar os dois lado a lado resolver, a correção é de formulário, e não de treinamento.

# lembrar
## Onde a discussão está aberta

::: aberto Por que a TIR sobrevive?
Há quem veja ignorância, há quem veja uma correção para o gosto por projetos grandes [@berkovitch2004], e há quem veja uma resposta adequada à dúvida sobre a taxa [@sokolov2024, p. 3]. As pesquisas de uso não decidem, porque perguntam *se* a TIR é usada, e não *para quê*. **Como investigar:** ler atas e formulários de aprovação e registrar em que momento cada medida aparece e qual delas é citada quando as duas discordam. **Ameaça:** documentos registram a justificativa, que pode ter vindo depois da decisão.
:::

::: aberto Que taxa um contrato de trinta anos deveria ter?
Taxa fixa dá segurança a quem investe e pode custar caro a quem usa. Taxa que flutua faz o contrário. Barbosa, Guerra e Sampaio discutem formas flexíveis para concessões [@fgv2019, p. 72]. **Como investigar:** comparar contratos com e sem ajuste da taxa quanto a número de propostas, tarifa e obras entregues. **Ameaça:** contratos flexíveis nasceram em outra época, com outros juros. **O que mudaria a conclusão:** leilões com taxa flexível que atraem tantas propostas quanto os de taxa fixa, no mesmo período.
:::

::: aberto O problema das várias TIRs é raro em tecnologia?
Ben-Horin e Kroll dizem que é raro em geral [@benhorin2012]. Nossa simulação concorda, com fluxos inventados. Não encontramos, nesta busca, uma contagem em projetos reais de tecnologia, em que o desligamento e a saída de contrato pesam. **Como investigar:** reunir fluxos aprovados de uma organização, incluir os custos de saída e aplicar os dois testes desta aula. **Ameaça:** o custo de saída costuma faltar no arquivo, e é ele que cria o problema.
:::

## O que faria esta aula mudar de ideia
**"Decida pelo VPL."** O teorema de Sokolov e o modelo de Berkovitch e Israel mostram dois mundos em que outra medida é preferível: quando a taxa é a grande dúvida e quando quem informa os fluxos tem interesse. Se a sua empresa vive no segundo mundo, corrigir o incentivo vem antes de discutir a fórmula.

**"A TIR de fundos engana."** O estudo de Albertus e Denes mede uma forma de distorção, em fundos da América do Norte. Outros mercados e outros períodos podem ser diferentes.

**"A taxa das primeiras concessões foi alta demais."** Depende de quanto valia, em 1995, o risco de investir em uma estrada por 25 anos. Medido depois, todo risco que não aconteceu parece caro.

## Se você guardar três frases
1. A TIR é o rendimento do dinheiro **que ainda está dentro**. Ela não conhece o tamanho nem o destino do que saiu.
2. Para escolher entre dois, olhe o VPL ou a TIR **da diferença**.
3. Quando a TIR sobe e o ganho em dinheiro cai, acredite no dinheiro.

O percentual volta na próxima aula, sem datas. Em [aula:payback] você vê o que se perde quando a conta esquece o tempo por completo.
