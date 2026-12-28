# ideia
## Quatro números que descrevem uma única máquina
Na primeira passada, receita recorrente, cancelamento e custo de aquisição apareceram como peças de uma mesma folha. Dá para dizer com precisão por que elas não se separam. Uma assinatura é um **estoque** com duas portas. O estoque é a base de assinantes. Por uma porta entram os novos, por outra saem os que cancelam. Todo o resto é preço posto em cima desse movimento.

::: definicao O modelo mínimo desta aula
Seja $N_t$ a base no fim do mês $t$, $a$ as chegadas por mês, $c$ a fração que cancela por mês, $m$ a margem mensal por assinante e $C$ o custo de trazer um assinante. Então:

$$ N_{t+1} = (1 - c)\,N_t + a \qquad\qquad \text{sobra}_{t+1} = m\,N_{t+1} - C\,a $$

A primeira conta fala de pessoas. A segunda fala de dinheiro. Nenhuma das quatro letras aparece sozinha.
:::

O modelo é pobre de propósito: trata $a$, $c$, $m$ e $C$ como constantes e todo assinante como igual. As partes seguintes quebram essas hipóteses uma a uma, e cada quebra corresponde a um erro que empresas de verdade cometeram.

Massimiliano Bonacchi, Kalin Kolev e Baruch Lev, que estudaram empresas de assinatura listadas nos Estados Unidos, chegaram à mesma lista por outro caminho: receita média por cliente, custo para adquirir, custo do serviço e cancelamento. E avisam que as peças se empurram. Subir o preço ou piorar o serviço aumenta a margem e também aumenta as saídas [@bonacchi2015, p. 1025-1026]. Quem melhora um número por vez costuma pagar a conta em outro.

## Receita recorrente não é receita, e também não é caixa
A sigla **MRR** nomeia a receita recorrente mensal; **ARR**, a anual. As duas soam contábeis e não são. A receita contábil nasce quando o serviço é entregue. O caixa nasce quando o dinheiro chega. A receita recorrente é uma terceira coisa: uma **taxa**, a velocidade em que os contratos de hoje renderiam se nada mudasse.

Um plano anual separa as três. Uma coralista paga 600 reais em 1º de outubro por doze meses de Pauta. O caso é inventado; a regra é do CPC 47, a norma brasileira de receita, equivalente à IFRS 15.

| Em 31 de dezembro | Valor | De onde sai |
|---|---|---|
| Caixa que entrou | 600 | o pagamento de outubro |
| Receita do ano | 150 | três dos doze meses já entregues |
| Passivo de contrato | 450 | nove meses que ainda se deve à cliente |
| MRR | 50 | 600 ÷ 12 |
| ARR | 600 | 50 × 12 |

O nome da terceira linha merece atenção. A norma chama de **passivo de contrato** a obrigação de entregar aquilo que a cliente já pagou [@cpc47, item 106]. Aqueles 450 não são sobra: são dívida em forma de serviço. Uma empresa que vende muitos planos anuais em dezembro tem caixa cheio, receita pequena e uma dívida grande de trabalho. Se gastar o caixa como se fosse lucro, passará nove meses atendendo sem dinheiro novo.

## Cada empresa escreve a sua definição, e isso foi contado
A primeira passada disse que não há norma para essas siglas. A frase tem medida. Em 2022, a Ordway, que vende sistemas de cobrança e portanto tem interesse no tema, leu os relatórios anuais de cerca de 125 empresas de software listadas nos Estados Unidos. Sessenta e seis citavam a ARR ou uma variante, e 54 dessas explicavam o que queriam dizer. As explicações divergiam em pontos que mudam o número: planos mensais entram ou não; cliente que assinou e ainda não começou a usar entra ou não; renovação atrasada continua contada ou não; serviço de consultoria entra ou não [@ordway2022, p. 2-3].

O mesmo relatório encontrou três famílias de cálculo: o preço mensal atual vezes doze, o valor total do contrato repartido pelos meses, e a receita do último mês vezes doze [@ordway2022, p. 3]. Veja o que as três fazem com **um só contrato**, inventado para a aula. Ele dura 14 meses, com 2 gratuitos e 12 a 500 reais. No último mês houve 300 reais de uso extra.

| Método | Conta | ARR |
|---|---|---|
| Preço atual vezes doze | 500 × 12 | 6.000 |
| Valor do contrato repartido | 6.000 ÷ 14 × 12 | 5.143 |
| Último mês vezes doze | 800 × 12 | 9.600 |

O maior é quase o dobro do menor, sem nenhuma mentira. A diferença é de definição.

Com a retenção acontece igual. Em outro estudo da mesma casa, com 135 empresas, 97 publicavam a **retenção líquida**, que mede quanto a receita dos clientes antigos cresceu ou encolheu. Havia 30 nomes para ela [@ordway2024, p. 16, 18]. E só 7 das que publicavam a líquida mostravam também a **bruta**, que ignora os aumentos e revela as perdas [@ordway2024, p. 20]. Adiante se verá o que essa ausência esconde.

::: definicao Seis termos, com o que cada um deixa de fora
- **MRR:** soma dos preços mensais dos contratos ativos. Deixa de fora impostos, inadimplência e custo.
- **Cancelamento de clientes:** saídas do mês ÷ base do começo do mês. Deixa de fora o tamanho de quem saiu.
- **Retenção bruta de receita:** receita que os clientes de um ano atrás ainda pagam, limitada ao que pagavam. Nunca passa de 100%.
- **Retenção líquida de receita:** a mesma conta, com os aumentos. Pode passar de 100%.
- **CAC:** gasto de vendas e divulgação ÷ clientes novos. Deixa de fora quem teria vindo de qualquer jeito.
- **LTV:** margem esperada de um cliente enquanto ele fica. É previsão, e as outras cinco são medidas.
:::

A última linha é a mais esquecida. Cinco desses termos olham para trás e podem ser conferidos em uma base de dados. O LTV olha para a frente. Ele tem margem de erro, e quase nunca ela aparece.

## O LTV também tem mais de um dono
Siddharth Singh e Dipak Jain reuniram as definições da literatura acadêmica e mostraram que elas diferem de modo sutil. Dwyer soma os benefícios esperados menos os custos de servir, e **não** desconta o custo de aquisição. Berger e Nasr descontam. Kumar, Ramani e Bohling falam de fluxos de caixa acumulados, descontados pelo custo de capital [@singh2013, p. 3-4]. A proposta deles resolve a confusão com dois nomes: valor do **cliente**, para quem já chegou, e valor do **interessado**, que inclui o custo de trazê-lo [@singh2013, p. 4-5].

A diferença decide discussões. Para quem já é assinante, os 360 foram gastos e não voltam: a pergunta é quanto ainda vale cuidar dele, e o CAC não entra. Para quem ainda não veio, os 360 são uma escolha. Usar o mesmo LTV nas duas conversas é um convite a contar o CAC duas vezes ou nenhuma. Esta aula segue a primeira passada: LTV é margem, sem descontar o CAC, e os dois são comparados lado a lado.

## O contrato muda o que se consegue ver
Fader e Hardie separam duas situações. Na **contratual**, a saída é observada: a pessoa cancela ou deixa de renovar. Na **não contratual**, ninguém avisa. Uma loja de partituras avulsas não sabe se a regente que comprou em março foi embora ou está ensaiando [@fader2007, p. 77, 84].

A palavra "churn" só tem sentido direto no primeiro caso. No segundo, o que se tem é uma probabilidade de a pessoa ainda estar ativa, inferida pelo histórico. Muita empresa que vende por crédito ou por uso, sem mensalidade, copia o vocabulário da assinatura e inventa uma regra: "quem não compra há 90 dias saiu". A regra pode ser útil. Ela é uma decisão, e troca de 90 para 120 dias muda o cancelamento sem mudar ninguém.

## Vizinhas que respondem a outras perguntas
| Pergunta | Onde mora |
|---|---|
| Em quanto tempo um gasto volta, em geral, e o que o prazo esconde? | [aula:payback] |
| Quanto custa servir uma unidade que o negócio reconhece? | [aula:unitario] |
| Qual cliente dá prejuízo hoje? | [aula:margemunit] |
| Como comparar dinheiro de datas diferentes? | [aula:vpl] |
| Esse ganho teria acontecido sem o gasto? | [aula:roiarmadilha] |
| A base cresce, fica parada ou encolhe, e com que margem? | esta aula |

# imagine
## O que a piscina mostra e o que ela esconde
**Onde acerta.** A matrícula custa antes e a mensalidade devolve depois. Quem sai no segundo mês deixou prejuízo. Está tudo ali.

**Onde engana.** A escola de natação tem um tamanho. Quando as raias enchem, matricular mais alguém exige outra piscina, e a margem por aluno muda de degrau. Em software, atender mais um assinante custa pouco até certo ponto, e a sensação de que "cabe todo mundo" faz a divulgação parecer sempre boa. O limite do software costuma aparecer em outro lugar: no suporte, na implantação e, como a próxima parte mostra, na própria taxa de saída.

**O que esconde.** Na piscina, quem falta é visto. A professora sabe quem parou de vir. Em uma assinatura digital, alguém pode pagar oito meses sem abrir o aplicativo, e a folha registra um cliente fiel. Stefano DellaVigna e Ulrike Malmendier acompanharam 7.752 pessoas em três academias dos Estados Unidos. Quem escolhia a mensalidade de mais de 70 dólares ia, em média, 4,3 vezes por mês, a mais de 17 dólares por visita, com um passe de 10 dólares por visita à disposição [@dellavigna2006, p. 694]. A receita recorrente desses meses é real. Se ela é sinal de satisfação ou de esquecimento, a folha não diz.

# preveja
## "Doze meses para recuperar" vale para quem fica doze meses
A resposta da primeira passada divide 360 por 30 e chega a 12 meses. A conta está certa para **um** assinante que não sai. Só que, com 5% de saída por mês, uma boa parte sai antes.

Siga cem assinantes que chegaram juntos. Eles custaram 36.000. No primeiro mês, os cem pagam e deixam 3.000 de margem. No segundo, 95 pagam. No terceiro, cerca de 90. Depois de doze meses, o grupo deixou, por pessoa que entrou, 276 reais, e não 360. O dinheiro do grupo volta no mês 18.

$$ \text{margem acumulada até o mês } n = m\,\frac{1-(1-c)^n}{c} \qquad\Rightarrow\qquad n^* = \frac{\ln\!\left(1 - \dfrac{C\,c}{m}\right)}{\ln(1-c)} $$

Com $m = 30$, $c = 0{,}05$ e $C = 360$, a conta dá 17,9.

```svg alt="Margem acumulada por pessoa que entrou: a linha de quem fica cruza 360 no mês 12; a do grupo todo, no mês 18" legenda="As duas linhas começam juntas. A amarela se curva porque, a cada mês, menos gente paga. O dinheiro do grupo volta seis meses depois."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><path d="M50.0 20.0L50.0 230.0L384.0 230.0" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linejoin="round"/><path d="M50.0 118.4L376.0 118.4" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linejoin="round" stroke-dasharray="5 5"/><path d="M50.0 230.0L63.0 220.7L76.0 211.4L89.0 202.1L102.0 192.8L115.0 183.5L128.0 174.2L141.0 164.9L154.0 155.6L167.0 146.3L180.0 137.0L193.0 127.7L206.0 118.4L219.0 109.1L232.0 99.8L245.0 90.5L258.0 81.2L271.0 71.9L284.0 62.6L297.0 53.3L310.0 44.0" fill="none" stroke="#6aaeff" stroke-width="3.5" stroke-linejoin="round"/><path d="M50.0 230.0L63.0 220.7L76.0 211.9L89.0 203.5L102.0 195.5L115.0 187.9L128.0 180.7L141.0 173.9L154.0 167.4L167.0 161.2L180.0 155.4L193.0 149.8L206.0 144.5L219.0 139.5L232.0 134.7L245.0 130.2L258.0 125.9L271.0 121.8L284.0 117.9L297.0 114.2L310.0 110.7L323.0 107.3L336.0 104.2L349.0 101.2L362.0 98.3" fill="none" stroke="#facc15" stroke-width="3.5" stroke-linejoin="round"/><circle cx="206" cy="118" r="7" fill="#6aaeff"/><circle cx="283" cy="118" r="7" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M50.0 230.0L63.0 220.7L76.0 211.9L89.0 203.5L102.0 195.5L115.0 187.9L128.0 180.7L141.0 173.9L154.0 167.4L167.0 161.2L180.0 155.4L193.0 149.8L206.0 144.5L219.0 139.5L232.0 134.7L245.0 130.2L258.0 125.9L271.0 121.8L284.0 117.9L297.0 114.2L310.0 110.7L323.0 107.3L336.0 104.2L349.0 101.2L362.0 98.3"/></circle><text x="196" y="60" font-size="16" text-anchor="end" fill="#6aaeff" font-weight="700">quem fica</text><text x="256" y="192" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">o grupo todo</text><text x="58" y="110.4" font-size="15" text-anchor="start" fill="#a9b7c6">custo: 360</text><text x="206" y="250" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">12</text><text x="282.7" y="250" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">18</text><text x="50" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="362" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">24</text><text x="210" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">meses depois de chegar</text></svg>
```

A fórmula traz um aviso que a divisão não traz. Se $C$ for maior que $m/c$, o logaritmo não existe: o grupo **nunca** devolve o que custou, por mais que se espere. A divisão simples, nesse caso, ainda responde um número de meses com ar de normalidade. Foi o que aconteceu com os anúncios da revista na primeira passada: 700 ÷ 30 daria 23 meses e pouco, e o prejuízo é certo.

Há uma leitura em razão que serve de atalho. Chame de $k$ a razão entre LTV e CAC. Quando a saída mensal é pequena, o tempo de recuperação do grupo é, aproximadamente, $-\ln(1 - 1/k)$ vezes a permanência média.

| LTV ÷ CAC | Parte da permanência média gasta para recuperar |
|---|---|
| 1,2 | 179% |
| 1,5 | 110% |
| 1,67 (o Pauta) | 92% |
| 2 | 69% |
| 3 | 41% |
| 5 | 22% |

A tabela dá uma razão aritmética para a preferência por razões altas. Muita gente repete que a razão boa é 3. Não encontramos, nesta busca, estudo que mostre que empresas acima de 3 vivem mais; as páginas que repetem a regra são de fornecedores e de fundos. O que se pode demonstrar é mais modesto: abaixo de cerca de 1,58, o grupo leva mais tempo para devolver o gasto do que uma pessoa fica, em média.

## A permanência média não é a permanência comum
"A pessoa fica 20 meses" é outra frase que a intuição lê errado. Vinte é a média, puxada por poucos que ficam muito. Com 5% ao mês, metade de um grupo já saiu no mês 14, e só 36% chegam ao mês 20. Quem planeja o suporte para "o assinante de 20 meses" planeja para uma minoria.

## Uma taxa de cancelamento medida em um mês é um palpite largo
Dez saídas em 200 dão 5%. Se o mês fosse repetido com os mesmos hábitos e outro acaso, sairiam 6, ou 14. O intervalo de Wilson, que trata bem proporções pequenas, põe a taxa verdadeira entre 2,7% e 9,0%, com 95% de confiança.

Agora leve a faixa até o LTV. Com 2,7%, cada cliente vale 1.096. Com 9,0%, vale 335, menos do que os 360 que custou. **O mesmo mês de dados é compatível com um negócio ótimo e com um que perde dinheiro.** Nenhuma discussão sobre a vírgula do LTV faz sentido antes dessa conta.

```svg alt="Faixa do valor do cliente, de 335 a 1.096, com 600 no meio e a marca do custo de 360 perto da ponta esquerda" legenda="A barra mostra os valores compatíveis com um mês de dados. A linha tracejada é o custo. Um pedaço da barra fica à esquerda dela: ali, cada cliente dá prejuízo."
<svg viewBox="0 0 400 212" font-family="system-ui"><rect width="400" height="212" fill="#0f1419"/><text x="200" y="28" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">saída medida: 10 em 200</text><text x="78.6" y="62" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">9,0%</text><text x="174.0" y="62" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">5,0%</text><text x="352.56" y="62" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">2,7%</text><rect x="79" y="84" width="274" height="26" rx="13" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><circle cx="174" cy="97" r="10" fill="#facc15"/><path d="M87.6 76.0L87.6 150.0" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-linejoin="round" stroke-dasharray="5 4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M82.2 97.0L349.0 97.0"/></circle><text x="74.6" y="136" font-size="16" text-anchor="end" fill="#fb8b8b" font-weight="700">335</text><text x="174.0" y="136" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">600</text><text x="352.56" y="136" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">1.096</text><text x="93.6" y="168" font-size="15" text-anchor="start" fill="#fb8b8b">custo de trazer: 360</text><text x="200" y="198" font-size="15" text-anchor="middle" fill="#a9b7c6">valor de cada cliente (LTV)</text></svg>
```

O intervalo supõe que as saídas são independentes. Se uma federação de corais cancelar dez contas de uma vez, a incerteza verdadeira é maior.

## O que as pessoas esperam da fidelidade
Peça a alguém que preveja o que muda com o tempo de casa. A resposta comum: o cliente antigo custa menos, aceita pagar mais e traz amigos. Werner Reinartz e V. Kumar testaram as três ideias em quatro empresas, com mais de 16 mil clientes seguidos por quatro anos [@reinartz2002, p. 87]. A ligação entre tempo de casa e lucro foi de fraca a moderada, com correlações de 0,20 a 0,45. Em nenhuma das quatro o cliente antigo foi, de modo consistente, mais barato de atender. Na que vendia tecnologia a empresas, ele pagava de 5% a 7% **menos** [@reinartz2002, p. 88-89].

O texto saiu em uma revista de gestão, com o método resumido, e não descreve nenhuma das quatro como negócio de assinatura. Vale como freio na certeza, e não como lei contrária.

## O contrato que prende menos pode segurar mais
Mais uma previsão para testar. Em uma academia, há plano mensal, que se cancela a qualquer momento, e plano anual, com compromisso. Quem fica mais de um ano com mais frequência? A aposta natural é o anual: a pessoa assinou por doze meses.

Nos dados de DellaVigna e Malmendier, foi o contrário. Quem escolheu o mensal teve 17% mais chance de continuar matriculado depois de um ano, e pagava mais caro pela liberdade de sair [@dellavigna2006, p. 694]. A explicação dos autores é que as pessoas superestimam a própria disciplina, para treinar e para cancelar. No plano anual, a data de vencimento obriga a decidir. No mensal, ninguém pergunta nada.

Para quem lê a folha do Pauta, o aviso é duplo. O tipo de contrato muda a curva de saída por razões que não são satisfação. E comparar a saída do plano mensal com a do anual, sem olhar o uso, leva a elogiar o plano que faz as pessoas esquecerem.

# rodar
## A base tem um teto, e ele não depende de onde você começou
Jonas comemorou 15 chegadas. Téo contou 10 saídas. A base subiu de 200 para 205, e a sala saiu achando que o Pauta cresce. Ele cresce, e já dá para dizer onde para.

::: teorema O teto da base
Com chegadas constantes $a$ e saída constante $c$, com $0 < c < 1$, a base converge para $N^* = a/c$, qualquer que seja o tamanho inicial.
:::

::: demonstracao
Escreva $D_t = N_t - a/c$, a distância até o teto. Substituindo em $N_{t+1} = (1-c)N_t + a$:

$$ D_{t+1} = (1-c)N_t + a - \frac{a}{c} = (1-c)\left(N_t - \frac{a}{c}\right) = (1-c)\,D_t $$

Logo $D_t = (1-c)^t D_0$. Como $0 < 1-c < 1$, a distância encolhe até zero.
:::

Para o Pauta, 15 ÷ 5% dá **300 assinantes**. A folha pode mostrar crescimento todo mês durante anos, cada vez menor, e a base nunca passa disso sem que uma das duas letras mude. A distância que falta cai pela metade a cada 14 meses.

```svg alt="Duas curvas partem de 200 assinantes: com 5% de saída, a base se aproxima de 300; com 4%, de 375" legenda="As linhas tracejadas são os tetos. As duas curvas têm as mesmas 15 chegadas. O que muda o teto é a saída."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><path d="M52.0 20.0L52.0 220.0L384.0 220.0" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linejoin="round"/><path d="M52.0 106.0L376.0 106.0" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linejoin="round" stroke-dasharray="5 5"/><path d="M52.0 34.8L376.0 34.8" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linejoin="round" stroke-dasharray="5 5"/><path d="M52.0 201.0L62.6 191.7L73.2 183.4L83.8 175.8L94.4 169.0L105.0 162.9L115.6 157.3L126.2 152.3L136.8 147.8L147.4 143.7L158.0 140.1L168.6 136.7L179.2 133.7L189.8 131.0L200.4 128.6L211.0 126.4L221.6 124.4L232.2 122.6L242.8 121.0L253.4 119.5L264.0 118.2L274.6 117.0L285.2 115.9L295.8 115.0L306.4 114.1L317.0 113.3L327.6 112.6L338.2 112.0L348.8 111.4L359.4 110.8L370.0 110.4" fill="none" stroke="#facc15" stroke-width="3.5" stroke-linejoin="round"/><path d="M52.0 201.0L62.6 188.0L73.2 176.0L83.8 164.9L94.4 154.7L105.0 145.3L115.6 136.6L126.2 128.6L136.8 121.3L147.4 114.5L158.0 108.2L168.6 102.5L179.2 97.2L189.8 92.3L200.4 87.8L211.0 83.6L221.6 79.8L232.2 76.2L242.8 73.0L253.4 70.0L264.0 67.2L274.6 64.7L285.2 62.3L295.8 60.2L306.4 58.2L317.0 56.3L327.6 54.7L338.2 53.1L348.8 51.7L359.4 50.3L370.0 49.1" fill="none" stroke="#34d399" stroke-width="3.5" stroke-linejoin="round"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M52.0 201.0L62.6 191.7L73.2 183.4L83.8 175.8L94.4 169.0L105.0 162.9L115.6 157.3L126.2 152.3L136.8 147.8L147.4 143.7L158.0 140.1L168.6 136.7L179.2 133.7L189.8 131.0L200.4 128.6L211.0 126.4L221.6 124.4L232.2 122.6L242.8 121.0L253.4 119.5L264.0 118.2L274.6 117.0L285.2 115.9L295.8 115.0L306.4 114.1L317.0 113.3L327.6 112.6L338.2 112.0L348.8 111.4L359.4 110.8L370.0 110.4"/></circle><text x="46" y="206.0" font-size="15" text-anchor="end" fill="#a9b7c6">200</text><text x="46" y="111.0" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">300</text><text x="46" y="39.75" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">375</text><text x="374" y="154.0" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">5% saem por mês</text><text x="178" y="68.75" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">4% saem</text><text x="52" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="179.2" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">24</text><text x="370.0" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">60</text><text x="215" y="262" font-size="15" text-anchor="middle" fill="#a9b7c6">meses, com 15 chegadas por mês</text></svg>
```

A consequência para a decisão de Cora é direta. Baixar a saída de 5% para 4% leva o teto de 300 para 375. Trazer 4 pessoas a mais por mês, com a mesma saída, leva a 380. São quase iguais, como na conta da primeira passada. O que muda é o que acontece depois: as 4 pessoas a mais custam 1.440 reais todo mês, para sempre, e o teto cai de volta no mês em que a verba acabar.

Crescimento líquido é uma medida que envelhece mal. "Mais 5 por mês" hoje, com 200 na base, será "mais 2" quando a base chegar a 260, com o mesmo esforço e o mesmo produto. Ninguém piorou. O balde ficou mais cheio e, por isso, vaza mais.

::: experimento Ache o seu teto em dois minutos
Divida as chegadas do último trimestre pela taxa trimestral de saída. Compare com a base de hoje. Se o resultado for menor que a base, você já está encolhendo, mesmo que o mês passado tenha sido bom. Se for pouco maior, a meta de dobrar a base pede outra taxa, e não outro anúncio. Repita com a borda ruim do intervalo de confiança.
:::

## Crescer consome caixa, e existe uma velocidade máxima
Cada assinante novo começa como um buraco de 360. Quem traz muitos ao mesmo tempo cava muitos buracos. O programa abaixo começa uma empresa do zero, com 15 chegadas no primeiro mês, e aumenta as chegadas em um ritmo fixo. Ele devolve o fundo do caixa e o mês em que o saldo volta a zero, em cinco anos.

```python rodar
def simular(crescimento, meses=60):
    margem, custo, saida = 30, 360, 0.05
    base, chegadas = 0.0, 15.0
    caixa, fundo, mes_fundo, volta = 0.0, 0.0, 0, None
    for mes in range(1, meses + 1):
        base = base * (1 - saida) + chegadas
        caixa += base * margem - chegadas * custo
        if caixa < fundo:
            fundo, mes_fundo = caixa, mes
        if volta is None and caixa > 0:
            volta = mes
        chegadas *= 1 + crescimento
    return fundo, mes_fundo, volta


for g in (0.00, 0.02, 0.03, 0.04, 0.05):
    fundo, mes, volta = simular(g)
    quando = f"zera no mês {volta}" if volta else "não zera"
    print(f"{g:.0%} ao mês: fundo {fundo:9,.0f} no mês {mes:2}, {quando}")
```

Com chegadas constantes, a empresa precisa de 38 mil reais e se paga em três anos e meio. A 3% ao mês, precisa de 65 mil e ainda não voltou ao zero no quinto ano. A 5% ao mês, o caixa só desce. **É a mesma assinatura, com o mesmo LTV e o mesmo CAC.** O negócio que parece melhor no gráfico de clientes é o que quebra primeiro sem dinheiro de fora.

Existe uma fronteira exata, e ela sai em quatro linhas.

::: teorema A velocidade que se paga sozinha
Se as chegadas crescem a uma taxa constante $g > 0$ por mês, há bastante tempo, o caixa mensal é positivo se, e somente se, $g < g^*$, com

$$ g^* = \frac{m - c\,C}{C - m} \qquad (C > m) $$
:::

::: demonstracao
Seja $a$ o número de chegadas do mês atual. As de $k$ meses atrás foram $a/(1+g)^k$, e sobrou delas a fração $(1-c)^k$. A margem do mês soma todas as turmas:

$$ m\,a \sum_{k=0}^{\infty} \left(\frac{1-c}{1+g}\right)^k = m\,a\,\frac{1+g}{g+c} $$

O gasto do mês é $C\,a$. O caixa é positivo quando $m(1+g) > C(g+c)$, isto é, quando $m - cC > g\,(C - m)$. Como $C > m$, divide-se sem trocar o sinal.
:::

Para o Pauta, $g^* = (30 - 18) \div 330 = 3{,}6\%$ ao mês, ou 53% ao ano. Acima disso, cada mês de crescimento precisa de investidor, empréstimo ou pagamento adiantado.

A fronteira tem um segundo nome. Ela é a taxa interna de retorno de um assinante: a taxa que zera o valor presente de pagar 360 e receber 30 por mês enquanto ele fica. Os cuidados com esse tipo de taxa estão em [aula:tir]. Aqui ela ganha um sentido físico: **uma empresa de assinatura não consegue crescer, com o próprio dinheiro, mais depressa do que cada cliente rende.**

```svg alt="Saldo de caixa em 60 meses: com chegadas constantes, desce a 38 mil negativos e volta; com 3% ao mês, chega a 65 mil negativos; com 5%, não para de cair" legenda="Mesmo cliente, mesmo custo, três ritmos de crescimento. Acima de 3,6% ao mês, a linha não volta."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><path d="M58.0 80.0L384.0 80.0" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linejoin="round"/><path d="M58.0 20.0L58.0 232.0" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linejoin="round"/><path d="M58.0 80.0L68.4 89.3L78.8 97.0L89.2 103.2L99.6 108.2L110.0 112.0L120.4 114.7L130.8 116.5L141.2 117.4L151.6 117.5L162.0 116.9L172.4 115.7L182.8 114.0L193.2 111.7L203.6 108.9L214.0 105.8L224.4 102.2L234.8 98.3L245.2 94.1L255.6 89.7L266.0 84.9L276.4 80.0L286.8 74.8L297.2 69.5L307.6 63.9L318.0 58.3L328.4 52.5L338.8 46.6L349.2 40.5L359.6 34.4L370.0 28.2" fill="none" stroke="#34d399" stroke-width="3.5" stroke-linejoin="round"/><path d="M58.0 80.0L68.4 89.4L78.8 97.8L89.2 105.2L99.6 111.8L110.0 117.6L120.4 122.7L130.8 127.1L141.2 130.9L151.6 134.1L162.0 136.8L172.4 139.1L182.8 140.9L193.2 142.3L203.6 143.3L214.0 143.9L224.4 144.2L234.8 144.2L245.2 143.8L255.6 143.1L266.0 142.2L276.4 140.9L286.8 139.4L297.2 137.6L307.6 135.5L318.0 133.2L328.4 130.5L338.8 127.6L349.2 124.3L359.6 120.8L370.0 117.0" fill="none" stroke="#facc15" stroke-width="3.5" stroke-linejoin="round"/><path d="M58.0 80.0L68.4 89.5L78.8 98.4L89.2 106.7L99.6 114.5L110.0 121.9L120.4 129.0L130.8 135.9L141.2 142.6L151.6 149.1L162.0 155.6L172.4 162.2L182.8 168.8L193.2 175.5L203.6 182.5L214.0 189.8L224.4 197.4L234.8 205.4L245.2 214.0L255.6 223.1" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-linejoin="round"/><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="4s" repeatCount="indefinite" path="M58.0 80.0L68.4 89.5L78.8 98.4L89.2 106.7L99.6 114.5L110.0 121.9L120.4 129.0L130.8 135.9L141.2 142.6L151.6 149.1L162.0 155.6L172.4 162.2L182.8 168.8L193.2 175.5L203.6 182.5L214.0 189.8L224.4 197.4L234.8 205.4L245.2 214.0L255.6 223.1"/></circle><text x="52" y="85" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><text x="52" y="148.7" font-size="15" text-anchor="end" fill="#facc15">−65</text><text x="52" y="222.2" font-size="15" text-anchor="end" fill="#a9b7c6">−140</text><text x="300" y="36" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">chegadas constantes</text><text x="380" y="172" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">+3% ao mês</text><text x="212" y="222" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">+5% ao mês</text><text x="182.8" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">24</text><text x="307.6" y="252" font-size="15" text-anchor="middle" fill="#a9b7c6">48</text><text x="215" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">meses; saldo em milhares</text></svg>
```

Três alavancas mexem na fronteira sem tocar no produto. Cobrar o ano adiantado traz o caixa para a frente, e cria a dívida de serviço vista na parte anterior. Pagar a comissão em parcelas, enquanto o cliente fica, espalha o $C$. Reduzir o $C$ com indicação em vez de anúncio muda a conta inteira. Nenhuma delas melhora o LTV. Todas podem decidir se a empresa chega viva ao próximo ano.

## A base e as chegadas são dois retratos diferentes
O desafio da primeira passada mostrou que metade dos assinantes são corais, com 2% de saída, e metade são pessoas sozinhas, com 8%. Pergunte agora: de cada dez pessoas que **chegam**, quantas são corais?

A resposta intuitiva é cinco. Em uma base estável, é duas. Dos 100 corais saem 2 por mês; das 100 pessoas saem 8. Para a base ficar como está, precisam chegar 2 corais e 8 pessoas. Quem sai depressa precisa ser reposto depressa, e por isso domina a porta de entrada e é minoria na sala.

| | Corais | Pessoas sozinhas | Todos |
|---|---|---|---|
| Na base | 100 | 100 | 200 |
| Chegam por mês, em equilíbrio | 2 | 8 | 10 |
| LTV | 1.500 | 375 | |
| Média de quem **chega** | | | 600 |
| Média de quem **está** | | | 937,50 |

As duas últimas linhas resolvem uma discussão que costuma terminar em voto. O valor médio de quem chega é $0{,}2 \times 1.500 + 0{,}8 \times 375 = 600$. É exatamente o LTV da folha. O valor futuro médio de quem já está é $0{,}5 \times 1.500 + 0{,}5 \times 375 = 937{,}50$.

::: teorema A taxa única acerta quem chega e erra quem está
Em uma base estável, formada por grupos com saídas constantes $c_i$, o LTV calculado com a taxa agregada é igual à média do LTV de quem chega. Se os grupos têm saídas diferentes, ele é menor que a média do valor futuro de quem está.
:::

::: demonstracao
Seja $w_i$ a parte do grupo $i$ na base. A taxa agregada é $\bar c = \sum w_i c_i$. Em equilíbrio, o grupo $i$ responde por $w_i c_i / \bar c$ das chegadas. A média do LTV de quem chega é

$$ \sum_i \frac{w_i c_i}{\bar c}\cdot\frac{m}{c_i} = \frac{m}{\bar c}\sum_i w_i = \frac{m}{\bar c} $$

A média de quem está é $m \sum w_i / c_i$. A função $1/c$ é convexa, e pela desigualdade de Jensen $\sum w_i/c_i \ge 1/\sum w_i c_i$, com igualdade só se todos os $c_i$ forem iguais.
:::

A primeira metade é a Lei de Little com outra roupa: base igual a chegadas vezes permanência. A versão geral está em [aula:little]. A segunda metade é o resultado que Fader e Hardie tornaram conhecido. No exemplo deles, com cinco turmas anuais de 10 mil clientes, a conta com uma taxa única avalia a base em 4,95 milhões de dólares, e a conta por grupo, em 7,94 milhões. Erro de 38% para baixo [@fader2010, p. 85-87]. No Pauta, 600 contra 937,50 é um erro de 36%.

A prova é da aula e vale na base estável. O Pauta ainda cresce, e nele a igualdade é aproximada.

**O que muda na reunião.** O grupo que domina as chegadas deixa 375 e custa 360. O lucro da folha vem quase todo de dois corais por mês. A pergunta de Jonas deixa de ser "quantos chegaram?" e passa a ser "quantos **corais** chegaram?".

## Descontar o tempo derruba primeiro quem já estava na beira
O LTV da primeira passada soma reais de hoje com reais de daqui a três anos. Com uma taxa de desconto $d$ por mês e o primeiro pagamento na chegada, a soma muda para:

$$ \text{LTV} = m\,\frac{1+d}{d+c} $$

A 1% ao mês, o LTV geral cai de 600 para 505. O dos corais cai de 1.500 para 1.010, e o das pessoas sozinhas, de 375 para 337. A última conta é a que interessa: 337 é **menos** que 360. O grupo que chegava ao lucro por 15 reais, sem desconto, dá prejuízo quando se reconhece que o dinheiro tem custo.

A escolha de $d$ não é detalhe de planilha, e quem a fornece é a área de finanças. O caminho está em [aula:vpl].

## Três meses não bastam para saber se a saída caiu
Téo propôs baixar de 5% para 4% a saída de quem chega. Cora vai querer conferir. Faça a conta do que ela verá em um trimestre.

Chegam 15 por mês. Somando os meses que cada um passa como cliente, os três primeiros meses rendem cerca de 87 meses de observação. Com saída de 5%, espera-se perder 4,4 pessoas. Com 4%, 3,5. A diferença entre o plano funcionar e não funcionar é **uma pessoa**. O acaso produz diferenças maiores toda semana.

Quanta gente seria preciso? Para distinguir 5% de 4% em um mês, com 80% de chance de perceber a melhora e 5% de alarme falso, a fórmula usual de duas proporções pede cerca de 6.700 assinantes **em cada grupo**. O Pauta tem 200.

Isso não condena o plano. Condena o jeito de conferir. Téo já tinha dado a pista: sete dos dez que saíram nem chegaram a abrir a segunda partitura. Abrir a segunda partitura é um fato que acontece em dias, com quase todo mundo, e que muda muito se a ajuda funcionar. Para notar uma subida de 50% para 80% nesse passo, com a mesma segurança, são precisas cerca de 39 pessoas por grupo. A 15 por mês, metade com ajuda e metade sem, são pouco mais de cinco meses.

::: exemplo O acordo que Cora pode assinar
- **O que medimos primeiro:** a fração de corais novos que abre a segunda partitura em 14 dias, com e sem a ligação de Téo, por sorteio.
- **O que decidimos com isso:** se não subir, paramos em cinco meses, com 7.500 reais gastos.
- **O que ainda não saberemos:** se quem abre a segunda partitura fica mais porque foi ajudado, ou se ajudar só apressa um hábito que não segura ninguém. Isso leva um ano, e está escrito aqui para ninguém se esquecer.
:::

O indicador adiantado é uma aposta sobre o caminho entre a ação e o resultado. Se a ligação de Téo faz a pessoa abrir a partitura por educação, o número sobe e a saída fica igual. Por isso a última frase do acordo importa tanto quanto a primeira. O assunto de escolher esse tipo de sinal continua em [aula:arvore].

# linhas
## Linha 1: a receita recorrente precisa de um livro, e não de uma foto
"No começo do mês, 200 assinantes pagavam 50 cada um." A frase é um saldo. Um saldo não explica por que mudou. Em empresas que crescem, a pergunta que mais consome tempo é essa: a receita recorrente passou de 150 para 210, e ninguém consegue dizer se foi gente nova, aumento ou retorno.

O conserto é antigo e vem da contabilidade: registrar **movimentos**, e obter o saldo por soma. Cinco tipos dão conta de quase tudo: novo, expansão, redução, saída e retorno. O exemplo abaixo é inventado.

```sql rodar
create table movimento (
  mes integer, assinante text, tipo text, valor integer);
insert into movimento values
  (1, 'Coral Aurora',  'novo',      50),
  (1, 'Coral Boa Voz', 'novo',      50),
  (1, 'Davi',          'novo',      50),
  (2, 'Eunice',        'novo',      50),
  (2, 'Coral Aurora',  'expansao',  30),
  (2, 'Davi',          'saida',    -50),
  (3, 'Coral Boa Voz', 'reducao',  -20),
  (3, 'Davi',          'retorno',   50);
select mes,
  sum(valor) filter (tipo in ('novo', 'retorno')) as entrou,
  sum(valor) filter (tipo = 'expansao') as cresceu,
  sum(valor) filter (tipo = 'reducao') as encolheu,
  sum(valor) filter (tipo = 'saida') as saiu,
  sum(sum(valor)) over (order by mes) as mrr_final
from movimento group by mes order by mes;
```

A última coluna não foi digitada. Ela é a soma de tudo o que veio antes, e por isso fecha sempre. Quatro perguntas passam a ter resposta imediata: quanto entrou, quanto cresceu entre os antigos, quanto encolheu e quanto foi embora.

O livro também obriga a decidir o que a foto deixa escondido:

- **Quando começa?** Na assinatura, na implantação ou no primeiro pagamento. A Ordway encontrou empresas que contam contratos assinados e ainda não implantados [@ordway2022, p. 3].
- **Quando termina?** No pedido de cancelamento, no fim do período pago ou depois de noventa dias de inadimplência.
- **Retorno é novo?** Davi saiu no mês 2 e voltou no mês 3. Contá-lo como novo aumenta as chegadas e baixa o CAC. Contá-lo à parte mostra quantas "vitórias" são gente que já era da casa.
- **Desconto conta?** Um coral que paga 25 durante três meses, e 50 depois, vale 25 ou 50 na linha de hoje?

Nenhuma resposta é a certa. O que importa é que seja uma só, escrita, com data, e que a mudança de regra refaça o passado. É o mesmo cuidado que a comissão de valores dos Estados Unidos pediu em 2020 a quem publica indicadores: definição clara, como se calcula, por que é útil, como a direção o usa. E, quando o método muda, dizer o que mudou, por quê e com que efeito, refazendo os números antigos se for preciso [@sec2020, p. 4-5].

## Linha 2: o que entra nos 20 de custo
"De cada 50, sobram 30 depois do custo de atender." Quase toda disputa sobre LTV mora nessa linha. O que é custo de atender?

| Gasto | Entra no custo de atender? | Por quê |
|---|---|---|
| Servidor e banco de dados que crescem com o uso | Sim | mais assinantes, mais gasto |
| Taxa do cartão | Sim | nasce em cada pagamento |
| Suporte que responde assinantes | Sim | acompanha a base, em degraus |
| Direitos autorais das partituras, por acesso | Sim | acompanha o uso |
| Equipe que cria funções novas | Não | existiria com 100 ou com 400 assinantes |
| Quem ajuda o coral novo na primeira semana | Depende | é custo de atender ou custo de trazer? |

A última linha é a proposta de Téo, e ela mostra que a fronteira é uma escolha. Se a ajuda inicial entra no custo de trazer, o CAC sobe e a margem fica. Se entra no custo de atender, acontece o inverso. O lucro total não muda. As razões mudam, e a comparação com o mês passado quebra se a regra trocar no meio. Decida pelo que faz o gasto crescer: a ajuda da primeira semana cresce com as **chegadas**, então pertence ao custo de trazer.

Johanna Rantanen entrevistou oito empresas de software por assinatura, da Finlândia e dos Estados Unidos, em seu mestrado na Universidade Aalto. Ela parte da constatação de que operar o software e prestar serviços em volta dele gera custos variáveis relevantes. E observa um movimento comum: cobrar menos serviços à parte e embutir mais coisas na mensalidade [@rantanen2019, p. i]. Cada serviço embutido é margem que sai da linha 2 sem que ninguém mexa no preço. O valor de 60% envelhece calado.

**E os impostos?** O preço de 50 é o que a pessoa paga, e não o que a empresa recebe. No Brasil, essa diferença está em mudança. Em leitura feita em 28 de dezembro de 2026, a Lei Complementar 214 cobra a CBS, a contribuição federal nova, a 0,9% durante 2026, em fase de teste, e pela alíquota que a União fixar, menos um décimo de ponto, a partir de 1º de janeiro de 2027 [@lc214, arts. 346, 347]. Na mesma data, dispositivos das contribuições antigas são revogados [@lc214, art. 542]. O IBS, estadual e municipal, segue outro calendário. A série de margem de uma empresa brasileira vai ter um degrau em janeiro de 2027 que não tem nada a ver com o produto. Peça à contabilidade a receita líquida de tributos nos dois regimes, e anote o degrau no gráfico. Para saber que regime vale para a sua empresa, fale com quem responde pelos tributos: esta aula não substitui essa pessoa.

## Linha 3: dez saídas, e o que há por trás da média
A linha 3 parece a mais fácil de medir, e guarda o fenômeno mais estudado do assunto. Siga uma turma de clientes que entrou no mesmo ano e calcule, ano a ano, que fração renovou. A fração **sobe**. No exemplo de Fader e Hardie, vai de 63% a 80% em quatro renovações [@fader2010, p. 86].

A explicação que vem à cabeça é a fidelidade: quanto mais tempo, mais apego. Fader e Hardie mostraram que ela é desnecessária. Imagine que cada cliente joga a própria moeda no fim de cada período; se der coroa, ele cancela. A moeda de cada um **nunca muda**. As moedas são diferentes entre si. No começo saem os de moeda ruim. Sobram os de moeda boa. A taxa do grupo sobe, e ninguém ficou mais fiel [@fader2007, p. 80-82].

::: definicao Moeda variada
A chance de saída $\theta$ de cada cliente é constante, e varia de um cliente para outro segundo uma distribuição beta de parâmetros $\alpha$ e $\beta$. A fração da turma que renova no período $t$ é

$$ r_t = \frac{\beta + t - 1}{\alpha + \beta + t - 1} $$

Ela cresce com $t$ sempre que $\alpha > 0$. É o modelo que a literatura chama de beta-geométrico deslocado [@fader2007, p. 80-81].
:::

O teste deles é duro. Pegaram doze anos de dados reais de dois grupos, ajustaram o modelo só com os sete primeiros e tentaram adivinhar os outros cinco. Uma reta e uma exponencial erraram o ano 12 em 81% e 30% para baixo; uma parábola, em 92% para cima [@fader2007, p. 78]. Refaça a conta do modelo com os dados da tabela que o artigo publica:

```python rodar
def moeda_variada(a, b, anos):
    fica, serie = 1.0, []
    for ano in range(1, anos + 1):
        fica *= (b + ano - 1) / (a + b + ano - 1)
        serie.append(fica)
    return serie


# parâmetros e dados de Fader e Hardie (2007), grupo High End
observado = {1: 86.9, 7: 49.1, 12: 39.4}
modelo = moeda_variada(0.668, 3.806, 12)
taxa_unica = [0.869**ano for ano in range(1, 13)]
print("ano  observado  taxa única  modelo")
for ano, real in observado.items():
    print(f"{ano:3} {real:9.1f}% {taxa_unica[ano - 1]:10.1%} {modelo[ano - 1]:7.1%}")
```

A taxa única do primeiro ano prevê 18,5% de sobreviventes no ano 12. O modelo prevê 37,8%. O observado foi 39,4%. Quem projeta com a taxa do começo joga fora metade dos clientes que vão ficar.

::: limite Uma diferença que encontramos ao refazer
O artigo imprime $\alpha = 0{,}688$ para esse grupo. Ao refazer o ajuste com os números da tabela, obtivemos 0,668, com o mesmo $\beta$, e é esse valor que está no programa. O texto também diz que o modelo erra 4% para cima; com os dados publicados, o erro é de 4% para **baixo**. O tamanho do erro e a conclusão continuam iguais.
:::

Sobrou uma dúvida honesta: e se as moedas mudarem com o tempo, além de serem diferentes? Onze anos depois, os mesmos autores e outros três fizeram um modelo que permite isso. Quando a chance individual de sair muda, os dados apontam mais para **aumento** com o tempo de casa do que para queda. Novidade que passa, tédio, concorrente novo. E a variação entre pessoas explicou muito mais do que qualquer mudança dentro de cada uma [@fader2018, p. 24-25].

**Uma armadilha de unidade.** Cinco por cento ao mês não são 60% ao ano. Cada mês tira 5% do que **restou**, e em doze meses saem $1 - 0{,}95^{12} = 46\%$. No sentido contrário, uma saída anual de 20% não é 1,67% ao mês, e sim 1,84%. O erro cresce com a taxa: 10% ao mês dão 72% ao ano, e não 120%, que nem existe. Quem compara a sua taxa mensal, vezes doze, com a taxa anual de um concorrente se assusta sem motivo. E quem vende contratos anuais não tem saída mensal para medir: em onze dos doze meses, ninguém pode sair. Nesse caso, a conta honesta é a das renovações que venceram, "de 40 contratos que podiam sair em outubro, 6 saíram".

**Para a segunda-feira.** Se a sua taxa geral de saída caiu este mês, há três explicações: o produto melhorou, entraram menos pessoas novas, ou os instáveis de uma turma antiga acabaram de sair. Só a primeira merece festa. A tabela que separa as três tem uma linha por turma de entrada e uma coluna por mês de casa.

## Linha 4: quem chega depende da porta
"Chegaram 15." De onde? Philipp Schmitt, Bernd Skiera e Christophe Van den Bulte acompanharam por 33 meses os 5.181 clientes que um banco alemão trouxe por indicação em 2006, e 4.633 trazidos por outras vias. Quem veio indicado deu margem maior no começo, com vantagem que diminuiu com o tempo, e saiu menos durante todo o período [@schmitt2011, p. 46-47]. Já descontadas as diferenças de perfil demográfico e de mês de entrada, valia cerca de 16% a mais em seis anos; somada a economia no custo de trazer, 25% [@schmitt2011, p. 55].

O número pede duas ressalvas. Depois de 33 meses, 82,0% dos indicados continuavam, contra 79,2% dos outros [@schmitt2011, p. 53]: a diferença existe e é pequena em pontos. E não houve sorteio. Quem é indicado pode ser diferente por outros motivos que a base do banco não mostra.

No Brasil, Luís Fernando Ferreira estudou no mestrado do Insper um caso ainda mais próximo do Pauta: assinantes de um antivírus vendido por um provedor de internet, em quatro anos de dados. O canal de entrada, o uso de promoção e o investimento em mídia tiveram influência sobre o valor que cada cliente gerou depois [@ferreira2016]. O resumo não informa os tamanhos.

A porta mais usada em software é o teste gratuito, e a intuição sobre ele também falha. Uma empresa líder no ramo sorteou 337.724 pessoas de seis mercados entre 7, 14 e 30 dias de teste, e as acompanhou por dois anos. O prazo mais curto foi o melhor quando todos recebem o mesmo: 5,59% a mais de assinaturas do que com 30 dias, que era o padrão da casa [@yoga2020, p. 1-2]. Hema Yoganarasimhan e colegas encontraram ainda que as regras feitas para maximizar a conversão imediata também foram bem na permanência e no lucro. O resultado é de uma empresa quase sem concorrente. Não diz que 7 dias servem ao Pauta, em que um coral ensaia uma vez por semana e, em sete dias, abre o aplicativo uma vez só.

A consequência prática é que o CAC médio esconde dois números que deveriam andar juntos. Uma promoção que traz gente pela metade do preço, e traz gente que sai no dobro da velocidade, melhora o CAC e piora a empresa. **CAC sem LTV do mesmo canal é meia informação.**

## Linha 5: 5.400, e a diferença entre o cliente médio e o próximo
A primeira passada já corrigiu um erro: salários de vendas entram. Falta outro, mais caro. Os 360 são a **média** dos quinze. O décimo sexto custa quanto?

| Verba do mês | Chegam | CAC médio | Custo de cada um a mais |
|---|---|---|---|
| 1.800 | 7 | 257 | |
| 3.600 | 12 | 300 | 360 |
| 5.400 | 15 | 360 | 600 |
| 7.200 | 17 | 424 | 900 |

A tabela é inventada e a forma é a que a primeira passada previu, "quem era mais próximo já chegou". Na linha dos 5.400, a média diz 360 e o LTV diz 600: há folga. O custo de cada um dos três últimos foi 600. A folga acabou **ali**, e a média ainda vai demorar para avisar. Quem dobra a verba porque "o LTV é maior que o CAC" compara o ganho de um cliente com o custo de outro. A história geral, com outros exemplos, está em [aula:roiarmadilha].

A linha 5 tem ainda um efeito contábil que surpreende gente de tecnologia. Suponha que 1.500 dos 5.400 sejam comissões pagas só quando alguém assina. O CPC 47 manda reconhecer como **ativo** o custo incremental para obter um contrato, aquele que não existiria sem a venda, quando a empresa espera recuperá-lo. A comissão é o exemplo que a própria norma dá. Anúncio e salário fixo, que existiriam de qualquer jeito, são despesa na hora. E há um atalho: se o ativo fosse durar um ano ou menos, pode ir direto para despesa [@cpc47, itens 91-94]. Depois, o ativo é amortizado conforme o serviço é entregue [@cpc47, item 99].

Duas empresas com o mesmo CAC e a mesma saída podem mostrar lucros bem diferentes em um ano de crescimento, conforme a parte do gasto que é comissão. Ao comparar o seu negócio com o de outra empresa, procure essa nota. O raciocínio geral sobre ativos está em [aula:ativo].

## A elasticidade que todo mundo cita, e o que ela compara
A frase é famosa: 1% a mais de retenção vale cinco vezes mais que 1% a mais de margem. Ela vem de um artigo sério. Sunil Gupta, Donald Lehmann e Jennifer Stuart avaliaram cinco empresas em março de 2002 com dados públicos, e calcularam que 1% de melhora na retenção aumenta o valor dos clientes de 3% a 7%; na margem, cerca de 1%; no custo de aquisição, de 0,02% a 0,3% [@gupta2003, p. 1].

O número está certo, e a comparação engana. Veja de onde ele sai. Com $r = 1 - c$ e o LTV descontado:

$$ \text{LTV} = \frac{m(1+d)}{1+d-r} \qquad\Rightarrow\qquad \varepsilon_r = \frac{r}{\text{LTV}}\frac{\partial\,\text{LTV}}{\partial r} = \frac{r}{1+d-r} $$

Com retenção anual de 85% e desconto de 12%, $\varepsilon = 0{,}85 \div 0{,}27 = 3{,}1$, o começo da faixa do artigo. Agora ponha os números mensais do Pauta: $0{,}95 \div 0{,}06 = 15{,}8$. A retenção do Pauta é cinco vezes mais "poderosa"? Não. O que mudou foi o tamanho do passo. Aumentar 95% em 1% é ir para 95,95%, ou seja, cortar **19% das saídas**. Cortar um quinto dos cancelamentos e melhorar um centésimo da margem não são esforços iguais, e a elasticidade os põe lado a lado como se fossem.

A pergunta de gestão tem outra forma: **quanto custa** cada melhoria, e quanto ela rende? Em reais por real gasto, a retenção pode ganhar ou perder. No caso de Cora, as duas quase empataram.

Fader e Hardie acrescentam que, quando os clientes são diferentes entre si, as elasticidades publicadas ficam **abaixo** do valor verdadeiro [@fader2010, p. 85]. As duas críticas vão em sentidos opostos e convivem: a sensibilidade é grande, e comparar porcentagens não diz onde pôr o dinheiro.

## O que o software precisa guardar para essas contas existirem
As contas desta aula não saem de um painel pronto se o sistema não guardou os fatos. Quem desenha a plataforma decide, no primeiro ano, o que será possível perguntar no terceiro.

1. **Movimento, e não estado.** Uma tabela de assinantes com a coluna "ativo" apaga a história. Guarde cada mudança com data e motivo.
2. **Duas datas em cada movimento.** Quando aconteceu e quando foi registrado. Um cancelamento retroativo não pode mudar o relatório que a diretoria já viu sem deixar rastro.
3. **Turma e porta de entrada, gravadas na chegada.** Reconstruir o canal depois é adivinhação.
4. **Motivo de saída separado:** pediu para sair ou o cartão falhou. São dois problemas, com dois consertos.
5. **Uso que gera custo, por assinante.** É a ponte para [aula:margemunit].
6. **Uma definição em um lugar só.** Se vendas, finanças e produto calculam a saída cada um na sua planilha, a reunião será sobre a planilha. O tema é de [aula:conflitonumero].

O item 4 tem retorno rápido e quase nunca aparece. Quem saiu porque o cartão venceu não desistiu de cantar.

## O que muda nos relatórios brasileiros em 1º de janeiro de 2027
Em 28 de dezembro de 2026, faltam quatro dias para o CPC 51 passar a valer nas companhias abertas. Ele substitui as regras de apresentação e cria uma categoria: a **medida de desempenho definida pela administração**. É um subtotal de receitas e despesas que a empresa usa em público e que mostra a visão da direção sobre o desempenho. Quem usar uma terá de explicá-la e conciliá-la em nota, no balanço auditado [@cvm237, itens 117, 121-123]. A mesma resolução revoga a norma de 2022 que tratava do LAJIDA [@cvm237, art. 2º].

O detalhe que interessa aqui está na lista do que **fica de fora**. Um subtotal só de receitas, um índice financeiro e uma medida não financeira não são medidas dessa categoria [@cvm237, item B116]. Pela nossa leitura, ARR, cancelamento, retenção líquida e LTV÷CAC caem fora. Continuam livres, fora da nota, sem a conciliação obrigatória. Um "lucro ajustado antes do custo de aquisição", ao contrário, cairia dentro. A próxima parte mostra uma empresa que publicou exatamente isso. A interpretação é da aula; quem assina o balanço deve confirmá-la.

# quebre
## Groupon: o lucro que aparecia quando se tirava o custo de trazer gente
O erro da primeira passada foi usar receita no lugar de margem. O erro irmão é mais elegante: usar margem e esconder o CAC. Uma empresa fez isso em um documento oficial, e a história está nos arquivos da comissão de valores dos Estados Unidos.

Em 2011, o Groupon pediu registro para vender ações. Criou uma medida própria de resultado, que deixava de fora três gastos: a divulgação para trazer assinantes, a remuneração em ações e os custos de aquisições. Em 2010, o prejuízo operacional foi de 420 milhões de dólares. Na medida própria, o ano aparecia com **lucro** de 60,5 milhões. Nem toda a diferença é CAC, e foi o CAC que a comissão contestou, em carta de 29 de junho, por ser um gasto que se repete. A empresa respondeu que só tirava o que servia para conseguir assinantes novos. Dois meses e três rodadas depois, aceitou retirar a medida [@auditanalytics2012].

A carta seguinte mostra que a discussão continuou por outro lado. A empresa esperava reduzir a divulgação, que somara 345,1 milhões de dólares só no primeiro semestre de 2011, e dizia que os clientes antigos não seriam afetados, porque aquele gasto não existia para eles. A comissão mandou explicar essa expectativa ao público. Também achou que o faturamento bruto, que inclui a parte dos comerciantes, recebia destaque demais diante da receita [@sec2011, p. 1-2].

Não foi um caso isolado. No ano seguinte, a Vonage, de telefonia pela internet, publicou um resultado "antes do marketing" e recebeu a mesma objeção: gasto que se repete não pode sumir da conta [@auditanalytics2012].

O argumento das duas tem um fundo verdadeiro. O gasto para trazer gente compra anos de margem futura, e tratá-lo como despesa do mês distorce a leitura de uma empresa que cresce. É o que esta aula defende desde a primeira linha. O que derruba a medida é a parte que falta, na nossa leitura: ela retirava o custo **sem pôr no lugar a pergunta sobre a permanência**. Se quem chegou vai embora, aquele gasto precisa ser refeito todo ano, e vira custo de existir. Um número que tira o CAC e não mostra a saída promete o futuro sem apresentá-lo.

**A pergunta que fica:** se vocês parassem de divulgar hoje, com quantos clientes estariam daqui a doze meses? Quem não sabe responder não pode chamar a divulgação de investimento.

## Retenção acima de 100% com quase metade dos clientes indo embora
A retenção líquida é o número preferido das apresentações para investidores. Acima de 100%, ela diz que a receita dos clientes antigos cresce sozinha. Veja a mesma base do Pauta doze meses depois, com um detalhe inventado: dez corais viraram federações e passaram de 50 para 500 reais por mês.

| Um ano depois | Conta | Resultado |
|---|---|---|
| Assinantes que restam | 115 de 200 | 57,5% |
| Retenção bruta de receita | 115 × 50 ÷ 10.000 | 57,5% |
| Aumento de dez corais | 10 × 450 | 4.500 |
| Retenção líquida de receita | (5.750 + 4.500) ÷ 10.000 | 102,5% |

A folha diz 102,5%. Oitenta e cinco pessoas foram embora. Toda a boa notícia mora em dez contratos, e quase metade da receita agora depende deles. Se dois não renovarem, a retenção líquida cai para 92,5%.

O número líquido responde a uma pergunta legítima: se paro de vender hoje, a receita encolhe? Ele não responde a outra: o produto serve para a maioria das pessoas que o compram? Por isso a bruta deve vir ao lado. Lembre que, na contagem da Ordway, 90 empresas mostravam a líquida sem a bruta, e só 7 mostravam as duas [@ordway2024, p. 20].

## Quem você tenta segurar pode ir embora por causa disso
O caminho parece natural. Um modelo aponta quem tem maior risco de sair. A equipe liga, oferece um plano melhor, e a saída cai. Eva Ascarza, Raghuram Iyengar e Martin Schleicher testaram a versão mais generosa disso com uma operadora de celular, por sorteio: recomendar ao cliente um plano que lhe sairia **mais barato**. No grupo que não recebeu nada, 6% saíram em três meses. No que recebeu a recomendação, 10% [@ascarza2016].

A oferta aumentou as saídas. Parte da explicação está em quem recusou: essas pessoas saíram bem mais do que o grupo de comparação [@wharton2015]. A ligação interrompeu um hábito e convidou a fazer contas. Quem não pensava na conta do celular passou a pensar.

Ascarza levou a ideia adiante com dois experimentos de campo. Os clientes de maior risco não eram os melhores alvos. Convém procurar quem **muda de ideia por causa da ação**, que é outra lista [@ascarza2018].

| | Sairia sem contato | Ficaria sem contato |
|---|---|---|
| **Fica depois do contato** | aqui a ação rende | o contato foi gasto à toa |
| **Sai depois do contato** | o contato foi gasto à toa | a ação **causou** a saída |

Um modelo de risco preenche as colunas. O dinheiro depende das linhas, e as linhas só aparecem com um grupo que não recebe nada. Um modelo pode acertar todas as saídas e não ajudar ninguém a evitá-las.

Eino Rask, em mestrado na Universidade Aalto, mostra o cuidado que isso pede em software para empresas. Com dados de 2019 a 2024 de uma fornecedora na Finlândia, o melhor modelo encontrou **todas** as saídas do conjunto de teste. A variável que mais pesou foi uma nota interna de "força da relação" [@rask2025, p. 3]. O autor avisa que é uma empresa só, que o cálculo da nota não é público e que parte dos exemplos de treino foi criada por técnica estatística [@rask2025, p. 89]. Acrescente uma pergunta: a nota é dada por quem atende o cliente. Se ela cai quando o cliente já avisou que vai sair, o modelo aprendeu a ler o aviso, e não a prevê-lo.

No Brasil, Douglas Martinelli estudou o que acontece quando o cancelamento vira indicador na carteira de cada gerente de um banco. Comparou um ano antes e um depois. O resultado foi **negativo** para a retenção [@martinelli2020]. É um estudo de antes e depois, lido aqui só no resumo, e outras coisas podem ter mudado no banco. Ele é suficiente para abalar a certeza de que medir melhora. O mecanismo geral é o de [aula:goodhart].

## Reter escondendo a porta
Há um jeito barato de baixar a saída, e ele não melhora nada: dificultar o cancelamento. A pesquisa recente permite dizer quanto isso rende e o que custa.

::: debate A inércia é um bom negócio?
**Rende muito, para quem já assinou.** Liran Einav, Ben Klopack e Neale Mahoney usaram dados de uma grande rede de cartões. No mês em que o cartão é trocado, e a pessoa precisa renovar de propósito, os cancelamentos disparam. Eles estimam que o atrito para cancelar dobra, em média, a receita de quem vende, **mantido fixo o número inicial de assinantes** [@einav2025].

**Espanta quem ainda não assinou.** Klaus Miller, Navdeep Sahni e Avner Strulov-Shlain sortearam ofertas para 1,4 milhão de leitores de um jornal europeu. Uma parte recebeu um teste que virava assinatura paga se nada fosse feito. A outra, um teste que terminava sozinho. A renovação automática reduziu em 35% a adesão ao teste, e em 23% o total de pessoas que chegaram a assinar em 20 meses [@miller2026, p. 1-3]. Nos primeiros meses, o jornal ganhou mais. Depois de um ano, a vantagem se inverteu [@miller2026, p. 3].

**Onde cada um tem razão.** O primeiro grupo fala da base; o segundo, da porta. Os números não se contradizem: a condição em destaque, "mantido fixo", é exatamente o que o segundo estudo soltou. Uma empresa que só mede a base verá o ganho e não verá a perda, porque quem recusou a oferta não está em tabela nenhuma.
:::

No experimento do jornal, quem ficou por renovação automática quase não usava o site [@miller2026, p. 3]. A estimativa é que 83% a 92% das pessoas propensas a esquecer **sabem** disso e se protegem [@miller2026, p. 4]. A armadilha pega a minoria que não sabe. Fica a pergunta ética: que parte da sua receita recorrente vem de quem esqueceu?

O caso mais caro até agora é público. Em setembro de 2025, a Amazon aceitou, nos Estados Unidos, uma ordem judicial negociada com a comissão federal de comércio sobre o Prime: 1 bilhão de dólares de multa civil e um fundo de 1,5 bilhão para consumidores [@ftc2025, p. 8]. A definição de quem tem direito inclui quem **tentou cancelar e não conseguiu terminar** o processo, ou aceitou sem querer uma oferta para ficar [@ftc2025, p. 4]. O cancelamento não pode mais ser difícil, caro, confuso ou demorado, e tem de existir pelo mesmo meio usado para assinar [@ftc2025, p. 6-7]. A empresa não admitiu nem negou as acusações [@ftc2025, p. 3].

No Brasil, há regra nova. O Decreto 13.135, de 9 de outubro de 2026, em vigor desde novembro, substituiu o de 2022 sobre atendimento ao consumidor. O pedido de cancelamento é processado na hora, por todos os canais usados para contratar, no mesmo menu, sem mandar a pessoa a outro atendente [@decreto2026, art. 20]. Leia o alcance antes de aplicar: ele vale para serviços regulados pelo governo federal e para serviços financeiros digitais sob o Banco Central [@decreto2026, art. 1º]. Um aplicativo de partituras, em princípio, está fora dele e dentro do Código de Defesa do Consumidor. Confirme com o jurídico.

**Um teste de decência que também é de gestão.** Avise antes de renovar. Se o aviso derruba a receita, o que caiu não era receita recorrente. Era esquecimento recorrente.

## O valor calculado pelos clientes não é o preço da empresa
Se cada assinante tem um valor, somá-los deveria dar o valor da empresa. A ideia tem sucesso parcial. No artigo de Gupta, Lehmann e Stuart, a soma ficou perto do valor de mercado para Capital One, Ameritrade e E*Trade. Para Amazon e eBay, ficou muito abaixo: 0,82 bilhão de dólares contra 5,36 bilhões, no caso da Amazon. Os autores escreveram, com honestidade, que ou o mercado exagerava, ou o modelo não via alguma coisa [@gupta2003, p. 16-17].

Mais de vinte anos depois, sabemos que o modelo não via. Ele contava clientes comprando os mesmos produtos. Não havia linha para negócios que ainda não existiam. A lição serve para qualquer planilha de LTV: ela projeta o presente com cuidado e é cega para o que a empresa ainda vai inventar, para melhor e para pior.

Com mais dados, a relação reaparece. Bonacchi, Kolev e Lev reuniram 576 trimestres de 31 empresas de assinatura, de 2002 a 2010. O valor estimado dos clientes acompanha o preço da ação e ajuda a prever lucro futuro, mesmo descontado o que o balanço já mostrava [@bonacchi2015, p. 1025, 1030]. É associação, em empresas que **escolheram** publicar esses dados, e os autores tratam essa escolha com um ajuste estatístico. Daniel McCarthy, Peter Fader e Bruce Hardie foram mais duros com o campo: disseram que os modelos anteriores não retratavam bem como clientes chegam e saem, nem alcançavam o padrão de finanças, e propuseram outro, aplicado à DISH e à Sirius XM [@mccarthy2017].

## Maximizar o valor de cada cliente pode encolher a empresa
O último erro é o mais sutil, porque quem o comete está fazendo tudo o que esta aula ensinou. Xavier Drèze e André Bonfrer mostraram, por modelo, que escolher ações para maximizar o LTV de cada cliente leva a uma base menor e menos lucrativa do que maximizar o valor do conjunto, presente e futuro [@dreze2008, p. 1].

A comparação deles é com recursos naturais. Olhar um cliente por vez é tratá-lo como uma mina: extrai-se o máximo até acabar. Olhar a base é tratá-la como um lago com peixes: o que se tira hoje muda o que haverá amanhã, e há reposição [@dreze2008, p. 4-5]. Na prática, quem maximiza o LTV aperta mais, com mais mensagens, mais ofertas, mais aumentos, porque a conta individual não vê o custo de refazer a base. E paga caro demais para repor, porque aceita gastar até o LTV inteiro em cada chegada.

É um resultado teórico, com hipóteses próprias, e não uma medida em empresas. Vale como contrapeso: o LTV serve para perguntar se um cliente se paga. Não serve, sozinho, para decidir como tratá-lo.

## Quando deixar essas métricas na gaveta
- **Menos de cem clientes, ou menos de um ano de história.** Conte pessoas, leia as conversas de quem saiu, e não calcule LTV. A faixa de incerteza será maior que a decisão.
- **Contratos longos e poucos.** Com oito clientes de três anos, "cancelamento mensal" não quer dizer nada. Faça uma lista de renovações, com data e risco de cada uma.
- **Compra avulsa.** Sem contrato, a saída não é vista. Use modelos próprios ou a taxa de recompra, com esse nome.
- **Serviço público, saúde, assistência.** Quem deixa de vir pode ter melhorado. Reter não é o objetivo.

# agora
## A folha de uma página para a próxima reunião
Copie, troque os números e leve. Cada linha existe por causa de um erro mostrado nesta aula. O exemplo é o Pauta.

| Campo | Preenchido |
|---|---|
| Definições | MRR = soma dos preços mensais de contratos ativos e já implantados. Saída = pedido de cancelamento, na data do pedido. Versão 2, de 01/12/2026 |
| Base e movimento | 200 no começo; +15 novos; 0 retornos; −10 saídas; 205 no fim |
| Saída com faixa | 5,0% no mês; entre 2,7% e 9,0% |
| Motivo das saídas | 7 sem abrir a segunda partitura; 2 por cartão vencido; 1 pediu para sair |
| Saída por grupo | corais 2%; pessoas sozinhas 8% |
| Margem por assinante | 30, com servidor, cartão, suporte e direitos autorais |
| Custo de trazer | 360 na média; 600 para os três últimos; salários incluídos |
| Volta do dinheiro | 12 meses para quem fica; 18 meses para o grupo |
| Teto da base | 300, com as taxas de hoje |
| Velocidade que se paga | até 3,6% ao mês |
| Retenção líquida e bruta | as duas, lado a lado |
| O que não sabemos | se a ajuda inicial muda a permanência; resposta em 12 meses |

A última linha é a que mais muda uma reunião. Ela tira a pessoa que apresenta da obrigação de ter certeza.

## A mesma reunião, com e sem a folha
O diálogo é inventado, com as pessoas do Pauta, um mês depois.

**Sem a folha.** Jonas: "Chegaram 18, novo recorde." Téo: "Mas saíram 13." Jonas: "Porque a base cresceu." Téo: "Porque o produto confunde." Cora: "Vamos investir nos dois." Ninguém mudou de ideia, e a verba foi dividida ao meio.

**Com a folha.** Jonas: "Chegaram 18. Três eram corais." Mirela: "Um sexto das chegadas. Quanto custou cada coral?" Jonas: "Não separei. Os corais vieram do encontro regional, que custou 900." Mirela: "Trezentos por coral, contra 1.500 de margem: sobram 3.600 nos três. As outras quinze pessoas levaram 4.500 da verba e devem deixar 5.625: sobram 1.125 nas quinze." Téo: "Saíram 13. Com esse tamanho de base, pode ser o mesmo 5% de antes: entre 3,7% e 10,6%." Cora: "Então não sabemos se piorou, e sabemos onde estão os corais. O próximo encontro é quando?"

A segunda conversa não tem mais dados. Tem os mesmos dados com porta de entrada, faixa e margem ao lado. O número de corais, que era um detalhe, virou a decisão. E a discussão sobre a saída, que consumiria uma hora, terminou em uma frase: ainda não dá para saber.

## Seis perguntas para o LTV que outra pessoa trouxe
1. É receita ou margem? Que gastos saíram antes?
2. A taxa de saída veio de quantos clientes e de quantos meses? Qual é a faixa?
3. É uma taxa para todos? O que acontece se separar por porta de entrada?
4. O custo de trazer inclui salários? É o médio ou o dos últimos que chegaram?
5. Quantos meses de permanência o cálculo supõe, e há quantos meses a empresa existe?
6. Quem ganha se este número for alto?

A quinta costuma encerrar conversas. Uma empresa com 14 meses de vida que publica um LTV de 60 meses está mostrando, na maior parte, uma suposição.

## Exercícios, do aquecimento à qualificação

::: exercicio 1. O teto da rádio comunitária
Uma rádio tem 480 apoiadores mensais. Chegam 24 por mês e saem 6%. Qual é o teto? A rádio está crescendo ou encolhendo? Quantas chegadas seriam precisas para chegar a 600?
:::

::: solucao
O teto é 24 ÷ 0,06 = 400. A base está acima dele e encolhe: no próximo mês saem 28,8 e chegam 24. Para um teto de 600, são precisas 600 × 0,06 = 36 chegadas por mês. Com as mesmas 24, a saída teria de cair para 4%. A equipe pode estar comemorando "24 novos por mês" há um ano.
:::

::: exercicio 2. Três retratos do mesmo plano
Em 1º de setembro, uma cooperativa vende um plano anual por 1.200, pago à vista. Diga, em 31 de dezembro, o caixa, a receita reconhecida, o passivo de contrato, o MRR e a ARR. Que número alguém usaria para parecer maior?
:::

::: solucao
Caixa: 1.200. Receita: quatro meses de 100, ou 400. Passivo de contrato: 800. MRR: 100. ARR: 1.200. Quem quer parecer maior mostra a ARR ou o caixa como se fossem a receita do ano. O sinal de alerta é ouvir "faturamos" sem saber a qual das cinco linhas a palavra se refere.
:::

::: exercicio 3. Vale a pena esta porta?
Margem de 40 por mês, saída de 10% ao mês, custo de trazer de 320. Calcule o LTV, o tempo de volta para quem fica e o tempo de volta do grupo. Depois inclua um desconto de 1% ao mês.
:::

::: solucao
LTV = 40 ÷ 0,10 = 400. Para quem fica, 320 ÷ 40 = 8 meses. Para o grupo: $\ln(1 - 320 \times 0{,}10 / 40) \div \ln 0{,}9 = \ln 0{,}2 \div \ln 0{,}9 = 15{,}3$, ou seja, no mês 16. A permanência média é de 10 meses: o grupo devolve o dinheiro depois de a pessoa média já ter saído. Com desconto, LTV = $40 \times 1{,}01 \div 0{,}11 = 367$. Ainda cobre os 320, com folga de 47. Uma alta de 15% no custo de trazer acaba com ela.
:::

::: exercicio 4. Demonstre o limite do desconto
Mostre que, se cada cliente paga no começo do mês e a taxa de desconto é $d$, então $\text{LTV} = m(1+d)/(d+c)$. Depois mostre que ele tende a $m/c$ quando $d$ tende a zero, e que é sempre menor que $m/c$ se $d > 0$ e $c < 1$.
:::

::: solucao
O pagamento do mês $k$, contado a partir de zero, acontece com probabilidade $(1-c)^k$ e vale $m/(1+d)^k$ hoje. A soma é geométrica, com razão $q = (1-c)/(1+d) < 1$:

$$ \text{LTV} = \frac{m}{1-q} = \frac{m(1+d)}{(1+d)-(1-c)} = \frac{m(1+d)}{d+c} $$

Com $d \to 0$, sobra $m/c$. Para comparar, $\frac{1+d}{d+c} < \frac{1}{c}$ equivale a $c + cd < d + c$, isto é, $cd < d$, que vale quando $d > 0$ e $c < 1$.
:::

::: exercicio 5. A melhora que ninguém fez
Uma empresa tem 100 clientes de saída 2% e 100 de saída 8%, e para de divulgar. Mostre que a taxa geral de saída cai todo mês sem que nenhum cliente mude. Que decisão errada isso pode provocar?
:::

::: solucao
Depois de $t$ meses restam $100 \times 0{,}98^t$ e $100 \times 0{,}92^t$. O peso do primeiro grupo é $w_t = 1/(1 + (0{,}92/0{,}98)^t)$, que cresce com $t$. A taxa geral é $0{,}08 - 0{,}06\,w_t$, e portanto cai. Ela vai de 5% a 3,9% em doze meses.

A decisão errada é dar o crédito ao que foi feito no período, por exemplo ao corte da equipe de suporte. A direção oposta também engana: quando a divulgação volta e chega gente nova, a taxa sobe, e alguém conclui que o produto piorou.
:::

## Um caso com mais de uma resposta defensável

::: exercicio 6. A Rede Compasso, caso de qualificação
Caso fictício. A Compasso vende software de agenda para escolas de música. Você tem quatro horas e uma página para recomendar à diretoria se ela deve aceitar 6 milhões de reais de um fundo, com a condição de dobrar a base em 12 meses.

- **Vendas:** MRR de 400 mil, 1.000 escolas a 400 por mês. LTV÷CAC de 5. "Falta dinheiro para crescer, não falta mercado."
- **Finanças:** margem de 70% sobre o preço. No trimestre, entraram 90 escolas e saíram 60. Gasto de vendas e divulgação no trimestre: 540 mil. As comissões estão no ativo, e não nesse gasto: mais 135 mil.
- **Suporte:** das 60 que saíram, 41 tinham menos de quatro meses de casa. Dez redes grandes respondem por 30% da receita, e três renovam em abril.
- **Produto:** a retenção líquida é de 108%. A bruta "não é acompanhada".
- **Fundo:** cita uma empresa parecida que dobrou em um ano.

Faça as contas que faltam, aponte os conflitos e recomende.
:::

::: solucao
**As contas.** Saída trimestral: 60 ÷ 1.000 = 6%, ou cerca de 2% ao mês. Com 60 saídas, a faixa de 95% vai de 4,7% a 7,7% no trimestre. Margem: 280 por mês. LTV com taxa única: 280 ÷ 0,02 = 14 mil. CAC de Vendas: 540 ÷ 90 = 6 mil, razão 2,3. CAC com as comissões: 675 ÷ 90 = 7,5 mil, razão 1,9. **Os 5 de Vendas não aparecem em conta nenhuma**; usando a receita no lugar da margem, 20 mil ÷ 6 mil daria 3,3. Pergunte como foi obtido.

**O teto.** 30 chegadas por mês ÷ 2% = 1.500 escolas. Dobrar para 2.000 não cabe nas taxas de hoje, com nenhuma quantidade de paciência. Para chegar a 2.000 em 12 meses são precisas cerca de 113 chegadas por mês, quase quatro vezes o ritmo atual, ou 1.355 no ano.

**O dinheiro.** Se cada chegada custasse os mesmos 7,5 mil, 1.355 chegadas custariam 10,2 milhões. Os 6 milhões não pagam a meta, e o custo tende a subir quando o ritmo quase quadruplica. A velocidade que se paga sozinha é $(280 - 0{,}02 \times 7.500) \div (7.500 - 280) = 1{,}8\%$ ao mês.

**Os conflitos.** Dois terços das saídas são de quem acabou de chegar: acelerar as chegadas multiplica justamente esse grupo, e a taxa geral vai subir. A líquida de 108% convive com perda de clientes, e a bruta ausente esconde isso. Três renovações em abril podem mover o resultado mais do que o plano inteiro.

**Recomendações defensáveis.**

- *A. Recusar a condição e propor outra.* Aceitar menos dinheiro, em etapas, com a primeira ligada à permanência aos quatro meses.
- *B. Aceitar, com meta renegociada* para 1.350 escolas e verba separada para a implantação, porque um concorrente com dinheiro pode fechar as redes grandes antes.
- *C. Esperar abril.* Custa três meses e revela o que fazem três das dez redes que somam 30% da receita.

**Critérios de correção (10 pontos).** Refaz o CAC com as comissões e nota que o 5 não fecha (2). Usa margem, e não receita (1). Calcula o teto e mostra que a meta não cabe (2). Compara a verba com o número de chegadas necessário (1). Liga as saídas precoces ao plano de acelerar as chegadas (1). Pede a bruta e a renovação das três redes (1). Recomenda com condição que faria mudar de ideia (1). Diz o que não sabe, com faixa (1). A resposta que escolhe B com essas contas vale mais que a que escolhe A sem elas.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** O aviso antes da renovação automática muda a permanência e a confiança de assinantes brasileiros?

**Método.** Com uma empresa parceira, sorteio: metade recebe aviso sete dias antes da cobrança, com botão de cancelar; metade recebe só o recibo. Acompanhar por seis meses o cancelamento, o uso e o retorno de quem saiu.

**Tamanho.** Para notar uma mudança de 5% para 7% de saída no mês do aviso, são cerca de 2.200 pessoas por grupo. Refaça com a taxa da empresa.

**Ameaças.** A empresa que aceita participar já se considera correta. O sorteio por pessoa vaza se duas pessoas da mesma escola compararem mensagens. Seis meses não mostram o efeito sobre a reputação, que Miller e colegas só viram depois de um ano.

**Ética.** Quem está no grupo sem aviso precisa poder cancelar com a mesma facilidade. Defina antes a diferença que encerra o estudo. Dados de uso são pessoais: veja [aula:lgpd].

# lembrar
## Onde a discussão está aberta
::: debate Reter ou trazer?
**A favor de reter primeiro.** A retenção tem a maior elasticidade [@gupta2003, p. 1], quem sai cedo não devolve o que custou, e a saída põe um teto na base.

**A favor de trazer.** Clientes antigos não são, por regra, mais baratos nem mais lucrativos [@reinartz2002, p. 88-89]. Ações de retenção podem aumentar as saídas [@ascarza2016]. E uma empresa com 200 clientes não sabe ainda qual é a sua taxa.

**Onde cada um tem razão.** A conta do teto resolve parte do conflito. Longe do teto, chegadas dominam o crescimento. Perto dele, só a taxa de saída o desloca. Calcule a que distância você está antes de escolher um lado. A síntese é da aula.
:::

::: debate O cliente fica mais fiel com o tempo?
**Sim**, diz a prática do ramo, apoiada em curvas de turma que sobem. **Não necessariamente**, dizem Fader e Hardie: a curva sobe por seleção, mesmo com cada pessoa igual a si mesma [@fader2007, p. 81-82]. O trabalho de 2018 foi além e encontrou, quando há mudança individual, sinais de cansaço [@fader2018, p. 25]. A disputa tem consequência: quem acredita em fidelidade crescente relaxa com os clientes antigos.
:::

## Problemas em aberto, e como investigar
::: aberto Os indicadores de assinatura ajudam quem investe, ou escolhem quem os publica?
A evidência de que o valor dos clientes acompanha o preço das ações vem de 31 empresas que decidiram divulgar os dados, até 2010 [@bonacchi2015, p. 1030]. Os próprios autores apontam a falta de uniformidade como obstáculo. **Dado:** relatórios anuais desde 2018, com a definição usada por cada empresa. **Método:** comparar o que acontece quando uma empresa muda a definição da ARR ou deixa de publicar a retenção bruta. **Ameaça:** quem muda a definição costuma estar mudando também o negócio.
:::

::: aberto Quanto tempo dura o efeito de facilitar a saída?
Miller e colegas pedem que o achado seja lido como um caso específico [@miller2026, p. 6]: um jornal, com um preço, em um país. Falta repetir em software para empresas, em que quem cancela não é quem usa. **Dado:** o decreto brasileiro de 2026 criou uma data de corte para serviços regulados. **Método:** comparar cancelamentos e novas adesões antes e depois, entre serviços alcançados e não alcançados. **Ameaça:** os dois grupos já eram diferentes, e as empresas podem ter se adaptado antes da data.
:::

::: aberto Como calcular LTV quando o custo de atender é de inteligência artificial?
A margem de 60% desta aula é igual para todos. Se cada pedido a um modelo de linguagem custa dinheiro, o cliente mais ativo pode ser o que menos deixa. A premissa de que uso alto é sinal de saúde, embutida em muitas notas de "saúde do cliente", fica em dúvida. Não encontramos, nesta busca, estudo que a teste com dados de custo. A conta por cliente é o assunto de [aula:margemunit].
:::

## O que faria esta aula mudar de ideia
- Um estudo com sorteio, em software por assinatura, mostrando que segurar os clientes de maior risco **é** a melhor escolha. Derrubaria a tabela de quatro casas.
- Dados de turmas em que a saída individual cai com o tempo depois de separada a diferença entre pessoas. Devolveria força à ideia de fidelidade.
- Evidência de que uma razão LTV÷CAC fixa, como 3, prevê sobrevivência melhor do que o tempo de volta do grupo.

## O que levar
**A base tem teto.** Chegadas divididas pela saída. Antes de pedir mais verba, calcule a que distância você está dele.

**O dinheiro do grupo volta depois do dinheiro da pessoa.** Doze meses para quem fica, dezoito para o grupo. Planeje o caixa pelo segundo.

**A taxa vem com faixa, com grupo e com motivo.** Sem os três, ela serve para conversar e não para decidir.

**Pergunte quem não está na tabela.** Quem recusou a oferta, quem esqueceu de cancelar, quem tentou sair e não conseguiu. O número mais bonito da folha pode estar contando essas pessoas como sucesso.
