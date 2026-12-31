# ideia
## Entre o valor e a regra existe um degrau, e o princípio mora nele
Quase toda organização tem frases que todo mundo aprova e procedimentos que pouca gente lê. O princípio fica entre as duas coisas. Ele é geral o bastante para servir a casos que ninguém previu e concreto o bastante para recusar alguns.

```svg alt="Quatro degraus que descem: valor, princípio, regra e verificação, cada um com o exemplo da prefeitura" legenda="Desça os degraus. Cada um é mais exato que o de cima e muda com mais frequência. O princípio, em destaque, é o primeiro que consegue recusar uma proposta."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="16" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">mais geral, dura mais</text><rect x="16" y="38" width="236" height="48" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="28" y="58" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">Valor</text><text x="28" y="77" font-size="15" fill="#e6edf3" text-anchor="start">respeitar o tempo</text><path d="M38 88L53.8 110.6" stroke="#a9bdd3" stroke-width="2.5"/><path d="M59 118L57.6 105.5L47.8 112.4z" fill="#a9bdd3"/><rect x="60" y="94" width="236" height="48" rx="8" fill="#17202c" stroke="#facc15" stroke-width="4"/><text x="72" y="114" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">Princípio</text><text x="72" y="133" font-size="15" fill="#e6edf3" text-anchor="start">pedir uma vez</text><path d="M82 144L97.8 166.6" stroke="#a9bdd3" stroke-width="2.5"/><path d="M103 174L101.6 161.5L91.8 168.4z" fill="#a9bdd3"/><rect x="104" y="150" width="236" height="48" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="116" y="170" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Regra</text><text x="116" y="189" font-size="15" fill="#e6edf3" text-anchor="start">sem campo repetido</text><path d="M126 200L141.8 222.6" stroke="#a9bdd3" stroke-width="2.5"/><path d="M147 230L145.6 217.5L135.8 224.4z" fill="#a9bdd3"/><rect x="148" y="206" width="236" height="48" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="160" y="226" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">Verificação</text><text x="160" y="245" font-size="15" fill="#e6edf3" text-anchor="start">comparar as listas</text><text x="384" y="282" font-size="15" fill="#a9b7c6" text-anchor="end">mais exato, muda mais</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M270 62L314 118L358 174L388 230"/></circle></svg>
```

A tabela mostra a mesma intenção da prefeitura de Vale do Ipê em cinco formas. Repare que cada uma responde a uma pergunta diferente. Trocar uma pela outra é o erro mais comum de quem escreve a primeira lista.

| Forma | Na prefeitura | Pergunta que responde | O que acontece se faltar |
|---|---|---|---|
| Valor | Respeitar o tempo das pessoas | O que importa para nós? | Ninguém sabe por que a regra existe |
| Princípio | Não pedir de novo o que a prefeitura já sabe | O que preferimos quando duas opções boas competem? | Cada equipe decide por gosto |
| Regra | O campo "endereço" só entra no formulário com autorização | O que fazer neste caso exato? | O princípio fica sem dentes |
| Padrão | O endereço segue o formato do cadastro nacional | Em que formato? | As peças não encaixam |
| Objetivo | Reduzir de 9 para 5 os campos da matrícula até junho | Quanto e até quando? | Ninguém sabe se avançou |

::: definicao Princípio de arquitetura
É uma preferência durável, declarada antes dos casos, que restringe as opções aceitáveis de um conjunto de decisões. Vem acompanhada do **motivo**, que permite discuti-la, e da **implicação**, que diz quem precisará mudar e quanto isso custa. Um conjunto de princípios é útil quando duas pessoas razoáveis, diante da mesma proposta, chegam com frequência à mesma resposta.
:::

A última frase é uma escolha desta aula. Ela transforma "bom princípio" em algo que se mede, e a parte *Veja acontecer* mostra como.

## Quem define, e o que muda de uma definição para outra
Borgers e Harmsen reuniram 27 anos de publicações e encontraram 15 definições diferentes de princípio de arquitetura [@borgers2018, p. 614]. As diferenças têm consequência.

- **Princípio como propriedade do projeto.** Greefhorst e Proper o descrevem como uma declaração normativa sobre uma propriedade que o desenho precisa ter para atender ao essencial. Haki e Legner adotam essa linha [@haki2021, p. 1338]. Quem pensa assim escreve frases sobre sistemas e dados.
- **Princípio como limite à liberdade.** Na mesma obra, os princípios restringem de propósito o espaço de escolha para chegar a resultados esperados [@haki2021, p. 1338, 1349]. Quem pensa assim pergunta que liberdade está sendo retirada, e de quem.
- **Princípio como meio e resultado juntos.** Uma dissertação da Universidade Radboud, de van Boekel, conclui que a frase precisa conter a abordagem **e** o efeito que ela produz. Se faltar um dos dois, a frase vira regra, meta ou desejo [@boekel2009, p. 86].
- **Princípio como parte de um conjunto.** Borgers e Harmsen afirmam que analisar um princípio isolado não serve, porque o efeito vem da combinação [@borgers2018, p. 615].

Há um ponto em que a literatura separa dois mundos. Um princípio científico, como a gravidade, vale sozinho. Um princípio normativo só vale se alguém cuidar dele, porque precisa de procedimentos para ser cumprido [@haki2021, p. 1338]. "Dados têm um dono" não descreve como as organizações são. Descreve como alguém gostaria que fossem.

## De onde veio a lista com nome, motivo e implicação
A referência fundadora é um artigo de 1990 sobre a Star Enterprise, empresa criada pela Texaco e pela companhia de petróleo da Arábia Saudita. Ela herdou equipamentos incompatíveis e sistemas que não conversavam, e a equipe registrou os princípios que guiaram a nova arquitetura [@richardson1990]. O levantamento de Haki e Legner conta 18 princípios nesse caso, em quatro camadas, cada um com enunciado, motivo e implicações [@haki2021, p. 1342].

O TOGAF, vinte e um anos depois na edição citada por esse levantamento, traz 21 princípios de exemplo com a mesma estrutura [@haki2021, p. 1342]. O texto oficial do padrão exige cadastro para leitura, e por isso o descrevemos aqui pelo que essas obras dizem dele. A aula [aula:prelim] mostra em que momento do método os princípios são combinados.

Haki e Legner compararam os catálogos publicados. Retiraram repetições e o que não era princípio, e chegaram a 45, que agruparam em oito famílias: integração, consistência de dados, padronização, conformidade, independência de tecnologia, modularidade, reuso e facilidade de uso [@haki2021, p. 1355]. "Pedir uma vez" pertence à família da consistência de dados, que inclui capturar o dado uma única vez [@haki2021, p. 1348].

## Três coisas que se disfarçam de princípio
O mesmo estudo encontrou, nos catálogos, muitas frases que não funcionam como princípio, e as separou em três tipos [@haki2021, p. 1355]. Os exemplos são da aula.

1. **O resultado disfarçado.** "Reduzir custos de tecnologia." É o efeito esperado, e não a escolha que leva a ele. Conserto: pergunte "fazendo o quê, e deixando de fazer o quê?".
2. **A prática da equipe disfarçada.** "Revisar a arquitetura todo trimestre." Diz como a equipe de arquitetura trabalha, e não como os serviços devem ser. Conserto: leve para o combinado de trabalho.
3. **A norma técnica disfarçada.** "Usar o banco de dados X, versão 15." Muda no próximo contrato. Conserto: escreva o motivo que levou ao produto e deixe o produto em uma lista à parte.

## O direito discute a diferença entre princípio e regra há mais de meio século
Quem escreve princípios de arquitetura repete, muitas vezes sem saber, uma discussão jurídica. Três autores a tornaram precisa. Lemos Dworkin e Alexy por meio de um artigo brasileiro que os expõe [@souzacruz2006, p. 50-53], e Humberto Ávila por meio desse artigo e de uma resenha crítica [@alvarenga2018].

**Ronald Dworkin, nos anos 1960.** A diferença está no modo de aplicar. A regra vale no estilo tudo ou nada: se um testamento exige três testemunhas e há duas, ele não vale. O princípio tem **peso**. Quando dois se chocam, um cede naquele caso, e nenhum deixa de existir por isso.

**Robert Alexy.** O princípio é um mandado de otimização: manda realizar algo na maior medida que as circunstâncias permitirem. No choque, busca-se dizer em que **condições** um prevalece sobre o outro. Essa condição, uma vez escrita, passa a funcionar como uma regra.

**Humberto Ávila, no Brasil.** Ele recusa parte dos dois. Regras também podem ceder diante de razões fortes, e portanto o tudo ou nada não serve para separá-las dos princípios. A diferença está no que cada norma descreve. A regra descreve um **comportamento**. O princípio aponta um **estado de coisas** a alcançar, sem dizer de imediato que comportamento leva até ele [@alvarenga2018, p. 158-159]. Ávila acrescenta uma terceira espécie, os postulados, que orientam como aplicar as outras duas, como a proporcionalidade e a razoabilidade. A resenha discorda dele nesse ponto e acha a categoria dispensável [@alvarenga2018, p. 160-161].

Cada posição deixa uma ferramenta para a prefeitura.

| Autor | Pergunta que ele ensina a fazer | Em "Pedir uma vez" |
|---|---|---|
| Dworkin | O que pesa aqui, e o que cede sem morrer? | O princípio cede na alergia e continua valendo no endereço |
| Alexy | Em que condição um vence? Dá para escrever? | "Quando o dado muda depressa e o erro fere alguém, pergunta-se de novo" |
| Ávila | Que estado de coisas queremos, e que comportamentos são necessários para ele? | Queremos que ninguém repita informação; para isso, consultar, manter atualizado e deixar corrigir |

A pergunta de Ávila é a melhor para revisar uma lista de arquitetura. Pegue uma frase como "dados são compartilhados" e tente descrever o estado de coisas e os comportamentos. Se só sair o estado, falta a implicação. Se só sair o comportamento, você escreveu uma regra e a chamou de princípio.

O empréstimo tem limite. No direito, o princípio vem de uma ordem com autoridade pública, recurso e dever de justificar. Na empresa, vem de um comitê que pode mudá-lo na quinta-feira. A palavra é a mesma, e a força não é.

## "Pedir uma vez" já é lei no Brasil
A prefeitura da aula é inventada, e o princípio dela tem versão jurídica. Vale ler, porque mostra um princípio, uma diretriz e uma regra tratando da mesma ideia.

| Texto | O que diz, com palavras nossas | Que degrau é |
|---|---|---|
| Lei 14.129, de 2021, art. 3º, XII | As exigências devem ser apresentadas de imediato e de uma só vez | Princípio e diretriz |
| Lei 14.129, de 2021, art. 3º, XIII | Não se exige prova de fato já comprovado por documento ou informação válida | Princípio e diretriz |
| Lei 14.129, de 2021, art. 24 | Entre os deveres de quem presta o serviço: eliminar exigências desnecessárias, inclusive pela interoperabilidade | Dever |
| Decreto 9.094, de 2017, art. 2º | O órgão federal que precisa de documento existente em base oficial deve buscá-lo lá e não pode exigi-lo da pessoa, salvo lei em contrário | Regra, com exceção escrita |

As duas primeiras linhas e a terceira estão na lei do Governo Digital [@lei14129], e a última, no decreto que simplificou o atendimento federal, com a redação de 2020 [@decreto9094]. O decreto vale para o Poder Executivo federal. Uma prefeitura precisa conferir a que normas está sujeita com quem cuida da área jurídica.

O tribunal de contas federal lembra que a Estônia segue a mesma ideia, com o nome de regra do "apenas uma vez" [@tcu2021, p. 6]. A parte *Veja acontecer* conta quanto custou, no Brasil, sair da frase e chegar ao serviço.

# imagine
## O que a sapateira ensina e o que ela esconde
A regra do sapato acerta no essencial. Ela tem um motivo que qualquer visita entende, custa alguma coisa a quem mora na casa e recusa algo de verdade.

Ela esconde três dificuldades.

- **Quem compra a sapateira mora na casa.** Nas organizações, quem escreve o princípio costuma ser um grupo, e quem compra a sapateira, outro. A equipe da poda paga a ligação com o cadastro, e o ganho aparece no balcão da matrícula. A aula [aula:ea] mostra por que isso gera resistência.
- **A visita vê a regra sendo cumprida.** Há sapatos na porta. Um princípio de arquitetura fica em um documento, e é possível descumpri-lo por anos sem que ninguém perceba.
- **A casa tem uma regra.** Uma organização tem dez, e um dia duas delas se chocam. O que acontece quando a visita usa um calçado ortopédico que não pode tirar? O motivo ajuda: a preocupação era a sujeira no chão, e uma capa resolve. Quem conhece só o enunciado barra a visita. Quem conhece o motivo acha a capa.

Esse último ponto é a melhor razão para escrever o motivo. Ele serve para convencer, e serve mais ainda para decidir os casos que o enunciado não previu.

# preveja
## A clareza parece maior para quem escreveu
Antes de publicar uma lista, quem escreveu costuma prever que todos vão entendê-la do mesmo jeito. A evidência aponta para o outro lado.

Em uma pesquisa com profissionais nos Países Baixos, 20,8% de quem **criava** a arquitetura dizia que princípios e outras prescrições se prestavam, sempre ou com frequência, a várias interpretações. Entre quem precisava **usá-los**, eram 39,8% [@foorthuis2012, p. 142]. A diferença foi estatisticamente significativa.

Existe um teste mais direto, feito no instituto de estatística do mesmo país. Dois pesquisadores que conheciam a organização avaliaram, cada um sozinho, se um projeto real seguia nove princípios. Conversaram antes para combinar o sentido de cada um. De 21 notas comparáveis, só 3 coincidiram, menos do que se esperaria por sorteio. Em 6 delas, um deu "passou" e o outro, "falhou" [@foorthuis2012, p. 105]. Eram duas pessoas que trabalhavam ali e estudavam o assunto, com os mesmos papéis na mesa.

## Quatro previsões para desconfiar
**"Se todos concordaram na reunião, o princípio está bom."** Concordância total costuma ser sinal de que a frase não tira nada de ninguém. Pergunte quem vai trabalhar mais por causa dela.

**"Mais princípios dão mais controle."** Especialistas ouvidos por Haki e Legner defendem o contrário: poucos, para que possam ser cobrados e acompanhados [@haki2021, p. 1349]. É opinião de 26 pessoas experientes, e não medida de efeito. Não encontramos, nesta busca, estudo que diga qual é o número certo.

**"O princípio decide."** Ele estreita as opções. Quem decide continua sendo uma pessoa, e a parte *Linha a linha* mostra que até um grupo que concorda com o princípio pode chegar a respostas que se contradizem.

**"As pessoas vão descumprir por má vontade."** A mesma tese reuniu 134 publicações sobre conformidade. Parte dessa literatura explica o descumprimento por cálculo de custo e benefício. Outra parte o explica por normas confusas, numerosas demais ou difíceis de achar e por falta de capacidade para cumpri-las [@foorthuis2012, p. 165-166]. Antes de fiscalizar, vale perguntar qual das duas histórias está acontecendo.

::: exemplo O teste da frase contrária
Escreva o oposto do princípio e pergunte se uma organização séria poderia adotá-lo. O oposto de "Pedir uma vez" é "Pedir sempre, para garantir que o dado está atual". Um hospital pode preferir isso para alergias. Logo, a frase decide alguma coisa. O oposto de "Priorizar a qualidade" é "Não ligar para a qualidade". Ninguém assinaria. O teste é uma ferramenta desta aula, sem estudo que o valide. Ele pega o vazio e deixa passar outros defeitos, como a falta de motivo.
:::

# rodar
## Um princípio pode ser testado antes de ser publicado
A definição da parte *A ideia* diz que um bom princípio leva pessoas diferentes à mesma resposta com frequência. Dá para medir. Duas pessoas avaliam as mesmas propostas, sozinhas, e comparam as respostas.

Contar as coincidências não chega. Se as duas dizem "segue" quase sempre, vão coincidir muito por acaso. O **kappa de Cohen**, proposto em 1960 [@cohen1960], desconta essa parte. Sendo $p_o$ a proporção de respostas iguais e $p_e$ a proporção esperada por acaso:

$$ \kappa = \frac{p_o - p_e}{1 - p_e} $$

O valor 1 é concordância total. Perto de 0 é o que o sorteio daria. Abaixo de 0, as pessoas discordam mais do que o acaso.

O exemplo usa 20 propostas fictícias da prefeitura, avaliadas por Lia e Caio. Primeiro eles usam "Tratar bem o cidadão". Depois usam "Pedir uma vez", com a implicação e um exemplo ao lado.

| | "Tratar bem o cidadão" | "Pedir uma vez" |
|---|---|---|
| Os dois dizem "segue" | 9 | 11 |
| Lia diz "segue", Caio diz "rever" | 5 | 1 |
| Lia diz "rever", Caio diz "segue" | 3 | 1 |
| Os dois dizem "rever" | 3 | 7 |
| **Respostas iguais** | 12 de 20, 60% | 18 de 20, 90% |
| **Esperado por acaso** | 54% | 52% |
| **Kappa** | 0,13 | 0,79 |

Refaça a primeira coluna no papel. Lia disse "segue" em 14 das 20 propostas, 70%, e Caio, em 12, 60%. Se cada um respondesse sem olhar a proposta, os dois diriam "segue" em $0{,}7 \times 0{,}6 = 42\%$ dos casos e "rever" em $0{,}3 \times 0{,}4 = 12\%$. A soma, 54%, é o acaso. O kappa é $(0{,}60 - 0{,}54)/(1 - 0{,}54) = 0{,}06/0{,}46 \approx 0{,}13$. Na segunda coluna, cada um disse "segue" em 12. O acaso é $0{,}36 + 0{,}16 = 52\%$, e o kappa, $0{,}38/0{,}48 \approx 0{,}79$.

Com a frase vaga, eles concordam em 12 de 20 e o kappa é 0,13. Parece mais da metade, e é quase só sorte. Com a frase trabalhada, concordam em 18 de 20, e o kappa vai a 0,79.

Os números são inventados. O salto, porém, tem um paralelo real. No instituto de estatística dos Países Baixos, a primeira avaliação de um projeto por duas pessoas deu kappa de −0,086, igual ao acaso para fins estatísticos. A equipe então escreveu definições operacionais: o que conta como cumprir, o que conta como descumprir, em que documento olhar. Um segundo projeto foi avaliado, e o kappa foi a 0,520, com 14 notas iguais e nenhuma divergência extrema [@foorthuis2012, p. 105-106].

```svg alt="Escala de concordância de 0 a 1. A primeira avaliação fica um pouco abaixo de zero, em menos 0,086; a segunda, em 0,520, dentro da faixa moderada" legenda="A linha tracejada é o que o acaso daria. A primeira avaliação ficou ali. Depois das definições operacionais, o ponto entrou na faixa moderada e não chegou à substancial."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><rect x="185" y="40" width="59" height="138" fill="#1b2f4a"/><rect x="247" y="40" width="59" height="138" fill="#173a30"/><text x="239.35" y="32" font-size="15" fill="#6aaeff" text-anchor="end">moderada</text><text x="251.75" y="32" font-size="15" fill="#34d399" text-anchor="start">substancial</text><path d="M20 178H376" stroke="#a9b7c6" stroke-width="2"/><path d="M58 40V186" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 4"/><path d="M368 172V186" stroke="#a9b7c6" stroke-width="2"/><text x="58" y="204" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="58" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">acaso</text><text x="368" y="204" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="368" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">total</text><circle cx="31.3" cy="78" r="8" fill="#fb8b8b"/><text x="68" y="74" font-size="17" fill="#fb8b8b" text-anchor="start" font-weight="700">−0,086</text><text x="68" y="94" font-size="15" fill="#e6edf3" text-anchor="start">1ª avaliação</text><circle cx="219.2" cy="134" r="8" fill="#facc15"/><text x="205.20000000000002" y="130" font-size="17" fill="#facc15" text-anchor="end" font-weight="700">0,520</text><text x="205.20000000000002" y="150" font-size="15" fill="#e6edf3" text-anchor="end">2ª avaliação</text></svg>
```

::: limite Dois projetos, duas pessoas
Foi um estudo pequeno. O segundo projeto era outro, as mesmas pessoas já tinham praticado, e não houve grupo de comparação. O próprio autor chama 0,520 de concordância moderada e diz que o julgamento humano não vai chegar a 1 [@foorthuis2012, p. 106-108]. Ele também avisa que definição demais faz mal, porque ninguém lê nem lembra de regras em excesso.
:::

## O resultado que contradiz o anterior
A história acima sugere uma lição: detalhe as definições e as pessoas passarão a concordar. Há um estudo que aponta para o lado oposto, em outra área, e ele precisa entrar na conta.

John e Valerie Braithwaite compararam a fiscalização de casas de repouso para pessoas idosas na Austrália e nos Estados Unidos. A Austrália usava 31 padrões amplos, do tipo "a dignidade das pessoas é respeitada pela equipe". Os Estados Unidos tinham passado de 500 padrões federais em 1986, e muitas equipes conferiam mais de mil, somados os estaduais [@braithwaite1995, p. 313, 320].

| Onde | O que foi comparado | Resultado |
|---|---|---|
| Austrália, 50 casas | Uma avaliadora independente e a equipe oficial, na mesma visita | Coeficiente de 0,93 para a nota total, antes de conversarem |
| Wisconsin, 20 casas | Equipe estadual e equipe federal, com cerca de um mês de intervalo | Acordo em 8% das 437 falhas apontadas |
| Tennessee, 21 casas | Duas equipes, com um dia de intervalo | 25% das falhas da primeira equipe também foram vistas pela segunda |

Os números estão nas páginas 312 a 318 do artigo [@braithwaite1995, p. 312-318]. Os padrões vagos produziram mais acordo, e os exatos, menos. O artigo chama isso de **paradoxo da confiabilidade**: detalhar uma parte da norma pode tornar o conjunto menos confiável.

A explicação está no número de regras, e não na precisão em si. Diante de mais de mil itens, cada equipe acaba conferindo os que conhece. Com um farmacêutico na equipe, aparecem falhas de farmácia. Itens inteiros são esquecidos. Com 31, a equipe consegue sentar, passar por todos, juntar o que cada pessoa viu e perceber que falta informação sobre um deles [@braithwaite1995, p. 320-321].

A autora e o autor são cuidadosos. As amostras são pequenas, os métodos dos países diferem, e eles escrevem que a hipótese pode estar errada. Lembram também que concordar não é acertar: uma vistoria rasa pode ser muito confiável e deixar passar erros de medicação que a americana encontrava [@braithwaite1995, p. 333-334].

Como juntar os dois estudos? Eles mexeram em coisas diferentes. No instituto de estatística havia nove princípios, e a equipe esclareceu o sentido de cada um. Nos Estados Unidos, o esclarecimento veio como **mais itens**. A leitura desta aula é a seguinte: detalhe o significado, segure a quantidade e preserve a conversa entre quem avalia. O que quebrou o acordo não foi a clareza. Foi a lista que ninguém mais conseguia percorrer.

## Quanta informação um princípio carrega
"Priorizar a qualidade" aprovou as três propostas. Existe uma forma de dizer, em número, que ele não ajudou. Se uma parte $p$ das propostas recebe "rever" e o resto recebe "segue", a surpresa média da resposta, medida em bits, é:

$$ H(p) = -\,p \log_2 p - (1-p)\log_2 (1-p) $$

Quando $p = 0$, a resposta já era conhecida antes da pergunta, e $H = 0$. O princípio não informou nada. No exemplo da primeira passada, "Pedir uma vez" mandou rever 2 de 3, o que dá 0,92 bit, perto do máximo de 1.

Isso não significa que um princípio deva recusar metade de tudo. Um princípio pode recusar pouco e valer muito, se as poucas recusas evitam desastres, ou se as equipes já o seguem ao preparar a proposta. A leitura útil é a de alarme: se em um ano ele nunca mudou uma proposta, nem na mesa nem antes dela, tire-o da lista ou reescreva-o.

## Três empresas, do enunciado ao efeito
O estudo de Haki e Legner acompanhou três empresas com mais de 5.000 pessoas e olhou o caminho inteiro: o princípio, o que ele obrigou a mudar e o que veio depois [@haki2021, p. 1351-1353].

| Empresa | O princípio | O que ele obrigou a fazer | O que a empresa relatou |
|---|---|---|---|
| A, com várias marcas | Reusar partes de sistemas entre marcas | Achar funções repetidas e montar um catálogo de módulos comuns | 294 módulos comuns; projetos de aplicativos 70% mais rápidos |
| B, mundial, com cerca de 150 chefias locais de tecnologia | Padronizar processos e dados | Um sistema mundial, dados mestres únicos e um processo de aprovação | De 150 centros de dados para 4; cerca de 3 bilhões de dólares de economia em vários anos |
| C, com muitas aplicações repetidas | Reusar e integrar | Oito responsáveis por domínio, cada um com cerca de 30 aplicações, e uma plataforma comum | Projetos 40% mais rápidos e 50% mais baratos, em avaliação interna |

A coluna do meio conta a história. As empresas B e C queriam integração. A empresa B trocou tudo por um sistema central. A empresa C manteve as aplicações e pôs uma plataforma entre elas. O **mesmo princípio** levou a duas arquiteturas opostas, porque o ponto de partida era outro [@haki2021, p. 1351-1353]. Quem copia o enunciado de outra organização não copia a implicação, e é nela que está o trabalho.

O segundo achado é que nenhum princípio agiu sozinho. Padronizar só funcionou com um processo que cobrasse o padrão. Reusar pediu sistemas divididos em módulos. Integrar pediu dados consistentes [@haki2021, p. 1353, 1355]. Uma lista que traz "reusar" sem trazer "dividir em módulos" pede um efeito e esquece a condição dele.

Os números são das próprias empresas. A parte *Quebre de propósito* diz o que eles não provam.

## De uma frase a um serviço: o preço do "uma vez" no Brasil
O que acontece quando um país inteiro adota o princípio da nossa prefeitura? O governo federal brasileiro permite acompanhar o caminho em documentos públicos.

**A frase existia.** O decreto de 2017 e uma lei de 2018 já proibiam pedir ao cidadão documento que o próprio governo possui [@tcu2021, p. 5].

**O balcão continuava pedindo.** Na auditoria julgada em 2021, o tribunal de contas olhou o catálogo de 4.217 serviços do portal gov.br. A carteira de identidade era exigida em 1.350, e o CPF, em 1.160. A conclusão foi que, apesar das proibições, a exigência ainda era excessiva e recorrente [@tcu2021, p. 5].

**Faltava pagar a implicação.** O órgão central listou o que atrasava as ligações entre sistemas [@tcu2021, p. 20]. A coluna da direita é da aula.

| O que travava | Que parte do princípio estava faltando |
|---|---|
| A ligação era vista como melhoria e recebia prioridade baixa | Quem perde tempo quando ela não existe não estava na conversa |
| Faltava gente qualificada nos órgãos | A implicação não tinha pessoas nem dinheiro |
| Atrasos técnicos dos serviços empurravam as ligações | O princípio dependia de outra fila |
| A equipe central tinha pouca disponibilidade para apoiar | O apoio era parte da implicação |
| Havia dúvida jurídica sobre compartilhar | A exceção e o limite não estavam escritos com clareza |
| Os dados tinham baixa qualidade | A premissa "já sabemos" não era verdadeira |

**A peça comum foi construída.** O Conecta gov.br, lançado em 2020, liga quem precisa do dado a quem o guarda. Um decreto de 2019 dispensou os órgãos federais de assinar um acordo para cada troca [@conecta2026, p. 13]. Um estudo de caso de novembro de 2026 registra 3,5 bilhões de consultas desde o início e 731 serviços apoiados pela plataforma [@conecta2026, p. 13, 22].

**O benefício é estimado.** O mesmo estudo informa R\$ 18,52 bilhões de benefício econômico desde 2020. Ele próprio avisa que são ganhos potenciais, e não reduções registradas em orçamento [@conecta2026, p. 37]. O método lista tarefas repetidas que desaparecem, calcula o tempo e o multiplica pela renda ou pelo salário médio [@conecta2026, p. 38]. Perto de dois terços do total vêm de uma única consulta, a do CPF [@conecta2026, p. 39].

::: limite Quem mediu e o que ficou de fora
O estudo foi feito por uma consultoria, e abre com uma apresentação do próprio órgão que criou a plataforma. A calculadora de economia também é desse órgão. A conta supõe que cada consulta substituiu uma tarefa que alguém faria. Uma consulta repetida três vezes no mesmo pedido pode contar três vezes. Não encontramos avaliação independente que compare serviços ligados e não ligados.
:::

A lição para a prefeitura é direta. O enunciado custou uma tarde. O que mudou o balcão foram gente, dinheiro, uma peça comum, uma regra jurídica e alguém olhando se a exigência sumiu do formulário.

# linhas
## Cada parte tem um serviço a prestar
A estrutura de quatro partes é repetida em quase todo material sobre o tema. Raramente se explica o que cada parte faz quando a discussão esquenta.

| Parte | O serviço que presta | Como saber se está boa | Na prefeitura |
|---|---|---|---|
| Nome | Ser citado de memória na reunião | Alguém o usa sem ler | Pedir uma vez |
| Enunciado | Separar o que é aceito do que não é | Dá para escrever o contrário sem soar absurdo | A prefeitura não pede de novo o dado da pessoa que ela já guarda e usa para a mesma finalidade |
| Motivo | Resolver o caso que ninguém previu | Ele explica quando a regra deixa de fazer sentido | Cada cópia toma tempo da pessoa e envelhece |
| Implicação | Mostrar o preço antes do acordo | Tem nome de equipe, prazo e custo | Cada serviço se liga ao cadastro; oito dias por formulário, pagos pelo orçamento comum |

O enunciado da tabela é diferente do que abriu a aula. Ele ganhou "da pessoa" por causa da árvore e "para a mesma finalidade" por causa da lei. Um princípio bom é reescrito depois de encontrar casos reais.

Borgers e Harmsen acrescentam peças que as listas esquecem: a ação principal que o princípio pede, as **precondições** para que ele funcione, dados de controle, como autoria e versão, e critérios de qualidade do conjunto [@borgers2018, p. 615]. A precondição é a que mais falta. A de "Pedir uma vez" é: o cadastro acerta mais do que a pessoa erraria ao digitar. Se isso não for verdade, cumprir o princípio piora o serviço.

## O enunciado sempre erra para algum lado
Toda frase curta erra de duas maneiras. Ela alcança casos que não deveria, e deixa de fora casos que deveria pegar. A teoria das regras chama isso de incluir demais e incluir de menos, e Kaplow separa esse defeito da escolha entre decidir antes ou depois [@kaplow1992, p. 557]. O motivo é o que permite enxergar os dois.

| Caso na prefeitura | O que o enunciado manda | O que o motivo pede | Defeito |
|---|---|---|---|
| Endereço da árvore | Rever | Deixar pedir: a prefeitura não sabe | Inclui demais |
| Confirmar por telefone o endereço, a cada serviço | Nada: não é formulário | Rever: toma o tempo da pessoa do mesmo jeito | Inclui de menos |
| Alergia, antes da vacina | Rever, se já constar | Perguntar: o dado muda e o erro é grave | Inclui demais |
| Pedir foto de um documento que está no cadastro | Nada: a foto não é campo do cadastro | Rever: é a mesma informação em outra roupa | Inclui de menos |

Preencher uma tabela como essa, com quatro casos, leva vinte minutos e melhora o texto mais que uma hora de debate sobre palavras. As linhas "inclui demais" mostram as exceções que virão. As linhas "inclui de menos" mostram por onde as pessoas vão contornar o princípio, muitas vezes sem perceber. O segundo grupo costuma ser esquecido, porque ninguém pede exceção para fazer algo que o texto não proíbe.

Isso também explica por que alongar o enunciado não resolve. Cada palavra nova corrige um caso e cria outro. Chega um ponto em que é melhor deixar o enunciado curto, manter o motivo claro e listar os casos conhecidos ao lado.

## Quando vale escrever antes, e quando vale decidir no caso
O direito discute há muito tempo se é melhor fixar uma **regra** exata ou um **critério** aberto. Louis Kaplow organizou a discussão com uma distinção econômica: a regra recebe conteúdo antes de as pessoas agirem, e o critério, depois. "Não passe de 90 por hora" é regra. "Não corra demais" é critério. A regra custa mais para ser escrita. O critério custa mais a cada uso, porque alguém precisa interpretá-lo toda vez. Por isso, quanto mais frequente for a situação, mais a regra compensa [@kaplow1992, p. 557, 559-560, 577].

Dá para adaptar o raciocínio à arquitetura. A adaptação é da aula. Escrever e ensinar uma regra custa $F$. Decidir um caso com ela custa $c_r$, e sem ela, $c_s$. A regra não serve para uma parte $m$ dos casos. Decidir caso a caso também erra, em uma parte $\varepsilon$. Cada erro custa $h$. São $n$ casos.

::: teorema A partir de quantos casos a regra compensa
Seja $g = (c_s - c_r) - (m - \varepsilon)\,h$ o ganho por caso. Se $g > 0$, a regra custa menos que decidir caso a caso exatamente quando $n > F/g$. Se $g \le 0$, ela não compensa com nenhum número de casos.
:::

::: demonstracao
Com a regra, o custo total esperado é $F + n\,(c_r + m\,h)$. Sem ela, é $n\,(c_s + \varepsilon\,h)$. A regra custa menos quando $F < n\,(c_s + \varepsilon h - c_r - m h) = n\,g$. Se $g > 0$, dividir por $g$ dá $n > F/g$. Se $g \le 0$, o lado direito não é positivo, e $F$ é positivo, então a desigualdade nunca vale.
:::

```svg alt="Duas linhas de custo. Caso a caso começa em zero e sobe depressa; com a regra começa em 40 horas e sobe devagar. Cruzam-se em 10 casos" legenda="A linha cheia começa mais alta, porque escrever a regra custa 40 horas. Ela sobe mais devagar. Depois do ponto amarelo, em 10 casos, a regra sai mais barata."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><rect x="212" y="34" width="160" height="180" fill="#173a30"/><path d="M52 30V214H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M52 214.0L372 39.0" stroke="#fb8b8b" stroke-width="4" stroke-dasharray="9 5"/><path d="M52 164.0L372 89.0" stroke="#34d399" stroke-width="4"/><circle cx="212" cy="126.5" r="7" fill="#facc15"/><text x="52" y="233" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="212" y="233" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="372" y="233" font-size="15" fill="#a9b7c6" text-anchor="middle">20</text><text x="44" y="169.0" font-size="15" fill="#a9b7c6" text-anchor="end">40</text><text x="44" y="216.0" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="20" y="20" font-size="15" fill="#a9b7c6" text-anchor="start">horas somadas</text><text x="212" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">casos decididos</text><text x="285.6" y="66" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">caso a caso</text><text x="365.6" y="148.0" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">com a regra</text><text x="292" y="204" font-size="15" fill="#e6edf3" text-anchor="middle">a regra compensa</text></svg>
```

Com números inventados: escrever e ensinar custa 40 horas, o caso discutido do zero custa 6, e com a regra, 1. A regra falha em 10% dos casos, a discussão erra em 5%, e cada erro custa 20 horas. O ganho por caso é $5 - 0{,}05 \times 20 = 4$ horas, e a regra compensa a partir do décimo primeiro caso. A prefeitura decide formulários toda semana, então vale. Para uma decisão que aparece uma vez a cada dois anos, um princípio curto e uma conversa saem mais baratos que uma regra detalhada.

A mesma conta diz quando uma regra deve morrer. O ganho por caso chega a zero quando $m = \varepsilon + (c_s - c_r)/h$, que aqui dá 0,30. Se mais de 30% dos casos pedem exceção justa, a regra custa mais do que ajuda, mesmo já escrita. Muito antes disso, exceções **parecidas** entre si já indicam que o texto está errado. É o caso da poda.

## Poucas regras simples podem vencer um manual completo
A psicologia e a estratégia chegaram, por caminhos próprios, a uma defesa das regras curtas.

Gigerenzer e Gaissmaier revisaram pesquisas sobre **heurísticas**, estratégias que ignoram parte da informação de propósito. O resumo da revisão relata que, em alguns ambientes, ignorar informação leva a julgamentos mais certeiros do que pesar e somar tudo. O exemplo dado é o de situações pouco previsíveis e com poucos casos para aprender [@gigerenzer2011]. A palavra que importa é "alguns". A mesma revisão trata como questão a investigar em que ambiente cada heurística funciona.

Na estratégia, Bingham e Eisenhardt estudaram o que as empresas aprendem quando repetem um processo, como entrar em um país novo. Aprendem regras simples, em uma ordem: primeiro as que dizem como agir, e depois as mais sofisticadas. Com o tempo, o conjunto fica pequeno de propósito e mais estratégico [@bingham2011]. Lemos o resumo desses dois trabalhos.

Quanta estrutura é a certa? Davis, Eisenhardt e Bingham construíram uma simulação de organizações que precisam aproveitar oportunidades com mais ou menos regras. Dois resultados interessam [@davis2009, p. 413].

- **O erro não é simétrico.** Em geral, é melhor errar para o lado de estrutura demais do que de menos. No modelo, faltar regra custa mais do que sobrar.
- **Quanto menos previsível o ambiente, menor a quantidade ideal de estrutura**, e mais estreita a faixa que funciona. No ambiente calmo, muita lista serve. No turbulento, poucas quantidades de regra dão certo, e é preciso cuidar delas o tempo todo.

É um modelo de computador, com premissas próprias. Ele ajuda a fazer uma pergunta que quase nunca aparece na revisão de princípios: "o quanto o nosso ambiente é previsível?". Os formulários da prefeitura são previsíveis, e podem ter regras. O atendimento em uma enchente não é, e precisa de dois ou três princípios que qualquer pessoa lembre com água no joelho.

## Conferir é fazer quatro perguntas, e não uma
"O projeto segue o princípio?" parece uma pergunta só. Foorthuis e colegas mostraram que são quatro, e que confundi-las explica parte das brigas [@foorthuis2012, p. 101-103].

| Verificação | A pergunta | A poda da prefeitura |
|---|---|---|
| Correção | O princípio foi aplicado com o sentido que tinha? | Pedir o endereço da árvore não é pedir o da pessoa |
| Justificação | Fazia sentido aplicá-lo, ou deixar de aplicá-lo, aqui? | A exceção se justifica: a prefeitura não sabe onde está a árvore |
| Consistência | Os princípios que andam juntos foram aplicados juntos, sem contradição? | Quem consulta o cadastro também respeita a finalidade |
| Completude | Todos os obrigatórios foram olhados? | Faltou conferir a guarda da foto |

A segunda pergunta traz a ideia mais útil. Ela se aplica também a quem **cumpriu** o princípio. Seguir uma regra onde ela não faz sentido é um defeito, e o estudo o chama de conformidade cega [@foorthuis2012, p. 101-102]. Uma revisão que só procura descumprimento nunca vai encontrá-lo.

## Do princípio à evidência, sem perder o caminho
Um princípio não se verifica sozinho. Entre ele e a prova existem dois degraus, e cada um pode trair o anterior.

| Degrau | Na prefeitura | Onde costuma se perder |
|---|---|---|
| Princípio | Não pedir de novo o que já se sabe | |
| Regra derivada | Formulário não pode ter campo presente no cadastro, salvo exceção registrada | A regra compara nomes de campo, e não sentidos: "endereço" da árvore e da pessoa ficam iguais |
| Verificação | Um programa compara a lista de campos com a do cadastro a cada formulário publicado | O programa vê o formulário digital e ignora o de papel |
| Evidência | Relatório mensal: campos repetidos, exceções abertas, exceções vencidas | O relatório vira meta, e alguém renomeia o campo para passar |

A verificação automática é barata e cobre muito. Ela responde só à pergunta da completude e a uma parte da correção. As outras duas pedem conversa. Guarde a ligação entre os degraus: quando a regra derivada incomodar, a equipe precisa conseguir voltar ao motivo e perguntar se a regra ainda o serve. A aula [aula:normacodigo] trata da divisão entre controle automático e julgamento.

## A exceção é um dado, e o texto pode já trazê-la
Um princípio sem exceção prevista produz dois comportamentos: descumprimento escondido ou obediência que faz mal. O decreto federal mostra um desenho melhor. Quando o órgão não consegue obter o documento na base oficial, a comprovação pode ser feita por declaração escrita e assinada pela própria pessoa, que responde se ela for falsa [@decreto9094, art. 3º, parágrafo único]. A falha do sistema não volta para o balcão. A saída está escrita, é barata para quem é atendido e tem uma consequência para quem abusa.

Vale separar três tipos de exceção, porque cada um pede uma resposta.

- **De tempo.** O sistema do alvará ainda não consulta o cadastro. Recebe data, responsável e plano.
- **De sentido.** O endereço da poda é outra coisa. Não deveria ser exceção: o enunciado precisa mudar.
- **De conflito.** A assistência social não compartilha a situação da família. Outro princípio, ou a lei, vence ali. Precisa de fronteira escrita.

Quantas exceções são muitas? Escreva, junto com o princípio, a parte dos casos em que você **espera** exceção. Depois dá para calcular quando o observado foge do esperado. A tabela supõe 10% de exceções esperadas e mostra o número que o acaso produziria em menos de 5% das vezes.

| Casos | Exceções que pedem conversa | Chance por acaso | Com uma exceção a menos |
|---|---|---|---|
| 8 | 3 ou mais | 3,8% | 18,7% |
| 20 | 5 ou mais | 4,3% | 13,3% |
| 40 | 8 ou mais | 4,2% | 10,0% |

Para 8 casos, a conta cabe no papel. A chance de nenhuma exceção é $0{,}9^8 \approx 43{,}0\%$. A de exatamente uma é $8 \times 0{,}1 \times 0{,}9^7 \approx 38{,}3\%$. A de exatamente duas é $28 \times 0{,}1^2 \times 0{,}9^6 \approx 14{,}9\%$. Somadas, dão 96,2%. Sobram 3,8% para três ou mais. Para 20 e 40 casos, uma planilha com a distribuição binomial faz o mesmo.

Em 8 formulários, 3 exceções já pedem uma conversa. Em 40, são 8. A conta supõe que os casos são independentes, o que raramente é exato: três exceções da mesma secretaria no mesmo mês podem ter uma causa só. Use o número como campainha, e nunca como sentença. A leitura do **motivo** das exceções vale mais que a contagem.

## Fazer valer sem virar polícia
Um princípio normativo precisa de alguém que cuide dele. Isso costuma ser entendido como fiscalizar. A revisão de Foorthuis, com 134 publicações, identificou 45 táticas e as organizou em quatro focos [@foorthuis2012, p. 153, 167-168]. Os exemplos da prefeitura são nossos.

| Foco | A ideia | Na prefeitura |
|---|---|---|
| Incentivo | Quem segue ganha algo | O orçamento comum paga a ligação com o cadastro |
| Punição | Quem não segue perde algo | O formulário repetido não é publicado |
| Avaliação | Alguém olha, e o resultado aparece | Relatório mensal de campos repetidos |
| Apoio | Quem quer seguir consegue | A equipe de integração ajuda a ligar o formulário; há um modelo pronto |

As duas primeiras linhas supõem que as pessoas calculam custo e benefício. A última supõe que elas querem cumprir e não conseguem. A terceira serve às duas [@foorthuis2012, p. 167]. Antes de escolher, descubra o que está acontecendo. Punir quem não tem gente para fazer a ligação só produz um campo renomeado.

Na pesquisa holandesa, 83,5% das pessoas disseram que incentivos ou sanções financeiras nunca ou quase nunca eram usados para estimular a conformidade [@foorthuis2012, p. 135]. A organização pede que o projeto pague pelo benefício de todos e não ajuda a pagar. A aula [aula:ea] faz essa conta.

## Dois secretários citam a mesma frase
Na mesma manhã, Lia recebe duas mensagens sobre "Pedir uma vez".

**Anselmo, da Fazenda:** "Temos 1.200 famílias com direito a isenção do imposto da casa que não pedem, porque o formulário exige comprovante de renda. A Assistência Social já tem essa renda. O princípio diz que a prefeitura não pede de novo o que já guarda. Peço que você confirme, por escrito, que eles estão descumprindo."

**Dalva, da Assistência Social:** "A Fazenda quer a renda das famílias que atendemos. O princípio diz *para a mesma finalidade*. Elas contaram quanto ganham para receber um auxílio, e não para o fisco. Peço que você confirme, por escrito, que o pedido fere o princípio."

A frase é a mesma, e as duas leituras cabem nela. Os números são inventados. Repare no que os dois pedem: nenhum quer uma conversa. Cada um quer que quem escreveu a frase declare o outro em falta.

### O que está em jogo para cada um
Anselmo pode terminar o ano com mil famílias pagando um imposto que não devem, e isso o incomoda de verdade. Dalva levou anos para convencer pessoas com medo do Estado a dizerem quanto ganham. Se uma delas achar que a informação foi parar no fisco, as outras param de falar. Os dois defendem as mesmas famílias.

Lia não é uma árbitra qualquer. Foi ela quem escreveu "para a mesma finalidade". E a Fazenda paga metade da equipe que liga os sistemas. Se der razão a Anselmo, dirão que foi o orçamento. Se der razão a Dalva, dirão que protege o próprio texto.

### Quem treina lê com menos torcida?
Dan Kahan e colegas puseram problemas de interpretação de lei diante de 253 juízas e juízes, 217 profissionais da advocacia, 284 estudantes de direito e 800 pessoas do público dos Estados Unidos. Em temas polêmicos, os juízes estavam tão divididos por valores quanto o público. Ao interpretar a lei, porém, só as respostas do público seguiram os valores de cada um. As de juízes e da advocacia, não. As de estudantes seguiram, só um pouco menos que as do público [@kahan2016].

O resultado dá esperança: o ofício de ler regras parece proteger contra a torcida. Também põe limites. Os casos eram fictícios, a proteção valeu para raciocínio jurídico e não para outros assuntos, e lemos só o resumo. Uma juíza não depende da verba de uma das partes. Lia depende. A experiência com princípios não a autoriza a se achar neutra. O que ela pode fazer é tornar a leitura dela conferível.

### A resposta que não declara vencedor
Lia responde aos dois na mesma mensagem, com quatro partes:

1. **O que a frase decide.** A prefeitura não deve pedir o comprovante a quem já o entregou para o mesmo fim.
2. **O que ela não decide.** Se conceder isenção é "o mesmo fim" que conceder auxílio. "Eu escrevi essas palavras e não pensei neste caso."
3. **Quem decide.** O jurídico diz se a lei permite. Se permitir, as três áreas que assinaram o princípio escolhem a leitura, e ela passa a constar ao lado do enunciado.
4. **Uma saída para testar.** A Assistência pergunta à família, no próximo atendimento: "quer que a gente envie a sua faixa de renda para a isenção?". Vai a faixa, e não o valor.

Há uma alternativa defensável: Lia dar o parecer sozinha, no mesmo dia. É rápido, e as famílias talvez recebam antes. O preço é virar tribunal. Dali em diante, cada secretaria traria uma briga em busca de sentença, e o princípio pertenceria a quem o interpreta.

**O preço da escolha feita.** A saída só alcança quem voltar ao atendimento, e uma parte das 1.200 pagará mais um ano. Anselmo sai sem a carta que queria. Dalva terá de fazer uma pergunta a mais em um balcão cheio. E Lia admitiu, por escrito, que o texto dela tem um buraco.

::: exercicio Escreva a leitura do outro
Escolha um princípio da sua organização que duas áreas usam uma contra a outra. Escreva a leitura de cada uma, em até três frases, de modo que **a própria área** assine embaixo. Depois escreva o que a frase não decide e quem deveria decidir.
:::

::: solucao
Com "Comprar antes de construir": a área de compras lê "todo pedido novo começa por uma busca no mercado, porque manter sistema próprio custa por anos". A área de produto lê "compramos o que é igual em qualquer empresa, e o cálculo de frete é o que nos distingue". A frase não decide o que conta como "igual". Quem responde pelo resultado da empresa decide, com um caso de cada lado.

**Correção, de 0 a 5.** Cada leitura seria aceita por quem a defende (2, uma por lado). Nenhuma usa "eles só querem" (1). Diz o que o texto não resolve (1). Nomeia quem decide, e não é quem escreveu a resposta (1).
:::

**Um degrau acima.** Uma principal desconfia de princípio citado contra uma pessoa: ele deixou de orientar escolhas e virou arma. O remédio dela é uma lista curta de leituras já decididas, guardada junto do texto. Quem dirige pode olhar mais longe. O prefeito assinou o princípio na mesma cerimônia em que deu a Anselmo uma meta de isenções e a Dalva uma meta de famílias acompanhadas, e nunca juntou as duas. Os secretários brigam pela frase porque é o único papel que os dois assinaram. Uma meta comum, "famílias com direito que recebem os dois benefícios", tiraria deles o motivo de procurar uma árbitra.

## Quando dois princípios puxam para lados opostos
A prefeitura tem "Pedir uma vez" e "Guardar o mínimo". A vacina em casa revela o choque. Para nunca mais perguntar sobre alergias, a prefeitura teria de guardar um dado de saúde de toda a cidade. Há quatro formas conhecidas de tratar o conflito.

1. **Ordem fixa.** Um princípio sempre vence. É previsível e barata, e falha quando o de cima ganha por muito pouco e o de baixo perde demais.
2. **Peso no caso.** Compara-se quanto cada um é atingido. É mais justa e mais lenta, e a resposta depende de quem pesa.
3. **Fronteira escrita.** O texto diz onde cada um manda: "dado de saúde só fica guardado no serviço de saúde". Resolve o choque que já apareceu e não o próximo.
4. **Outra opção.** Procura-se um desenho que atenda aos dois. A equipe de vacinação pergunta sobre alergia na hora, porque é um dado que muda, e consulta o resto.

A quarta deveria ser a primeira tentativa. Um conflito entre princípios muitas vezes é sinal de que só há duas opções na mesa.

O conflito não é defeito de uma lista mal escrita. A lista pública de uma universidade americana reconhece por escrito que o princípio de compartilhar dados vai se chocar continuamente com o de protegê-los, e diz que nenhum dos dois pode anular o outro [@northwestern]. Marosin, van Zee e Ghanavati relatam ter encontrado princípios conflitantes na prática e propõem representá-los em um modelo de metas, em que um programa avisa quando dois deles empurram a mesma meta em sentidos contrários [@marosin2016].

Duas orientações ajudam a escrever o conjunto. Declare os conflitos que você já conhece, com a fronteira. E limite o tamanho: com 4 princípios há 6 pares que podem se chocar, e com 20 há 190. Ninguém confere 190 pares.

## O grupo pode concordar com tudo e se contradizer
Agora o resultado mais surpreendente da aula. Suponha que a prefeitura só reaproveite um dado quando duas condições forem verdadeiras: **já temos o dado** e **a finalidade é a mesma**. Três pessoas votam sobre o endereço para um novo serviço.

```svg alt="Tabela de votos. Ana: sim, sim, sim. Bento: sim, não, não. Clara: não, sim, não. Maioria: sim, sim, não" legenda="Leia cada linha: a resposta de cada pessoa é coerente. Agora leia a última: a maioria aceita as duas condições e recusa a conclusão."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="146" y="24" font-size="15" fill="#d3dde8" text-anchor="middle">já temos</text><text x="146" y="43" font-size="15" fill="#d3dde8" text-anchor="middle">o dado?</text><text x="242" y="24" font-size="15" fill="#d3dde8" text-anchor="middle">mesma</text><text x="242" y="43" font-size="15" fill="#d3dde8" text-anchor="middle">finalidade?</text><text x="338" y="24" font-size="15" fill="#d3dde8" text-anchor="middle">reapro-</text><text x="338" y="43" font-size="15" fill="#d3dde8" text-anchor="middle">veitar?</text><text x="12" y="82" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Ana</text><rect x="104" y="56" width="84" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="146" y="82" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">sim</text><rect x="200" y="56" width="84" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="242" y="82" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">sim</text><rect x="296" y="56" width="84" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="338" y="82" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">sim</text><text x="12" y="130" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Bento</text><rect x="104" y="104" width="84" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="146" y="130" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">sim</text><rect x="200" y="104" width="84" height="40" rx="8" fill="#3a1a20" stroke="#fb8b8b" stroke-width="2"/><text x="242" y="130" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">não</text><rect x="296" y="104" width="84" height="40" rx="8" fill="#3a1a20" stroke="#fb8b8b" stroke-width="2"/><text x="338" y="130" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">não</text><text x="12" y="178" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Clara</text><rect x="104" y="152" width="84" height="40" rx="8" fill="#3a1a20" stroke="#fb8b8b" stroke-width="2"/><text x="146" y="178" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">não</text><rect x="200" y="152" width="84" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="242" y="178" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">sim</text><rect x="296" y="152" width="84" height="40" rx="8" fill="#3a1a20" stroke="#fb8b8b" stroke-width="2"/><text x="338" y="178" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">não</text><text x="12" y="238" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">Maioria</text><rect x="104" y="212" width="84" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="4"/><text x="146" y="238" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">sim</text><rect x="200" y="212" width="84" height="40" rx="8" fill="#173a30" stroke="#34d399" stroke-width="4"/><text x="242" y="238" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">sim</text><rect x="296" y="212" width="84" height="40" rx="8" fill="#3a1a20" stroke="#fb8b8b" stroke-width="4"/><text x="338" y="238" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">não</text><path d="M12 206H384" stroke="#facc15" stroke-width="2"/></svg>
```

A maioria diz que o dado existe. A maioria diz que a finalidade é a mesma. E a maioria diz que não se deve reaproveitar. Cada pessoa foi coerente. O grupo, não: ele aceita as duas condições e recusa a conclusão que elas obrigam.

Na teoria do direito o fenômeno é conhecido como **paradoxo doutrinal**, observado em tribunais com vários juízes. List e Pettit mostraram que ele não vem de um azar da votação por maioria [@list2002, p. 92-93, 97-99].

::: teorema List e Pettit, em palavras
Considere um grupo que julga ao menos duas proposições e a conjunção delas. Nenhum procedimento de votação consegue, ao mesmo tempo: aceitar qualquer combinação de opiniões individuais coerentes; tratar todas as pessoas igualmente; decidir cada questão olhando só os votos sobre ela, pelo mesmo critério em todas; e garantir sempre um resultado coletivo completo e coerente [@list2002].
:::

::: demonstracao
Mostramos aqui o caso da maioria com três pessoas, que é o da figura. O teorema geral está no artigo. Ana aceita as duas condições, e portanto a conclusão. Bento aceita só a primeira. Clara aceita só a segunda. Cada conjunto é coerente. A primeira condição tem os votos de Ana e Bento, e a segunda, os de Ana e Clara: ambas passam por 2 a 1. A conclusão só tem o voto de Ana e perde por 1 a 2. O grupo aceita as duas condições e rejeita a conjunção delas, o que é incoerente. Logo, a maioria questão a questão falha neste caso.
:::

A consequência prática é que o comitê precisa escolher **antes** o que será votado. Se votar as condições, a decisão sai delas, e o motivo registrado é verdadeiro. Se votar a conclusão, a decisão reflete a vontade da maioria, e não existe um motivo que a maioria sustente. Para um grupo que promete justificar suas decisões por princípios, votar as condições é mais fiel à promessa. O preço é aceitar, às vezes, uma conclusão que a maioria recusaria.

Um sinal de que isso aconteceu: a ata diz "aprovado" e, na hora de escrever o motivo, ninguém concorda com a redação.

## O limite que nenhum princípio interno remove
"Pedir uma vez" tem um risco embutido. Lido depressa, vira "se já temos, podemos usar". O Supremo Tribunal Federal tratou desse ponto em 2022, ao julgar o decreto federal de compartilhamento de dados. O tribunal manteve o decreto com uma leitura obrigatória: compartilhar dado pessoal entre órgãos exige propósito legítimo, específico e explícito, compatibilidade com a finalidade informada e limite ao mínimo necessário, além das demais garantias da lei de proteção de dados e de publicidade sobre o que é compartilhado [@stf2022].

Em termos de arquitetura, há uma hierarquia. A lei fica acima do princípio, e o princípio da casa só opera dentro do que ela permite. Escreva isso na lista, para que ninguém use "Pedir uma vez" como autorização. As quatro perguntas para cada campo estão em [aula:lgpd]. O texto daqui não substitui a orientação de quem cuida da área jurídica.

# quebre
## O que falta provar
Princípios são recomendados em quase todo método de arquitetura. A prova de que eles melhoram o resultado é bem menor que a confiança com que são recomendados. Borgers e Harmsen, que passaram anos no assunto, escreveram em 2018 e repetiram em 2019 que falta evidência empírica do efeito dos princípios de arquitetura [@borgers2018, p. 607; @borgers2019, p. 534].

O estudo mais completo que lemos, de Haki e Legner, merece ser lido com os seus limites à vista.

| O que o estudo oferece | O que ele permite concluir | O que não permite |
|---|---|---|
| 26 especialistas, com 10 anos de experiência em média, recrutados em conferência e em grupos profissionais [@haki2021, p. 1342] | O que quem pratica considera útil | Que é útil: 25 dos 26 já usavam princípios |
| Três empresas grandes, com 12 entrevistas [@haki2021, p. 1343] | Como um princípio vira mudança, passo a passo | Com que frequência isso acontece |
| Empresa B com cerca de 3 bilhões de dólares de economia, depois de vários anos [@haki2021, p. 1351] | Que o caso é grande | Que o princípio causou: houve também um sistema mundial novo e um contrato de 200 milhões |

As empresas foram escolhidas **porque** tinham história longa com princípios. É um bom critério para entender o mecanismo, e um critério ruim para saber se ele costuma funcionar. Quem adotou princípios e desistiu não aparece.

O próprio estudo oferece uma leitura mais cuidadosa, que vale guardar. O princípio é o **meio**. A implicação é o **caminho**. O motivo é o **fim** esperado [@haki2021, p. 1350]. Se a implicação não acontece, o princípio não chega ao fim, por melhor que seja o enunciado.

## Um catálogo público, lido com lupa
A universidade Northwestern, nos Estados Unidos, publica os princípios de arquitetura da sua área de sistemas administrativos. É um gesto de transparência, e por isso dá para aprender com ele. A leitura crítica é desta aula, e muitos catálogos têm os mesmos problemas, porque usam frases que circulam entre organizações.

| O que a página diz, em resumo [@northwestern] | O que o teste mostra |
|---|---|
| Aplicações são fáceis de usar | O contrário não teria defensores. Não separa propostas |
| Decisões buscam o benefício máximo para a organização inteira | Só decide se alguém disser como medir. Duas áreas podem invocá-lo uma contra a outra |
| Aplicações não dependem de uma tecnologia específica | Tem contrário sério: aproveitar tudo que um fornecedor oferece. Recusa algo e tem preço |
| Um conflito com o princípio se resolve mudando a iniciativa | Não admite exceção |
| Padrões serão seguidos, salvo razão forte de negócio, com processo para exceções | Admite exceção |

As duas últimas linhas vêm da mesma página. A primeira diz que a iniciativa cede sempre. A segunda prevê exceção. Quem lê não sabe qual vale. O descuido é comum quando princípios são reunidos aos poucos, e só a verificação de consistência o encontra.

## Quando o princípio chega tarde ou vago
A dissertação de van Boekel examinou os princípios de uma empresa neerlandesa de serviços financeiros, a Stater, e o projeto que deveria segui-los. Os textos não traziam impacto, motivação nem conflitos. O trabalho relata que as versões detalhadas não estavam prontas quando um grande projeto começou, que sobrou espaço para interpretação e que a falta de orientação concreta levou a equipe de integração a refazer trabalho, com atraso e custo [@boekel2009, p. 87-89].

O autor do trabalho é prudente. Diz que é difícil saber quanto do problema uma redação melhor teria evitado. Fica uma ordem de trabalho: princípio detalhado depois do contrato vira cobrança, e não orientação.

Outro achado incomoda quem trabalha na área. No caso estudado por Kotusev, Kurnia e Dilnutt, os princípios eram usados quase só entre profissionais de arquitetura, e não faziam ponte com o negócio [@kotusev2023, p. 7]. É um caso só. Ainda assim, vale a pergunta: na sua organização, alguém de fora da tecnologia já citou um princípio?

## O mesmo princípio em casas diferentes
Uma lista que funcionou em uma organização pode não funcionar em outra, e a diferença nem sempre está no texto. Stephan Aier estudou com dados de questionário como os princípios são fundamentados, administrados e apoiados por orientação. O resumo do trabalho informa que todas as relações entre esses mecanismos e o efeito dos princípios foram moderadas de modo significativo pela **cultura da organização** [@aier2012]. Moderar quer dizer mudar a força da relação: a mesma prática ajuda mais em um lugar que em outro. Não tivemos acesso ao texto completo, e por isso não descrevemos a direção de cada efeito.

Há uma versão prática dessa ideia. Imagine o princípio "Pedir uma vez" em dois lugares.

- **Onde as pessoas cumprem o que está escrito.** O risco é a conformidade cega. A poda passaria a usar o endereço da pessoa, porque "não se pode pedir de novo". Esse lugar precisa de permissão explícita para perguntar "faz sentido aqui?".
- **Onde as pessoas confiam em quem conhecem.** O risco é o acordo de corredor. A exceção existe, todos sabem, e ninguém a registrou. Esse lugar precisa que registrar custe dois minutos e não traga punição.

Os dois retratos são da aula, e nenhum deles descreve um país ou um tipo de gente. A mesma organização pode ter os dois em andares diferentes. A pergunta que serve antes de copiar uma lista é: "o que as pessoas daqui fazem quando uma regra atrapalha?".

## As armadilhas de governar por princípios
A regulação financeira viveu um experimento parecido. Nos anos 2000, o regulador britânico passou a preferir princípios a regras detalhadas. Julia Black estudou essa virada e descreveu sete paradoxos [@black2008, p. 3-5]. Cinco deles aparecem em qualquer comitê de arquitetura. A coluna da direita é a nossa tradução.

| O paradoxo | Na arquitetura |
|---|---|
| Princípios são gerais, e com o tempo recebem interpretações muito específicas | A ata do comitê vira o regulamento verdadeiro, e só os mais antigos o conhecem |
| Dão liberdade, e a incerteza torna as pessoas conservadoras | A equipe copia o último projeto aprovado, mesmo quando ele não serve |
| Dão flexibilidade a quem fiscaliza, que também fica conservador | O comitê evita decidir e pede mais um documento |
| Deixam espaço para o controle interno, e o sobrecarregam | Quem mais precisa de orientação é a equipe com menos gente para interpretar |
| Ajudam a criar confiança, e só funcionam se ela já existe | Onde há medo, todos pedem regra exata, para se proteger |

A conclusão de Black não é voltar às regras. Ela observa que muitos desses problemas aparecem também com regras detalhadas. O que os reduz é a relação entre quem escreve e quem aplica [@black2008].

::: debate Princípios flexíveis ou regras exatas?
Kaplow daria uma resposta de custo: depende de quantas vezes o caso se repete [@kaplow1992]. Black daria uma resposta de relação: depende de haver confiança para interpretar junto [@black2008]. Foorthuis e colegas dariam uma resposta de medida: depende de duas pessoas chegarem ao mesmo julgamento, e isso melhora com definições operacionais até certo ponto [@foorthuis2012, p. 107-108].

As três se combinam em uma sequência. Comece com o princípio e exemplos. Observe os casos. Quando um tipo de caso se repetir, transforme-o em regra, ligada ao princípio que a originou. Guarde o princípio para o que é raro e novo.
:::

## A medicina adotou quatro princípios, e a crítica serve para nós
Nenhuma área usa princípios em decisões tão graves quanto a medicina. O ponto de partida público é o Relatório Belmont, dos Estados Unidos, que trata da pesquisa com pessoas. Ele cita entre as injustiças do passado o estudo de Tuskegee, em que homens negros e pobres da zona rural tiveram negado um tratamento eficaz para que a pesquisa da sífilis não fosse interrompida [@belmont]. O relatório explica por que não bastaria uma lista de regras: elas não cobrem situações complexas, às vezes se chocam e são difíceis de interpretar. Propõe três princípios amplos: respeito pelas pessoas, beneficência e justiça.

Beauchamp e Childress difundiram uma versão com quatro para toda a ética biomédica: autonomia, não maleficência, beneficência e justiça. Ela é ensinada em cursos de saúde no mundo inteiro. Três críticas a ela valem para qualquer lista de arquitetura.

**Os princípios podem ser só títulos de capítulo.** Clouser e Gert, que chamaram essa prática de principialismo para criticá-la, dizem que eles não guiam a ação. Seriam nomes para conjuntos de assuntos a considerar, sem relação sistemática entre si, e os conflitos ficariam sem solução porque não há uma teoria comum por baixo [@clouser1990]. Uma lista de arquitetura com "segurança", "agilidade" e "custo" sofre do mesmo mal.

**As pessoas os valorizam e não os usam.** Um estudo de 2012 mediu a preferência de participantes entre os quatro princípios e depois apresentou dilemas. Em média, preferiam não causar dano. Essa preferência não se relacionou com o que julgavam certo em cada caso [@page2012]. Foram cenários escritos, e não atendimento real.

**O consenso por trás deles pode não existir.** Christen, Ineichen e Tanner pediram a 317 estudantes e profissionais da medicina que avaliassem o quanto 14 valores eram morais. Os ligados aos quatro princípios receberam notas mais baixas que outros em várias dimensões, o que contraria a ideia de que expressam uma moral compartilhada por todos [@christen2014]. A sugestão do estudo é bonita: eles funcionariam como **pontes** entre considerações morais e práticas.

Os três trabalhos foram lidos pelo resumo. Juntos, sugerem um teste de uso: pegue dez decisões do último ano e pergunte se alguém conseguiria reconstruí-las a partir dos princípios. Se não der, a lista é um índice de assuntos. Um índice é útil para não esquecer nada, e engana quando é apresentado como critério.

## Um princípio que envelheceu em público
A internet tem princípios de arquitetura escritos, e o documento que os reuniu em 1996 começa por um aviso raro: alguns que pareciam intocáveis já tinham sido abandonados, e outros, sagrados naquele momento, também seriam. O da mudança constante talvez seja o único a sobreviver [@rfc1958, seção 1].

O caso mais instrutivo é o princípio da robustez, que orientou protocolos por décadas: seja conservador no que envia e liberal no que aceita. Ele tinha um motivo claro. As especificações eram imperfeitas, e era mais importante pôr a rede para funcionar do que aperfeiçoar o texto. Muita gente atribui a ele parte do sucesso da internet.

Em 2023, o conselho de arquitetura da internet publicou uma revisão. Aceitar em silêncio o que chega errado, diz o documento, deixou de ser considerado a melhor prática em todos os cenários [@rfc9413, seção 2]. O estrago é lento. Um programa envia algo fora do padrão, e os outros toleram. O defeito se espalha, vira o padrão de fato, e quem chega depois precisa imitar o defeito para conversar com os demais [@rfc9413, seção 4]. O princípio que ajudou a rede a nascer passou a dificultar a sua manutenção.

Repare no que mudou. O enunciado era o mesmo. O **motivo** tinha uma premissa escondida, a de que não era possível atualizar os programas já instalados. Quando atualizar ficou viável, o motivo perdeu parte da força. O documento é cuidadoso: onde os programas não podem ser atualizados, a orientação nova não se aplica [@rfc9413, seção 3].

Três sinais de envelhecimento saem dessa história:

1. **A premissa do motivo deixou de ser verdadeira.** Só dá para perceber se ela estiver escrita. É para isso que serve o campo da precondição.
2. **Cumprir o princípio cria trabalho para quem chega depois**, enquanto quem o escreveu não sente nada.
3. **As pessoas o citam para encerrar a conversa**, e ninguém lembra o problema que ele resolvia.

A revisão levou décadas e foi feita à vista de todos, por um grupo que tinha legitimidade para isso. Uma organização precisa responder antes à pergunta: quem pode mudar um princípio aqui?

| Quem | Pode | Por quê |
|---|---|---|
| Qualquer pessoa que o aplica | Pedir revisão, com um caso | É quem primeiro percebe que ele envelheceu |
| Quem é afetado e não o aplica | Ser ouvido antes da mudança | Costuma pagar pela implicação |
| O grupo que cuida da lista | Propor texto novo e testar | Tem a visão do conjunto e dos conflitos |
| Quem responde pela organização | Aprovar, com data e motivo | A mudança tira liberdade de alguém |
| Ninguém | Alterar em silêncio | Decisões antigas citam o texto antigo |

A tabela é proposta da aula. A última linha é a mais descumprida: guarde as versões, para que se saiba qual valia no dia de cada decisão.

## O dano de uma regra sem princípio por cima
O caso mais grave que encontramos aconteceu nos Países Baixos, e vale ser lido por quem gosta de regras exatas.

O país pagava um auxílio para creche em adiantamentos e conferia depois. A lei dizia que, se houvesse valor a devolver, a pessoa devia o total a recuperar. A administração tributária leu isso como tudo ou nada: sem a prova de uma parte dos gastos, a família devolvia o auxílio do **ano inteiro**, mesmo de boa-fé. Houve casos de cerca de 30 mil euros por ano, com vários anos somados, por diferenças muito menores [@veneza2021, p. 4-5].

A Comissão de Veneza, órgão consultivo do Conselho da Europa, examinou o caso a pedido do parlamento neerlandês. O relatório registra que a aplicação não era atenuada por nenhum teste de proporcionalidade nem por uma cláusula para casos de dureza excessiva, e que o risco tinha sido apontado quando a lei foi feita [@veneza2021, p. 5]. A seleção de quem investigar usava um modelo de risco automático, que tinha a cidadania entre os indicadores. A autoridade de proteção de dados concluiu que houve uso discriminatório [@veneza2021, p. 4, 6].

Entre 25 e 35 mil pessoas foram classificadas como tendo agido com má-fé ou negligência grave. Em 94% desses casos, a classificação não se justificava [@veneza2021, p. 6]. Em outubro de 2019, o tribunal administrativo mais alto mudou a sua leitura **da mesma lei** e passou a aplicar princípios gerais de boa administração e a proporcionalidade. Em janeiro de 2021, o governo caiu [@veneza2021, p. 6].

O texto da lei era o mesmo na véspera e no dia seguinte à decisão de 2019. O que mudou foi haver, por cima da regra, um princípio capaz de perguntar se o resultado fazia sentido. A comissão parlamentar escreveu que os princípios que deveriam proteger as pessoas foram afastados com argumentos durante anos [@veneza2021, p. 7].

Para quem desenha sistemas, sobram três perguntas a fazer antes de automatizar uma regra. O que acontece com alguém que errou pouco e de boa-fé? Quem, com nome e autoridade, pode dizer que o resultado é absurdo? Quantas pessoas precisam reclamar para que alguém olhe a regra, e não a pessoa? O relatório adverte que não investigou relações de causa entre fatos isolados. O sistema não criou a regra. Ele permitiu aplicá-la a muita gente, depressa e sem conversa.

## Quem paga pelo princípio dos outros
"Pedir uma vez" parece bom para todo mundo. Olhe de novo, a partir de quem fica de fora.

- **Um erro se espalha.** Se o endereço está errado no cadastro, ele agora está errado na escola, no posto de saúde e na poda. Antes, cada balcão corrigia o seu. O princípio precisa de um caminho visível para a pessoa corrigir o dado uma vez, e ver a correção chegar a todos.
- **Quem não está no cadastro some.** Pessoas sem endereço fixo, recém-chegadas ou que evitam o Estado por medo podem ser recusadas por um sistema que "já deveria saber". A lei do Governo Digital mantém o atendimento presencial entre os seus princípios, conforme o público e o serviço [@lei14129, art. 3º, XVI].
- **O dado muda de mãos sem aviso.** A comodidade de não preencher tem outro lado: a pessoa não percebe que a informação circulou.
- **O poder se desloca.** Quem controla o cadastro passa a decidir o que é um endereço válido, um nome válido, uma família. Isso é uma escolha sobre pessoas, tomada em uma reunião técnica.

Uma lista de princípios escrita só por quem não paga o preço tende a chamar de "implicação" o que, para outra pessoa, é uma perda. Convide quem atende no balcão e quem é atendido antes de fechar o texto.

# agora
## Um roteiro para escrever quatro princípios que funcionam
1. **Junte 15 decisões reais** do último ano que geraram discussão. Sem elas, a lista sai de catálogos.
2. **Procure a preferência que se repete.** O que teria encurtado três dessas discussões?
3. **Escreva o enunciado e o contrário dele.** Se o contrário for absurdo, recomece.
4. **Escreva o motivo a partir de quem sente o problema**, e não de quem escreve a regra.
5. **Escreva a implicação com nome, prazo e custo**, e pergunte a cada nome se aceita.
6. **Declare a precondição e a fronteira** com a lei e com os outros princípios.
7. **Teste.** Duas pessoas que não participaram avaliam as 15 decisões, sozinhas. Calcule o kappa e converse sobre as divergências.
8. **Acrescente dois exemplos**, um que segue e um que é revisto.
9. **Marque a revisão** e o que a antecipa: exceções parecidas, precondição que deixou de valer, um ano sem mudar nenhuma proposta.

O passo 7 é o que quase ninguém faz e o que tem a melhor evidência entre todos eles, embora pequena [@foorthuis2012, p. 105-107].

Quando não escrever princípios: se a organização ainda não consegue cumprir nenhum, comece por uma única decisão conjunta. Se a decisão é única e não vai se repetir, registre a decisão.

## Um princípio preenchido
| Campo | Texto |
|---|---|
| Nome | Pedir uma vez |
| Enunciado | A prefeitura não pede de novo o dado da própria pessoa que ela já guarda e usa para a mesma finalidade |
| Motivo | Cada pedido repetido toma tempo e cria uma cópia que envelhece |
| Implicação | Cada serviço consulta o cadastro. A equipe de integração, de Rute, liga dois formulários por mês. O orçamento comum paga |
| Precondição | O cadastro acerta ao menos 95 de cada 100 endereços, medido por amostra a cada trimestre |
| Fronteira | Não autoriza uso novo do dado. Dado de saúde fica no serviço de saúde |
| Segue | Matrícula mostra o endereço e pergunta "continua correto?" |
| É revisto | Festa junina pede CPF, que o serviço não usa |
| Exceção | Pedida por escrito, com motivo, responsável e data para acabar |
| Revisão | Junho de 2027, ou na terceira exceção parecida |

Os valores são fictícios. O exemplo da matrícula traz um detalhe importante: mostrar e perguntar é diferente de pedir de novo, e mantém a pessoa no controle do dado.

## O que o princípio poupa nos registros
Sem princípios escritos, cada registro de decisão rediscute os mesmos fundamentos. Por isso, na prática da autora, eles vêm antes dos registros. Veja outro princípio da prefeitura, com um campo que as listas costumam esquecer, o do que fica mais caro:

| Campo | Texto |
|---|---|
| Nome | Teste sem gente de verdade |
| Enunciado | Dado pessoal não entra em ambiente de teste sem proteção |
| Motivo | No teste, mais pessoas têm acesso e menos gente vigia |
| Implicação | A equipe de integração mantém um cadastro de pessoas inventadas, e todo serviço testa com ele |
| Fica mais caro | Achar o defeito que só aparece com dado real; o cadastro inventado leva três semanas para ficar pronto |

No semestre, a matrícula, a vacina e a poda precisaram de um ambiente de teste. Sem o princípio, seriam três registros discutindo risco e acesso do zero, talvez com três respostas. Com ele, a vacina e a poda escrevem uma linha: "segue Teste sem gente de verdade". Só a matrícula tem o que discutir. Ela precisa de endereços com os erros de digitação da vida real para testar a ligação com o cadastro, e pede uma exceção: endereços sem nome, responsável e data para apagar.

O registro fica curto onde a escolha já foi feita e longo onde ainda há escolha. Como escrevê-lo é assunto de [aula:adr].

### Por que o princípio é o nível 5
O curso separa as decisões em cinco níveis, pelo alcance. É um **modelo original de Sophie Pyxis**, autora do curso, publicado no projeto [adr_hub](https://github.com/sophie-pyxis/adr_hub), e a tabela está em [aula:adr]. O último nível tem o nome desta aula: **princípio**. Três motivos o põem ali, e "ser importante" não é um deles.

**Quem muda junto.** A regra de teste da poda mudaria um serviço. "Teste sem gente de verdade" muda todos, inclusive os que ainda não existem.

**Quanto custa voltar.** Um registro errado se substitui. Um princípio errado já foi citado. Se a prefeitura desistir deste em dois anos, alguém reabre cada registro que escreveu "segue" e parou de discutir ali. O que ele poupa na ida, cobra na volta.

**Quem paga.** O custo cai em gente que não estava na reunião. Por isso três áreas assinam, e cada uma responde por um campo da ficha:

| Quem assina | Campo pelo qual responde | Na prefeitura |
|---|---|---|
| Arquitetura | Implicação: dá para cumprir? | A equipe de integração cria e mantém as pessoas inventadas |
| Negócio | Fica mais caro: aceitamos pagar? | As secretarias aceitam esperar três semanas pelo cadastro inventado |
| Jurídico | Enunciado: a lei pede isto, ou mais? | Diz o que conta como proteção quando houver exceção |

A assinatura do negócio tem um motivo a mais. No caso de Kotusev e colegas, os princípios circulavam quase só entre profissionais de arquitetura [@kotusev2023, p. 7]. Quem assina o custo tem razão para lembrar da frase. É uma aposta desta aula, sem estudo que a teste.

O nível também diz o que um registro menor **não** pode fazer. A matrícula pede uma exceção, com prazo. Ela não escreve, no próprio registro, que o princípio caiu. No projeto publicado, o programa recusa que um registro de nível menor substitua um de nível maior. Quem quer mudar a frase traz o caso, e a conversa volta às três assinaturas. Sem ninguém pedir, volta uma vez por ano.

Tudo isso custa tempo, e o nível 5 deve ter poucos moradores. "Relatório da poda sai em duas páginas" pode ser uma boa regra, escrita em tom solene. Ela muda um time, e é nível 1.

::: exercicio Conserte as frases
Diga que tipo de defeito cada frase tem e reescreva-a como princípio, regra ou objetivo: (a) "Dados são um ativo estratégico"; (b) "Usar o serviço de mensagens da marca Z"; (c) "Reduzir incidentes em 30%"; (d) "O comitê se reúne às terças"; (e) "Preferir comprar a construir".
:::

::: solucao
**(a)** Valor sem escolha. Uma versão que decide: "Todo dado compartilhado tem uma pessoa que responde por ele, e dado sem responsável não é compartilhado". Agora há recusa.

**(b)** Produto disfarçado. Procure o motivo: "Serviços se comunicam por mensagens quando quem envia não precisa da resposta na hora". A marca vai para uma lista de padrões.

**(c)** Objetivo legítimo. Não vire princípio. Falta o prazo e a definição de incidente.

**(d)** Combinado de trabalho. Vai para a agenda.

**(e)** É quase um princípio, porque o contrário é defensável. Falta dizer quando: "Compramos o que é igual em qualquer prefeitura e construímos o que só existe aqui". Falta também o motivo e a implicação, como o custo de sair do fornecedor.
:::

::: exercicio Calcule e interprete
Duas pessoas avaliaram 50 propostas com o mesmo princípio. As duas disseram "segue" em 40. As duas disseram "rever" em 1. Nas outras 9, discordaram: em 5 só a primeira disse "segue", e em 4 só a segunda. (1) Calcule a proporção de respostas iguais e o kappa. (2) O princípio está claro? (3) O que você faria depois?
:::

::: solucao
**(1)** Respostas iguais: $41/50 = 0{,}82$. A primeira disse "segue" em 45, e a segunda, em 44. Por acaso, esperam-se $0{,}90 \times 0{,}88 + 0{,}10 \times 0{,}12 = 0{,}804$. O kappa é $(0{,}82 - 0{,}804)/(1 - 0{,}804) \approx 0{,}08$.

**(2)** 82% de respostas iguais parece ótimo, e o kappa diz que é quase só acaso. Há um cuidado: quando quase tudo recebe a mesma resposta, o kappa fica baixo mesmo com boa concordância. O que se sabe com segurança é que, quando uma das pessoas quis rever algo, a outra concordou em 1 de 10 vezes. Para as recusas, que são a razão de existir do princípio, ele não está claro.

**(3)** Ler as 9 divergências, procurar o que cada pessoa entendeu, escrever a definição que faltou e repetir com outras propostas, escolhidas para incluir mais casos difíceis.
:::

::: exercicio A regra deve viver?
Uma equipe segue há dois anos a regra "todo serviço novo passa por revisão de segurança completa". Em 60 serviços, 24 pediram exceção, e em 21 delas a revisão posterior concordou que a exceção era justa. Decidir caso a caso leva 8 horas; com a regra, 2. Cada erro custa 25 horas. Decidindo caso a caso, a equipe erraria em 5%. A regra já está escrita. (1) Vale mantê-la? (2) Que dado você pediria antes de responder à diretoria?
:::

::: solucao
**(1)** A regra não serviu em $21/60 = 35\%$ dos casos. O ganho por caso é $(8 - 2) - (0{,}35 - 0{,}05) \times 25 = 6 - 7{,}5 = -1{,}5$ hora. Como está, custa mais do que ajuda, e o custo de escrevê-la já passou e não conta. O limite seria $0{,}05 + 6/25 = 29\%$.

**(2)** O que as 21 exceções têm em comum. Se 18 delas são serviços sem dado pessoal e sem acesso externo, a regra não deve morrer. Ela deve ganhar uma fronteira: "revisão completa para serviço com dado pessoal ou acesso externo". Sobrariam 3 exceções em 42 casos, ou 7%, e o ganho voltaria a ser positivo. Peça também o que o modelo esconde: erro de segurança pode custar muito mais que 25 horas, e uma média apaga o acidente raro e grave. Com um único caso muito caro, a conta muda de lado.
:::

::: exercicio Vote de dois jeitos
Um comitê de cinco pessoas decide se um sistema será trocado. A política diz: troca-se se, e somente se, ele **está inseguro** e **não tem conserto barato**. Duas pessoas acham as duas coisas verdadeiras. Uma acha só que está inseguro. Duas acham só que não tem conserto barato. (1) O que sai se votarem as condições? (2) E se votarem a troca? (3) O que escrever na ata?
:::

::: solucao
**(1)** Inseguro: 3 de 5. Sem conserto barato: 4 de 5. As duas passam, e a política manda trocar.

**(2)** Só duas pessoas acham que as duas condições valem. A troca perde por 2 a 3.

**(3)** Primeiro, que a regra de votação foi escolhida antes. Depois, o placar das duas condições e a contradição. O mais produtivo é não esconder: o grupo discorda sobre um fato que pode ser verificado. Um teste de segurança e dois orçamentos de conserto resolvem mais que uma terceira votação.
:::

::: exercicio O princípio envelheceu?
Uma cooperativa tem desde 2015 o princípio "Todo relatório sai do banco central de dados". O motivo escrito: "as unidades não têm conexão estável". Hoje todas têm. O princípio gera 9 pedidos de exceção por mês, quase todos de unidades que querem o próprio relatório no mesmo dia, e o banco central demora três dias. A área que cuida do banco diz que, sem o princípio, cada unidade publicará um número diferente. (1) Que sinais de envelhecimento aparecem? (2) O princípio deve cair? (3) Escreva uma versão nova, com motivo e precondição.
:::

::: solucao
**(1)** A premissa do motivo deixou de valer. As exceções são parecidas entre si. Quem defende o princípio usa hoje um motivo diferente do que está escrito.

**(2)** O motivo antigo caiu, e apareceu outro, que é bom: evitar números que se contradizem. Manter o texto com o motivo novo escondido é a pior saída, porque ninguém consegue contestá-lo. Derrubar tudo joga fora uma proteção real. A resposta boa separa as duas coisas: o que precisa ser comum é a **definição** do número, e não o lugar de onde o relatório sai.

**(3)** Uma versão possível: "Cada indicador tem uma definição única, publicada, e todo relatório a usa. Motivo: duas unidades com contas diferentes tomam decisões incompatíveis. Precondição: as definições ficam disponíveis para as unidades no mesmo dia. Implicação: a área do banco deixa de produzir relatórios e passa a manter definições e conferir amostras." Repare quem perde: a área do banco perde uma função e ganha outra. Se isso não for dito, ela resistirá, e com razão.
:::

::: exercicio Questão de qualificação: catorze princípios e uma crise
A Universidade do Vale Claro é fictícia. Há três anos ela aprovou 14 princípios de arquitetura. A reitoria pergunta se deve mantê-los. Você recebe estes dados.

- Das 210 propostas avaliadas, 9 mudaram por causa de um princípio. Em 7 delas, o princípio foi o mesmo: "Um cadastro único de pessoas".
- Uma pesquisa interna diz que 78% conhecem os princípios. Responderam 60 pessoas, de 2.400, e 41 trabalham na área de tecnologia.
- Duas pessoas avaliaram 30 propostas em separado. O kappa foi 0,15 para o conjunto e 0,66 para "Um cadastro único de pessoas".
- O setor de assistência estudantil mantém uma lista própria, em descumprimento. Alega que o cadastro único expõe quem recebe auxílio.
- A chefia de tecnologia diz que os princípios economizaram R\$ 2 milhões. A conta multiplica as 210 propostas por uma economia média que ela mesma estimou.
- Dois princípios dizem "Preferir soluções prontas" e "Manter o domínio do conhecimento".

Em até duas páginas, recomende o que fazer com a lista. Trate da evidência, do setor em descumprimento e do conflito entre os dois princípios. Diga o que você mediria no próximo ano.
:::

::: solucao
Há respostas defensáveis em direções diferentes.

**A. Reduzir a poucos princípios e reescrevê-los.** Mantém "Um cadastro único de pessoas", com fronteira nova, e mais dois ou três que nasçam das 210 propostas. É a resposta mais comum entre as boas.

**B. Suspender a lista e trabalhar por decisões registradas.** Defensável se o argumento for que 13 princípios quase não mudaram nada em três anos. Precisa explicar o que acontece com o cadastro único.

**C. Manter e operacionalizar.** Defensável se a pessoa notar que 9 mudanças em 210 podem esconder propostas que já chegaram ajustadas. Precisa propor como verificar isso, por exemplo com rascunhos ou entrevistas.

**Sobre a evidência.** Os 78% vêm de 2,5% das pessoas, com a tecnologia muito acima do seu peso, e "conhecer" não é "usar". O kappa de 0,15 mostra que a avaliação do conjunto é quase sorteio. Isso enfraquece também o número de 9 mudanças, porque as recusas dependeram de quem avaliou. Os R\$ 2 milhões não têm base: a economia média é suposta, e a conta credita economia até às 201 propostas em que nada mudou.

**Sobre a assistência estudantil.** Uma resposta fraca manda cumprir. Uma boa percebe que o setor está invocando a finalidade do dado, que a lei protege, e que o cadastro único pode guardar a identidade sem guardar o auxílio. O descumprimento é informação: o princípio está sem fronteira. A justificação, e não só a correção, precisa ser examinada.

**Sobre o conflito.** "Solução pronta" e "domínio do conhecimento" são os dois lados de uma escolha que muda por assunto. Uma saída é uma frase que diga quando cada um manda. Uma resposta excelente aponta que listar os dois sem fronteira permite justificar qualquer decisão, e que isso ajuda a explicar o kappa baixo.

| Critério | Peso |
|---|---|
| Recomendação clara e reversível, com o que se perde | 25% |
| Crítica da origem de cada número | 30% |
| Tratamento do setor em descumprimento | 20% |
| Solução do conflito com fronteira ou nova opção | 15% |
| Medida para o próximo ano que poderia dar errado | 10% |
:::

## Um projeto de pesquisa viável
**Pergunta.** Acrescentar dois exemplos a um princípio aumenta a concordância entre pessoas que o aplicam?

**Desenho.** Escolha seis princípios de uma organização e 24 propostas reais, sem nomes. Reúna ao menos 40 participantes. Sorteie quem recebe os princípios com exemplos e quem os recebe sem. Todos avaliam as mesmas propostas, sozinhos.

**Medida.** Concordância dentro de cada grupo, com uma versão do kappa para mais de duas pessoas, e tempo gasto por proposta. Registre a hipótese e a análise antes de olhar os dados.

**Ameaças à validade.** Os exemplos podem ensinar a responder à prova sem ensinar o princípio; por isso, inclua propostas bem diferentes dos exemplos. Concordar não é acertar: um painel com pessoas de várias áreas precisa dizer qual seria a boa resposta. Participantes de uma só organização limitam o alcance.

**Por que vale a pena.** O resultado conhecido vem de dois avaliadores [@foorthuis2012]. Um experimento modesto já seria um avanço.

# lembrar
## O que está bem apoiado e o que não está
| Afirmação | Apoio hoje |
|---|---|
| Regras compensam mais quanto mais o caso se repete | Argumento econômico, com condições claras [@kaplow1992] |
| Um grupo pode aceitar os motivos e recusar a conclusão | Demonstrado [@list2002] |
| Quem usa os princípios os vê mais ambíguos do que quem os cria | Medido em uma pesquisa, em um país [@foorthuis2012, p. 142] |
| Definições operacionais aproximam os avaliadores | Observado em dois projetos, com duas pessoas [@foorthuis2012, p. 105-106] |
| Mais itens na lista podem reduzir o acordo entre avaliadores | Observado em casas de repouso de dois países, com amostras pequenas [@braithwaite1995] |
| Princípios se completam e funcionam em conjunto | Observado em três empresas escolhidas [@haki2021, p. 1355] |
| Ter princípios melhora o resultado da organização | Falta evidência, segundo quem estuda o tema [@borgers2019, p. 534] |

## Perguntas em aberto e como investigá-las
::: aberto O efeito sobre as decisões
**Pergunta:** decisões tomadas com princípios são melhores, ou só mais rápidas e mais parecidas entre si? **Método:** acompanhar unidades que adotam a lista em datas diferentes. **Dado:** tempo de decisão, retrabalho e reversões em 12 meses. **Ameaça:** a lista costuma chegar junto com uma nova chefia, que muda tudo ao mesmo tempo. **O que mudaria a conclusão:** decisões mais uniformes e tão revertidas quanto antes indicariam que os princípios produzem uniformidade, e não qualidade.
:::

::: aberto A vida de um princípio
Haki e Legner sugerem comparar os princípios de arquitetura com normas gerais de qualidade de sistemas e admitem que o conjunto deles não é completo [@haki2021, p. 1356]. Falta também saber quanto um princípio dura. **Pergunta:** o que faz um princípio ser retirado, e quem o retira? **Método:** arqueologia de documentos, comparando versões de listas públicas ao longo dos anos. **Dado:** arquivos de páginas de universidades e governos. **Ameaça:** listas esquecidas parecem duráveis.
:::

::: aberto Princípios lidos por máquinas
Marosin e colegas mostraram que dá para representar princípios em um modelo formal e avisar sobre conflitos [@marosin2016]. Com modelos de linguagem, surge outra possibilidade: pedir que o programa avalie a proposta contra a lista. **Pergunta:** o programa concorda com as pessoas mais do que elas concordam entre si? **Método:** repetir o teste de kappa com o programa como terceiro avaliador. **Ameaça:** se as pessoas passarem a copiar a resposta do programa, a concordância sobe e o julgamento desaparece. A aula [aula:normacodigo] discute o que deve continuar com pessoas.
:::

::: aberto Quem participa da escrita
**Pergunta:** princípios escritos com quem é afetado são mais cumpridos, ou mudam de conteúdo? **Método:** comparar duas listas para o mesmo assunto, uma feita pela equipe técnica e outra por um grupo misto, e pedir a terceiros que avaliem o que cada uma protege. **Ameaça:** participação de fachada, em que o texto já estava pronto. Não encontramos, nesta busca, estudo que faça essa comparação em arquitetura corporativa.
:::

## O que levar daqui
Um princípio é uma decisão tomada uma vez para orientar muitas. O motivo resolve o caso imprevisto. A implicação mostra quem paga. A precondição avisa quando parar. O teste com duas pessoas mostra se a frase quer dizer a mesma coisa para quem não a escreveu.

Se restar energia para uma única mudança na sua lista, escolha o princípio mais citado, peça a duas pessoas que o apliquem às últimas dez propostas e leia, junto com elas, as respostas diferentes. A conversa costuma valer mais que o número.

Na próxima aula, [aula:capacidade], a pergunta muda. Os princípios dizem como escolher. As capacidades mostram sobre o que vale a pena escolher.
