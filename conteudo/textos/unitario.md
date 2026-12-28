# ideia
## Uma fração com quatro acordos escondidos
"Duzentos por mil aulas" parece um fato. É o resultado de quatro acordos, e cada um poderia ter sido outro.

::: definicao Medida unitária, nesta aula
Uma fração acompanhada de quatro respostas escritas:
**O que se conta.** Um acontecimento que duas pessoas, sem conversar, contariam do mesmo jeito.
**O que se soma.** Que custos entram, com que preço, e o que se faz com o custo comum.
**Em que janela.** O custo e o acontecimento pertencem ao mesmo período?
**Para que decisão.** Quem vai fazer algo diferente conforme o número?
:::

Mude um dos quatro e o número muda sem que nada tenha acontecido na escola. Se um em cada cinco alunos para no meio, trocar "aula concluída" por "aula iniciada" baixa o custo unitário em 20% em uma tarde. A definição é da aula, e a última linha é a que mais falta na prática: uma medida sem decisão vira enfeite de painel.

## O texto oficial chama de marginal o que é média
A FinOps Foundation define a *economia unitária da nuvem* como um sistema que compara custo marginal com receita marginal. No parêntese da mesma frase, diz que custo marginal é "também conhecido" como métrica de custo unitário [@fofunit].

São duas coisas diferentes, e a parte "Quebre de propósito" da primeira passada vive dessa diferença. O **custo marginal** é quanto custa atender *mais uma* unidade. O **custo médio** é o total dividido por *todas*. Em junho, a escola tinha 80 e 176 por mil aulas. Quem usar um no lugar do outro recusa bons contratos ou aceita ruins.

A mesma página complica a confusão na escada de maturidade. No primeiro nível, soma-se a nuvem. Nos seguintes, licenças, sistemas próprios e trabalho das pessoas [@fofunit]. Cada degrau acrescenta custo que não muda com a próxima unidade. A medida fica mais completa e **mais distante** do custo marginal que a definição prometia.

A Microsoft escolhe outra origem. Apresenta a economia unitária como derivada do custeio baseado em atividades, manda repartir a infraestrutura comum com dados de uso e trata o que sobra sem dono como custo geral a ser reduzido à parte [@msunit]. Isso é, sem disfarce, uma média.

| Pergunta | Número certo | Pororoca, em junho |
|---|---|---|
| vale aceitar mais mil aulas a este preço? | marginal | 80 |
| o preço de tabela paga a operação inteira? | médio, com tudo | 176, mais pessoas |
| estamos gastando melhor do que em maio? | nenhum dos dois, sozinho | ver a próxima parte |

## Três tradições, três motivos para dividir
Dividir gasto por unidade é mais velho do que a nuvem, e quem inventou cada versão queria algo diferente.

**A tradição da engenharia** quer comparar máquinas. Em 1985, um artigo propôs medir sistemas de banco de dados por uma transação padrão e dividir o preço pelo desempenho. O relatório que Jim Gray publicou vinte anos depois conta o que veio: aquele teste virou padrão da indústria, e o preço por transação caiu 37% ao ano entre 1990 e 2005 [@gray2005, p. 2]. A unidade é artificial e igual para todos. Ela serve para comparar fornecedores e não diz nada sobre o seu cliente.

**A tradição da contabilidade** quer saber quanto cada produto consumiu. O custeio baseado em atividades, e a versão simplificada por tempo que a primeira passada citou, nascem aqui. A unidade é interna, e o trabalho difícil é ligar recurso a produto.

**A tradição das contas públicas** quer saber se o serviço melhorou. Hospitais, escolas e tribunais não têm preço de venda. Uma saída comum das estatísticas oficiais é supor que o produto vale o que custou, a convenção "insumos iguais a produto", ainda usada para a defesa no Reino Unido [@ons2025]. Com ela, o custo unitário nunca muda, por construção, e a produtividade também não. Uma revisão britânica de 2005 fixou o princípio que nos interessa: o produto deve ser medido **com ajuste de qualidade**, levando em conta o que o serviço acrescentou ao resultado [@ons2025, p. 21].

A nuvem mistura as três. A engenharia oferece custo por requisição, a contabilidade pede custo por cliente, e a direção quer custo por resultado. As reuniões em que ninguém se entende costumam ter uma tradição em cada cadeira.

## A escada das unidades
Toda organização digital pode escolher entre quatro degraus. Na Pororoca eles são assim:

| Degrau | Exemplo | Quem consegue mexer | O que esconde |
|---|---|---|---|
| recurso | hora de processador, gigabyte | engenharia, hoje | se alguém precisava daquilo |
| operação | vídeo transmitido, requisição | engenharia e produto | se a aula terminou |
| entrega | aula concluída | produto, ensino, engenharia | se a pessoa aprendeu |
| resultado | aluno que mudou de nível | a escola inteira, em meses | por que mudou |

Subir a escada aumenta o significado e diminui o controle. O resultado é o que importa, e chega tarde, depende de muita coisa e ninguém responde por ele sozinho. O recurso responde na hora e não importa a ninguém fora da engenharia.

```svg alt="Quatro degraus que sobem da esquerda para a direita: recurso, operação, entrega e resultado. Uma seta sobe para mais significado e outra desce para mais controle" legenda="Suba a escada, e o número significa mais. Desça, e alguém consegue mudá-lo mais cedo. Dois degraus vizinhos, lado a lado, cobrem o ponto cego um do outro."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><rect x="14" y="190" width="186" height="42" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="107.0" y="208" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">recurso</text><text x="107.0" y="225" font-size="15" text-anchor="middle" fill="#e6edf3">hora de processador</text><rect x="76" y="144" width="186" height="42" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="169.0" y="162" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">operação</text><text x="169.0" y="179" font-size="15" text-anchor="middle" fill="#e6edf3">vídeo transmitido</text><rect x="138" y="98" width="186" height="42" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="231.0" y="116" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">entrega</text><text x="231.0" y="133" font-size="15" text-anchor="middle" fill="#e6edf3">aula concluída</text><rect x="200" y="52" width="186" height="42" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="293.0" y="70" font-size="16" text-anchor="middle" fill="#f472b6" font-weight="700">resultado</text><text x="293.0" y="87" font-size="15" text-anchor="middle" fill="#e6edf3">aluno que avançou</text><path d="M24 160L128 62" stroke="#a9b7c6" stroke-width="2.5"/><path d="M134 56l-12 3 8 8z" fill="#a9b7c6"/><text x="16" y="70" font-size="15" text-anchor="start" fill="#a9b7c6">mais</text><text x="16" y="90" font-size="15" text-anchor="start" fill="#a9b7c6">significado</text><path d="M376 118L300 206" stroke="#a9b7c6" stroke-width="2.5"/><path d="M294 212l3 -12 8 7z" fill="#a9b7c6"/><text x="388" y="190" font-size="15" text-anchor="end" fill="#a9b7c6">mais</text><text x="388" y="210" font-size="15" text-anchor="end" fill="#a9b7c6">controle</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M24 160L128 62"/></circle><text x="200" y="258" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">use dois degraus vizinhos</text></svg>
```

A saída não é achar o degrau perfeito. É usar **dois vizinhos ao mesmo tempo**: um que a equipe consegue mover e o de cima, que diz se valeu a pena. Se o custo por vídeo cai e o custo por aula concluída sobe, alguém economizou em qualidade de imagem e perdeu alunos no meio da aula. Sozinho, nenhum dos dois números contaria a história.

A norma aberta que mede a emissão de carbono de programas chegou a um critério parecido para escolher a sua unidade: aquela que melhor descreve como o programa cresce. A lista de sugestões vai de chamada de interface a usuário e a local físico [@sci]. O critério serve ao custo também. Pergunte o que dobra quando o negócio dobra.

## Uma unidade para cada tipo de casa
A mesma escada serve a organizações muito diferentes. A tabela traz pontos de partida, e não respostas. São sugestões da aula.

| Organização | Entrega que quase todos reconhecem | O degrau de cima que a acompanha | Cuidado |
|---|---|---|---|
| banco | pagamento concluído | pagamento sem contestação em 30 dias | um Pix e um boleto custam diferente |
| loja | pedido entregue | pedido sem devolução | dezembro é outro negócio |
| hospital | consulta realizada | problema resolvido sem retorno na semana | gravidade muda o custo |
| prefeitura | pedido de morador atendido | pedido que não volta | bairro com mais problema custa mais |
| biblioteca | empréstimo | pessoa que voltou no trimestre | quem lê no local não aparece |
| time de dados | consulta usada em uma decisão | decisão que alguém consegue citar | consulta automática infla o total |
| cooperativa de catadores | tonelada vendida | renda por hora de quem trabalha | a unidade do comprador não é a dos cooperados |

Leia a última linha outra vez. A tonelada é a unidade de quem compra. Para quem trabalha na cooperativa, o que importa é a hora. **Escolher a unidade é escolher de quem é a pergunta**, e essa escolha merece ser feita em voz alta.

## Vizinhas que não são a mesma coisa
**Margem por cliente** compara o custo com a receita de cada um. É [aula:margemunit]. Aqui não entra receita.

**Repartição do custo comum** decide que parte da rede vai para cada área. É [aula:alocar]. Aqui ela aparece só como fonte de erro no numerador.

**Mostrar ou cobrar** o número de uma área é [aula:showback].

**Tempo de mudança e custo por transação** como ligação entre arquitetura e resultado está em [aula:custotransacao].

**Repartir uma alta** entre volume, uso e preço, pelo método do logaritmo, está em [aula:finops]. Esta aula usa a conta sem repetir a demonstração.

# imagine
## O que a cozinha ensina além das duas marmitas perdidas
A analogia separa fazer de entregar. Leve-a mais longe e ela mostra três coisas que voltam no resto da aula.

**A cozinha paga o gás com zero marmitas.** O aluguel e o fogão existem antes da primeira. Se a cozinha passar de oito para dezesseis entregas, o custo de cada uma cai sem que ninguém tenha aprendido a cozinhar melhor.

**As duas perdidas têm motivos diferentes.** Uma queimou, e a outra ficou esperando alguém que não veio. A primeira é da cozinheira. A segunda é de quem organiza a entrega. "Custo por marmita entregue" soma as duas e não diz a quem perguntar.

**Marmita não é tudo igual.** A de quem tem restrição alimentar custa mais. Se a cozinha for cobrada pelo custo médio, a maneira mais rápida de melhorar é parar de fazer essa.

## Onde ela engana
**Contar marmita não dá briga.** Contar "aula concluída" dá. Quem assistiu a 80% do vídeo concluiu? E quem deixou o vídeo rodando e saiu? Na cozinha o acontecimento é um objeto. Em sistemas, é uma regra que alguém escreveu.

**A cozinha tem um produto.** A maior parte das empresas tem muitos, feitos com os mesmos recursos, e a mistura entre eles muda todo mês. Boa parte dos erros desta aula nasce aí.

# preveja
## Quanto da queda era esperado sem ninguém fazer nada?
O custo por mil aulas caiu 12%. Joana quis comemorar, e Levi pediu calma. Dá para fazer melhor do que pedir calma: dá para calcular que queda **viria de graça**.

::: teorema A queda gratuita
Um serviço tem custo fixo e custo por unidade, e os dois não mudam. No começo, a parte fixa é a fração $\varphi$ do custo total. Se o volume cresce na proporção $g$, o custo médio muda em
$$ -\,\varphi\,\frac{g}{1+g} $$
:::

::: demonstracao
Seja $C$ o custo inicial e $q$ o volume. O fixo é $\varphi C$ e o variável, $(1-\varphi)C$. Com o novo volume $(1+g)q$, o custo total é $\varphi C + (1-\varphi)(1+g)C$.
Divida pelo novo volume e compare com $C/q$. A razão é $\dfrac{\varphi}{1+g} + (1-\varphi)$. Subtraia 1: sobra $\varphi\left(\dfrac{1}{1+g} - 1\right) = -\varphi\,\dfrac{g}{1+g}$.
:::

Em maio, a parte fixa era 6.000 de 10.000, ou 60%. As aulas cresceram 25%. A queda gratuita é $0{,}60 \times 0{,}25/1{,}25 = 12\%$. É a queda inteira. **A eficiência de junho foi zero**, e agora isso é uma conta em vez de uma suspeita.

| As aulas mudam | Parte fixa de 30% | Parte fixa de 60% | Parte fixa de 90% |
|---|---|---|---|
| +10% | −2,7% | −5,5% | −8,2% |
| +25% | −6,0% | −12,0% | −18,0% |
| +50% | −10,0% | −20,0% | −30,0% |
| +100% | −15,0% | −30,0% | −45,0% |
| −20% | +7,5% | +15,0% | +22,5% |

A última linha é um aviso para o ano ruim. Se as aulas caírem 20%, o custo unitário sobe 15% com a mesma equipe, a mesma engenharia e o mesmo cuidado. Quem foi elogiado em junho será cobrado em novembro, e as duas conversas estarão erradas pelo mesmo motivo.

A regra prática é subtrair. Queda observada menos queda gratuita é o que merece ser explicado. Uma equipe que mostra −15%, quando a tabela previa −12%, tem 3 pontos para contar.

## A média entra na decisão de quase todo mundo
Trocar o marginal pela média parece erro de principiante. A pesquisa mostra que é o hábito dominante.

Um levantamento com mais de 14 mil empresas europeias perguntou como elas formam preço. Entre as que definem o próprio preço, cerca de 75% partem do custo **total** e somam uma margem. Só 25% partem do custo variável ou marginal [@altomonte2015, p. 1].

Em laboratório, o erro aparece sem a desculpa da contabilidade. Em um jogo com duas empresas, metade dos grupos pagava uma taxa de entrada antes de começar. A taxa já estava paga e não mudava nada nas decisões seguintes. Os preços ficaram mais altos: a margem sobre o custo marginal foi 30% maior. O resultado é de Offerman e Potters, contado por Al-Najjar, Baliga e Besanko [@alnajjar2008, p. 215]; não lemos o original.

Os mesmos autores oferecem uma explicação incômoda para a persistência do erro. Em mercados com produtos diferenciados, empresas que põem o custo fixo no preço acabam cobrando mais, as concorrentes acompanham, e o lucro de todas sobe. O erro é **recompensado** [@alnajjar2008, p. 214]. Quem espera que o mercado corrija a conta pode esperar muito.

A discussão tem quase um século. A tese de Elmar Nubbemeyer, na Universidade de Munique, conta que pesquisas da primeira metade do século XX já mostravam empresas somando margem a um custo que incluía o fixo. Seguiu-se uma controvérsia áspera. Os defensores do marginal venceram ao ampliar a própria teoria até que o costume coubesse nela, e desde então a maioria dos economistas deixou de estudar como o preço é de fato decidido [@nubbemeyer2010, p. 13]. A tese lembra também o argumento do outro lado: a informação de custo total pode ter papel decisivo nas escolhas de **longo prazo** [@nubbemeyer2010, p. 15-16].

Há uma defesa honesta da média. Altomonte e colegas constroem um caso em que cobrar pelo custo total é uma resposta racional [@altomonte2015, p. 1]. E uma empresa que aceita só contratos acima do marginal, um depois do outro, descobre um dia que ninguém paga os 6.000. A média não serve para a *próxima* decisão, e o conjunto das decisões precisa cobri-la.

## Manchetes de custo unitário, traduzidas
Frases assim circulam em apresentações. Ao lado, a pergunta que cada uma deixou de responder.

| Frase | O que falta |
|---|---|
| "Reduzimos o custo por requisição em 40%" | quantas requisições uma tela faz agora? |
| "Cada cliente nos custa 12 por mês" | média de quem usa muito com quem só tem cadastro? |
| "O novo sistema sai a 0,02 por documento" | com que volume, e quem confere os errados? |
| "Somos 30% mais baratos que a média do setor" | mesma regra de inclusão e mesma mistura? |
| "A IA resolve por um décimo do preço de uma pessoa" | e os casos que voltam para a pessoa? |
| "O custo por aula caiu três anos seguidos" | quanto era volume, e quanto era tabela do fornecedor? |

Nenhuma dessas frases é mentira. Cada uma é uma fração com um acordo omitido. O hábito que protege é curto: diante de um custo unitário, pergunte **por unidade de quê, somando o quê, em que volume**. Quem calculou com cuidado responde na hora e fica contente com a pergunta.

## Outros erros de previsão
**Supor que a média some custos parecidos.** Ela junta uma aula gravada, que custa quase nada por aluno, com uma aula ao vivo.

**Supor que o denominador é mais confiável do que o numerador.** A fatura vem de fora e passou por auditoria. A contagem de aulas saiu de uma consulta que uma pessoa escreveu em uma tarde.

**Supor que custo unitário menor é conta menor.** As duas coisas podem andar em sentidos opostos por anos, como mostra o caso dos modelos de linguagem na parte "Quebre de propósito".

# rodar
## O gráfico de verdade tem dentes
A ata da reunião pediu a parte fixa. Levi achou 6.000. Joana acrescentou uma linha: "isso vale até 90 mil aulas; depois precisamos de mais um servidor de vídeo e de outra licença, 4.000 por mês".

A curva lisa da primeira passada vira uma serra. Refaça com lápis: para cada volume, some o fixo, os 80 por mil e, acima de 90 mil, mais 4.000.

| Aulas, em mil | Custo do mês | Custo por mil | Custo do próximo milhar |
|---|---|---|---|
| 40 | 9.200 | 230,0 | 80 |
| 50 | 10.000 | 200,0 | 80 |
| 62,5 | 11.000 | 176,0 | 80 |
| 75 | 12.000 | 160,0 | 80 |
| 90 | 13.200 | 146,7 | **4.080** |
| 91 | 17.280 | 189,9 | 80 |
| 120 | 19.600 | 163,3 | 80 |
| 150 | 22.000 | 146,7 | 80 |

O melhor custo unitário da tabela, 146,7, acontece com 90 mil aulas, **um passo antes** do pior aumento. Uma equipe que comemora o recorde está sentada na beira do degrau. E a oferta do parceiro, que pagava 100 por mil, muda de sinal: com 75 mil aulas próprias, as 20 mil extras levam o total a 95 e puxam os 4.000. O ganho de 400 vira uma perda de 3.600 por mês.

```svg alt="O custo médio por mil cai de 238 para 146,7 em 90 mil aulas, salta para 191 e volta a cair. Uma linha tracejada em 80 marca o próximo milhar" legenda="Siga a linha azul. O ponto verde é o melhor número da série e fica logo antes do salto. A linha tracejada mostra que o próximo milhar custa 80 em toda parte, menos no degrau."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><path d="M56 200.0H376" stroke="#22303d" stroke-width="1.5"/><text x="48" y="205.0" font-size="15" text-anchor="end" fill="#a9b7c6">80</text><path d="M56 140.0H376" stroke="#22303d" stroke-width="1.5"/><text x="48" y="145.0" font-size="15" text-anchor="end" fill="#a9b7c6">140</text><path d="M56 80.0H376" stroke="#22303d" stroke-width="1.5"/><text x="48" y="85.0" font-size="15" text-anchor="end" fill="#a9b7c6">200</text><text x="82.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">40</text><text x="212.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">90</text><text x="342.0" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">140</text><text x="214" y="268" font-size="15" text-anchor="middle" fill="#a9b7c6">aulas no mês, em mil</text><path d="M76.8 42.1L80.2 47.3L83.6 52.2L86.9 56.8L90.3 61.1L93.7 65.2L97.1 69.0L100.5 72.6L103.8 76.0L107.2 79.3L110.6 82.4L114.0 85.3L117.4 88.1L120.7 90.7L124.1 93.2L127.5 95.7L130.9 98.0L134.3 100.2L137.6 102.3L141.0 104.3L144.4 106.2L147.8 108.1L151.2 109.9L154.5 111.6L157.9 113.3L161.3 114.9L164.7 116.4L168.1 117.9L171.4 119.4L174.8 120.7L178.2 122.1L181.6 123.4L185.0 124.6L188.3 125.8L191.7 127.0L195.1 128.1L198.5 129.2L201.9 130.3L205.2 131.4L208.6 132.4L212.0 133.3" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M212.0 88.9L215.9 90.7L219.8 92.5L223.7 94.2L227.6 95.8L231.5 97.4L235.4 99.0L239.3 100.5L243.2 102.0L247.1 103.4L251.0 104.8L254.9 106.1L258.8 107.4L262.7 108.7L266.6 109.9L270.5 111.1L274.4 112.3L278.3 113.4L282.2 114.5L286.1 115.6L290.0 116.7L293.9 117.7L297.8 118.7L301.7 119.7L305.6 120.6L309.5 121.6L313.4 122.5L317.3 123.4L321.2 124.2L325.1 125.1L329.0 125.9L332.9 126.7L336.8 127.5L340.7 128.3L344.6 129.1L348.5 129.8L352.4 130.6L356.3 131.3L360.2 132.0L364.1 132.7L368.0 133.3" fill="none" stroke="#6aaeff" stroke-width="4"/><path d="M212.0 133.3V88.9" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="5 4"/><path d="M56 200.0H376" stroke="#facc15" stroke-width="3" stroke-dasharray="8 6"/><circle cx="140.5" cy="104.0" r="6" fill="#e6edf3"/><circle cx="212.0" cy="133.3" r="6" fill="#34d399"/><text x="130.5" y="124.0" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="700">junho: 176</text><text x="204.0" y="159.3" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">146,7</text><text x="224.0" y="84.0" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">degrau: 4.000</text><text x="318" y="190.0" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">próximo: 80</text></svg>
```

Daí a frase que faltava na resposta de Joana ao parceiro. "Enquanto a estrutura atual aguentar esse volume" precisa de um número: *até 90 mil aulas no total*.

## Três maneiras de achar a parte fixa, e quanto confiar em cada uma
"Levi achou 6.000." Como? Existem três caminhos, e vale usar dois.

**Ler a fatura linha por linha.** Para cada item, pergunte: *se amanhã não houver aula, isto continua sendo cobrado?* Banco de dados reservado, sim. Transmissão de vídeo, não. É o melhor caminho e o mais demorado. Ele também mostra quem poderia desligar cada item.

**Comparar o mês mais cheio com o mais vazio.** A escola tem seis meses, com aulas em mil e conta:

| Aulas | 48 | 50 | 55 | 58 | 60 | 62,5 |
|---|---|---|---|---|---|---|
| Conta | 9.900 | 10.000 | 10.350 | 10.700 | 10.900 | 11.000 |

Entre os extremos, 14,5 mil aulas a mais custaram 1.100 a mais: 75,9 por mil. O fixo é $11.000 - 62{,}5 \times 75{,}9 = 6.259$. Leva um minuto e usa só dois pontos. Se um deles foi um mês estranho, a conta inteira é estranha.

**Ajustar uma reta aos seis.** Uma planilha faz isso com as funções de inclinação e de interseção. Resultado: 81 por mil e 5.973 fixos. A margem de erro da inclinação é de 13 para cada lado, e a do fixo, de 740. O fixo verdadeiro pode ser 5.300 ou 6.700.

Os três concordam em torno de 6.000, e a concordância vale mais do que a precisão de qualquer um. Três avisos sobre a reta:

- ela supõe que nada mudou no período. Se a equipe trocou de banco de dados em abril, são duas retas;
- ela só enxerga o intervalo observado, de 48 a 62,5 mil. O degrau dos 90 mil não aparece em dado nenhum. Só Joana sabia dele;
- se a escola cresce todo mês e a nuvem reajusta todo mês, a reta atribui o reajuste às aulas.

O segundo aviso é o mais caro. **O dado mostra a inclinação, e a pessoa que mantém o sistema mostra o degrau.**

## Separar o que se usa do que se mantém pronto
A média de junho cobra de cada aula uma parte da capacidade que ninguém usou. Dá para tirar essa parte e mostrá-la à parte. Robert Kaplan e Steven Anderson propõem dividir o custo da estrutura pela **capacidade prática**, o que ela consegue entregar em condições normais, em vez de dividir pelo que foi usado. Como ponto de partida, sugerem de 80% a 85% da capacidade teórica, e avisam que acertar por volta de 5% a 10% já serve [@kaplan2005].

Na Pororoca, a capacidade prática é de 90 mil aulas.

1. Custo da estrutura por mil aulas *possíveis*: $6000/90 = 66{,}7$.
2. Custo de atender mil aulas: $66{,}7 + 80 = 146{,}7$.
3. Capacidade parada em junho: $90 - 62{,}5 = 27{,}5$ mil aulas, que custam $27{,}5 \times 66{,}7 = 1.833$.
4. Conferência: $62{,}5 \times 146{,}7 + 1.833 = 11.000$.

| | Maio | Junho |
|---|---|---|
| custo por mil, com estrutura pela capacidade | 146,7 | 146,7 |
| capacidade parada | 2.667 | 1.833 |
| conta | 10.000 | 11.000 |

A primeira linha não mudou. A escola faz uma aula exatamente como fazia. A segunda conta a boa notícia verdadeira: 833 de folga encontraram uso. São duas mensagens para duas pessoas. Eficiência é conversa com a engenharia. Capacidade parada é conversa com quem decide quanto vender e quanto contratar.

Cuidado com uma leitura apressada. Folga também é proteção para o dia de pico. A pergunta de quanto dela é desperdício está em [aula:finops].

## Descer custa mais do que subir
O modelo supõe que o fixo fica parado e o variável acompanha. Nas contas de empresas de verdade, a descida é mais lenta do que a subida.

Anderson, Banker e Janakiraman acharam, em empresas dos Estados Unidos, que as despesas de vendas e administração sobem em média 0,55% quando a receita sobe 1%, e descem só 0,35% quando ela cai 1% [@anderson2003]. No Brasil, Medeiros, Costa e Silva repetiram o teste com 198 empresas ao longo de 17 anos: 0,55% na subida e 0,30% na descida [@medeiros2005, p. 47, 52-53]. Os dois estudos tratam de despesas administrativas, e não de nuvem.

A razão é humana antes de ser técnica. Demitir, encerrar contrato e desligar sistema custam e doem, e quem decide espera para ver se o volume volta.

Na nuvem, o hábito tem outra forma. O ajuste automático que liga máquinas foi testado muitas vezes, porque sem ele o serviço cai. O que desliga foi testado pouco, porque sem ele nada cai. Verifique o seu: compare o custo por unidade de um dia cheio com o do domingo seguinte. Se o domingo custa o triplo por aula, a parte que você chama de variável só varia para cima.

Consequência para a meta: um número unitário único pune duas vezes quem perde volume, pela conta e pela lentidão da descida. Combine antes o que se espera em uma queda.

## A mistura muda, e a média muda com ela
A escola vende dois tipos de aula. Números inventados, por mil aulas:

| | Maio | Junho |
|---|---|---|
| gravadas, em mil | 40 | 60 |
| custo por mil gravadas | 150 | 155 |
| ao vivo, em mil | 10 | 2,5 |
| custo por mil ao vivo | 400 | 420 |
| **custo médio por mil** | **200** | **165,6** |

Os dois tipos ficaram **mais caros**, e a média caiu 17%. O que caiu foi a proporção de aulas ao vivo. A média conta a história de uma escola que ficou eficiente. A tabela conta a de uma escola que perdeu três quartos das aulas ao vivo e piorou nas duas.

O remédio é uma pergunta: *quanto teria custado junho se cada tipo custasse o de maio?* Com 60 e 2,5, dá $60 \times 150 + 2{,}5 \times 400 = 10.000$. A conta real foi $60 \times 155 + 2{,}5 \times 420 = 10.350$. Mantida a mistura, junho ficou 3,5% mais caro.

O fenômeno tem nome e aula própria, [aula:taxabase]. Para o custo unitário, guarde a regra: **se a mistura mudou mais do que 10%, a média não vai para a reunião sem a tabela por tipo.** O 10% é nosso.

# linhas
## Linha 1: quatro testes para uma unidade
"Aula concluída, contada do mesmo jeito por Dados e por Finanças." A linha descreve um acordo. Estes são os testes para saber se ele se sustenta.

**Contagem dupla.** Duas áreas contam o mesmo mês, sem conversar. Na Pororoca, Dados achou 50.000 e Finanças, 51.300. A diferença de 2,6% tem que ser explicada antes de ser aceita: eram aulas de cortesia. Decidam se entram, escrevam e contem de novo.

**Dobro.** Se o negócio dobrar, a unidade dobra? Aluno cadastrado não dobra: cadastros antigos ficam. Aula concluída, sim.

**Gesto.** Alguém da equipe consegue mudar o custo dessa unidade no próximo mês? "Aluno que mudou de nível" reprova. Continua útil para a direção, em outra cadência.

**Trapaça barata.** Qual é a maneira mais barata de melhorar o número sem ajudar ninguém? Para aula concluída, é dividir cada aula em duas. Se a resposta for fácil de executar, combine a trava agora: aula tem entre 20 e 60 minutos.

O quarto teste é o que separa uma medida de uma meta. O assunto inteiro está em [aula:goodhart]. Aqui vale um atalho: escreva a trapaça na mesma folha em que escreve a definição. Quem lê sabe o que procurar.

## Linhas 2 e 3: o que entra no numerador, e o que saiu sem avisar
"10.000 de nuvem." O numerador tem mais escolhas do que parece.

| Escolha | Efeito no número | Combine |
|---|---|---|
| desconto por compromisso | cai no mês da compra ou se espalha no prazo | espalhar pelo prazo |
| custo comum | incluir sobe, excluir desce | incluir, com a regra de [aula:alocar] |
| serviço que saiu da nuvem | a conta de nuvem cai, a do fornecedor sobe | somar os dois |
| trabalho das pessoas | sobe muito e varia pouco | linha separada |
| crédito promocional | cai agora, volta depois | mostrar o preço sem o crédito |

A terceira linha engana mais gente. A equipe troca um banco de dados próprio por um serviço contratado. O custo de nuvem por aula cai 15%, e ninguém soma a nova assinatura, que é paga por outra área. Mantenha um **diário do numerador**: uma lista datada do que entrou e do que saiu. Sem ele, ninguém consegue comparar março com setembro.

Há um caso em que mudar a forma de pagar muda o próprio formato do custo. Um estudo de 2025 comparou o preço de um processador na Amazon em três modalidades. Por segundo, a máquina virtual custava 41% do preço da função sob demanda, e o contêiner gerenciado, 48% [@lin2025, p. 1]. A função cobra só quando trabalha. A máquina cobra o tempo todo.

Então quem ganha? Seja $u$ a fração do tempo em que a máquina trabalha. O custo por segundo *útil* da máquina é $0{,}41/u$ do preço da função. Os dois empatam quando $u = 41\%$. Abaixo disso, a função sai mais barata por unidade; acima, a máquina. A conta deixa de fora a tarifa por chamada e o trabalho de manter a máquina, que puxam para a função.

O mesmo serviço, com o mesmo código, tem custo unitário baixo ou alto conforme o movimento. Em um estudo com uma plataforma de sensores, a opção paga por uso teve o menor custo por mil requisições em todos os testes. Em um deles, o conjunto de máquinas fixas precisaria atender 2,24 vezes mais requisições no mesmo tempo para empatar [@chadha2022, p. 6]. Comparar custo unitário de duas arquiteturas sem dizer o volume é comparar dois pontos de curvas diferentes.

## A janela: o custo de maio pode ter comprado as aulas de agosto
"Maio: 10.000. Maio: 50.000 aulas." A folha supõe que o custo de um mês serviu às aulas do mesmo mês. Muitas vezes não serviu.

Em agosto a escola converte 300 aulas novas para vários formatos de vídeo. Custa 2.400, de uma vez. Elas serão assistidas por um ano. Se a conversão entrar inteira em agosto, o custo por mil sobe 38 naquele mês, com 62,5 mil aulas, e alguém vai perguntar o que houve. Espalhada em doze meses, são 200 por mês, ou 3,2 por mil.

| Tipo de custo | Janela que faz sentido |
|---|---|
| processar o pedido da pessoa | o mesmo dia |
| converter ou preparar conteúdo | a vida útil do conteúdo |
| treinar um modelo próprio | o tempo até o próximo treino |
| migrar de sistema | fora da unidade, em linha de projeto |
| guardar o que já foi entregue | cresce para sempre: acompanhe à parte |

A última linha é traiçoeira. Cada aula concluída deixa um registro que será guardado por anos. O custo de guardar pertence às aulas de *todos* os meses passados e é dividido pelas aulas *deste* mês. Em uma escola que para de crescer, o custo unitário sobe todo mês sem que nada piore. Separe a guarda, e a curva volta a falar do presente.

Espalhar custo no tempo para uma decisão interna é uma escolha gerencial. A regra contábil para o balanço é outra, tratada em [aula:ativo] e [aula:depreciar], e quem decide sobre ela é a contabilidade.

## Linha 4: a média das razões e a razão das médias
Dois ritmos, uma divisão. Mas divisão de quê por quê, quando há várias partes? Tome três turmas da escola.

| Turma | Custo | Aulas, em mil | Custo por mil |
|---|---|---|---|
| A | 6.000 | 40 | 150 |
| B | 3.000 | 10 | 300 |
| C | 1.000 | 2 | 500 |
| total | 10.000 | 52 | ? |

Some tudo e divida: $10.000/52 = 192$. Tire a média da última coluna: $(150 + 300 + 500)/3 = 317$. As duas contas existem em planilhas de gente séria, com o mesmo nome no título.

::: teorema A distância entre as duas médias
Sejam $r_i = c_i/q_i$ os custos unitários de $n$ partes, com média simples $\bar r$, e $\bar q$ a média das quantidades. Seja $R = \sum c_i/\sum q_i$. Então
$$ \bar r - R = -\,\frac{\operatorname{cov}(q, r)}{\bar q} $$
com a covariância calculada com divisor $n$.
:::

::: demonstracao
Como $c_i = q_i r_i$, temos $R = \dfrac{\tfrac1n\sum q_i r_i}{\bar q}$. A média do produto é a covariância mais o produto das médias: $\tfrac1n\sum q_i r_i = \operatorname{cov}(q,r) + \bar q\,\bar r$.
Divida por $\bar q$: $R = \bar r + \operatorname{cov}(q,r)/\bar q$. Passe $\bar r$ para o outro lado.
:::

Quando as partes grandes são mais baratas, a covariância é negativa, e a média simples fica **acima** da razão total. É o caso mais comum, porque o tamanho dilui o fixo.

Qual usar? Depende da pergunta. "Quanto custa uma aula da escola?" pede a razão total: cada aula conta uma vez. "Quanto custa uma aula na turma típica?" pede a média simples: cada turma conta uma vez. As duas respondem algo. O desastre é trocar de uma para a outra no meio de uma série, e a próxima parte mostra um caso real em que isso parece ter acontecido.

## Linha 4, outra vez: qual é a margem de erro?
Um custo unitário parece exato porque os dois números são contados, e não estimados. Mas a pergunta "caiu?" compara dois meses, e cada mês é uma amostra de dias bons e ruins.

O numerador e o denominador variam juntos, e isso ajuda. Alex Deng e colegas, da Microsoft, reúnem o método usual, chamado **método delta**, para o erro de uma razão entre duas médias [@deng2018]. Com $n$ dias independentes, custo diário com desvio $s_c$, volume diário com desvio $s_q$, correlação $\rho$ e volume médio $\bar q$:

$$ \mathrm{erro}(R) \approx \frac{1}{\bar q\,\sqrt{n}}\,\sqrt{s_c^2 - 2R\,\rho\,s_c\,s_q + R^2 s_q^2} $$

Um exemplo com 30 dias: volume médio de 2.083 aulas por dia, desvio de 420, custo com desvio de 60, correlação de 0,8 e $R = 0{,}176$ por aula.

1. $s_c^2 = 3.600$.
2. $2R\,\rho\,s_c\,s_q = 2 \times 0{,}176 \times 0{,}8 \times 60 \times 420 = 7.096$.
3. $R^2 s_q^2 = 0{,}03098 \times 176.400 = 5.464$.
4. A raiz de $3.600 - 7.096 + 5.464 = 1.968$ é 44,4.
5. Divida por $2.083 \times \sqrt{30} = 11.409$: erro de 0,0039 por aula, ou **3,9 por mil**.

Duas vezes isso dá uns 8 por mil para cada lado. Uma queda de 24 passa com folga. Uma queda de 5, comemorada no mês seguinte, está dentro do balanço. Dias seguidos se parecem, e por isso o erro verdadeiro é maior do que o da fórmula. Trate o resultado como piso.

Guarde o tamanho: com um mês de dados, mudanças de 2% ou 3% no custo unitário raramente merecem uma reunião.

## Gastar menos hora ou pagar menos pela hora
"Baixar o próximo milhar de 80 para 72" pode ser feito de dois jeitos, e cada um tem um dono. Os 80 são um produto: 40 horas de máquina por mil aulas, a 2 por hora. A economia da produção separa os dois fatores desde Farrell, em 1957. Ser **tecnicamente eficiente** é não conseguir usar menos insumo sem entregar menos. Ser **eficiente em preço** é usar a combinação de insumos mais barata, dados os preços. Juntas, as duas levam ao menor custo por unidade possível [@erol2026, p. 2].

| Caminho até 72 | O que muda | Quem faz | Risco |
|---|---|---|---|
| 36 horas a 2,00 | o desenho do sistema | engenharia | a aula travar |
| 40 horas a 1,80 | o contrato | compras e equipe central | prender-se a um volume |

O custo unitário não distingue os dois. Uma equipe que piorou de 40 para 44 horas e ganhou um desconto de 20% mostra $44 \times 1{,}60 = 70{,}4$ e parece ter batido a meta. Quando o contrato vencer, serão $44 \times 2 = 88$. Publique as horas por mil aulas ao lado do custo por mil aulas. A primeira é o que a engenharia aprendeu. A segunda inclui o que a tabela de preços fez por ela. A ordem entre reduzir uso e reduzir preço é assunto de [aula:otimizar].

## A meta que se move com o volume
Otto queria uma meta para julho. As duas primeiras propostas da reunião eram um teto, 10.000, e uma média, 176 por mil. Com o fixo e o próximo milhar na mão, existe uma terceira, melhor do que as duas: **a conta esperada para o volume que vier**.

$$ \text{esperado}(q) = 6.000 + 80\,q $$

| Aulas em julho, em mil | Teto | Meta de 176 por mil | Conta esperada |
|---|---|---|---|
| 50 | 10.000 | 8.800 | 10.000 |
| 62,5 | 10.000 | 11.000 | 11.000 |
| 75 | 10.000 | 13.200 | 12.000 |
| 88 | 10.000 | 15.488 | 13.040 |

Leia as linhas. Com 50 mil aulas, a meta média exige 8.800, impossível sem cortar estrutura. Com 88 mil, ela aceita 15.488 quando 13.040 bastariam, e um desperdício de 2.400 passa como sucesso. A meta média é dura demais quando a escola encolhe e frouxa quando cresce.

A conta esperada não tem esse defeito. Se julho trouxer 75 mil aulas e a conta for 12.300, a diferença a explicar é de 300, e não de 2.300 nem de −900. A contabilidade chama isso de orçamento flexível. Previsão e controle de variação têm aula própria, [aula:preverc].

Uma meta de melhoria passa a ser dita sobre os parâmetros: "baixar o próximo milhar de 80 para 72 até dezembro" ou "reduzir o fixo para 5.500 na renovação". As duas frases têm dono. "Baixar o custo unitário" não tem, porque metade dele depende de quantos alunos aparecerem.

## O próximo milhar custa 80 a que horas?
"Cada mil aulas acrescentam 80" é também uma média, escondida dentro da palavra marginal. A escola tem horários.

De madrugada, os servidores estão ligados e vazios. Mil aulas a mais custam a transmissão, digamos 45. Às sete da noite, quando todos saem do trabalho, mil aulas a mais podem exigir outra máquina, e custam 45 da transmissão e mais 130 de capacidade. Se um quarto das aulas novas chega no horário cheio, a média é $45 + 0{,}25 \times 130 = 77{,}5$, perto dos 80 de Levi.

A oferta do parceiro muda de cara quando se sabe disso. Mil aulas para uma empresa que treina o turno da madrugada valem a pena até a 50. As mesmas mil às sete da noite dão prejuízo a 100, porque custam 175.

Você não precisa de um custo por hora do dia. Precisa saber **se a próxima unidade cai no pico**, porque é o pico que decide o tamanho do que se mantém ligado. É a mesma ideia da cobrança por capacidade reservada, em [aula:showback].

## Linha 5: "o que ele comprou?" quando a tentativa pode falhar
"Por que gastamos 1.000 a mais?" fica mais difícil quando a unidade pode dar errado. É o caso de um modelo de linguagem, que a última parte da primeira passada trouxe: cada tentativa custa, e só algumas resolvem.

Pesquisadores de Stanford deram nome à medida. O **custo por acerto** é o custo de uma tentativa dividido pela chance de ela dar certo, $c/p$. A lógica é a de repetir até acertar: com chance $p$ em cada tentativa independente, são $1/p$ tentativas em média [@erol2026, p. 4]. A medida muda o vencedor. Modelos baratos ganham em conta simples, e modelos que raciocinam mais e custam mais por palavra ganham em problemas difíceis [@erol2026, p. 7].

A fórmula supõe duas coisas que a Pororoca não tem: repetir ajuda, e alguém percebe na hora que a resposta está errada. Na escola, a pergunta não resolvida vai para uma pessoa, a um custo $h$. A conta passa a ser outra.

::: teorema Tentar uma vez e passar adiante
Com custo $c$ por tentativa, chance de acerto $p$ e custo humano $h$ por falha, cada pergunta resolvida custa em média $c + (1-p)\,h$. Entre A e B, com $p_A > p_B$, o modelo A ganha se, e somente se,
$$ h > \frac{c_A - c_B}{p_A - p_B} $$
:::

::: demonstracao
Toda pergunta paga $c$. Uma fração $1-p$ paga também $h$, e no fim todas estão resolvidas. A ganha quando $c_A + (1-p_A)h < c_B + (1-p_B)h$. Junte os termos em $h$: $c_A - c_B < (p_A - p_B)\,h$. Divida por $p_A - p_B$, que é positivo.
:::

Com A a 0,90 e 80% de acerto, e B a 0,60 e 50%, a fronteira é $0{,}30/0{,}30 = 1$.

| | Modelo A | Modelo B | Ganha |
|---|---|---|---|
| custo por acerto, $c/p$ | 1,125 | 1,20 | A |
| com pessoa a 0,50 | 1,00 | 0,85 | **B** |
| com pessoa a 1 | 1,10 | 1,10 | empate |
| com pessoa a 4 | 1,70 | 2,60 | A |

A primeira linha e a segunda discordam. A unidade publicada em artigo não é a unidade da sua operação, porque o destino da falha é outro. Falta ainda o pior caso: a resposta errada que **ninguém** percebe. Ela não paga $h$. Paga um aluno que decorou a regra errada, e esse custo não entra em nenhuma das linhas. Meça a taxa de erro silencioso em uma amostra antes de escolher pelo preço.

```svg alt="Duas linhas que sobem. O modelo A começa em 0,90 e chega a 1,70. O modelo B começa em 0,60 e chega a 2,60. Elas se cruzam quando a pessoa custa 1" legenda="O eixo vertical é o custo de cada pergunta resolvida no fim. À esquerda do cruzamento, ganha a tentativa barata. À direita, ganha quem falha menos. Quem decide é o custo da falha."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><path d="M56 214H376" stroke="#22303d" stroke-width="1.5"/><text x="48" y="219" font-size="15" text-anchor="end" fill="#a9b7c6">0</text><path d="M56 148H376" stroke="#22303d" stroke-width="1.5"/><text x="48" y="153" font-size="15" text-anchor="end" fill="#a9b7c6">1</text><path d="M56 82H376" stroke="#22303d" stroke-width="1.5"/><text x="48" y="87" font-size="15" text-anchor="end" fill="#a9b7c6">2</text><text x="56" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="134" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="212" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="290" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="368" y="236" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="214" y="262" font-size="15" text-anchor="middle" fill="#a9b7c6">custo da pessoa por falha</text><path d="M56 154.6L368 101.8" stroke="#6aaeff" stroke-width="4"/><path d="M56 174.4L368 42.4" stroke="#f472b6" stroke-width="4" stroke-dasharray="8 5"/><circle cx="134" cy="141.4" r="7" fill="#facc15"/><text x="138" y="123.39999999999998" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">empate em 1</text><text x="314" y="139.0" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">A: falha menos</text><text x="250" y="51.400000000000006" font-size="15" text-anchor="middle" fill="#f472b6" font-weight="700">B: tentativa barata</text></svg>
```

# quebre
## O custo do aluno brasileiro: um indicador de vinte anos lido por dentro
O Brasil tem um exemplo muito rico de custo unitário público. Desde 2002, por decisão do Tribunal de Contas da União, cada universidade federal informa o custo corrente por **aluno equivalente** [@tcu2016, p. 1]. O número aparece em relatórios, em reportagens e em comparações com escolas privadas. Vale abri-lo com as quatro perguntas da definição.

**O que se conta?** O nome engana: aluno equivalente não é aluno matriculado. Na graduação, a fórmula parte de quem *se formou* no ano: diplomados vezes a duração do curso, com um acréscimo pela retenção. Soma um quarto da diferença entre quem entrou e quem se formou, vezes a duração. Depois multiplica pelo peso da área. Cada aluno de mestrado, doutorado e residência conta por dois [@tcu2016, p. 4].

Faça a conta de um curso fictício de quatro anos, com retenção de 12% e peso 1.

| Situação | Entraram | Formaram-se | Alunos equivalentes |
|---|---|---|---|
| curso maduro | 100 | 60 | 308,8 |
| o mesmo, com mais formaturas | 100 | 80 | 378,4 |
| o mesmo, com mais vagas | 140 | 60 | 348,8 |
| curso novo, ninguém se formou | 100 | 0 | 100,0 |

Cada formatura a mais soma 3,48. Cada ingresso a mais soma 1. O curso novo tem gente em sala e quase não aparece no denominador: o custo por aluno dele parece três vezes maior. O próprio Ministério da Educação avisa que universidades com menos de dez anos destoam da média por esse tipo de motivo [@mec2019, p. 2].

A escolha não é boba. Contar formados é subir na escada, da matrícula para a entrega. O preço é que o número mistura custo com evasão, e quem lê "ficou caro" não sabe qual dos dois mudou.

**O que se soma?** Todas as despesas correntes, menos aposentadorias, pensões, sentenças e pessoal cedido. Do hospital universitário, ficam 35% [@tcu2016, p. 2]. O percentual é o mesmo para todas, seja o hospital grande ou pequeno, mais voltado ao ensino ou ao atendimento. Pesquisa, extensão, museu e orquestra ficam dentro.

O tamanho do efeito foi medido em uma universidade só. Para a UnB, em 2002, o método do tribunal dava 12.657 reais por aluno. O método da própria universidade, que contava só o que tem impacto direto no ensino e dividia pelos alunos de graduação, dava 6.291 [@soares2005, p. 9]. Mesmo lugar, mesmo ano, **metade do custo**. Soares e Cericato encontraram ao menos quatro metodologias em uso no país e concluem que a comparação entre instituições exige cautela [@soares2005, p. 1].

## A série que parece ter trocado de conta no meio
O relatório do ministério para 2018 traz dez anos de médias nacionais: custo corrente, alunos equivalentes e custo por aluno equivalente, cada um em uma página [@mec2019, p. 7-12]. Com o teorema da parte anterior na mão, dá para fazer uma conferência que o documento não faz: dividir a primeira página pela segunda e comparar com a terceira.

| Ano | Custo médio ÷ alunos médios (nossa conta) | Custo por aluno publicado | Diferença |
|---|---|---|---|
| 2009 | 14.058 | 12.316 | −12% |
| 2012 | 16.575 | 16.626 | 0% |
| 2014 | 20.229 | 20.130 | 0% |
| 2015 | 19.326 | 20.159 | +4% |
| 2016 | 19.483 | 23.826 | **+22%** |
| 2017 | 20.999 | 20.999 | 0, até os centavos |
| 2018 | 21.221 | 21.221 | 0, até os centavos |

Em 2017 e 2018, o número publicado é exatamente a razão das médias, até a segunda casa. De 2009 a 2016, não é. O padrão é compatível com uma troca no modo de agregar: antes, a média dos custos unitários de cada universidade; depois, o total dividido pelo total. **Isso é inferência nossa, feita com os números arredondados do relatório.** O documento não diz, e pode haver outra explicação, como dados corrigidos em uma tabela e não na outra.

O efeito é grande. Quem lê a série publicada vê o custo por aluno **cair** 12% de 2016 para 2017. Quem usa a mesma conta nos dois anos vê **subir** 8%. Nada indica má-fé. Faltou escrever o modo de calcular ao lado do gráfico.

```svg alt="Duas linhas de 2009 a 2018. A publicada tem pico de 23.826 em 2016 e cai para 20.999 em 2017. A recalculada aqui vai de 19.483 para 20.999. Em 2017 e 2018 as duas coincidem" legenda="Olhe 2016 e 2017. A linha vermelha cai e a verde sobe, com as mesmas tabelas de origem. De 2017 em diante, são uma só. Fonte: relatório do Ministério da Educação; a linha verde é divisão feita nesta aula."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M58 216H376" stroke="#22303d" stroke-width="1.5"/><text x="52" y="221.0" font-size="15" text-anchor="end" fill="#a9b7c6">12 mil</text><path d="M58 157H376" stroke="#22303d" stroke-width="1.5"/><text x="52" y="162.33333333333334" font-size="15" text-anchor="end" fill="#a9b7c6">16 mil</text><path d="M58 99H376" stroke="#22303d" stroke-width="1.5"/><text x="52" y="103.66666666666667" font-size="15" text-anchor="end" fill="#a9b7c6">20 mil</text><path d="M58 40H376" stroke="#22303d" stroke-width="1.5"/><text x="52" y="45.0" font-size="15" text-anchor="end" fill="#a9b7c6">24 mil</text><text x="62" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">2009</text><text x="164" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">2012</text><text x="266" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">2015</text><text x="368" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">2018</text><path d="M62 185.8L96 165.5L130 154.1L164 148.9L198 118.6L232 95.3L266 108.6L300 106.2L334 84.0L368 80.8" fill="none" stroke="#34d399" stroke-width="4" stroke-dasharray="8 5"/><path d="M62 211.4L96 177.6L130 160.7L164 148.2L198 129.6L232 96.8L266 96.3L300 42.6L334 84.0L368 80.8" fill="none" stroke="#fb8b8b" stroke-width="4"/><circle cx="62" cy="211.4" r="4.5" fill="#fb8b8b"/><circle cx="96" cy="177.6" r="4.5" fill="#fb8b8b"/><circle cx="130" cy="160.7" r="4.5" fill="#fb8b8b"/><circle cx="164" cy="148.2" r="4.5" fill="#fb8b8b"/><circle cx="198" cy="129.6" r="4.5" fill="#fb8b8b"/><circle cx="232" cy="96.8" r="4.5" fill="#fb8b8b"/><circle cx="266" cy="96.3" r="4.5" fill="#fb8b8b"/><circle cx="300" cy="42.6" r="4.5" fill="#fb8b8b"/><circle cx="334" cy="84.0" r="4.5" fill="#fb8b8b"/><circle cx="368" cy="80.8" r="4.5" fill="#fb8b8b"/><text x="292" y="40.55199999999999" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">23.826</text><text x="84" y="64" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">publicado</text><text x="258" y="150" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">nossa divisão</text><text x="214" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">reais por aluno equivalente, sem corrigir</text></svg>
```

## O custo caiu, e o que mais caiu?
O mesmo relatório informa que, de 2009 a 2017, os alunos equivalentes cresceram 89% e o custo corrente, já descontada a inflação, 68% [@mec2019, p. 4]. Divida: $1{,}68/1{,}89 = 0{,}89$. O custo real por aluno equivalente **caiu 11%**. Pelo teorema da queda gratuita, uma parte fixa de 23% explicaria a queda inteira, sem nenhuma eficiência nova: $0{,}23 \times 0{,}89/1{,}89 = 11\%$.

Antes de repetir esses 11%, confira a origem. Na tabela do próprio relatório, a **média por instituição** passa de 17.834 para 26.020 alunos equivalentes no mesmo período, e isso é 46%, não 89% [@mec2019, p. 8]. Os 89% podem ser o total da rede, que ganhou universidades nesses anos, ou podem vir de outra base. O texto não diz. Use a conta acima como exercício sobre os números declarados, e não como medida do que aconteceu.

Olhe outra página. A taxa de sucesso na graduação foi de 57% para 44% entre 2009 e 2018 [@mec2019, p. 20]. O texto do ministério lembra que a rede se expandiu depressa e cita ingresso em massa e mobilidade de alunos entre as causas do recuo [@mec2019, p. 5].

Nada aqui autoriza a frase "ficou mais barato porque piorou". São médias, em anos de expansão, e a taxa de sucesso de uma rede com muitos cursos novos cai pelo mesmo motivo aritmético do curso da tabela. O que se pode dizer é mais simples: **custo unitário sozinho não distingue eficiência de perda.** As duas colunas precisam estar na mesma página.

## Quando o denominador é escrito por quem é medido
Em hospitais, a unidade de produto foi inventada para resolver o problema da marmita diferente. Cada internação entra em um grupo de diagnósticos parecidos, e cada grupo tem um peso conforme o custo típico. A ideia é comparar hospitais que atendem casos diferentes.

Em 1988, uma mudança de regra alterou de repente o pagamento de grupos que somavam 43% das internações do programa público de idosos dos Estados Unidos. Leemore Dafny usou a mudança como experimento. Os hospitais não internaram mais gente nos grupos que passaram a pagar melhor, e quase não mudaram o tratamento. Mudaram a **classificação**: registraram os mesmos pacientes em grupos mais caros, e receberam de 330 a 425 milhões de dólares a mais por ano [@dafny2003, p. 1].

O peso também erra sem que ninguém trapaceie. Thorpe, Cretin e Keeler testaram os pesos daquele sistema e trataram de uma compressão conhecida: casos caros recebiam peso baixo demais, e casos baratos, alto demais [@thorpe1988, p. 1]. Uma das causas possíveis é contábil. O custo de enfermagem era suposto igual para todos por dia de internação, e pacientes graves pedem mais.

Traduza para a escola. Se você der peso 3 à aula ao vivo porque "custa umas três vezes mais", duas coisas podem acontecer. O peso está errado, e uma das equipes parece cara para sempre. Ou o peso está certo, e alguém começa a chamar de "ao vivo" a aula gravada com um chat aberto.

## Seis processos viram um, e a produtividade despenca 86%
O Reino Unido juntou seis benefícios sociais em um só. Onde havia seis pastas por família, passou a haver uma. A intenção era acabar com trabalho repetido.

O instituto de estatística media o produto dessa administração pelo **número de pastas**. A revisão de 2025 fez a conta do absurdo: se todas custassem o mesmo e os insumos ficassem parados, a medida apontaria uma queda de produtividade de até 86%. Por esse motivo, o instituto desligou o indicador em 2018, para não publicar um retrato enganoso, e voltou à convenção de supor que o produto vale o que custa [@ons2025, p. 44].

Isso acontece toda semana em engenharia. A tela inicial do aplicativo fazia seis chamadas ao servidor. A equipe junta tudo em uma. A conta cai 30%, o aplicativo fica mais rápido, e o **custo por chamada quadruplica**: $0{,}70 \div (1/6) = 4{,}2$. Quem acompanha o indicador vê um desastre no melhor trabalho do trimestre.

A defesa é escolher como unidade algo que a equipe *não redesenha* enquanto melhora o sistema. Chamada, consulta, mensagem e pasta são peças do desenho. Aula concluída e família atendida existem do lado de fora. Quando for preciso usar uma peça interna, anote no diário a data em que o desenho mudou e não compare através dela.

## Dois hospitais, o mesmo procedimento
A dissertação de Flávia Colares, na UFMG, mostra o custo unitário bem feito e o que ele permite perguntar. Ela mediu o custo de um procedimento endoscópico em dois hospitais públicos de Belo Horizonte pelo método do tempo: cada recurso ganha um custo por minuto de capacidade prática, 20% abaixo da teórica, e cada etapa consome minutos lidos nos prontuários.

O hospital A gastava 4.994 reais por procedimento, e o B, 4.582. São 9% de diferença. O estudo não para nesse número. No A, o procedimento levava em média 275 minutos, contra 201 no B. E o B fazia o dobro por ano, cerca de 149 contra 74 [@colares2022, p. 63].

Volte à fila de explicações. O B é mais eficiente porque faz mais, ou faz mais porque é referência para casos mais diretos? O A é hospital de ensino: parte dos minutos a mais pode estar formando gente. Com o valor por minuto aberto, a conversa é sobre as etapas. Com um número só, seria sobre qual hospital fechar.

O trabalho registra também o custo de medir: prontuários em papel, sistemas que não conversam, recursos sem registro de tempo. Na nossa leitura, medir por minuto cada procedimento de um hospital não é viável. Medir bem dois, uma vez, ensina mais do que uma média anual de todos.

## Uma régua para competir e outra para comprar
A comunidade de bancos de dados convive há décadas com a pergunta "e se o fornecedor construir uma máquina para ganhar o teste?". A solução dela merece ser copiada.

Os testes de ordenação que descendem do artigo de 1985 têm **duas categorias**. Uma é para sistemas comerciais, que qualquer pessoa pode comprar e usar para outras coisas. A outra é para sistemas feitos sob medida para o teste [@gray2005, p. 2]. As duas publicam resultados. Ninguém finge que são a mesma coisa.

Há até uma medida que inverte a fração: em vez de "quanto custa ordenar um milhão de registros", pergunta "quanto se ordena com um centavo" [@gray2005, p. 2]. As duas dizem o mesmo em teoria. Na prática, a segunda impede que a máquina de nove milhões de dólares ganhe por força bruta.

Leve as duas ideias para dentro de casa. Quando uma equipe mostrar um custo unitário recorde, pergunte em que categoria ele foi obtido: em operação normal, com monitoramento, cópia de segurança e feriado, ou em uma demonstração. E experimente inverter a fração com a direção: "com mil reais, atendemos quantas aulas?" Muita gente que não reage a 0,176 entende na hora 5.700 aulas.

## O preço da unidade despenca, e a conta sobe
Modelos de linguagem oferecem o caso mais recente de uma confusão antiga. Pesquisadores do MIT reuniram preços e notas em testes padronizados. Para um **mesmo nível** de desempenho, o preço caiu de 5 a 10 vezes por ano. No mesmo período, o custo de rodar os modelos **de ponta** subiu de 3 a 18 vezes por ano, porque eles são maiores e gastam mais palavras raciocinando [@gundlach2026, p. 1]. É um trabalho ainda sem publicação em revista.

As duas frases são verdadeiras ao mesmo tempo. A unidade "pergunta respondida com a qualidade de 2024" barateou. A unidade "pergunta respondida com o melhor modelo disponível" encareceu. Uma diretora que ouve "IA cai dez vezes por ano" e vê a conta triplicar não está diante de um erro. O time subiu de degrau, e a unidade mudou sem mudar de nome.

Por isso o acordo da unidade precisa dizer a **qualidade mínima**, em um teste que se possa repetir. "Custo por dúvida resolvida, com ao menos 90% de aprovação em uma amostra de 200 conferida por professoras." Sem isso, a troca de modelo vira queda ou alta de custo, conforme quem conta.

Quando a unidade barateia, também se usa mais. Se cada dúvida custa um décimo e os alunos perguntam vinte vezes mais, a conta dobra. O custo unitário informa se o serviço ficou mais eficiente. Ele não promete nada sobre o total.

## O carbono copiou a fração e acrescentou duas travas
A especificação de intensidade de carbono de programas, que virou norma internacional, tem a mesma forma desta aula: emissão total dividida por uma unidade funcional [@sci]. Quem a escreveu conhecia as trapaças e pôs duas travas que o custo unitário costuma não ter.

**A comparação exige método idêntico.** Para dizer que uma ação reduziu a intensidade, a linha de base precisa ser calculada com as mesmas medidas, premissas, modelos e unidade, tirando só a ação. É a resposta ao caso das universidades.

**Compensar não conta.** Comprar crédito de carbono não melhora a nota. Só melhora quem emite menos por unidade. No custo, o equivalente seria proibir que um crédito promocional ou uma despesa empurrada para outra área apareça como melhoria.

A norma também manda contar a energia do que foi *reservado*, e não só do que foi usado, o que inclui a capacidade parada. Se a sua organização já calcula custo por aula concluída, o carbono por aula concluída usa o mesmo denominador, e as duas curvas juntas mostram quando economizar dinheiro e economizar energia deixam de andar lado a lado.

## Por que o custo unitário cai com o tempo
Uma equipe apresenta três anos de queda e diz "aprendemos". Pode ser. Nagy e colegas compararam seis leis que tentam prever custo unitário, com dados de 62 tecnologias. A que supõe aprendizado, em que o custo cai conforme a produção *acumulada*, previu melhor. A que supõe apenas a passagem do tempo ficou quase empatada. O motivo é que a produção costuma crescer de forma exponencial, e aí as duas explicações desenham a mesma curva [@nagy2012, p. 1].

A consequência é desconfortável. Se nem 62 séries longas separam bem aprendizado de tempo, os seus doze meses não separam. Some a isso o fornecedor que baixa o preço e o volume que dilui o fixo. Antes de creditar a queda à equipe, passe por esta fila:

| Explicação | Como testar |
|---|---|
| volume | subtraia a queda gratuita |
| mistura | refaça com a mistura antiga |
| preço do fornecedor | refaça com a tabela antiga |
| numerador que saiu | leia o diário do numerador |
| unidade que mudou | compare a definição escrita |
| qualidade que caiu | leia o degrau de cima |
| melhoria feita por alguém | o que sobrar, com data e nome da mudança |

A última linha recebe o resto, e não o começo. A ordem importa: quem começa por ela sempre encontra uma boa história.

## Quem perde quando a unidade vira meta
**Quem custa mais para atender.** O aluno com deficiência auditiva precisa de intérprete e de legenda conferida. Em uma meta por aula, ele piora o indicador da turma. Se a unidade vai virar meta, tire esses custos da média e proteja-os em linha própria, com o nome do direito que garantem.

**Quem faz o trabalho que a unidade não conta.** A professora que liga para o aluno que sumiu não produz "aula concluída" naquela hora. Em um hospital, a conversa com a família não tem código.

**Quem recebe o custo expulso.** O assistente automático que responde rápido e mal reduz o custo por dúvida da escola e aumenta o tempo de quem perguntou três vezes. Esse tempo é de outra pessoa, e por isso não está na conta.

**Quem é pequeno.** Comparar o custo unitário de uma turma de 30 com o de uma de 3.000 mede tamanho. A tabela do SUS mostra o problema de outro lado: em hospitais públicos de Belo Horizonte, uma dissertação estimou em 4.788 reais o custo médio de um procedimento endoscópico pelo qual a tabela, já reajustada, pagava 2.024 pela internação inteira [@colares2022, p. 8, 66]. Um valor único por unidade, abaixo do custo, empurra o prejuízo para quem não pode recusar o paciente.

## O que a evidência sustenta hoje
| Afirmação | O que existe | Confiança |
|---|---|---|
| a maioria das empresas forma preço pela média | levantamento com 14 mil empresas europeias | alta |
| despesas administrativas descem menos do que sobem | estudos grandes nos Estados Unidos e no Brasil | alta para despesas administrativas |
| pagar por unidade muda a classificação da unidade | mudança de regra em hospitais | alta naquele caso |
| o modo de agregar muda a conclusão | aritmética, e a série das universidades | alta |
| acompanhar custo unitário melhora decisões em nuvem | recomendação de quem pratica; não encontramos comparação nesta busca | nenhuma medida |

# agora
## A ficha da unidade
Uma página, assinada por Dados e por Finanças. O exemplo é da Pororoca.

| Campo | Preenchido |
|---|---|
| unidade | aula concluída: 80% do vídeo assistido, ou presença ao vivo por 20 minutos |
| o que não conta | aula de cortesia, aula repetida pela mesma pessoa no mesmo dia |
| qualidade mínima | nota média da aula acima de 3,5 no mês |
| custo que entra | nuvem, assinaturas de vídeo e de assistente, compromisso espalhado no prazo |
| custo ao lado | pessoas do suporte, em linha própria |
| parte fixa e até onde vale | 6.000, até 90 mil aulas |
| custo da próxima | 80 por mil |
| como se agrega | total dividido por total; a tabela por tipo acompanha |
| margem de erro | 8 por mil, para mais ou para menos |
| trapaça mais barata, e trava | dividir aulas; aula tem de 20 a 60 minutos |
| decisão que ela serve | preço de contratos novos e revisão trimestral da arquitetura |
| diário de mudanças | junho: assistente saiu da nuvem, 300 por mês em outra conta |
| quando rever | se a parte fixa passar de dois terços, ou a mistura mudar mais de 10% |

O diário e a forma de agregar são os dois campos que as pessoas pulam. São os que faltavam no gráfico das universidades.

## Ler o número em cinco minutos, sempre na mesma ordem
Uma ordem fixa impede que a história mais agradável chegue primeiro.

1. **A definição mudou?** Olhe a ficha e o diário.
2. **A diferença passa da margem de erro?** Se não passa, pare aqui.
3. **Quanto era queda gratuita?** Use a parte fixa e o crescimento.
4. **A mistura mudou?** Refaça com a mistura do mês anterior.
5. **O degrau de cima acompanhou?** Conclusão, aprendizado, satisfação.
6. **O que sobrou, e quem fez o quê?** Só agora procure a causa.

Na Pororoca, junho para na terceira pergunta. A reunião inteira teria cabido em um parágrafo: "o custo por mil caiu 24. Os 24 vêm do volume. O custo da próxima aula segue em 80. Faltam 27 mil aulas para o próximo degrau".

## Um painel de uma linha
Se a direção aceita uma linha por mês, mande esta:

| Mês | Conta | Aulas, em mil | Médio por mil | Próximo por mil | Folga até o degrau | Alunos que terminam o módulo |
|---|---|---|---|---|---|---|
| maio | 10.000 | 50 | 200 | 80 | 40 mil | 71% |
| junho | 11.000 | 62,5 | 176 | 80 | 27,5 mil | 70% |

Sete colunas, e cada uma impede um erro de leitura das outras. O médio sem o próximo engana o comercial. Os dois sem a folga escondem o degrau. E os três sem a última coluna não dizem se a escola ensina.

## A conversa que fecha a definição
Trecho inventado, com o truque ao lado.

**Sandra:** "Para mim, aula é o que gerou receita." *(cada área começa pelo que registra)*
**Levi:** "Para mim, é o que terminou. Tenho 1.300 a mais no seu número."
**Sandra:** "São as cortesias. Elas geram custo."
**Joana:** "Geram. E não geram decisão de preço." *(volta à pergunta: para que serve?)*
**Sandra:** "Então o custo delas fica onde?"
**Levi:** "No total, em uma linha chamada cortesia. Não some, e não entra na conta por aula." *(nada desaparece do numerador sem endereço)*
**Joana:** "E se a cortesia crescer?"
**Levi:** "A linha cresce, e você vai ver antes de mim."

O acordo levou dez minutos porque ninguém discutiu qual definição é a verdadeira. Discutiram qual serve à decisão, e deram endereço ao que ficou de fora.

## Quatro semanas até a primeira unidade
Uma pessoa de dados e uma de finanças, com duas horas por semana cada uma.

**Semana 1: a decisão.** Escreva a decisão que está parada por falta desse número. Se não houver nenhuma, pare aqui e volte quando houver. Liste três unidades candidatas e passe cada uma pelos quatro testes.

**Semana 2: a contagem.** As duas pessoas contam o mesmo mês, separadas. Comparem. A diferença mostra o que a definição esqueceu. Reescrevam até a diferença ficar abaixo de 1%.

**Semana 3: o custo.** Classifiquem as dez maiores linhas da fatura em fixo, por unidade e comum. O que sobrar vai para uma linha chamada "não classificado", com o valor à vista. Perguntem a quem mantém o sistema onde fica o próximo degrau.

**Semana 4: o teste.** Refaçam a conta para os seis meses anteriores. Se o número contar uma história que ninguém na equipe reconhece, o erro está na conta com mais frequência do que na memória das pessoas. Mostrem a três pessoas que decidirão com ele, e perguntem o que fariam se fosse 20% maior. Se a resposta das três for "nada", a unidade não serve.

No fim do mês existe uma página, seis pontos em um gráfico e uma lista do que ainda não se sabe. Isso é suficiente para começar. Um painel automático antes da semana 4 congela a definição errada.

## Quando não usar
**Quando quase tudo é fixo.** Acima de dois terços de parte fixa, o custo médio mede volume. Acompanhe o total, a capacidade parada e a data do próximo contrato.

**Quando o volume é pequeno.** Com 40 atendimentos por mês, um caso difícil muda o número em 10%. Conte os casos e leia cada um.

**Quando o serviço é um direito.** Atendimento de urgência, acessibilidade, canal de denúncia. Mostre o custo e a qualidade, e não faça da média uma meta.

**Quando a decisão já foi tomada por outro motivo.** Se a lei obriga a guardar o registro por cinco anos, o custo por registro serve para escolher *como* guardar, e não *se*.

## Exercícios, do básico à qualificação
::: exercicio 1. Em que degrau está?
Classifique em recurso, operação, entrega ou resultado, e diga a trapaça mais barata. (a) Custo por gigabyte guardado. (b) Custo por boleto pago. (c) Custo por consulta marcada no posto de saúde. (d) Custo por paciente com pressão controlada há seis meses.
:::
::: solucao
(a) Recurso. Trapaça: guardar mais coisa barata, para baixar a média.
(b) Entrega. Trapaça: parcelar, para gerar mais boletos.
(c) Operação, porque marcada não é realizada. Trapaça: marcar sem confirmar, e contar as faltas como produção.
(d) Resultado. Trapaça: escolher pacientes que já estavam controlados.
Nos quatro casos, a trapaça some se o degrau de cima estiver ao lado.
:::

::: exercicio 2. Quanto foi mérito?
Um serviço custava 80.000 por mês, 70% fixos, com 400 mil pedidos. Agora custa 82.000, com 500 mil pedidos. O custo unitário caiu quanto? Quanto era gratuito? O que sobra para explicar?
:::
::: solucao
De 0,200 para 0,164: queda de 18%.
Gratuito: $0{,}70 \times 0{,}25/1{,}25 = 14\%$. O custo esperado era 0,172, ou 86.000 no mês.
Sobram 4.000 por mês, 4 pontos de queda, para explicar. Antes de atribuir à equipe, confira o diário do numerador, a mistura e a tabela de preços.
:::

::: exercicio 3. As duas médias
Quatro equipes: custos de 900, 800, 600 e 200, com 30, 20, 10 e 2 mil pedidos. Calcule a razão total e a média simples dos custos unitários. Confira a diferença com o teorema da covariância.
:::
::: solucao
Unitários: 30, 40, 60 e 100. Média simples: 57,5. Razão total: $2.500/62 = 40{,}3$.
Quantidade média: 15,5. A média dos produtos $q_i r_i$ é $2.500/4 = 625$. A covariância é $625 - 15{,}5 \times 57{,}5 = -266{,}25$. Dividida por 15,5, dá $-17{,}2$. E $57{,}5 - 40{,}3 = 17{,}2$, com o sinal trocado, como manda o teorema.
:::

::: exercicio 4. O contrato na beira do degrau
Uma empresa tem 12.000 fixos até 200 mil unidades, 30 por mil, e mais 5.000 por mês acima disso. Hoje faz 185 mil. Um cliente quer 25 mil unidades a 90 por mil. Aceita? E se ele aceitar 15 mil?
:::
::: solucao
Com 25 mil, o total vai a 210 mil e passa o degrau. Receita: $25 \times 90 = 2.250$. Custo novo: $25 \times 30 + 5.000 = 5.750$. Perda de 3.500.
Com 15 mil, chega a 200 mil, no limite. Receita de 1.350, custo de 450, ganho de 900. A empresa fica sem folga nenhuma, e esse risco precisa de preço.
Uma terceira resposta: aceitar os 25 mil se o próprio crescimento já for passar o degrau em poucos meses. Nesse caso, os 5.000 viriam de qualquer jeito.
:::

::: exercicio 5. Prova de qualificação: a rede de laboratórios Jatobá
Dados fictícios, com contradições de propósito. O custo de tecnologia por exame caiu de 2,00 para 1,70 em um ano, e a diretoria quer premiar a equipe e fixar a meta de 1,45. A conta foi de 400 para 425 mil por mês. Os exames foram de 200 para 250 mil. A parte fixa era de 65% no início. No meio do ano, o arquivo de imagens passou para um fornecedor contratado pela área médica, por 22 mil por mês. Os exames de imagem, que custam oito vezes mais do que os de sangue, caíram de 10% para 8% do total. A taxa de exames repetidos por falha subiu de 1,5% para 2,4%, e exame repetido conta como exame. Escreva a recomendação sobre o prêmio e a meta.
:::
::: solucao
**Queda observada.** 15%.

**Queda gratuita.** $0{,}65 \times 0{,}25/1{,}25 = 13\%$. O esperado era 1,74 por exame, ou 435 mil.

**O que saiu do numerador.** Somando os 22 mil do arquivo, a conta é de 447 mil, ou 1,788 por exame. Está **acima** do esperado de 1,74. O mérito desapareceu e virou um excesso de 12 mil por mês.

**A mistura.** Com peso 8 para imagem, o exame médio equivalia a $0{,}10 \times 8 + 0{,}90 = 1{,}70$ exame de sangue, e agora a $0{,}08 \times 8 + 0{,}92 = 1{,}56$. A mistura ficou 8% mais leve. Isso deveria ter baixado ainda mais a parte variável. O peso 8 precisa ser conferido antes de usar esse número contra alguém.

**O denominador.** De 250 mil, 2,4% são repetidos: 6 mil. Exames úteis: 244 mil. No início, 197 mil. Por exame útil, de 2,03 para 1,83, com o arquivo dentro.

**Resposta defensável A: sem prêmio por custo, sem a meta de 1,45.** O número caiu pelo volume e porque uma despesa mudou de endereço. A meta de 1,45 exigiria cortar a parte variável ou crescer muito, e premiaria mais mudanças de endereço. Proponha a ficha da unidade, com exame útil, custo do arquivo e tabela por tipo.
**Resposta defensável B: reconhecer outra coisa.** A equipe atendeu 25% mais exames sem aumentar a estrutura. É um resultado operacional verdadeiro e pode ser celebrado com esse nome. A repetição por falha vira a prioridade do trimestre, porque atinge pacientes.

| Critério | Pontos |
|---|---|
| calcula a queda gratuita e a compara com a observada | 2 |
| devolve os 22 mil ao numerador | 2 |
| tira os repetidos do denominador | 2 |
| trata a mistura e diz o limite do peso 8 | 1 |
| recusa a meta explicando o comportamento que ela criaria | 1 |
| nota que a repetição atinge pacientes, além do custo | 1 |
| oferece à diretoria algo verdadeiro para dizer à equipe | 1 |

Perde pontos quem conclui que a equipe trabalhou mal. Os dados não mostram isso.
:::

## Um projeto de pesquisa viável
**Pergunta.** Equipes que recebem o custo unitário já separado em volume, mistura e resto tomam decisões melhores do que as que recebem um número só?

**Método.** Um experimento de laboratório. Participantes recebem seis casos com resposta conhecida: aceitar um contrato, premiar uma equipe, trocar de fornecedor. Metade vê o custo médio. Metade vê a decomposição. O sorteio é por pessoa.

**Medidas.** A proporção de decisões certas, o tempo gasto e a confiança declarada. A terceira importa: um número único pode dar mais certeza e menos acerto.

**Amostra.** Suponha 45% de acerto com o número único, e que valha a pena detectar 60%. Com 80% de chance de enxergar a diferença e 5% de erro, a conta usual pede cerca de 173 pessoas por grupo, se cada uma respondesse a um caso. Com seis casos por pessoa são necessárias menos, e quanto menos depende de quanto as respostas da mesma pessoa se parecem.

**Ameaças.** Caso de papel não tem pressão nem política. Estudantes não são gestores. Repita com profissionais e compare.

**O que se aprende em qualquer caso.** Se a decomposição não ajudar, metade desta aula deveria virar um alerta automático em vez de uma tabela.

# lembrar
## O debate: uma unidade para todos, ou uma para cada decisão?
::: debate A favor de uma só
Uma organização precisa de uma linguagem comum. Com cinco unidades, cada área cita a que lhe convém, e a reunião volta ao começo. Um número imperfeito e estável vale mais do que cinco corretos.
:::

::: debate A favor de várias
Nenhuma fração serve a perguntas diferentes. A média recusa bons contratos, a marginal esconde quem paga o prédio, e a de resultado chega tarde. Quem escolhe uma só escolhe também que decisões vai errar.
:::

A posição desta aula: **uma definição do acontecimento, várias contas sobre ele.** "Aula concluída" é uma só, escrita e assinada. O custo médio, o da próxima, o por tipo e o com pessoas são quatro leituras do mesmo denominador. A briga por definição acaba, e a escolha da conta passa a depender da pergunta.

O próprio texto da FinOps Foundation alerta para os dois riscos, o da métrica única para governar tudo e o de um punhado de métricas em conflito, e entrega à equipe central a guarda do repositório de medidas [@fofunit].

::: debate O trabalho das pessoas entra na conta?
**Entra.** Sem ele, a escola troca um servidor de 200 por oito horas mensais de alguém e comemora. O texto da FinOps Foundation põe o trabalho no nível mais avançado da medida [@fofunit], e o custo por acerto de um modelo de linguagem só faz sentido ao lado do custo da pessoa que faria o mesmo.
**Fica fora.** Gente não varia com a próxima aula. Somar salário à média esconde o que a engenharia consegue mudar e convida a tratar cada hora de uma pessoa como desperdício.
:::

Nossa resposta é a linha ao lado. O trabalho aparece na mesma página, em horas, sem ser derretido na fração. Assim a troca do servidor por oito horas fica visível, e ninguém descobre pelo custo unitário que o próprio emprego virou uma casa decimal.

## O que ainda não se sabe
::: aberto Quanto do custo de nuvem é fixo, de verdade?
**Por que está aberto.** Quase tudo nesta aula depende da parte fixa. Um estudo de 2025 sobre funções sob demanda mostra que até ali a cobrança se afasta do uso: os recursos cobrados chegam a 4,35 vezes o consumo real [@lin2025, p. 1]. Não encontramos nesta busca uma medida da parte fixa em empresas inteiras.
**Como investigar.** Faturas diárias de dezenas de empresas, com o volume de negócio do dia, separando subida e descida, como nos estudos de despesas administrativas.
**Ameaça.** O volume e a arquitetura mudam juntos. Um mês de crescimento é também um mês de obras.
**O que mudaria a conclusão.** Se a parte fixa for pequena na maioria, a média e a marginal se aproximam, e metade dos cuidados daqui perde importância.
:::

::: aberto Como pôr qualidade no denominador de uma resposta de IA?
**Por que está aberto.** O custo por acerto exige saber o que é um acerto. Em testes padronizados há gabarito [@erol2026]. Em uma dúvida de aluno, não há.
**Como investigar.** Amostras conferidas por duas pessoas, com a taxa de concordância publicada ao lado do custo.
**Ameaça.** Conferir custa. A amostra encolhe justamente quando o volume cresce.
:::

::: aberto Trocar o modo de agregar é comum em indicadores públicos?
**Por que está aberto.** A conferência desta aula encontrou uma série em que o número publicado passa a coincidir com outra conta a partir de um ano. É um caso, e a explicação é inferência nossa.
**Como investigar.** Refazer a divisão em relatórios que publicam numerador, denominador e razão, em vários países, e escrever às equipes responsáveis.
**Ameaça.** Muitos relatórios não publicam as três colunas, e o erro fica invisível exatamente nesses.
:::

## Cinco perguntas para a próxima segunda-feira
1. O custo unitário que mostramos é médio ou é o da próxima unidade? Quem decide com ele sabe disso?
2. Que queda teríamos tido sem fazer nada?
3. O que saiu do numerador nos últimos doze meses, e quem paga agora?
4. A quantas unidades estamos do próximo degrau?
5. Qual é a trapaça mais barata, e o que a denunciaria?

## Quatro ideias para levar
**A unidade é um acordo.** O que se conta, o que se soma, em que janela e para que decisão. Escrito e assinado.

**Desconte a queda gratuita.** Parte fixa vezes crescimento sobre um mais crescimento. O que sobra é conversa.

**Médio para julgar o conjunto, próximo para decidir o próximo.** E sempre com a distância até o degrau.

**O degrau de cima vai junto.** Custo por unidade que cai enquanto o resultado cai não é economia.
