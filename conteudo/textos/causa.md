# ideia
## Causar é mudar o que teria acontecido
A primeira passada deixou três perguntas: o que explica os dois, quem ficou fora do dado e se o grupo foi escolhido por ser extremo. Elas parecem três truques. São três faces de uma ideia só, e ela começa por dizer o que "causa" significa.

Pense em Renata, uma das 25 pessoas que fizeram o curso e foram promovidas, no atacado. O curso causou a promoção dela? Para responder, seria preciso saber o que aconteceria **com a mesma Renata**, no mesmo ano, se ela não tivesse feito o curso. Se teria sido promovida do mesmo jeito, o curso não mudou nada. Se não teria, mudou.

::: definicao Efeito causal
Para uma pessoa, uma loja ou uma cidade, o **efeito** de uma ação sobre um resultado é a diferença entre o que acontece **com** a ação e o que aconteceria **sem** ela, tudo o mais no mesmo ponto de partida. O segundo termo se chama **contrafactual**: o resultado do caminho que não foi tomado.
:::

Repare no que falta. Um dos dois caminhos nunca é visto. Paul Holland deu a isso o nome de **problema fundamental da inferência causal**: é impossível observar os dois resultados na mesma unidade [@holland1986, p. 947]. Nenhum banco de dados resolve, por maior que seja. A segunda Renata não está em outra tabela. Ela não existe.

Toda técnica séria sobre causa é uma tentativa de arranjar uma **substituta honesta** para a Renata que falta: um grupo que mostre, em média, o que teria acontecido. A pergunta que atravessa esta aula é esta: **quem está fazendo o papel do caminho não tomado, e merece o papel?**

## A diferença que se vê é efeito mais ponto de partida
Volte às duas barras de Patrícia: 50% e 20%. A substituta escolhida ali foi "quem não fez o curso". Ela merece o papel? A conta diz quanto ela erra.

$$ \underbrace{50 - 20}_{\text{o que se vê}} \;=\; \text{efeito do curso em quem fez} \;+\; \text{diferença de ponto de partida} $$

O segundo termo é a distância que existiria entre os dois grupos **mesmo sem curso nenhum**. A folha permite estimá-lo. De quem fez, 80% tinha avaliação alta. De quem não fez, 20%. Se cada grupo fosse promovido pelas taxas de quem não fez, 60% com avaliação alta e 10% com baixa, o primeiro teria $0{,}8 \times 60 + 0{,}2 \times 10 = 50\%$ e o segundo $0{,}2 \times 60 + 0{,}8 \times 10 = 20\%$. A diferença de partida é de 30 pontos. É a diferença inteira. Para o curso sobra zero.

A igualdade vale sempre, e a parte "Linha a linha" a demonstra. Ela explica por que mais dados não ajudam. Com 150 mil pessoas no lugar de 150, a diferença de partida continuaria lá, medida com muito mais precisão.

## Três portas por onde o erro entra
Correlação, sobreviventes e volta à média são ensinados como assuntos separados. A igualdade acima os junta. Nos três, a comparação foi montada por uma **porta** que deixou passar gente diferente.

| Porta | Quem passa | Pergunta que a revela | No atacado |
|---|---|---|---|
| De entrada | Quem já ia bem recebe a ação | "Como se entra neste grupo?" | A chefia indica ao curso quem está perto da promoção |
| De saída | Só quem ficou é medido | "Quem estava aqui e não está mais?" | A nota 4,6 vem de 5 dos 12 inscritos |
| Do próprio resultado | O grupo foi escolhido por um valor extremo | "Este grupo foi escolhido por causa do número que agora comparo?" | As dez piores lojas do mês recebem visita |

```svg alt="Três portas: na de entrada, só passa quem já ia bem; na de saída, parte das pessoas sai sem ser contada; na do resultado, só passa quem teve o pior número" legenda="Em cada porta, veja quem passa e quem fica do lado de fora. O erro está em comparar os dois lados como se fossem iguais."
<svg viewBox="0 0 400 384" font-family="system-ui"><rect width="400" height="384" fill="#0f1419"/><rect x="8" y="8" width="384" height="118" rx="12" fill="#17202c"/><text x="22" y="32" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">1. Entrada</text><text x="380" y="32" font-size="15" text-anchor="end" fill="#a9b7c6">só entra quem já ia bem</text><rect x="177" y="44" width="46" height="74" rx="4" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><circle cx="214" cy="84" r="3.5" fill="#6aaeff"/><g transform="translate(50 98) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="none" stroke="#fb8b8b" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="none" stroke="#fb8b8b" stroke-width="2"/></g><g transform="translate(86 98) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="none" stroke="#fb8b8b" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="none" stroke="#fb8b8b" stroke-width="2"/></g><g transform="translate(122 98) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="none" stroke="#fb8b8b" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="none" stroke="#fb8b8b" stroke-width="2"/></g><g transform="translate(258 98) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="#34d399" stroke="#34d399" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="#34d399" stroke="#34d399" stroke-width="2"/></g><g transform="translate(294 98) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="#34d399" stroke="#34d399" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="#34d399" stroke="#34d399" stroke-width="2"/></g><g transform="translate(330 98) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="#34d399" stroke="#34d399" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="#34d399" stroke="#34d399" stroke-width="2"/></g><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M160 84H244"/></circle><rect x="8" y="134" width="384" height="118" rx="12" fill="#17202c"/><text x="22" y="158" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">2. Saída</text><text x="380" y="158" font-size="15" text-anchor="end" fill="#a9b7c6">quem saiu não foi contado</text><rect x="177" y="170" width="46" height="74" rx="4" fill="#0f1419" stroke="#facc15" stroke-width="3"/><circle cx="214" cy="210" r="3.5" fill="#facc15"/><g transform="translate(50 224) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="#34d399" stroke="#34d399" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="#34d399" stroke="#34d399" stroke-width="2"/></g><g transform="translate(86 224) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="#34d399" stroke="#34d399" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="#34d399" stroke="#34d399" stroke-width="2"/></g><g transform="translate(122 224) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="#34d399" stroke="#34d399" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="#34d399" stroke="#34d399" stroke-width="2"/></g><g transform="translate(258 224) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="none" stroke="#fb8b8b" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="none" stroke="#fb8b8b" stroke-width="2"/></g><g transform="translate(294 224) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="none" stroke="#fb8b8b" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="none" stroke="#fb8b8b" stroke-width="2"/></g><g transform="translate(330 224) scale(1.0)"><circle cx="0" cy="-15" r="7" fill="none" stroke="#fb8b8b" stroke-width="2"/><path d="M-10 12q0 -18 10 -18t10 18z" fill="none" stroke="#fb8b8b" stroke-width="2"/></g><path d="M150 234H236" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 4"/><path d="M246 234l-11 -6v12z" fill="#fb8b8b"/><rect x="8" y="260" width="384" height="118" rx="12" fill="#17202c"/><text x="22" y="284" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">3. Resultado</text><text x="380" y="284" font-size="15" text-anchor="end" fill="#a9b7c6">só entra quem estava no fundo</text><rect x="177" y="296" width="46" height="74" rx="4" fill="#0f1419" stroke="#c084fc" stroke-width="3"/><circle cx="214" cy="336" r="3.5" fill="#c084fc"/><rect x="38" y="318" width="22" height="44" rx="3" fill="#6aaeff"/><rect x="74" y="326" width="22" height="36" rx="3" fill="#6aaeff"/><rect x="110" y="334" width="22" height="28" rx="3" fill="#6aaeff"/><rect x="248" y="352" width="22" height="10" rx="3" fill="#fb8b8b"/><rect x="284" y="354" width="22" height="8" rx="3" fill="#fb8b8b"/><rect x="320" y="350" width="22" height="12" rx="3" fill="#fb8b8b"/></svg>
```

A primeira porta é a **causa comum**, ou confusão: algo anterior empurra a ação e o resultado. A segunda é o **viés de sobrevivência**. A terceira é a **regressão à média**. Os nomes ajudam a pesquisar. A pergunta ajuda a pegar o erro na reunião.

Há uma quarta situação que não é porta: a seta ao contrário. Talvez a promoção venha primeiro, e o curso seja o prêmio de quem subiu. Conferir as datas resolve. É a verificação mais barata de todas, e a mais esquecida.

## Prever e mexer são perguntas diferentes
O galo é ótimo para prever o sol. Muito do que se faz com dados é desse tipo e dispensa causa. Quem quer saber quantas pessoas pôr no caixa amanhã pode usar qualquer sinal que acompanhe o movimento, sem perguntar por quê.

Tudo muda quando a pergunta tem um verbo de ação: ampliar, cortar, visitar, proibir. Judea Pearl separa os dois mundos por uma marca. Perguntas de associação se respondem olhando os dados como estão. Perguntas de causa pedem saber o que aconteceria se as condições **mudassem**, e isso não está escrito em nenhuma tabela de frequências. Precisa vir de uma suposição sobre como o mundo funciona [@pearl2009, p. 99].

Uma consequência incomoda analistas: **não existe conclusão causal sem suposição causal**. Quem apresenta uma e diz "é só o que os dados mostram" escondeu a suposição, às vezes de si. Dizer qual foi já é metade do trabalho.

## Três séculos para passar do "sempre junto" ao "e se não"
A definição desta aula é mais nova do que parece. No século XVIII, David Hume pensou a causa como companhia constante: uma coisa vem perto da outra, antes dela, e as duas aparecem sempre juntas. Para ele, ninguém **vê** uma causa produzir um efeito. Vê uma sequência que se repete. O galo passa nos três testes de Hume com folga.

Em 1843, John Stuart Mill deu um passo decisivo. Observar, escreveu ele, mostra o que vem junto e o que vem depois. Para provar a causa, é preciso inverter o processo e **produzir** o efeito com as próprias mãos. Holland, que relê os dois, aponta o que faltava em Hume: a ideia de que a ação poderia ter sido outra, e de que o efeito é justamente a diferença [@holland1986, p. 950].

A ideia de escrever vários resultados possíveis para a mesma unidade, um para cada tratamento, apareceu na pesquisa agrícola. A referência explícita mais antiga que Holland encontrou é uma palestra de Jerzy Neyman em 1935, sobre a colheita que **cada** canteiro daria com **cada** variedade [@holland1986, p. 953-954]. O canteiro só pode receber uma. As outras colheitas ficam no papel.

Vale lembrar essa origem quando alguém tratar o assunto como novidade de tecnologia. O método nasceu de gente que precisava decidir o que plantar, com pouco canteiro, muito vento e nenhuma segunda chance no mesmo ano. É uma situação bem parecida com a de Patrícia.

## Duas tradições, e uma discordância sobre o que pode ser causa
Dois jeitos de escrever essa ideia dominam a pesquisa. A tradição de Donald Rubin e Paul Holland parte dos dois caminhos de cada unidade, como você viu com Renata. A de Pearl parte de um desenho de setas que diz o que influencia o quê. Pedro Teixeira, em dissertação na Fundação Getulio Vargas, comparou as premissas das duas e apontou onde divergem e onde se completam [@teixeira2020]. Para uma reunião, elas pedem a mesma coisa em línguas diferentes. Uma diz "mostre a sua substituta". A outra diz "mostre o seu desenho". Como o desenho decide se um número deve ser aberto por grupo está em [aula:lermetrica], e aqui não se repete.

A discordância que importa é outra. Holland defende um lema que criou com Rubin: não há causa sem **manipulação**. Só pode ser causa aquilo que, em princípio, poderia ter sido diferente para a mesma unidade. O estudo que uma pessoa recebe pode ser causa da nota. A raça ou o gênero dela, segundo ele, não [@holland1986, p. 946, 959].

Leia isso com cuidado, porque já foi usado para calar perguntas. A regra não diz que discriminação não existe. Diz que a pergunta precisa ser feita sobre algo que alguém faz. "Ser mulher causa salário menor?" é mal formulada. "Quem avalia dá nota menor ao mesmo currículo quando o nome é de mulher?" é uma pergunta causal perfeita: o nome no papel se troca. A segunda versão ainda tem uma virtude. Ela põe a causa em **quem avalia**, e não em quem é avaliado.

# imagine
## Onde o galo acerta e onde ele engana
**Onde acerta.** A ordem no tempo é pouco. O canto vem antes do sol todos os dias, sem falha, e não o provoca. E o teste que derruba a ideia é uma intervenção: prenda o galo e veja se amanhece. Ninguém precisou de estatística. Precisou mexer em uma coisa e deixar o resto igual.

**Onde engana.** No terreiro, sabemos a resposta antes de começar. Conhecemos a astronomia, e a história faz rir. No atacado, ninguém sabe se o curso é galo ou é sol. A piada dá a impressão de que confundir causa com companhia é coisa de gente distraída. Quem errou na história do curso foi uma profissional séria, com um número certo na mão.

**O que esconde.** O galo não ganha nada com a confusão. Pessoas ganham. Quem vende o curso prefere uma leitura, quem quer cortar a verba prefere outra. Pergunte sempre quem gostaria que a seta existisse, e aplique a pergunta também a você.

# preveja
## Quando o resultado bom é comum, qualquer coisa parece funcionar
Imagine cem pessoas com uma dor que passa sozinha em três de cada quatro casos. Oitenta tomam um chá, e sessenta melhoram. Vinte não tomam, e quinze melhoram. O chá funciona?

A maioria diz que sim, porque vê sessenta melhoras depois do chá. As taxas são iguais: 60 em 80 são 75%, e 15 em 20 também. Helena Matute e colegas revisaram vinte anos de experimentos sobre essa **ilusão de causalidade**. Duas condições a alimentam. A primeira é o resultado ser **frequente**: quando ele ocorre em 75% das vezes, a ilusão é bem mais forte do que quando ocorre em 25%, mesmo sem efeito nenhum. A segunda é a ação ser frequente, porque multiplica as coincidências [@matute2015].

Traga para a empresa. Metas são batidas na maioria dos meses. Projetos costumam terminar. Clientes, em geral, renovam. Qualquer coisa que se faça antes disso parecerá ter funcionado, e parecerá mais ainda se for feita sempre. É por isso que ninguém consegue acabar com a reunião de segunda-feira: ela veio antes de quase todos os bons resultados do ano.

## Oferecer dinheiro não cura, mostrar como cura um pouco
Seria falta de atenção? Aranzazu Vinas, Fernando Blanco e Helena Matute testaram. Em dois experimentos, pagaram às pessoas por julgamentos certos. Não adiantou. No terceiro, em vez de pagar, explicaram o que fazer: compare o que acontece **com** e **sem** a causa. A ilusão diminuiu [@vinas2025].

O achado consola e orienta. Quem confunde causa com companhia não é preguiçoso. Falta-lhe um procedimento. "Preste atenção" não ajuda. "Onde está a linha de quem não fez?" ajuda. O efeito da instrução foi pequeno, e o estudo usou um tratamento médico fictício na tela, com um resultado simples. Uma reunião real é mais barulhenta.

## A frase fica mais forte a cada boca
Prevemos que uma notícia exagera por culpa de quem escreve a notícia. Petroc Sumner e colegas seguiram a corrente. Compararam 462 comunicados de imprensa de universidades britânicas com os artigos de origem e com 668 notícias. Um terço dos comunicados afirmava causa com mais força do que o artigo. Quando o comunicado exagerava, 81% das notícias exageravam junto. Quando não exagerava, 18% [@sumner2014]. O exagero já saía da universidade. O estudo é ele mesmo de observação, e os autores falam em associação.

No outro extremo da corrente, Noah Haber e colegas examinaram os 50 artigos de saúde mais compartilhados em redes sociais em 2015 e as notícias sobre eles. Um terço dos artigos e quase metade das notícias usavam linguagem forte demais para o que o método permitia. E 58% das notícias erravam a pergunta, o resultado ou a população do estudo [@haber2018].

A corrente existe dentro de uma empresa. O analista escreve "está associado a". A gerente resume "tem relação com". O slide diz "aumenta". A diretoria repete "aumentou 2,5 vezes". Ninguém mentiu, e cada pessoa cortou uma palavra. A newsletter de Patrícia é a última boca.

::: experimento Siga uma frase pela sua empresa
Escolha uma afirmação do último relatório trimestral com "gerou", "aumentou" ou "graças a". Volte ao documento de onde ela saiu, e depois ao anterior. Em cada etapa, copie o verbo. Marque o ponto em que ele ganhou força. Depois faça a pergunta que decide se foi grave: a decisão tomada com a frase forte seria outra com a fraca? Se a resposta for não, corrija o texto e siga a vida. Se for sim, você achou uma decisão que precisa ser revista.
:::

## Prevemos que controlar muito resolve
"Mas nós ajustamos por idade, cargo, área e tempo de casa." A frase tranquiliza. Quão perto se chega da verdade ajustando muito bem?

A resposta mais limpa veio da publicidade, porque lá é possível saber a verdade e o palpite ao mesmo tempo. Brett Gordon, Robert Moakler e Florian Zettelmeyer pegaram 663 experimentos com sorteio feitos no Facebook. Fingiram que o sorteio não existia. Tentaram recuperar o efeito com métodos modernos de ajuste e **mais de cinco mil características** de cada usuário. Para o resultado do topo do funil, como visitar uma página, o sorteio mostrava um aumento mediano de 29%. O melhor dos dois métodos estimou 83%. O outro, 173% [@gordon2022].

Nem o atacado nem a sua empresa terão cinco mil variáveis. O que faltou ali não foi quantidade. Faltou justamente a informação que o leilão de anúncios usava para escolher a quem mostrar. No atacado, é o que a chefia sabia na hora de indicar e não escreveu em lugar nenhum. O ajuste só remove a porta que alguém registrou.

Não conclua que ajustar é inútil. O resultado vale para anúncios digitais, em que o efeito é pequeno e a escolha, feroz. Em outros casos, um bom desenho sem sorteio chega perto, e a parte seguinte traz um.

# rodar
## O mesmo programa, medido de dois jeitos
O caso de Patrícia é inventado. Este não é, e tem a mesma forma. Damon Jones, David Molitor e Julian Reif criaram um programa amplo de bem-estar, com incentivos em dinheiro, para um grande empregador de Illinois, com mais de 12 mil pessoas. Um sorteio decidiu quem **poderia** participar. Mais da metade das pessoas sorteadas aderiu.

Primeiro, olharam como quase todo relatório de empresa olha: quem participou contra quem não participou. Participantes gastavam menos com saúde e tinham hábitos melhores. Um belo slide. Só que isso já era verdade **no ano anterior ao programa**. Pessoas mais saudáveis se inscrevem em programas de saúde.

Depois compararam sorteados com não sorteados. Em um ano, nenhum efeito que se pudesse afirmar sobre gasto, hábitos, produtividade ou saúde relatada. E a precisão era boa o bastante para dizer mais: o intervalo do estudo descarta 83% das estimativas publicadas antes sobre gastos e faltas [@jones2018].

Zirui Song e Katherine Baicker fizeram outro teste em uma rede de atacado e varejo, com quase 33 mil pessoas em 160 unidades. Vinte unidades foram sorteadas para ter o programa. Depois de 18 meses, as pessoas dessas unidades **relatavam** mais exercício, 69,8% contra 61,9%, e mais cuidado com o peso. Nos exames, nos gastos, nas faltas e no desempenho, nada que se distinguisse do acaso [@song2019].

Leia os dois estudos com a mesma justiça que Anselmo teve. Eles não mostram que cuidar da saúde é inútil. Mostram que aqueles programas, naquele prazo, não fizeram o que o slide prometia. E há um detalhe desconfortável, levantado pelos primeiros autores. Mesmo sem melhorar ninguém, o programa pode dar lucro à empresa, se atrair e segurar gente mais saudável. Uma causa que ninguém anunciaria.

## Quando a cidade faz o sorteio por você
Sortear nem sempre é possível. Às vezes o mundo distribui a ação de um jeito que não tem relação com quem a recebe. Isso se chama **experimento natural**.

O mais famoso tem mais de 150 anos. Em Londres, muitos acreditavam que a cólera vinha do ar ruim. O médico John Snow suspeitava da água. Duas companhias abasteciam as mesmas ruas, às vezes casas vizinhas. Em 1852, uma delas, a Lambeth, mudou a captação para um trecho mais limpo do Tâmisa. A outra, a Southwark and Vauxhall, continuou tirando água perto do esgoto. Veio a epidemia de 1853 e 1854.

| Água da casa | Casas | Mortes por cólera | Mortes por 10 mil casas |
|---|---|---|---|
| Southwark and Vauxhall | 40.046 | 1.263 | 315 |
| Lambeth | 26.107 | 98 | 37 |
| Resto de Londres | 256.423 | 1.422 | 59 |

Uma diferença de mais de oito vezes [@freedman2002, p. 5]. O que convence não é o tamanho sozinho. É a **porta**. Ricos e pobres, casas grandes e pequenas, recebiam água das duas companhias, e quase ninguém escolhia pensando em cólera. David Freedman, estatístico que passou a carreira desconfiando de modelos, conclui que o convencimento veio do desenho do estudo e da magnitude do efeito, e não da sofisticação da técnica [@freedman2002, p. 5].

```svg alt="Duas companhias de água servem as mesmas ruas: uma capta água limpa e tem 37 mortes por dez mil casas; a outra capta perto do esgoto e tem 315" legenda="Olhe primeiro as casas: são vizinhas e parecidas. A única diferença é o cano. As barras têm a mesma escala."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><path d="M24 56V34l21 -18l21 18v22z" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><rect x="39" y="38" width="12" height="18" fill="#6aaeff"/><path d="M45 56V92" stroke="#6aaeff" stroke-width="4"/><path d="M86 56V34l21 -18l21 18v22z" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><rect x="101" y="38" width="12" height="18" fill="#c98a5e"/><path d="M107 56V112" stroke="#c98a5e" stroke-width="4"/><path d="M148 56V34l21 -18l21 18v22z" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><rect x="163" y="38" width="12" height="18" fill="#6aaeff"/><path d="M169 56V92" stroke="#6aaeff" stroke-width="4"/><path d="M210 56V34l21 -18l21 18v22z" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><rect x="225" y="38" width="12" height="18" fill="#c98a5e"/><path d="M231 56V112" stroke="#c98a5e" stroke-width="4"/><path d="M272 56V34l21 -18l21 18v22z" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><rect x="287" y="38" width="12" height="18" fill="#6aaeff"/><path d="M293 56V92" stroke="#6aaeff" stroke-width="4"/><path d="M334 56V34l21 -18l21 18v22z" fill="#17202c" stroke="#e6edf3" stroke-width="2"/><rect x="349" y="38" width="12" height="18" fill="#c98a5e"/><path d="M355 56V112" stroke="#c98a5e" stroke-width="4"/><path d="M20 92H350" stroke="#6aaeff" stroke-width="6"/><path d="M50 112H384" stroke="#c98a5e" stroke-width="6"/><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M20 92H350"/></circle><circle class="pulso" r="5" fill="#0f1419"><animateMotion dur="4s" repeatCount="indefinite" path="M50 112H384"/></circle><text x="200" y="146" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">mesmas ruas, dois canos</text><text x="20" y="182" font-size="15" text-anchor="start" fill="#6aaeff">Lambeth: água limpa</text><rect x="20" y="192" width="35" height="26" rx="4" fill="#6aaeff"/><text x="64" y="211" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">37</text><text x="20" y="246" font-size="15" text-anchor="start" fill="#c98a5e">Southwark: perto do esgoto</text><rect x="20" y="256" width="299" height="26" rx="4" fill="#c98a5e"/><text x="328" y="275" font-size="17" text-anchor="start" fill="#c98a5e" font-weight="700">315</text><text x="200" y="314" font-size="15" text-anchor="middle" fill="#a9b7c6">mortes por 10 mil casas</text></svg>
```

Quando procurar um experimento natural na sua empresa, procure uma linha arbitrária: a filial que recebeu o sistema antes porque o técnico morava perto, o corte por data de admissão, a fila que acabou em um número redondo. Depois desconfie. Quem traçou a linha talvez soubesse de algo.

## O sorteio que o Brasil fez diante das câmeras
Em 2003, o governo federal começou a sortear municípios para auditar o uso de verbas. O sorteio acontecia junto com o das loterias, com imprensa e partidos convidados a assistir [@ferraz2008, p. 707]. A ideia era ser justo e transparente. De brinde, criou uma das melhores fontes de conhecimento causal sobre política no país.

Claudio Ferraz e Frederico Finan perguntaram se divulgar corrupção muda o voto. Comparar cidades com e sem escândalo não serviria: elas diferem em imprensa, renda, história. Os autores compararam cidades com o **mesmo nível** de corrupção encontrado, em que a auditoria saiu **antes** da eleição de 2004 em umas e **depois** em outras. A ordem veio do sorteio. Com duas irregularidades encontradas, a divulgação antes do voto reduziu a chance de reeleição em sete pontos, ou 17%. Onde havia uma rádio local, a queda foi de onze pontos [@ferraz2008, p. 705].

Guarde a manobra, porque ela cabe no atacado. O sorteio não decidiu **quem** seria auditado para sempre. Decidiu **quando**. É o que Patrícia propôs com as 60 pessoas indicadas: todas fazem, metade espera. A espera sorteada é o experimento mais aceitável que existe em uma empresa, porque ninguém fica sem.

Alguém já fez isso com um curso de liderança. Martin Grill, na Suécia, sorteou gestores de prefeituras: 30 receberam o treinamento, 29 esperaram. Quem respondeu à pesquisa foram as 439 pessoas das equipes, quatro vezes em 18 meses, e não os gestores. A forma de dar retorno sobre o trabalho melhorou mais nas equipes de quem fez o curso [@grill2025]. O número de gestores é quase igual ao de Patrícia. A diferença está em **o que** se mediu: um comportamento que o curso ensinava, visto por quem convive com ele, e não a promoção, que depende de vaga, orçamento e sorte. É um estudo só, com poucos gestores, e a medida é de percepção. Vale como modelo de desenho, e não como veredito.

## Pagar para trazer quem já vinha
Uma pergunta comum em entrevista é se vale investir em um canal porque quem passa por ele compra mais. O eBay pôde responder. Quem clicava nos anúncios de busca comprava muito, e a conta tradicional mostrava um retorno ótimo. Thomas Blake, Chris Nosko e Steven Tadelis foram conferir com uma série de experimentos de campo de grande escala.

O retorno medido foi uma fração do que a conta tradicional dava. Nos anúncios ligados ao nome da própria empresa, não houve benefício mensurável no curto prazo: quem procurava por "eBay" chegaria lá de qualquer modo. Nos demais, os anúncios influenciaram pessoas novas ou que compravam pouco. Só que a maior parte da despesa ia para quem já comprava com frequência, e o retorno médio ficou **negativo** [@blake2014].

É a porta de entrada em forma pura. O clique não trouxe a pessoa. A vontade de comprar trouxe o clique **e** a compra. Para descobrir, foi preciso experimentar. Quase sempre dá para desligar alguma coisa por duas semanas em algumas cidades, e o pedido costuma parecer absurdo até ser feito uma vez.

## Quando a fila acaba, começa a comparação
O Pronatec, programa federal de cursos profissionais, atendeu milhões de pessoas. Elas não foram sorteadas. Comparar quem fez com quem nunca se inscreveu repetiria o erro das duas barras. Thiago Rosa, em tese na Universidade de Brasília, achou uma linha arbitrária na própria burocracia.

Entre as pessoas que se inscreveram e não entraram, havia dois tipos. Cerca de 591 mil **não apareceram** para confirmar. Outras 155 mil queriam entrar e ficaram de fora por falta de vaga, turma cancelada ou documento [@rosa2021, p. 59]. O primeiro grupo é um péssimo substituto: desistir diz algo sobre a vida e a vontade de cada um. O segundo é muito melhor, porque tentou entrar e foi barrado por algo alheio a ele. Comparando com esse grupo, e com registros oficiais de emprego formal, a tese encontra chances de emprego entre 16% e 20% maiores na maior parte dos sete anos seguintes [@rosa2021].

Dois outros resultados do trabalho merecem moldura. Onde muita gente se formava no mesmo mercado, as chances de emprego de todos caíam no curto prazo. O efeito de um curso sobre uma pessoa não é o efeito de formar a cidade inteira. E o grupo barrado por documento talvez não seja tão alheio à própria exclusão. Essa segunda ressalva é nossa.

## Uma linha de corte faz vizinhos quase iguais
Há uma última forma de achar uma substituta honesta, e as empresas estão cheias dela. Sempre que uma regra diz "a partir de tal número, recebe", quem está logo abaixo e logo acima da linha é quase igual, e só um lado recebeu. Chama-se **regressão descontínua**. Compare os vizinhos da linha, e não os dois lados inteiros.

A mesma tese de Rosa traz um caso. Um programa federal de internet definia a capacidade a instalar em cada município por faixas de população, com cortes em 20 mil, 40 mil e 60 mil habitantes. Uma cidade de 19.900 e uma de 20.100 são gêmeas para quase tudo, menos para o cabo que receberam. O autor comparou as votações perto dos cortes e não encontrou relação entre a velocidade da internet e os resultados eleitorais [@rosa2021].

O método tem três fragilidades, e as três cabem em uma empresa. Alguém pode **empurrar** casos por cima da linha, como o vendedor que arredonda a nota para ganhar o bônus. Procure um acúmulo suspeito logo acima do corte. Outra regra pode usar o **mesmo** número, e aí não se sabe qual das duas agiu. E a resposta vale para quem está **perto** da linha. O efeito de uma bolsa para quem quase passou nada diz sobre quem ficou em último lugar.

No atacado, se um dia o curso for oferecido a quem tirar 8 ou mais na avaliação, Patrícia terá uma pesquisa pronta: comparar, um ano depois, quem tirou 7,9 com quem tirou 8,0.

# linhas
## A diferença bruta, demonstrada
A igualdade que abriu esta aula pode ser provada em quatro linhas. Vale a pena, porque ela mostra o que o sorteio compra.

Para cada pessoa, chame de $Y_1$ o resultado se fizer o curso e de $Y_0$ o resultado se não fizer. Seja $D = 1$ para quem fez. Só se observa $Y_1$ de quem fez e $Y_0$ de quem não fez.

::: teorema Diferença observada = efeito em quem fez + diferença de partida
$$ E[Y_1 \mid D{=}1] - E[Y_0 \mid D{=}0] = \underbrace{E[Y_1 - Y_0 \mid D{=}1]}_{\text{efeito em quem fez}} + \underbrace{E[Y_0 \mid D{=}1] - E[Y_0 \mid D{=}0]}_{\text{diferença de partida}} $$
Se $D$ for decidido por sorteio, o segundo termo é zero em média.
:::

::: demonstracao
Some e subtraia $E[Y_0 \mid D{=}1]$, a média que quem fez teria **sem** o curso. O lado esquerdo vira $E[Y_1 \mid D{=}1] - E[Y_0 \mid D{=}1] + E[Y_0 \mid D{=}1] - E[Y_0 \mid D{=}0]$. Os dois primeiros termos têm a mesma condição e se juntam em $E[Y_1 - Y_0 \mid D{=}1]$. Isso prova a igualdade, sem nenhuma suposição.

No sorteio, $D$ não depende de nada que a pessoa trazia, inclusive do que lhe aconteceria sem o curso. Logo $E[Y_0 \mid D{=}1] = E[Y_0 \mid D{=}0]$, e o segundo termo é zero.
:::

A palavra "em média" não é enfeite. Um sorteio com seis pessoas pode pôr as três melhores no mesmo lado. O sorteio não garante grupos iguais. Garante que a diferença seja só azar, e azar se mede.

O programa refaz a conta de Patrícia. Ele usa as taxas de quem não fez para estimar o que teria acontecido com quem fez.

```python rodar
# (fizeram, promovidos), (não fizeram, promovidos)
folha = {
    "alta": ((40, 24), (20, 12)),
    "baixa": ((10, 1), (80, 8)),
}
fez = sum(a[0] for a, _ in folha.values())
nao = sum(b[0] for _, b in folha.values())
visto_fez = sum(a[1] for a, _ in folha.values()) / fez
visto_nao = sum(b[1] for _, b in folha.values()) / nao

sem_curso = 0
for (n1, _), (n0, p0) in folha.values():
    sem_curso += n1 / fez * p0 / n0

print(f"o que se vê:          {visto_fez - visto_nao:.0%}")
print(f"quem fez, sem curso:  {sem_curso:.0%}")
print(f"diferença de partida: {sem_curso - visto_nao:.0%}")
print(f"efeito em quem fez:   {abs(visto_fez - sem_curso):.0%}")
```

## O que "zero" quer dizer com 150 pessoas
Agora uma conta que a reunião não fez. Dentro de cada grupo de avaliação, a diferença foi de 0 ponto. O diretor concluiu que o curso não serve, e Anselmo o segurou. A estatística dá razão a Anselmo com números.

Entre as 60 pessoas de avaliação alta, a margem de erro da diferença entre 24 em 40 e 12 em 20 é de 26 pontos para cada lado. Entre as 90 de avaliação baixa, de 20 pontos. Juntando os dois grupos com pesos pela precisão, sobra uma margem de cerca de **16 pontos**. O dado combina com um curso inútil. Combina também com um curso que aumenta a chance de promoção em 10 pontos, o que seria excelente, e com um que a diminui.

```svg alt="Uma régua de menos 30 a mais 30 pontos, com o zero medido no meio e uma faixa de 16 pontos para cada lado, que contém o efeito de 10 pontos" legenda="O ponto é o que se mediu. A faixa é o que o dado não consegue descartar. O efeito de 10 pontos, que já valeria a verba, está dentro dela."
<svg viewBox="0 0 400 196" font-family="system-ui"><rect width="400" height="196" fill="#0f1419"/><rect x="110" y="76" width="179" height="40" rx="8" fill="#1d3a5c" stroke="#6aaeff" stroke-width="2"/><path d="M20 96H380" stroke="#94a3b8" stroke-width="2"/><path d="M32 90V102" stroke="#94a3b8" stroke-width="2"/><text x="32.0" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">−30</text><path d="M88 90V102" stroke="#94a3b8" stroke-width="2"/><text x="88.0" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">−20</text><path d="M144 90V102" stroke="#94a3b8" stroke-width="2"/><text x="144.0" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">−10</text><path d="M200 90V102" stroke="#94a3b8" stroke-width="2"/><text x="200.0" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><path d="M256 90V102" stroke="#94a3b8" stroke-width="2"/><text x="256.0" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">+10</text><path d="M312 90V102" stroke="#94a3b8" stroke-width="2"/><text x="312.0" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">+20</text><path d="M368 90V102" stroke="#94a3b8" stroke-width="2"/><text x="368.0" y="142" font-size="15" text-anchor="middle" fill="#a9b7c6">+30</text><circle cx="200" cy="96" r="9" fill="#facc15"/><circle cx="256" cy="96" r="8" fill="none" stroke="#34d399" stroke-width="3"/><text x="186.0" y="58" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">medido: 0</text><text x="242.0" y="58" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">excelente: +10</text><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">diferença com avaliação igual</text><text x="200" y="180" font-size="15" text-anchor="middle" fill="#a9b7c6">pontos de promoção</text></svg>
```

Portanto há duas frases diferentes: "a vantagem de 30 pontos se explica pela avaliação anterior" e "o curso não tem efeito". A folha sustenta a primeira. Sobre a segunda, ela não sabe.

E o sorteio de 30 e 30? Com 80% de chance de enxergar o efeito, ele só detecta diferenças de cerca de 33 pontos. Para enxergar 10 pontos, de 40% para 50% de promoção, seriam precisas perto de **385 pessoas em cada grupo**. É por isso que o atacado deveria medir algo mais próximo do curso, como fez o estudo sueco. Promoção é um resultado raro, lento e cheio de outras causas.

## Metade dos sorteados não foi: e agora?
Sorteio decide quem **pode**. Quem vai de fato é outra história. Em Illinois, pouco mais da metade aderiu. Suponha que no atacado 30 pessoas sejam sorteadas, 18 façam o curso até o fim e 12 desistam, enquanto ninguém da espera consegue entrar. Depois, 15 das 30 sorteadas e 12 das 30 que esperam são promovidas. Deixe a margem de erro de lado por um momento, para ver a conta.

A tentação é comparar as 18 com o resto. Isso reabre a porta de entrada, porque quem termina um curso é diferente de quem desiste. A comparação protegida é a dos 30 contra os 30, 50% contra 40%: **10 pontos**. Esse é o efeito de **oferecer** o curso, com desistência e tudo, e é o número certo para decidir a verba.

E o efeito de **fazer**? Dá para chegar a ele com uma suposição.

::: teorema Do efeito de oferecer ao efeito de fazer
Se ser sorteado só muda o resultado de quem faz o curso por causa do sorteio, e se ninguém entra sem ser sorteado, então
$$ \text{efeito em quem fez} = \frac{\text{efeito de oferecer}}{\text{fração que fez}} $$
:::

::: demonstracao
Seja $c$ a fração que faz o curso quando sorteada. O sorteio põe, em média, a mesma fração $c$ de gente desse tipo nos dois grupos, embora na espera não se saiba quem são. Para os outros, $1 - c$, ser sorteado não muda nada, por suposição. A diferença média entre os grupos é, portanto, $c \times (\text{efeito em quem faz}) + (1-c) \times 0$. Divida por $c$.
:::

No exemplo, $10 \div 0{,}6 \approx 17$ pontos. Repare que a conta não olha para as 18 pessoas em separado em nenhum momento.

A suposição pode falhar. Se ser sorteado já dá prestígio, mesmo a quem desiste do curso, o sorteio mexeu com quem não o fez, e a divisão infla o resultado. E a margem de erro também é dividida por 0,6, ou seja, **cresce**. Com muita desistência, a divisão devolve um número enorme e inútil. Quando isso acontecer, a notícia importante é a desistência, assunto de [aula:cursoaplicado].

## Quanto vale esperar o resultado
Esperar parece caro porque a espera tem data e a decisão errada não tem. Dá para comparar as duas na mesma moeda. Os números são inventados. Ampliar o curso custa 200 mil. Se ele funcionar, rende 500 mil em equipes que param de perder gente. Se não funcionar, rende zero. Hoje a sala acredita em 40% de chance de funcionar.

Ampliar já rende, em média, $0{,}4 \times 500 - 200 = 0$. É uma aposta sem ganho esperado. Agora suponha um sorteio que custe 20 mil, entre organização e atraso, e que revele a verdade. Em 40% dos casos ele dirá "funciona", e a empresa amplia e ganha 300 mil. Nos outros 60%, ela não gasta. A média é $0{,}4 \times 300 - 20 = 100$ mil. A informação vale mais do que custa.

Nenhum sorteio revela a verdade inteira. Suponha que ele acerte oito em cada dez vezes, para os dois lados. Em 32% dos casos dirá "sim" com razão, e em 12% dirá "sim" por engano. A média cai para $0{,}32 \times 300 - 0{,}12 \times 200 - 20 = 52$ mil. Continua melhor do que decidir hoje.

A conta muda de resposta em situações reconhecíveis. Se a sala já tivesse 90% de certeza, com bons motivos, ampliar já renderia $0{,}9 \times 500 - 200 = 250$ mil, e o mesmo teste levaria a uma média menor. **Teste o que está em dúvida e custa caro.** O que quase todos sabem, ou o que é barato, faça e acompanhe. O raciocínio de adiar para aprender está em [aula:opcoes].

## Que força teria de ter a causa escondida?
Quando não há sorteio, sempre se pode dizer "deve haver algo por trás". Para não virar um coringa que derruba qualquer estudo, a objeção precisa ter tamanho. Tyler VanderWeele e Peng Ding mostram como medi-lo.

Trabalhe com razões. Quem fez o curso foi promovido 2,5 vezes mais. Uma causa comum escondida tem dois braços: quantas vezes ela é mais comum entre quem fez, $RR_1$, e quantas vezes ela multiplica a promoção, $RR_2$. O máximo que ela consegue fabricar sozinha é [@vanderweele2017]

$$ B = \frac{RR_1 \times RR_2}{RR_1 + RR_2 - 1} $$

No atacado conhecemos a causa. A avaliação alta aparece em 80% de quem fez e 20% de quem não fez: $RR_1 = 4$. E leva a promoção de 10% para 60%: $RR_2 = 6$. Então $B = 24/9 \approx 2{,}67$. É mais do que 2,5. A avaliação anterior tem força para explicar tudo, como a folha mostrou.

Invertendo a fórmula, chega-se ao **valor E**: a força mínima, igual nos dois braços, que uma causa escondida precisaria ter para apagar o resultado.

$$ E = RR + \sqrt{RR\,(RR-1)} \qquad\Rightarrow\qquad 2{,}5 + \sqrt{2{,}5 \times 1{,}5} \approx 4{,}4 $$

A objeção agora tem cara: "você está dizendo que existe algo quatro vezes mais comum em quem fez o curso, que também quadruplica a promoção. O quê?". No atacado, a resposta vem na hora. Em outro caso, pode não vir, e o resultado sai fortalecido.

::: limite O valor E não absolve ninguém
Ele mede uma causa escondida de cada vez e não diz se ela existe. Não trata de quem saiu da conta, nem de erro de medida. Um valor alto com uma porta óbvia continua sendo um resultado ruim.
:::

## Os aviões, com a conta que costuma faltar
A história é contada assim: os militares queriam reforçar as partes do avião com mais furos, e Abraham Wald respondeu que se reforçassem as partes **sem** furos, porque os aviões atingidos ali não voltavam. É uma ótima anedota, e esconde o melhor. Wald não deu um palpite esperto. Ele fez uma conta.

Marc Mangel e Francisco Samaniego publicaram um resumo dos memorandos e um exemplo com números fictícios. De 400 aviões, 380 voltam. Os que voltaram têm 102 furos, contados por parte. E se conhece a fração da área que cada parte ocupa [@mangel1984, p. 260].

O raciocínio: se os tiros se espalham pela área, o motor, com 26,9% da área, deveria ter 26,9% dos furos. Entre os que voltaram, tem 18,6%. Os furos que **faltam** estão nos aviões que não voltaram. A chance de sobreviver a um tiro em uma parte é a proporção entre os furos vistos e os esperados, multiplicada pela chance geral de sobreviver a um tiro, que sai de outra equação e vale 0,851.

```python rodar
partes = {
    "motor": (0.269, 19),
    "fuselagem": (0.346, 39),
    "combustível": (0.154, 18),
    "resto": (0.231, 26),
}
GERAL = 0.851  # chance de sobreviver a um tiro qualquer
total = sum(furos for _, furos in partes.values())

for nome, (area, furos) in partes.items():
    vistos = furos / total
    chance = vistos / area * GERAL
    print(f"{nome:12} esperado {area:.0%}  visto {vistos:.0%}  sobrevive {chance:.0%}")
```

O motor é o ponto fraco: 59% de chance de sobreviver a um tiro ali, contra mais de 90% em qualquer outra parte. São os valores da tabela do artigo [@mangel1984, p. 264].

```svg alt="Quatro partes do avião com duas barras cada: furos esperados pela área e furos vistos em quem voltou; no motor, os vistos são bem menos do que os esperados" legenda="Compare as duas barras de cada parte. Onde a azul, dos furos vistos, fica bem abaixo da cinza, faltam aviões."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="14" y="44" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">motor</text><rect x="126" y="14" width="151" height="22" rx="4" fill="#64748b"/><rect x="126" y="40" width="104" height="22" rx="4" fill="#6aaeff"/><text x="282.64" y="30" font-size="15" text-anchor="start" fill="#a9b7c6">27%</text><text x="236.16" y="57" font-size="15" text-anchor="start" fill="#6aaeff">19%</text><text x="14" y="112" font-size="16" text-anchor="start" fill="#e6edf3">fuselagem</text><rect x="126" y="82" width="194" height="22" rx="4" fill="#64748b"/><rect x="126" y="108" width="214" height="22" rx="4" fill="#6aaeff"/><text x="325.76" y="98" font-size="15" text-anchor="start" fill="#a9b7c6">35%</text><text x="345.92" y="125" font-size="15" text-anchor="start" fill="#6aaeff">38%</text><text x="14" y="180" font-size="16" text-anchor="start" fill="#e6edf3">combustível</text><rect x="126" y="150" width="86" height="22" rx="4" fill="#64748b"/><rect x="126" y="176" width="99" height="22" rx="4" fill="#6aaeff"/><text x="218.24" y="166" font-size="15" text-anchor="start" fill="#a9b7c6">15%</text><text x="230.56" y="193" font-size="15" text-anchor="start" fill="#6aaeff">18%</text><text x="14" y="248" font-size="16" text-anchor="start" fill="#e6edf3">resto</text><rect x="126" y="218" width="129" height="22" rx="4" fill="#64748b"/><rect x="126" y="244" width="143" height="22" rx="4" fill="#6aaeff"/><text x="261.36" y="234" font-size="15" text-anchor="start" fill="#a9b7c6">23%</text><text x="274.79999999999995" y="261" font-size="15" text-anchor="start" fill="#6aaeff">26%</text><path d="M274 51H337" stroke="#fb8b8b" stroke-width="0"/><rect x="14" y="296" width="16" height="16" rx="3" fill="#64748b"/><text x="38" y="310" font-size="15" text-anchor="start" fill="#e6edf3">esperado pela área</text><rect x="196" y="296" width="16" height="16" rx="3" fill="#6aaeff"/><text x="220" y="310" font-size="15" text-anchor="start" fill="#e6edf3">visto em quem voltou</text></svg>
```

Repare em um detalhe que a anedota apaga. A fuselagem é a parte com **mais** furos, e 94% dos tiros nela não derrubam o avião. O motor não estava "sem furos". Tinha 19. O que o denunciou foi ter **menos do que deveria**. Para usar a ideia na empresa, falta sempre este segundo número: quantos casos seriam esperados se ninguém tivesse saído?

Há também a suposição. A conta precisa saber como os tiros se distribuem. Wald reconheceu que os dados dos sobreviventes não permitem descobrir isso e a vulnerabilidade ao mesmo tempo: alguém tem de trazer uma das duas informações de fora [@mangel1984, p. 266]. Nem um gênio tira a causa só da tabela.

## Sobreviver faz o risco parecer sabedoria
Jerker Denrell levou o argumento para os livros de administração. Quem observa empresas existentes só vê as que sobraram, e livros e revistas preferem as que venceram. Práticas arriscadas, mesmo sem relação com o desempenho no conjunto, parecem ligadas ao sucesso entre as sobreviventes [@denrell2003]. Um exemplo pequeno, inventado para a aula, mostra por quê.

Cem empresas prudentes rendem 10 todo ano. Cem empresas ousadas rendem 40 ou perdem 20, com meio a meio de chance. A média das duas estratégias é a mesma: $(40 - 20)/2 = 10$. Quem perde fecha. No ano seguinte, a pesquisa visita quem está de porta aberta: cem prudentes com média 10 e cinquenta ousadas com média 40. O livro se chama "O que as ousadas têm em comum". Todos os números dele estão certos.

A pergunta que o desmonta não é sobre as ousadas que visitamos. É: "quantas começaram?".

## Quanto do salto era volta?
O exercício da parte curta usou lojas idênticas, e a volta à média foi completa. Lojas reais têm diferenças que ficam. Quanto se deve esperar, então?

Escreva a nota do mês como qualidade, que dura, mais sorte, que muda: $X_1 = Q + e_1$ e $X_2 = Q + e_2$, com a mesma média $\mu$. Chame de $\rho$ a fração da variação que vem da qualidade. Quando dois meses são comparados sem nenhuma ação, $\rho$ é a correlação entre eles.

::: teorema A volta esperada
Se qualidade e sorte têm distribuição normal e a sorte de um mês não depende da do outro, um grupo escolhido pela nota do primeiro mês, com média $m$, terá no segundo mês, sem que ninguém faça nada, média esperada
$$ \mu + \rho\,(m - \mu). $$
:::

::: demonstracao
A sorte do segundo mês tem média zero e não depende do primeiro, logo $E[X_2 \mid X_1] = E[Q \mid X_1]$. Com distribuições normais, $E[Q \mid X_1]$ é uma reta em $X_1$ que passa pela média, com inclinação $\mathrm{Cov}(Q, X_1)/\mathrm{Var}(X_1)$. Como $e_1$ não depende de $Q$, essa covariância é $\mathrm{Var}(Q)$, e a inclinação é $\mathrm{Var}(Q)/[\mathrm{Var}(Q)+\mathrm{Var}(e)] = \rho$. Então $E[X_2 \mid X_1] = \mu + \rho(X_1 - \mu)$. Tire a média dentro do grupo escolhido e o resultado aparece.
:::

Com média 50 e as dez piores em 33:

| Correlação entre meses | Nota esperada sem visita | Subida que não é da visita |
|---|---|---|
| 0 (só sorte) | 50 | 17 |
| 0,3 | 44,9 | 11,9 |
| 0,6 | 39,8 | 6,8 |
| 0,9 | 34,7 | 1,7 |

A tabela transforma uma suspeita em medida. Calcule a correlação entre dois meses **sem** visita. Se for 0,6 e as lojas visitadas subirem para 50, dá para dizer que cerca de 7 dos 17 pontos viriam de qualquer modo. Os outros 10 merecem investigação. O melhor remédio continua sendo sortear visitas entre as vinte piores.

Francis Galton encontrou o fenômeno com sementes e depois com a altura de famílias: filhos de pais muito altos tendem a ser altos, e menos que os pais. Ele procurou uma explicação na hereditariedade, no peso dos antepassados [@galton1886]. A conta acima não usa hereditariedade nenhuma. O mesmo vale para lojas, notas e jogadores de futebol. Adrian Barnett e colegas acrescentam o que piora o efeito: medida imprecisa e acompanhamento só de quem foi escolhido pelo valor inicial [@barnett2004].

## A porta de saída também fabrica relações
Um último mecanismo, menos conhecido. Suponha que uma empresa contrate quem tem ótima técnica **ou** ótima conversa. Na população, as duas coisas não têm relação: cada uma aparece em 10% das pessoas, ao acaso. Entre as **contratadas**, aparece uma relação forte e falsa.

Conte em mil candidatos. Técnica ótima: 100. Conversa ótima: 100. As duas: 10. Contratados: 190. Entre as 100 contratadas com ótima conversa, 10 têm ótima técnica: 10%. Entre as 90 contratadas **sem** ótima conversa, todas têm ótima técnica: 100%. Alguém olhará a equipe e dirá que gente boa de conversa é fraca de técnica. A frase descreve a porta de contratação, e não as pessoas.

Gareth Griffith e colegas alertaram para isso em estudos sobre covid-19 feitos com quem foi testado, internado ou baixou um aplicativo. Em um deles, a associação entre um remédio de pressão e a doença ia de "o dobro do risco" a "leve proteção" conforme o pedaço da amostra [@griffith2020]. Em uma empresa, os pedaços se chamam "quem respondeu à pesquisa", "quem abriu chamado" e "quem ainda trabalha aqui".

## O tempo que ninguém poderia ter perdido
Uma versão da porta de saída engana especialistas. "Quem concluiu a trilha de dois anos fica, em média, seis anos na empresa; os demais, três." A trilha retém gente? Para **concluir** dois anos de trilha é preciso estar na empresa há dois anos. Quem saiu no oitavo mês foi parar, por definição, no grupo dos "demais". O nome é **tempo imortal**: um período em que o grupo favorecido não podia sair.

Uma revisão citada por Edouard Fu achou esse erro em 57% dos estudos de observação que examinou [@fu2023]. O conserto se chama **ensaio-alvo**: antes de abrir os dados, escreva o experimento que você faria se pudesse. Quem poderia entrar? O que cada grupo faria? **Em que dia começa a contagem?** Depois imite-o com os dados que existem. Na trilha, o dia zero é o da **matrícula**, e a comparação é entre quem se matriculou e quem poderia ter se matriculado naquele dia, tenha concluído ou não.

# quebre
## Quem respondeu à pesquisa já estava melhor
A nota 4,6 do curso falava por cinco das doze pessoas. Quanto isso distorce, em uma pesquisa grande e bem feita? Mark Czeisler e colegas mediram. Em abril de 2020, 4.039 pessoas nos Estados Unidos responderam sobre saúde mental e foram convidadas a responder outras três vezes. Só 939, ou 23%, completaram as quatro.

Como estava, **em abril**, quem depois sumiu? Pior. Quem respondeu uma única vez tinha 43% mais sintomas de depressão e 30% mais de ansiedade do que quem ficou até o fim, já descontadas idade, renda e outras características [@czeisler2021]. Olhar só quem respondeu a tudo mostraria uma população mais saudável do que ela era, e uma evolução mais tranquila do que foi.

Pesquisas de clima têm a mesma porta. Quem está esgotado não abre o formulário. Quem já saiu não o recebe. Uma alta na nota de satisfação pode significar que os insatisfeitos foram embora. Por isso a taxa de resposta deve vir ao lado da nota, **e** a comparação de quem parou de responder com quem ficou, usando a última resposta que cada um deu.

No mercado financeiro, a porta é fechada de propósito. Guilherme Cordeiro, em dissertação na Fundação Getulio Vargas, estudou 1.106 fundos de ações brasileiros entre 2004 e 2012, contando os que foram liquidados ou incorporados. Descreve a prática de encerrar os fundos com pior resultado para preservar o histórico do conjunto, o que superestima o retorno do que restou [@cordeiro2012]. Um ranking de "nossos produtos de dez anos" tem o mesmo defeito em qualquer setor: só aparece quem chegou aos dez.

## O caso que todos citam contra os estudos sem sorteio
Durante anos, grandes estudos de observação sugeriram que a terapia hormonal depois da menopausa **reduzia** o risco de doença do coração. Então veio um grande ensaio com sorteio, e o risco foi **maior**: 24% a mais na média de cinco anos e meio, 68% a mais nos dois primeiros. A lição popular ficou assim: observação engana, sorteio acerta.

Miguel Hernán e colegas não se contentaram. Voltaram aos dados de observação das mesmas enfermeiras e os analisaram **como se fossem um ensaio**: em cada momento, quem começou a terapia contra quem não começou, com a contagem partindo desse dia. O risco nos dois primeiros anos apareceu 42% maior, parecido com o do sorteio, embora com margem larga, de 8% a menos até 120% a mais. As diferenças restantes diminuíram quando se considerou há quanto tempo cada mulher estava na menopausa [@hernan2008].

A conclusão deles: a maior parte da discrepância vinha do tempo desde a menopausa e da duração do acompanhamento, e não da falta de sorteio. O modo de montar a comparação também pesava. Deixar de fora o começo do uso esconde o período de maior risco, e quem chega à contagem já passou por ele. É a porta de saída. Isso muda o que se faz na segunda-feira. Antes de dizer "sem sorteio não dá", confira o dia zero.

## Causa sem sorteio existe, e negá-la pode matar
Ninguém sorteou crianças para fumar por quarenta anos. Sabemos que cigarro causa câncer de pulmão assim mesmo. O caminho foi longo. Entre os críticos estava Ronald Fisher, um dos criadores da análise de experimentos com sorteio. Ele propôs uma causa comum: um gene que levaria a fumar e a adoecer.

A objeção era legítima e tinha tamanho. Por isso pôde ser enfrentada. Pesquisadores procuraram gêmeos idênticos em que um fumava e o outro não. Mesmo gene, conduta diferente. Em um estudo finlandês com 22 pares em que ao menos um tinha morrido, o fumante morreu primeiro em 17. Nas nove mortes por doença do coração, o fumante morreu primeiro em todas. Para câncer de pulmão, os números eram minúsculos [@freedman2002, p. 15-16]. Freedman resume: Fisher foi refutado por estudos bem desenhados e dados relevantes, e não por argumentos gerais.

Austin Bradford Hill escreveu em 1965 os nove pontos de vista que ajudam a julgar uma causa sem sorteio. Eles estão aplicados a uma investigação em [aula:a3]. Kristen Fedak e colegas os releram com a biologia atual e notam que só um é aceito por quase todos como indispensável: a causa vem **antes** [@fedak2015]. Os outros são indícios. Hill nunca os ofereceu como lista de conferência.

## "Correlação não é causa" também é uma arma
A frase está certa e pode ser usada para não fazer nada. Quando alguém mostra que as queixas de assédio se concentram em uma chefia, e ouve "correlação não é causa", o que se pede é um padrão de prova que ninguém exigiu do painel de vendas na mesma manhã.

Duas perguntas ajudam a separar cuidado de manobra.

1. **O que custa agir se estivermos errados, e o que custa não agir?** Afastar um equipamento suspeito custa pouco. Ampliar a verba de um curso por um ano custa mais. Proteger quem denuncia não espera estatística.
2. **O padrão é o mesmo para as notícias boas?** Se a empresa pede sorteio para acreditar em um problema e uma barra colorida para acreditar em um sucesso, o método virou escudo.

Exigir prova é um poder. Quem o tem deve usá-lo primeiro com o próprio projeto. Foi o que Patrícia fez.

## O que o sorteio não compra
Angus Deaton e Nancy Cartwright, um economista e uma filósofa, listaram o que se costuma prometer a mais. O sorteio não iguala os grupos em tudo; só em média. Não garante uma estimativa precisa. E o resultado vale para **quem participou**; levá-lo a outras pessoas exige um argumento que o próprio experimento não dá [@deaton2016].

No atacado, isso ganha nomes:

| O que pode dar errado | Como aparece | O que fazer |
|---|---|---|
| Os grupos conversam | Quem espera aprende com quem fez | Sortear lojas inteiras, e não pessoas |
| O efeito sobre um não é o efeito sobre todos | Se todos fizerem, as vagas de chefia continuam as mesmas | Medir competência, e não só promoção |
| Quem espera desanima | "Não me escolheram" | Contar do sorteio e da data antes |
| Gente some | Quem vai mal deixa de responder | Contar todos os sorteados, inclusive quem não fez |
| Só voluntários entram no sorteio | O resultado não vale para quem recusou | Descrever quem recusou |

A quarta linha tem regra com nome: **análise por intenção**. Compare os grupos **como foram sorteados**, mesmo que alguém sorteado não tenha ido. Tirar os faltosos refaz a porta que o sorteio tinha fechado. O estudo de Illinois mostrou como participantes e não participantes já eram diferentes.

O último item da tabela não é argumento contra sortear. Leonardo Rosa, em dissertação na Universidade de São Paulo, analisou o programa Jovem de Futuro, em que escolas públicas de ensino médio foram **sorteadas** para receber apoio de gestão e dinheiro. Houve ganho nas notas em quatro das cinco regiões [@rosa2015]. A quinta região faz a pergunta que nenhum sorteio responde sozinho: o que havia lá de diferente?

## O efeito médio esconde quem perde
"O curso tem efeito zero" pode ser verdade de dois jeitos. Ninguém mudou. Ou metade ganhou 10 pontos, e metade perdeu 10. A média é a mesma, e a decisão é oposta.

Efeitos desiguais são a regra. No Pronatec, a tese de Rosa achou resultado **menor para mulheres**, mais forte para jovens e **nulo** para quem se inscreveu por conta própria, sem encaminhamento de um ministério [@rosa2021]. O número único de 16% a 20% não descreve nenhum desses grupos. O primeiro deles também pede uma pergunta que a planilha não faz: o curso ensinou menos, ou o mercado pagou menos pelo mesmo diploma? As duas respostas levam a ações diferentes, e só a primeira é problema do curso.

O risco do outro lado é igual. Quem abre um resultado em vinte grupos acha um que brilha por acaso, como se vê em [aula:lermetrica]. A saída tem três partes: escrever **antes** quais grupos serão olhados e por quê, tratar os achados inesperados como perguntas para a próxima turma e nunca concluir "funcionou para A e não para B" só porque A passou no teste e B não. A diferença entre os dois também precisa ser testada, e quase sempre é incerta.

## Quando a seta dá a volta
Algumas relações não têm um começo. Equipe com bom resultado recebe os melhores projetos, e os melhores projetos dão bom resultado. Loja bonita vende mais, e quem vende mais recebe a reforma. Perguntar "o que causa o quê" em uma foto não leva a lugar nenhum, porque as duas setas existem.

O que ajuda é pôr datas e um ponto de partida. A reforma de **janeiro** mudou as vendas de **março**, comparada com lojas que tinham as mesmas vendas em dezembro? E as vendas de março mudaram a reforma de junho? São duas perguntas, cada uma com a sua comparação. Às vezes a resposta mais útil não é um efeito, e sim o laço: uma pequena vantagem inicial, talvez de sorte, que o próprio sistema de prêmios alimenta. Quem distribui projetos pode quebrá-lo sorteando alguns.

## Controlar a coisa errada piora a conta
"Ajustamos por tudo o que tínhamos" soa como rigor. Carlos Cinelli, Andrew Forney e Judea Pearl reuniram dezoito desenhos pequenos em que acrescentar uma variável ajuda, não muda nada ou **estraga** [@cinelli2022]. Dois estragos cabem no atacado.

**Ajustar pelo caminho.** O curso melhora a conversa com a equipe, e a conversa leva à promoção. Se você comparar pessoas com a mesma nota de conversa **depois** do curso, terá apagado o que ele fez.

**Ajustar por uma consequência de duas causas, mesmo que ela venha antes.** Este é traiçoeiro. A regra "se veio antes, pode ajustar" falha quando a variável anterior é ela mesma fruto de duas causas escondidas, uma ligada à ação e outra ligada ao resultado. Os autores mostram que ajustar por ela cria uma relação que não existia [@cinelli2022, p. 5]. Daí a utilidade de desenhar as setas antes de escolher as colunas.

## Ausência de correlação também engana
A turma aprende que correlação não é causa e tira a conclusão gêmea, que é falsa: "não há correlação, então não há causa". Pense em uma casa com um bom termostato. O aquecedor trabalha mais nas noites frias, e a temperatura da sala fica em 21 graus o ano todo. Quem cruzar o gasto do aquecedor com a temperatura **da sala** não achará relação nenhuma, e poderá sugerir desligá-lo.

Empresas têm muitos termostatos. A gerência põe mais gente nas lojas com mais fila, e a satisfação fica parecida em todas. Um analista conclui que número de pessoas no caixa não influencia a satisfação. Influencia tanto que alguém o usa todos os dias para mantê-la parada.

O sinal de alerta é este: **a ação é decidida olhando para o resultado que ela deveria mudar?** Quando a resposta é sim, os dados do dia a dia escondem o efeito, às vezes invertem o sinal, e só uma variação que não venha da decisão, como uma falta inesperada ou um sorteio, consegue mostrá-lo.

## A conta põe um teto no que a coincidência pode explicar
Nem toda pergunta sobre causa pede um experimento. Quando o número é feito de parcelas conhecidas, uma parte da resposta sai de uma conta. A outra parte é uma lista de coisas que aconteceram perto, e ela não prova nada.

No atacado de Anselmo, as horas extras custaram 69.300 no mês, contra 60.000 no anterior. Na mesma semana em que a curva subiu, Caio publicou em algumas lojas um programa novo de escala. O diretor já escreveu o aviso: "suspender o programa". Os números são inventados.

Anselmo pega dois pares de números. Antes, 2.000 horas a 30. Agora, 2.100 horas a 33, porque o reajuste anual começou naquele mês.

- **Preço da hora:** $3 \times 2.000 = 6.000$.
- **Quantidade de horas:** $100 \times 33 = 3.300$.
- **Soma:** 9.300, a diferença inteira.

O programa de escala não muda o valor da hora. Então, mesmo que tudo o que se diz dele seja verdade, ele explica no máximo 3.300, ou 35% da alta. **A conta não achou a causa. Ela pôs um teto na acusação.** Os outros 65% vieram de um reajuste que todos naquela sala tinham aprovado.

A prática da autora separa as duas coisas na folha. Em cima, a causa que se calcula: preço, quantidade, item novo, item que saiu. Embaixo, com o título "mesma semana", o que se lista: a escala nova, um feriado, duas lojas em obra. Uma pessoa, com nome, diz se algum item da lista explica a parcela, e como conferiu. Como separar as parcelas de uma fatura está em [aula:focus].

### Dos 3.300, quanto é do programa?
Aqui voltam as ferramentas desta aula. O programa entrou em 12 das 40 lojas.

| Lojas | Horas antes | Horas depois | Variação |
|---|---|---|---|
| Com o programa novo | 600 | 606 | +1% |
| Sem o programa | 1.400 | 1.494 | +7% |

As horas subiram quase só onde o programa **não** estava. A tabela não prova que ele ajuda. As 12 lojas foram escolhidas por Caio, que pode ter começado pelas mais organizadas, e um mês é pouco. Ela mostra que suspender o programa seria uma aposta contra o que se vê.

::: limite A parcela também não é a causa última
"Subiu porque houve 100 horas a mais" é aritmética. Fica sem resposta por que houve mais horas. A decomposição diz **onde** procurar, com que tamanho, e quem chamar para a conversa. E ela supõe que as parcelas não se mexem juntas. Se o reajuste tiver levado alguém a pedir mais horas, uma parte da quantidade nasceu do preço.
:::

### Por que a coincidência convence, e quando ouvi-la
A proximidade no tempo não é uma pista tola. Benjamin Treynor Sloss, que fundou no Google a área que cuida dos serviços no ar, escreveu que cerca de 70% das paradas vêm de mudanças em um sistema em uso [@sloss2016]. É a experiência de uma empresa, com falhas técnicas, sem o método da contagem. Ela justifica **olhar a lista primeiro**. Não justifica pular a conferência, porque quem procura só mudanças recentes sempre achará uma. Em qualquer semana de uma empresa viva, algo foi publicado.

Os interesses ajudam a entender a pressa. O diretor quer mostrar que agiu. Suspender um programa é visível e custa pouco a ele. A gerente de pessoas sabe do reajuste e ficou calada, porque ninguém perguntou e a conta parecia ser contra a área dela. Caio sabe que a tabela o favorece e teme parecer que inventou a defesa. Por isso foi Anselmo quem a levou.

| Caminho | Ganha | Perde |
|---|---|---|
| Suspender já | Um gesto rápido | As 12 lojas voltam à planilha, e a próxima publicação será anunciada mais tarde e mais baixo |
| Manter e não falar no assunto | Paz por um mês | A suspeita fica, sem ter sido examinada |
| Manter, sortear as próximas 14 lojas entre as 28 e olhar de novo em dois meses | Uma comparação justa | Dois meses de dúvida, e metade das lojas espera |

O diretor aceita a terceira e pede uma frase para o aviso. Anselmo escreve: "das horas extras a mais, dois terços vêm do reajuste. O restante está nas lojas sem a escala nova. Vamos comparar por sorteio e voltamos em maio".

::: exercicio Ponha o teto
A conta de telefone de uma clínica subiu de 1.000 para 1.260. O plano por linha passou de 50 para 60, e as linhas foram de 20 para 21. Na mesma semana, chegou uma recepcionista nova, e há quem diga que ela "liga demais". Calcule as parcelas, diga qual é o teto do que ela explica e escreva o que você diria a quem fez o comentário.
:::
::: solucao
Preço: $10 \times 20 = 200$. Quantidade: $1 \times 60 = 60$. Soma: 260. O plano é por linha, e não por ligação: ligar mais não muda a conta. O teto dela é zero, ou 60, se a linha nova foi aberta para ela, e essa foi uma decisão da clínica. A frase: "a conta subiu por causa do plano e de uma linha a mais. Ela não teve parte nisso. Já que o nome dela circulou, quero que a correção circule também".

**Correção, de 0 a 5.** As parcelas fecham em 260 (1). Percebe que a conta não depende do número de ligações (2). Atribui a linha nova a quem decidiu (1). Repara a reputação, e não só o número (1).
:::

**Um degrau acima.** Quem é principal traz a conta antes que a história se forme, porque desfazer uma acusação custa mais do que evitá-la. Uma diretora repara em quem ficou calado: se a gerente que sabia do reajuste não falou, o problema da reunião não era estatístico. Ela abre a próxima perguntando "o que nós aprovamos que mexe neste número?".

## Quando a causa vira culpado
Resta o erro mais humano. "O que causou a queda?" vira "quem causou a queda?" em uma respiração. As contas desta aula são sobre médias de grupos. Um curso pode aumentar em 10 pontos a chance de promoção e não ter sido a razão da promoção de Renata. A pergunta sobre **uma** pessoa é mais difícil do que a pergunta sobre cem, porque o caminho não tomado dela não tem substituta. Quem precisa investigar um caso único deve reconstruir a sequência, como em [aula:a3], e não apontar para uma média.

Há também gente do outro lado do sorteio. Experimentar com pessoas pede três cuidados, mesmo quando a lei não obriga a nenhum: dizer que há um sorteio, não pôr ninguém pior do que estaria sem ele e combinar antes o que fará a empresa parar. Experimentos em saúde seguem regras próprias e passam por comitê de ética. Se houver dado pessoal, a conversa começa em [aula:lgpdpapeis]. E, se o teste mexer em salário, jornada ou dispensa, chame o jurídico antes, e não depois.

# agora
## Exercícios, da porta à demonstração
::: exercicio 1. Que porta é esta?
Para cada frase, diga por qual porta a comparação foi montada, ou se a seta pode estar invertida. (a) "Clientes que falam com o suporte cancelam mais. O suporte está afastando clientes." (b) "Nossos clientes de dez anos adoram o produto." (c) "Demos uma bronca nos cinco piores vendedores e quatro melhoraram." (d) "Equipes com mais reuniões entregam com mais atraso." (e) "Quem usa o painel vende mais."
:::

::: solucao
(a) Porta de entrada: fala com o suporte quem já teve problema, e o problema leva a cancelar. (b) Porta de saída: quem não gostava não chegou aos dez anos. (c) Porta do resultado: foram escolhidos por estarem mal naquele mês. (d) Seta invertida, possivelmente: o atraso faz marcar reuniões. Também pode haver causa comum, como um projeto difícil. (e) Entrada: bons vendedores procuram ferramentas. Pode ser inclusive verdade que o painel ajuda. A frase, sozinha, não separa.

Em (d) e (e), mais de uma resposta é aceitável. O que não se aceita é parar na frase.
:::

::: exercicio 2. A diferença de partida do aplicativo
Números inventados. Uma loja tem 400 clientes com o aplicativo, e 300 deles já gastavam muito. Tem 600 sem o aplicativo, e 150 já gastavam muito. Entre os que gastavam muito, 50% voltaram no mês, com ou sem aplicativo. Entre os demais, 20%, com ou sem. (a) Qual a taxa de retorno em cada grupo? (b) Quanto é diferença de partida? (c) Vale pagar para empurrar o aplicativo?
:::

::: solucao
(a) Com: $(300 \times 0{,}5 + 100 \times 0{,}2)/400 = 170/400 = 42{,}5\%$. Sem: $(150 \times 0{,}5 + 450 \times 0{,}2)/600 = 165/600 = 27{,}5\%$. (b) Dentro de cada faixa a diferença é zero, então os 15 pontos são todos de partida. (c) O dado não mostra efeito nenhum sobre o retorno. Antes de decidir, ofereça o aplicativo a uma parte sorteada. "Já gastava muito" pode ser um retrato grosseiro do cliente, e poderia haver diferença escondida para qualquer lado.
:::

::: exercicio 3. Quanto era volta?
Em uma central, a nota média de atendimento é 70. As doze pessoas com pior nota em março tiveram média 52 e receberam um treinamento. Em abril, tiveram 64. Entre outros pares de meses sem treinamento, a correlação das notas é 0,5. Quanto da melhora se esperaria sem treinamento? O que sobra é efeito?
:::

::: solucao
Esperado sem ação: $70 + 0{,}5 \times (52 - 70) = 61$. A volta explica 9 dos 12 pontos. Sobram 3. Podem ser efeito, podem ser acaso: com doze pessoas, uma sobra desse tamanho é comum. A frase honesta é "a nota subiu 12 pontos, dos quais cerca de 9 aconteceriam de qualquer modo; os outros 3 não dá para atribuir com segurança". Para saber, sorteie seis das doze piores na próxima vez, e junte vários meses.
:::

::: exercicio 4. A objeção com tamanho
Números inventados. Ficar na empresa por mais dois anos é 1,6 vez mais comum entre quem trabalha em casa. Um colega objeta: "é que quem trabalha em casa tem mais tempo de empresa". Você descobre que ter muitos anos de empresa é 2 vezes mais comum em quem trabalha em casa e torna a permanência 2 vezes mais provável. (a) A objeção explica tudo? (b) Que força mínima teria de ter uma causa escondida para isso?
:::

::: solucao
(a) $B = (2 \times 2)/(2 + 2 - 1) = 4/3 \approx 1{,}33$. O máximo que essa causa fabrica é 1,33, menor que 1,6. Descontada, sobra ao menos $1{,}6/1{,}33 = 1{,}2$. Ela explica uma parte, e não tudo. (b) $E = 1{,}6 + \sqrt{1{,}6 \times 0{,}6} \approx 2{,}6$ nos dois braços. É uma força modesta. Uma combinação de cargo, idade dos filhos e distância de casa poderia chegar lá. O resultado merece um estudo melhor, e não uma manchete.
:::

::: exercicio 5. Faça a conta de Wald com clientes
Entraram 2.000 clientes: 40% no plano básico, 35% no médio e 25% no completo. Hoje há 1.000 ativos: 250 no básico, 400 no médio e 350 no completo. O relatório diz: "nosso cliente típico é do plano médio". Calcule o que falta no relatório.
:::

::: solucao
Entraram 800, 700 e 500. Permanecem $250/800 = 31\%$, $400/700 = 57\%$ e $350/500 = 70\%$. O plano básico era o maior na entrada e perdeu quase sete em cada dez pessoas. A frase do relatório é verdadeira para quem ficou, e esconde onde a empresa sangra.

Como com os aviões, foi preciso um número de fora da tabela dos sobreviventes: quantos entraram em cada plano. Falta ainda perguntar por quê. Um plano básico pode atrair gente que só queria experimentar.
:::

::: exercicio 6. Demonstração
Duas qualidades $A$ e $B$ são independentes na população, com $P(A) = p$ e $P(B) = q$, ambas entre 0 e 1. Entra na amostra quem tem **ao menos uma**. Mostre que, dentro da amostra, (a) $P(A)$ é maior que na população e (b) ter $B$ torna $A$ menos provável.
:::

::: solucao
Seja $S$ o evento "entrou". $P(S) = 1 - (1-p)(1-q)$, menor que 1.

(a) Quem tem $A$ sempre entra. Logo $P(A \mid S) = p/P(S) > p$.

(b) Quem tem $B$ sempre entra, então, entre os que têm $B$, estar na amostra não acrescenta nada: $P(A \mid B, S) = P(A \mid B) = p$, pela independência. Quem **não** tem $B$ só entra se tiver $A$: $P(A \mid \text{não } B, S) = 1$. Como $p < 1$, dentro da amostra ter $B$ reduz a chance de ter $A$, de 1 para $p$.

Com $p = q = 0{,}1$, são os números da contratação. Nenhuma pessoa mudou. Mudou quem foi olhado.
:::

::: exercicio 7. Conserte a frase sem esvaziá-la
Reescreva para que cada frase diga o que o dado permite e ainda seja útil. (a) "O novo layout aumentou as vendas em 12%": as vendas subiram 12% no mês do layout, que foi dezembro. (b) "Mentoria reduz a saída de talentos": quem se inscreveu na mentoria sai menos. (c) "Nada indica que a mudança de turno cause acidentes": houve 3 acidentes em 20 turnos novos e 2 em 20 antigos.
:::

::: solucao Uma possibilidade
(a) "As vendas foram 12% maiores no mês do novo layout. Dezembro costuma subir; comparado com dezembro passado, o aumento foi de tanto." (b) "Quem se inscreve na mentoria sai menos. Ainda não sabemos se é a mentoria ou o perfil de quem se inscreve. Na próxima turma há mais inscritos que vagas, e vamos sortear."

(c) "Com 20 turnos de cada lado, o dado não distingue 'sem risco' de 'risco bem maior'. Até termos mais meses, mantemos a pausa extra." A frase original usa a falta de prova como prova. É o erro oposto ao dos outros dois, e o mais perigoso.
:::

## Um caso de qualificação: as câmeras nos ônibus
::: exercicio 8. Duas páginas para a assembleia
Empresa e números inventados. A cooperativa Linha Verde tem 200 ônibus. No ano passado instalou câmeras com alerta sonoro nos 40 com **mais** ocorrências. Ocorrência é qualquer registro, de freada brusca a colisão.

| | Ano 1, sem câmera | Ano 2 |
|---|---|---|
| Os 40 com câmera | 10,0 por ônibus | 6,0 |
| Os outros 160 | 3,0 por ônibus | 3,2 |

A correlação entre dois anos, medida antes das câmeras, é 0,5. A fornecedora diz: "redução de 40%, enquanto os demais pioraram". Seis dos 40 ônibus com câmera saíram de circulação no meio do ano 2 e não entraram na média. O sindicato diz que motoristas passaram a registrar menos ocorrências, porque a câmera grava a cabine. A direção quer câmeras em toda a frota.

Escreva a recomendação para a assembleia: quanto da queda pode ser da câmera, o que não se sabe e o que fazer.
:::

::: solucao Uma resposta defensável, comentada
**A volta à média.** A frota tinha média $(40 \times 10 + 160 \times 3)/200 = 4{,}4$. Sem nenhuma ação, os 40 piores iriam para $4{,}4 + 0{,}5 \times (10 - 4{,}4) = 7{,}2$. Dos 4 pontos de queda, 2,8 eram esperados.

**O que fizeram os outros.** Aqui está a surpresa. Os 160 tinham poucas ocorrências, então deveriam **subir**, para $4{,}4 + 0{,}5 \times (3 - 4{,}4) = 3{,}7$. Ficaram em 3,2. Eles não pioraram: foram melhores do que o esperado. Algo ajudou a frota toda, como menos chuva, uma campanha ou menos registro.

**O que sobra.** Se essa melhora geral foi de 0,5 por ônibus, os 40 iriam a 6,7, e a câmera explicaria 0,7. Se foi proporcional, $3{,}2/3{,}7 \approx 0{,}86$, os 40 iriam a cerca de 6,2, e a câmera explicaria 0,2. Em vez de 40%, algo entre 4% e 10% do que se esperaria sem câmera. E isso antes das outras dúvidas.

**Quem saiu da conta.** Seis ônibus são 15% do grupo. Se saíram por colisão, os piores casos sumiram da média, e o resultado real é pior do que 6,0. É a primeira coisa a apurar, e leva uma tarde.

**O que se mede.** Se a câmera muda o registro, a queda pode ser de papel. Use uma medida que não dependa do motorista: sinistros pagos, peças de freio, atendimentos a feridos.

**Recomendação.** Não estender a toda a frota ainda. Entre os 80 ônibus seguintes com mais ocorrências, sortear 40 para receber já e 40 para daqui a oito meses. Comparar colisões e sinistros, contando todos os sorteados. Combinar com o sindicato, antes, o que a câmera grava, quem vê e por quanto tempo.

**Critérios de correção.** Resposta fraca aceita ou nega os 40%. Média menciona a volta à média sem calcular. Boa calcula os 7,2 e pergunta pelos seis ônibus. Excelente percebe que os 160 também deveriam ter se mexido, usa isso, e trata a queixa dos motoristas como informação sobre a **medida**, e não como obstáculo. Recomendar a instalação imediata é defensável se a pessoa mostrar que o custo é baixo e que uma única colisão grave evitada o paga, **e** disser que decide por custo, e não por efeito provado.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Mostrar "a linha de quem não fez" ao lado de um resultado muda a decisão de gestores, em comparação com mostrar só o resultado?

**Por que importa.** Explicar a comparação reduziu a ilusão em laboratório [@vinas2025]. Não encontramos, nesta busca, teste com decisões de trabalho.

**Desenho.** Seis relatos curtos de projetos. Um sorteio decide, para cada pessoa e cada relato, a versão: só o resultado de quem fez, ou os dois grupos. Em três relatos o projeto não teve efeito; em três, teve.

**Medida.** Quanto da verba a pessoa manteria, de 0 a 100. Interessa a **distância** entre projetos que funcionam e que não funcionam. Uma versão que só deixa todos mais céticos não ajuda.

**Tamanho.** Com cada pessoa vendo as duas versões, cerca de 34 pessoas detectam um efeito de meio desvio-padrão. Recrute 45, porque gente some.

**Ameaças.** Verba imaginária não dói. Quem aceita participar pode já gostar de dados. E a ordem dos relatos ensina: sorteie-a também.

**Cuidado.** Diga no fim quais relatos eram fictícios, e devolva a cada pessoa só o próprio resultado.

# lembrar
## O que está em disputa hoje
**Quanto confiar em dados sem sorteio.** Os 663 experimentos do Facebook aconselham pessimismo [@gordon2022]. A releitura da terapia hormonal aconselha a montar melhor a pergunta antes de desistir [@hernan2008]. As duas têm razão em terrenos diferentes. Na publicidade, a escolha de quem vê o anúncio é feita por uma máquina que usa o que você não vê. Na medicina, os registros costumam trazer boa parte do que o médico viu. Pergunte, no seu caso: **quem decidiu guardou por escrito o motivo?**

**Desenho ou modelo.** Freedman defendia que o convencimento vem do desenho do estudo, e que modelos matemáticos escondem suposições [@freedman2002, p. 1]. Pearl responde que suposições existem sempre, e que um desenho de setas serve justamente para expô-las [@pearl2009, p. 99]. A disputa segue, e a prática pode usar os dois: desenhe as setas para descobrir de que comparação precisa, e procure essa comparação no mundo.

**O que o experimento ensina a quem não participou.** Deaton e Cartwright pedem que se pergunte **por que** algo funciona, e não só se funcionou [@deaton2016]. É a diferença entre saber que o curso deu certo em 30 gestores da Suécia e saber se dará no seu atacado.

## Três perguntas abertas e como investigar cada uma
::: aberto Uma espera sorteada é aceita como justa?
**De onde vem.** A proposta de Patrícia e a prática do estudo sueco. A literatura mede efeitos dos programas; sobre como as pessoas da fila recebem o sorteio, nesta busca, encontramos pouco.
**Método.** Em empresas com mais candidatos que vagas, sortear a **explicação** dada: "sorteamos por justiça", "sorteamos para aprender" ou só a data.
**Dado.** Percepção de justiça, desistências, conversas com quem esperou.
**Ameaça.** Quem se ofende pode sair sem responder. É a porta de saída outra vez.
**O que mudaria a conclusão.** Mais desistência em quem espera por sorteio do que em quem espera por escolha da chefia.
:::

::: aberto Quanto se erra ao avaliar cursos internos sem sorteio?
**De onde vem.** O exercício feito na publicidade [@gordon2022], em um terreno em que os dados são de poucas pessoas e a chefia escolhe.
**Método.** Reunir cursos internos que tiveram sorteio. Esconder o sorteio e estimar o efeito com os métodos usuais. Comparar.
**Dado.** Registros de pessoas, com acordo de proteção de dados.
**Ameaça.** Empresas que sorteiam são incomuns, e talvez escolham melhor de qualquer modo.
**O que mudaria a conclusão.** Erros pequenos quando se tem a avaliação anterior. Aí o ajuste simples, como o de Anselmo, bastaria em muitos casos.
:::

::: aberto Como relatar quem sumiu?
**De onde vem.** Quem parou de responder estava pior no começo [@czeisler2021].
**Método.** Sortear, entre leitores de um relatório de clima, três formatos: só a nota; nota e taxa de resposta; nota e faixa que supõe quem sumiu no pior e no melhor caso.
**Dado.** A decisão tomada e a confiança declarada.
**Ameaça.** A faixa larga pode ser lida como incompetência de quem mediu.
**O que mudaria a conclusão.** Se a faixa levar a ignorar o relatório, o remédio precisa ser outro: ouvir quem saiu.
:::

## Verbos que cabem no que você sabe
| O que você tem | O que pode dizer | O que ainda não pode |
|---|---|---|
| Dois números que andam juntos | "Quem faz X costuma ter Y" | "X aumenta Y" |
| O mesmo, com grupos parecidos comparados | "A diferença continua, descontado Z" | "X aumenta Y", sem dizer o que ficou de fora |
| Antes e depois, sem comparação | "Y mudou no período de X" | "Graças a X" |
| Antes e depois, com um grupo sem a ação | "Y mudou mais onde houve X" | Certeza de que os dois seguiriam juntos |
| Sorteio, com todos contados | "X aumentou Y nestas pessoas, em tanto, com esta margem" | "X aumenta Y em qualquer lugar" |

A quarta linha tem nome e conta em [aula:pdca], e a escada de evidências para um investimento está em [aula:roiarmadilha]. Testes com usuários de um produto estão em [aula:shadow].

## Como fazer a pergunta sem fechar a porta
Anselmo perguntou "e quem a chefia indica para o curso?". Poderia ter dito "isso é viés de seleção". A segunda frase está certa e termina a conversa: quem apresentou precisa se defender de uma palavra que talvez não conheça, diante de quem aprova a verba.

Três cuidados aumentam a chance de a pergunta ser ouvida. O primeiro é perguntar sobre o **processo**, e não sobre o erro: "como se entra neste grupo?" qualquer pessoa sabe responder, e muitas vezes quem apresenta descobre o problema sozinho. O segundo é reconhecer o que o número tem de certo: "50% está certo, e eu quero usá-lo". O terceiro é levar uma saída. Patrícia mudou de lado porque havia um caminho em que o curso continuava, com sorteio, e ela saía como a pessoa que propôs a comparação justa.

Se você é quem apresenta, chegue antes. Escreva no slide: "o que mais poderia explicar isto, e o que fizemos a respeito". Uma linha já muda o tom da sala, e poupa a você a pergunta mais dura.

## Leve isto para a segunda-feira
A folha que Anselmo passou a levar para as reuniões, preenchida com o caso do curso.

| Pergunta | O que ele anotou |
|---|---|
| Qual é a ação, e quem decide fazê-la? | Fazer o curso. A chefia indica |
| Quem faz o papel do caminho não tomado? | Quem não fez. Papel ruim: 20% de avaliação alta contra 80% |
| Porta de entrada: o que leva à ação **e** ao resultado? | A avaliação anterior |
| Porta de saída: quem não está mais no dado? | Quem saiu da empresa no ano. Pedir o número |
| Porta do resultado: o grupo foi escolhido por estar extremo? | Não neste caso. Nas visitas às lojas, sim |
| A data confere? | Curso em março, promoções em novembro. Sim |
| Depois de comparar parecidos, quanto sobra e com que margem? | 0, com 16 pontos para cada lado |
| Que força teria de ter uma causa escondida? | 4,4 vezes nos dois braços. A avaliação tem 4 e 6 |
| Posso sortear quem começa primeiro? | Sim: 60 indicados, 30 vagas |
| O que custa agir errado, e não agir? | Um ano de verba; um curso talvez bom cortado |
| Que verbo cabe hoje? | "Quem faz é promovido mais vezes. A avaliação anterior explica a diferença" |

**Quando não usar.** Diante de risco a pessoas, proteja primeiro e investigue depois. Se a decisão só precisa de previsão, como a escala do próximo sábado, a causa é dispensável. Se a ação é barata e reversível, faça e meça, em vez de discutir. E, se ninguém vai mudar nada com a resposta, poupe a reunião.
