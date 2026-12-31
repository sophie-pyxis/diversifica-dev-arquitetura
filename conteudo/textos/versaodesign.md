# ideia
## Uma aprovação é um sim a um texto, em um dia
A parte curta trata o design aprovado como um acordo. Falta dizer acordo sobre o quê. Quando Aisha escreve "aprovado", o que exatamente ela aprovou?

A resposta comum é "o design". Ela é larga demais. Aisha leu um texto, em uma data, e olhou com atenção as partes que entende. Se o texto muda na semana seguinte, o sim dela continua preso ao texto antigo. Ninguém pode transportá-lo para o novo sem perguntar.

::: definicao Aprovação
Uma aprovação é a declaração de uma pessoa, em uma data, de que **um texto determinado** é aceitável **nas partes por que ela responde**, dadas as **suposições** que fez ao ler.
:::

A definição é da aula. Ela tem quatro peças, e cada uma pode falhar sozinha:

- **a pessoa** muda de área, e ninguém mais responde por aquela parte;
- **o texto** é editado, e o sim passa a cobrir palavras que não foram lidas;
- **a parte** nunca foi dividida, e todos acham que outro olhou;
- **a suposição** deixa de valer, mesmo com o texto igual.

A última é a menos vista e a mais perigosa. Volte ao caso da orquestra. Bento aprovou "fotos guardadas por 30 dias" quando só a equipe consultava o sistema. As fotos mostram o estado do instrumento, e às vezes a etiqueta com o nome de quem o levou. Na versão 2, as famílias também consultam. A frase das fotos não mudou uma letra. O que ela **significa** mudou, porque agora outras pessoas podem vê-las.

A comparação entre as versões diz "fotos: igual". Está certa sobre o texto e errada sobre a aprovação. Boa parte desta aula mora nessa diferença.

```svg alt="Duas versões lado a lado. Na versão 1, Fotos, 30 dias, se apoia em Quem consulta, só a equipe. Na versão 2, a mesma caixa Fotos se apoia em Quem consulta, e as famílias" legenda="A caixa azul é a mesma nas duas versões. A de baixo, em que ela se apoiava, mudou. Comparar textos acha só a mudança de baixo."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="96" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Versão 1</text><rect x="12" y="44" width="168" height="60" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="96.0" y="69" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Fotos</text><text x="96.0" y="90" font-size="15" text-anchor="middle" fill="#d3dde8">30 dias</text><text x="304" y="28" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Versão 2</text><rect x="220" y="44" width="168" height="60" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="304.0" y="69" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Fotos</text><text x="304.0" y="90" font-size="15" text-anchor="middle" fill="#d3dde8">30 dias</text><rect x="12" y="156" width="168" height="60" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="96.0" y="181" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Quem consulta</text><text x="96.0" y="202" font-size="15" text-anchor="middle" fill="#d3dde8">só a equipe</text><rect x="220" y="156" width="168" height="60" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="304.0" y="181" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Quem consulta</text><text x="304.0" y="202" font-size="15" text-anchor="middle" fill="#d3dde8">e as famílias</text><path d="M96 104V145" stroke="#34d399" stroke-width="2.5"/><path d="M96 156l-6 -11h12z" fill="#34d399"/><path d="M304 104V145" stroke="#fb8b8b" stroke-width="2.5"/><path d="M304 156l-6 -11h12z" fill="#fb8b8b"/><text x="200" y="78" font-size="24" text-anchor="middle" fill="#facc15" font-weight="700">=</text><text x="200" y="192" font-size="24" text-anchor="middle" fill="#facc15" font-weight="700">≠</text><text x="200" y="135" font-size="15" text-anchor="middle" fill="#a9b7c6">apoia-se em</text><text x="200" y="246" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">O texto de cima é igual. O sentido, não.</text></svg>
```

## Linha de base: o ponto fixo que permite falar em mudança
Só existe mudança em relação a alguma coisa. A engenharia de sistemas chama essa coisa de **linha de base**: a descrição aprovada, em um momento, contra a qual toda alteração é comparada. O manual de engenharia de sistemas da NASA define a gestão de configuração como a prática que controla as mudanças feitas na linha de base e as acompanha, para que se tenha sempre uma visão verdadeira do produto. E trata cada mudança de engenharia como uma iteração dessa linha [@nasacm].

Duas consequências aparecem logo.

**Rascunho não tem mudança.** Enquanto o design não foi aprovado, trocar um parágrafo é escrever. Exigir versão e motivo nessa fase só ensina as pessoas a esconder o rascunho.

**Aprovar é o que cria a obrigação.** A partir dali, alguém compra material, marca reunião ou começa um programa com base no texto. A versão nova existe por causa dessas pessoas.

**Há mais de uma linha de base.** O mesmo manual descreve quatro, uma depois da outra: a do que o sistema precisa fazer; a do que cada parte recebe para fazer; a do produto detalhado, pronto para ser fabricado; e a do que foi realmente instalado [@nasacm]. A última existe porque o instalado e o desenhado costumam diferir. Traduzindo para a orquestra: o pedido das famílias e da equipe; o design aprovado; o sistema configurado; e o sistema como está no ar hoje, com o ajuste que alguém fez na sexta-feira.

Quando duas pessoas discordam sobre "o que foi aprovado", muitas vezes estão olhando linhas de base diferentes. Bento fala do design. A equipe fala do sistema no ar. Vale perguntar qual das quatro mudou, e se a mudança em uma desceu ou subiu para as outras. Uma alteração feita direto no sistema no ar é uma versão nova do design que ninguém escreveu.

## Todo design aprovado está incompleto, e isso não é defeito
Se o design fosse bem feito, haveria versão 2? A economia dos contratos responde que sim, quase sempre. Um contrato que previsse tudo custaria mais do que a obra. Patrick Bajari, Stephanie Houghton e Steven Tadelis partem dessa constatação ao estudar rodovias na Califórnia: os planos e as especificações iniciais são mudados e refinados depois que a empresa vencedora já foi escolhida [@bajari2014].

O estudo deles serve aqui por outro motivo: mede o que a mudança custa **além** do trabalho novo. Refazer a coordenação das equipes, renegociar, discutir quem paga. A esse custo deram o nome de adaptação. Na estimativa publicada, ele fica entre 7,5% e 14% do valor da proposta vencedora [@bajari2014]. O caso é de asfalto, com contratos formais e partes que podem ir à justiça. Dentro de uma empresa a proporção pode ser bem outra. O que se transporta é a separação: **a mudança tem um preço no trabalho e outro na conversa**, e o segundo quase nunca aparece no pedido.

No Brasil há um retrato grande da mesma coisa. Felipe Alvarenga, em dissertação na Universidade Federal do Pará, reuniu 2.178 obras de instituições federais de ensino. Cerca de 69% tiveram o prazo alterado por aditivo e 62% tiveram o custo [@alvarenga2019]. Em uma amostra com 153 obras que explicaram a mudança de prazo, 114 citaram inclusão ou modificação de projeto. Foi o motivo mais frequente [@alvarenga2019, p. 75].

Com números assim, a versão nova é a regra. Um processo que a trata como fracasso só consegue que ela aconteça escondida.

## Corrigir, emendar ou substituir
Nem toda diferença merece o mesmo tratamento. Quatro áreas que vivem de documentos aprovados chegaram, cada uma por seu caminho, a uma escada de três degraus.

| área | corrigir sem nova aprovação | emendar, com aprovação da parte | começar outro |
|---|---|---|---|
| propostas da linguagem Rust [@rustproc] | mudança muito pequena, como emenda ao texto | não tem degrau do meio | mudança substancial: proposta nova, com nota na antiga |
| engenharia da NASA [@nasacm] | mudança menor, que corrige o documento sem efeito relevante | mudança maior: afeta custo, segurança ou interface | não trata |
| pesquisa com pessoas, no Brasil [@lei14874, art. 16; @cepusp] | não trata | emenda escrita e justificada, analisada pelo mesmo comitê | mudar o desenho ou o objetivo principal: protocolo novo |
| contratos públicos, no Brasil [@lei14133, art. 125 e 126] | não trata aqui | alteração dentro dos limites da lei | não se pode "transfigurar" o objeto |

Leia a última coluna de cima a baixo. Todas reconhecem que há um ponto em que a versão 2 deixa de ser uma versão. O nome é o mesmo, a pasta é a mesma, e já se trata de outra coisa. Quem aprovou a primeira não aprovou nada parecido com a segunda.

Onde fica esse ponto? A lei de contratos responde com um número e com um princípio. O número é 25% do valor inicial, para o que a administração pode impor ao contratado em obras, serviços e compras. O princípio é não transfigurar o objeto [@lei14133, art. 125 e 126]. O número é claro e cego: uma mudança de 3% pode transformar tudo. O princípio enxerga e é vago. **Usar os dois juntos é uma boa ideia para qualquer equipe**: um limite que dispara a pergunta e um critério que a responde.

Para um design de software, o critério da aula é o objetivo. Se a pessoa que pediu o sistema, lendo a versão nova, dissesse "não foi isso que eu quis resolver", é outro design. Se ela dissesse "ah, então vai ser assim", é uma versão.

## Vizinhos que se confundem
- **Substituir uma decisão.** Um registro de decisão troca **uma** escolha por outra, e isso é assunto de [aula:adrvivo]. O design junta dezenas de escolhas, e a versão nova mexe em algumas.
- **Pedir uma exceção.** O desvio deixa a regra de pé e abre uma porta por tempo certo, como em [aula:dividaregistro]. A versão nova muda a regra.
- **Aumentar o escopo.** Uma versão pode acrescentar trabalho, e a conversa sobre o que fica de fora está em [aula:naoescopo]. Aqui o assunto é a validade do sim que já foi dado.
- **Histórico de alterações.** O programa que guarda os arquivos sabe **que** o texto mudou e **quando**. Ele não sabe por quê, nem quem precisava ter sido chamado.
- **Fingir que sempre foi assim.** David Parnas e Paul Clements defendem apresentar a documentação de um projeto como se o processo tivesse sido ordenado, mesmo quando não foi [@parnas1986, p. 1]. Isso vale para a **arrumação** do texto. Quando uma parte aprovada muda, apagar o rastro deixa de ser arrumação, porque alguém agiu com base no que estava escrito.

# imagine
## O que a farinha arrasta
A padaria acerta no principal: uma folha nova para o bolo, e a antiga guardada, com carimbo e tudo.

Ela engana em um ponto. Na história, a farinha é um item solto. Troca-se a linha 1 e o resto da receita continua. Quem assa sabe que a farinha nova pede outra quantidade de líquido e outro tempo de forno. Essas linhas estão **iguais** na folha 2, e estão **erradas**. A nutricionista, que cuida de alergias, aprovaria a troca e devolveria a folha satisfeita. Quem precisava ser chamado era o forneiro, e nenhuma palavra da parte dele mudou.

A padaria também esconde o pedido. Alguém trocou a farinha por um motivo: faltou no fornecedor, ficou cara, um cliente pediu. Sem o motivo, a nutricionista só pode dizer sim ou não. Com ele, ela pode dizer "se foi falta, use a de milho", e resolver melhor o problema.

Há ainda uma pessoa fora de cena: quem come. A cliente que comprou o bolo por meses confia no **nome** dele. Para ela, "bolo de sempre" é uma promessa, feita sem carimbo e sem papel. A folha 2 resolve o acordo entre padaria e nutricionista. Falta a placa no balcão: "mudamos a receita, agora contém trigo". Aprovar a mudança e avisar quem depende dela são dois atos, e uma organização bem treinada no primeiro costuma esquecer o segundo.

# preveja
## "Só mudou uma linha"
A pergunta da aula tinha três respostas possíveis, e a certa era a menor. Fora da aula, a previsão mais comum também é a menor, e costuma errar para baixo.

Monica Giffin, em dissertação no MIT, examinou 41.551 pedidos de mudança de um grande programa técnico, acumulados em quase dez anos. O sistema tinha 46 áreas, e a documentação do projeto dizia quais se ligavam. Ela comparou esse mapa com as mudanças que de fato puxaram outras. **O padrão das mudanças não correspondeu ao das ligações previstas no projeto** [@giffin2007, p. 73].

Vale ler o resultado com medida. Na grande maioria das vezes, uma mudança se espalhou por quatro passos ou menos [@giffin2007, p. 66]. Havia, porém, um conjunto com mais de 2.500 pedidos ligados entre si. A autora avisa que ele não nasceu de uma mudança só: muitas mudanças pequenas se encontraram no caminho [@giffin2007, p. 65]. É um programa só, e parte dos registros estava incompleta.

Quinze anos depois, também no MIT, Robin Willis entrevistou 32 profissionais que projetam sistemas complexos. Perguntou se mudanças que se espalham sem aviso são um problema grande no setor de cada um. Das 31 respostas classificadas, 65% foram "sim" e 10% foram "não" [@willis2023, p. 41]. Treze das vinte que disseram sim fizeram questão de dar ênfase à resposta [@willis2023, p. 42].

As áreas que mais espalhavam mudança, no estudo de Giffin, tinham algo em comum: ficavam na fronteira entre grandes funções, como a que liga pessoas a programas ou programas a equipamentos [@giffin2007, p. 68]. Isso dá uma regra de bolso para prever melhor. **Antes de dizer "é só uma linha", veja se a linha está em uma fronteira.** A consulta da orquestra está: ela liga o sistema às famílias.

## "Desta vez vai ser rápido"
A segunda previsão errada é sobre o tempo. Quem pede uma nova aprovação imagina o tempo de **ler**: dez minutos. O que se espera é o tempo de **chegar a vez**.

Aqui a conta ajuda. Suponha que cada pessoa demore, em média, $\mu$ dias para responder, com muita variação: umas respondem em uma hora, outras em uma semana.

::: teorema Esperar por todas as respostas
Se $k$ pessoas são chamadas ao mesmo tempo e cada resposta leva um tempo exponencial, independente, com média $\mu$, o tempo médio até a **última** resposta é
$$ \mu\left(1 + \frac{1}{2} + \frac{1}{3} + \dots + \frac{1}{k}\right) $$
:::

::: demonstracao
Enquanto faltam $j$ respostas, a próxima é a primeira de $j$ tempos exponenciais independentes. O menor deles também é exponencial, com média $\mu / j$. Como a exponencial não tem memória, depois de cada resposta a contagem recomeça com $j-1$ pessoas. Somando as esperas de $j = k$ até $j = 1$, chega-se à expressão.
:::

Com média de 2 dias, chamar uma pessoa custa 2 dias. Chamar três custa 3,7. Chamar oito custa 5,4. E com mais uma dificuldade: quase todo o tempo é gasto esperando a última pessoa, que muitas vezes é a que menos foi atingida.

É outro argumento a favor da lista mínima. Tirar da lista quem não foi atingido poupa a leitura dessa pessoa **e** encurta a espera de todo mundo. O modelo supõe respostas independentes e em paralelo. Se elas forem em fila, uma depois da outra, as médias se somam: com três pessoas seriam 6 dias, e com oito, 16.

## "Quem aprova vai perceber"
A terceira previsão errada é sobre a atenção. Muita gente manda o documento inteiro de volta, sem marcar nada, e confia que quem aprova achará a diferença.

A psicologia estudou uma situação parecida. Jeremy Wolfe e colegas pediram a pessoas que procurassem um objeto em imagens cheias de outros, como na inspeção de bagagem. Quando o objeto estava em metade das imagens, elas deixavam passar 20%. Quando estava em 2% delas, deixavam passar cerca de 45% [@wolfe2007]. As pessoas eram as mesmas e a vista também. O que mudou foi a expectativa: quem quase nunca encontra passa a responder "não tem" com mais facilidade.

O detalhe que mais interessa a uma aprovação é outro. Os autores testaram se duas pessoas olhando a mesma imagem resolveriam. Ajudou um pouco. A dupla errou menos do que cada pessoa em média, mas quase o mesmo que a melhor das duas, porque **as duas tendiam a errar nas mesmas imagens** [@wolfe2007]. Uma segunda assinatura não é um segundo par de olhos independente.

Procurar um objeto em uma imagem é diferente de ler um design, e a passagem de um para o outro é da aula. Ela sugere, sem provar, que um documento com 40 parágrafos iguais e um diferente é a pior forma de pedir aprovação.

Há um agravante. Rainer Böhme e Stefan Köpsell mostraram janelas de consentimento, em versões diferentes, a 80 mil pessoas que usavam um programa de privacidade. Quanto mais a janela se parecia com um contrato de licença, mais gente aceitava sem examinar. Os autores interpretam isso como hábito [@bohme2010]. Se todo pedido de aprovação tem a mesma cara, o dedo aprende o caminho do botão.

## "Todo mundo sabe o que conta como mudança"
Willis perguntou também se os colegas usavam a mesma régua para decidir o que precisa ser registrado como mudança. De 21 pessoas, 19 disseram que não [@willis2023, p. 27]. Entre elas estavam pessoas que consideravam o próprio processo preciso.

```svg alt="Três barras: 90% dizem que os colegas não usam a mesma régua para o que é mudança; 68% dizem que o registro é impreciso sempre ou às vezes; 65% dizem que mudança que se espalha sem aviso é um problema grande" legenda="Respostas das entrevistas de Willis. O número cinza à direita é quantas pessoas responderam àquela pergunta. A régua que ninguém combinou é a queixa mais comum."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="16" y="34" font-size="15" text-anchor="start" fill="#e6edf3">colegas não usam a mesma régua</text><rect x="16" y="44" width="280" height="22" rx="4" fill="#232b35"/><rect x="16" y="44" width="252" height="22" rx="4" fill="#facc15"/><text x="306" y="61" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">90%</text><text x="384" y="61" font-size="15" text-anchor="end" fill="#a9b7c6">21</text><text x="16" y="110" font-size="15" text-anchor="start" fill="#e6edf3">registro impreciso, sempre ou às vezes</text><rect x="16" y="120" width="280" height="22" rx="4" fill="#232b35"/><rect x="16" y="120" width="190" height="22" rx="4" fill="#6aaeff"/><text x="306" y="137" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">68%</text><text x="384" y="137" font-size="15" text-anchor="end" fill="#a9b7c6">22</text><text x="16" y="186" font-size="15" text-anchor="start" fill="#e6edf3">mudança sem aviso é problema grande</text><rect x="16" y="196" width="280" height="22" rx="4" fill="#232b35"/><rect x="16" y="196" width="182" height="22" rx="4" fill="#c084fc"/><text x="306" y="213" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">65%</text><text x="384" y="213" font-size="15" text-anchor="end" fill="#a9b7c6">31</text></svg>
```

Repare na ordem. As equipes discutem ferramenta de versão, modelo de documento e quem aprova. Antes disso, falta combinar **o que é uma mudança**. A parte "Agora você" traz uma lista curta para essa conversa.

# rodar
## Quem precisa ser ouvido de novo, com prova
No caso da aula, uma pessoa foi chamada, porque uma parte mudou. Agora dá para dizer quando isso está certo e quando é pouco.

Chame de $C$ o conjunto das partes cujo texto mudou. Para cada parte $x$, chame de $D(x)$ o conjunto das partes que a aprovação de $x$ tomou como verdadeiras, com a própria $x$ dentro. No exemplo, $D(\text{fotos})$ tem "fotos" e "consulta".

::: teorema A lista mínima de quem ouvir
Uma aprovação continua cobrindo a parte $x$ se, e somente se, nada em $D(x)$ mudou. O conjunto a reaprovar é, portanto, $R = \{x : D(x) \cap C \neq \emptyset\}$. Ele sempre contém $C$, e é igual a $C$ exatamente quando nenhuma parte intocada se apoiava em uma parte que mudou.
:::

::: demonstracao
Pela definição de aprovação, o sim a $x$ vale para o texto de $x$ e para as suposições de $D(x)$. Se nada ali mudou, a pessoa leria o mesmo texto sob as mesmas suposições, e o sim dela já responde. Se algo mudou, ela disse sim a uma situação que não existe mais, e o silêncio dela não diz nada sobre a nova. Isso dá as duas direções.

Como $x \in D(x)$, toda parte de $C$ está em $R$. Se $R$ tem uma parte fora de $C$, essa parte está intocada e se apoia em algo que mudou. Se nenhuma está nessa situação, $R = C$.
:::

O teorema dá nome ao erro do caso. A comparação de textos calcula $C$. A pergunta que interessa é $R$. **Um programa que compara versões acha o que mudou e nunca acha quem foi atingido**, a menos que alguém tenha escrito $D$.

Escrever $D$ inteiro é trabalho demais. Escrever uma linha por parte não é: "supõe que só a equipe consulta". Essa linha é o que Bento teria deixado, e o que faria a versão 2 chegar à mesa dele.

## A onda para na primeira parte que aguenta
Se as fotos caem, o que se apoiava nas fotos também precisa ser olhado? E o que se apoiava nisso? Levada ao fim, a corrente pode alcançar o documento inteiro. Aí a equipe desiste e pede aprovação de tudo.

A saída é perceber que ser **olhada** não é o mesmo que **mudar**. Bento relê as fotos. Se concluir que a frase continua boa, ela não muda, e quem se apoiava nela não perdeu nada. A onda para ali.

Acrescente à orquestra um seguro, que usa as fotos como prova do estado do instrumento, e um lembrete de devolução. A tabela mostra primeiro o teto, supondo que tudo que é olhado muda. Depois, o que acontece se as fotos forem mantidas.

| parte | o que a aprovação supôs | no teto, tudo que é olhado muda | se as fotos forem mantidas |
|---|---|---|---|
| consulta | nada | mudou | mudou |
| fotos | a consulta | olhada, e muda | olhada, e fica |
| seguro | as fotos | olhada, e muda | não é chamada |
| limite | nada | não é chamada | não é chamada |
| lembrete | o limite | não é chamada | não é chamada |

Para refazer no papel, comece pela parte que mudou. Procure na segunda coluna quem se apoia nela e chame essa pessoa. Se a parte dela mudar também, repita a busca. Se ficar, pare ali.

O teto tem três partes: consulta, fotos e seguro. O caminho real teve duas. O limite e o lembrete não entram em nenhum, e Bento não relê essas linhas.

Daí sai um modo de trabalhar: **chame em ondas**. Primeiro, quem cuida do que mudou e do que se apoia direto nisso. Só avance quando alguém disser "então a minha parte muda também". Nos dados de Giffin, a maioria das ondas morreu em até quatro passos. Quando a sua passar disso, a mudança provavelmente é maior do que parecia, e vale parar e olhar o conjunto.

## A folga decide onde a onda para
Por que Bento pode reler as fotos e concluir que continuam boas? Porque havia **folga**. Se as fotos mostrassem só o instrumento, sem etiqueta, a mudança de público não faria diferença. O design aguentaria a novidade sem se mexer.

Claudia Eckert, Ola Isaksson e Chris Earl dão a essa ideia uma forma precisa. Folga é a distância entre o que uma parte aguenta e o que se exige dela. E ela tem duas metades, com funções diferentes. Uma cobre a incerteza: não se sabe quanto vai ser exigido. A outra é sobra de verdade, que pode ser gasta em uma mudança futura [@eckert2019, p. 1]. Quem gasta a primeira pensando que é a segunda descobre o erro no dia ruim.

O texto lembra um helicóptero em que as folgas foram sendo usadas, uma mudança após a outra. As peças ficaram tão próximas que se tocavam quando o calor as dilatava, e uma vibração apareceu de repente [@eckert2019, p. 20]. A última mudança levou a culpa. As anteriores tinham gastado o espaço.

O mesmo trabalho encontrou, em uma fábrica de caminhões, equipes que usavam palavras diferentes para falar de folga. Cada uma acrescentava a sua, sem saber da folga das outras [@eckert2019, p. 12]. É o avesso do problema: segurança somada a segurança, paga por todos e conhecida por ninguém.

Para a versão nova, isso acrescenta uma pergunta à lista: **esta mudança gasta uma folga?** "O servidor aguenta 200 consultas por minuto; a equipe usa 10; com as famílias, estimamos 120." A parte não muda, a aprovação continua, e a próxima pessoa precisa saber que sobraram 80. A folga gasta entra na versão como uma linha, mesmo sem ninguém ter de aprovar de novo.

## Vinte passos pequenos fazem uma viagem
Cada versão nova é comparada com a anterior. Parece natural, e é uma armadilha.

::: teorema Mudança pequena sobre mudança pequena
Suponha que se dispense nova aprovação sempre que a distância até a versão **anterior** for no máximo $\varepsilon$. Depois de $n$ versões, a distância até a versão aprovada pode chegar a $n\varepsilon$, sem que nenhuma aprovação tenha sido pedida. Se a comparação for com a versão **aprovada**, a distância sem aprovação nunca passa de $\varepsilon$.
:::

::: demonstracao
Pela desigualdade triangular, $d(v_0, v_n) \le d(v_0, v_1) + \dots + d(v_{n-1}, v_n) \le n\varepsilon$. O valor $n\varepsilon$ é atingido quando os passos vão todos na mesma direção, como 30, 31, 32 dias. Para a segunda parte, a regra dispensa a aprovação só se $d(v_0, v_n) \le \varepsilon$, que é a própria conclusão.
:::

Na orquestra, digamos que mudar o prazo das fotos em até 10% dispense aprovação. Alguém aumenta 8% de cada vez.

Comece em 30 dias e multiplique por 1,08 a cada versão: 30 × 1,08 = 32,4; 32,4 × 1,08 = 35,0. Para o total, compare sempre com os 30: 35,0 ÷ 30 = 1,17, ou 17% a mais.

| versão | dias de guarda | aumento sobre a anterior | aumento sobre a aprovada | medindo pela aprovada |
|---|---|---|---|---|
| 2 | 32,4 | 8% | 8% | segue |
| 3 | 35,0 | 8% | 17% | volta para Bento |
| 4 | 37,8 | 8% | 26% | volta para Bento |
| 5 | 40,8 | 8% | 36% | volta para Bento |
| 6 | 44,1 | 8% | 47% | volta para Bento |
| 7 | 47,6 | 8% | 59% | volta para Bento |

A coluna que compara com a versão anterior mostra sempre 8%, e ninguém é chamado. A que compara com a versão aprovada chega a 59%. As fotos que Bento aprovou por 30 dias ficam quase 48. Comparando com a base, a segunda alteração já volta para ele.

```svg alt="Barras com os dias de guarda das fotos em sete versões, de 30 a 48, e uma linha tracejada em 33 dias, ultrapassada na versão 3" legenda="Cada barra é só 8% maior que a anterior. A linha tracejada é o limite medido a partir do que Bento aprovou. Da versão 3 em diante, todas passam dela."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M44 240H390" stroke="#64748b" stroke-width="1.5"/><rect x="39" y="221" width="34" height="19" rx="3" fill="#34d399"/><text x="56" y="214" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">30</text><text x="56" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">v1</text><rect x="93" y="198" width="34" height="42" rx="3" fill="#34d399"/><text x="110" y="178" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">32</text><text x="110" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">v2</text><rect x="147" y="173" width="34" height="67" rx="3" fill="#fb8b8b"/><text x="164" y="166" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">35</text><text x="164" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">v3</text><rect x="201" y="146" width="34" height="94" rx="3" fill="#fb8b8b"/><text x="218" y="139" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">38</text><text x="218" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">v4</text><rect x="255" y="117" width="34" height="123" rx="3" fill="#fb8b8b"/><text x="272" y="110" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">41</text><text x="272" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">v5</text><rect x="309" y="86" width="34" height="154" rx="3" fill="#fb8b8b"/><text x="326" y="79" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">44</text><text x="326" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">v6</text><rect x="363" y="52" width="34" height="188" rx="3" fill="#fb8b8b"/><text x="380" y="45" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">48</text><text x="380" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">v7</text><path d="M36 192H392" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="16" y="28" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">limite de 10%, medido da versão 1: 33 dias</text><text x="200" y="282" font-size="15" text-anchor="middle" fill="#a9b7c6">dias de guarda das fotos em cada versão</text></svg>
```

Um órgão público escreveu essa regra com todas as letras. Fabricantes de aparelhos médicos, nos Estados Unidos, podem fazer várias alterações sem pedir nova autorização. Mas, a cada uma, a agência FDA orienta comparar o aparelho com aquele **descrito no último pedido autorizado**, e não com a versão que está à venda. Quando o efeito acumulado passa do limite, é preciso pedir de novo. Quando não passa, a alteração é documentada mesmo assim [@fda2017, p. 10]. A mesma orientação manda avaliar mudanças simultâneas uma a uma **e** em conjunto [@fda2017, p. 10].

## Somar e tirar não se anulam
Existe uma segunda forma de esconder o tamanho de uma mudança: mostrar o saldo.

::: lema O saldo não mede a mudança
Se uma versão acrescenta e retira coisas de valores $a_1, \dots, a_m$, com sinal, o saldo $\lvert \sum a_i \rvert$ nunca é maior que o volume mexido $\sum \lvert a_i \rvert$. Para qualquer volume, por maior que seja, há uma mudança com saldo zero.
:::

::: demonstracao
A primeira parte é a desigualdade triangular. Para a segunda, dado um volume $G$, acrescente algo de valor $G/2$ e retire outra coisa de valor $G/2$. O volume é $G$ e o saldo é zero.
:::

Uma versão que tira 20 dias de trabalho em testes e acrescenta 20 em telas "não muda o esforço". Muda o design.

O Tribunal de Contas da União conhece o truque. No manual de licitações, ele registra que são vedadas as compensações entre acréscimos e supressões de itens distintos do contrato [@tcualteracao]. Se fosse possível compensar, um contrato poderia ser trocado inteiro, item por item, sem nunca passar dos 25%. A regra vale para contratos públicos. A lição serve a qualquer lista de mudanças: **mostre o que entrou e o que saiu, e nunca o saldo sozinho.**

## Parar tudo ou seguir com o resto?
Enquanto Aisha não responde, a construção segue nas partes iguais. E na parte que mudou? A resposta costuma sair do humor da reunião. Uma conta pequena ajuda.

Seja $w$ o custo de um dia parado, $d$ os dias até a resposta, $p$ a chance de a aprovação voltar com mudança e $r$ o custo de refazer. Seguir custa, em média, $p\,r$. Parar custa $w\,d$. Seguir compensa quando
$$ p < \frac{w\,d}{r} $$

Suponha que um dia parado custe 300 e que a resposta leve 5 dias. Parar custa 300 × 5 = 1.500. Divida esse valor pelo custo de refazer:

| refazer custa | conta | vale seguir se a chance de a aprovação voltar for |
|---|---|---|
| 1.000 | 1.500 ÷ 1.000 = 1,5 | qualquer uma: refazer custa menos do que esperar |
| 3.000 | 1.500 ÷ 3.000 = 0,50 | menor que 50% |
| 8.000 | 1.500 ÷ 8.000 = 0,19 | menor que 19% |
| 30.000 | 1.500 ÷ 30.000 = 0,05 | menor que 5% |

Com refazer barato, siga. Com refazer caro, só siga se a chance de voltar for mínima. Os valores são inventados, e o mais útil é a coluna da esquerda: na maioria das discussões, ninguém disse quanto custa refazer.

A conta tem um limite sério. Ela supõe que o erro se **desfaz** pagando $r$. Se as famílias já viram as fotos com nomes, não há valor de $r$ que as faça esquecer. Quando o dano não se desfaz, a parte alterada espera, seja qual for a conta. Quanto custa voltar atrás é o assunto de [aula:reversivel].

# linhas
## A linha que diz o que ficou para trás
"Substitui a versão 1, aprovada em 5 de maio, que fica guardada como estava." São três informações: qual texto deixa de valer, desde quando ele valia e onde está.

Guardar parece uma obrigação de arquivo. É uma obrigação com quem agiu. Se a bibliotecária da orquestra comprou caixas pensando em 30 dias de fotos, ela precisa conseguir mostrar que o texto dizia isso.

A lei brasileira que ensina a escrever leis tem uma regra que cabe inteira em um documento de design. Quando uma lei é alterada, é **proibido renumerar os artigos**, "mesmo quando recomendável". O artigo novo recebe o número do anterior com uma letra: 12-A, 12-B. E o número de um dispositivo revogado **não pode ser reaproveitado**: a lei continua a mostrá-lo, seguido da palavra "revogado" [@lc95, art. 12].

O motivo é prático. Outras leis, contratos e decisões citam o artigo 12. Se ele virar 13, todas as citações passam a apontar para o lugar errado, sem aviso. Em um design acontece igual. O bilhete diz "ver seção 4", o teste tem o nome "regra 7", o contrato com o fornecedor cita "item 3.2".

| regra da lei | no design |
|---|---|
| não renumerar | a seção nova entra como 4-A, e a 5 continua sendo a 5 |
| não reaproveitar número revogado | "7. Limite por pessoa: retirado na versão 3" |
| marcar o que recebeu redação nova | "(alterado na versão 2)" ao fim da parte |
| mudança considerável pede texto inteiro novo [@lc95, art. 12, I] | acima de certo ponto, reescreva em vez de remendar |

A última linha merece atenção. Remendo sobre remendo fica ilegível. Quem precisa ler a versão 1, a emenda 2 e a emenda 3 para saber o que vale hoje vai ler uma das três. **Quem escreve a versão nova entrega sempre o texto inteiro, e a lista de mudanças por cima dele.** O texto inteiro serve a quem chega. A lista serve a quem aprova.

## O motivo vem antes da mudança
A lei que rege a pesquisa com seres humanos no Brasil define emenda em uma linha: a descrição escrita de uma ou mais alterações no protocolo, **com a devida justificativa** [@lei14874, art. 2º, XX]. Sem justificativa não há emenda. Há só um texto diferente.

O motivo faz três trabalhos. Permite propor um caminho melhor, como a nutricionista com a farinha de milho. Permite recusar sem brigar, porque se discute o problema e não a pessoa. E permite reconhecer, um ano depois, que o motivo acabou.

Há motivos de quatro famílias, e cada um pede uma resposta diferente:

| família | exemplo | o que perguntar |
|---|---|---|
| descoberta | o leitor de código não funciona no porão | o que mais dependia desse fato? |
| pedido novo | as famílias querem ver o que está livre | quem ganha e quem fica exposto? |
| erro no design | a conta de 30 dias esqueceu as férias | há erros da mesma origem em outras partes? |
| mundo mudou | uma norma nova sobre imagem de menores | até quando podemos ficar como estamos? |

"Melhorar a experiência" não é motivo. É elogio à mudança. O teste é perguntar que fato, se fosse falso, faria a mudança ser cancelada.

## "Igual" é uma afirmação, e alguém responde por ela
Na versão 2, as linhas 4 e 6 dizem "Texto igual. Bento avisado". Tire a segunda frase, e elas parecem as linhas mais seguras da página. São as mais ousadas.

Quem escreve "igual" afirma duas coisas. Que o texto não mudou, o que um programa confere. E que o significado não mudou, o que só Bento pode dizer. Vimos que a segunda afirmação é falsa no caso das fotos.

O conserto é barato. A linha passa a dizer: "Texto igual. Bento foi avisado em 9 de junho de que as famílias passam a consultar, e tem até dia 13 para dizer se isso muda algo nas fotos". Ninguém pediu uma aprovação completa. Pediu-se um olhar, com a pergunta já feita.

E se Bento não responder até o dia 13? Decida **antes** o que o silêncio quer dizer. Duas regras são defensáveis. "Silêncio mantém" serve quando o dano é pequeno e se desfaz. "Silêncio segura a parte" serve quando envolve dado de pessoa, dinheiro ou segurança. O que não funciona é descobrir a regra no dia 14.

## Quem garantiu a primeira não garante a segunda
Existe uma pessoa cuja vida financeira depende de responder a esta pergunta: o fiador. Ele assina embaixo da dívida de outra pessoa. O que acontece se credor e devedor mudam o contrato sem chamá-lo?

A resposta do Código Civil é que ele se libera. Se as partes trocam a obrigação por uma nova sem o consenso do fiador, a fiança acaba [@codigocivil, art. 366]. Ele também fica desobrigado se o credor der mais prazo ao devedor sem o consentimento dele [@codigocivil, art. 838, I]. Repare que mais prazo parece um favor. Mesmo assim, muda o risco que ele aceitou. O Superior Tribunal de Justiça resumiu a ideia para aluguéis: o fiador não responde por obrigações resultantes de **aditamento ao qual não anuiu** [@sumula214].

Quem aprova um design está em posição parecida, sem a força da lei. Emprestou o próprio nome a um risco descrito. Se o risco muda, o nome não acompanha. Usar o "aprovado por Aisha" da versão 1 no alto da versão 2 é o equivalente a apresentar uma fiança vencida.

A comparação ilumina também o outro lado. O fiador só se libera do que **não aceitou**. Se foi chamado e concordou, responde. Por isso o registro da consulta protege as duas partes: Aisha, de responder pelo que não viu; a equipe, de ouvir depois "eu nunca soube". As regras de fiança têm exceções e detalhes, e um caso concreto pede advogada ou advogado. Aqui ela entra como fonte de ideias.

## Escreva a frase velha ao lado da nova
"Ajustes na consulta" não é uma mudança. "De 'só a equipe' para 'equipe e famílias'" é. A diferença entre as duas frases é a diferença entre pedir confiança e pedir leitura.

Escrever as duas lado a lado resolve o problema de atenção que vimos com Wolfe. Procurar uma diferença rara em 40 parágrafos é uma tarefa em que pessoas atentas falham. Julgar uma diferença mostrada é outra tarefa. A primeira gasta o tempo de Aisha em busca, e a segunda em juízo, que é a parte que só ela pode fazer.

Mostrar também tem um risco, e dá para medi-lo.

::: exemplo Lista marcada ou documento inteiro?
Seja $a$ a chance de notar um problema em uma mudança marcada, $b$ a chance de notá-lo relendo tudo sem marca, e $m$ a chance de a lista ter esquecido a parte atingida. A lista marcada pega o problema com chance $(1-m)\,a$. O documento inteiro, com chance $b$. A lista ganha enquanto
$$ m < 1 - \frac{b}{a} $$
Tome emprestados os números do estudo de busca visual, só como ilustração: $a = 0{,}80$ e $b = 0{,}55$. O limite dá 31%. A lista pode esquecer quase uma em cada três partes atingidas e ainda empata com reler tudo.
:::

A conta explica por que a lista de mudanças funciona, e o que a estraga. Ela só perde quando quem a escreve esquece **muito**. E esquecer é provável quando essa pessoa não sabe em que as outras aprovações se apoiavam. As duas práticas se completam: a lista marcada para quem aprova, e uma linha de suposição em cada parte para quem escreve a lista.

## O que sai precisa de mais palavras do que o que entra
Uma parte nova chama a atenção por si. Uma parte retirada deixa um buraco, e ninguém lê um buraco. A versão 3 da orquestra tira o limite por pessoa, e quem abre o documento vê uma página bem escrita, sem nada faltando à vista.

Três informações acompanham toda retirada:

1. **O que a parte fazia.** O limite evitava que uma família levasse quatro violinos e outra ficasse sem nenhum.
2. **Quem cobre isso agora.** "A fila de espera, desde a versão 3." Ou, com honestidade: "ninguém; aceitamos o risco até dezembro".
3. **O que se apoiava nela.** O lembrete de devolução contava com dois instrumentos por pessoa. A mensagem dizia "seus dois instrumentos".

A segunda informação é a que separa uma simplificação de uma perda. Quem retira uma proteção costuma ter um bom motivo e raramente escreve o que ela protegia, porque naquele momento parece evidente. A retirada do MCAS do manual, que veremos adiante, foi pedida com o argumento de que o programa seria invisível para quem pilota.

## O número da versão faz uma promessa
Chamar de 1.1 ou de 2 parece um detalhe. É uma declaração sobre o tamanho da mudança, feita por quem tem interesse em que ela pareça pequena.

Bibliotecas de software têm uma convenção pública para isso: o primeiro número só muda quando a versão nova pode quebrar o trabalho de quem usa a antiga. Lina Ochoa e colegas conferiram quase 120 mil atualizações de bibliotecas Java. A convenção foi seguida em 83,4% delas. Mas, entre as que se declararam **não** quebradoras, 20,1% quebravam alguma coisa [@ochoa2022, p. 23]. Quase sempre em partes que ninguém usava: só 7,9% dos programas clientes foram afetados [@ochoa2022, p. 2].

Os dois lados do resultado interessam. Um em cada cinco avisos de "mudança pequena" estava errado, em um ambiente com regra escrita e ferramenta. E o estrago foi menor do que a taxa sugere, porque importa **quem usa** a parte, e não só o que mudou nela.

Para um design, siga o princípio e dispense a numeração fina: quem declara o tamanho da mudança escreve ao lado **para quem** ela é pequena. "Pequena para a equipe; para as famílias, muda quem vê o nome da criança."

## Quatro respostas possíveis, e só uma é "sim"
Muitos formulários oferecem dois botões. Aprovar um design tem pelo menos quatro respostas, e perder a diferença entre elas causa boa parte das brigas de depois.

| resposta | o que significa | o que escrever |
|---|---|---|
| sim | leu a mudança e responde pela parte | nome, data e versão exata |
| sim, com condição | vale se algo acontecer | a condição, quem a confere e até quando |
| não | a mudança não pode seguir assim | o fato que impede e o que faria mudar de ideia |
| falta algo | não dá para julgar ainda | a pergunta, e quem responde |

A segunda é a mais traiçoeira. "Aprovado, desde que o nome não apareça" vira "aprovado" na mensagem seguinte, e a condição some. Uma condição sem data e sem alguém que a confira é um sim fantasiado de cuidado. Trate-a como parte do texto: ela entra na versão, na linha da parte, com as mesmas letras.

A quarta costuma aparecer como silêncio. A pessoa não entendeu, não quer dizer que não entendeu, e o pedido envelhece na caixa de entrada. Quem pede a aprovação pode facilitar: "se faltar alguma informação, me diga qual; isso não conta como recusa".

## Propor mudanças no desenho de outra pessoa
Até aqui, quem mudou o design foi a própria equipe. Há um caso mais delicado: você quer mudar o desenho que outra pessoa fez, sem mandar nela. A cena é composta e fictícia, como o resto da orquestra.

Quem escreveu as regras de empréstimo foi Caetano, que cuida do depósito. Em outubro chega Teresa, arquiteta voluntária. Ela percebe que o mesmo cadastro poderia avisar quando um instrumento precisa de conserto. O maestro gosta e diz: "dá um jeito nisso". Caetano ouve por terceiros.

Os dois têm razões boas. Teresa quer ser útil logo e recebeu um pedido de quem manda. Caetano passou meses acertando regras que funcionam, e a frase do maestro soa como "o que você fez não serve".

| caminho | o que ganha | o que se perde |
|---|---|---|
| reescrever e apresentar pronto | rapidez e um texto coerente | Caetano deixa de ser dono, e com ele vão os motivos que não estão escritos |
| mandar comentários soltos | pouco trabalho para Teresa | ninguém sabe o que foi respondido |
| dizer o que fica, o que ampliaria e o que mudaria, com propostas numeradas | uma resposta por item | tempo dos dois, e a chance de ouvir não |

Teresa escolhe o terceiro, que é a prática da autora. Antes, desfaz o recado: "o maestro me pediu ideias. O desenho é seu, e quem responde a cada uma é você". A folha dela começa pelo que **fica**: o prazo, o limite e a fila de espera. Começar assim mostra que ela leu, e reduz a discussão ao que difere.

| proposta | resposta de Caetano | motivo |
|---|---|---|
| P1. Guardar a data do último conserto | aceita | já anota isso em um caderno |
| P2. Guardar as fotos por um ano, para comparar estragos | aceita em outra forma | só a foto do estrago, sem a etiqueta com o nome |
| P3. Trocar o telefonema de lembrete por mensagem | recusada | há famílias que só atendem telefone; ele tem a lista |
| P4. Avisar a oficina de consertos sem passar por ninguém | fica para outra versão | falta o aceite da oficina, e o resto não precisa esperar |

**"Aceita em outra forma" é uma resposta legítima**, e aqui melhorou a proposta. As respostas ficam no documento, para que ninguém reabra o mesmo ponto em março. A P2 mexe em foto de criança: volta para Aisha antes de valer, como qualquer mudança na parte dela.

### Por que tirar dói mais do que somar
Markus Baer e Graham Brown fizeram experimentos sobre isso. Quem sentia que uma ideia era sua aceitava melhor sugestões que a **ampliavam** e resistia às que a **encolhiam**. Entre quem se sentia pouco dono, o padrão se invertia [@baer2012]. Eram ideias desenvolvidas em experimento, e não desenhos de sistemas em uso. Lemos o resumo e a nota da universidade, e não o artigo.

Use o achado com honestidade. Ele não serve para embrulhar um corte como se fosse acréscimo. Serve para ler melhor uma recusa. A P3 foi a única que tirava algo, e foi recusada. Pode ser apego. Pode ser um fato. Teresa pergunta "quantas famílias?", e Caetano mostra onze nomes. Era um fato. Se ele não tivesse a lista, o passo seguinte seria testar com três famílias, e não insistir.

E o achado vale também para Teresa. As propostas são ideias **dela**. A resposta "em outra forma" encolhe a P2, e a primeira reação dela foi defender o ano inteiro de fotos.

**Crédito e culpa** se combinam antes. A versão nova diz: "redação de Caetano; P1 e P2 propostas por Teresa". Se o cadastro de consertos falhar, os dois respondem por ele. Se o maestro elogiar Teresa em público, ela conta de quem é o desenho.

::: exercicio Escreva a primeira mensagem
Você recebeu de uma diretora a tarefa de "melhorar" o desenho de um colega que não sabe disso. Escreva a primeira mensagem a ele, em até cinco frases.
:::
::: solucao
Uma versão: "Oi, Rui. A diretora me pediu ideias sobre o cadastro, e o desenho é seu, então vim falar com você primeiro. Li a versão 3 e queria entender por que o prazo é de 30 dias. Tenho três sugestões por escrito, e a resposta a cada uma é sua. Posso mandar hoje, ou prefere conversar antes?"

**Correção, de 0 a 5.** Conta quem pediu, sem esconder o poder envolvido (2). Mostra que leu, com uma pergunta de verdade (1). Diz quem decide (1). Não anuncia defeitos nem elogia por estratégia (1). Se a diretora já decidiu que o desenho muda, dizer "a resposta é sua" seria falso: diga o que está e o que não está aberto.
:::

**Um degrau acima.** Quem é principal devolve o pedido à origem: "posso propor, e o dono continua sendo Caetano; está de acordo?". Uma diretora repara na própria frase. "Dá um jeito nisso", dito à pessoa errada, tirou o dono de um trabalho sem que ninguém decidisse isso.

## A história das versões cabe em uma tabela: o que mudou, quem pediu, o que ficou
A versão nova da orquestra conta **uma** mudança. Depois da terceira, outra pergunta aparece: como chegamos aqui? Quem entra no projeto em maio lê a versão 4 e não entende por que ela traz uma regra estranha sobre etiquetas.

A Rede Barro Bom vem de [aula:docdesenho]: doze laboratórios de solo, um registro comum da amostra, um laudo para a agricultora. O caso é fictício, com números inventados. O desenho dela teve quatro versões em dois meses.

```svg alt="Quatro versões em linha vertical, cada uma com data, número de páginas, quem pediu e o que mudou" legenda="Leia a linha amarela de cada cartão em sequência: é a história do desenho em quatro frases. O ícone é de quem pediu."
<svg viewBox="0 0 400 382" font-family="system-ui"><rect width="400" height="382" fill="#0f1419"/><path d="M34 40V316" stroke="#94a3b8" stroke-width="3"/><circle cx="34" cy="40" r="18" fill="#2a3139" stroke="#94a3b8" stroke-width="2"/><text x="34" y="46" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">1</text><rect x="66" y="10" width="322" height="82" rx="10" fill="#2a3139" stroke="#94a3b8" stroke-width="2"/><g transform="translate(78 36) scale(1.17)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="118" y="34" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">9 de março, 7 páginas</text><text x="118" y="56" font-size="15" text-anchor="start" fill="#d3dde8">pediu: a diretora</text><text x="118" y="78" font-size="15" text-anchor="start" fill="#facc15">código nasce na bancada</text><circle cx="34" cy="132" r="18" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="34" y="138" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">2</text><rect x="66" y="102" width="322" height="82" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(78 128) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="118" y="126" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">2 de abril, 12 páginas</text><text x="118" y="148" font-size="15" text-anchor="start" fill="#d3dde8">pediu: a bancada da serra</text><text x="118" y="170" font-size="15" text-anchor="start" fill="#facc15">código nasce no balcão</text><circle cx="34" cy="224" r="18" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="34" y="230" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">3</text><rect x="66" y="194" width="322" height="82" rx="10" fill="#322a46" stroke="#c084fc" stroke-width="2"/><g transform="translate(78 220) scale(1.17)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 21h-9a3 3 0 0 1 -3 -3v-1h10v2a2 2 0 0 0 4 0v-14a2 2 0 1 1 2 2h-2m2 -4h-11a3 3 0 0 0 -3 3v11" /><path d="M9 7l4 0" /><path d="M9 11l4 0" /></g><text x="118" y="218" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">24 de abril, 9 páginas</text><text x="118" y="240" font-size="15" text-anchor="start" fill="#d3dde8">pediu: uma regra nova</text><text x="118" y="262" font-size="15" text-anchor="start" fill="#facc15">o nome some depois de 2 anos</text><circle cx="34" cy="316" r="18" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="34" y="322" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">4</text><rect x="66" y="286" width="322" height="82" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(78 312) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="118" y="310" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">8 de maio, 9 páginas</text><text x="118" y="332" font-size="15" text-anchor="start" fill="#d3dde8">pediu: o parecer</text><text x="118" y="354" font-size="15" text-anchor="start" fill="#facc15">plano para dia sem rede</text><circle class="pulso" r="23" fill="none" stroke="#facc15" stroke-width="3"><animateMotion dur="9s" repeatCount="indefinite" calcMode="discrete" path="M34 40V316" keyPoints="0;0.3333;0.6667;1" keyTimes="0;0.25;0.5;0.75"/></circle></svg>
```

Na prática da autora, essa história mora **na primeira página**, em uma tabela que só cresce. Cada linha tem cinco colunas.

| versão | o que mudou | quem pediu, e por quê | o que ficou | quem disse sim |
|---|---|---|---|---|
| 1, 9 de março | primeira | a diretora: laudo em 19 dias, sete trocas no ano | | Cremilda, 16 de março, para onze casas |
| 2, 2 de abril | código: de "nasce na bancada" para "nasce no balcão" | a bancada da serra: cinco das sete trocas aconteceram antes da bancada | 16 das 18 escolhas | ninguém ainda |
| 3, 24 de abril | nome da agricultora: de "sem prazo" para "sai em 2 anos" | uma regra nova da rede, de 15 de abril | o código no balcão | Custódia, com exceção |
| 4, 8 de maio | dia sem rede: de "código quando a rede volta" para "etiquetas já numeradas" | o parecer de Adalgisa, página 7 | todo o resto | Adalgisa e Cremilda, 8 de maio |

**Por que funciona.** A terceira coluna é a que ensina. Lida de cima a baixo, ela diz de onde vêm as mudanças: do uso, de uma regra, de uma leitura. Uma tabela em que toda linha diz "pedido da diretoria" conta outra história sobre a casa.

A quarta coluna acalma. Quem aprovou as outras 16 escolhas vê, em um segundo, que elas não se mexeram. As duas que mudaram foram a 7, do código, e a 3, dos aparelhos.

**O preço.** Escrever o motivo na hora. Uma semana depois ninguém lembra. Yingchen Tian e colegas leram quase 1.600 mensagens que acompanham mudanças em cinco programas abertos, e em cerca de 44% faltava o quê ou o porquê [@tian2022]. É código, e não documento de arquitetura. O hábito é parecido: a pressa registra que mudou e esquece por quê.

**Quando não usar.** No rascunho, antes do primeiro sim. E, com dez versões ou mais, deixe na primeira página só as três últimas.

**Quem pediu** é um papel, e não uma pessoa a quem cobrar. "A bancada da serra" continua verdadeiro quando Aparício mudar de casa.

## "Ainda não" começa pelo que está bom
A versão 2 foi a Adalgisa, principal de outro programa, para um parecer. Ela tinha um dia. A direção estava certa, e havia um buraco.

Um "não" seco derruba as duas coisas juntas. Quem fez o desenho escuta "refaça". Um "sim, com ressalvas" faz o contrário: as ressalvas somem na mensagem seguinte. A autora separa o parecer em três partes, sempre nesta ordem.

```svg alt="Parecer em três faixas: a direção está certa; dois itens seguram o sim, com quem fecha; um item é só de texto" legenda="A ordem importa: quem lê encontra primeiro a direção. Só a faixa do meio impede a aprovação."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><rect x="12" y="12" width="376" height="94" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(26 42) scale(1.4)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 19a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M19 7a2 2 0 1 0 0 -4a2 2 0 0 0 0 4" /><path d="M11 19h5.5a3.5 3.5 0 0 0 0 -7h-8a3.5 3.5 0 0 1 0 -7h4.5" /></g><text x="76" y="40" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">1. A direção</text><text x="76" y="66" font-size="15" text-anchor="start" fill="#e6edf3">Está certa: um registro só,</text><text x="76" y="88" font-size="15" text-anchor="start" fill="#e6edf3">código criado no balcão.</text><rect x="12" y="116" width="376" height="94" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(26 146) scale(1.4)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 13a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v6a2 2 0 0 1 -2 2h-10a2 2 0 0 1 -2 -2v-6" /><path d="M11 16a1 1 0 1 0 2 0a1 1 0 0 0 -2 0" /><path d="M8 11v-4a4 4 0 1 1 8 0v4" /></g><text x="76" y="144" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">2. O que segura o sim</text><text x="76" y="170" font-size="15" text-anchor="start" fill="#e6edf3">Dia sem rede: Aparício fecha.</text><text x="76" y="192" font-size="15" text-anchor="start" fill="#e6edf3">Páginas 6 a 8: eu leio até dia 5.</text><rect x="12" y="220" width="376" height="94" rx="10" fill="#2a3139" stroke="#94a3b8" stroke-width="2"/><g transform="translate(26 250) scale(1.4)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="76" y="248" font-size="17" text-anchor="start" fill="#94a3b8" font-weight="700">3. Só texto</text><text x="76" y="274" font-size="15" text-anchor="start" fill="#e6edf3">Dois nomes para a bancada.</text><text x="76" y="296" font-size="15" text-anchor="start" fill="#e6edf3">Não segura nada.</text><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M376 24V312"/></circle></svg>
```

1. **A direção.** Está boa ou não está, em uma frase, com o motivo.
2. **O que segura o sim.** Lista curta. Cada item com quem fecha e até quando. Se passar de cinco, o problema é a direção.
3. **Só texto.** O que incomoda e não impede nada.

Dentro da segunda parte, cada decisão recebe a **sua** resposta, em vez de um sim ao pacote: aceita; aceita com condição; é só direção, volta quando for começar; é regra geral, decide outra mesa. Muito do que as pessoas lembram como "aprovado" era só direção. As quatro respostas de quem aprova uma versão, algumas seções acima, continuam valendo. Aqui elas são dadas escolha por escolha.

**Por que funciona.** "Ainda não, e o desenho está certo" deixa a equipe trabalhar no que não depende do buraco. Na rede, a construção do registro seguiu.

**O preço.** Dá mais trabalho do que uma linha. E quem escreve precisa ter coragem de pôr na terceira parte uma coisa que a irrita e não importa.

**Quando não usar.** Se a direção está errada, diga isso primeiro e sozinho. Elogiar a diagramação antes de recusar o desenho é uma gentileza que confunde.

## O parecer declara o que não leu
Adalgisa abriu cinco das doze páginas. Era quase noite, e Cremilda queria a resposta para a feira. O parecer terminou assim: *"Li as páginas 1, 2, 4, 5 e 9. Não li as outras sete. Não testei nada."*

```svg alt="Doze páginas numeradas: 1, 2, 4, 5 e 9 lidas; as outras sete não" legenda="Olho aberto, lida; olho riscado, não lida. O contorno que acende é a página 7, em que estava o problema."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="14" y="12" width="86" height="64" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(24 32) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="74" y="51" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">1</text><rect x="109" y="12" width="86" height="64" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(119 32) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="169" y="51" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">2</text><rect x="204" y="12" width="86" height="64" rx="10" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(214 32) scale(1.0)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="264" y="51" font-size="18" text-anchor="middle" fill="#a9b7c6" font-weight="700">3</text><rect x="299" y="12" width="86" height="64" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(309 32) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="359" y="51" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">4</text><rect x="14" y="86" width="86" height="64" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(24 106) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="74" y="125" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">5</text><rect x="109" y="86" width="86" height="64" rx="10" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(119 106) scale(1.0)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="169" y="125" font-size="18" text-anchor="middle" fill="#a9b7c6" font-weight="700">6</text><rect x="204" y="86" width="86" height="64" rx="10" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(214 106) scale(1.0)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="264" y="125" font-size="18" text-anchor="middle" fill="#a9b7c6" font-weight="700">7</text><rect x="299" y="86" width="86" height="64" rx="10" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(309 106) scale(1.0)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="359" y="125" font-size="18" text-anchor="middle" fill="#a9b7c6" font-weight="700">8</text><rect x="14" y="160" width="86" height="64" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(24 180) scale(1.0)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="74" y="199" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">9</text><rect x="109" y="160" width="86" height="64" rx="10" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(119 180) scale(1.0)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="169" y="199" font-size="18" text-anchor="middle" fill="#a9b7c6" font-weight="700">10</text><rect x="204" y="160" width="86" height="64" rx="10" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(214 180) scale(1.0)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="264" y="199" font-size="18" text-anchor="middle" fill="#a9b7c6" font-weight="700">11</text><rect x="299" y="160" width="86" height="64" rx="10" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(309 180) scale(1.0)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="359" y="199" font-size="18" text-anchor="middle" fill="#a9b7c6" font-weight="700">12</text><text x="200" y="260" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">lidas: 5 de 12, ou 42%</text><text x="200" y="284" font-size="15" text-anchor="middle" fill="#e6edf3">o sim vale para as cinco páginas verdes</text><rect class="move" x="107" y="158" width="90" height="70" rx="12" fill="none" stroke="#fb8b8b" stroke-width="3" transform="translate(95 -74)"><animate attributeName="stroke-opacity" values="0;1;0" dur="4s" repeatCount="indefinite"/></rect></svg>
```

A frase parece confissão de descuido. É o contrário. Sem ela, um sim dado sobre 42% do documento vira, na memória de todos, um sim sobre ele inteiro. Dois dias depois, Adalgisa leu a página 7. Ali estava o buraco, e ela pôde dizer "achei na parte que eu tinha avisado que não li".

Outra profissão transformou isso em regra. Quem audita as contas de uma empresa no Brasil e não consegue a prova de que precisa não pode ficar em silêncio. Se o que ficou sem ver pode ser relevante, mas é localizado, a opinião sai com ressalva. Se pode ser relevante e espalhado, a pessoa se abstém de dar opinião [@cfc705, p. 537]. A norma trata a falta de acesso pelo nome de limitação no alcance, e prevê explicá-la no próprio relatório [@cfc705, p. 542, 543]. Um parecer de arquitetura não tem esse peso. A pergunta serve igual: **o que não vi é localizado, ou pode mudar tudo?** A página do dia sem rede podia mudar tudo.

Ler tudo também não é garantia. Sara Schroter e colegas puseram nove erros graves em artigos e os mandaram a revisores de uma revista médica. Na primeira rodada, cada pessoa achou em média 2,58 [@schroter2008]. São artigos de medicina, e não desenhos de sistema. O recado é modesto e útil: "li" quer dizer "li", e não "está certo".

**O preço** é humano. Admitir que não leu custa no dia. Descobrirem depois custa muito mais.

**Quando não usar.** Nunca é demais, em parecer. Em um comentário rápido, "olhei só a figura" resolve.

## Quando a pessoa que aprovou não está mais
Heitor aprovou a segurança e saiu em maio. A parte dele muda em julho. Há três saídas ruins e uma razoável.

É ruim presumir que ele aceitaria. É ruim passar o sim para a equipe que fez a mudança, porque ela é a parte interessada. É ruim esperar indefinidamente. A saída razoável é tratar a aprovação como pertencente a um **papel**: alguém ocupa o papel, mesmo que por um mês, com nome e data. Se ninguém souber quem, a pergunta sobe um degrau, como em [aula:quemdecide].

A pessoa nova herda a pergunta, e não a resposta. Ela pode discordar do que Heitor aprovou, inclusive em partes que não mudaram. Combine antes o que acontece nesse caso. Uma regra equilibrada: o que já está construído fica, com a discordância registrada, e o que ainda não foi construído pode ser reaberto por ela uma única vez, na chegada.

## A construção espera na parte que mudou, com uma saída de emergência
A linha 7 diz o que fica parado. É a linha que as equipes mais esquecem, porque parece óbvia para quem escreve. Quem está programando a tela das famílias não acha óbvio.

A lei de pesquisa clínica é direta: a alteração só pode ser posta em prática depois de aprovada. E traz, na mesma frase, a única exceção: quando a **segurança do participante** depender da mudança imediata [@lei14874, art. 16, § 1º].

É uma regra muito bem pensada. A espera existe para proteger pessoas. Se esperar as põe em perigo, a regra se inverte, e a pressa passa a ser o cuidado. Repare no que a exceção não cobre: prazo, dinheiro e a vontade de quem patrocina.

Copie a forma. "Nada da parte alterada vai ao ar antes do sim, exceto o que precisar mudar já para proteger pessoas ou dados. Nesse caso, muda-se primeiro, avisa-se no mesmo dia, e a aprovação vem depois, por escrito."

Os programas que guardam código têm a mesma trava em versão automática. No GitHub, a equipe pode ligar uma opção que descarta as aprovações antigas quando a proposta recebe alteração nova. O sistema guarda o estado exato do que a pessoa aprovou, e o sim cai se esse estado muda [@githubaprov]. A trava sabe que algo mudou. Ela não sabe se importa, e derruba o sim de todo mundo por uma vírgula. É a opção "pedir aprovação completa de novo", com o mesmo custo: cedo ou tarde, alguém aprova sem olhar para o trabalho andar.

# quebre
## Três carimbos em um desenho que mudou o prédio
Em julho de 1981, duas passarelas suspensas caíram no saguão de um hotel em Kansas City, nos Estados Unidos. O relatório técnico oficial registra 113 mortos e 186 feridos [@nbs1982]. É o caso mais claro que encontramos de uma versão nova aprovada por quem não percebeu que era uma versão nova.

O desenho contratado previa barras de aço contínuas, presas ao teto. Cada barra atravessava a passarela do quarto andar e descia até a do segundo. As duas penduravam-se na mesma barra, cada uma com o próprio apoio.

Durante a construção, a empresa que fabricaria o aço preparou os desenhos de detalhe de outro modo. No lugar de uma barra, duas: uma do teto ao quarto andar, outra do quarto ao segundo. Parece a mesma coisa, montada em dois pedaços. Só que agora a passarela de baixo estava pendurada **na de cima**. A ligação do quarto andar, que devia carregar uma passarela, passou a carregar duas [@nbs1982].

```svg alt="À esquerda, uma barra contínua do teto atravessa a passarela do 4º andar e chega à do 2º, cada uma com seu apoio. À direita, duas barras: a do 2º andar está presa na passarela do 4º" legenda="Esquema simplificado. À esquerda, cada apoio verde segura uma passarela. À direita, o apoio vermelho segura a do 4º andar e a do 2º, pendurada nela."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="100" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">contratado</text><path d="M20 44H180" stroke="#94a3b8" stroke-width="8"/><text x="300" y="24" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">construído</text><path d="M220 44H380" stroke="#94a3b8" stroke-width="8"/><path d="M100 48V262" stroke="#e6edf3" stroke-width="6"/><rect x="38" y="134" width="124" height="24" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="38" y="232" width="124" height="24" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><path d="M100 130V166M100 228V264" stroke="#e6edf3" stroke-width="6"/><path d="M86 164h28M86 262h28" stroke="#34d399" stroke-width="8"/><path d="M272 48V166" stroke="#e6edf3" stroke-width="6"/><path d="M328 124V264" stroke="#e6edf3" stroke-width="6"/><rect x="238" y="134" width="124" height="24" rx="3" fill="#1b2f4a" stroke="#fb8b8b" stroke-width="2"/><rect x="238" y="232" width="124" height="24" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><path d="M272 130V166M328 122V160M328 228V264" stroke="#e6edf3" stroke-width="6"/><path d="M258 164h28" stroke="#fb8b8b" stroke-width="10"/><path d="M314 124h28M314 262h28" stroke="#34d399" stroke-width="8"/><text x="56" y="151" font-size="15" text-anchor="middle" fill="#e6edf3">4º</text><text x="56" y="249" font-size="15" text-anchor="middle" fill="#e6edf3">2º</text><text x="300" y="151" font-size="15" text-anchor="middle" fill="#e6edf3">4º</text><text x="284" y="249" font-size="15" text-anchor="middle" fill="#e6edf3">2º</text><text x="112" y="192" font-size="15" text-anchor="start" fill="#34d399">segura uma</text><text x="262" y="192" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">segura duas</text><text x="200" y="296" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">A peça vermelha passou a carregar o dobro</text><text x="200" y="317" font-size="15" text-anchor="middle" fill="#a9b7c6">2º e 4º são os andares das passarelas</text></svg>
```

Os desenhos de detalhe traziam os carimbos de revisão da construtora, do engenheiro estrutural e do arquiteto [@nbs1982, p. 7]. Três aprovações. Nas partes que lemos, o relatório não menciona nenhum aviso de que aquele desenho era diferente do contratado.

O relatório evita a explicação fácil. A mudança praticamente dobrou a carga. Mas a ligação original também estava errada: teria chegado a cerca de 60% da capacidade exigida pelo código da cidade. Com a mudança, ficou em 31% [@nbs1982]. A versão 1 era fraca, e a versão 2 a tornou fatal. Quem tivesse parado para aprovar a mudança de verdade teria refeito a conta daquela ligação, e talvez encontrado o primeiro erro também. Esta última frase é inferência da aula.

A lição está na natureza do documento. Um desenho de detalhe serve para **explicar** o projeto a quem vai fabricar. Ninguém o lê esperando uma decisão nova. Em software, o equivalente é a tarefa que "detalha" o design e, no terceiro parágrafo, troca uma gravação única por duas. Peça a quem detalha uma frase obrigatória: **"diferenças em relação ao design aprovado: nenhuma"**, ou a lista. Escrever "nenhuma" obriga a conferir.

## Quando o nome escolhido para a mudança decide quem vai olhar: MCAS
O segundo caso mostra uma mudança que muitos conheciam e que não chegou a quem devia. O avião Boeing 737 MAX tinha um programa, o MCAS, que empurrava o nariz para baixo em certas situações. Dois acidentes, em outubro de 2018 e março de 2019, mataram 189 e 157 pessoas. O órgão de auditoria do Departamento de Transportes dos Estados Unidos reconstruiu a história da certificação [@oig2020].

Siga as datas:

| quando | o que aconteceu |
|---|---|
| 2012 | o programa é apresentado à agência como modificação de um sistema existente; em 482 lâminas de uma reunião técnica, ocupa duas linhas de texto [@oig2020, p. 15] |
| 2013 | uma ata interna registra a escolha de apresentá-lo assim, em parte porque tratá-lo como função nova poderia aumentar o impacto na certificação e no treinamento [@oig2020, p. 13] |
| 30 de março de 2016 | a revisão D amplia o alcance do movimento de 0,55 para 2,5 graus e inclui velocidades bem menores [@oig2020, p. 20] |
| mesmo dia | a empresa pede para retirar o programa do manual de operação e das tabelas de treinamento [@oig2020, p. 21] |
| novembro de 2016 e janeiro de 2017 | a agência recebe as avaliações formais de risco, mais de quatro anos depois do começo [@oig2020, p. 8] |

O alcance ficou mais de quatro vezes maior. A empresa não enviou os documentos da revisão D aos engenheiros de certificação. O motivo está no relatório e assusta por ser banal: **esses documentos não faziam parte da lista de entregas obrigatórias** [@oig2020, p. 21].

E a informação existia do outro lado. O pessoal de voo da agência sabia do novo alcance. Quem aprovava a certificação e o treinamento disse que não sabia [@oig2020, p. 22]. Uma organização pode saber de uma mudança e, ao mesmo tempo, aprovar sem saber dela.

Um grupo com autoridades de aviação de vários países examinou o mesmo caso e chegou a um diagnóstico que parece escrito para esta aula. Os documentos entregues não foram atualizados para refletir as mudanças do programa. As suposições do design não foram revistas. E faltavam, no processo, caminhos de volta para mudanças que acontecem durante uma certificação que dura anos [@jatr2019, p. VI].

```svg alt="Duas colunas em três datas. 2012: alcance pequeno, todos sabem por alto. Março de 2016: alcance vai de 0,55 a 2,5 graus, o pessoal de voo sabe e a certificação não. Fim de 2016: a certificação recebe a avaliação de risco" legenda="Leia cada linha da esquerda para a direita. Na do meio, a organização sabia da mudança, e quem aprovava não."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="100" y="26" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">o que mudou</text><text x="300" y="26" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">quem soube</text><rect x="12" y="42" width="176" height="60" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="212" y="42" width="176" height="60" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="100" y="67" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">2012</text><text x="100" y="88" font-size="15" text-anchor="middle" fill="#e6edf3">alcance pequeno</text><text x="300" y="67" font-size="15" text-anchor="middle" fill="#e6edf3">todos, por alto</text><text x="300" y="88" font-size="15" text-anchor="middle" fill="#d3dde8">2 linhas em 482</text><rect x="12" y="116" width="176" height="60" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="212" y="116" width="176" height="60" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="100" y="141" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">março de 2016</text><text x="100" y="162" font-size="15" text-anchor="middle" fill="#e6edf3">de 0,55 a 2,5 graus</text><text x="300" y="141" font-size="15" text-anchor="middle" fill="#e6edf3">pessoal de voo: sim</text><text x="300" y="162" font-size="15" text-anchor="middle" fill="#d3dde8">certificação: não</text><rect x="12" y="190" width="176" height="60" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><rect x="212" y="190" width="176" height="60" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="100" y="215" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">fim de 2016</text><text x="100" y="236" font-size="15" text-anchor="middle" fill="#e6edf3">avaliação de risco</text><text x="300" y="215" font-size="15" text-anchor="middle" fill="#e6edf3">certificação recebe</text><text x="300" y="236" font-size="15" text-anchor="middle" fill="#d3dde8">mais de 4 anos depois</text><text x="200" y="286" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">A mudança andou sem quem aprovava</text></svg>
```

O auditor não diz que a agência descumpriu o próprio processo. Diz que ela seguiu, em geral, o processo estabelecido [@oig2020, p. 8]. Esse é o ponto. As causas dos acidentes são várias, e a gestão da mudança é uma delas. Três perguntas saem daqui para qualquer equipe:

1. **Quem escolheu o nome da mudança ganha com ela parecer pequena?** Então outra pessoa escolhe o nome.
2. **A mudança está na lista do que se entrega?** Se a lista foi fechada na versão 1, ela não prevê a revisão D.
3. **Quem sabe e quem aprova são as mesmas pessoas?** Se não, a mudança precisa de um caminho escrito entre elas.

## A aprovação que mudou de endereço: o Edifício Liberdade
Em 25 de janeiro de 2012, um prédio de escritórios caiu no centro do Rio de Janeiro e derrubou outros dois. Um trabalho de conclusão da PUC-Rio, que reúne laudos e reportagens, registra 17 mortos e cinco desaparecidos [@liberdade2021, p. 31]. A causa foi discutida por anos, e o trabalho percorre várias hipóteses. Aqui interessa uma delas, sem afirmar que foi a única.

Uma empresa reformava o nono andar. Usou o projeto que tinha funcionado no terceiro. Mas os andares do primeiro ao oitavo não eram iguais aos do nono em diante, e o mesmo projeto não podia ser usado [@liberdade2021, p. 28]. O responsável pela empresa explicou depois por que não houve acompanhamento técnico: tinham replicado o que já haviam feito em outros pavimentos, e era uma reforma, e não uma obra [@liberdade2021, p. 29].

O texto era idêntico. Nenhuma comparação de versões acusaria diferença. **O que mudou foi o lugar.** E a palavra "reforma" fez o mesmo papel da palavra "modificação" no caso anterior: disse a todos que não havia nada para ver.

Dois anos depois, o Brasil ganhou uma norma técnica para reformas em edificações, a ABNT NBR 16280, que pede plano, responsável habilitado e análise antes da obra. O mesmo trabalho perguntou a estudantes da universidade se a conheciam. Quase 85% disseram desconhecê-la ou não lembrar [@liberdade2021, p. 54]. É uma amostra pequena e local. Ela lembra que criar a regra e fazê-la chegar são dois trabalhos.

Em tecnologia, o caso tem nome comum: "é o mesmo design do outro produto". Antes de aceitar a frase, pergunte em que o segundo andar difere do primeiro: volume, público, dado guardado, horário, lei. Se a resposta for "nada", escreva "nada". Se ninguém souber, a aprovação não viajou.

## Quando cada passo é aprovado e o caminho inteiro não
A regra da FDA que vimos vale para quem altera o próprio aparelho. Para um aparelho **novo**, a mesma agência aceita que se demonstre semelhança com outro já autorizado. Que pode ter sido autorizado por semelhança com um terceiro. E assim por diante.

Charlotte Lefkovich e Sandra Rothenberg estudaram essa deriva em um robô cirúrgico. Cada autorização compara com um antecessor um pouco diferente, em tecnologia ou em uso, e o conjunto se afasta aos poucos do ponto de partida. As autoras propõem um mapa que mostre os pontos em que a distância acumulada pede prova nova [@lefkovich2023].

O estudo é honesto sobre o que não sabe: identifica a deriva e não mostra que ela tenha causado dano. Se os antecessores são seguros e as pequenas mudanças são cuidadas, o resultado pode continuar seguro [@lefkovich2023]. É a mesma situação do nosso teorema. Ele prova que a distância **pode** crescer sem ninguém ser chamado. Se cresceu, e se fez mal, é preciso medir.

## Da feira ao sim: oito semanas em quatro versões
**O pedido.** Cremilda, diretora de operações, quer anunciar o laudo novo na feira de 20 de abril. No dia 16 de março, ela aprova a versão 1 para onze casas.

**A descoberta.** Odilon, gerente do programa, vai à serra ver um aparelho antigo. Aparício, da bancada, mostra outra coisa: uma caixa de sapatos com pacotes. "Eles chegam com o nome escrito à mão. Ficam aqui até dois dias. O código nasce quando eu abro." Contaram juntos as sete trocas do ano. Cinco tinham acontecido **na caixa**. A escolha 7, aprovada, criava o código depois do estrago.

**A escolha difícil.** Otacília, principal, escreveu e defendeu a versão 1. Tinha três saídas.

- **Corrigir a frase e avisar por mensagem.** Rápido. O sim de Cremilda passa a cobrir um texto que ela não viu.
- **Construir como aprovado e consertar depois da feira.** O anúncio sai. As trocas continuam, agora com código bonito.
- **Abrir a versão 2, com o motivo e o nome de quem descobriu.** Otacília diz, por escrito, que a decisão dela estava errada.

Ela abriu a versão 2. A frase foi: *"A escolha 7 estava errada. Eu a escrevi sem ver o balcão. Quem mostrou foi a bancada da serra."*

**Na sala, em 3 de abril.** O parecer de Adalgisa chegou às 18h. Cremilda leu a primeira linha em voz alta: "ainda não". Houve um silêncio ruim. Adalgisa pediu: "leia a segunda". *"A direção está certa: um registro só, código criado no balcão."* Odilon perguntou o que dava para fazer na segunda-feira. A resposta estava no papel: tudo que não fosse o dia sem rede.

Cremilda disse: "eu tenho uma feira". Otacília respondeu com o que era verdade: "a senhora pode dizer que o laudo novo começa neste ano, em onze casas. Não pode dizer o mês". Cremilda não gostou. Disse isso, e só isso, na feira.

**A página 7.** No dia 5, Adalgisa leu o resto. A versão 2 dizia: "se a rede cair, o balcão anota no papel, e o código é criado quando ela volta". Era a caixa de sapatos outra vez. O conserto levou quatro semanas de tentativa com Aparício: cada casa ganhou um rolo de etiquetas **já numeradas**, reservadas para ela. Sem rede, o balcão cola a etiqueta e digita depois. O código existe desde o primeiro minuto.

**Quem ganhou.** As agricultoras. Aparício, com o nome do lugar dele na história do desenho. **Quem perdeu.** Cremilda, um anúncio com data. O balcão, que recebeu uma tarefa em cada entrega e só foi consultado na versão 4. Otacília também não gostou de escrever aquela frase.

**O que ninguém previu.** Depois dela, chegaram três avisos de outras casas em uma semana. Um era importante. As pessoas tinham visto que apontar um erro não custava caro.

**O sinal de que é hora de mudar de novo.** Se uma casa gastar o rolo de etiquetas em menos de um mês, a rede dela cai demais, e o assunto deixou de ser o código.

## O que a versão 2 desmentiu sem tocar
A lista de mudanças tinha uma linha. Quando o código passou a nascer no balcão, outros textos ficaram falsos, e nenhum deles estava no documento.

```svg alt="Ondas a partir da mudança do código; em volta, cartaz, etiqueta e roteiro ficaram falsos, e o laudo de 2019 permanece" legenda="No centro, a mudança. Em vermelho, textos que ela desmentiu sem tocar. Em cinza tracejado, um registro histórico: fica como estava."
<svg viewBox="0 0 400 334" font-family="system-ui"><rect width="400" height="334" fill="#0f1419"/><circle cx="200" cy="150" r="62" fill="none" stroke="#6aaeff" stroke-width="2" opacity="0.9"/><circle cx="200" cy="150" r="104" fill="none" stroke="#6aaeff" stroke-width="2" opacity="0.55"/><circle cx="200" cy="150" r="142" fill="none" stroke="#6aaeff" stroke-width="2" opacity="0.3"/><circle class="move" cx="200" cy="150" r="62" fill="none" stroke="#facc15" stroke-width="3"><animate attributeName="r" values="40;142" dur="5s" repeatCount="indefinite"/><animate attributeName="opacity" values="1;0" dur="5s" repeatCount="indefinite"/></circle><circle cx="200" cy="150" r="46" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><text x="200" y="146" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">código</text><text x="200" y="166" font-size="15" text-anchor="middle" fill="#e6edf3">no balcão</text><rect x="8" y="14" width="130" height="58" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(18 30) scale(1.0)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="50" y="40" font-size="15" text-anchor="start" fill="#e6edf3">cartaz da</text><text x="50" y="59" font-size="15" text-anchor="start" fill="#e6edf3">entrada</text><rect x="262" y="14" width="130" height="58" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(272 30) scale(1.0)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="304" y="40" font-size="15" text-anchor="start" fill="#e6edf3">etiqueta do</text><text x="304" y="59" font-size="15" text-anchor="start" fill="#e6edf3">aparelho</text><rect x="8" y="230" width="130" height="58" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(18 246) scale(1.0)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="50" y="256" font-size="15" text-anchor="start" fill="#e6edf3">roteiro de</text><text x="50" y="275" font-size="15" text-anchor="start" fill="#e6edf3">treino</text><rect x="262" y="230" width="130" height="58" rx="10" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(272 246) scale(1.0)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M5 8v-3a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2h-5" /><path d="M3 14a3 3 0 1 0 6 0a3 3 0 1 0 -6 0" /><path d="M4.5 17l-1.5 5l3 -1.5l3 1.5l-1.5 -5" /></g><text x="304" y="256" font-size="15" text-anchor="start" fill="#e6edf3">laudo</text><text x="304" y="275" font-size="15" text-anchor="start" fill="#e6edf3">de 2019</text><text x="200" y="320" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">três ficaram falsos; um é história e fica</text></svg>
```

O cartaz da entrada dizia "o seu número sai no dia seguinte". A etiqueta colada no aparelho mandava "criar código novo". O roteiro de treino ensinava o balcão a escrever o nome a lápis. Ninguém vê uma frase velha na comparação entre versões, porque ela não foi alterada.

A prática é uma pergunta, feita antes e depois de construir: **o que esta mudança torna falso em outro lugar?** Procure em cartaz, tela, treino, exemplo, nome de coisa e contrato. Cada achado vira uma linha na versão, com dona.

**O preço.** Meia hora por mudança, e uma lista que às vezes assusta.

**Quando não usar.** Em registro histórico. O laudo de 2019 usa a numeração antiga e está certo: ele conta como era. "Corrigi-lo" seria falsificar.

Esta pergunta completa a que esta aula já fez. A linha "aprovei supondo que" acha **quem** foi atingido dentro do design. Esta acha **o que** ficou falso fora dele.

## A versão 3 quase não mexeu no desenho: a régua mudou
Em 15 de abril, a rede publicou uma regra: nome de cliente sai dos registros em um ano. A versão 2 não tinha prazo para o nome. No dia 14 ela cumpria as catorze regras da casa. No dia 15, treze.

```svg alt="Duas grades de catorze regras: na versão 2, todas cumpridas; na versão 3, treze cumpridas e uma exceção" legenda="O desenho não piorou: a régua mudou. O quadrado vermelho é a regra do prazo, com exceção escrita na versão 3."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><rect x="12" y="12" width="178" height="210" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="101" y="38" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Versão 2</text><text x="101" y="58" font-size="15" text-anchor="middle" fill="#d3dde8">2 de abril</text><rect x="27" y="74" width="24" height="26" rx="5" fill="#34d399"/><rect x="58" y="74" width="24" height="26" rx="5" fill="#34d399"/><rect x="89" y="74" width="24" height="26" rx="5" fill="#34d399"/><rect x="120" y="74" width="24" height="26" rx="5" fill="#34d399"/><rect x="151" y="74" width="24" height="26" rx="5" fill="#34d399"/><rect x="27" y="108" width="24" height="26" rx="5" fill="#34d399"/><rect x="58" y="108" width="24" height="26" rx="5" fill="#34d399"/><rect x="89" y="108" width="24" height="26" rx="5" fill="#34d399"/><rect x="120" y="108" width="24" height="26" rx="5" fill="#34d399"/><rect x="151" y="108" width="24" height="26" rx="5" fill="#34d399"/><rect x="27" y="142" width="24" height="26" rx="5" fill="#34d399"/><rect x="58" y="142" width="24" height="26" rx="5" fill="#34d399"/><rect x="89" y="142" width="24" height="26" rx="5" fill="#34d399"/><rect x="120" y="142" width="24" height="26" rx="5" fill="#34d399"/><text x="101" y="204" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">14 cumpridas</text><rect x="210" y="12" width="178" height="210" rx="10" fill="#322a46" stroke="#c084fc" stroke-width="2"/><text x="299" y="38" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">Versão 3</text><text x="299" y="58" font-size="15" text-anchor="middle" fill="#d3dde8">24 de abril</text><rect x="225" y="74" width="24" height="26" rx="5" fill="#34d399"/><rect x="256" y="74" width="24" height="26" rx="5" fill="#34d399"/><rect x="287" y="74" width="24" height="26" rx="5" fill="#34d399"/><rect x="318" y="74" width="24" height="26" rx="5" fill="#34d399"/><rect x="349" y="74" width="24" height="26" rx="5" fill="#34d399"/><rect x="225" y="108" width="24" height="26" rx="5" fill="#34d399"/><rect x="256" y="108" width="24" height="26" rx="5" fill="#34d399"/><rect x="287" y="108" width="24" height="26" rx="5" fill="#34d399"/><rect x="318" y="108" width="24" height="26" rx="5" fill="#34d399"/><rect x="349" y="108" width="24" height="26" rx="5" fill="#34d399"/><rect x="225" y="142" width="24" height="26" rx="5" fill="#34d399"/><rect x="256" y="142" width="24" height="26" rx="5" fill="#34d399"/><rect x="287" y="142" width="24" height="26" rx="5" fill="#34d399"/><rect x="318" y="142" width="24" height="26" rx="5" fill="#fb8b8b"/><text x="299" y="204" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">13 e uma exceção</text><rect class="move" x="315" y="139" width="30" height="32" rx="7" fill="none" stroke="#facc15" stroke-width="3"><animate attributeName="stroke-opacity" values="0.1;1;0.1" dur="3.5s" repeatCount="indefinite"/></rect><g transform="translate(14 238) scale(1.1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 21h-9a3 3 0 0 1 -3 -3v-1h10v2a2 2 0 0 0 4 0v-14a2 2 0 1 1 2 2h-2m2 -4h-11a3 3 0 0 0 -3 3v11" /><path d="M9 7l4 0" /><path d="M9 11l4 0" /></g><text x="48" y="250" font-size="15" text-anchor="start" fill="#e6edf3">Entre as duas, uma regra passou a pedir</text><text x="48" y="270" font-size="15" text-anchor="start" fill="#e6edf3">que o nome saia do registro em 1 ano.</text></svg>
```

A tentação é trocar a tabela de conformidade em silêncio. A autora faz o contrário e escreve a correção à vista: *"A versão 2 dizia que não havia exceção. A leitura é de antes da regra de 15 de abril. Agora há uma."* Corrigir a própria nota aumenta a confiança nas outras treze.

A rede escolheu dois anos, e não um. A agricultora repete a análise a cada duas safras e quer comparar. A exceção foi escrita com as partes que costumam faltar:

| parte | o que ficou escrito |
|---|---|
| qual regra | nome sai em um ano |
| o que se faz no lugar | sai em dois |
| **o que protege enquanto isso** | depois do primeiro ano, só o balcão da própria casa vê o nome |
| por que não há outro jeito hoje | a comparação entre safras é feita pelo nome |
| o fato que a encerra | a agricultora ter um código próprio, que dispense o nome |
| quem aceitou | quem responde pela regra na rede, em 23 de abril |

Quem pode aceitar uma exceção sobre dado de pessoa é quem responde por ele na organização, com o jurídico. A equipe do desenho propõe. A vida de uma exceção, da entrada ao fim, está em [aula:dividaregistro].

**Quando não usar.** Se a mudança da régua não alcança o seu desenho, uma linha com a data da leitura é suficiente.

**Em uma frase:** a conformidade também tem versão, e a data da régua faz parte dela.

## Ninguém editou o design aprovado, e ele ficou falso assim mesmo
Os casos anteriores têm uma mudança e um texto. No dia a dia, o mais comum é a mudança sem texto. A equipe altera o sistema, avisa na conversa e nunca volta ao documento.

Martin Feilkas, Daniel Ratiu e Elmar Jürgens mediram isso em três sistemas de uma grande resseguradora alemã. Compararam a arquitetura documentada com as ligações que existiam no código. Entre 9% e 19% das ligações **não obedeciam ao documento** [@feilkas2009, p. 10]. Depois perguntaram às pessoas quem estava errado. Em 70% a 90% dos casos, o erro estava no documento: o sistema tinha mudado de propósito, e o texto não acompanhou. O resto era violação de verdade [@feilkas2009, p. 1].

Pense no efeito da mistura. Quem chega vê uma diferença entre o documento e o sistema. Na maioria das vezes, ela é inofensiva. Então aprende a ignorar diferenças. E a violação real, que é a minoria, passa junto.

O problema também aparece perto de nós. Crescencio Lima Neto e colegas, da Universidade Federal da Bahia, analisaram as respostas de 147 profissionais de vários países, 31 do Brasil. Documento desatualizado e construção fora de sincronia com a arquitetura apareceram entre as queixas mais frequentes [@limaneto2015, p. 4]. Um estudo da Universidade de Oulu, na Finlândia, mostra por onde a informação escapa. Em 15 entrevistas em uma empresa europeia, a decisão nascia em conversas, ia para o sistema de tarefas resumida, e o porquê se perdia no caminho [@dasanayake2019, p. 12].

## Um acordo mundial que trocou de versão e continuou de pé
Nem todo caso termina mal. O protocolo HTTP, que leva as páginas da web, é um design aprovado do qual dependem bilhões de aparelhos feitos por empresas que não conversam entre si. Ele já foi reescrito várias vezes. O documento de 1999 foi substituído em 2014 por um conjunto de textos, e esse conjunto, em 2022, pelo RFC 9110 [@rfc9110].

Abra o RFC 9110 e veja quantas práticas desta aula estão ali.

**O cabeçalho diz o que ele aposenta.** Nove documentos são listados pelo número, na primeira página. Os antigos continuam publicados, com o texto que tinham.

**Há um apêndice só para as mudanças**, separado por documento de origem. Quem construiu com base no RFC 7231 lê a parte que fala dele e pula as outras.

**Para um dos documentos, a lista tem uma única palavra: "nenhuma".** Alguém conferiu e escreveu que nada mudou em relação àquele texto. É a frase que faltou no desenho das passarelas.

**O que saiu está dito com a mesma clareza do que entrou.** Uma exigência é removida, um campo é declarado em desuso, dois termos são trocados por outros, e cada item aponta a seção em que a mudança está [@rfc9110, apêndice B].

**Uma mudança nasce da realidade, e isso é admitido.** O texto afrouxa a regra sobre quando um programa pode repetir um pedido, para acompanhar o que os programas em uso já faziam [@rfc9110, apêndice B.3]. A regra antiga estava aprovada e não era cumprida. Em vez de fingir, a versão nova registrou o que o mundo já fazia.

O último ponto merece uma pausa. Quando o construído se afasta do aprovado, há duas correções possíveis: trazer o sistema de volta ou mudar o design. A segunda é legítima, desde que passe por alguém que pergunte se o afastamento foi bom. Sem essa pergunta, "refletir a realidade" vira um jeito educado de premiar quem não cumpriu.

O caso tem um limite como exemplo. Uma norma mundial tem anos para mudar e gente dedicada ao texto. O que se copia para um design de dez páginas é a forma do apêndice, e ela cabe em uma tabela.

## O erro oposto: tudo vira versão
Depois de ler casos com mortos, a tentação é exigir aprovação para qualquer coisa. Isso também falha, e a pesquisa mostra como.

**Fica caro no lugar errado.** Uma pessoa entrevistada por Willis trabalhava em um laboratório com controle rígido. Trocar a concentração do sal em uma solução passava pelo mesmo processo, de várias semanas, que a entrada de um material explosivo [@willis2023, p. 27]. Um processo que não distingue sal de explosivo ensina que as etapas não têm relação com o perigo.

**Fica lento.** Kenneth Getz e colegas reuniram dados de 950 protocolos de pesquisa clínica, vindos de 16 empresas. A parcela com ao menos uma emenda subiu de 57% para 76% em sete anos. Entre perceber a necessidade e ter a última aprovação, passam em média **260 dias** [@getz2024].

**Cria dois mundos ao mesmo tempo.** No mesmo estudo, durante 215 dias em média, os centros de pesquisa trabalharam com **versões diferentes** do protocolo [@getz2024]. Uns já tinham aprovado a emenda, outros não. Aprovar mais devagar aumenta esse período, e nele ninguém consegue dizer "a versão que vale" sem perguntar "onde?".

**Empurra a decisão para fora do papel.** Em seis entrevistas de Willis, o combinado era conseguir o acordo de todos **antes** de registrar o pedido. O registro chegava pronto. Recusá-lo nessa hora pegava mal, porque parecia voltar atrás em um trato [@willis2023, p. 28]. O processo formal guardava o resultado e perdia a discussão. Quem lesse o arquivo veria uma empresa em que toda mudança é aceita.

O estudo de Giffin tem um dado que pode ser lido do mesmo jeito. Entre as mudanças de menor tamanho, 46,6% foram retiradas, trocadas ou recusadas. Entre as maiores, 3,3% [@giffin2007, p. 33]. A leitura ingênua diz que as grandes eram melhores. A autora sugere outra: quando a mudança é grande, boa parte do esforço já foi gasta antes da avaliação. **O tamanho do que já se fez pesa na aprovação.** Por isso a versão nova deve chegar a quem aprova quando ainda é um parágrafo.

## Quem ganha e quem perde com a versão nova
Um processo de versões distribui poder. Veja quem fica com menos.

- **Quem pediu a mudança e não escreve documentos.** As famílias da orquestra pediram para ver os instrumentos. Se ninguém transformar o pedido em versão, ele morre como "vamos avaliar". Diga a quem pediu em que versão o pedido entrou ou por que ficou de fora.
- **Quem é atingido e não aprova nada.** A criança com o nome na etiqueta não está na lista de Aisha, nem na de Bento. A pergunta "quem mais é atingido?" precisa de uma linha própria.
- **Quem aprovou e saiu da empresa.** O sim fica, e a pessoa não responde mais. Cada parte precisa de um papel responsável, e não só de um nome. Quando o papel fica vago, a parte está sem dono, e isso é notícia para dar no mesmo dia.
- **Quem diz "espere".** Pedir nova aprovação atrasa os outros. Se a pessoa que aponta a mudança vira a culpada pelo atraso, a próxima não será apontada. Willis ouviu que mudanças desgastam a relação entre equipes, mesmo quando a decisão é boa para o conjunto [@willis2023, p. 44].
- **Quem lê devagar, lê em outra língua ou usa leitor de tela.** Cor amarela em um trecho não é aviso para todo mundo. Escreva a mudança em palavras.

## Quando não abrir versão nova
- O texto ainda é rascunho. Mude à vontade, e avise quem está comentando.
- A correção não altera comportamento, prazo, custo, dado guardado nem responsabilidade. Corrija, com data no rodapé.
- O design já foi construído e o documento virou história. Se o sistema mudou depois, descreva o sistema de hoje em outro documento.
- A mudança altera o objetivo. Comece outro design e diga, no antigo, para onde ir.

::: limite O que esta parte prova e o que ela sugere
Hyatt, MCAS e Liberdade são casos escolhidos **porque** deram errado. Eles mostram como a falha acontece. Não dizem com que frequência. As medidas de Giffin e de Feilkas vêm de um programa e de uma empresa. As entrevistas de Willis são opiniões de 32 pessoas. Não encontramos, nesta busca, um estudo que compare equipes de software com e sem versão nova por parte alterada, medindo o que aconteceu depois. A prática se defende por mecanismo e por analogia com áreas que já pagaram caro. Isso é menos do que uma prova.
:::

# agora
## Antes da primeira mudança: combine a régua
Faça isto no dia em que o design é aprovado, e não no dia em que ele muda. Leva meia hora.

1. **Escreva o que conta como mudança.** Uma lista de cinco: comportamento, prazo, custo, dado guardado, responsabilidade. Acrescente o que for próprio do seu caso.
2. **Ponha um papel responsável em cada parte.** Um papel, e a pessoa que o ocupa hoje.
3. **Peça a cada pessoa que aprova uma frase: "aprovei supondo que...".** É a linha mais valiosa do documento. Sem ela, ninguém calcula quem foi atingido.
4. **Combine o que o silêncio quer dizer**, por tipo de parte.
5. **Combine a saída de emergência:** o que pode mudar antes do sim, quem avisa e em quanto tempo.
6. **Escolha o limite que dispara a releitura do conjunto.** Por exemplo: três versões em um mês, ou mais de um terço das partes alteradas desde a aprovação original.

## Quando a mudança chega
1. **Pergunte se ainda é o mesmo design.** Leia o objetivo em voz alta. Se ele mudou, pare aqui.
2. **Escreva o motivo com o fato que o sustenta.**
3. **Ponha a frase velha ao lado da nova.** Para o que sai, diga quem cobre.
4. **Meça contra a versão aprovada**, e não contra a última.
5. **Procure quem supunha.** Leia as linhas "aprovei supondo que" e marque as que caíram.
6. **Chame em ondas**, com a pergunta pronta: "isto muda algo na sua parte?".
7. **Diga o que fica parado e o que segue.**
8. **Quando os sins chegarem, publique o texto inteiro**, com a lista de mudanças no alto, e avise quem construiu com base no antigo.
9. **Retire o antigo do caminho.** Ele continua guardado, com uma faixa no alto: "substituído pela versão 2 em 13 de junho". Quem chega por um link velho precisa saber em um segundo.

## Do outro lado da mesa: se pedirem a sua aprovação
Quem aprova também tem um roteiro, e ele leva dez minutos.

1. **Ache a versão que você aprovou.** Se não der para achar, peça. Você não tem como julgar uma diferença sem o primeiro lado dela.
2. **Leia o motivo antes da mudança.** Pergunte se há um caminho mais barato para o mesmo motivo.
3. **Releia a sua frase "aprovei supondo que".** Se não escreveu uma, escreva agora.
4. **Olhe uma parte sua que consta como "igual".** Só uma, sorteada. Pergunte se ela ainda significa a mesma coisa.
5. **Procure o que saiu.**
6. **Responda com uma das quatro respostas**, e diga a versão. "Ok" não diz a quê.
7. **Se você não tem condição de julgar, diga.** Indicar outra pessoa é uma resposta útil. Aprovar sem entender transfere o seu nome para um risco que ninguém olhou.

O item 4 custa um minuto e é o que mais acha problema de verdade, porque ninguém mais o faz. Esta avaliação é da aula, por dedução dos casos, e não de um estudo.

## A versão 2 da orquestra, completa
**Empréstimo de instrumentos. Versão 2, aceita em 13 de junho. Substitui a versão 1, de 5 de maio.**

**Por que mudou.** Em maio, 41 famílias telefonaram para saber que instrumentos estavam livres. A equipe gasta cerca de três horas por semana nessas ligações. Pedido novo, trazido por Joana, da secretaria.

**O que mudou desde a versão aprovada.**

| parte | antes | agora | quem respondeu |
|---|---|---|---|
| 2. Consulta | só a equipe | equipe e famílias; a família vê tipo, tamanho e "livre" ou "emprestado" | Aisha, sim, em 11 de junho |
| 1. Fotos | a equipe vê | a equipe vê; **as famílias não veem** | Bento, em 12 de junho: texto igual, com esta frase a mais |
| 3. Limite | 2 por pessoa | igual | Bento foi avisado; nada muda |

**O que saiu.** Nada.

**O que foi atingido sem mudar.** Bento aprovou as fotos supondo que só a equipe consultava. A etiqueta com o nome aparece em algumas. Por isso a frase nova na parte 1.

**Folga.** O sistema aguenta 200 consultas por minuto. Hoje usa 10. Estimativa com as famílias: até 120 no começo do semestre.

**O que ficou parado** de 9 a 13 de junho: a tela das famílias. O resto seguiu.

**Quem mais é atingido e não aprova.** As crianças com nome na etiqueta. Aisha respondeu por elas.

**Próxima versão se** a consulta passar de 180 por minuto ou se alguém pedir para ver com quem está um instrumento.

São pouco mais de 200 palavras, com números inventados. Repare que a mudança de uma linha gerou uma frase nova em outra parte. A comparação de textos entre a versão 1 e o **primeiro rascunho** da versão 2 jamais a teria encontrado. Ela saiu da pergunta feita a Bento.

## Uma mensagem para pedir a aprovação
"Aisha, a consulta de instrumentos vai abrir para as famílias. Antes: 'só a equipe'. Agora: 'equipe e famílias; a família vê tipo, tamanho e se está livre'. Motivo: 41 ligações em maio. Preciso saber de você se algum dado de criança fica à vista. A tela espera a sua resposta, e o resto segue. Se puder até quinta, estreamos em julho; se não der, me diga o dia. O texto inteiro está aqui, com a mudança no alto."

Ela diz o antes e o depois, o motivo, a pergunta exata, o que está parado e o que acontece se a data não servir. Ela **não** diz "é só uma mudança pequena". Quem decide o tamanho é Aisha.

## O parecer de Adalgisa, completo
**Parecer sobre "Registro da amostra", versão 2, de 2 de abril. Dado em 3 de abril.**

**Resposta: ainda não. A direção está certa.** Um registro só, com o código criado no balcão, ataca a causa de cinco das sete trocas. Não vejo motivo para outro caminho.

**O que segura o sim.**

| nº | achado | por que importa | mudança pedida | quem fecha |
|---|---|---|---|---|
| 1 | nas páginas que li, não achei o que o balcão faz sem rede | o pacote volta a ficar sem código, que é a causa das trocas | dizer como o código nasce sem rede | Aparício, até 30 de abril |
| 2 | não li as páginas 3, 6, 7, 8, 10, 11 e 12 | uma delas pode tratar do item 1 | eu leio 6 a 8 até dia 5, e as outras até dia 9 | eu |

**Decisão por decisão.** Escolha 7, código no balcão: aceita, com o item 1 como condição. Escolha 11, laudo a partir do registro: aceita. Escolha 15, duas levas: é direção; volta quando houver lista de aparelhos. Prazo do nome: é regra geral, e não é desta mesa.

**Pode andar já:** o registro e a ligação com a bancada das onze casas.

**Só texto.** A bancada aparece com dois nomes, "bancada" e "laboratório interno".

**O que fiz e o que não fiz.** Li cinco de doze páginas. Conversei com Otacília por 20 minutos. Não testei nada nem falei com o balcão.

*Adalgisa, principal de outro programa. Não participo deste projeto e não ganho nem perco com ele.*

O segundo achado é dela mesma. Pôr a própria dívida na tabela, com data, foi o que fez a página 7 ser lida.

## O parecer e a história, em branco
```text
PARECER sobre ______________ , versão __ , de ______ .
Resposta: [ ] sim  [ ] sim, com condição  [ ] ainda não  [ ] não
A direção: _____________________ , porque _______________

O QUE SEGURA O SIM (até cinco)
 nº | onde está | regra ou fato | quem sofre | mudança | quem fecha, até
 1  | _________ | _____________ | __________ | _______ | ______________

DECISÃO POR DECISÃO
 nº __ : aceita | aceita se ____ | é direção, volta quando ____ |
         é regra geral, decide ____

PODE ANDAR JÁ: _________________________________________
SÓ TEXTO: ______________________________________________
LI: ____________   NÃO LI: ____________   NÃO TESTEI: ___
O que não vi é localizado ou pode mudar tudo? ___________
Meu interesse neste desenho: ____________________________

HISTÓRIA DO DESENHO (fica na página 1)
 versão, data | de "____" para "____" | quem pediu, e por quê |
              | o que ficou | quem disse sim, em que dia
 Ficou falso em outro lugar: ______ (dona: ____ )
 Conformidade lida contra as regras de: ______ (data)
```

## Três cadeiras no dia do "ainda não"
| cadeira | o que faz | o que não faz pela outra |
|---|---|---|
| **principal** que fez (Otacília) | escreve o próprio erro na história; responde a cada item pelo número | não negocia o parecer no corredor, nem pede "um sim por enquanto" |
| **principal** que revisa (Adalgisa) | separa direção, trava e texto; diz o que não leu | não redesenha; se a autora reescrever uma sugestão, a decisão passa a ser da autora |
| **gerente** (Odilon) | põe a equipe no que pode andar; refaz a data e avisa | não trata o parecer como opinião para ganhar uma semana |
| **diretora** (Cremilda) | sustenta o "ainda não" para fora; anuncia só o que tem sim | não pergunta a quem revisa "mas é grave mesmo?" na frente de todos |

**Um degrau acima.** A frase de Cremilda, "eu tenho uma feira", estava no ar antes do parecer. Adalgisa leu cinco páginas em vez de doze porque ouviu a pressa. Uma diretora que quer pareceres inteiros combina a data do parecer **antes** de combinar a do anúncio.

## O que a IA faz com as versões
| serviço | o pedido | como se confere |
|---|---|---|
| comparar | "liste o que entrou, o que saiu e o que mudou, com a frase velha ao lado da nova" | conte as partes nas duas versões; procure uma retirada que ela não citou |
| achar | "nestes cartazes, telas e roteiros, que frases a mudança torna falsas?" | abra cada uma; pergunte ao balcão o que mais está colado na parede |
| rascunhar | "monte a linha da história com o que está escrito; onde não houver motivo, escreva *motivo não registrado*" | o motivo veio do texto, ou foi deduzido? |
| revisar | "aqui estão o desenho e as regras; o que quebra?" | não conte a ela o que você acha; peça que diga o que **não** olhou |

O terceiro pedido tem a armadilha maior. Sem motivo registrado, um modelo escreve um motivo plausível. "Para melhorar a eficiência" ocupa a coluna, e ninguém volta a perguntar. Peça a lacuna por nome.

O quarto pede uma conta. Se o documento tem doze páginas e a resposta cita quatro, o resto não foi "aprovado". O silêncio da máquina não é parecer, pela mesma razão que o de Adalgisa não era.

**O que a pessoa decide e assina:** o motivo, quem precisa ser ouvido, a exceção e o sim. Quem assina leu. Um "sim" copiado de um resumo automático é o carimbo do desenho das passarelas, mais rápido.

## Um roteiro de três horas e meia para a próxima semana
1. **Segunda, 40 minutos.** Escolha um design com mais de uma versão. Monte a tabela da história. Marque cada motivo que você não acha.
2. **Terça, 30 minutos.** Leve as marcas a quem estava lá. Escreva "motivo não registrado" no que sobrar.
3. **Quarta, 30 minutos.** Pergunte o que a última mudança tornou falso fora do documento. Vá olhar uma parede de verdade.
4. **Quinta, 60 minutos.** Dê um parecer com as três partes a alguém que pediu. Comece pela direção. Termine com o que não leu.
5. **Quinta, 20 minutos.** Confira contra que data de regra a sua tabela de conformidade foi lida.
6. **Sexta, 30 minutos.** Pergunte a quem recebeu o parecer: "o que você fez primeiro depois de ler?". Se a resposta for "refiz tudo", a sua primeira frase falhou.

## Exercícios
::: exercicio Básico: corrigir, emendar ou começar outro
Um centro cultural tem um design aprovado para reserva de salas. Classifique: (a) "agendamendo" vira "agendamento". (b) A reserva, que era confirmada na hora, passa a depender da coordenação. (c) O sistema passa também a vender ingressos. (d) O telefone de contato do setor muda. (e) O e-mail de confirmação passa a incluir o nome de todas as pessoas do grupo.
:::
::: solucao
(a) Corrigir. (b) Emendar: muda comportamento e responsabilidade; a coordenação ganhou uma tarefa e precisa aprovar. (c) Outro design: o objetivo era reservar salas. Vender envolve dinheiro, nota e devolução. (d) Corrigir, com data. (e) Emendar, e é a que mais engana. Parece texto de e-mail, e é divulgação de dado pessoal para todas as pessoas do grupo. Quem responde por privacidade precisa ser ouvido.

Quem classificou (e) como correção caiu no erro que atravessa esta aula: julgou pelo tamanho do texto alterado, e não pelo que ele faz.
:::

::: exercicio Básico: reescrever a lista de mudanças
Reescreva: "Versão 3: ajustes gerais na notificação, melhorias de texto e revisão dos prazos."
:::
::: solucao
Uma versão que serve: "Versão 3, porque 12 pessoas perderam a reserva por não ver o aviso. **Notificação:** de 'um e-mail na véspera' para 'e-mail na véspera e mensagem 2 horas antes'; aprova Rui. **Prazo de cancelamento:** de 24 para 6 horas antes; aprova Lúcia. **Texto do aviso:** corrigido, sem efeito no combinado."

"Ajustes", "melhorias" e "revisão" não dizem a direção. Um prazo "revisto" pode ter dobrado ou caído pela metade.
:::

::: exercicio Intermediário: quem precisa ser ouvido
Um design tem seis partes. Quem aprovou cada uma escreveu o que supôs: **cadastro**, nada; **fila**, supõe o cadastro; **aviso**, supõe a fila; **painel**, supõe a fila e o aviso; **cópia de segurança**, supõe o cadastro; **ajuda**, nada. O cadastro mudou. (1) Qual é o teto de partes a olhar? (2) A fila foi relida e fica igual; a cópia de segurança muda. Quem foi olhado ao todo? (3) O que o teto erraria?
:::
::: solucao
(1) Cadastro, fila, cópia de segurança; pela fila, o aviso e o painel. São cinco das seis; só a ajuda fica fora.

(2) Primeira onda: fila e cópia. A fila aguentou, então a onda não chega ao aviso nem ao painel por esse caminho. A cópia mudou, mas ninguém se apoia nela. Total: cadastro, fila e cópia, três partes.

(3) Usar o teto chamaria duas pessoas sem necessidade. Parece barato uma vez. Repetido em toda versão, ensina essas pessoas a responder "ok" sem ler.
:::

::: exercicio Avançado: três versões que ninguém estranhou
Um contrato interno prevê 100 dias de trabalho, aprovado por Célia. A regra dispensa nova aprovação para mudanças de até 10% do esforço em relação à versão anterior, pelo saldo. Versão 2: entram 30 dias de telas novas e saem 22 de testes. Versão 3: entram 25 de relatórios e saem 16 de treinamento. Versão 4: entram 9 dias de ajustes. (1) Mostre que nenhuma versão precisou de Célia. (2) Calcule o volume mexido e a distância total. (3) Reescreva a regra.
:::
::: solucao
(1) Versão 2: saldo de +8 sobre 100, 8%. Total 108. Versão 3: saldo de +9 sobre 108, 8,3%. Total 117. Versão 4: +9 sobre 117, 7,7%. Total 126. Todas abaixo de 10%.

(2) Contra a versão aprovada, o esforço subiu 26%. O volume mexido foi 30 + 22 + 25 + 16 + 9 = 102 dias, mais do que o contrato inteiro. Saíram 38 dias de testes e treinamento, e Célia não sabe.

(3) Uma regra que segura: "Volta para aprovação quando, **desde a última versão aprovada**, o que entrou passar de 10% ou o que saiu passar de 10%, **contados em separado**. Testes, segurança e treinamento voltam sempre, qualquer que seja o valor." A última frase é necessária porque nenhum limite numérico distingue 5 dias de tela de 5 dias de teste.

A resposta completa nota que a regra original não foi burlada por ninguém. Cada pessoa a cumpriu. O defeito estava em comparar com a anterior e em aceitar o saldo.
:::

::: exercicio Qualificação: a clínica que não pode parar
**O caso, fictício.** Uma rede de clínicas de fisioterapia aprovou, em março, um design para registrar sessões em tablets. Aprovaram: Heitor, pela segurança dos dados; Nair, pela rotina das clínicas; Otávio, pelo custo. Em julho, com metade construída, você assume o projeto e encontra:

1. O design aprovado diz que os dados ficam **só no servidor da rede**. Suposição escrita por Heitor: "aprovei supondo que o tablet não guarda nada".
2. Três clínicas têm internet instável. Em junho, alguém da equipe passou a guardar as sessões no tablet até a conexão voltar. Está no código e em uma mensagem de conversa. Nair respondeu com um polegar para cima.
3. Heitor saiu em maio. O substituto começa em agosto.
4. Um relatório da equipe diz: "mudança técnica pequena, sem impacto no design".
5. Sem a guarda local, duas das três clínicas voltariam ao papel. Uma já perdeu a ficha de uma pessoa neste ano.
6. Otávio pergunta se pode anunciar a estreia para 1º de agosto.

Escreva, em até uma página: o que fazer hoje, o texto da versão 2, quem aprova o quê e a resposta a Otávio. Diga o que você não sabe.
:::
::: solucao
**O que os fatos mostram.** A guarda no tablet derruba, com todas as letras, a suposição de Heitor. A aprovação de segurança não cobre o que está no ar. O polegar de Nair vale para a rotina, que é a parte dela, e não para segurança. "Pequena, sem impacto" foi escrito por quem fez a mudança. E existe um dano dos dois lados: dado de saúde em um tablet que pode ser perdido, e ficha de papel que já se perdeu.

**Hoje.** Duas saídas são defensáveis. **Desligar** a guarda local e voltar ao papel nas duas clínicas, com cuidado extra, até haver aprovação. Ou **manter** a guarda, reduzida ao mínimo e protegida: tablet com senha e cifrado, dado apagado ao sincronizar, prazo máximo no aparelho, lista de quem usa. A segunda se apoia na exceção de emergência: esperar também expõe pessoas. Ela só é aceitável com aviso escrito no mesmo dia a quem responde por segurança acima de Heitor. O que não se sustenta é deixar como está porque "já funciona".

**A versão 2** traz: motivo, com o fato das três clínicas; "de 'só no servidor' para 'no servidor e, por até 24 horas, no tablet cifrado'"; a suposição derrubada, citada; a data em que a mudança entrou **de verdade**, junho, e a data em que está sendo escrita, julho. Esconder a diferença entre as duas datas é o erro mais grave possível aqui.

**Quem aprova.** Segurança: a pessoa que responde interinamente pelo papel de Heitor. Se não houver, a chefia dele decide quem é, por escrito. O papel vago não transfere o sim para a equipe. Nair: a rotina, incluindo o que fazer se o tablet sumir. Otávio: o custo de cifrar e controlar os aparelhos. Por ser dado de saúde, a pessoa encarregada de proteção de dados e a área jurídica entram já.

**A Otávio.** "Não anuncie 1º de agosto. A parte de guarda local não tem aprovação de segurança. As clínicas com internet estável podem começar, se a guarda local estiver desligada nelas. Dou uma data para as outras três até sexta."

**O que não se sabe:** se algum tablet já foi perdido desde junho; se há dado antigo neles; se a clínica que perdeu a ficha avisou a pessoa. São três perguntas para hoje, antes do texto.

**Correção, de 0 a 10.** Dois pontos por ligar a mudança à suposição de Heitor. Dois por não aceitar o polegar de Nair como aprovação de segurança. Um por tratar o papel vago. Dois por reconhecer dano nos dois lados e escolher com motivo. Um por registrar as duas datas. Um por dividir a estreia. Um por listar o que não sabe. Perde três pontos quem escreve a versão 2 como se a mudança ainda fosse acontecer.
:::

::: exercicio Intermediário: o parecer apressado
Você recebeu um design de dez páginas às 17h e leu seis. Achou: (a) o prazo de guarda contradiz uma regra da casa; (b) a figura da página 2 usa duas cores para a mesma peça; (c) as páginas 7 a 10, que você não leu, têm o título "Quando o sistema cai". O diretor pergunta: "posso contar com o seu sim?". Escreva a resposta, em até seis frases.
:::
::: solucao
Uma versão: "Ainda não, e a direção está boa. Um ponto segura: o prazo de guarda contradiz a regra de dados, e quem cuida dela precisa dizer se cabe exceção. Li seis das dez páginas. As quatro que faltam tratam de quando o sistema cai, e isso pode mudar a minha resposta. Leio amanhã até o meio-dia. Até lá, a equipe pode seguir com as telas."

A cor repetida vai para a lista "só texto", no parecer escrito, e não para a mensagem ao diretor.

**Correção, de 0 a 5.** Abre com a direção e o "ainda não" (1). Diz o ponto que segura e quem fecha (1). Declara o que não leu **e** por que isso pesa (2). Diz o que pode andar (1). Perde um ponto quem cita a cor ao diretor: ela esconde o que importa.
:::

## Um estudo pequeno que dá para fazer
**Pergunta.** Mostrar a frase velha ao lado da nova, com a suposição que caiu, muda o que as pessoas percebem ao aprovar?

**Método.** Escreva um design de duas páginas e uma versão nova com quatro mudanças. Uma delas deixa outra parte inválida sem alterar o texto dela. Sorteie três grupos: documento inteiro sem marca; lista de mudanças com antes e depois; a mesma lista, mais a linha "aprovado supondo que". Dê 15 minutos e peça "aprova? por quê?". Duas pessoas, sem saber o grupo, contam quem percebeu cada mudança e quem percebeu a parte atingida.

**Dado.** Com 25 pessoas por grupo, só diferenças grandes aparecem. Publique o plano antes.

**Ameaças.** Um texto de exercício não tem consequência, e a atenção de quem não vai sofrer com o erro é outra. Quem participa sabe que está sendo testado e procura mais. Os dois efeitos reduzem a diferença entre os grupos.

**O que mudaria a prática.** Se o segundo grupo perceber **menos** a parte atingida do que o primeiro, a lista está estreitando o olhar. Seria um motivo para nunca mandá-la sem a linha das suposições.

# lembrar
## Documento vivo ou versão fechada?
::: debate O texto aprovado deve acompanhar o sistema?
**Deve ser fechado.** A comunidade da linguagem Rust escreve que uma proposta aceita, em geral, não deve ser mudada de modo substancial. Emendas, só muito pequenas; o resto pede proposta nova, com uma nota na antiga. O mesmo texto admite que nem toda proposta aceita vai refletir o que foi construído [@rustproc]. A comunidade prefere um documento com data certa a um documento atual.

**Deve ser vivo.** Os dados de Feilkas e colegas mostram o preço do contrário: na maior parte das diferenças encontradas, o sistema estava certo e o documento, vencido [@feilkas2009, p. 1]. Um texto que ninguém atualiza ensina todo mundo a não lê-lo.

**Em que condição cada lado tem razão.** Um design faz dois trabalhos em momentos diferentes. **Enquanto se constrói**, ele é um acordo, e acordo precisa de versão, data e sim. **Depois de construído**, as pessoas o abrem para entender o sistema, e aí o que importa é ser verdadeiro hoje. O erro é querer que o mesmo arquivo faça os dois para sempre. A saída desta aula: feche o design na última versão aprovada, escreva nele "construído em agosto", e mantenha à parte uma descrição do sistema, curta e viva, que ninguém precisa aprovar.
:::

## Aprovar por partes ou aprovar o conjunto?
::: debate O que se perde ao dividir o sim
**Por partes.** Cada pessoa olha o que entende, e uma mudança pequena não acorda a organização inteira. É o que esta aula propõe, e o que o teorema da lista mínima sustenta.

**O conjunto.** O grupo que examinou o 737 MAX criticou justamente a fragmentação. O sistema não foi avaliado como uma função completa e integrada nos documentos entregues, e a documentação espalhada dificultou julgar o todo [@jatr2019, p. VIII]. Cada parte pode estar aprovada, e o conjunto, perigoso.

**Em que condição cada um tem razão.** A aprovação por partes é segura quando as suposições entre elas estão escritas. Quando não estão, as partes só parecem independentes. Daí uma regra em dois tempos: reaprove por partes a cada versão, e **releia o conjunto em intervalos combinados**, com uma pessoa encarregada de ler o texto inteiro, do começo ao fim, sem lista de mudanças ao lado.
:::

## Evitar mudanças ou deixar espaço para elas?
::: debate Onde investir
**Decidir melhor antes.** Se mudar custa caro, vale gastar mais tempo no design. O custo de adaptação medido em rodovias é um argumento a favor [@bajari2014].

**Deixar folga.** Eckert e colegas tratam a folga como o elo entre o produto e o processo: quando ela acaba, uma mudança passa a puxar outras [@eckert2019, p. 4]. Vale gastar em espaço, e não em previsão.

**Em que condição cada um tem razão.** Previsão rende quando o que vai mudar já é conhecido por alguém que não foi ouvido. No estudo de Getz, a própria indústria classificou 77% das emendas como **inevitáveis** [@getz2024]. A classificação é de quem fez as emendas, e pode ser generosa. Mesmo com desconto, ela indica que uma boa parte das mudanças não se evita com mais uma reunião. Para essas, só a folga ajuda.
:::

## E quem mudou sem avisar?
Os casos desta aula podem dar a impressão de que o problema são pessoas descuidadas. Vale a hipótese contrária.

Na clínica do exercício, quem guardou os dados no tablet resolveu um problema real, que o design não tinha previsto. Na resseguradora de Feilkas, a maior parte das diferenças vinha de decisões aceitas pela equipe. Nas entrevistas de Willis, documentar foi citado como peso sem retorno: uma pessoa estimou que 70% do que registrava só interessava a outros [@willis2023, p. 49]. Mudar em silêncio costuma ser a resposta sensata de alguém a um processo caro.

Isso muda o que se faz ao descobrir uma alteração não registrada. A primeira pergunta é "que problema você estava resolvendo?", e a segunda, "o que tornaria fácil ter avisado?". Punir a pessoa rende silêncio melhor escondido. Baratear o registro rende registro. Fica de fora quem escondeu de propósito para escapar de um controle, como sugere a ata de 2013 no caso MCAS. Ali o processo funcionou como previsto, e o nome escolhido reduziu o exame que ele pediria. Os dois casos parecem iguais na lista de diferenças e pedem respostas opostas.

## O que ainda está em aberto
::: aberto Achar as suposições que ninguém escreveu
**Pergunta.** Dá para prever que partes de um design caem quando outra muda, sem depender da memória de quem aprovou? Willis conclui, em 2023, que faltam dados para usar as ferramentas acadêmicas de previsão na maior parte das empresas ouvidas, porque muita mudança acontece sem registro [@willis2023, p. 28-29].

**Como investigar.** Pedir a linha "aprovei supondo que" em parte dos designs de uma empresa, sorteados, e comparar quantas surpresas aparecem na construção. **Ameaça.** Quem escreve a suposição já pensa melhor por escrevê-la; o ganho pode vir do ato, e não do registro. **Mudaria a conclusão** encontrar o mesmo número de surpresas nos dois grupos: seria sinal de que as suposições que derrubam designs são as que ninguém sabe que tem.
:::

::: aberto Quanto tempo duas versões podem conviver
**Pergunta.** Que estrago faz o período em que partes da organização seguem versões diferentes? Os 215 dias de Getz medem a duração, e não o efeito [@getz2024].

**Como investigar.** Em uma organização com muitas unidades, comparar erros e retrabalho nas semanas com uma e com duas versões em uso, na mesma unidade. **Ameaça.** Versões novas chegam quando já há problema, e o problema sozinho aumenta os erros. **Mudaria a conclusão** ver os erros subirem antes da versão nova, e não depois.
:::

::: aberto Aprovação quando uma máquina escreve a mudança
**Pergunta.** Programas já redigem versões e resumem diferenças. O que acontece com o sim de quem lê só o resumo? A conta da parte "Linha a linha" dá o ponto de partida: tudo depende da chance de a lista esquecer uma parte atingida. Não encontramos, nesta busca, essa chance medida para resumos automáticos de documentos de design.

**Como investigar.** Usar versões reais em que se sabe, por incidente posterior, qual parte foi atingida, e contar quantas vezes o resumo a cita. **Ameaça.** Só se conhecem as que deram problema. **Mudaria a conclusão** um resumo que erre mais justamente onde o texto não mudou, que é o caso difícil.
:::

## O que levar daqui
Um sim pertence a um texto, a um dia e a uma suposição. Quando qualquer um dos três muda, pergunte de novo a quem disse sim.

Três hábitos resolvem quase tudo. **Escreva a suposição junto da aprovação**, porque é ela que mostra quem foi atingido. **Compare com a versão aprovada**, porque passos pequenos fazem viagens longas. **Diga a mudança com a frase velha ao lado da nova**, porque ninguém acha o que não sabe que deve procurar.

E lembre de quem pôs os três carimbos no desenho das passarelas. É provável que cada pessoa tenha visto um desenho correto, do tipo que revisava toda semana. Uma frase no alto da folha teria mudado a pergunta que cada uma fazia ao olhar. **A versão nova existe para que essa frase esteja lá.**
