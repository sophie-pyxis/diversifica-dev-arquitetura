# ideia
## Completo quer dizer que outra pessoa consegue refazer o caminho
A palavra "completo" engana. Ela sugere um formulário com todos os campos preenchidos. Existe um sentido mais útil, e dá para testar.

::: definicao Registro completo
Um registro de decisão é completo quando uma pessoa competente, que não participou, consegue fazer uma de duas coisas usando só o texto: chegar à mesma escolha, ou apontar a frase exata de que discorda.
:::

A definição é desta aula. Repare no que ela não pede. Não pede que a pessoa concorde. Não pede que a escolha tenha sido boa. Pede que o desacordo tenha **endereço**: "aceito tudo, menos que a tabela erre setenta vezes por ano". Com um endereço, a conversa dura dez minutos. Sem ele, recomeça do zero.

Da definição sai também o que cortar. Tire uma frase e pergunte se a pessoa ainda refaz o caminho. Se refaz, a frase era enfeite ou pertencia a outro documento. O texto certo é o menor que ainda passa no teste.

A aula [aula:adr] explicou por que registrar e o que cada parte guarda. Aqui o trabalho é outro: **construir** um registro inteiro, da primeira conversa à condição de revisão, e mostrar de onde sai cada número.

## Um registro é um argumento, e de um tipo particular
Três opções, prós, contras, escolha. Que tipo de raciocínio é esse? Ele não prova nada, no sentido da matemática. Todas as linhas podem ser verdadeiras, e alguém sensato ainda pode preferir outra opção.

A lógica informal, área da filosofia que estuda argumentos do dia a dia, tem um nome para isso. Um argumento **condutivo** acumula razões que, sozinhas, não decidem. Ele é bom quando junta razões suficientes para apoiar a conclusão, sem prová-la de modo definitivo [@groarke2026, seção 4.1]. A ideia tem críticos, e a própria enciclopédia os cita. Mesmo assim, descreve um ADR melhor do que a palavra "prova".

Duas ferramentas dessa área servem direto.

A primeira é um teste com três perguntas para cada razão [@groarke2026, seção 4.1]:

| pergunta | aplicada a "divergiram 14 vezes no ano" |
|---|---|
| é aceitável? | alguém pode conferir a contagem? |
| é relevante? | divergência tem a ver com *onde* o frete é calculado? |
| é suficiente? | 14 vezes custa mais do que manter um serviço no ar? |

A terceira pergunta é a que mais falta nos registros. Um fato pode ser verdadeiro e pertinente e ainda ser pequeno demais para sustentar a escolha.

A segunda ferramenta é uma distinção do filósofo Ralph Johnson. Um conjunto de razões a favor de uma conclusão é o núcleo de um argumento. Ele só fica inteiro quando lida com os outros pontos de vista e com as objeções [@groarke2026, seção 3]. Em um ADR, essa segunda camada tem um lugar certo: **as opções recusadas**. Sem elas, o que existe é um conjunto de elogios.

## Deliberar, persuadir, negociar
O mesmo texto pode servir a conversas diferentes, e cada uma tem regras próprias. Douglas Walton e Erik Krabbe separaram sete tipos de diálogo, pelo objetivo de quem participa [@groarke2026, seção 3]. Três deles disputam a página de um ADR:

| tipo | a pergunta de fundo | o que conta como bom comportamento |
|---|---|---|
| deliberação | o que devemos fazer? | trazer o que pesa contra a própria preferência |
| persuasão | como convenço você? | escolher os melhores argumentos do meu lado |
| negociação | o que cada um leva? | proteger o próprio interesse sem mentir |

As duas primeiras colunas resumem a fonte. A terceira é leitura da aula.

Um registro que ajuda o futuro é de **deliberação**. O mesmo documento, usado para conseguir verba, vira de persuasão: as opções recusadas encolhem, e o custo da escolhida vai para uma nota. Usado para dividir trabalho entre áreas, vira de negociação, e aí o que falta é dizer quem cedeu o quê.

Nenhum dos três é desonesto. O problema é a **troca sem aviso**. Quem lê uma peça de persuasão achando que é uma deliberação confia demais. Se você precisa convencer alguém, escreva outro texto, com outro nome, e aponte para o registro.

## A decisão inteira em uma frase
Antes da página, vale tentar a frase. Olaf Zimmermann propôs um formato de seis peças que ele chama de Y, porque o desenho lembra a letra e a pronúncia lembra "why" [@zimmermann2020]. Com o caso da cooperativa:

::: exemplo O frete em seis peças
**No contexto** do cálculo do frete no aplicativo, no site e no balcão, **diante da** necessidade de mostrar o mesmo valor nos três, **decidimos por** um serviço único de frete, **e deixamos de lado** a regra copiada em cada canal e a tabela de preços do dia, **para obter** um valor só por entrega, **aceitando que** os três canais passam a depender do serviço.
:::

O formato nasceu de uma queixa. Gestores que patrocinavam um projeto não queriam ler documentos longos e pediram cada decisão em um único slide [@zimmermann2020]. A frase funciona como rascunho e como resumo. Como registro, falta a ela o que permite conferir: quem, quando, quanto e o que faria voltar atrás.

Use-a como **teste de entrada**. Se a equipe não consegue completar "e deixamos de lado", ainda não há decisão para registrar. Se não consegue completar "aceitando que", ninguém procurou o preço.

## De onde vem a regra das três opções
"Traga três opções" circula como sabedoria de escritório. Vale ver o que há por trás, porque a origem diz quando a regra serve.

**A lei ambiental chegou primeiro.** No Brasil, uma resolução de 1986 manda que o estudo de impacto contemple todas as alternativas de tecnologia e de local, e que as compare com a hipótese de **não executar o projeto** [@conama1986, art. 5º]. Nos Estados Unidos, a lei pede uma faixa razoável de alternativas, que sejam viáveis e atendam ao propósito, com análise do que acontece se nada for feito [@usc4332].

**A compra pública também.** A lei brasileira de licitações define o levantamento de mercado como a análise das alternativas possíveis, com justificativa técnica e econômica da escolha [@lei14133, art. 18, § 1º, V].

**O tesouro britânico dá um número.** O guia de avaliação de projetos de 2026 recomenda uma lista final de **cerca de cinco** opções. O motivo declarado é que quem decide receba escolhas de verdade, e não um resultado definido de antemão. Entre as cinco estão a situação atual, que entra sempre, mesmo sem cumprir o objetivo, e uma opção mínima, que cumpre o objetivo e para ali [@greenbook2026, p. 26].

```svg alt="Quatro cartões com o que cada regra pede: Brasil 1986, todas as alternativas e não fazer; Estados Unidos, faixa razoável e não fazer; Brasil 2021, alternativas possíveis com justificativa; Reino Unido 2026, cerca de cinco, com a situação atual" legenda="Quatro regras públicas, de áreas diferentes. Três delas obrigam a comparar com deixar como está, e uma só dá um número."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><rect x="12" y="12" width="376" height="68" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="26" y="35" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Brasil, 1986: impacto ambiental</text><text x="26" y="55" font-size="15" text-anchor="start" fill="#e6edf3">todas as alternativas</text><text x="26" y="73" font-size="15" text-anchor="start" fill="#b9c5d2">compara com não executar a obra</text><rect x="12" y="92" width="376" height="68" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="26" y="115" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">Estados Unidos: impacto ambiental</text><text x="26" y="135" font-size="15" text-anchor="start" fill="#e6edf3">uma faixa razoável de alternativas</text><text x="26" y="153" font-size="15" text-anchor="start" fill="#b9c5d2">analisa o que ocorre se nada for feito</text><rect x="12" y="172" width="376" height="68" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="26" y="195" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">Brasil, 2021: compra pública</text><text x="26" y="215" font-size="15" text-anchor="start" fill="#e6edf3">as alternativas possíveis</text><text x="26" y="233" font-size="15" text-anchor="start" fill="#b9c5d2">justificativa técnica e econômica</text><rect x="12" y="252" width="376" height="68" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="26" y="275" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">Reino Unido, 2026: projetos públicos</text><text x="26" y="295" font-size="15" text-anchor="start" fill="#e6edf3">cerca de cinco opções</text><text x="26" y="313" font-size="15" text-anchor="start" fill="#b9c5d2">a situação atual entra sempre</text></svg>
```

Nenhuma dessas regras diz "três". O número é um acordo prático para uma decisão pequena: a situação atual, a ideia preferida e uma rival séria. É o mínimo que impede a pergunta "sim ou não?" de se disfarçar de escolha.

E mais opções ajudam? Há pistas, de qualidades diferentes. Paul Nutt estudou 356 decisões em organizações de médio e grande porte nos Estados Unidos e no Canadá. Relatou que metade fracassou, e ligou os fracassos a gestores que impunham a solução, limitavam a busca de alternativas e usavam poder para executá-la [@nutt1999]. John Ruple e Mark Capone analisaram estudos de impacto de campos de petróleo e gás em quatro estados americanos: os que consideraram mais alternativas terminaram com reduções maiores do impacto ambiental [@ruple2016].

Os dois estudos mostram associação. Uma equipe com tempo, dinheiro e abertura provavelmente estuda mais opções **e** decide melhor por outros motivos. Lemos os resumos desses dois trabalhos, e não os textos completos. A seção "Veja acontecer" traz um argumento que não depende deles.

## Ficar como está é uma opção e também uma régua
A primeira opção do ADR 12 é a regra copiada nos três canais. É o que a cooperativa já faz. Ela cumpre dois papéis que convém separar.

Como **opção**, pode vencer. Se as divergências custarem pouco, a melhor decisão é não construir nada, e registrar isso evita que a ideia volte todo semestre.

Como **régua**, dá sentido às outras. "O serviço custa 15.600 por ano" não diz nada sozinho. "Custa 15.600, e as divergências custam 30.240" diz. Os britânicos levam a situação atual até o fim da análise exatamente por isso, como ponto de comparação [@greenbook2026, p. 26].

Um cuidado: "como está" não quer dizer "como está hoje". Quer dizer o que acontece **daqui para a frente** se ninguém agir. Se a cooperativa vai abrir um quarto canal em agosto, a regra copiada passará a ter quatro cópias. É esse futuro que entra na comparação.

## O que a medicina aprendeu sobre dar opções a alguém
Quem escreve um ADR decide o que outra pessoa vai saber. Médicos vivem esse problema com consequências maiores, e um tribunal já desenhou a regra.

Em 2015, a Suprema Corte do Reino Unido julgou o caso de uma gestante com diabetes. A médica reconhecia um risco de 9% a 10% de uma complicação no parto normal e não o mencionou. A explicação dela foi que, na sua avaliação, o risco de um problema *grave* para o bebê era muito pequeno [@montgomery2015]. O tribunal decidiu que há um dever de cuidar para que a paciente conheça os riscos relevantes do tratamento recomendado **e as alternativas razoáveis**. Relevante é o que uma pessoa na posição dela consideraria importante, ou o que se sabe que ela, em particular, consideraria [@montgomery2015, § 87].

O mesmo julgamento acrescenta o limite. O dever não se cumpre despejando informação técnica sobre a paciente, e menos ainda pedindo de rotina uma assinatura em um formulário [@montgomery2015, § 90].

Traduzido para um registro, com a ressalva de que a comparação é da aula e não do tribunal:

- **O critério do que incluir é de quem lê.** O balcão da cooperativa se importa com "o que eu digo ao cliente quando o serviço cair?". Se o registro só fala de latência, omitiu o risco relevante para ele.
- **Omitir de boa-fé continua sendo omitir.** "Achei que não era grave" é uma decisão tomada no lugar da outra pessoa.
- **Vinte páginas não informam mais do que uma.** Informam menos.

# imagine
## O que a ata do portão acerta
A segunda ata tem cinco linhas e trabalha pelo prédio porque traz três coisas: o que havia para escolher, a razão que desempatou e o sinal de que a escolha venceu. Repare no "mais caro". Quem escreveu registrou o ponto fraco da própria decisão, e é ele que evita a acusação dois anos depois.

A razão, "porque abre na falta de luz", também é boa de um jeito discreto. Ela é um fato sobre o portão ligado a uma necessidade do prédio. Se alguém instalar um gerador, a razão desaparece, e dá para ver que desapareceu.

## Onde ela engana
**Orçamentos já chegam comparáveis.** Três fornecedores respondem ao mesmo pedido. Em arquitetura, as opções nascem tortas: uma é um produto, outra é um jeito de organizar o time, a terceira é um boato ouvido em uma palestra. Colocá-las na mesma régua é a maior parte do trabalho, e a ata não mostra isso.

**O portão tem preço de catálogo.** O custo de um serviço de frete é uma estimativa feita por quem quer construí-lo.

**A ata não diz quem faltou.** Talvez a moradora que usa cadeira de rodas tivesse pedido uma quarta opção, com abertura automática. A lista de opções parece neutra e já é uma decisão. Voltaremos a isso.

**A condição "2 mil por ano" foi escolhida por quem?** Pode ser metade do preço de um portão novo, e então faz sentido. Pode ser um número que soou bem. A ata não conta, e daqui a dois anos alguém vai discutir se 1.900 é "quase". Um limite com a conta ao lado acaba com essa discussão. Na seção "Veja acontecer", ele sai da comparação entre as opções.

# preveja
## Quantas opções um documento oficial costuma ter?
A lei brasileira exige, desde 1986, que o estudo ambiental compare alternativas e inclua a hipótese de não fazer a obra. Antes de ler os números, faça a sua previsão: em 57 estudos de linhas de transmissão de energia, quantos trouxeram a opção de não construir?

Karen Guimarães respondeu em uma dissertação na Universidade Federal de Itajubá, com estudos que estão no repositório público do Ibama. Foram **14** [@guimaraes2024, p. 65]. Os outros 43, três em cada quatro, deixaram de fora uma parte obrigatória [@guimaraes2024, p. 61].

O resto do retrato interessa a quem escreve registros:

- Em média, havia 2,6 opções de trajeto por estudo [@guimaraes2024, p. 62]. Em 48 deles, o número era dois ou três [@guimaraes2024, p. 64].
- Só 14 compararam opções de tecnologia. E, nesses, eram sempre duas [@guimaraes2024, p. 64].
- Só 3 dos 57 trouxeram as três famílias: não fazer, outro trajeto, outra tecnologia [@guimaraes2024, p. 65].
- A opção de não fazer, quando aparecia, vinha **sempre por último** [@guimaraes2024, p. 66]. Só 5 dos 57 a trataram como uma possibilidade real [@guimaraes2024, p. 74].

```svg alt="Barras com a contagem em 57 estudos: outro trajeto 56, outra tecnologia 14, não construir 14, não construir levada a sério 5" legenda="Cada barra conta, entre 57 estudos, quantos trouxeram aquele tipo de opção. A diferença entre as duas últimas barras é a distância entre citar e analisar."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="16" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Outro trajeto</text><rect x="16" y="33" width="330" height="20" rx="4" fill="#1b2430"/><rect x="16" y="33" width="324" height="20" rx="4" fill="#6aaeff"/><text x="356" y="49" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">56</text><text x="16" y="78" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Outra tecnologia</text><rect x="16" y="85" width="330" height="20" rx="4" fill="#1b2430"/><rect x="16" y="85" width="81" height="20" rx="4" fill="#c084fc"/><text x="356" y="101" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">14</text><text x="16" y="130" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Não construir</text><rect x="16" y="137" width="330" height="20" rx="4" fill="#1b2430"/><rect x="16" y="137" width="81" height="20" rx="4" fill="#facc15"/><text x="356" y="153" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">14</text><text x="16" y="182" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Não construir, levado a sério</text><rect x="16" y="189" width="330" height="20" rx="4" fill="#1b2430"/><rect x="16" y="189" width="29" height="20" rx="4" fill="#fb8b8b"/><text x="356" y="205" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">5</text><text x="16" y="250" font-size="15" text-anchor="start" fill="#b9c5d2">de 57 estudos de linhas de transmissão</text></svg>
```

O padrão tem uma explicação que não depende de má vontade. A autora aponta que a necessidade da linha e boa parte do projeto são definidas em etapas de planejamento anteriores ao licenciamento [@guimaraes2024, p. 63]. Quando o estudo começa, a grande decisão já foi tomada. **As opções que sobram são variações da escolha.**

Reconheça o mesmo desenho em uma equipe de software. "Vamos usar uma fila. Alternativa 1: a fila do fornecedor X. Alternativa 2: a do fornecedor Y." Há duas opções na página e nenhuma sobre o que importava, usar fila ou não.

Outra pesquisa, com estudos de vários tipos de obra no estado de São Paulo, encontrou uma proporção diferente. Natália Mattos, da USP, relata que cerca de 23% não traziam a hipótese de não executar, e que cerca de 46% não apresentavam nenhuma alternativa de local [@mattos2019, p. 90]. A distância entre 75% e 23% avisa que o número depende do setor, do órgão e do período. As duas concordam em outro ponto: quando a opção de não fazer aparece, costuma vir rasa.

## A opção atual ganha pontos só por ser a atual
Em 1988, William Samuelson e Richard Zeckhauser mostraram que as pessoas escolhem mais uma opção quando ela é descrita como a situação atual. Em 2021, uma equipe repetiu quatro cenários do estudo original com 311 e 316 participantes, com o plano registrado antes. O efeito apareceu em três dos quatro. No cenário da cor de um carro, quase não apareceu [@xiao2021, p. 1].

Em um dos cenários, o de dividir um orçamento, a menor razão de chances entre "esta é a atual" e "a atual é outra" foi 2,47, com intervalo de 95% entre 1,37 e 4,44 [@xiao2021, p. 9]. Em palavras: chamar a opção de atual aumentou bastante a procura por ela. São pessoas em um questionário na internet, com dinheiro imaginário. Uma equipe que sofre com a regra copiada toda semana pode ter a reação contrária.

A lição para a página é de redação. Descreva a situação atual com o mesmo formato das outras: o que ganha, o que custa, em números. Não a chame de "manter a dor atual" nem de "opção segura". As duas expressões votam.

## "Provavelmente" não diz quanto
A consequência "provavelmente haverá mais chamados no balcão" parece clara. Bonnie Wintle e colegas mediram o quanto não é. Em um experimento com 924 pessoas, elas leram frases com termos como "improvável" e "muito provável". Sem ajuda, a faixa que as pessoas imaginavam coincidia com a pretendida em 32%, em média. Uma tabela de equivalências a um clique de distância ajudou pouco. O que funcionou foi pôr a **faixa entre parênteses, na própria frase**: 66% [@wintle2019].

O estudo foi feito com o público geral e com frases de relatórios de inteligência, com verba de um órgão da área. Mesmo assim, a mudança custa cinco caracteres. Escreva "provavelmente (60% a 80%)". Quem discordar vai discordar do número, e isso já é uma conversa melhor.

## A previsão que mais falha é a do próprio escolhido
Peça a uma equipe que estime as três opções e escolha a melhor. Um ano depois, compare a escolhida com o que se prometeu dela. Na média, ela terá ficado abaixo, **mesmo que ninguém tenha exagerado**. Parece azar. É aritmética, e a próxima seção mostra a conta.

# rodar
## De onde sai o número 40
O ADR 12 manda rever se o serviço parar mais de 40 minutos em um mês. Por que 40, e não 30 ou 120? Em muitos registros, o número do gatilho é um palpite redondo. Aqui ele sai de uma conta, e a conta usa os custos que já estão nas opções.

Os valores são inventados. Cada divergência afeta 120 pedidos, e corrigir cada um custa R\$ 18 entre devolução e atendimento. O serviço custa R\$ 900 por mês para operar, mais R\$ 4.800 por ano para pagar a construção. Cada minuto parado custa R\$ 30 em pedidos perdidos. A tabela do dia custa R\$ 1.200 por ano. Nos 70 dias em que a chuva muda o preço à tarde, 25 pedidos saem com valor errado.

O serviço soma três parcelas: 12 × 900 = 10.800 para operar, 4.800 da construção e 12 × 30 = 360 por ano para cada minuto parado por mês. A regra copiada custa 14 × 120 × 18 = 30.240. A tabela custa 1.200 + 70 × 25 × 18 = 32.700. Em reais por ano:

| minutos parados por mês | regra copiada | serviço único | tabela do dia |
|---|---|---|---|
| 0 | 30.240 | 15.600 | 32.700 |
| 12 | 30.240 | 19.920 | 32.700 |
| 30 | 30.240 | 26.400 | 32.700 |
| 40 | 30.240 | 30.000 | 32.700 |
| 41 | 30.240 | 30.360 | 32.700 |
| 60 | 30.240 | 37.200 | 32.700 |

O empate com a regra copiada sai em uma linha: (30.240 − 15.600) ÷ 360 = 14.640 ÷ 360 = **40,7 minutos por mês**.

Leia por coluna. A regra copiada custa sempre o mesmo. A tabela também. Só o serviço muda com o tempo parado, e cruza a linha da regra copiada um pouco depois de 40 minutos por mês.

**O gatilho é o ponto em que a escolhida empata com a segunda colocada.** Ele não veio de um manual de operações. Veio da comparação. Por isso a última linha do registro só pode ser escrita depois que os custos das opções estão na página.

```svg alt="Gráfico do custo por ano conforme os minutos parados por mês: a linha do serviço sobe de 15,6 mil e cruza a linha da regra copiada, em 30,2 mil, aos 41 minutos; a tabela fica em 32,7 mil" legenda="Na horizontal, minutos parados por mês. Na vertical, custo por ano em milhares. À esquerda do cruzamento o serviço é o mais barato. À direita, a regra copiada passa a ser."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M64 36V232H372" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="56" y="237" font-size="15" text-anchor="end" fill="#b9c5d2">10 mil</text><text x="56" y="167" font-size="15" text-anchor="end" fill="#b9c5d2">20 mil</text><text x="56" y="97" font-size="15" text-anchor="end" fill="#b9c5d2">30 mil</text><text x="64.0" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">0</text><text x="162.0" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">20</text><text x="260.0" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">40</text><text x="358.0" y="252" font-size="15" text-anchor="middle" fill="#b9c5d2">60</text><path d="M64 73H358" stroke="#facc15" stroke-width="3" stroke-dasharray="4 5"/><path d="M64 90H358" stroke="#94a3b8" stroke-width="3" stroke-dasharray="12 5"/><path d="M64 193L358 42" stroke="#34d399" stroke-width="4"/><path d="M263 90V232" stroke="#f472b6" stroke-width="2" stroke-dasharray="3 4"/><circle cx="263" cy="90" r="7" fill="#f472b6"/><text x="72" y="64.09999999999997" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">tabela do dia</text><text x="72" y="110.32000000000002" font-size="15" text-anchor="start" fill="#cbd5e1" font-weight="700">regra copiada</text><text x="132.60000000000002" y="196.8" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">serviço único</text><text x="271.43000000000006" y="214" font-size="15" text-anchor="start" fill="#f472b6" font-weight="700">41 minutos</text><text x="218" y="276" font-size="15" text-anchor="middle" fill="#b9c5d2">minutos parados por mês</text></svg>
```

## As outras duas condições saem do mesmo lugar
A parte de arquitetura desta aula dá três motivos para rever: o tempo parado, sobrar um canal só e o preço passar a ser fixo no mês. Confira cada um na conta, no papel ou em uma planilha.

- **Um canal só.** Troque as 14 divergências por 0. Sem três cópias, não há divergência, e a regra copiada custa zero.
- **Preço fixo no mês.** Troque os 70 dias de chuva por 0. A tabela passa a custar 1.200 e vence com folga.

Cada condição é um número que, mudando, troca a primeira colocada. Dá para fazer isso com todas de uma vez.

## Qual número decide de verdade?
A comparação entre o serviço e a regra copiada depende de sete números. Para cada um, com os outros parados, procuramos o valor em que a vantagem do serviço chega a zero.

Hoje o serviço está na frente por 30.240 − 19.920 = 10.320 reais por ano. A pergunta, para cada número, é quanto ele precisa mudar para comer essa vantagem. Dois exemplos feitos à mão:

- **Divergências.** Cada uma custa 120 × 18 = 2.160. A regra copiada empata com o serviço em 19.920 ÷ 2.160 = 9,2 divergências por ano.
- **Operação.** Cada real a mais por mês custa 12 por ano. A vantagem some com 10.320 ÷ 12 = 860 reais a mais por mês, ou seja, em 900 + 860 = 1.760.

Os sete, com a mesma conta:

| número | hoje | vira em | quantas vezes o de hoje |
|---|---|---|---|
| divergências por ano | 14 | 9,2 | 0,7 |
| pedidos por divergência | 120 | 79 | 0,7 |
| correção por pedido, em reais | 18 | 11,9 | 0,7 |
| operação por mês, em reais | 900 | 1.760 | 2,0 |
| construção por ano, em reais | 4.800 | 15.120 | 3,1 |
| minutos parados por mês | 12 | 40,7 | 3,4 |
| perda por minuto, em reais | 30 | 101,7 | 3,4 |

A última coluna diz quantas vezes o número precisa crescer ou encolher para virar a decisão. Perto de 1 é frágil. Longe de 1 é folgado.

O resultado contraria a intuição do registro. A equipe se preocupa com o tempo parado, que precisaria mais do que **triplicar**. A decisão depende muito mais do tamanho do problema: se as divergências forem 9 por ano, e não 14, a regra copiada empata. O mesmo vale para os 120 pedidos e para os R\$ 18.

Daí saem duas tarefas diferentes, que costumam ser confundidas:

- **Antes de aceitar**, confira os números frágeis. Alguém contou as 14 divergências, ou é a lembrança de quem mais sofreu com elas? Uma hora nas notas de devolução vale mais aqui do que uma semana estudando disponibilidade.
- **Depois de aceitar**, vigie o que ainda dá para ver. Com o serviço no ar, as divergências somem, e ninguém mais consegue contá-las. O problema que justificou a decisão ficou invisível por causa dela. Sobra vigiar o custo, que é o tempo parado.

O segundo ponto explica um mal-estar comum. Dois anos depois, alguém olha o serviço, vê só o custo e pergunta para que serve. **O contexto do registro é a única prova de que o problema existiu.**

O método tem um limite: mexe em um número por vez. Se três deles estiverem um pouco errados na mesma direção, a virada chega antes. Com 12 divergências, 105 pedidos e R\$ 16, todos perto dos valores usados, a regra copiada custa 20.160, contra 19.920 do serviço. É um empate.

A aula [aula:tradeoff] faz a conta parecida para pesos e notas. A diferença é que aqui a unidade é dinheiro, e o ponto de virada pode ser medido na operação.

## O gatilho dispara à toa com que frequência?
A conta do empate usa uma **média** por mês. O gatilho olha **um mês**. As duas coisas parecem iguais e não são. Um serviço bom, com média de 20 minutos, pode ter um mês ruim.

Para saber com que frequência, suponha paradas que chegam ao acaso, 1,6 por mês em média, com duração que também muda. É um modelo comum e simplificado, com números inventados.

Comece pelo serviço bom, com paradas de 12,5 minutos em média: 1,6 × 12,5 = 20 minutos por mês. Para cada número de paradas, multiplique a chance de o mês ter aquele número pela chance de elas somarem mais de 40 minutos.

| paradas no mês | chance de acontecer | chance de somarem mais de 40 | as duas juntas |
|---|---|---|---|
| nenhuma | 20,2% | 0% | 0% |
| 1 | 32,3% | 4,1% | 1,3% |
| 2 | 25,8% | 17,1% | 4,4% |
| 3 | 13,8% | 38,0% | 5,2% |
| 4 | 5,5% | 60,3% | 3,3% |
| 5 ou mais | 2,4% | cerca de 81% | 1,9% |

A última coluna soma 1,3 + 4,4 + 5,2 + 3,3 + 1,9 = 16,1%. Perto de 16% dos meses passam do limite. Em um ano, a chance de **nenhum** passar é 0,84 multiplicado por si mesmo 12 vezes, cerca de 12%. Logo, a chance de ao menos um alarme é de 88%.

A mesma conta, com paradas duas vezes mais longas, dá a segunda linha:

| média do serviço por mês | um mês acima de 40 | algum mês em 12 |
|---|---|---|
| 20 minutos | 16% | 88% |
| 40 minutos | 38% | mais de 99% |

Um serviço que para 20 minutos por mês em média, metade do limite, passa de 40 em um de cada seis meses. Em nove de cada dez anos, mais ou menos, o alarme toca ao menos uma vez.

O gatilho está errado? Depende do que ele manda fazer. "Rever" quer dizer abrir a conta de novo, e isso custa uma hora. "Trocar de solução" seria outra história. A frase do registro precisa dizer qual das duas. Se a revisão for cara, use a média de três meses, que oscila menos. A aula [aula:discordar] calcula os dois erros de um alarme, tocar à toa e tocar tarde.

## Quanto vale a terceira opção
Volte à regra das três opções, agora com uma conta. Suponha que as opções possíveis variem em valor e que a equipe as estime com algum erro. Ela escolhe a de maior nota. O que muda quando a lista cresce?

Repetimos essa escolha 40 mil vezes, por sorteio, para cada tamanho de lista. As opções valem 100 em média e diferem entre si com desvio de 10. A estimativa erra com desvio de 15. Os números são inventados, e a tabela traz as médias:

| opções comparadas | prometido, a nota da vencedora | entregue, o valor verdadeiro | decepção |
|---|---|---|---|
| 1 | 100 | 100 | 0 |
| 2 | 110 | 103 | 7 |
| 3 | 115 | 105 | 11 |
| 5 | 121 | 106 | 14 |
| 8 | 126 | 108 | 18 |

A decepção foi calculada antes do arredondamento: com três opções, 115,29 − 104,75 = 10,54.

Dá para ver o efeito com dados de jogo. Suponha três opções que valem exatamente 100. A nota de cada uma é 100 mais o resultado de um dado, menos 3,5, que é a média do dado. Jogue três vezes e fique com a maior nota. Repita umas vinte vezes. O maior de três dados dá perto de 5 em média, então a vencedora promete cerca de 101,5 e entrega 100.

A coluna "entregue" é o valor verdadeiro da opção escolhida. Com uma opção só, vale 100 em média. Com duas, 103. Com três, 105. Com oito, 108. **Cada opção a mais ajuda, e ajuda menos do que a anterior.** Passar de uma para três rende 5 pontos. Passar de três para oito rende mais 3, com cinco análises a pagar.

Isso apoia a regra prática por um caminho diferente dos estudos: três opções sérias capturam boa parte do ganho. Também mostra quando ela não vale. Se analisar uma opção custa meio dia e a decisão dura dez anos, oito é pouco. Se as opções diferem quase nada entre si, uma já serve.

O modelo supõe que as opções são sorteadas de forma independente. Três versões da mesma ideia contam como pouco mais do que uma. Foi o que aconteceu nos estudos ambientais com três trajetos e nenhuma pergunta sobre a obra.

## A maldição de quem escolhe o melhor
Agora olhe a coluna "prometido", que é a nota da vencedora. Ela cresce mais depressa do que a entrega. Com três opções, a equipe espera 115 e recebe 105.

Ninguém mentiu. As estimativas acertam na média. O problema está no **ato de escolher a maior**: a vencedora costuma ser uma opção boa e, ao mesmo tempo, uma opção que teve sorte na estimativa. James Smith e Robert Winkler descreveram o efeito em 2006 e o chamaram de maldição de quem otimiza [@smith2006]. Há uma prova curta.

::: teorema Decepção média da escolhida
Sejam $\mu_1, \dots, \mu_n$ os valores verdadeiros das opções e $V_1, \dots, V_n$ estimativas sem viés, com $\mathbb{E}[V_i] = \mu_i$. Seja $i^*$ a opção de maior estimativa. Então
$$ \mathbb{E}[\mu_{i^*} - V_{i^*}] \le 0 $$
Em média, a escolhida vale no máximo o que se estimou dela.
:::

::: demonstracao
Seja $j$ a opção de maior valor verdadeiro. Ela é fixa: não depende do sorteio das estimativas.

Como $j$ tem o maior valor, $\mu_{i^*} \le \mu_j$. Como $i^*$ tem a maior estimativa, $V_{i^*} \ge V_j$. Subtraindo,
$$ \mu_{i^*} - V_{i^*} \le \mu_j - V_j $$
Isso vale em qualquer sorteio. Tirando a média dos dois lados, o direito vira $\mu_j - \mathbb{E}[V_j] = 0$.
:::

A desigualdade fica estrita sempre que há alguma chance de a estimativa colocar outra opção à frente da melhor. É a situação de qualquer decisão que valha um registro.

```svg alt="Duas linhas conforme o número de opções: o valor prometido sobe de 100 a 126, o entregue de 100 a 108; a distância entre elas cresce" legenda="Na horizontal, quantas opções foram comparadas. A linha de cima é o que a equipe esperava da vencedora. A de baixo, o que recebeu. A distância é a decepção média."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><path d="M52 34V222H372" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="44" y="215" font-size="15" text-anchor="end" fill="#b9c5d2">100</text><text x="44" y="155" font-size="15" text-anchor="end" fill="#b9c5d2">110</text><text x="44" y="95" font-size="15" text-anchor="end" fill="#b9c5d2">120</text><text x="66" y="243" font-size="15" text-anchor="middle" fill="#b9c5d2">1</text><text x="106" y="243" font-size="15" text-anchor="middle" fill="#b9c5d2">2</text><text x="146" y="243" font-size="15" text-anchor="middle" fill="#b9c5d2">3</text><text x="226" y="243" font-size="15" text-anchor="middle" fill="#b9c5d2">5</text><text x="346" y="243" font-size="15" text-anchor="middle" fill="#b9c5d2">8</text><polygon points="66,210 106,149 146,118 226,84 346,56 346,163 226,171 146,182 106,191 66,210" fill="#facc15" fill-opacity=".13"/><polyline points="66,210 106,149 146,118 226,84 346,56" fill="none" stroke="#facc15" stroke-width="4" stroke-dasharray="9 5"/><polyline points="66,210 106,191 146,182 226,171 346,163" fill="none" stroke="#34d399" stroke-width="4"/><circle cx="66" cy="210" r="5" fill="#facc15"/><circle cx="106" cy="149" r="5" fill="#facc15"/><circle cx="146" cy="118" r="5" fill="#facc15"/><circle cx="226" cy="84" r="5" fill="#facc15"/><circle cx="346" cy="56" r="5" fill="#facc15"/><circle cx="66" cy="210" r="5" fill="#34d399"/><circle cx="106" cy="191" r="5" fill="#34d399"/><circle cx="146" cy="182" r="5" fill="#34d399"/><circle cx="226" cy="171" r="5" fill="#34d399"/><circle cx="346" cy="163" r="5" fill="#34d399"/><text x="190" y="74" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">prometido</text><text x="250" y="205.29783693843592" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">entregue</text><text x="272" y="136" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">decepção</text><text x="212" y="268" font-size="15" text-anchor="middle" fill="#b9c5d2">opções comparadas</text></svg>
```

O que fazer na página? Três coisas, todas baratas.

**Desconte a vencedora.** No modelo do sorteio, há uma regra exata. O valor esperado de uma opção, dada a nota $v$, é $100 + \frac{10^2}{10^2 + 15^2}(v - 100)$. A fração vale 0,31. Uma nota 115 vira 104,6. Fora do modelo, a fração não é conhecida. A direção é: quanto pior a estimativa, mais perto da média você deve ficar.

**Escreva a consequência como faixa, e não como a nota da reunião.** "Entre 16 e 27 mil por ano" sobrevive ao primeiro ano. "Vai custar 15.600" não.

**Desconfie de vitórias apertadas entre muitas opções.** É onde a sorte pesa mais.

E uma observação para quem lê um registro antigo. Se a escolhida rendeu menos do que o prometido, isso, sozinho, **não prova** que a escolha foi ruim nem que alguém inflou os números. As recusadas também teriam decepcionado, se escolhidas pelo mesmo caminho.

# linhas
## Como a página nasce: cinco rascunhos em uma semana
O texto pronto esconde a ordem em que foi escrito. Ninguém começa pelo título e termina no gatilho. O caso da cooperativa, reconstruído, tem esta sequência:

| dia | o que Ivo e Dandara tinham | o que faltava |
|---|---|---|
| 2 de março | "precisamos de um serviço de frete" | o problema |
| 3 de março | 14 divergências no ano, contadas nas reclamações | as opções |
| 5 de março | três opções, uma delas trazida pelo balcão | os custos |
| 9 de março | custos lado a lado, na mesma unidade | a revisão |
| 10 de março | a página inteira | aceitar e datar |

Repare no primeiro dia. A conversa começou pela **solução**, como quase sempre. Não há mal nisso, desde que alguém pergunte "que problema isso resolve?" antes de a solução virar título. A linha do contexto foi a segunda a ser escrita e a primeira a ser lida.

## Linha 1: o título diz a escolha, e não o assunto
"Calcular o frete em um serviço único" informa quem só lê a lista de arquivos. "Frete" não informa. Michael Nygard recomenda uma expressão nominal curta [@nygard2011]. Martin Fowler pede um nome que capture a decisão [@fowler2026]. Os dois formatos funcionam quando a **opção escolhida** aparece ali.

O teste é a lista. Leia só os títulos dos últimos vinte registros. Se dá para contar a história do sistema com eles, estão bons.

## Linha 2: situação, data e gente
"Aceito em 10 de março de 2026, por Dandara e Ivo." São três informações com funções diferentes. A situação diz se ainda dá para discordar. A data diz de que mundo o texto fala. Os nomes dizem a quem perguntar e quem responde.

Nome de pessoa envelhece mal: em dois anos ela muda de área. Acrescente o papel, "Dandara (operação)". O formato MADR separa ainda quem foi consultado e quem foi só informado [@madr4]. Vale a pena quando a decisão atinge gente que não decide. No caso, a equipe do balcão foi consultada, e o registro deve dizer isso. Falta à linha o **nível** da decisão, que diz quem precisava assinar. Ele muda os nomes do ADR 12, como se verá adiante.

## Linha 3: um fato que tem tamanho
"Divergiram 14 vezes no ano" pode ser conferido. O contexto completo acrescenta o que torna o número grande ou pequeno: 120 pedidos por divergência, R\$ 18 por correção, R\$ 30.240 no ano.

Esse passo muda a discussão. Antes dele, alguém diz "14 vezes é muito", e outra pessoa responde "é uma por mês, dá para viver". As duas falam do mesmo número e não discordam de nada que se possa medir. Depois dele, a pergunta passa a ser se R\$ 18 está certo.

Duas armadilhas moram aqui:

- **Contexto que já escolheu.** "Precisamos de uma fonte única de verdade para o frete" descreve a opção B e a apresenta como necessidade. Na lista de erros que mais encontrou ao revisar registros reais, Zimmermann avisa que o contexto não deve elogiar nenhuma solução [@zimmermann2026]. Compare com "os três canais mostram valores diferentes para a mesma entrega".
- **Contexto sem fronteira.** Diga o que está fora: "não tratamos aqui da tabela de comissões". A aula [aula:naoescopo] mostra como.

## Linhas 4 a 6: três opções que respondem à mesma pergunta
Opções boas são **comparáveis** e **diferentes**. As duas qualidades puxam para lados opostos.

Comparáveis quer dizer que respondem à mesma pergunta, no mesmo nível. "Serviço único", "usar a linguagem Go" e "contratar mais duas pessoas" não formam uma lista. Escreva a pergunta por cima: *onde e quando o valor do frete é calculado?* Se uma opção não a responde, pertence a outro registro.

Diferentes quer dizer que discordam em algo que importa. Para gerar opções assim, o guia britânico sugere quebrar o problema em **categorias** e variar as escolhas dentro de cada uma [@greenbook2026, p. 27]. Com o frete:

| categoria | escolha 1 | escolha 2 | escolha 3 |
|---|---|---|---|
| onde fica a regra | em cada canal | em um lugar só | em nenhum: preço fixo |
| quando se calcula | na hora | uma vez por dia | uma vez por mês |
| quem corrige a divergência | cada canal | uma equipe | o cliente reclama |

A opção A é "em cada canal, na hora". A B é "em um lugar só, na hora". A C é "em um lugar só, uma vez por dia". Olhando a tabela, aparece uma combinação que ninguém tinha dito: **uma biblioteca compartilhada**, com a regra escrita em um lugar e executada em cada canal. Ela funciona sem rede e não cria um ponto único de parada. O custo é conseguir que os três canais atualizem a versão no mesmo dia.

Essa quarta opção é séria e está fora do ADR 12. O que fazer ao percebê-la depois? Se o registro ainda é proposto, inclua. Se já foi aceito, não a enfie no texto antigo: a equipe não a considerou, e fingir o contrário falsifica o testemunho. Acrescente uma linha nova, datada: "em 4 de abril, notamos a opção da biblioteca; não foi avaliada".

## Os dois verbos de cada opção
Cada opção ganha uma linha com o que ganha e o que custa. A disciplina está em usar **os mesmos critérios** para todas. Um jeito prático é desenhar uma tabela e proibir célula vazia:

| | A: copiada | B: serviço único | C: tabela do dia |
|---|---|---|---|
| valor igual nos três | não | sim | sim, até a chuva |
| funciona sem rede | sim | não, usa estimativa | sim |
| custo por ano | 30.240 | 19.920 | 32.700 |
| quem opera | ninguém | a equipe de Ivo | quem publica a tabela |

Célula vazia é uma pergunta que alguém não fez. Célula com "bom" ou "ruim" é uma opinião sem dono. A tabela não precisa ir para o registro inteira. As linhas em que as três empatam saem, porque não ajudam a escolher.

O número da opção B supõe 12 minutos parados por mês. É uma suposição da equipe, sem histórico, já que o serviço ainda não existe. O registro deve dizer "supomos 12".

## Linha 7: a decisão, com um "porque"
"Adotamos o serviço único de frete" é verificável. Alguém pode abrir o aplicativo e ver se ele chama o serviço. Falta a dobradiça que liga a escolha às opções: "**porque** a divergência custa mais do que a operação e as paradas somadas, até cerca de 40 minutos por mês".

Zimmermann lista entre os erros comuns a seção de decisão que repete o título [@zimmermann2026]. O teste é apagar o "porque" e ver se alguma informação sumiu.

Repita o nome completo da opção. A parte "Quebre de propósito" mostra o que acontece com "optamos pela segunda".

## A linha que o rascunho não tinha: o que fazemos com o custo aceito
A decisão da cooperativa inclui um cuidado: cada canal guarda o último valor por bairro e avisa que é uma estimativa. Isso não é um detalhe de construção. É a resposta ao custo principal da opção escolhida. Sem ele, os R\$ 30 por minuto parado seriam muito mais.

A regra geral: **todo custo aceito pede uma de três palavras**. *Reduzimos*, e como. *Vigiamos*, e com que número. *Suportamos*, e quem suporta. Um custo sem nenhuma das três foi listado para constar.

## Linha 8: a condição que se mede
"Rever se o serviço parar mais de 40 minutos em um mês" tem quatro peças: o que se mede, o limite, a janela de tempo e o que acontece. Falta a quinta, **quem olha**. Um gatilho sem observador nunca dispara. A aula [aula:adrvivo] continua daqui.

O gatilho avisa que a decisão deu errado. A prática da autora acrescenta a pergunta oposta: **como saberemos, em seis meses, que foi uma boa decisão?** Não disparar é pouco, porque um serviço que ninguém usa também não para. Na cooperativa, a resposta sai das notas de devolução. Com 14 divergências de 120 pedidos, eram 1.680 correções por ano, cerca de 840 por semestre. Se seis meses de serviço no ar deixarem esse número perto de zero, dentro do custo previsto, a decisão cumpriu o que prometeu. Escrita antes, a medida não pode ser escolhida depois para agradar.

```svg alt="A página do ADR 12 com oito linhas e duas ligações desenhadas: do contexto para o custo da opção A, e do custo da opção B para a condição de revisão" legenda="As curvas ligam linhas que precisam concordar. A azul une o problema ao custo de não mudar. A rosa une o custo aceito ao gatilho. Se uma ponta muda, confira a outra."
<svg viewBox="0 0 400 352" font-family="system-ui"><rect width="400" height="352" fill="#0f1419"/><rect x="60" y="10" width="280" height="332" rx="10" fill="#17202c" stroke="#475569" stroke-width="2"/><rect x="72" y="20" width="256" height="32" rx="6" fill="#0f1419" stroke="#475569" stroke-width="1.5"/><text x="84" y="41" font-size="15" text-anchor="start" fill="#e6edf3">Título</text><rect x="72" y="60" width="256" height="32" rx="6" fill="#0f1419" stroke="#475569" stroke-width="1.5"/><text x="84" y="81" font-size="15" text-anchor="start" fill="#e6edf3">Situação, data e nomes</text><rect x="72" y="100" width="256" height="32" rx="6" fill="#0f1419" stroke="#6aaeff" stroke-width="2.5"/><text x="84" y="121" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Contexto: 30.240 por ano</text><rect x="72" y="140" width="256" height="32" rx="6" fill="#0f1419" stroke="#6aaeff" stroke-width="2.5"/><text x="84" y="161" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Opção A: custa 30.240</text><rect x="72" y="180" width="256" height="32" rx="6" fill="#0f1419" stroke="#f472b6" stroke-width="2.5"/><text x="84" y="201" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Opção B: depende do serviço</text><rect x="72" y="220" width="256" height="32" rx="6" fill="#0f1419" stroke="#475569" stroke-width="1.5"/><text x="84" y="241" font-size="15" text-anchor="start" fill="#e6edf3">Opção C: erra na chuva</text><rect x="72" y="260" width="256" height="32" rx="6" fill="#0f1419" stroke="#475569" stroke-width="1.5"/><text x="84" y="281" font-size="15" text-anchor="start" fill="#e6edf3">Decisão, com porque</text><rect x="72" y="300" width="256" height="32" rx="6" fill="#0f1419" stroke="#f472b6" stroke-width="2.5"/><text x="84" y="321" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Rever se parar 40 minutos</text><path d="M72 116H42Q30 116 30 128V144Q30 156 42 156H60" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M70 156l-11 -6v12z" fill="#6aaeff"/><path d="M328 196H358Q370 196 370 208V304Q370 316 358 316H340" fill="none" stroke="#f472b6" stroke-width="3"/><path d="M330 316l11 -6v12z" fill="#f472b6"/></svg>
```

## Quanta certeza vocês têm?
Fowler sugere registrar o grau de confiança na decisão [@fowler2026]. É a linha que mais encontra resistência, porque parece fraqueza. Ela muda o que o futuro faz com o texto. "Confiança alta: os custos vêm das notas de devolução" pede um motivo forte para mexer. "Confiança média (60% a 70%): nunca operamos um serviço que três canais chamam" convida alguém com experiência a falar antes do estrago.

Diga também **de que** depende a incerteza. No caso, quase toda ela está nos 12 minutos supostos.

## Oito linhas que precisam concordar
Revisar não é procurar erro de português. É verificar se as partes contam a mesma história. Estas são as costuras que mais arrebentam:

| se o texto diz... | então precisa haver... |
|---|---|
| um problema com tamanho, no contexto | o mesmo número como custo da situação atual |
| um critério usado na decisão | esse critério em todas as opções |
| uma opção escolhida | o nome dela, igual, no título e na decisão |
| um custo na opção escolhida | o mesmo custo nas consequências |
| um custo aceito | reduzimos, vigiamos ou suportamos, com nome |
| uma suposição | um jeito de saber se ela falhou |
| um gatilho | a ligação com um custo ou uma suposição |
| alguém afetado, nas consequências | essa pessoa ou área entre as consultadas |

A última linha é a mais reveladora. Leia as consequências, anote quem piora e procure essas pessoas na linha da situação. Se o atendimento vai receber mais chamados e não foi consultado, o registro acabou de denunciar o próprio processo.

Leva três minutos e pega o tipo de erro que uma leitura corrida deixa passar, porque cada frase, sozinha, está certa.

## O que a decisão mexe fora da equipe
As oito costuras conferem o que está escrito. Falta procurar o que ninguém escreveu. Na prática da autora, um registro que atinge vários times responde a mais três perguntas antes de ser aceito. A aula [aula:adr] mostra em que nível cada exigência entra. O ADR 12 atinge três canais, então vale fazê-las:

| pergunta | o que apareceu | o que mudou na página |
|---|---|---|
| há dado pessoal? | os canais enviariam o endereço completo da entrega | o serviço recebe só o bairro, que já define o preço |
| que porta nova se abre? | qualquer programa da rede poderia consultar o serviço sem parar | só os três canais podem chamá-lo |
| quanto custa existir? | R\$ 900 por mês, com ou sem entregas | nada: já estava na conta |

Ninguém tinha sido descuidado. Ivo olhava a divergência, e Dandara, o telefone. As duas primeiras respostas cabem em uma frase das consequências, e ela está no registro abaixo.

### Quem assina o ADR 12
As três perguntas vêm do nível. No modelo em cinco níveis da autora, explicado em [aula:adr], a pergunta que o escolhe é "quem muda junto?". Aplicativo, site e balcão têm times diferentes. É nível 3, plataforma.

Na tarde de 9 de março, Dandara leu o rascunho em voz alta: "por Dandara e Ivo". Depois perguntou: "Ivo, você propôs. Você também aprova?". Ivo achou que era formalidade. "Se eu fosse contra, bastaria a minha assinatura para passar?", ela insistiu. Não bastaria, e o contrário também não. No nível 3, quem aprova é a arquitetura. A cooperativa não tem um setor com esse nome. Tem Jorge, que cuida da ligação entre os três canais, e o papel é dele. Ele leu a página em vinte minutos e fez uma pergunta só: quem mais pode chamar esse serviço?

| o que o nível 3 pede | onde está no ADR 12 |
|---|---|
| comentários abertos aos vizinhos | de 5 a 9 de março; a tabela do dia nasceu ali, no balcão |
| custo básico | R\$ 900 por mês para operar e R\$ 4.800 por ano da construção |
| superfície de ataque | só os três canais podem chamar o serviço |
| dado pessoal, que já vem do nível 2 | só o bairro sai do canal |
| aprovação da arquitetura | Jorge, com Dandara pela operação |

O nível também diz o que **não** escrever. Custo total em três anos e análise de privacidade são exigências do 4. Colocá-los aqui daria duas páginas a mais sobre um serviço de R\$ 900 por mês. O ADR 12 subiria ao 4 se a cooperativa entregasse o cálculo do frete a um fornecedor, com contrato longo: aí a volta ficaria cara, e a gerência do negócio teria de assinar.

No [adr_hub](https://github.com/sophie-pyxis/adr_hub), o projeto publicado da autora, a pergunta de Dandara é regra: o programa recusa o aceite de quem propôs, em qualquer nível. Ele não sabe, porém, que o nível 3 pede a arquitetura. Isso continua com quem lê.

## O registro inteiro
**ADR 12: calcular o frete em um serviço único**

**Nível.** 3, plataforma: três canais mudam juntos.

**Situação.** Proposto por Ivo (tecnologia). Aceito em 10 de março de 2026 por Jorge (arquitetura) e Dandara (operação). Comentários abertos de 5 a 9 de março; responderam a equipe do balcão e a do atendimento.

**Contexto.** Aplicativo, site e balcão calculam o frete com cópias da mesma regra. No último ano, os valores divergiram 14 vezes. Cada episódio afetou cerca de 120 pedidos, com R\$ 18 de correção por pedido: R\$ 30.240 no ano. O preço muda na mesma tarde quando chove, em cerca de 70 dias por ano. Fora deste registro: comissão das entregadoras e dos entregadores.

**Pergunta.** Onde e quando o valor do frete é calculado?

**Opções.** *Regra copiada em cada canal*, a situação atual: nada novo para operar; custa as divergências. *Serviço único de frete*: um valor só para todos; custa cerca de R\$ 19.920 por ano, supondo 12 minutos parados por mês, e os três canais passam a depender dele. *Tabela de preços do dia*, sugerida pelo balcão: funciona sem rede; erra nas tardes de chuva, cerca de R\$ 32.700 por ano.

**Decisão.** Adotamos o serviço único de frete, porque a divergência custa mais do que a operação e as paradas somadas.

**Consequências.** Melhora: a mesma entrega tem o mesmo preço nos três canais. Piora: uma parada atinge os três de uma vez. Reduzimos o dano guardando em cada canal o último valor por bairro, exibido como estimativa. O serviço recebe só o bairro da entrega, e só os três canais podem chamá-lo. A equipe de Ivo passa a operar mais uma peça. Esperamos entre R\$ 16 mil e R\$ 27 mil por ano.

**Confiança.** Média, de 60% a 70%. A maior dúvida é o tempo parado.

**Rever se** o serviço parar mais de 40 minutos em um mês (Ivo confere no dia 5), se sobrar um canal só ou se o preço passar a ser fixo no mês.

**Saberemos que valeu** se, seis meses depois de o serviço entrar no ar, as correções de frete caírem de cerca de 840 por semestre para menos de 40. Dandara conta nas notas de devolução.

São cerca de 360 palavras. Os números são inventados.

## Dois dias depois do aceite, alguém contou oito
O ADR 12 foi aceito em 10 de março. No dia 11, Selma, que lidera a equipe do site, leu o contexto e escreveu a Dandara: "não foram 14 divergências. Eu contei oito".

A conta do ponto de virada diz por que a mensagem importa. O serviço só vence se houver mais de 9,2 divergências por ano.

| contagem | regra copiada, por ano | serviço, por ano | quem vence |
|---|---|---|---|
| 14, de Dandara | 14 × 2.160 = 30.240 | 19.920 | o serviço, por 10.320 |
| 8, de Selma | 8 × 2.160 = 17.280 | 19.920 | a regra copiada, por 2.640 |

As duas usaram a mesma caixa de notas de devolução. Nenhuma inventou nada.

### De onde saem seis casos
Selma deixou de fora quatro diferenças de centavos, porque "arredondamento não é regra errada", e duas em que o balcão digitou o bairro errado. Foi ela quem escreveu a regra do site, há três anos. Ler "divergiram 14 vezes" em um documento da empresa soa como um defeito com o nome dela. E o serviço único tira da equipe a parte que ela mais conhece.

Dandara atende o telefone. Para quem paga dois valores, centavos também são dois valores. E ela quer o serviço, porque está cansada.

**Cada uma escolheu o critério antes de escolher o número, e mostrou só o número.** Repare que Ivo também tem interesse: a equipe dele cresce com o serviço. Ele tinha aceitado o 14 sem perguntar como foi contado.

### Combinar a contagem antes de contar
Dava para responder "já foi aceito", e o registro ficaria com um número contestado no corredor. Dava para fazer a média, 11, que não descreve nada. Jorge, que aprovou o ADR, propõe um caminho que a ciência já experimentou.

Barbara Mellers, Ralph Hertwig e Daniel Kahneman chamaram de **colaboração entre adversários**. Hertwig e Kahneman discordavam sobre um efeito. Combinaram antes que testes resolveriam a questão, e Mellers serviu de árbitra. O resultado não deu razão inteira a nenhum dos dois. No fim, os dois ainda **interpretavam** os resultados de modos diferentes [@mellers2001]. Lemos o resumo. É um caso, entre três cientistas que aceitaram participar, e conta um método, e não prova que ele funcione sempre. Vale guardar as duas metades: o teste combinado resolve o fato, e pode não resolver a leitura.

Jorge pede que as duas escrevam o critério sem abrir a caixa. Levam vinte minutos: *conta quando alguém corrigiu um valor, por uma causa que o serviço único evitaria*. Só então leem as 14 notas, cada uma sozinha.

As quatro diferenças de centavos entram, porque todas geraram correção. Os dois erros de digitação saem, porque o serviço receberia o mesmo bairro errado. São **12**. A regra copiada custa 25.920. O serviço continua vencendo, por 6.000, e não por 10.320.

O texto aceito não muda. Entra uma nota datada:

::: exemplo A nota de 13 de março
**Contagem revista.** Por critério combinado entre Dandara e Selma, são 12 divergências, e não 14. A escolha se mantém: a vantagem cai para R\$ 6.000 por ano, e a virada continua em 9,2. O ponto de partida do "saberemos que valeu" passa de 840 para 720 correções por semestre. Selma registra que, na leitura dela, quatro casos eram arredondamento, e que um acordo de casas decimais os resolveria sem serviço nenhum.
:::

**O preço da escolha.** Foram três dias com um registro aceito em dúvida, à vista de todos. Se a contagem desse 9, Ivo teria de desfazer em público o que acabara de anunciar, e ele topou antes de saber. Selma perdeu a regra, e ganhou a última frase da nota, que é uma opção que ninguém tinha listado.

::: exercicio Um critério antes do número
A área de vendas diz que o sistema "caiu 20 vezes" no trimestre. A equipe que o opera diz "3". Escreva o critério que as duas poderiam assinar **sem saber o resultado**, diga quem contaria e o que cada lado faria se perdesse.
:::
::: solucao
Critério possível: "conta quando uma venda não pôde ser registrada por mais de cinco minutos, em horário de loja, por qualquer causa que a operação possa consertar". Contam uma pessoa de cada lado, em separado, com os mesmos registros; os casos em que discordarem vão a uma terceira, que não sabe quem disse o quê. Se der perto de 20, a operação abre a revisão do contrato. Se der perto de 3, vendas procura a causa das outras 17: internet da loja, senha, treino.

**Correção, de 0 a 5.** O critério fala do efeito em alguém, e dá para conferir (2). Foi escrito antes da contagem (1). Os dois lados contam, e há destino para o desacordo (1). Diz o que cada um fará se perder, e o que fazer com os casos que ficaram fora (1).
:::

**Um degrau acima.** Quem é principal pergunta, diante do número que decide: "quem contou, e o que essa pessoa ganha se ele for alto?". Faz a pergunta também sobre o próprio número. Uma diretora repara em quem não respondeu aos comentários. Eles ficaram abertos de 5 a 9 de março; o balcão e o atendimento escreveram, e o site não. A direção tinha dito ao time de Selma que março era só para a campanha. O silêncio foi encomendado, e quase virou concordância.

## E quando a melhor decisão é não fazer
Modelos de ADR quase sempre mostram alguém construindo algo. O registro mais útil para uma equipe pode ser o oposto. Veja outro, da mesma cooperativa, também fictício, em que a situação atual vence.

**ADR 13: continuar com a escala de entregas em planilha**

**Situação.** Nível 1, operacional: só um grupo usa a planilha, e trocar depois custa pouco. Aceito em 2 de junho de 2026 por Dandara (operação), que responde pela escala. Ouvidos: Ivo (tecnologia) e o grupo que a monta.

**Contexto.** Seis pessoas montam a escala semanal de 48 entregadoras e entregadores em uma planilha compartilhada. Leva três horas por semana. Em cinco meses houve 4 turnos descobertos, e nenhum deles por erro da planilha: foram faltas avisadas tarde.

**Pergunta.** Onde a escala da semana é montada e consultada?

**Opções.** *Planilha*, a situação atual: três horas por semana e nenhum custo novo. *Sistema pronto de escalas*: economiza cerca de duas horas por semana; custa R\$ 14 mil por ano e pede que todos instalem mais um aplicativo. *Tela dentro do nosso aplicativo*: consulta no lugar em que as pessoas já estão; ocupa a equipe por sete semanas.

**Decisão.** Continuamos com a planilha, porque o problema que incomoda, a falta avisada tarde, continuaria igual nas outras duas.

**Consequências.** Quem monta a escala segue gastando três horas por semana. Suportamos esse custo; o grupo foi ouvido em 28 de maio. As sete semanas vão para o aviso de falta, que é outro registro.

**Rever se** a cooperativa passar de 80 pessoas na escala ou se houver dois turnos descobertos em um mês por erro da planilha.

Repare em como o contexto fez o trabalho. Quando alguém contou os quatro turnos e olhou a **causa** de cada um, o projeto do sistema de escalas perdeu o motivo. Sem este registro, a ideia volta em dezembro com um folheto novo. Com ele, volta com uma pergunta: o que mudou nos números?

# quebre
## A segunda opção de qual lista?
"Optamos pela segunda" falha porque aponta para uma **posição**, e posições mudam quando alguém melhora o documento. O defeito é cruel: quem estragou o registro foi quem acrescentou a opção que faltava.

A versão com letras parece mais segura e tem o mesmo problema. "Vamos com a B" sobrevive à página e não sobrevive à conversa. Três meses depois, alguém escreve "como a B não funcionou" em uma mensagem, e outra equipe tinha uma lista com outra B.

O nome completo resolve quase tudo. Falta um caso: a opção cujo **nome continua e o conteúdo muda**. "Banco gerenciado" em 2026 é um produto, e em 2028 é outro. Registre a versão ou a data do que foi avaliado quando a diferença pesar.

## Um registro de 1962 com quatro opções
Em 7 de junho de 1962, Wernher von Braun fechou seis horas de apresentação lendo uma recomendação de onze páginas. A NASA precisava decidir como chegar à Lua. O texto está publicado, anexado à monografia de James Hansen sobre o assunto, e tem quase a forma de um ADR [@hansen1995, discurso].

Ele começa dizendo que as quatro opções são **viáveis**, com tempo e dinheiro suficientes [@hansen1995, discurso, p. 1]. Depois as põe em ordem de preferência:

| opção | o que ela tinha de bom, segundo o texto | por que não ficou em primeiro |
|---|---|---|
| encontro em órbita da Lua | maior confiança de cumprir o prazo; nave dividida em duas partes mais simples | **escolhida** |
| encontro em órbita da Terra | margem de desempenho até maior | mais complexa e cara; exige dois lançamentos seguidos sem falha |
| voo direto com o foguete Saturno C-5 | viável no futuro | pouca folga de peso para esta década |
| voo direto com um foguete maior | necessário um dia, para outros planetas | atraso de 14 a 24 meses, segundo os gestores ouvidos |

Os motivos estão nas páginas 5 a 10 do discurso. Quatro qualidades merecem cópia.

**Defende as opções que recusa.** O centro que von Braun dirigia tinha dedicado à segunda colocada mais tempo do que a qualquer outra: seis volumes de estudos. O texto diz isso, elogia a opção e explica por que ela perdeu [@hansen1995, discurso, p. 5].

**Mostra o medo da própria escolha.** A vencedora exigia uma manobra a quase 400 mil quilômetros da Terra, sem chance de resgate. O texto registra que a equipe foi cética no começo por esse motivo [@hansen1995, discurso, p. 4].

**Dá a uma perda a sua compensação.** O ponto fraco da escolha era ter pouco espaço para crescer. A recomendação vem com outra, um veículo de carga, para cobrir isso [@hansen1995, discurso, p. 1].

**Diz o que traria uma recusada de volta.** O voo direto se tornaria possível com motores mais potentes e com o que se aprenderia sobre a reentrada [@hansen1995, discurso, p. 6].

## E três coisas que o mesmo registro faz mal
Admirar um documento é um bom momento para desconfiar dele.

**Conta o dinheiro já gasto como razão.** Entre os argumentos contra o foguete maior está que mais de um ano de trabalho e mais de cem milhões de dólares virariam perda total [@hansen1995, discurso, p. 10]. Esse valor já tinha saído do caixa em qualquer das opções. Ele não diferencia o futuro de nenhuma delas. Uma revisão de 98 medidas do efeito do custo afundado, de estudos entre 1976 e 2013, encontrou que ele existe, muda com o tipo de decisão, e **não diminui** de modo confiável com formação em economia [@roth2014].

O mesmo parágrafo mistura isso com um argumento bom: encerrar contratos custaria centenas de milhões de dólares **a partir dali**. A diferença entre os dois é o tempo do verbo. Custo que ainda vai acontecer entra na conta. Custo que já aconteceu entra no contexto, como história.

**Quem estima é quem teria de fazer.** O atraso médio de 19 meses veio de um grupo escolhido de executivos do próprio centro [@hansen1995, discurso, p. 10]. O texto declara isso, o que é honesto. Continua sendo uma estimativa de gente com interesse em não mudar de foguete.

**A discordância ficou de fora.** O discurso fala em conclusões idênticas de dois centros. Hansen conta que muitos na plateia foram pegos de surpresa, que a decisão veio de cima, e que o assessor de ciência do presidente continuou firmemente contra quando ela foi anunciada, em 11 de julho [@hansen1995]. Quem lesse só o discurso acharia que havia consenso.

Um último cuidado. Sabemos que a missão deu certo, e isso empurra a leitura a favor do documento. O sucesso não prova que as recusas estavam certas. Ninguém voou pelas outras três.

## A opção vencedora quase não entrou na lista
A parte mais instrutiva dessa história acontece antes da página. O engenheiro John Houbolt defendia o encontro em órbita lunar havia mais de um ano. Em novembro de 1961, escreveu direto ao segundo escalão da agência, passando por cima da hierarquia.

A carta reclama de como as comissões trabalhavam. A maior objeção à ideia era que ela não obedecia às **regras de partida**. Primeiro se fixavam as regras, conta ele, e depois se perguntava o que seria preciso para cumpri-las [@hansen1995, carta de novembro de 1961, p. 3]. Uma comissão a achou boa e a descartou por esse motivo [@hansen1995, carta de novembro de 1961, p. 2]. Quem não estava satisfeito podia escrever um relatório de minoria. É o que ele diz estar fazendo.

É a versão de quem perdeu várias reuniões, escrita com raiva. Mesmo com esse desconto, ela descreve um mecanismo que nenhum modelo de documento detecta. **A lista de opções é decidida pela frase do problema.** Se a frase diz "um foguete capaz de pousar na Lua e voltar", duas naves não cabem nela.

A defesa é uma pergunta sobre a linha 3, feita por alguém de fora: *que opção essa frase proíbe sem avisar?* No caso da cooperativa, "os três canais precisam **calcular** o mesmo valor" elimina a tabela publicada, na qual ninguém calcula nada.

## Como um projeto de software registra o que recusou
O Git, o programa que guarda versões de código, tem um documento público sobre a troca da função que dá nome a cada arquivo guardado. A antiga, SHA-1, tinha sido quebrada na prática em 2017. O texto traz quatro coisas que esta aula defende, e um defeito.

**Critérios antes dos nomes.** Primeiro vem o que a substituta precisa ter: ser confiável por pelo menos dez anos, ter 256 bits, existir em bibliotecas de qualidade, atender às necessidades do Git. Velocidade é critério só de **desempate**. Depois vêm os cinco concorrentes e a escolhida, com a data [@git2026, seção "Choice of Hash"].

**A rejeição diz o que a opção tinha de bom.** Uma versão anterior do próprio projeto usava uma assinatura só para as duas funções. O documento lista quatro vantagens dela antes das desvantagens [@git2026, seção "Alternatives considered"]. A equipe recusou uma ideia sua, e contou por quê.

**A recusa pelo tamanho do acordo.** Mudar todo mundo no mesmo dia foi descartado porque projetos grandes teriam de coordenar pessoas, servidores e ferramentas de uma só vez [@git2026, seção "Alternatives considered"]. É um motivo social, escrito sem constrangimento em um texto técnico.

**Crédito.** O histórico no fim nomeia quem sugeriu cada mudança.

**O defeito.** O documento diz qual função venceu e não diz, ali, por que as outras quatro perderam. Aponta para as conversas da lista de mensagens. Para quem lê anos depois, o motivo da escolha principal está a vários cliques de distância, em um debate longo. As alternativas de *como* mudar estão mais bem explicadas do que a de *para o quê* mudar.

## Três padrões de televisão e um critério que chegou tarde
O Brasil teve sua decisão de três opções. Entre 1994 e 2006, discutiu que padrão de TV digital adotar: o americano, o europeu ou o japonês. Renato Cruz reconstruiu o processo em uma tese na Universidade de São Paulo, com documentos e entrevistas [@cruz2006].

Pelos dados que a tese reúne, a primeira colocada muda com o critério:

| critério | favorecido | fonte citada na tese |
|---|---|---|
| robustez do sinal | japonês | testes de uma universidade, publicados em 2000 [@cruz2006, p. 100] |
| preço para o consumidor | europeu | estudo contratado pelo governo, 2006 [@cruz2006, p. 101] |
| exportação de aparelhos | americano | análise do autor [@cruz2006, p. 101 e 223] |

Os testes foram feitos em parceria com associações de emissoras, com apoio de um fabricante japonês [@cruz2006, p. 100]. O estudo de preço calculou que o aparelho básico japonês sairia 18% mais caro do que o europeu [@cruz2006, p. 101]. São dados que um registro poria lado a lado, com a ressalva sobre quem pagou.

Isso não aconteceu, segundo a tese. O governo havia prometido comparar um sistema brasileiro, criado por universidades, com os três de fora. A comparação não foi feita. Americanos e europeus pediram novos testes, porque a tecnologia tinha mudado desde 2000. Também não foram feitos [@cruz2006, p. 223]. Na reta final, entrou uma exigência nova, a instalação de uma fábrica de chips no país. Nenhum dos concorrentes tinha como garanti-la, e a tese lê a exigência como um modo de afastar a aparência de decisão política [@cruz2006, p. 222].

O padrão japonês foi escolhido como base em junho de 2006. **Pode ter sido uma boa escolha.** A tese não prova o contrário, e tem um autor com posição clara. O que ela mostra é o custo de não haver página. Vinte anos depois, a resposta a "por que esse?" depende de em quem se acredita.

Duas lições passam para o ADR. Se a ordem das opções muda com o critério, **escreva isso**: "pelo preço, venceria a outra; demos mais peso ao sinal porque...". E anote a data em que cada critério entrou. Critério que aparece depois das notas é suspeito, mesmo quando é justo.

## Quem escreveu a lista de opções?
A tabela do dia, opção C da cooperativa, veio do balcão. Quem programa dificilmente pensaria em uma folha impressa. O exemplo é inventado; o mecanismo tem evidência.

Ashley Stava e colegas examinaram 108 processos de impacto ambiental nos Estados Unidos, ao longo de 22 anos. Em 78 deles o órgão mudou alternativas. Em 69 desses 78, atribuiu a mudança a comentários do público [@stava2025]. Em 21 de 104, a opção preferida foi trocada, sempre com crédito aos comentários. A pesquisa conta o que os órgãos declararam, o que pode exagerar a gentileza com o público. Lemos o resumo.

No Brasil, na dissertação sobre linhas de transmissão, nenhum capítulo de alternativas descrevia participação [@guimaraes2024, p. 93].

O remédio é barato para uma equipe: antes de fechar a lista, faça uma pergunta a duas pessoas que vão conviver com o resultado e não decidem. "O que você faria no nosso lugar?" Se a resposta entrar na lista, escreva de quem veio. É crédito e também rastreabilidade.

## Um revisor que pergunta muda a página
Dos 57 estudos de linhas de transmissão, um mostra o efeito de alguém ler de verdade. A comparação de alternativas veio incompleta, e o Ibama pediu complemento. A segunda versão trouxe as opções refeitas, com mais informação. Também trouxe as antigas, sem revisão, ao lado das novas, o que deixou o capítulo maior e mais confuso [@guimaraes2024, p. 61].

O episódio ensina duas coisas. Devolver funciona: a informação apareceu. E a resposta natural a um "falta detalhe" é **acrescentar**, e não refazer. Quem revisa um ADR deve pedir a troca com todas as letras: "substitua esta linha por uma com número", e não "detalhe melhor".

Outro caso do mesmo conjunto fica no extremo oposto. O capítulo de alternativas tinha uma página e dizia que não havia o que comparar, porque a linha já estava em operação [@guimaraes2024, p. 60]. Pelo menos é honesto. Um registro que diz "isto já estava decidido" ajuda mais do que três opções montadas para parecer que não estava.

## Onde o registro completo faz mal
- **Decisão já tomada.** Se a diretoria escolheu, montar três opções é teatro. Escreva uma linha de contexto, "o fornecedor foi definido pela diretoria em 3 de fevereiro", e registre as decisões que sobraram para você.
- **Decisão barata.** O custo de voltar atrás é a primeira régua. A aula [aula:decisao] dá os números.
- **Falta de conhecimento.** Quando ninguém sabe estimar, três opções com custos inventados parecem mais sólidas do que são. Registre uma experiência de duas semanas, com o que ela precisa responder.
- **Emergência.** Durante um incidente, aja e anote a hora. O registro vem depois, com a data em que foi escrito.
- **Como arma.** Um registro impecável pode encerrar uma conversa que devia continuar. Quem escreve melhor não tem mais razão por isso.

::: limite O que não sabemos
Não encontramos, nesta busca, um experimento que compare equipes com registros completos e equipes com registros mínimos, medindo o resultado das decisões. Os argumentos desta aula vêm de áreas vizinhas, de um modelo com números inventados e de casos. O modelo mostra que comparar opções ajuda **se** as estimativas trazem alguma informação. Se elas forem puro ruído, a terceira opção não acrescenta nada além de trabalho.
:::

# agora
## Um roteiro de noventa minutos
Reserve uma hora e meia, com duas ou três pessoas. Se a decisão for grande, repita o ciclo.

1. **Dez minutos: a pergunta.** Escreva em uma frase o que será decidido, sem citar nenhuma solução. Peça a alguém de fora: "que opção esta frase proíbe?".
2. **Dez minutos: o tamanho do problema.** Um número, um período, uma fonte. Se não houver, escreva "não medimos" e quem vai medir.
3. **Quinze minutos: opções em silêncio.** Cada pessoa escreve as suas antes de falar. Comece pela situação atual. Junte as que são a mesma ideia com nomes diferentes.
4. **Dez minutos: a pergunta para quem não está na sala.** Ligue para uma pessoa que vai conviver com o resultado.
5. **Vinte minutos: a tabela sem célula vazia.** Mesmos critérios para todas, com unidade. Marque o que é suposição.
6. **Cinco minutos: a escolha, com "porque".** Uma frase, com o nome completo da opção.
7. **Dez minutos: o preço.** Para cada custo aceito, escolha *reduzimos*, *vigiamos* ou *suportamos*.
8. **Cinco minutos: o empate.** Que número faria a segunda colocada vencer? Esse é o gatilho. Escreva quem olha e quando.
9. **Cinco minutos: a confiança.** Uma faixa e de que ela depende.

O passo 3 em silêncio não é frescura: quem fala primeiro puxa a lista. A aula [aula:board] traz os estudos sobre isso.

## A folha em branco
Copie e preencha. Cada linha tem a pergunta que ela responde.

| parte | complete a frase |
|---|---|
| título | verbo ou escolha + objeto: "calcular ... em ..." |
| nível | "de 1 a 5, porque ... muda junto e voltar custa ..." |
| situação | quem propôs, quem aceitou, com papel e data; quem foi consultado |
| contexto | "acontece ..., com que tamanho, medido onde" |
| pergunta | "onde, quando, como ou quem ...?" |
| opção A | a situação atual, daqui para a frente |
| opções B e C | "ganha ...; custa ...; supõe ..." |
| decisão | "adotamos ..., porque ..." |
| consequências | "melhora ... para ...; piora ... para ...; esperamos entre ... e ..." |
| confiança | "de ...% a ...%; depende de ..." |
| rever se | "... passar de ... em ...; ... confere em ..." |
| saberemos que valeu | "em seis meses, ... terá ido de ... para ..., medido em ..." |

Se a sua empresa já tem um modelo, use o dela e leve só as perguntas. Trocar de modelo no meio do caminho custa mais do que um campo com nome estranho.

## Exercícios
::: exercicio Básico: a mesma pergunta?
Uma equipe listou as opções para "melhorar a busca do site": (a) trocar o banco de dados; (b) contratar uma pessoa de dados; (c) criar um índice de busca separado; (d) deixar como está. Que opções respondem à mesma pergunta? Reescreva a pergunta e a lista.
:::
::: solucao
(a), (c) e (d) falam de como a busca funciona. (b) fala de quem faz, e serve a qualquer uma das outras. "Melhorar" também não é uma pergunta.

Uma versão melhor: *onde a busca do site consulta os produtos, para responder em menos de 1 segundo?* Opções: na tabela atual, como hoje; na tabela atual, com um índice de texto; em um serviço de busca separado. A opção (a) pode voltar se o banco atual não tiver índice de texto, e então isso vai para o contexto. A contratação vira uma consequência: "o serviço separado pede alguém que saiba operá-lo".
:::

::: exercicio Básico: a palavra que falta
Um registro lista estes custos aceitos: "a equipe precisa aprender a ferramenta"; "relatórios saem com um dia de atraso"; "o contrato prende por 24 meses". Complete cada um com *reduzimos*, *vigiamos* ou *suportamos*.
:::
::: solucao
Uma resposta possível. **Reduzimos** o aprendizado com um curso de dois dias e uma pessoa experiente por um mês. **Suportamos** o atraso dos relatórios: quem recebe é a área financeira, que foi consultada em 4 de maio e aceitou. **Vigiamos** o contrato: Ana confere o uso em doze meses, e abaixo de metade do contratado começamos a preparar a saída.

O segundo exemplo é o que mais ensina. "Suportamos" exige o nome de quem suporta. Se essa pessoa não foi ouvida, a palavra certa ainda não é essa.
:::

::: exercicio Intermediário: o gatilho certo
Uma escola compara duas formas de enviar boletins. O correio custa R\$ 6 por aluno a cada envio. O portal custa R\$ 9.000 por ano, mais R\$ 40 por família que não consegue acessar e precisa ir à secretaria, em cada envio. São 800 alunos, uma família por aluno, e 4 envios por ano. A escola escolheu o portal, supondo que 5% das famílias teriam dificuldade. Qual é o gatilho? O que mais o registro precisa dizer?
:::
::: solucao
Correio: 6 × 800 × 4 = R\$ 19.200 por ano.

Portal: 9.000 + 40 × 800 × p × 4 = 9.000 + 128.000p. Com p = 5%, são R\$ 15.400.

Empate: 9.000 + 128.000p = 19.200, então p = 10.200 ÷ 128.000 = 8,0%. O gatilho é "rever se mais de 8% das famílias precisarem ir à secretaria em um envio", isto é, 64 famílias.

O registro precisa dizer **quem são** essas famílias. O custo de R\$ 40 é da escola. O custo da família, meio dia de trabalho e a passagem, não entrou na conta. Se as que não acessam são as mais pobres, a média esconde uma injustiça. Uma opção que faltou resolve isso: portal para todos e papel para quem pedir. Ela custa 9.000 + 6 × 800 × p × 4, e vence as duas. Quem percebeu essa opção leva a nota inteira.
:::

::: exercicio Avançado: desconto da vencedora
Quatro fornecedores foram avaliados. As notas de economia prevista, em milhares por ano, são 60, 72, 75 e 110. A experiência da empresa com estimativas desse tipo indica desvio de erro em torno de 30. A equipe acredita que fornecedores assim diferem, de verdade, com desvio de 15 em torno de uma média próxima de 80. Que valor você escreveria nas consequências para o de nota 110? A ordem muda? E se só essa estimativa tivesse sido feita com um piloto, com erro de 8?
:::
::: solucao
Com a fórmula da seção "Veja acontecer", a fração é 15² ÷ (15² + 30²) = 225 ÷ 1.125 = 0,20. O valor esperado é 80 + 0,20 × 30 = **86**. Escreva "esperamos perto de 86 mil, e não 110 mil".

A ordem não muda: com a mesma fração para todas, encolher preserva a posição. As outras viram 76, 78,4 e 79. A vantagem, que parecia de 35 mil sobre a segunda, cai para 7 mil. Diferença de prazo ou de risco pode decidir.

Com um piloto só para a de 110, a fração dela passa a 225 ÷ (225 + 64) = 0,78, e o valor esperado vai para 80 + 0,78 × 30 = 103. Repare no que aconteceu: a **qualidade da estimativa** passou a pesar tanto quanto a nota. Se as frações diferem, a ordem pode mudar. Uma opção de nota 95 com piloto, que vira 92, venceria uma de nota 110 sem piloto, que vira 86.

A hipótese frágil é a média 80 com desvio 15. Vem de onde? Sem histórico, faça a conta com dois ou três valores e diga se a escolha resiste.
:::

::: exercicio Qualificação: o prontuário de três unidades
**O caso, fictício.** Uma rede com três postos de saúde quer que qualquer unidade veja o histórico de vacinas e alergias das pessoas atendidas. Você recebeu:

1. Um pedido da coordenação: "precisamos de um banco de dados central".
2. Uma contagem: em 60 dias, 41 pessoas foram atendidas em um posto diferente do habitual. Em 9 casos, uma alergia registrada em outra unidade não foi vista.
3. Uma estimativa da fornecedora do sistema: banco central em 5 meses, R\$ 180 mil. Foi feita pela área de vendas.
4. Uma nota da enfermeira do posto rural: "ficamos sem internet uns dois dias por mês".
5. Um parecer curto da área jurídica: dado de saúde é sensível; o acesso precisa ser limitado a quem atende e deixar rastro.
6. A lembrança de uma técnica: "há dois anos tentaram uma planilha compartilhada, e deu problema". Ninguém sabe qual.

Escreva o ADR em até uma página, com três opções, e diga o que você faria antes de aceitá-lo.
:::
::: solucao
**A pergunta.** O pedido já traz a solução. A pergunta é *como a pessoa que atende vê vacinas e alergias registradas em outra unidade, inclusive sem internet?*

**O contexto** usa o item 2 com cuidado. Foram 9 casos em 41, 22%, em 60 dias. O número é pequeno, e não diz se alguém sofreu dano. É grave o bastante para agir e pequeno demais para uma porcentagem com casa decimal.

**Três opções defensáveis.** *Como está*: cada posto com o seu sistema e telefone entre eles. *Banco central*: uma fonte só; para quando a internet cai, justamente no posto rural. *Sistemas separados com cópia diária das alergias e vacinas*: funciona sem rede; mostra dado de até um dia atrás. Uma quarta, cartão em papel com a pessoa, merece citação. Funciona sem rede nem sistema, e depende de a pessoa levá-lo.

**A escolha** pode variar. Quem escolhe a cópia diária precisa dizer que uma alergia registrada de manhã não aparece à tarde em outro posto, e o que se faz: perguntar sempre à pessoa. Quem escolhe o banco central precisa dizer o que acontece nos dois dias sem internet.

**O gatilho** deve estar ligado ao custo da escolhida. Para a cópia diária: "rever se, em um trimestre, houver um atendimento em que o dado da véspera teria mudado a conduta".

**Antes de aceitar.** Pedir uma segunda estimativa, porque a única veio de quem vende. Perguntar à equipe do posto rural, e não só ler a nota. Procurar o que deu errado na planilha: 30 minutos com duas pessoas podem evitar a repetição. Confirmar com a pessoa responsável pela proteção de dados quem acessa e por quanto tempo o rastro fica guardado. A decisão sobre dados de saúde pede assessoria jurídica de verdade, e não o resumo de uma linha.

**Correção, de 0 a 10.** Dois pontos por reescrever a pergunta sem a solução. Um por incluir a situação atual com o seu custo. Dois por opções que tratam a falta de internet. Um por marcar a estimativa como interessada. Dois por um custo aceito ligado a um gatilho mensurável. Um por mostrar a lacuna da planilha sem inventar o motivo. Um por tratar o acesso ao dado sensível como parte da decisão. Quem apresenta o banco central com duas alternativas fracas não passa de quatro, mesmo com um texto elegante.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Escrever a pergunta sem a solução aumenta a variedade das opções que uma equipe gera?

**Método.** Prepare um caso em duas versões que diferem em uma frase. Uma diz "a empresa precisa de um serviço central de X". A outra diz "X mostra valores diferentes em três lugares". Sorteie as versões entre 40 duplas de profissionais ou estudantes de fim de curso. Cada dupla tem 20 minutos para listar opções. Duas pessoas que não conhecem a versão classificam as listas em famílias, com critérios escritos antes.

**Medida.** Número de famílias diferentes por dupla, e presença da situação atual. Publique o plano antes da coleta.

**Ameaças.** Um caso no papel não tem chefe, prazo nem história. Duplas de estudantes não representam equipes. A classificação em famílias é um julgamento, então relate a concordância entre as duas pessoas. Com 40 duplas, só um efeito grande aparece.

**O que mudaria a prática.** Se a frase não fizer diferença, o conselho de reescrever a pergunta perde a sua melhor razão, e o esforço deveria ir para outro lugar, como ouvir quem está de fora.

# lembrar
## Quantas opções, afinal?
::: debate Duas, três, cinco ou quantas couberem
**Pelo menos duas.** Zimmermann diz que um registro sem opções identificadas não registra uma decisão, e pede no mínimo duas [@zimmermann2026].

**Cerca de cinco.** O guia britânico pede uma lista longa primeiro e, depois, uma final com cerca de cinco, entre elas a atual e a mínima [@greenbook2026, p. 26].

**Todas as razoáveis.** As leis ambientais falam em todas as alternativas, no caso brasileiro [@conama1986, art. 5º], ou em uma faixa razoável, no americano [@usc4332].

**Em que condição cada um tem razão.** O número certo depende de três coisas: quanto as opções podem diferir em valor, quanto custa analisar mais uma e quanto dura a decisão. Um projeto público de vinte anos justifica cinco análises. Um ADR de um time, em geral, não. O modelo da seção "Veja acontecer" mostra o ganho diminuindo a cada opção. Ele não diz onde parar sem os seus números. A parte em que todos concordam é mais útil do que o número: **deixar como está entra sempre**.
:::

## Conta ou conversa?
::: debate A tabela deve ter um total?
**Não some notas.** O guia britânico desaconselha a soma simples de notas com pesos, que ele considera sem base objetiva e capaz de reduzir a transparência. Admite uma versão mais rigorosa, com pesos que levam em conta a faixa de variação e com alguém experiente conduzindo [@greenbook2026, p. 25]. Zimmermann coloca a falsa precisão entre os truques a remover de um ADR [@zimmermann2023].

**Some, e mostre a conta.** Uma parte da tradição de avaliação de arquitetura usa pesos e notas, e a aula [aula:tradeoff] explica o que essa soma supõe.

**Em que condição cada um tem razão.** Quando os critérios têm a mesma unidade, como dinheiro por ano no caso do frete, somar é aritmética comum. Quando têm unidades diferentes, o total esconde uma taxa de câmbio que alguém escolheu. Nesse caso, a tabela com as células preenchidas e um "porque" por extenso dizem mais do que um 3,7 contra 3,5.
:::

## Escrever a regra antes de ver o resultado
A ciência enfrentou um problema parecido com o do gatilho. Quem analisa os dados primeiro e escreve a pergunta depois encontra sempre alguma coisa. Uma resposta que se espalhou foi registrar o plano antes da coleta. O estudo sobre a situação atual, citado em "Preveja", fez isso: as hipóteses e a análise estavam publicadas antes de os participantes responderem [@xiao2021, p. 1].

O ADR empresta a ideia em miniatura. A linha "rever se" é um compromisso feito **quando ninguém sabe ainda quem vai ter razão**. Isso protege os dois lados. Quem defendeu a escolha não pode mudar o limite para 60 quando o serviço parar 46 minutos. Quem foi contra não pode exigir a troca com 25.

A comparação tem um limite importante. O registro de um estudo impede mudar a **análise**. O gatilho de um ADR não obriga a mudar a **decisão**. Ele obriga a olhar de novo, com a conta aberta. Se a conta mostrar que o limite estava errado, corrija-o em um registro novo, com o motivo. O que se perde, se isso virar hábito, é a confiança em qualquer limite que a equipe escreva.

## Curto demais para ser completo?
Existe uma tensão real entre a página única, que Fowler defende [@fowler2026], e tudo o que esta aula pediu. A saída é separar o que **sustenta** do que **comprova**. A página traz a frase e o número. A planilha, o teste e a ata ficam em um link, com data.

O sinal de que a página ficou curta demais é a pergunta do futuro sem resposta. O sinal de que ficou longa demais é ninguém ter apontado um erro nela: provavelmente ninguém leu até o fim. Esta segunda leitura é da aula, e você pode testá-la deixando um erro de propósito em um rascunho e vendo quem percebe.

## Quando uma máquina sugere as opções
Pedir a um modelo de linguagem "mais três alternativas" virou um gesto comum. Pelo raciocínio desta aula, ele ajuda no passo certo: **aumentar a lista** antes de estimar. O risco está no passo seguinte. A máquina também oferece custos, ganhos e números para cada opção, com a mesma fluência.

Uma regra prudente separa os papéis. A opção sugerida pode entrar na lista, com a origem anotada. O custo só entra quando alguém da equipe puder dizer de onde veio. A aula [aula:adr] conta o caso de uma ferramenta que pôs em um registro um número vindo de outro projeto. A aula [aula:antiadr] mostra seis modelos avaliando o mesmo documento e discordando sobre o que está escrito nele.

## O que ainda está em aberto
::: aberto Mais opções melhoram decisões de arquitetura?
**O que se sabe.** Há associação em decisões de gestão [@nutt1999] e em estudos de impacto [@ruple2016]. Em desenho de anúncios, um experimento sorteou quem criava várias versões antes de ouvir críticas e quem criava uma de cada vez. As versões em paralelo renderam anúncios com melhor desempenho e mais variados [@dow2010].

**Pergunta.** Isso vale quando a opção é uma arquitetura, cuja qualidade aparece meses depois?

**Como investigar.** Sortear, entre times de uma empresa grande, a exigência de comparar três opções por escrito nas decisões de certo tamanho. Medir, um ano depois, quantas foram revertidas e o esforço gasto. **Ameaça.** Reverter pode ser sinal de atenção, e não de erro. **Mudaria a conclusão** ver o mesmo resultado nos times que só ganharam mais tempo.
:::

::: aberto Os custos escritos se confirmam?
**Pergunta.** As consequências previstas nos registros acontecem? E a decepção tem o tamanho que o modelo prevê?

**Como investigar.** Reunir registros com consequências em números e procurar o valor real um ano depois. A maldição de quem otimiza prevê uma decepção maior onde houve mais opções e estimativas piores [@smith2006]. É uma previsão testável, e não encontramos, nesta busca, quem a tenha testado em arquitetura. **Ameaça.** Quem escreve números já é um time cuidadoso. **Mudaria a conclusão** uma decepção igual com uma opção ou com cinco: aí a causa seria otimismo, e o remédio, outro.
:::

::: aberto Quem deveria poder acrescentar uma opção?
**Pergunta.** Abrir a lista a quem é afetado muda a escolha ou só a satisfação? Nos processos ambientais americanos, as alternativas mudaram muito mais do que a opção preferida: 78 casos contra 21 [@stava2025].

**Como investigar.** Comparar decisões em que a lista foi aberta antes da análise com outras em que foi aberta depois. **Ameaça.** Decisões abertas cedo são diferentes das outras desde o início. **Mudaria a conclusão** descobrir que as opções vindas de fora são recusadas na mesma proporção em que são aceitas as de dentro, sem motivo escrito. Seria sinal de participação de fachada.
:::

## O que levar daqui
Um registro completo é um argumento que outra pessoa consegue refazer. Ele tem poucas peças, e elas se seguram umas nas outras: o tamanho do problema é o custo de não mudar; o custo da escolhida é o que se vigia; o ponto de empate é o gatilho.

Quando faltar tempo, faça três perguntas. **Que opção a nossa frase do problema proíbe? O que a escolhida custa, e a quem? Que número nos faria voltar atrás?** Quem responde às três já tem quase toda a página.

E quando a página estiver pronta, entregue-a a alguém que não participou e peça só uma coisa: "aponte a frase de que você discorda". Se a pessoa apontar uma, o registro funcionou.
