# ideia
## O VPL é um preço de comparação, não uma previsão de lucro
A conta curta diz como fazer. Falta dizer o que o número significa, porque é aí que as discussões se perdem.

::: definicao Valor presente líquido
Um projeto entrega os fluxos esperados $F_0, F_1, \dots, F_n$, com data. Seja $r$ o retorno que os donos do dinheiro conseguiriam, no mesmo período, em outra aplicação de **risco igual**. O valor presente líquido é
$$ \mathrm{VPL}(r) = \sum_{t=0}^{n} \frac{F_t}{(1+r)^t} $$
A taxa $r$ se chama custo de oportunidade do capital.
:::

A frase importante é "de risco igual". O VPL compara duas maneiras de obter os mesmos recebimentos. Uma é fazer o projeto, pagando $F_0$. A outra é comprar no mercado uma carteira que entregue os mesmos valores nas mesmas datas, com o mesmo risco. O preço dessa carteira é a soma dos recebimentos descontados. Se o projeto custa menos do que ela, sobra um valor, e essa sobra é o VPL. Carlo Alberto Magni e John Martin usam esse argumento para mostrar que aceitar ou recusar depende só da diferença entre o custo do projeto e o preço da carteira equivalente, e não do que se fará depois com o dinheiro recebido [@magnimartin2017, p. 2].

Daí saem três consequências que a planilha não escreve.

**O VPL tem unidade.** São reais de hoje. Por isso VPLs de projetos independentes se somam, o que não vale para percentuais.

**VPL zero é um bom resultado.** Quem financiou recebeu tudo o que exigia. Em um mercado com muita concorrência, projetos comuns deveriam ficar perto disso. Um VPL enorme pede uma explicação: o que você tem que os outros não têm? Se a resposta não existe, o erro costuma estar nos fluxos.

**Os fluxos são valores esperados, e não metas.** A média ponderada dos cenários, com os ruins dentro. Descontar a meta do time comercial com a taxa correta dá um número errado com aparência de certo.

## Antes da empresa, a conta serviu a florestas, minas e rendas vitalícias
O desconto não nasceu em uma escola de negócios. A socióloga Liliana Doganova reconstitui um caminho mais longo. Mercadores italianos do século XIV davam abatimento a quem pagasse antes do prazo. No século XVII, calculava-se o valor presente de rendas vitalícias. Só no século XIX a ideia passou a avaliar coisas que não eram dinheiro: minas de carvão no norte da Inglaterra, ferrovias americanas e florestas alemãs, com Martin Faustmann, em 1849 [@doganova2013].

Fisher deu à conta uma teoria geral no começo do século XX. As empresas demoraram mais uns cinquenta anos para adotá-la, empurradas por um livro de Joel Dean, de 1951, por consultorias e por governos interessados em mais investimento [@doganova2013].

Por que isso importa para uma equipe de tecnologia? Porque a história mostra uma escolha onde hoje se vê uma obviedade. Avaliar uma floresta pelo valor presente é olhar para ela como uma sequência de receitas de madeira. O que não vira receita some da conta, como a água, a sombra e quem mora ali. Doganova chama atenção para esse ponto de vista: o que vale, no método, é o futuro, e um futuro que pesa menos quanto mais longe está [@doganova2013]. Quando alguém disser que o VPL é neutro, vale perguntar o que ele deixou de enxergar.

## Fisher separou duas perguntas que as pessoas misturam
A regra tem um autor e uma data que explicam muito. Irving Fisher, em *The Theory of Interest*, de 1930, imagina a dona de um terreno que pode ser fazenda, floresta ou mina. A mina paga muito no começo e se esgota em dez anos. A floresta demora a render e depois paga para sempre. A fazenda paga igual todo ano [@fisher1930].

| Uso | Ano 1 | Ano 2 | Ano 3 | Ano 5 | Ano 10 | Ano 11 em diante |
|---|---|---|---|---|---|---|
| fazenda | 450 | 450 | 450 | 450 | 450 | 450 |
| floresta | 0 | 0 | 300 | 500 | 500 | 500 |
| mina | 2.000 | 1.800 | 1.600 | 1.200 | 200 | 0 |

Com juros de 5%, a mina vale mais. A 4%, ganha a floresta, por pouco. Refizemos a conta para as taxas do meio e apareceu uma terceira faixa, entre 4,2% e 4,9%, em que a melhor é a fazenda. O terreno é o mesmo nos três casos. O desenho mostra as três curvas.

```svg alt="Três curvas do valor presente do terreno, em milhares, conforme a taxa. A floresta é a mais alta até 4,2%, a fazenda entre 4,2% e 4,9% e a mina acima de 4,9%" legenda="O melhor uso do terreno muda com a taxa. Na vertical, o valor presente em milhares; na horizontal, a taxa de juros. A cor do fundo mostra quem ganha em cada faixa. A curva verde, da floresta, cai mais depressa porque recebe mais tarde. Valores recalculados com os números de Fisher."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><rect x="63.5" y="36" width="90" height="180" rx="0" fill="#173a30" stroke="none" stroke-width="2" /><rect x="153.5" y="36" width="115.5" height="180" rx="0" fill="#16283d" stroke="none" stroke-width="2" /><rect x="269" y="36" width="102" height="180" rx="0" fill="#3a3216" stroke="none" stroke-width="2" /><path d="M83.0 37.2L86.0 40.5L89.0 43.7L92.0 46.9L95.0 50.1L98.0 53.3L101.0 56.4L104.0 59.5L107.0 62.5L110.0 65.5L113.0 68.5L116.0 71.5L119.0 74.4L122.0 77.3L125.0 80.1L128.0 83.0L131.0 85.8L134.0 88.6L137.0 91.3L140.0 94.0L143.0 96.7L146.0 99.4L149.0 102.1L152.0 104.7L155.0 107.3L158.0 109.8L161.0 112.4L164.0 114.9L167.0 117.4L170.0 119.9L173.0 122.3L176.0 124.7L179.0 127.1L182.0 129.5L185.0 131.9L188.0 134.2L191.0 136.5L194.0 138.8L197.0 141.1L200.0 143.3L203.0 145.6L206.0 147.8L209.0 150.0L212.0 152.2L215.0 154.3L218.0 156.5L221.0 158.6L224.0 160.7L227.0 162.7L230.0 164.8L233.0 166.9L236.0 168.9L239.0 170.9L242.0 172.9L245.0 174.9L248.0 176.8L251.0 178.8L254.0 180.7L257.0 182.6L260.0 184.5L263.0 186.4L266.0 188.2L269.0 190.1L272.0 191.9L275.0 193.7L278.0 195.5L281.0 197.3L284.0 199.1L287.0 200.8L290.0 202.6L293.0 204.3L296.0 206.0L299.0 207.7L302.0 209.4L305.0 211.1L308.0 212.8L311.0 214.4" fill="none" stroke="#34d399" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round" /><path d="M77.0 37.7L80.0 40.7L83.0 43.7L86.0 46.7L89.0 49.6L92.0 52.6L95.0 55.4L98.0 58.3L101.0 61.1L104.0 63.9L107.0 66.7L110.0 69.4L113.0 72.1L116.0 74.8L119.0 77.4L122.0 80.0L125.0 82.6L128.0 85.2L131.0 87.8L134.0 90.3L137.0 92.8L140.0 95.2L143.0 97.7L146.0 100.1L149.0 102.5L152.0 104.9L155.0 107.2L158.0 109.6L161.0 111.9L164.0 114.1L167.0 116.4L170.0 118.6L173.0 120.9L176.0 123.1L179.0 125.3L182.0 127.4L185.0 129.6L188.0 131.7L191.0 133.8L194.0 135.9L197.0 137.9L200.0 140.0L203.0 142.0L206.0 144.0L209.0 146.0L212.0 148.0L215.0 149.9L218.0 151.9L221.0 153.8L224.0 155.7L227.0 157.6L230.0 159.5L233.0 161.3L236.0 163.1L239.0 165.0L242.0 166.8L245.0 168.6L248.0 170.4L251.0 172.1L254.0 173.9L257.0 175.6L260.0 177.3L263.0 179.0L266.0 180.7L269.0 182.4L272.0 184.1L275.0 185.7L278.0 187.4L281.0 189.0L284.0 190.6L287.0 192.2L290.0 193.8L293.0 195.4L296.0 196.9L299.0 198.5L302.0 200.0L305.0 201.6L308.0 203.1L311.0 204.6L314.0 206.1L317.0 207.5L320.0 209.0L323.0 210.5L326.0 211.9L329.0 213.4L332.0 214.8" fill="none" stroke="#6aaeff" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round" /><path d="M56.0 161.1L59.0 161.4L62.0 161.8L65.0 162.1L68.0 162.4L71.0 162.7L74.0 163.0L77.0 163.3L80.0 163.7L83.0 164.0L86.0 164.3L89.0 164.6L92.0 164.9L95.0 165.2L98.0 165.5L101.0 165.9L104.0 166.2L107.0 166.5L110.0 166.8L113.0 167.1L116.0 167.4L119.0 167.7L122.0 168.0L125.0 168.3L128.0 168.6L131.0 169.0L134.0 169.3L137.0 169.6L140.0 169.9L143.0 170.2L146.0 170.5L149.0 170.8L152.0 171.1L155.0 171.4L158.0 171.7L161.0 172.0L164.0 172.3L167.0 172.6L170.0 172.9L173.0 173.2L176.0 173.5L179.0 173.8L182.0 174.1L185.0 174.4L188.0 174.7L191.0 175.0L194.0 175.3L197.0 175.6L200.0 175.9L203.0 176.2L206.0 176.5L209.0 176.8L212.0 177.1L215.0 177.4L218.0 177.7L221.0 178.0L224.0 178.3L227.0 178.6L230.0 178.9L233.0 179.2L236.0 179.5L239.0 179.8L242.0 180.1L245.0 180.4L248.0 180.7L251.0 181.0L254.0 181.3L257.0 181.6L260.0 181.9L263.0 182.2L266.0 182.5L269.0 182.7L272.0 183.0L275.0 183.3L278.0 183.6L281.0 183.9L284.0 184.2L287.0 184.5L290.0 184.8L293.0 185.1L296.0 185.4L299.0 185.6L302.0 185.9L305.0 186.2L308.0 186.5L311.0 186.8L314.0 187.1L317.0 187.4L320.0 187.7L323.0 187.9L326.0 188.2L329.0 188.5L332.0 188.8L335.0 189.1L338.0 189.4L341.0 189.7L344.0 189.9L347.0 190.2L350.0 190.5L353.0 190.8L356.0 191.1L359.0 191.3L362.0 191.6L365.0 191.9L368.0 192.2L371.0 192.5" fill="none" stroke="#facc15" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round" /><path d="M56 36V216H372" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="131" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">4%</text><text x="206" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">4,5%</text><text x="281" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">5%</text><text x="356" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">5,5%</text><text x="214" y="258" font-size="15" fill="#a9b7c6" text-anchor="middle">taxa de juros</text><text x="108.5" y="24" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">floresta</text><text x="210.5" y="24" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">fazenda</text><text x="321.5" y="24" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">mina</text><text x="50" y="194" font-size="15" fill="#a9b7c6" text-anchor="end">9</text><text x="50" y="149" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><text x="50" y="104" font-size="15" fill="#a9b7c6" text-anchor="end">11</text><text x="50" y="59" font-size="15" fill="#a9b7c6" text-anchor="end">12</text></svg>
```

Agora a parte que mudou as finanças. E se a dona da terra precisa de renda parecida todos os anos? Ela deveria escolher a fazenda, que é estável? Fisher responde que não. Ela escolhe a mina, que vale mais, e empresta o excesso dos primeiros anos para receber depois. O uso da terra se escolhe pelo valor presente; o formato da renda se ajusta depois, emprestando ou tomando emprestado [@fisher1930].

::: teorema Separação de Fisher
Suponha fluxos conhecidos e um mercado em que qualquer pessoa empresta e toma emprestado à mesma taxa $r$, sem limite e sem custo. Então o projeto de maior valor presente é o preferido por **todas** as pessoas, sejam elas pacientes ou apressadas.
:::

::: demonstracao
Chame de $V$ o valor presente de um projeto e de $c_0, \dots, c_n$ o consumo de uma pessoa ao longo do tempo. Com crédito livre à taxa $r$, ela pode financiar exatamente os planos de consumo em que
$$ \sum_{t=0}^{n} \frac{c_t}{(1+r)^t} \le V $$
Se dois projetos têm valores $V_A > V_B$, todo plano que cabe em $B$ cabe em $A$, e em $A$ ainda sobra $V_A - V_B > 0$ para consumir hoje. Qualquer pessoa que prefira mais a menos fica melhor com $A$. A preferência por gastar cedo ou tarde decide *qual* plano ela escolhe dentro do limite, e não qual limite prefere.
:::

É essa separação que permite a uma empresa com milhares de sócios decidir sem perguntar a cada um se está com pressa. E é a violação dela que explica muitas brigas. Uma empresa pequena, que paga 30% ao ano no banco e recebe 10% na aplicação, não vive no mundo do teorema. Para ela, um projeto que devolve o dinheiro cedo vale mais do que o VPL sugere, e isso não é ignorância financeira.

## A mesma palavra, taxa, com cinco donos
Quando alguém pergunta "qual é a taxa?", a resposta depende de quem pergunta. São cinco ideias diferentes, e trocar uma pela outra muda o sinal da decisão.

| Quem usa | O que a taxa representa | Onde aparece |
|---|---|---|
| finanças da empresa | retorno de uma alternativa de risco igual | escolha de projetos |
| gestão | um piso prudente, definido por experiência | corte rápido de propostas |
| regulador de infraestrutura | remuneração justa do capital em um setor | tarifas e leilões |
| governo | quanto a sociedade troca consumo de hoje por consumo futuro | políticas públicas |
| contabilidade | avaliação atual do mercado sobre tempo e risco do ativo | teste de perda de valor |

Magni defende que a segunda linha é outra coisa, e não uma versão mal feita da primeira. A taxa de corte que as empresas usam costuma ser um nível de aspiração, no sentido da racionalidade limitada: a gestora não compara com uma alternativa existente, e sim com o mínimo que considera satisfatório [@magni2007, p. 4]. A primeira linha é uma tentativa de achar o máximo; a segunda, de evitar arrependimento. As duas usam a mesma fórmula, e por isso se confundem.

A última linha tem força de norma para companhias brasileiras. O pronunciamento CPC 01, que trata de ativos que perderam valor, manda usar uma taxa **antes dos impostos**, que reflita o dinheiro no tempo e os riscos do ativo ainda não considerados nos fluxos [@cpc01, item 55]. Pegar essa taxa e aplicar a fluxos depois dos impostos, como os de um caso de negócio, é uma troca de donos.

## Vizinhos que parecem desconto e não são
**Inflação.** Descontar não é corrigir preços. Mesmo sem inflação nenhuma, o dinheiro de amanhã valeria menos do que o de hoje, porque há o que fazer com ele no meio do caminho.

**Chance de dar errado.** "O projeto pode falhar, então uso 25%" mistura duas coisas. A chance de falhar entra no fluxo esperado. A taxa cuida do risco que quem investe não consegue diluir com outros investimentos. A parte "Linha a linha" separa as duas.

**Custo de atraso.** O desconto mede o que o tempo faz com o mesmo valor. O custo de atraso, tema de [aula:atrasocusto], mede o valor que deixa de existir porque a solução chegou tarde.

**Custo total.** O VPL usa os fluxos que a equipe levantou. Se faltou a operação ou a saída do contrato, ele será preciso e errado. A lista completa é assunto de [aula:tco].

# imagine
O empréstimo à amiga acerta no essencial: para saber quanto vale a promessa dela, você olha para o que faria com o dinheiro. A resposta depende do seu banco, e não do afeto.

Ela engana em dois pontos. O primeiro é o risco. A amiga pode não pagar, e a poupança paga. Comparar as duas pela mesma taxa trata uma promessa e uma quase certeza como iguais. Para ser justa, a comparação precisaria de outro empréstimo a uma pessoa parecida.

O segundo é o tamanho da carteira. Você empresta uma vez, a uma pessoa, e o calote leva tudo. Uma empresa faz muitos projetos, e quem investe nela tem partes de muitas empresas. Os azares de uns se compensam com a sorte de outros. O risco que sobra é só o que atinge todos ao mesmo tempo, como uma recessão. Por isso a taxa de uma empresa pode ser menor do que a prudência de uma pessoa pediria.

A imagem também esconde quem escolhe a taxa e o que ela ganha com isso. No empréstimo, quem calcula e quem arrisca é a mesma pessoa. Em uma empresa, a área que pede o dinheiro prefere uma taxa baixa, e a que responde pelo caixa prefere uma alta. A conta é a mesma; os interesses, não.

# preveja
## A intuição desconta em linha reta, e a conta desconta em curva
Pergunte a uma sala quanto vale hoje um pagamento de 100 daqui a dez anos, com taxa de 10%. Muita gente faz 10 vezes 10% e conclui que ele não vale nada. Vale 38,6. Como a divisão se repete, cada ano tira 10% do que *restou*, e não do valor inicial.

| Taxa | 1 ano | 3 anos | 5 anos | 10 anos | 20 anos | 30 anos |
|---|---|---|---|---|---|---|
| 5% | 0,952 | 0,864 | 0,784 | 0,614 | 0,377 | 0,231 |
| 10% | 0,909 | 0,751 | 0,621 | 0,386 | 0,149 | 0,057 |
| 15% | 0,870 | 0,658 | 0,497 | 0,247 | 0,061 | 0,015 |

Leia a tabela na vertical. Em um ano, triplicar a taxa de 5% para 15% tira 9% do valor. Em trinta anos, tira 93%. **A taxa quase não importa em projetos curtos e decide sozinha os longos.** Isso orienta onde gastar energia: em um sistema de dois anos, discuta os fluxos; em uma ponte, discuta a taxa.

## As pessoas não descontam como a fórmula
Jonathan Cohen e colegas revisaram décadas de experimentos em que alguém escolhe entre menos dinheiro logo e mais dinheiro depois. O padrão mais repetido é a impaciência que diminui: o retorno exigido por ano cai quando o prazo aumenta [@cohen2020, p. 38]. Quem exige muito para esperar um mês exige proporcionalmente pouco para esperar o décimo ano. Uma taxa constante não descreve isso.

Antes de concluir que "as pessoas são irracionais", veja a ressalva do mesmo trabalho. Os experimentos medem escolhas sobre *pagamentos*, e o que interessa é o consumo. A pessoa pode ter dívida, conta para pagar ou desconfiança de que o pesquisador volte com o dinheiro. As escolhas são em parte guiadas por fatores que não são preferência pelo tempo [@cohen2020, p. 1].

Para uma reunião de orçamento, a consequência é prática. Duas pessoas que discordam sobre "vale esperar?" podem ter a mesma opinião sobre o projeto e pressões de caixa diferentes. Pergunte pela pressão antes de discutir a taxa.

## Quase todo mundo diz que usa; o jeito de usar é outra história
John Graham e Campbell Harvey perguntaram a 392 diretores financeiros, em 1999, que técnicas usam. O VPL aparece como usado sempre ou quase sempre por 74,9%, e a taxa interna por 75,7%. Empresas grandes usam o VPL com frequência bem maior do que as pequenas [@graham2001, p. 197]. No Brasil, duas pesquisas contam uma história parecida.

| Estudo | Quando | Quem respondeu | VPL | TIR | Payback |
|---|---|---|---|---|---|
| Graham e Harvey | 1999 | 392 empresas da América do Norte | 74,9% | 75,7% | 56,7% |
| Benetti, Terra e Decourt | 2005 | 160 empresas brasileiras, muitas sem ações na bolsa | 62,8% | 60,2% | 53,5% |
| De Souza e Lunkes | 2013 e 2014 | 51 companhias da bolsa brasileira | 64,7% | 60,8% | 70,6% |

Os números são de quem marcou "sempre ou quase sempre" [@graham2001, p. 197; @benetti2022, p. 7] ou "sempre ou muitas vezes" [@souza2016, p. 527]. Três cuidados antes de citá-los em uma apresentação:

- **Responderam poucas empresas.** Foram cerca de 9% das procuradas nas duas primeiras pesquisas [@benetti2022, p. 3] e 51 de 463 na terceira [@souza2016, p. 525]. Quem responde pode ser quem usa.
- **São declarações.** Os próprios autores avisam que não há como conferir se a prática acompanha a resposta [@graham2001, p. 197].
- **As datas são antigas.** O artigo brasileiro de 2022 analisa questionários de 2005 [@benetti2022, p. 3]. O ano da publicação engana quem não lê o método.

A pesquisa com companhias da bolsa perguntou também de onde vem a taxa. Cerca de 63% usam o custo médio ponderado de capital, 15,5% admitem usar uma taxa arbitrária e 4% usam a Selic, a taxa básica de juros do Brasil [@souza2016, p. 528]. A última resposta merece atenção, porque é uma tentação comum em um país de juros altos.

A Selic remunera quem empresta ao governo por prazo curto, quase sem risco de calote. Usá-la em um projeto de tecnologia afirma que ele é tão seguro quanto esse empréstimo. Ela serve como **piso**: um projeto arriscado que rende menos do que a Selic, na mesma base nominal, perde para não fazer nada. Passar do piso não aprova o projeto.

A mesma pesquisa mostra o que falta do outro lado. Análise de cenários é usada sempre ou muitas vezes por 69% das companhias. Simulação de Monte Carlo, que sorteia milhares de combinações, é rara: 63% usam raramente ou nunca [@souza2016, p. 528]. Discute-se bastante a taxa e pouco a dispersão dos fluxos.

Uma revisão sistemática da Universidade Federal de Santa Catarina, que partiu de 4.833 artigos encontrados e foi filtrando, combina com essa cautela. A pesquisa não é conclusiva sobre qual técnica é a mais usada. E, dos 27 trabalhos em que as técnicas foram examinadas, 15 só descreveram as escolhas, sem justificar o motivo delas [@michelon2020, p. 3-4, 9].

# rodar
## Um ponto na taxa pesa pouco; um ano de atraso pesa muito
A reunião da primeira parte variou só a taxa. Em um caso de verdade, tudo varia. A tabela muda uma coisa de cada vez, sempre a partir da proposta da Aurora com 10%.

| O que muda | Entradas, em dinheiro de hoje | Custo | VPL | Diferença |
|---|---|---|---|---|
| nada, é a proposta | 181,8 + 165,3 + 150,3 = 497,4 | 500 | −2,6 | |
| taxa de 11% | 180,2 + 162,3 + 146,2 = 488,7 | 500 | −11,3 | −8,7 |
| entradas 10% menores | 497,4 × 0,9 = 447,6 | 500 | −52,4 | −49,8 |
| custo inicial 10% maior | 497,4 | 550 | −52,6 | −50,0 |
| entradas um ano depois | 165,3 + 150,3 + 136,6 = 452,2 | 500 | −47,8 | −45,2 |

Duas contas curtas dizem o que faltaria para o VPL chegar a zero. O custo teria de ser igual às entradas: 497,4. Ou cada entrada teria de crescer na proporção que falta: 200 × 500 ÷ 497,4 = 201,1 por ano.

Compare as linhas. Um ponto a mais na taxa custa 8,7. Dez por cento a menos nas entradas custa 49,8. Um ano de atraso custa 45,2. **Nesse projeto de três anos, a equipe ganha mais discutindo adoção e prazo do que discutindo a taxa.** As duas contas curtas dizem o que falta para aprovar: 2,6 a menos no custo, ou 1,1 a mais por ano. Esse é o valor de virada, e vale mais em uma reunião do que o VPL sozinho, porque transforma "não passa" em uma pergunta que alguém consegue responder.

## Por que o efeito da taxa cresce com o prazo
Dá para prever o efeito da taxa sem recalcular tudo. O segredo é uma média de datas.

::: teorema Duração e sensibilidade à taxa
Seja $B(r) = \sum_{t=1}^{n} F_t (1+r)^{-t}$ o valor presente das entradas, todas positivas. Defina a duração como a data média de recebimento, com peso igual ao valor presente de cada parcela:
$$ D = \frac{1}{B}\sum_{t=1}^{n} t \cdot \frac{F_t}{(1+r)^t} $$
Então
$$ \frac{dB}{dr} = -\frac{D}{1+r}\,B $$
:::

::: demonstracao
Derive cada parcela em relação a $r$:
$$ \frac{d}{dr}\,F_t(1+r)^{-t} = -t\,F_t(1+r)^{-t-1} = -\frac{1}{1+r}\cdot t\,\frac{F_t}{(1+r)^t} $$
Some em $t$. A soma da direita é $D \cdot B$, pela definição de $D$. Resulta $dB/dr = -\frac{D\,B}{1+r}$.
:::

Na Aurora, as entradas valem $B = 497{,}4$ e a data média é $D = 1{,}94$ ano. Um ponto de taxa muda o valor em cerca de $1{,}94/1{,}10 \times 497{,}4 \times 0{,}01 = 8{,}8$. A tabela mostra 8,7. A pequena diferença existe porque a curva não é uma reta.

A fórmula responde a uma pergunta frequente: "a taxa subiu dois pontos, preciso refazer o estudo?". Multiplique a duração pela variação. Com duração de 2 anos, o valor das entradas cai perto de 4%. Com duração de 12 anos, cai mais de 20%. O primeiro estudo talvez resista; o segundo não.

## A média dos cenários não é o cenário médio
Se o VPL é uma soma, a esperança dele é a soma das esperanças. Então valeria trocar cada incerteza pela sua média e fazer uma conta só. Vale quando o fluxo cresce em linha reta com a incerteza. Quase nenhum sistema se comporta assim.

::: exemplo Um guichê com teto
Um serviço atende no máximo 100 pedidos por dia. A demanda pode ser 60, 100 ou 140, com chances iguais. A demanda média é 100, e a planilha feita com a média prevê 100 atendimentos. O atendimento médio de verdade é $(60 + 100 + 100)/3 = 86{,}7$. Os dias fracos doem e os dias fortes não compensam, porque há um teto.
:::

O efeito tem nome antigo, desigualdade de Jensen, e direção previsível. Onde há **teto** (capacidade, orçamento, número de pessoas para treinar), a conta com médias promete demais. Onde há **piso** ou escolha (poder parar, poder ampliar só se der certo), ela promete de menos, porque ignora o valor de reagir. O segundo caso é o território das opções, em [aula:opcoes].

A regra de trabalho: calcule o VPL em cada cenário e tire a média dos VPLs, com pesos. Nunca o contrário.

## O melhor da lista decepciona, mesmo quando todos calcularam certo
Imagine que cada área apresente um VPL honesto: às vezes acima, às vezes abaixo do verdadeiro, sem viés. A diretoria escolhe o maior. James Smith e Robert Winkler mostraram que, ainda assim, deve-se esperar que o escolhido entregue menos do que prometeu. Chamaram isso de maldição do otimizador [@smith2006].

A causa é a seleção. O maior número da lista tende a ser o de um projeto bom **e** de um erro para cima. Quem errou para baixo foi descartado. O experimento a seguir usa projetos inventados, com VPL verdadeiro em torno de 20, e dá a cada estimativa um erro sem viés.

Comece com três projetos inventados, que dá para fazer no papel. O erro é o quanto a estimativa se afastou, e os três erros somam zero.

| Projeto | VPL verdadeiro | Erro da estimativa | VPL estimado |
|---|---|---|---|
| A | 40 | −30 | 10 |
| B | 20 | +40 | 60 |
| C | 0 | −10 | −10 |

A diretoria escolhe B, porque 60 é o maior. Recebe 20. O melhor projeto era o A, que errou para baixo e foi descartado. Ninguém agiu mal.

Uma lista só poderia ser azar. Por isso, para esta aula, sorteamos vinte mil listas de cada tamanho. O VPL verdadeiro varia em torno de 20, com desvio típico de 30, e o erro tem desvio típico de 40. A tabela traz a média do projeto escolhido.

| Projetos na lista | Prometido pelo escolhido | Entregue por ele | Estimativa corrigida |
|---|---|---|---|
| 1 | 20 | 20 | 20 |
| 3 | 62 | 35 | 35 |
| 10 | 97 | 47 | 48 |
| 30 | 122 | 57 | 57 |

Com um projeto só, prometido e entregue coincidem. Com dez, a diretoria aprova 97 e recebe 47. Ninguém mentiu, ninguém errou a conta, e metade do valor prometido não existe.

A última coluna mostra a correção, que os autores tratam com métodos bayesianos [@smith2006]. Puxe cada estimativa em direção à média histórica dos projetos parecidos. O quanto se puxa depende de quanto se confia na estimativa:
$$ \text{corrigido} = m + \frac{\sigma_p^2}{\sigma_p^2 + \sigma_e^2}\,(\text{estimado} - m) $$
em que $m$ é a média dos projetos já entregues, $\sigma_p$ é o quanto os projetos diferem de verdade e $\sigma_e$ é o tamanho típico do erro de estimativa. No sorteio, $30^2/(30^2+40^2) = 900/2500 = 0{,}36$: pouco mais de um terço da empolgação sobrevive. O projeto B, estimado em 60, seria corrigido para $20 + 0{,}36 \times 40 = 34{,}4$.

```svg alt="Barras em pares. Com 1 projeto, 20 e 20. Com 3, 62 e 35. Com 10, 97 e 47. Com 30, 122 e 57" legenda="Quanto mais projetos disputam, maior a decepção com o vencedor. Amarelo é o VPL estimado do escolhido; verde, o verdadeiro, na média de 20 mil sorteios. As estimativas não têm viés: a diferença nasce da escolha."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><rect x="34" y="10" width="16" height="14" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" /><text x="56" y="23" font-size="15" fill="#e6edf3" text-anchor="start">VPL prometido</text><rect x="200" y="10" width="16" height="14" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="222" y="23" font-size="15" fill="#e6edf3" text-anchor="start">VPL entregue</text><rect x="36" y="181" width="32" height="25" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" /><rect x="72" y="181" width="32" height="25" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="52" y="175" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">20</text><text x="88" y="175" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">20</text><text x="70" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><rect x="124" y="128.5" width="32" height="77.5" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" /><rect x="160" y="162.25" width="32" height="43.75" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="140" y="122.5" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">62</text><text x="176" y="156.25" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">35</text><text x="158" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><rect x="212" y="84.75" width="32" height="121.25" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" /><rect x="248" y="147.25" width="32" height="58.75" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="228" y="78.75" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">97</text><text x="264" y="141.25" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">47</text><text x="246" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><rect x="300" y="53.5" width="32" height="152.5" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" /><rect x="336" y="134.75" width="32" height="71.25" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2" /><text x="316" y="47.5" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">122</text><text x="352" y="128.75" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">57</text><text x="334" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">30</text><path d="M24 206H384" stroke="#a9b7c6" stroke-width="2"/><text x="204" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">projetos disputando a verba</text></svg>
```

Há uma consequência de governança. **Quanto mais propostas disputam a verba, maior o desconto que o vencedor merece.** E uma condição: a correção só funciona se alguém guardou quanto os projetos antigos entregaram. Sem esse registro, $m$ e $\sigma_e$ são opiniões. A forma de montar esses cenários em um documento está em [aula:caso].

# linhas
## O fluxo certo é a diferença entre dois mundos
Antes de descontar, é preciso saber o que entra na lista. O critério cabe em uma frase: **entra só o que muda por causa da decisão.** Imagine a empresa com o projeto e a empresa sem ele, e subtraia uma da outra, ano a ano.

| Item | Entra? | Por quê |
|---|---|---|
| os 80 mil já gastos no estudo | não | foram gastos nos dois mundos |
| parte do aluguel que o rateio joga no projeto | não, se o aluguel não muda | é divisão de um custo que já existia |
| duas analistas que sairiam de outro trabalho | sim | o outro trabalho deixa de ser feito |
| vendas que o canal novo tira do canal antigo | sim, com sinal negativo | parte da receita só mudou de lugar |
| queda que aconteceria sem o projeto | sim | "sem o projeto" nem sempre é "tudo igual" |
| lucro contábil, depreciação | não diretamente | não são dinheiro; entram pelo imposto que mudam |

A quinta linha é a mais esquecida. Uma empresa cujo sistema está perdendo clientes compara o projeto com a situação de hoje e acha um ganho pequeno. A comparação certa é com o futuro *sem* o sistema novo, que é pior do que hoje. O erro contrário também existe: exagerar o desastre de não fazer para que qualquer projeto pareça bom. Por isso o mundo sem projeto precisa de números próprios e de alguém que os conteste.

A primeira linha é difícil por motivos humanos. O dinheiro já gasto não volta com nenhuma das escolhas, e continuar um projeto ruim "para não perder o investimento" perde mais. O VPL só olha para a frente. Quem quiser cobrar o passado faz isso em outra reunião.

## De onde sai a taxa que finanças entrega pronta
Na maioria das empresas grandes, a taxa é o custo médio ponderado de capital, conhecido pela sigla inglesa WACC. O nome assusta mais do que a ideia: é a média do que sócios e bancos exigem, com peso igual à parte de cada um.

$$ \mathrm{WACC} = \frac{E}{D+E}\,K_e + \frac{D}{D+E}\,K_d\,(1-T) $$

$E$ é o dinheiro dos sócios e $D$ o dos credores, a valores de mercado. $K_e$ e $K_d$ são os retornos que cada grupo exige. $T$ é a alíquota de imposto sobre o lucro. A parte estranha é o $(1-T)$. Ela tem uma razão, que uma conta de um período mostra.

::: demonstracao Por que o imposto aparece só na dívida
Um projeto vale $V = D + E$ hoje e gera $X$ daqui a um ano, já descontado o imposto que pagaria **se não tivesse dívida**. Os juros são dedutíveis: a empresa paga $T K_d D$ a menos de imposto. O dinheiro a repartir é $X + T K_d D$. Credores e sócios precisam receber
$$ D(1+K_d) + E(1+K_e) = X + T K_d D $$
Passe o último termo para a esquerda:
$$ D\bigl(1+K_d(1-T)\bigr) + E(1+K_e) = X $$
Divida e multiplique o lado esquerdo por $V$:
$$ V\left(1 + \frac{D}{V}K_d(1-T) + \frac{E}{V}K_e\right) = X \quad\Longrightarrow\quad V = \frac{X}{1+\mathrm{WACC}} $$
:::

A demonstração ensina um erro a evitar. O benefício dos juros **já está na taxa**. Se os fluxos também descontarem os juros, ou somarem a economia de imposto que eles trazem, a mesma vantagem entra duas vezes. Fluxo de projeto, com WACC, não tem linha de juros.

Um exemplo com números inventados: 40% de dívida a 12%, 60% de capital próprio a 18%, imposto de 34%. O WACC é $0{,}4 \times 0{,}66 \times 12 + 0{,}6 \times 18 = 13{,}97\%$ ao ano, em termos nominais.

## O custo do capital próprio é a parte estimada
Juros de empréstimo estão no contrato. O retorno que sócios exigem não está em lugar nenhum: ele é inferido. O método mais usado é o CAPM, que soma a uma taxa sem risco um prêmio proporcional ao beta, a medida de quanto o negócio balança junto com o mercado.

Em um país com bolsa pequena e concentrada, os dados locais ajudam pouco. O documento da Fazenda para concessões federais, de 2018, lista os motivos e adota uma versão adaptada, com o mercado dos Estados Unidos como base e o risco país somado [@stn2018, p. 8-9]:
$$ K_e = R_f + \beta\,(R_m - R'_f) + R_p $$

Vale a pena ler esse documento mesmo para quem nunca verá uma concessão, porque ele faz em público o que a maioria das empresas faz em silêncio. São dele duas lições.

**A taxa é uma estimativa com erro.** A equipe não calcula um número: sorteia 30 mil combinações dos parâmetros mais incertos e obtém uma distribuição [@stn2018, p. 30]. Depois escolhe um ponto dela. O padrão sugerido é o percentil 69, a média mais meio desvio-padrão, e não o centro [@stn2018, p. 33].

**A escolha do ponto é uma decisão sobre quem perde.** Taxa baixa demais pode deixar o leilão vazio e adiar a obra. Taxa alta demais encarece a tarifa ou reduz o que o Estado recebe. O texto diz que prefere errar para cima porque considera o primeiro custo social maior [@stn2018, p. 33]. Você pode discordar. O ponto é que a preferência está escrita, com motivo, e por isso pode ser contestada.

A discussão continua viva. Em 2026, a agência de transportes terrestres publicou uma análise para rever a taxa das rodovias. Entre as mudanças propostas estão trocar a cotação de um único dia pela mediana do ano, tratar a dependência entre os valores sorteados e ligar cada classe de risco a um ponto da distribuição, do centro até perto do percentil 80 [@antt2026, p. 3-7, 13]. Se um regulador com equipe dedicada ainda revê o método, uma planilha com "10%" sem autor merece uma pergunta.

## Uma taxa para todos aprova os projetos errados
A média da empresa serve para projetos com o risco da empresa. Usá-la em tudo cria um viés que tem direção conhecida.

::: teorema A taxa única erra nos dois sentidos
Suponha que o retorno exigido de um projeto seja $k(\beta) = R_f + \beta P$, com $P > 0$, e que a empresa use sempre $k(\bar\beta)$. Para projetos de um período com retorno esperado $\mu$:
- se $\beta > \bar\beta$, todo projeto com $k(\bar\beta) < \mu < k(\beta)$ é aceito e destrói valor;
- se $\beta < \bar\beta$, todo projeto com $k(\beta) < \mu < k(\bar\beta)$ é recusado e criaria valor.
:::

::: demonstracao
Um projeto de um período que custa 1 e devolve $1+\mu$ tem VPL verdadeiro $\frac{1+\mu}{1+k(\beta)} - 1$, positivo se e só se $\mu > k(\beta)$. A empresa calcula $\frac{1+\mu}{1+k(\bar\beta)} - 1$ e aceita se $\mu > k(\bar\beta)$. Como $P > 0$, a função $k$ cresce com $\beta$. Se $\beta > \bar\beta$, então $k(\beta) > k(\bar\beta)$, e no intervalo entre os dois a empresa aceita com VPL verdadeiro negativo. O outro caso é igual, com os sinais trocados.
:::

```svg alt="Reta inclinada do retorno exigido conforme o risco e linha horizontal da taxa única. À esquerda do cruzamento, um triângulo de bons projetos recusados; à direita, um de maus projetos aceitos" legenda="Uma taxa só acerta em um ponto e erra dos dois lados. A linha verde é o retorno que cada risco pede; a amarela tracejada, a taxa da empresa inteira. O triângulo azul guarda projetos bons que são recusados. O vermelho guarda projetos ruins que são aceitos."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><path d="M50 166L210 112L50 112Z" fill="#16283d"/><path d="M210 112L370 58L370 112Z" fill="#40202a"/><path d="M50.0 166.0L370.0 58.0" fill="none" stroke="#34d399" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round" /><path d="M50.0 112.0L370.0 112.0" fill="none" stroke="#facc15" stroke-width="3" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="8 5"/><path d="M50 30V220H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="210" cy="112" r="6" fill="#e6edf3"/><text x="58" y="104" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">taxa única</text><text x="300" y="42" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">retorno exigido</text><text x="64" y="186" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">recusados</text><text x="364" y="130" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">aceitos</text><text x="364" y="148" font-size="15" fill="#fb8b8b" text-anchor="end">e destroem valor</text><text x="64" y="204" font-size="15" fill="#6aaeff" text-anchor="start">e criariam valor</text><text x="210" y="242" font-size="15" fill="#a9b7c6" text-anchor="middle">risco do projeto (beta)</text><text x="56" y="22" font-size="15" fill="#a9b7c6" text-anchor="start">retorno esperado</text></svg>
```

Repare no que o teorema diz sobre o comportamento da empresa ao longo do tempo. As áreas arriscadas acham a taxa fácil de bater e crescem. As áreas estáveis, como infraestrutura e manutenção, parecem nunca render o bastante. Ninguém decidiu mudar o perfil da empresa, e ele muda.

Philipp Krüger, Augustin Landier e David Thesmar procuraram esse efeito em dados. Com divisões de conglomerados dos Estados Unidos, encontraram que divisões mais arriscadas do que o negócio principal investem mais do que se esperaria. Em aquisições, estimaram a perda média em 0,7% do valor de mercado da compradora, perto de 7% do valor do negócio [@kruger2015, p. 3-4]. É um estudo observacional: os autores não viram as planilhas, e outras diferenças entre divisões podem explicar parte do resultado. Eles testam várias dessas explicações, e a relação resiste.

E quantas empresas fazem isso? Diante de um projeto hipotético no exterior, 58,8% dos diretores ouvidos por Graham e Harvey disseram usar sempre ou quase sempre a taxa da empresa inteira [@graham2001, p. 205]. Entre os brasileiros, 61,6% [@benetti2022, p. 9]. A pergunta permitia marcar mais de uma opção, e metade também disse usar uma taxa ajustada ao risco do projeto.

Para tecnologia, o caso típico é aplicar a mesma taxa a trocar um servidor, que é quase uma despesa certa, e a lançar um produto novo. Duas ou três faixas de risco, definidas por finanças e publicadas antes dos projetos, resolvem a maior parte do problema.

## Uma tese inteira contra o prêmio de risco
Nem todos aceitam o prêmio. Simon Keane defendeu em Glasgow, em 1975, uma tese de doutorado que propõe algo radical: descontar qualquer projeto pelo rendimento dos títulos do governo, sem olhar o risco dele, a forma de financiamento ou a política de dividendos [@keane1975, p. iv]. O argumento é que uma pessoa com investimentos bem espalhados não teria base teórica nem empírica suficiente para exigir mais do que isso.

A maior parte da área seguiu outro caminho, e o CAPM virou padrão nas empresas e nos reguladores. Ainda assim, a tese faz uma pergunta que continua boa. Keane atribui parte da resistência das empresas ao desconto à complexidade e à subjetividade das regras de cálculo da taxa [@keane1975, p. iv]. Meio século depois, a taxa segue sendo o número mais discutido e menos verificável da planilha.

Há um uso prático nessa briga. Calcule o VPL com a taxa de finanças **e** com a taxa de um título público de prazo parecido. Se o projeto reprova nas duas, a discussão sobre risco é inútil: ele perde até para emprestar ao governo. Se passa na segunda e reprova na primeira, a decisão depende inteira do prêmio de risco, e é sobre ele que a conversa deve ser.

## Somar um prêmio à taxa supõe que o risco cresce a juros compostos
A prática comum trata risco somando pontos: 6% sem risco, 12% com risco. Parece neutro. A tabela mostra o que essa soma afirma sem avisar.

Compare o que vale hoje um recebimento de 100 daqui a um ano. Garantido, 100 ÷ 1,06 = 94,3. Incerto, 100 ÷ 1,12 = 89,3. Quem usa 12% está dizendo que os 100 incertos valem tanto quanto 100 × 1,06 ÷ 1,12 = 94,6 garantidos. Para cada ano a mais, multiplique de novo por 1,06 ÷ 1,12.

| Ano do recebimento | Peso implícito | Desconto por risco |
|---|---|---|
| 1 | 0,946 | 5,4% |
| 2 | 0,896 | 10,4% |
| 3 | 0,848 | 15,2% |
| 5 | 0,759 | 24,1% |
| 10 | 0,577 | 42,3% |
| 20 | 0,332 | 66,8% |

A segunda tabela testa a mesma ideia em um projeto com custo no fim: paga 1.000 hoje, recebe 2.300 no ano 1 e paga 1.320 no ano 2 para desmontar tudo.

| Taxa | Os 2.300, hoje | Os 1.320, hoje | VPL |
|---|---|---|---|
| 9% | 2.110,09 | 1.111,02 | −0,93 |
| 11% | 2.072,07 | 1.071,34 | 0,73 |
| 15% | 2.000,00 | 998,11 | 1,89 |

O **peso implícito** é o equivalente certo: que fração de um valor incerto você aceitaria trocar por um valor garantido na mesma data. Ele sai de igualar as duas formas de descontar:
$$ \frac{\alpha_t\,F_t}{(1+R_f)^t} = \frac{F_t}{(1+k)^t} \quad\Longrightarrow\quad \alpha_t = \left(\frac{1+R_f}{1+k}\right)^t $$

Com esses números, um recebimento do ano 1 perde 5% por causa do risco. O do ano 20 perde 67%. A taxa constante supõe que a incerteza se acumula ano após ano. Isso combina com uma receita que depende do mercado. Não combina com um sistema cujo grande risco é a implantação: passado o primeiro ano, ou ele funciona e a economia é estável, ou não funciona. Nesse caso é mais honesto pôr probabilidades nos fluxos e usar uma taxa comum.

A segunda tabela é mais estranha. O projeto de desmonte **melhora** quando a taxa sobe de 9% para 11%. William Beedles mostrou esse efeito em 1978, com um exemplo de proporções parecidas. Se o fluxo incerto é um *custo* lá na frente, aumentar a taxa "por causa do risco" encolhe o custo no papel. O projeto fica mais bonito por ser mais arriscado [@beedles1978, p. 174]. A conclusão dele é não ajustar a taxa quando há fluxos negativos no futuro [@beedles1978, p. 175].

A regra prática que sai daí: **custo futuro incerto se trata no fluxo, com um valor maior, e nunca com uma taxa maior.** Isso vale para desligar um sistema, encerrar um contrato, migrar de fornecedor e recuperar um terreno.

## O empréstimo barato vale por si, e não melhora o projeto
Um caso frequente no Brasil: um banco de fomento oferece crédito abaixo do mercado para inovação, e alguém recalcula o projeto com a taxa do empréstimo. O VPL sobe, e o projeto parece ter melhorado. O sistema é o mesmo, com os mesmos usuários e os mesmos riscos. O que apareceu foi um segundo negócio, e ele tem valor próprio.

::: exemplo Quanto vale o desconto do banco
Suponha 1.000 emprestados por quatro anos, com juros de 8% pagos todo ano e o principal no fim. A empresa pagaria 14% no mercado pelo mesmo prazo e risco. As parcelas, descontadas a 14%, valem
$$ \sum_{t=1}^{4}\frac{80}{1{,}14^t} + \frac{1.000}{1{,}14^4} = 825{,}2 $$
A empresa recebe 1.000 e assume uma dívida que vale 825,2. O empréstimo, sozinho, vale 174,8, antes dos impostos.
:::

A forma limpa de apresentar é em duas linhas: **VPL do projeto, com a taxa do risco dele, mais o valor do financiamento.** Finanças chama essa separação de valor presente ajustado.

Ela evita dois erros. Se o projeto tem VPL de −100, a soma dá 74,8, e a tentação é aprovar. Antes, pergunte se o crédito só existe para *este* projeto. Se ele puder financiar outro, os 174,8 não pertencem a este, e a recusa continua certa. E, se o crédito tem condições, como metas de contratação ou prestação de contas, o custo de cumpri-las entra na conta do empréstimo.

## Real com real, nominal com nominal
A parte "Quebre de propósito" mostra o erro. Aqui está por que os dois caminhos certos dão o mesmo número.

::: teorema As duas réguas concordam
Seja $\pi$ a inflação anual, $\rho$ a taxa real e $i$ a nominal, com $1+i = (1+\rho)(1+\pi)$. Se $f_t$ é o fluxo em reais de hoje e $F_t = f_t(1+\pi)^t$ é o mesmo fluxo em reais da época, então
$$ \sum_t \frac{F_t}{(1+i)^t} = \sum_t \frac{f_t}{(1+\rho)^t} $$
:::

::: demonstracao
Substitua: $\dfrac{F_t}{(1+i)^t} = \dfrac{f_t(1+\pi)^t}{(1+\rho)^t(1+\pi)^t} = \dfrac{f_t}{(1+\rho)^t}$. Vale para cada $t$, logo para a soma.
:::

No caso da aula, taxa real de 5% e inflação de 4% dão $1{,}05 \times 1{,}04 - 1 = 9{,}2\%$. Somar daria 9%. A diferença parece mínima e muda o VPL de 4,5 para 6,3. O guia do governo britânico diz com todas as letras para não somar as duas taxas [@greenbook2026desconto, item 3.12]. O CPC 01 exige a mesma coerência das companhias brasileiras: se a taxa inclui inflação, os fluxos são nominais; se não inclui, são reais [@cpc01, item 40].

O teorema tem uma condição escondida: todos os preços sobem com a mesma inflação. Três exceções aparecem em quase todo caso de tecnologia.

| Item | O que acontece com ele | Cuidado |
|---|---|---|
| contrato em dólar | segue o câmbio, e não a inflação local | projete o câmbio, e desconte em uma moeda só |
| salário | pode subir acima da inflação | use o crescimento próprio, mesmo em termos reais |
| dedução de depreciação | fica fixa em reais da época | desconte pela taxa **nominal** |

A última linha surpreende. O imposto que se deixa de pagar pela depreciação não é corrigido. Uma dedução que economiza 34 por ano, por três anos, vale 87,6 hoje com taxa real de 8% e inflação zero. Com inflação de 10% e a mesma taxa real, vale 73,0. A inflação corrói um benefício que a planilha em termos reais mostraria intacto. As regras de depreciação estão em [aula:depreciar]; a alíquota e a dedutibilidade do seu caso são assunto da área fiscal.

## O valor que mora depois do último ano da planilha
Um produto digital não morre no ano 5 só porque a planilha acabou. É comum somar um **valor terminal**, que resume tudo o que vem depois. A fórmula mais usada supõe crescimento constante.

::: teorema Perpetuidade com crescimento
Se o primeiro fluxo é $F$, daqui a um ano, e cada um cresce $g$ ao ano, com $g < r$, então
$$ V = \sum_{t=1}^{\infty} \frac{F(1+g)^{t-1}}{(1+r)^t} = \frac{F}{r-g} $$
:::

::: demonstracao
É uma série geométrica com primeiro termo $\frac{F}{1+r}$ e razão $q = \frac{1+g}{1+r}$. Como $g<r$, temos $0<q<1$ e a soma é
$$ \frac{F/(1+r)}{1-q} = \frac{F/(1+r)}{(r-g)/(1+r)} = \frac{F}{r-g} $$
Se $g \ge r$, a soma não converge, e a fórmula não vale. Uma empresa que cresce mais do que a taxa de desconto para sempre acabaria maior do que a economia.
:::

A fórmula é curta e perigosa. Com fluxo de 100, taxa de 12% e crescimento de 3%, o valor é 1.111. Só 380 vêm dos cinco primeiros anos. **Dois terços do valor estão no trecho que ninguém projetou.** E ele é sensível: um ponto a menos na taxa, ou um ponto a mais no crescimento, leva o total a 1.250. Um ponto para o outro lado, a 1.000.

O denominador explica. O que importa é a diferença $r - g$, que aqui vale 9 pontos. Errar um ponto em nove muda o resultado em 11% a 13%.

Para sistemas internos, "para sempre" quase nunca se sustenta. Três saídas honestas:

1. **Parar a conta** no fim da vida útil provável e escrever a data.
2. **Usar crescimento negativo.** Com $g = -10\%$, o valor cai para 455, e dois terços dele já estão nos cinco primeiros anos. É uma boa imagem de um sistema que envelhece.
3. **Mostrar as parcelas separadas.** "VPL de 300, dos quais 420 vêm depois do ano 5" é uma frase que muda a reunião.

## Vidas diferentes pedem o custo por ano
Dois equipamentos fazem o mesmo serviço. O primeiro custa 90, gasta 20 por ano e dura três anos. O segundo custa 130, gasta 20 por ano e dura cinco. A taxa é 10%. Em valor presente, o primeiro custa 139,7 e o segundo, 205,8. O primeiro parece melhor. A comparação está torta: ele compra três anos de serviço, e o outro, cinco.

A correção transforma cada valor presente em uma parcela anual igual, a **anuidade equivalente**. O fator que faz isso é a soma dos descontos:
$$ a(r,n) = \sum_{t=1}^{n}\frac{1}{(1+r)^t} = \frac{1-(1+r)^{-n}}{r} $$

| Equipamento | Valor presente do custo | Fator $a(10\%, n)$ | Custo por ano |
|---|---|---|---|
| três anos | 139,7 | 2,487 | 56,2 |
| cinco anos | 205,8 | 3,791 | 54,3 |

O segundo é mais barato por ano de serviço. Repetir cada um até completar quinze anos leva à mesma ordem: 427,4 contra 413,0.

A conta supõe que você vai mesmo repetir a compra nas mesmas condições. Se o preço do equipamento cai rápido, ou se o serviço pode acabar em dois anos, a vida curta ganha um valor que a anuidade não mostra: o de poder mudar de ideia.

## A data dentro do ano também conta
A fórmula supõe que tudo cai no último dia do ano. Assinaturas, economias de pessoal e tarifas chegam todo mês. Se as entradas da Aurora se espalham pelo ano, uma aproximação comum é datá-las no meio:
$$ -500 + \frac{200}{1{,}1^{0{,}5}} + \frac{200}{1{,}1^{1{,}5}} + \frac{200}{1{,}1^{2{,}5}} = 21{,}6 $$
O projeto recusado por 2,6 passaria com folga. Nenhuma das duas convenções é a verdade; o fluxo mensal é. O que não pode é um projeto usar uma e o concorrente usar outra.

Há também uma armadilha de ferramenta. A função VPL do Excel considera que o **primeiro valor** da lista acontece um período depois de hoje. A própria documentação avisa que o gasto inicial deve ficar fora dos argumentos e ser somado depois [@excelvpl]. Quem coloca tudo dentro divide o resultado inteiro por $1+r$. O sinal não muda, e por isso ninguém nota: a Aurora mostraria −2,4 em vez de −2,6. O valor fica errado em todos os projetos, e a soma da carteira também.

# quebre
## A taxa que ninguém atualiza
Na teoria, a taxa de desconto acompanha o custo do dinheiro. Niels Gormsen e Kilian Huber reuniram o que empresas disseram sobre suas taxas em teleconferências com investidores. A relação encontrada é bem mais fraca do que a teoria supõe. Mudanças no custo do capital levam muitos anos para chegar à taxa usada nos projetos, e a distância entre as duas afeta o investimento [@gormsen2025].

Outro estudo mediu essa distância. Ravi Jagannathan, David Matsa, Iwan Meier e Vefa Tarhan enviaram um questionário a milhares de diretores financeiros dos Estados Unidos, receberam 127 respostas e ligaram cada uma aos dados públicos da empresa. O custo médio do capital ficava perto de 8%. A taxa média usada para aprovar projetos era de 15% [@jagannathan2016; @kellogg2017].

Por que quase o dobro? Há três explicações na mesa, e elas pedem ações opostas.

| Explicação | Argumento | Se for verdade, o que fazer |
|---|---|---|
| falta gente, e não dinheiro | quem relata limite de organização usa prêmio maior; quem tem mais caixa também | tratar a capacidade do time como o recurso escasso, às claras |
| é uma regra prudente | um piso alto substitui cálculos que ninguém consegue fazer | manter, e testar de vez em quando |
| é inércia | a taxa foi definida em outra época e ninguém a revisou | dar data de validade à taxa |

A primeira vem do próprio estudo de Jagannathan e colegas. Eles acharam ainda que as empresas pedem mais retorno quando o risco é só delas, embora a teoria diga que sócios diversificados não deveriam se importar. Uma leitura é que quem se importa é a gestora, cuja carreira não está diversificada [@kellogg2017]. A segunda é a posição de Magni, apoiada em resultados que mostram regras de corte altas chegando perto da decisão ótima quando existe a opção de esperar [@magni2007, p. 5]. A terceira combina com a lentidão que Gormsen e Huber documentam.

Os dois lados podem estar certos em empresas diferentes. Há um teste barato: pergunte quando a taxa foi definida, por quem e o que a faria mudar. Se ninguém sabe, é inércia. Uma análise separada do valor de esperar está em [aula:opcoes].

## Contar o mesmo risco duas vezes
O pessimismo entra na planilha por três portas: fluxos conservadores, taxa com prêmio extra e uma margem final "por segurança". Quando cada área aperta um pouco, um projeto bom morre sem que alguém tenha decidido matá-lo.

A contabilidade já esbarrou nisso e escreveu a regra. A taxa não deve refletir riscos pelos quais os fluxos já foram ajustados, para que o efeito das premissas não seja contado em dobro [@cpc01, item A15]. O governo britânico escolheu um lado: a incerteza vai para custos e benefícios esperados, e a taxa fica igual para todos os projetos [@greenbook2026desconto, item 3.4].

Uma tabela de três linhas no estudo resolve. Para cada risco grande, diga em que lugar ele entrou: no fluxo, na taxa ou em lugar nenhum. Dois "sim" na mesma linha é erro.

## O erro oposto: o fluxo esperado que não é esperado
Riscos ignorados são mais comuns do que riscos dobrados. Em tecnologia, há evidência de que o tamanho do problema é subestimado por construção. Bent Flyvbjerg e colegas analisaram o custo real e o previsto de 4.677 projetos de tecnologia, parte de uma base de 5.392, de empresas e do governo dos Estados Unidos. O estouro não segue uma curva normal. Tem cauda longa: muitos projetos com estouro pequeno e alguns com estouro enorme [@flyvbjerg2022, p. 607, 615].

O expoente estimado para a cauda é 2,3 [@flyvbjerg2022, p. 620]. Isso tem um significado matemático duro: a média existe, mas a variância não é finita. Em linguagem de reunião, a média dos seus dez últimos projetos diz pouco, porque um único caso futuro pode ser maior do que todos eles somados. Os autores não encontraram diferença entre tipos de projeto nem entre setor público e empresas na amostra [@flyvbjerg2022, p. 622].

Duas ressalvas. Das 367 empresas procuradas, 29 aceitaram fornecer dados [@flyvbjerg2022, p. 615], e só entraram as que registravam previsto e realizado. As mais desorganizadas podem ser piores. E os projetos terminaram entre 2002 e 2014.

O que isso muda no VPL? O custo inicial não deveria ser o da proposta. Deveria ser a média que inclui a cauda. Se 9 em cada 10 projetos custam o previsto e 1 custa o triplo, o custo esperado é 20% maior do que o "normal", e a Aurora passa de −2,6 para −102,6. O guia britânico manda fazer esse ajuste de forma explícita, sob o nome de viés de otimismo, aumentando custos e prazos e reduzindo benefícios antes de descontar [@greenbook2026].

## A mesma ponte, em Londres e em Brasília
Projetos públicos mostram como a taxa carrega uma escolha política. O governo britânico usa, desde a revisão de 2026, 3% ao ano reais nos primeiros trinta anos [@greenbook2026desconto, item 2.15]. A referência brasileira para infraestrutura, publicada em 2020 pelo Ministério da Economia, é de 8,5% reais [@sdi2020, p. 16].

Um benefício de 100 por ano durante trinta anos vale 1.960 hoje com a primeira taxa e 1.075 com a segunda. A mesma obra, com os mesmos usuários, vale pouco mais da metade.

Os países não discordam só de um número. Eles respondem a perguntas diferentes.

| | Reino Unido | Brasil, nota de 2020 |
|---|---|---|
| Pergunta | quanto a sociedade troca consumo de hoje por consumo futuro? | que retorno se perde ao tirar esse dinheiro de outro uso? |
| Conta | preferência pelo tempo, mais crescimento da renda, mais prêmio de risco | média ponderada do retorno da poupança, do investimento privado e do dinheiro externo |
| O que mais pesa | crescimento esperado e aversão à desigualdade entre gerações | rentabilidade das empresas, com peso entre 74% e 97% |
| Faixa testada | 3% definidos por triangulação | de 5,7% a 11,4% conforme o cenário |

As contas estão abertas nos dois documentos [@greenbook2026desconto, itens 2.3 a 2.15; @sdi2020, p. 7, 15-16]. Na britânica, $0{,}50 + 1{,}25 \times 1{,}50 - 0{,}50 = 1{,}875\%$; arredondada para 2% à luz de outras evidências, e somada a 1% de prêmio de risco, dá 3%. Na brasileira, o retorno do investimento privado é medido pelo retorno contábil sobre o capital de uma amostra de empresas entre 2010 e 2019, com média de 9% [@sdi2020, p. 10-12]. A leitura crítica é desta aula, e não do documento. Quem quiser contestar os 8,5% deve começar por aí: dez observações anuais de uma década com recessão sustentam quase todo o resultado.

Um terceiro documento brasileiro mostra a fragilidade de uma taxa única. O Tribunal de Contas da União auditou a taxa das ferrovias e concluiu que o método não diferenciava projetos por risco. Prorrogar um contrato que já opera recebia a mesma taxa de uma obra nova. A revisão a cada três anos também podia deixar o valor velho no momento do leilão [@tcu2022]. É o teorema da taxa única, em escala nacional.

## O tribunal que trocou um percentual por um valor presente
Uma bancária ficou incapacitada por lesão de esforço repetitivo e ganhou na Justiça do Trabalho o direito a uma pensão mensal. Pelo Código Civil, a vítima pode pedir tudo de uma vez. Quem recebe antes, porém, recebe menos. Quanto menos? O tribunal regional cortou 50%.

Em janeiro de 2022, a Primeira Turma do Tribunal Superior do Trabalho mudou o critério. Mandou calcular o valor presente das parcelas futuras, com três dados: a última remuneração, os meses que faltam segundo a tábua de mortalidade do IBGE e juros de 0,5% ao mês [@tst2022]. O relator criticou o percentual arbitrado: cada juiz teria o seu, sem fundamento jurídico nem científico [@conjur2022].

Refizemos a conta para ver que corte a fórmula produz. Com $n$ meses e taxa mensal $i$, a parcela única vale $\frac{1-(1+i)^{-n}}{i}$ mensalidades, contra $n$ da soma simples.

| Tempo que falta | Soma simples, em mensalidades | Valor presente | Corte implícito |
|---|---|---|---|
| 5 anos | 60 | 51,7 | 14% |
| 10 anos | 120 | 90,1 | 25% |
| 20 anos | 240 | 139,6 | 42% |
| 30 anos | 360 | 166,8 | 54% |
| 40 anos | 480 | 181,7 | 62% |

**Nenhum percentual fixo serve para todo mundo.** Um corte de 30% equivale à fórmula para quem tem perto de 13 anos pela frente. Aplicado a uma pessoa com 5 anos, tira o dobro do que a conta tiraria. Aplicado a uma com 30, tira bem menos. O percentual único parece igual para todos e pesa mais sobre quem tem menos tempo, em geral as vítimas mais velhas.

A fórmula também carrega uma escolha. Juros de 0,5% ao mês são 6,2% ao ano. Se a pensão mensal seria reajustada, essa é uma taxa **real**, e bastante alta para quem precisa aplicar o dinheiro sem risco. Uma taxa menor aumentaria a indenização. A decisão não discute esse ponto no trecho que lemos, e a observação é nossa. Outras turmas do tribunal seguem usando percentuais, então o caso de uma pessoa real precisa de advocacia especializada.

Repare na semelhança com uma empresa. "Aqui a gente tira 20% de tudo que é futuro" é o percentual do juiz. O valor presente não elimina a escolha. Ele a concentra em um número visível, que alguém pode contestar.

## Descontar saúde: anos de vida também encolhem
O desconto entrou na saúde. Quando o Brasil decide se o SUS oferece um remédio, a diretriz federal pede uma taxa de 5% ao ano, em regra para custos *e* efeitos. Mariana Fachi e colegas leram 87 relatórios da comissão responsável, de 2023 e 2024. Só 54 aplicaram o desconto, e 53 deles usaram os 5% [@fachi2025].

A 5%, um ano de vida ganho daqui a vinte anos pesa 0,38 de um ano ganho hoje. Uma vacina que evita um câncer em três décadas entra na comparação com menos de um quarto do seu efeito. Um remédio que age este mês entra inteiro. **A mesma fórmula que organiza a comparação empurra a escolha do prevenir para o tratar.**

Há uma defesa. Se os custos fossem descontados e os efeitos não, adiar qualquer programa sempre o tornaria mais vantajoso, e nunca se começaria. Por isso muitos países descontam os dois. A briga é sobre a taxa, e a prática recomendada é mostrar o resultado com várias. No estudo citado, 30 relatórios não disseram se fizeram esse teste. Nos 14 em que dava para extrair o resultado, mudar a taxa não mudou a classificação do tratamento [@fachi2025]. É um resumo de congresso, sem os detalhes de cada caso.

A lição para um caso de negócio é modesta e útil: quando o projeto previne, mostre também o efeito **sem desconto**, em unidades próprias. Quantos incidentes, quantas horas de espera, quantas pessoas.

## No prazo longo, a incerteza sobre a taxa muda a própria taxa
Suponha que ninguém saiba se a taxa certa para o futuro distante é 2% ou 8%. O instinto é usar a média, 5%. O instinto erra, e o erro cresce com o prazo.

::: teorema A taxa equivalente fica abaixo da média e diminui
Seja $r$ uma taxa constante, desconhecida, com mais de um valor possível. Defina $R(t)$ como a taxa certa que dá o mesmo fator de desconto médio: $e^{-R(t)\,t} = \mathbb{E}\!\left[e^{-r t}\right]$. Então $R(t) < \mathbb{E}[r]$ para todo $t > 0$, $R(t)$ é decrescente e, quando $t \to \infty$, $R(t)$ tende ao menor valor possível de $r$.
:::

::: demonstracao
A função $x \mapsto e^{-xt}$ é estritamente convexa. Pela desigualdade de Jensen, $\mathbb{E}[e^{-rt}] > e^{-\mathbb{E}[r]t}$, e portanto $R(t) < \mathbb{E}[r]$.

Para o decrescimento, tome $0 < s < t$ e a quantidade positiva $Z = e^{-rs}$. A função $z \mapsto z^{t/s}$ é estritamente convexa, pois $t/s > 1$. Então $\mathbb{E}[Z^{t/s}] > \mathbb{E}[Z]^{t/s}$, ou seja, $\mathbb{E}[e^{-rt}] > \mathbb{E}[e^{-rs}]^{t/s}$. Tire o logaritmo e divida por $-t$: $R(t) < R(s)$.

Para o limite, com um número finito de valores e menor deles $r_{\min}$, de probabilidade $p$, vale $p\,e^{-r_{\min}t} \le \mathbb{E}[e^{-rt}] \le e^{-r_{\min}t}$. Logo $r_{\min} \le R(t) \le r_{\min} - \frac{\ln p}{t}$, e o último termo vai a zero.
:::

Faça o ano 10 à mão. Se a taxa for 2%, um real do ano 10 vale hoje 0,8203. Se for 8%, vale 0,4632. Com chances iguais, a média é (0,8203 + 0,4632) ÷ 2 = 0,6418. A taxa única que dá esse mesmo valor em dez anos é 4,54%, e não 5%.

| Ano | Valor de 1 real, a 2% | A 8% | Média das duas | Taxa equivalente | Valor com 5% fixo |
|---|---|---|---|---|---|
| 1 | 0,9804 | 0,9259 | 0,9532 | 4,91% | 0,9524 |
| 10 | 0,8203 | 0,4632 | 0,6418 | 4,54% | 0,6139 |
| 30 | 0,5521 | 0,0994 | 0,3257 | 3,81% | 0,2314 |
| 50 | 0,3715 | 0,0213 | 0,1964 | 3,31% | 0,0872 |
| 100 | 0,1380 | 0,0005 | 0,0692 | 2,71% | 0,0076 |
| 200 | 0,0191 | 0,0000 | 0,0095 | 2,35% | 0,0001 |

```svg alt="Curva da taxa equivalente que cai de 4,9% no ano 1 para 4,54% no ano 10, 3,31% no 50, 2,71% no 100 e 2,35% no 200, aproximando-se de 2%" legenda="A taxa equivalente começa perto da média e desce em direção à menor. O exemplo dá chances iguais a 2% e 8%. Cada ponto verde vem da tabela acima."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><path d="M50.0 65.0L370.0 65.0" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="7 5"/><path d="M50.0 203.0L370.0 203.0" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linejoin="round" stroke-linecap="round" stroke-dasharray="7 5"/><path d="M51.6 68.9L53.2 70.9L54.8 72.9L56.4 74.8L58.0 76.8L59.6 78.7L61.2 80.7L62.8 82.6L64.4 84.5L66.0 86.4L67.6 88.3L69.2 90.1L70.8 92.0L72.4 93.8L74.0 95.6L75.6 97.4L77.2 99.1L78.8 100.9L80.4 102.6L82.0 104.3L83.6 105.9L85.2 107.6L86.8 109.2L88.4 110.8L90.0 112.4L91.6 113.9L93.2 115.4L94.8 116.9L96.4 118.3L98.0 119.7L99.6 121.1L101.2 122.5L102.8 123.9L104.4 125.2L106.0 126.5L107.6 127.7L109.2 129.0L110.8 130.2L112.4 131.4L114.0 132.5L115.6 133.7L117.2 134.8L118.8 135.9L120.4 136.9L122.0 138.0L123.6 139.0L125.2 140.0L126.8 140.9L128.4 141.9L130.0 142.8L131.6 143.7L133.2 144.6L134.8 145.5L136.4 146.3L138.0 147.1L139.6 147.9L141.2 148.7L142.8 149.5L144.4 150.3L146.0 151.0L147.6 151.7L149.2 152.4L150.8 153.1L152.4 153.8L154.0 154.5L155.6 155.1L157.2 155.7L158.8 156.3L160.4 156.9L162.0 157.5L163.6 158.1L165.2 158.7L166.8 159.2L168.4 159.8L170.0 160.3L171.6 160.8L173.2 161.3L174.8 161.8L176.4 162.3L178.0 162.8L179.6 163.2L181.2 163.7L182.8 164.1L184.4 164.6L186.0 165.0L187.6 165.4L189.2 165.8L190.8 166.2L192.4 166.6L194.0 167.0L195.6 167.4L197.2 167.8L198.8 168.1L200.4 168.5L202.0 168.9L203.6 169.2L205.2 169.5L206.8 169.9L208.4 170.2L210.0 170.5L211.6 170.8L213.2 171.1L214.8 171.4L216.4 171.7L218.0 172.0L219.6 172.3L221.2 172.6L222.8 172.9L224.4 173.2L226.0 173.4L227.6 173.7L229.2 173.9L230.8 174.2L232.4 174.4L234.0 174.7L235.6 174.9L237.2 175.2L238.8 175.4L240.4 175.6L242.0 175.9L243.6 176.1L245.2 176.3L246.8 176.5L248.4 176.7L250.0 176.9L251.6 177.1L253.2 177.3L254.8 177.5L256.4 177.7L258.0 177.9L259.6 178.1L261.2 178.3L262.8 178.5L264.4 178.7L266.0 178.9L267.6 179.0L269.2 179.2L270.8 179.4L272.4 179.6L274.0 179.7L275.6 179.9L277.2 180.1L278.8 180.2L280.4 180.4L282.0 180.5L283.6 180.7L285.2 180.8L286.8 181.0L288.4 181.1L290.0 181.3L291.6 181.4L293.2 181.6L294.8 181.7L296.4 181.8L298.0 182.0L299.6 182.1L301.2 182.2L302.8 182.4L304.4 182.5L306.0 182.6L307.6 182.8L309.2 182.9L310.8 183.0L312.4 183.1L314.0 183.3L315.6 183.4L317.2 183.5L318.8 183.6L320.4 183.7L322.0 183.8L323.6 183.9L325.2 184.1L326.8 184.2L328.4 184.3L330.0 184.4L331.6 184.5L333.2 184.6L334.8 184.7L336.4 184.8L338.0 184.9L339.6 185.0L341.2 185.1L342.8 185.2L344.4 185.3L346.0 185.4L347.6 185.5L349.2 185.6L350.8 185.7L352.4 185.8L354.0 185.9L355.6 185.9L357.2 186.0L358.8 186.1L360.4 186.2L362.0 186.3L363.6 186.4L365.2 186.5L366.8 186.5L368.4 186.6L370.0 186.7" fill="none" stroke="#facc15" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" /><path d="M50 34V226H374" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="66" cy="86.4" r="5" fill="#34d399"/><circle cx="130" cy="142.8" r="5" fill="#34d399"/><circle cx="210" cy="170.5" r="5" fill="#34d399"/><circle cx="370" cy="186.7" r="5" fill="#34d399"/><text x="76" y="84.387" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">4,54%</text><text x="138" y="134.809" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">3,31%</text><text x="214" y="160.52" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">2,71%</text><text x="370" y="174.711" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">2,35%</text><text x="50" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="130" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">50</text><text x="210" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">100</text><text x="290" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">150</text><text x="370" y="246" font-size="15" fill="#a9b7c6" text-anchor="middle">200</text><text x="368" y="56" font-size="15" fill="#a9b7c6" text-anchor="end">média das taxas: 5%</text><text x="60" y="195" font-size="15" fill="#6aaeff" text-anchor="start">menor taxa possível: 2%</text><text x="212" y="268" font-size="15" fill="#a9b7c6" text-anchor="middle">anos até o recebimento</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M51.6 68.9L53.2 70.9L54.8 72.9L56.4 74.8L58.0 76.8L59.6 78.7L61.2 80.7L62.8 82.6L64.4 84.5L66.0 86.4L67.6 88.3L69.2 90.1L70.8 92.0L72.4 93.8L74.0 95.6L75.6 97.4L77.2 99.1L78.8 100.9L80.4 102.6L82.0 104.3L83.6 105.9L85.2 107.6L86.8 109.2L88.4 110.8L90.0 112.4L91.6 113.9L93.2 115.4L94.8 116.9L96.4 118.3L98.0 119.7L99.6 121.1L101.2 122.5L102.8 123.9L104.4 125.2L106.0 126.5L107.6 127.7L109.2 129.0L110.8 130.2L112.4 131.4L114.0 132.5L115.6 133.7L117.2 134.8L118.8 135.9L120.4 136.9L122.0 138.0L123.6 139.0L125.2 140.0L126.8 140.9L128.4 141.9L130.0 142.8L131.6 143.7L133.2 144.6L134.8 145.5L136.4 146.3L138.0 147.1L139.6 147.9L141.2 148.7L142.8 149.5L144.4 150.3L146.0 151.0L147.6 151.7L149.2 152.4L150.8 153.1L152.4 153.8L154.0 154.5L155.6 155.1L157.2 155.7L158.8 156.3L160.4 156.9L162.0 157.5L163.6 158.1L165.2 158.7L166.8 159.2L168.4 159.8L170.0 160.3L171.6 160.8L173.2 161.3L174.8 161.8L176.4 162.3L178.0 162.8L179.6 163.2L181.2 163.7L182.8 164.1L184.4 164.6L186.0 165.0L187.6 165.4L189.2 165.8L190.8 166.2L192.4 166.6L194.0 167.0L195.6 167.4L197.2 167.8L198.8 168.1L200.4 168.5L202.0 168.9L203.6 169.2L205.2 169.5L206.8 169.9L208.4 170.2L210.0 170.5L211.6 170.8L213.2 171.1L214.8 171.4L216.4 171.7L218.0 172.0L219.6 172.3L221.2 172.6L222.8 172.9L224.4 173.2L226.0 173.4L227.6 173.7L229.2 173.9L230.8 174.2L232.4 174.4L234.0 174.7L235.6 174.9L237.2 175.2L238.8 175.4L240.4 175.6L242.0 175.9L243.6 176.1L245.2 176.3L246.8 176.5L248.4 176.7L250.0 176.9L251.6 177.1L253.2 177.3L254.8 177.5L256.4 177.7L258.0 177.9L259.6 178.1L261.2 178.3L262.8 178.5L264.4 178.7L266.0 178.9L267.6 179.0L269.2 179.2L270.8 179.4L272.4 179.6L274.0 179.7L275.6 179.9L277.2 180.1L278.8 180.2L280.4 180.4L282.0 180.5L283.6 180.7L285.2 180.8L286.8 181.0L288.4 181.1L290.0 181.3L291.6 181.4L293.2 181.6L294.8 181.7L296.4 181.8L298.0 182.0L299.6 182.1L301.2 182.2L302.8 182.4L304.4 182.5L306.0 182.6L307.6 182.8L309.2 182.9L310.8 183.0L312.4 183.1L314.0 183.3L315.6 183.4L317.2 183.5L318.8 183.6L320.4 183.7L322.0 183.8L323.6 183.9L325.2 184.1L326.8 184.2L328.4 184.3L330.0 184.4L331.6 184.5L333.2 184.6L334.8 184.7L336.4 184.8L338.0 184.9L339.6 185.0L341.2 185.1L342.8 185.2L344.4 185.3L346.0 185.4L347.6 185.5L349.2 185.6L350.8 185.7L352.4 185.8L354.0 185.9L355.6 185.9L357.2 186.0L358.8 186.1L360.4 186.2L362.0 186.3L363.6 186.4L365.2 186.5L366.8 186.5L368.4 186.6L370.0 186.7"/></circle></svg>
```

Em dez anos, quase não há diferença. Em cem, usar 5% fixo dá um valor nove vezes menor do que a média honesta. O motivo é intuitivo depois de visto: nos cenários de taxa alta, o futuro distante vale perto de zero, e quem sobra na média são os cenários de taxa baixa.

O argumento é de Martin Weitzman, e treze economistas, entre eles Kenneth Arrow e o próprio Weitzman, o examinaram com calma. Concluíram que as razões para uma taxa que diminui com o prazo são fortes, com uma condição: a incerteza sobre a taxa precisa *persistir* no tempo. Se cada ano fosse um sorteio novo e independente, a taxa equivalente ficaria constante [@arrow2014, p. 147, 157]. O Reino Unido aplica a ideia: 3% até o ano 30, 2,5% do 31 ao 75 e 2,25% depois [@greenbook2026desconto, item 3.8].

Há um custo. Se a tabela não for atualizada, um projeto aprovado hoje pode ser reprovado daqui a dez anos sem que nada tenha mudado, só porque o ano distante ficou próximo e passou a usar a taxa alta [@arrow2014, p. 160].

Para um sistema de cinco anos, esqueça tudo isso. O assunto muda de figura em infraestrutura, clima, aposentadoria e guarda de dados por décadas.

## O que a fórmula não pergunta: quem está em cada data
Descontar a 8,5% faz um dano de 1.000 daqui a sessenta anos pesar 7 hoje. A conta está certa. A pergunta é se ela é a conta que se queria fazer. Entre uma pessoa e ela mesma no ano que vem, a taxa representa uma preferência. Entre uma geração e outra, representa uma decisão tomada por quem não vai pagar.

Os próprios economistas se dividem. Muitos dos treze autores citados concordam com Frank Ramsey, para quem é eticamente indefensável dar peso menor ao bem-estar de alguém porque nasceu depois. Outros lembram que essa é uma crença pessoal, e que a sociedade pode pensar diferente [@arrow2014, p. 152].

Uma dissertação de 2026 da Universidade de Brasília, de Fabiana Gomes de Campos, testa uma saída intermediária: uma taxa para os fluxos comuns e outra, menor, para os bens ambientais. No estudo de caso de uma ferrovia entre Açailândia e Vila do Conde, o VPL de R\$ 5,76 bilhões com 8,5% para tudo sobe para R\$ 5,97 bilhões quando os benefícios ambientais usam 2% [@campos2026, p. 78]. A diferença é de 3,6%. O projeto passaria de qualquer jeito, e a autora diz isso: o ponto é representar melhor o valor, e não salvar um projeto [@campos2026, p. 79]. O governo britânico recusa esse caminho e prefere corrigir o *preço* futuro do bem ambiental, mantendo a taxa [@greenbook2026desconto, item 3.3]. Os dois métodos podem chegar ao mesmo lugar; o segundo deixa mais visível o que se está supondo.

Dentro de uma empresa, a mesma questão tem tamanho menor e continua lá. Um projeto que economiza hoje e deixa um sistema frágil para a equipe de 2032 tem VPL alto. Quem trabalha em 2032 não está na reunião.

## O critério certo, com pessoas em volta
Suponha que todos na empresa saibam calcular um VPL. Ela escolherá os projetos de maior VPL? Elazar Berkovitch e Ronen Israel deram a um artigo um título provocador: por que o critério do VPL não maximiza o VPL. O argumento é de informação e interesse. Quem propõe conhece o projeto melhor do que quem aprova, e pode preferir projetos maiores do que o ideal, porque comandar mais dinheiro traz prestígio. Nessas condições, mostram os autores com um modelo, aprovar pelo VPL informado leva a escolhas ineficientes, e outros critérios podem se sair melhor [@berkovitch2004].

É um resultado teórico, e não uma medida de quanto isso ocorre. Mas ele descreve algo que se reconhece: a taxa é pública, então o ajuste migra para os fluxos. Se a regra é "passa com VPL positivo a 14%", aparecem muitos projetos com VPL um pouco acima de zero a 14%.

Três defesas custam pouco:

- **Separar quem estima de quem ganha com a aprovação.** Peça a uma pessoa de fora da área que refaça os três fluxos maiores sem ver os originais.
- **Olhar a distribuição, e não o caso.** Coloque em um gráfico os VPLs aprovados no último ano. Um amontoado logo acima de zero é um sinal, e não uma prova, de que os números foram ajustados à régua.
- **Conferir depois.** Uma revisão um ano após a entrega muda o que se promete no pedido seguinte. Ela só funciona se admitir erro sem punição. Punir quem errou a estimativa ensina a prometer pouco e a esconder muito.

A última condição importa também por justiça. Projetos de áreas com menos poder costumam ser questionados com mais rigor do que os da diretoria. Uma mesma ficha de perguntas para todos, preenchida antes da discussão, reduz essa diferença.

## Quando o VPL não é a ferramenta
- **A lei manda fazer.** Não há versão com VPL de "não cumprir". Compare o valor presente dos *custos* das formas de cumprir e escolha o menor.
- **O valor está em aprender.** Um piloto pode ter VPL negativo e ser ótimo, porque compra o direito de decidir melhor. Veja [aula:opcoes].
- **A verba é fixa e os projetos são muitos.** O VPL individual deixa de decidir, e a pergunta passa a ser qual combinação cabe. Veja [aula:portfolio].
- **Os benefícios não têm preço honesto.** Segurança de pessoas, reputação, acesso. Forçar um valor em reais dá precisão falsa. Mostre o VPL do que é mensurável e, ao lado, o que ficou de fora, em unidades próprias.

# agora
## Exercícios, do aquecimento à qualificação

::: exercicio 1. Uma conta à mão
Uma biblioteca compra um sistema de autoatendimento por 300 e economiza 120 por ano, por três anos. A taxa é 8%. Calcule o VPL e o menor valor anual de economia que justifica a compra.
:::

::: solucao
As parcelas valem 111,1, 102,9 e 95,3. A soma é 309,3 e o VPL é 9,3.

A economia mínima é proporcional: $120 \times 300 / 309{,}3 = 116{,}4$ por ano. A folga é de 3%. Se a estimativa de economia tem erro de 10% para cada lado, o VPL positivo não diz muita coisa.
:::

::: exercicio 2. O contrato sem reajuste
Um serviço rende 100 por ano, por quatro anos, em contrato **sem reajuste**. Custa 320 hoje. A taxa real exigida é 6% e a inflação esperada é 5%. Uma colega descontou a 6% e achou 26,5. Ela acertou?
:::

::: solucao
Não. O valor de 100 é fixo em reais da época, portanto nominal. A taxa nominal é $1{,}06 \times 1{,}05 - 1 = 11{,}3\%$. O VPL é −11,7.

Pelo outro caminho, converta cada 100 para reais de hoje, $100/1{,}05^t$, e desconte a 6%. O resultado é o mesmo, −11,7. Os 26,5 só valeriam se o contrato tivesse reajuste anual pela inflação. **Um reajuste de contrato vale, aqui, 38,2.** É um número útil para levar à negociação.
:::

::: exercicio 3. Duas áreas, uma taxa
Uma empresa usa 12% em tudo. A área de novos negócios tem risco que pediria 16%, e a de infraestrutura, 9%. Cada uma traz um projeto de um ano que custa 1.000. O primeiro devolve 1.140 e o segundo, 1.100. O que a empresa decide e o que deveria decidir?
:::

::: solucao
| Projeto | VPL a 12% | Decisão | VPL com a taxa própria | Deveria |
|---|---|---|---|---|
| novos negócios | 17,9 | aprova | −17,2 | recusar |
| infraestrutura | −17,9 | recusa | 9,2 | aprovar |

As duas decisões se invertem. O custo do erro é $17{,}2 + 9{,}2 = 26{,}4$, em dois projetos pequenos. O argumento contrário também existe: com taxas por área, cada área passa a brigar pela própria taxa. Por isso a faixa precisa ser definida por quem não pede o dinheiro, e antes dos projetos.
:::

::: exercicio 4. O custo que melhora o projeto
Um sistema novo exige, no fim, desligar o antigo por um valor incerto, de 1.320 em média. Alguém propõe "usar uma taxa maior, porque esse custo é arriscado". Explique o erro e proponha o ajuste certo.
:::

::: solucao
Taxa maior divide o custo futuro por um número maior. O custo fica menor no papel, e o projeto melhora por ser mais incerto. É o paradoxo de Beedles [@beedles1978, p. 174].

O ajuste certo age no fluxo. Se há 30% de chance de o desligamento custar 2.000 em vez de 1.028, a média já é 1.320. Quem é avessa a risco usa um valor *acima* de 1.320, por exemplo o que uma empresa cobraria para assumir o serviço a preço fechado, e desconta pela taxa sem risco adicional.
:::

::: exercicio 5. Demonstre a virada
Um projeto custa $C$ e gera entradas com valor presente $B$, todas proporcionais a um fator de adoção $a$, com $a = 1$ no plano. Mostre que o VPL zera em $a^* = C/B$ e que o mesmo projeto suporta um estouro de custo de $B/C - 1$. Aplique à Aurora.
:::

::: solucao
Com adoção $a$, o VPL é $aB - C$, que zera em $a^* = C/B$. Com custo $(1+e)C$, o VPL é $B - (1+e)C$, que zera em $e^* = B/C - 1$. Então $1 + e^* = 1/a^*$: as duas folgas são a mesma informação.

Na Aurora, $a^* = 500/497{,}4 = 1{,}005$. O projeto precisa de 100,5% da adoção planejada, e a folga de custo é de −0,5%. Um projeto que só fecha com adoção acima do plano está reprovado antes de qualquer discussão sobre taxa.
:::

::: exercicio 6. Quanto do valor está depois do fim
Uma startup fictícia apresenta fluxo de 100 no ano 1, crescimento de 4% para sempre e taxa de 12%. O valor é 1.250. Um investidor pede para refazer supondo que o crescimento só dura cinco anos e que depois o fluxo encolhe 10% ao ano. Quanto vale agora?
:::

::: solucao
Os cinco primeiros fluxos são 100, 104, 108,2, 112,5 e 117,0. Descontados a 12%, somam 387,0.

O fluxo do ano 6 é $117{,}0 \times 0{,}9 = 105{,}3$. Visto do ano 5, o resto vale $105{,}3/(0{,}12+0{,}10) = 478{,}6$. Trazido para hoje, $478{,}6/1{,}12^5 = 271{,}6$.

O total é 658,6, ou 47% a menos. A empresa é a mesma nos cinco anos que alguém consegue discutir. A diferença inteira está em uma frase sobre o que acontece depois.
:::

::: exercicio 7. Dois acordos para a mesma pessoa
Uma pessoa receberia 3.000 por mês. A empresa oferece parcela única com "o corte padrão de 30%". Compare com o valor presente a 0,5% ao mês para quem tem 5, 12 e 30 anos pela frente. Quem perde com o corte padrão? (Valores fictícios; não é um cálculo jurídico.)
:::

::: solucao
| Tempo | Soma simples | Com corte de 30% | Valor presente |
|---|---|---|---|
| 5 anos | 180.000 | 126.000 | 155.177 |
| 12 anos | 432.000 | 302.400 | 307.424 |
| 30 anos | 1.080.000 | 756.000 | 500.375 |

Com 5 anos, a pessoa perde 29 mil. Com 12, os dois quase coincidem. Com 30, o corte padrão paga 256 mil a mais do que a fórmula. A empresa que calcula sabe em que casos oferecer o percentual e em que casos pedir a fórmula. Quem não calcula aceita o que vier. A assimetria de informação decide o acordo antes do direito.
:::

## Um caso com mais de uma resposta defensável

::: exercicio 8. A plataforma da cooperativa Serra Alta
A cooperativa é fictícia e os valores, em milhares de reais, foram inventados. A equipe propõe uma plataforma de pedidos que custa 2.400 hoje e traz ganhos de 500, 900, 1.100, 1.100 e 900 nos anos 1 a 5, **em preços de hoje**. O que está na mesa:

- Finanças informa taxa nominal de 14% e inflação esperada de 4,5%.
- A equipe calculou o VPL com 14% sobre os valores em preços de hoje e achou 592.
- Uma consultoria usou 9% sobre os mesmos valores e achou 1.030.
- A área de operação avisa que ninguém incluiu 150 por ano, em preços de hoje, para operar a plataforma.
- Nos últimos seis projetos da cooperativa, o custo final foi, em média, 30% maior do que o aprovado. São só seis.
- A diretora comercial diz que a adoção no primeiro ano foi otimista, sem dizer quanto.

Escreva a recomendação em uma página. Diga que número é o seu, o que o faria mudar e que condição você imporia.
:::

::: solucao
**Primeiro, as réguas.** A equipe descontou valores reais com taxa nominal, o que castiga o projeto. A taxa real é $1{,}14/1{,}045 - 1 = 9{,}1\%$. A consultoria chegou perto da régua certa, com um arredondamento. O VPL coerente do plano é 1.021.

**Depois, o que faltou.** Com a operação, os ganhos caem para 350, 750, 950, 950 e 750, e o VPL cai para 439.

**Por fim, o histórico.** Com custo 15% maior, o VPL é 79. Com 30%, é −281. A virada está perto de 18%.

| Cenário, com operação incluída | VPL |
|---|---|
| custo como aprovado | 439 |
| custo 15% maior | 79 |
| custo 30% maior | −281 |

Há pelo menos três respostas defensáveis:

1. **Recusar como está.** O histórico é a melhor evidência disponível, e com ele o projeto destrói valor.
2. **Aprovar uma primeira etapa** que custe pouco e responda à dúvida de custo e adoção, com regra de parada escrita. Exige mostrar que a etapa informa mesmo.
3. **Aprovar com preço fechado.** Se o fornecedor assumir o estouro acima de 15%, o risco que derruba o projeto troca de mãos. É preciso conferir se ele tem como pagar.

O que *não* se defende: escolher entre 592 e 1.030 porque um agrada mais, tirar a média dos dois ou ignorar os seis projetos por serem poucos. Seis observações são fracas, e a alternativa é nenhuma.

**Como corrigir.** Dois pontos para cada item: identifica a mistura de real e nominal e a corrige; inclui a operação; usa o histórico e declara que a amostra é pequena; calcula o valor de virada; recomenda com condição verificável e com data. Perde dois pontos quem apresenta um VPL sem faixa.
:::

## Para usar na segunda-feira: a ficha da taxa
Copie e preencha para o próximo estudo. Cabe em meia página, e cada linha responde a uma falha desta aula.

| Pergunta | Exemplo preenchido (fictício) | Falha que evita |
|---|---|---|
| Qual é a taxa e quem a definiu? | 14% ao ano, finanças | taxa escolhida pelo projeto |
| Em que data? Quando vence? | março; vale até março do ano que vem | taxa que ninguém atualiza |
| É real ou nominal? Antes ou depois dos impostos? | nominal, depois dos impostos | réguas trocadas |
| Vale para que tipo de risco? | sistemas internos já conhecidos | taxa única para tudo |
| Onde entrou cada risco grande? | adoção: fluxo; câmbio: fluxo; mercado: taxa | contar em dobro |
| Os fluxos são meta ou média? | média de três cenários, com pesos | otimismo |
| Que valor de cada premissa zera o VPL? | adoção de 87%; custo 18% maior | VPL sem faixa |
| O que ficou fora, em que unidade? | tempo de espera do público, em minutos | precisão falsa |

Se a empresa não tem ninguém de finanças, comece perguntando à pessoa que cuida da contabilidade quanto custa o empréstimo mais caro que a empresa tem hoje. Um projeto que rende menos do que isso perde para pagar a dívida. Esta aula ensina o raciocínio e não substitui a orientação de profissional habilitado para o seu caso.

## Uma pesquisa pequena que dá para fazer
**Pergunta.** Em uma organização, o VPL aprovado dos projetos se confirma? A diferença é maior quando houve mais concorrência pela verba?

**Método.** Reúna de 20 a 40 projetos encerrados há pelo menos um ano. Para cada um, registre o VPL do dia da aprovação, o número de propostas na mesma rodada, o custo final e a melhor estimativa atual dos ganhos. Recalcule o VPL com a taxa original, para isolar o erro dos fluxos.

**Análise.** Compare a diferença média com zero e com o previsto pela maldição do otimizador para aquele número de propostas. Mostre todos os pontos em um gráfico, porque a média engana quando há cauda longa.

**Ameaças à validade.** Projetos cancelados somem do arquivo, e são os piores. Os ganhos são estimados por quem os prometeu. As propostas recusadas não têm resultado para comparar. Vinte casos não medem uma cauda.

**Cuidado.** O estudo é sobre o processo de estimativa, e não sobre pessoas. Combine isso por escrito antes de pedir os dados, ou ninguém mais entregará um número honesto.

# lembrar
## Onde a discussão está aberta

::: aberto Por que as empresas exigem o dobro do custo do capital?
Os dados de Jagannathan e colegas apontam para falta de gente e de atenção [@jagannathan2016]. Os de Gormsen e Huber mostram taxas que se movem devagar, e ligam a distância a poder de mercado e risco [@gormsen2025]. As explicações não se excluem. **Como investigar:** acompanhar a mesma empresa antes e depois de um aperto de equipe que nada tenha a ver com juros, como uma mudança legal no setor. **Ameaça:** quem perde gente também muda de projetos. **O que mudaria a conclusão:** taxas que caem quando a capacidade sobra, sem mudança no custo do dinheiro.
:::

::: aberto Uma taxa só, para um governo inteiro?
O Reino Unido reconhece que projetos diferentes teriam, em teoria, prêmios de risco diferentes, e mesmo assim manda usar um só [@greenbook2026desconto, item 3.6]. O TCU criticou a falta de diferenciação nas ferrovias [@tcu2022]. Um lado protege contra a taxa escolhida sob medida; o outro, contra o erro sistemático. **Como investigar:** recalcular uma carteira de projetos públicos já avaliados com os dois métodos e contar quantas decisões se invertem. **Ameaça:** os fluxos arquivados podem ter sido montados para a taxa da época.
:::

::: aberto O que as empresas brasileiras fazem hoje?
As duas pesquisas nacionais que lemos usam dados de 2005 e de 2013 e 2014. Não encontramos, nesta busca, uma repetição mais recente com amostra parecida. O questionário de Benetti, Terra e Decourt está traduzido e validado, e os autores abriram os dados [@benetti2022, p. 2-3]. **Como investigar:** repetir com empresas médias, que são a maior parte e respondem menos. **Ameaça:** quem responde a uma pesquisa sobre VPL tende a usar VPL.
:::

## O que faria esta aula mudar de ideia
Três afirmações daqui são mais frágeis do que parecem.

**"A taxa única distorce o investimento."** A melhor evidência é observacional, de um país e de conglomerados. Uma empresa que passasse a usar taxas por risco em parte das divisões, por sorteio, daria uma resposta mais limpa. Não conhecemos esse experimento.

**"A cauda dos projetos de tecnologia é tão longa que a variância não existe."** Isso depende de ajustar uma curva aos casos extremos, que são poucos. O próprio estudo mostra que o expoente muda conforme o ponto em que se começa a contar a cauda [@flyvbjerg2022, p. 620].

**"O VPL é a régua certa."** Ele é, quando existe uma alternativa de risco parecido e crédito nos dois sentidos. John Graham relata que, na prática, os diretores financeiros confiam nas próprias projeções só para os dois anos seguintes, em média, e isso os empurra para projetos curtos [@graham2022]. Se o fluxo do ano 5 é um palpite, o rigor da taxa enfeita um chute. A resposta honesta é encurtar o compromisso, e não aumentar as casas decimais.

## Se você guardar três perguntas
1. **De que tipo é este número?** Real ou nominal, meta ou média, antes ou depois do imposto.
2. **Quem escolheu a taxa, e quando?** Se foi quem pediu o dinheiro, ou se ninguém lembra, a conta ainda não começou.
3. **O que precisa ser verdade para isto dar zero?** A resposta é o que a equipe deve ir verificar.

A taxa que zera o VPL parece responder à terceira pergunta sozinha. Em [aula:tir] você vê quando ela responde e quando engana.
