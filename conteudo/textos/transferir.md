# ideia
## "Funcionaria aqui?" é uma pergunta sobre o destino, e não sobre a origem
Na primeira passada, Lúcia aprendeu a separar três listas. O que falta agora é saber **por que** uma coisa merece ir para a primeira lista, para a segunda ou para a terceira. "Porque eu acho" não resiste à segunda pergunta de Omar.

Quem estuda políticas públicas tem um par de frases curtas para o problema. Uma pesquisa bem feita mostra que algo *funcionou aqui*. A decisão pede outra coisa: saber se *vai funcionar lá*. Tessa Bold e colegas abrem com essa diferença o estudo que fizeram no Quênia, e atribuem as duas frases à filósofa Nancy Cartwright e a Jeremy Hardie [@bold2013, p. 2]. A primeira frase pode ser verdadeira, medida e honesta, e não dizer quase nada sobre a segunda.

Repare no que isso faz com uma entrevista. Lúcia chega preparada para provar que o sistema da cooperativa ia bem. Traz números, datas, o nome do que fez. Omar não duvida de nada disso. A dúvida dele começa onde a prova dela termina.

::: definicao Transferir uma afirmação, nesta aula
Uma transferência tem quatro partes. A **afirmação** ("conferir os totais toda noite acha erros antes do cliente"). A **origem**, onde ela foi observada (uma máquina, dois mil clientes). O **destino**, onde se quer usá-la (cem máquinas, duzentos mil clientes). E a **licença**: o motivo para crer que a diferença entre origem e destino não estraga a afirmação. Sem licença, há esperança, e não transferência.
:::

A palavra "licença" vem de Judea Pearl e Elias Bareinboim, que trataram a questão com matemática. Eles notaram um hábito da literatura sobre generalização: ela lista *ameaças*, ou seja, tudo o que pode dar errado quando um resultado muda de lugar, e raramente escreve as *condições* em que a mudança é permitida. A explicação deles para o hábito é humana. Citar ameaças faz a pessoa parecer prudente. Declarar uma suposição abre o flanco para a crítica [@pearl2014, p. 2].

Isso descreve muita entrevista. A resposta "depende de muitos fatores" cita ameaças e soa madura. A resposta "a conferência de totais serve, desde que exista um momento do dia em que os números param de mudar; aqui existe?" declara uma licença. A segunda pode ser derrubada em dez segundos, e por isso vale mais.

## Três tradições estudaram a mesma passagem sem se falar muito
**A psicologia da aprendizagem** chama de *transferência* o uso, em uma situação nova, do que se aprendeu em outra. A discussão é longa e andou em círculos. Susan Barnett e Stephen Ceci, ao revisar um século dela, culparam a falta de definição: um estudo mudava o assunto do problema, outro mudava o lugar, outro o tempo, e todos diziam medir a mesma coisa. Eles propuseram nove dimensões ao longo das quais uma transferência pode ser próxima ou distante, e concluíram que um número único para "a transferência distante" não faz sentido [@barnett2002].

**A estatística e as ciências sociais** chamam de *validade externa* a possibilidade de estender um resultado a outras pessoas, lugares e versões do tratamento. Aqui quem viaja é o resultado, e não a pessoa.

**A engenharia física** chama de *semelhança* a condição para que um modelo reduzido, um barco de um metro em um tanque, diga algo verdadeiro sobre o navio. Edgar Buckingham deu em 1914 a forma geral do argumento, que você vai demonstrar na seção "Linha a linha": o modelo serve quando certas razões sem unidade são iguais nos dois tamanhos [@buckingham1914, p. 345-347].

| | Psicologia | Ciências sociais | Engenharia |
|---|---|---|---|
| O que viaja | O que a pessoa sabe | O efeito medido | A medida do modelo |
| O que costuma impedir | A pessoa não percebe que o caso é parecido | As pessoas, o lugar ou quem executa são outros | Uma razão importante mudou com o tamanho |
| Pergunta que ela ensina | "Reconheço este problema?" | "Quem é diferente lá?" | "O que ficou igual, dividido pelo quê?" |

Uma entrevista mistura as três. O que Lúcia sabe precisa ser reconhecido por ela mesma no problema novo. O efeito do que ela fez precisa valer para outras pessoas e outra equipe. E as medidas do sistema dela precisam continuar dizendo algo quando o tamanho muda. Muita resposta falha por responder bem a uma das três e calar sobre as outras.

## "Escala" não é um número só
"O seu sistema era pequeno" é uma frase incompleta. Pequeno em quê? Martin Kleppmann insiste que não tem sentido dizer que um sistema "escala" sem dizer qual carga cresce e o que se faz quando ela cresce, e chama de *parâmetros de carga* os poucos números que descrevem essa carga: pedidos por segundo, proporção entre leitura e escrita, pessoas ativas ao mesmo tempo [@kleppmann2017, p. 10-11].

Um estudo de 2026 mostra que a divisão importa para quem procura defeitos. Hao-Nan Zhu e colegas leram relatos de dez sistemas distribuídos de código aberto e separaram 444 falhas que só aparecem quando algo cresce. Em 176 delas, o que crescia eram os **dados** guardados. Em 154, a **carga** de trabalho. Em 98, o número de **máquinas**. Em 16, a quantidade de **falhas ao mesmo tempo** [@zhu2026, p. 2].

A consequência para Lúcia é boa. Ela não tem experiência com muitas máquinas. Pode ter, sem se dar conta, com muitos dados: quem guardou quinze anos de recibos em um sistema de vinte pessoas conhece bem uma das quatro direções. Antes de dizer "eu só trabalhei com coisa pequena", vale preencher a frase quatro vezes, uma para cada direção.

E há uma quinta direção que os estudos de software quase não contam: a **quantidade de gente** que precisa se entender. Um combinado entre três pessoas e o mesmo combinado entre trinta equipes têm o mesmo texto e são objetos diferentes. O caso do Quênia, mais adiante, é sobre isso.

## As três listas são três tipos de licença
Com a definição na mão, a divisão da primeira passada ganha um critério.

**Mantém** é o que tem licença por *motivo*. A afirmação não menciona o tamanho, e dá para explicar por que ele não entra. "Um erro achado antes de a pessoa receber o extrato custa menos que um achado depois" não depende de haver uma ou cem máquinas. O objetivo se mantém. O jeito de cumpri-lo pode cair em outra lista.

**Muda** é o que tem licença por *conta*. O tamanho entra, e você sabe como. "Comparar todos com todos" cresce com o quadrado; com cem vezes mais clientes, são dez mil vezes mais pares. Não é preciso testar para saber que o método precisa mudar.

**Precisa de teste** é o que ainda não tem licença. O tamanho pode entrar, e você não sabe como, ou sabe que entra por mais de um caminho ao mesmo tempo.

```svg alt="Três caixas de cima para baixo: mantém por motivo, muda por conta, teste sem licença ainda" legenda="Leia de cima para baixo, na ordem em que vale procurar: primeiro o motivo, depois a conta, por último o teste."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><rect x="14" y="16" width="136" height="72" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="82" y="48" font-size="18" text-anchor="middle" fill="#34d399" font-weight="700">Mantém</text><text x="82" y="71" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">por motivo</text><path d="M154 52H176" stroke="#34d399" stroke-width="2.5"/><text x="186" y="46" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">O tamanho não entra,</text><text x="186" y="69" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">e sei dizer por quê</text><path d="M82 88V104" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 3"/><rect x="14" y="108" width="136" height="72" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="82" y="140" font-size="18" text-anchor="middle" fill="#facc15" font-weight="700">Muda</text><text x="82" y="163" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">por conta</text><path d="M154 144H176" stroke="#facc15" stroke-width="2.5"/><text x="186" y="138" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">O tamanho entra,</text><text x="186" y="161" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">e sei calcular quanto</text><path d="M82 180V196" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 3"/><rect x="14" y="200" width="136" height="72" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="82" y="232" font-size="18" text-anchor="middle" fill="#fb8b8b" font-weight="700">Teste</text><text x="82" y="255" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">sem licença ainda</text><path d="M154 236H176" stroke="#fb8b8b" stroke-width="2.5"/><text x="186" y="230" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">O tamanho pode entrar,</text><text x="186" y="253" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">e não sei como</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M82 88V200"/></circle></svg>
```

A ordem de quem responde bem costuma ser essa mesma: primeiro procurar o motivo, depois a conta, e só então pedir o teste. Quem pula para o teste em tudo parece cuidadoso e gasta o tempo dos outros para descobrir o que uma multiplicação diria. Quem nunca chega ao teste confunde argumento com medida.

::: limite Uma licença por motivo também erra
"Não depende do tamanho" é uma suposição sobre o mundo, e já enganou muita gente cuidadosa. Conferir os totais à noite supõe que exista uma noite, isto é, uma janela em que nada entra. Em um lugar que atende o país inteiro, a janela some. A prática se mantém no objetivo e muda no jeito, e só quem perguntou descobriu isso a tempo.
:::

## Generalizar é a meta ou é a ilusão?
Dois textos sérios respondem de modos opostos, e a oposição ajuda Lúcia.

Lionel Briand e colegas, da Universidade de Luxemburgo, puseram a resposta no título: a generalização é valorizada demais. Para eles, se uma solução de engenharia de software serve ou não depende de fatores do lugar, humanos, organizacionais e do domínio; soluções criadas com suposições simplificadas raramente se adaptam depois a um contexto real. Eles propõem resolver problemas em contexto, comparar contextos e só generalizar aos poucos [@briand2017, p. 1-3]. É um artigo de opinião, escrito a partir da experiência de quem trabalha com a indústria, e não um estudo com medidas.

Pearl e Bareinboim partem do lado contrário: a ciência **é** generalização, e se nada pudesse ser levado de um lugar a outro ela pararia [@pearl2014, p. 1]. A tarefa é escrever com precisão o que muda entre os lugares e calcular se, apesar disso, a conclusão passa.

Os dois se encontram em um ponto que serve de regra. Briand também espera que os resultados sirvam em outros lugares, porque organizações do mesmo ramo se parecem [@briand2017, p. 3]. E o método de Pearl só começa depois que alguém que conhece os lugares diz em que eles podem diferir; os próprios autores avisam que esse conhecimento pode ser parcial [@pearl2014, p. 15]. Nenhum dos dois aceita a frase "funcionou lá, funciona aqui". Nenhum aceita "cada caso é um caso" como resposta final. Esta leitura conjunta é da aula.

Aplicada à sala da entrevista: você não sabe em que o lugar novo difere, e a pessoa à sua frente sabe. A transferência honesta é feita a duas vozes. É por isso que as melhores respostas de Lúcia terminam em pergunta.

## O que fica com as aulas vizinhas
Esta aula trata da passagem de um tamanho a outro. O que um projeto de poucas horas prova **por si**, sem crescer, está em [aula:escalapequena]. A conta dos 63% tem uma aula inteira, com as formas de atacar a espera, em [aula:cauda]. Os modelos que preveem o ganho de mais máquinas estão em [aula:escalar], e os cálculos de cabeça, em [aula:ordemgrandeza]. Como marcar o que é fato, conta própria ou hipótese é assunto de [aula:evidencia]. E o que dizer quando o destino exige algo que você nunca fez está em [aula:lacunas].

# imagine
## A panela de quatrocentos tem uma geometria que a de quatro não avisa
A analogia do feijão acerta mais do que parece, porque dá para fazer a conta. Suponha uma panela cem vezes maior em volume e com o mesmo formato. Cada medida de comprimento cresce só 4,6 vezes, que é a raiz cúbica de cem. O fundo, por onde entra o calor, cresce 21,5 vezes. Então cem vezes mais feijão recebe calor por uma área 21,5 vezes maior: para cada litro, sobra menos de um quarto do fundo que havia antes (1 dividido por 4,6).

Nada na cozinha pequena mostra isso. A panela de quatro pessoas ferve depressa, e quem cozinha nela aprende que "fogo alto resolve". A regra é verdadeira ali. O que mudou não foi a qualidade da pessoa nem da receita, foi uma razão entre área e volume que ninguém tinha motivo para notar.

Essa é a parte que ensina. Quando algo cresce, as suas partes não crescem juntas, e o problema nasce no descompasso entre duas delas. No sistema de Lúcia, as máquinas cresceram cem vezes e a paciência de quem espera não cresceu nada.

## Onde a cozinha engana
**A cozinheira pode provar.** Ela levanta a tampa e sabe. Em um sistema grande, a falha pode ficar escondida meses, até o dia em que dois eventos raros coincidem.

**O feijão não reage.** Ele não muda de comportamento porque a panela é maior. Pessoas mudam. No caso do Quênia, contado adiante, crescer fez um sindicato entrar na história, e o sindicato não aparecia em nenhum piloto.

**A panelada de teste é barata e completa.** Ela usa a panela de verdade. O teste com dez máquinas de Lúcia não tem esse privilégio: é como ensaiar para quatrocentos em uma panela de quarenta. A seção "Veja acontecer" mostra exatamente quanto um ensaio desses deixa de ver.

# preveja
## Reconhecer o caso parecido é a parte que falha
Imagine que alguém já resolveu, na semana passada, um problema com a mesma estrutura do seu. Você esperaria que a pessoa usasse a solução antiga. Um conjunto clássico de experimentos mostra quanto essa expectativa é otimista.

Richard Catrambone e Keith Holyoak deram a estudantes duas histórias em que um alvo era atingido por várias forças pequenas vindas de lados diferentes. Depois pediram a solução de um problema médico com a mesma estrutura: destruir um tumor com raios sem ferir o que está em volta. Quando as histórias tinham sido **comparadas** pouco antes, por escrito, 47% acharam sozinhos a solução. Sem a comparação, 16% [@catrambone1989, p. 1149].

Até aí, uma lição sobre como estudar. O experimento seguinte é o que interessa a quem muda de emprego. Bastou preencher um questionário de outro assunto no meio, com trinta minutos de intervalo, e o uso espontâneo caiu para perto de 10%, que é o que se consegue sem história nenhuma. Quando alguém dizia "use as histórias", muita gente conseguia: 65% no grupo de trinta minutos [@catrambone1989, p. 1150]. O conhecimento estava lá. Faltou o aviso de que era hora dele.

No fim da série, os autores acharam um conserto. Três exemplos em vez de dois, perguntas que obrigam a dizer o que os exemplos têm em comum e um enunciado que realça esse ponto levaram 74% das pessoas à solução sem dica, uma semana depois. Eram 23 estudantes de psicologia, uma amostra pequena [@catrambone1989, p. 1153].

::: exemplo O que Lúcia faz com isso na véspera
Ela escolhe três problemas seus, de lugares diferentes, e escreve uma frase sobre o que eles têm em comum. "Nos três, eu precisava saber se dois registros contavam a mesma história: caixa e banco, estoque e nota, inscrição e presença." Na entrevista, quando ouvir "os nossos saldos de dois sistemas divergem", ela reconhece. Sem a frase pronta, talvez só lembre do caixa da cooperativa no ônibus de volta.
:::

## Quem está começando transfere demais, e pelo motivo errado
O erro contrário também existe: usar a solução antiga onde ela não serve. Laura Novick encontrou as duas metades. Quando dois problemas têm a mesma estrutura e aparência diferente, quem é experiente tende mais a aproveitar o anterior. Quando têm a mesma aparência e estrutura diferente, quem é novato tende mais a aplicar o anterior por engano [@novick1988].

A experiência em pequena escala é um terreno perfeito para isso, porque o sistema grande **se parece** com o pequeno. Tem cadastro, saldo, relatório, as mesmas palavras na tela. A semelhança da superfície convida a copiar o desenho. A estrutura, isto é, de quantas partes depende uma resposta, não aparece na tela.

O padrão se repete em empresas. Jerayr Haleblian e Sydney Finkelstein examinaram 449 compras de empresas e acharam uma relação em forma de U entre a experiência anterior e o resultado: com pouca experiência, ela atrapalhava; com mais, ajudava. A interpretação dos autores é que quem fez a primeira compra generaliza para casos que não se parecem, e quem fez muitas aprende a distinguir [@haleblian1999]. É uma associação, e o mecanismo é inferência deles. Ainda assim, ela dá nome a um perigo de quem viveu um único sucesso.

## "Dez anos de experiência" prevê muito menos do que parece
Omar talvez pergunte quantos anos, e em sistemas de que tamanho. É a pergunta que todo formulário faz. Chad Van Iddekinge e colegas reuniram 81 amostras para ver o que a experiência anterior à contratação prevê. Com desempenho no trabalho, a correlação corrigida foi de 0,06, em 44 amostras com 11.785 pessoas. Medir experiência em tarefas ou funções parecidas com as da vaga quase não ajudou: 0,07 [@vaniddekinge2019].

Para sentir o tamanho de 0,06, faça uma conta. Pegue duas pessoas, uma acima e outra abaixo da metade em experiência. Se experiência e desempenho seguissem uma distribuição normal conjunta com essa correlação, a chance de a mais experiente estar na metade de cima em desempenho seria de 52%. Cara ou coroa daria 50%. A conta é da aula; a correlação é do estudo.

Isso não prova que experiência não vale nada. Os autores medem o que as empresas costumam anotar, como anos e cargos, e avisam que a relação é um pouco maior logo no começo do emprego novo [@vaniddekinge2019]. O que sai enfraquecido é o atalho "já trabalhou com grande, então sabe". Lúcia não ganha a vaga com esse dado. Ganha o direito de mudar a conversa do currículo para o raciocínio.

## Parte do que você faz bem mora no lugar, e não em você
A outra expectativa comum é que a habilidade viaje inteira. Três estudos mediram a viagem.

Robert Huckman e Gary Pisano acompanharam cirurgiões cardíacos que operavam em mais de um hospital em períodos curtos. Operar mais em um hospital melhorava o resultado **naquele** hospital, medido pela mortalidade, e não melhorava de modo significativo o resultado nos outros. A pessoa era a mesma, e o resultado dependia de onde ela estava [@huckman2006].

Boris Groysberg, Linda-Eling Lee e Ashish Nanda seguiram analistas de investimento de grande reputação que trocaram de empresa. O desempenho caía logo depois da mudança, e a queda durava pelo menos cinco anos. As exceções dizem muito: não houve queda significativa entre quem foi para uma empresa com mais recursos e entre quem levou a equipe junto [@groysberg2008].

Gina Dokko, Steffanie Wilk e Nancy Rothbard encontraram algo mais incômodo. A experiência anterior aumentava o conhecimento da tarefa, e isso ajudava. Descontado esse caminho, sobrava um efeito direto **negativo** sobre o desempenho, que as autoras atribuem a fatores de pensamento e de convívio que atrapalham a passagem [@dokko2009]. Em palavras da aula: a pessoa traz também os hábitos do lugar antigo.

::: debate Então de quem é o resultado?
Os três estudos permitem duas leituras. Uma diz que contratar pela história é um erro. A outra diz que a história vale, desde que se pergunte o que a sustentava. Esta aula fica com a segunda, por causa das exceções: quem levou a equipe manteve o nível. A pergunta útil para Lúcia, então, é "o que havia na cooperativa que fazia aquilo dar certo?". Talvez a resposta seja uma colega do balcão que avisava quando um número parecia estranho. Se for, a prática transfere, e a colega precisa ser substituída por alguma outra coisa.
:::

Cirurgia e finanças não são software, e dos três estudos lemos o resumo. São a melhor evidência que encontramos nesta busca sobre levar desempenho de um lugar a outro, e nenhum trata de tamanho de sistema.

# rodar
## Um teste pequeno deixa passar duas histórias diferentes
Na decisão da primeira passada, uma das opções era testar em 10 máquinas nesta semana. Bia, do atendimento, defende: "é melhor que nada". Vale medir quanto melhor.

Suponha duas explicações para o tempo que o sistema gasta. Na primeira, o trabalho cresce em linha reta: dobrou o tamanho, dobrou o tempo. Na segunda, existe uma parcela minúscula que cresce com o **quadrado**, porque cada máquina também conversa com as outras. O programa compara as duas.

```python rodar
def reta(n):
    return n


def curva(n):
    return n + 0.002 * n * n


print("tamanho   reta   curva   diferença")
for n in (1, 5, 10, 100, 1000, 2000):
    a, b = reta(n), curva(n)
    print(f"{n:7d} {a:6.0f} {b:7.0f} {b / a - 1:10.0%}")
```

Com 10 máquinas, as duas diferem em 2%. Nenhum teste de uma tarde separa 2% do barulho normal de um sistema. Com 1.000, a segunda dá o triplo da primeira. O teste pequeno não errou: ele foi feito em um lugar onde as duas histórias contam a mesma coisa.

O exemplo não é azar de números escolhidos. Há uma regra geral por trás dele.

::: teorema A folga que o teste pequeno deixa
Você mede um sistema até o tamanho $m$, com precisão relativa $\varepsilon$ (por exemplo, 2%). Para qualquer tamanho maior $N$, existem duas leis de crescimento que concordam em todas as suas medidas, dentro da precisão, e que em $N$ diferem por um fator de $1 + \varepsilon N/m$. Se o termo escondido for cúbico, o fator é $1 + \varepsilon (N/m)^2$.
:::

::: demonstracao
Tome $f(n) = an$ e $g(n) = an\left(1 + \varepsilon\, n/m\right)$. Para todo $n \le m$, a razão $g(n)/f(n) = 1 + \varepsilon n/m$ fica entre $1$ e $1 + \varepsilon$, portanto dentro da precisão. Em $N$, a mesma razão vale $1 + \varepsilon N/m$. Trocando $n/m$ por $(n/m)^2$, o argumento é idêntico e a razão em $N$ é $1 + \varepsilon (N/m)^2$. $\blacksquare$
:::

A conta para Omar: medir até 10 máquinas, com 2% de precisão, e prometer algo sobre 1.000 deixa aberto um fator de 3, se o que se esconde for quadrático, e de 201, se for cúbico. Medir até 100 baixa a folga para 1,2 e 3. O que compra confiança é diminuir a **distância** $N/m$ entre o que você mediu e o que promete. Repetir muitas vezes o teste pequeno melhora $\varepsilon$, e raramente por um fator de cem.

```svg alt="Uma reta e uma curva saem juntas do canto; o círculo do teste cobre só o canto, e em mil máquinas a curva vale o triplo da reta" legenda="A linha cheia e a tracejada estão juntas dentro do círculo, onde se mediu. A distância à direita é o que o teste não avisou."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><path d="M50 20V210H380" stroke="#a9b7c6" stroke-width="2" fill="none"/><polyline points="50,210 82,204 114,199 146,194 178,188 210,182 242,177 274,172 306,166 338,160 370,155" fill="none" stroke="#6aaeff" stroke-width="3"/><polyline points="50,210 66,207 82,203 98,199 114,195 130,189 146,184 162,177 178,170 194,163 210,155 226,146 242,137 258,128 274,118 290,107 306,96 322,84 338,71 354,58 370,45" fill="none" stroke="#f472b6" stroke-width="3" stroke-dasharray="8 4"/><circle cx="52" cy="209" r="11" fill="none" stroke="#facc15" stroke-width="3"/><path d="M62 200L96 122" stroke="#facc15" stroke-width="2"/><text x="72" y="92" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">o teste viu</text><text x="72" y="112" font-size="15" text-anchor="start" fill="#facc15" font-weight="400">só até aqui</text><text x="372" y="150" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="400">reta: 1.000</text><text x="338" y="36" font-size="15" text-anchor="end" fill="#f472b6" font-weight="400">curva: 3.000</text><text x="50" y="234" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="400">10</text><text x="370" y="234" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">1.000 máquinas</text></svg>
```

::: limite O teorema fala do que é possível, e não do que é provável
Ele não diz que existe um termo quadrático no seu sistema. Diz que o teste pequeno, sozinho, não o exclui. Outra fonte pode excluir: ler o código e ver que nenhuma parte percorre as máquinas duas vezes, por exemplo. Medida e leitura juntas valem mais que qualquer uma das duas.
:::

## O teste pequeno também erra para o lado pessimista
Até aqui, o pequeno foi otimista. Seria confortável tirar daí uma regra de bolso: "no grande, tudo piora". Ela está errada.

Pense em uma fila única atendida por várias máquinas, todas ocupadas 80% do tempo. O modelo clássico de filas, com chegadas e atendimentos ao acaso, permite calcular a espera média, medida em "tempos de um atendimento". A dedução está em [aula:escalar]; aqui interessa comparar tamanhos.

```python rodar
def espera(servidores, uso):
    carga, b = servidores * uso, 1.0
    for k in range(1, servidores + 1):
        b = carga * b / (k + carga * b)
    fila = b / (1 - uso * (1 - b))
    return fila / (servidores * (1 - uso))


for c in (1, 4, 10, 40, 100):
    print(f"{c:3d} máquinas a 80%: espera de {espera(c, 0.8):.3f} atendimento")
```

Com uma máquina a 80%, a pessoa espera em média quatro atendimentos. Com dez, também a 80%, um quinto de atendimento. Com cem, quase nada. Quem mede uma cópia em miniatura, com o mesmo uso, conclui que o sistema grande terá filas terríveis, e pede dinheiro para um problema que não vai existir.

```svg alt="Com 1 e com 100 máquinas: a espera por fila cai de 4 atendimentos para 0,001; os pedidos que esperam pela mais lenta sobem de 1 para 63 por cento" legenda="Compare as duas barras de cada par. O mesmo crescimento melhora uma espera e piora a outra. As duas medidas têm unidades diferentes: atendimentos em cima, parcela dos pedidos embaixo."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="200" y="26" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">De 1 para 100 máquinas</text><text x="16" y="56" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Espera por fila, a 80%</text><text x="384" y="56" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">cai</text><text x="52" y="86" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">1</text><rect x="62" y="68" width="150" height="24" rx="4" fill="#34d399" fill-opacity="0.45"/><text x="220" y="86" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">4,0</text><text x="52" y="118" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">100</text><rect x="62" y="100" width="4" height="24" rx="4" fill="#34d399" fill-opacity="1"/><text x="74" y="118" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">0,001</text><text x="16" y="160" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Espera pela mais lenta</text><text x="384" y="160" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">sobe</text><text x="52" y="190" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">1</text><rect x="62" y="172" width="4" height="24" rx="4" fill="#fb8b8b" fill-opacity="0.45"/><text x="74" y="190" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">1%</text><text x="52" y="222" font-size="15" text-anchor="end" fill="#a9b7c6" font-weight="400">100</text><rect x="62" y="204" width="150" height="24" rx="4" fill="#fb8b8b" fill-opacity="1"/><text x="220" y="222" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">63%</text></svg>
```

Junte as duas contas. A espera **por fila** melhora com o tamanho; a espera **pela mais lenta de todas**, a dos 63%, piora. As duas acontecem no mesmo sistema, no mesmo pedido. Por isso nenhuma regra única ("no grande é pior", "no grande é melhor") substitui a pergunta: de que mecanismo estamos falando?

::: exemplo Como isso soa em uma entrevista
"No meu caso, o uso alto criava fila, e eu mantinha folga de metade. Em um conjunto de cem máquinas com fila comum, eu esperaria poder trabalhar com menos folga por causa da fila, e precisar de mais atenção com os pedidos que dependem de muitas máquinas ao mesmo tempo. Vocês têm fila comum ou cada máquina tem a sua?" A pessoa mostrou duas direções opostas e terminou com a pergunta que decide entre elas.
:::

## Trocar a mistura antes de trocar o número
Lúcia tem um número de que se orgulha: na cooperativa, 98 em cada 100 pedidos passavam sem espera. Pode dizer isso a Omar? Pode, e ele vai perguntar que tipo de pedido era.

A ideia de Pearl e Bareinboim ajuda aqui na sua forma mais simples. Se o efeito em cada grupo é o mesmo nos dois lugares, e só a proporção dos grupos muda, o resultado do destino se calcula repesando os grupos com as proporções **de lá** [@pearl2014, p. 7]. Em símbolos, com $z$ marcando o tipo de pedido e o asterisco marcando o destino:

$$ P^{*}(\text{sem espera}) = \sum_{z} P(\text{sem espera} \mid z)\, P^{*}(z) $$

Na cooperativa, 90% dos pedidos usavam uma máquina e 10% juntavam dez respostas. No lugar novo, com números inventados, são 50% e 30%. Os outros 20% juntam cem, e desses Lúcia nunca viu nenhum.

```python rodar
rapido = {"1": 0.99, "10": 0.90}
casa = {"1": 0.90, "10": 0.10}
destino = {"1": 0.50, "10": 0.30, "100": 0.20}


def soma(pesos):
    return sum(p * rapido[t] for t, p in pesos.items() if t in rapido)


nunca_visto = sum(p for t, p in destino.items() if t not in rapido)
print(f"na cooperativa: {soma(casa):.1%} sem espera")
print(f"no destino, parte conhecida: {soma(destino):.1%}")
print(f"parte que ninguém viu: {nunca_visto:.0%}")
print(f"entre {soma(destino):.1%} e {soma(destino) + nunca_visto:.1%}")
```

O número bonito de casa, 98,1%, vira "entre 76,5% e 96,5%". A largura do intervalo é exatamente a parte que ninguém viu: 20 pontos. Nenhuma confiança na cooperativa a diminui. Só três coisas diminuem: medir esse tipo de pedido, trazer uma conta para ele (com o modelo dos 63%, seriam uns 37% sem espera, e o total ficaria perto de 84%) ou mudar o sistema para que ele não exista.

O repeso tem uma condição escondida, e Pearl a ilustra com dois exemplos quase iguais. Repesar por idade funciona quando a idade muda a resposta ao tratamento. Repesar por um *sinal* da idade, como a habilidade em uma língua, pode estragar a conta, porque a relação entre o sinal e a idade também pode ser outra na cidade nova [@pearl2014, p. 7-8]. No sistema, "tipo de pedido" serve se for o que de fato muda a espera. "Horário do pedido" pode ser só um sinal: na cooperativa, manhã queria dizer pedido simples; no lugar novo, manhã pode ser a hora dos relatórios.

## A média viaja mal quando poucos pesam muito
Há um segundo jeito de a mistura enganar. Lúcia diz: "cada aviso nosso ia para umas setenta pessoas". Uma média assim parece um bom número para levar.

Kleppmann conta o caso do Twitter com dados que a empresa publicou em 2012. Uma mensagem chegava em média a 75 seguidores, e 4,6 mil mensagens por segundo viravam 345 mil escritas por segundo. A média escondia que algumas contas tinham mais de 30 milhões de seguidores: uma única mensagem delas pedia mais de 30 milhões de escritas. A empresa acabou tratando essas contas por outro caminho [@kleppmann2017, p. 12-13].

O ponto para a transferência é o que acontece com o **maior caso** quando o grupo cresce. Em um grupo de 2.000 pessoas, talvez não exista ninguém com um milhão de seguidores, e a média descreve bem todo mundo. Em 200 milhões, existe, e o sistema precisa sobreviver a essa pessoa no primeiro dia. O pequeno não contém o seu próprio caso extremo.

Na cooperativa, o maior cliente tinha talvez dez vezes o movimento do médio. No lugar novo, uma prefeitura ou uma rede de lojas pode ter dez mil vezes. Por isso, ao lado de cada média da ficha, ponha também o maior valor que você viu e a pergunta: "qual é o maior de vocês?".

## Quanto vale o teste de duas semanas
Falta decidir se vale pagar pelo teste. "Testar é sempre bom" também é uma frase sem licença. Um teste vale pelo que ele muda na decisão.

Vamos com números inventados, em milhares de reais. Há 40% de chance de o desenho não aguentar. Se for ao ar e não aguentar, o prejuízo é de 200. Refazer agora, por precaução, custa 60. O teste em 10 máquinas custa 3 e descobre 30% dos desenhos ruins. O teste no pico, com as 100, custa 15 e descobre 90%.

```python rodar
FALHA, PREJUIZO, REFAZER = 0.40, 200, 60


def custo(acha, preco):
    passa = 1 - FALHA * acha
    ainda_falha = FALHA * (1 - acha) / passa
    depois = min(ainda_falha * PREJUIZO, REFAZER)
    return preco + (1 - passa) * REFAZER + passa * depois


print("sem teste:", min(FALHA * PREJUIZO, REFAZER))
for nome, acha, preco in (("10 máquinas", 0.30, 3), ("100 no pico", 0.90, 15)):
    print(f"{nome}: {custo(acha, preco):.1f}")
```

Sem teste algum, o melhor é refazer já, por 60, porque arriscar custaria em média 80. O teste no pico baixa o custo esperado para 44,6: paga-se com sobra. E o teste em 10 máquinas dá 63, **pior** do que não testar.

O motivo merece uma leitura lenta. Quando o teste pequeno aprova o desenho, a chance de falha cai de 40% para uns 32%. Continua alta demais para arriscar. Então a decisão seria refazer de qualquer jeito, com ou sem aprovação. O teste custou 3 e não mudou nada.

Com esses números, um teste só começa a valer se descobrir mais de 36% dos desenhos ruins, e isso antes de contar o seu preço. A conta exata depende dos valores inventados. A regra não depende: **antes de propor um teste, diga que resultado mudaria a decisão**. Se nenhum mudaria, a proposta é teatro, ainda que barata. Como estimar os 40% sem chutar é assunto de [aula:calibrar].

# linhas
## Linha 1: "uma máquina responde rápido em 99% das vezes" é uma medida com endereço
A primeira linha do caso parece um fato da natureza. É um resultado obtido em algum lugar: com certa carga, em certa hora, com certo tipo de pedido, por alguém que decidiu o que chamar de rápido. Quando o número muda de lugar, esses detalhes ficam para trás, e são eles que decidem se o número sobrevive.

O hábito de deixá-los para trás tem medida. Em uma dissertação da Universidade Federal de Pernambuco, Helaine Barreiros reuniu 59 experimentos publicados sobre elasticidade na nuvem, isto é, sobre sistemas que aumentam e diminuem de tamanho, e conferiu o que cada relato contava. Os autores costumavam omitir informações de planejamento, coleta, execução, ameaças à validade e generalização. Em uma escala de completude de 0 a 10, o relato mais completo ficou em 6,67 [@barreiros2015, p. 8]. São pesquisadores, escrevendo para serem conferidos. Uma pessoa nervosa em uma entrevista vai omitir mais.

O conserto cabe em uma frase. Troque "era rápido" por "com duzentos pedidos por hora, no fim do mês, 99 em cada 100 respondiam em menos de meio segundo". Omar agora tem com que comparar.

## Linha 2: com uma máquina, a experiência de Lúcia é completa e estreita
"Com 1 máquina, 1% dos pedidos esperam." Lúcia viu isso durante anos. A tentação de quem ouve é descontar: anos de uma máquina só. A tentação de quem conta é inflar: anos!

Um jeito mais justo é perguntar **quantas situações diferentes** couberam nesses anos. Dez fechamentos de mês iguais são uma situação. Uma migração, uma queda de energia, uma auditoria, uma troca de fornecedor e um cadastro corrompido são cinco. O estudo das compras de empresas aponta para o mesmo lado: o que se acumula de útil é a capacidade de distinguir casos [@haleblian1999], e ninguém aprende a distinguir vendo sempre o mesmo.

## Linha 3: a conta com dez usa uma palavra que ela não diz
"Todas são rápidas em 0,99 multiplicado 10 vezes por si mesmo." Multiplicar assim supõe que a lentidão de uma máquina não tem relação com a da outra. O caso avisa, na abertura: "sem ligação com as outras". Essa é a licença da conta, e é a primeira coisa a conferir no destino.

Se as máquinas ficam lentas **juntas**, por exemplo porque dividem a mesma rede, menos pedidos são atingidos do que os 63%, e os atingidos são atingidos por muitas ao mesmo tempo. A aula [aula:cauda] mostra o tamanho dessa diferença. Aqui importa o método: ao levar uma conta, leve junto a suposição, em voz alta. "Isto vale se elas atrasam por motivos separados. Elas dividem alguma coisa?"

## Linha 4: o resultado em branco pede que alguém diga o que ficou igual
A quarta linha aplica a mesma regra a um tamanho que Lúcia nunca viu. Quem garante que é a mesma regra? A engenharia física passou um século respondendo a essa pergunta com modelos de barcos, asas e represas. A resposta dela é um teorema, e ele ensina algo prático: **o que manter igual** em um teste menor.

A ideia de partida é que a natureza não conhece as nossas unidades. Se uma relação entre quantidades é completa, ela continua verdadeira quando trocamos segundos por minutos. Buckingham mostrou que, por isso, a relação sempre pode ser escrita usando só *produtos sem unidade* [@buckingham1914, p. 345-347].

::: teorema Teorema dos produtos sem unidade
Uma relação entre $n$ quantidades positivas $Q_1, \dots, Q_n$ não muda quando se trocam as unidades de base. Seja $D$ a matriz em que a coluna $j$ traz os expoentes das unidades de base em $Q_j$, e seja $r$ o posto de $D$. Então a relação pode ser escrita usando somente $n - r$ produtos sem unidade.
:::

::: demonstracao
Escreva $q_j = \ln Q_j$. Trocar as unidades de base multiplica cada unidade por um fator positivo; com os logaritmos desses fatores reunidos em um vetor $t$, o vetor $q$ passa a $q + D^{\top} t$. Quando $t$ percorre todos os valores, $D^{\top} t$ percorre o espaço gerado pelas linhas de $D$, que tem dimensão $r$. Chame-o de $L$.

Como a relação não muda com as unidades, ela dá a mesma resposta para $q$ e para $q + \ell$, qualquer que seja $\ell \in L$. Ela depende, portanto, só da classe de $q$ quando se ignoram deslocamentos em $L$.

Essa classe é determinada pelos valores de $v \cdot q$ para os vetores $v$ perpendiculares a $L$. De fato, se $v \cdot q = v \cdot q'$ para todos eles, então $q - q'$ é perpendicular ao complemento de $L$ e pertence a $L$. Os vetores perpendiculares a $L$ são os que satisfazem $Dv = 0$ e formam um espaço de dimensão $n - r$. Escolha uma base $v^{(1)}, \dots, v^{(n-r)}$ e defina
$$ \Pi_k = \prod_{j=1}^{n} Q_j^{\,v^{(k)}_j} . $$
Cada $\Pi_k$ é sem unidade, porque $Dv^{(k)} = 0$, e $\ln \Pi_k = v^{(k)} \cdot q$. Logo a relação é função de $\Pi_1, \dots, \Pi_{n-r}$. $\blacksquare$
:::

Agora o sistema de Omar. As quantidades são: pedidos por segundo ($\lambda$), tempo de um atendimento ($S$), espera ($W$), prazo depois do qual o pedido é repetido ($T$), número de máquinas ($c$) e quantas respostas cada pedido junta ($k$). Só uma unidade aparece, o tempo. Então $r = 1$, e seis quantidades viram cinco razões sem unidade. Uma escolha boa é:

| Razão | O que diz | Dá para manter igual em 10 máquinas? |
|---|---|---|
| $\lambda S / c$ | Quanto as máquinas estão ocupadas | Sim, com dez vezes menos pedidos |
| $T / S$ | Quantos atendimentos cabem no prazo | Sim, com o mesmo prazo |
| $k / c$ | Que parte das máquinas cada pedido ocupa | Sim, juntando 10 respostas de 10 |
| $c$ | O número de máquinas | **Não**: é o que mudou |
| $W / S$ | A espera, em atendimentos | É o que se mede |

O teste menor consegue igualar três razões e perde uma. É por isso que ele não pode ser uma miniatura perfeita. E a tabela diz onde está a perda: em tudo o que depende de $c$ sozinho, como o atraso da mais lenta entre $c$.

Repare também no conflito dentro da terceira linha. Se o teste junta 10 respostas de 10 máquinas, mantém a proporção e perde o número absoluto, que era cem. Para manter $k = 100$ com dez máquinas, cada uma responderia dez vezes por pedido, e os atrasos deixariam de ser independentes. Nenhuma das duas miniaturas está errada. Cada uma responde a uma pergunta, e quem monta o teste precisa escolher qual.

Uma condição a mais costuma passar despercebida: as razões precisam ser iguais **ao mesmo tempo**. Com pedidos dez vezes mais raros, a ocupação se iguala, e a memória guardada entre um pedido e outro esfria, porque passa mais tempo sem uso. Se a memória importa, falta na lista uma quantidade, o tempo que um dado sobrevive nela, e com ela entra uma sexta razão que o teste também terá de cuidar.

::: limite O que a analogia com a física não carrega
Quantidades físicas obedecem a leis que não mudam de ideia. O número de equipes, o contrato com o fornecedor e a paciência de quem espera também mudam com o tamanho e não estão na matriz $D$. O teorema organiza o que você listou. O que você esqueceu de listar continua esquecido, e Buckingham já punha a condição: nenhuma quantidade envolvida pode ter ficado de fora [@buckingham1914, p. 345].
:::

## Quando o que muda com o tamanho está escrito em uma norma
Existe um tipo de mudança que não pede conta nem teste: pede leitura. Certas regras valem ou deixam de valer conforme o porte, e quem vem do pequeno costuma levar a regra errada sem perceber.

**Dados pessoais.** Uma associação ou microempresa pode manter um registro simplificado do que faz com dados pessoais, não precisa indicar uma pessoa encarregada, desde que ofereça um canal de contato, e ganha prazo em dobro em algumas respostas [@anpd2022, art. 9, 11 e 14]. Nada disso vale para quem ultrapassa o limite de receita ou faz tratamento de alto risco. E um dos critérios que pesam no alto risco é o tratamento em larga escala, medido pelo número de pessoas, volume, duração, frequência e extensão geográfica [@anpd2022, art. 3 e 4]. Lúcia pode ter cumprido a lei por inteiro na cooperativa com uma planilha. A mesma planilha, no lugar novo, seria um descumprimento.

**Bancos.** O Conselho Monetário Nacional divide as instituições em cinco segmentos para que a exigência acompanhe o porte. O curioso é como o porte se mede: a exposição total da instituição dividida pelo PIB do país [@cmn4553, art. 1 a 3]. É uma razão sem unidade, exatamente o que o teorema recomenda. Um valor em reais envelheceria com a inflação e com o crescimento da economia; a razão continua dizendo a mesma coisa.

A norma traz ainda uma ideia que serve para qualquer lista "muda". Para subir ao segundo segmento, a instituição precisa atender ao critério por três semestres seguidos. Para descer do primeiro ao segundo, por cinco [@cmn4553, art. 6]. A passagem não acontece no dia em que o número cruza a linha, e voltar é mais demorado que ir. Quem define limiares para um sistema ("com mais de mil pedidos, muda o método") evita, com uma regra assim, trocar de método toda semana.

Lemos as duas normas em 30 de dezembro de 2026, na página de cada órgão. Isto é informação de estudo. Para decidir um caso real, chame quem responde por isso na sua organização.

## A ficha de transferência, preenchida linha a linha
Os quatro exames das linhas viram uma ficha. Ela cabe em meia página e se preenche na véspera, uma para cada prática que você pretende contar.

| Campo | Exemplo de Lúcia |
|---|---|
| Afirmação | Conferir totais toda noite acha divergência antes do cliente |
| Origem | 1 máquina, 2.000 clientes, cerca de 200 pedidos por hora |
| O que sustentava | Uma janela sem movimento das 22h às 6h; Dona Zilda, do caixa, que respondia no mesmo dia |
| O que mudou no destino | Dados, carga, máquinas, falhas juntas, gente: marcar quais |
| Licença | Motivo: divergência achada cedo custa menos |
| Condição que preciso conferir | Existe uma hora em que os números param? |
| O que eu mudaria | Conferir por blocos fechados de tempo, e não uma vez por noite |
| O que me faria desistir | Se ninguém for dono da divergência, achar mais cedo não resolve |

A última linha é a que quase ninguém preenche, e é a que Omar mais gostaria de ouvir. Ela mostra que a pessoa imaginou a própria ideia falhando.

A penúltima traz a passagem da primeira para a segunda lista. O objetivo ficou; a forma mudou por causa de uma condição que se confere em uma pergunta. Note que nada na ficha exige ter visto cem máquinas. Exige ter entendido por que o próprio trabalho dava certo.

## A mesma conversa, com Omar apertando
Uma ficha mostra o raciocínio parado. Na sala, ele é interrompido. Veja a segunda conversa de Lúcia, com o que cada fala faz.

| Fala | O que ela faz |
|---|---|
| **Omar:** "Conferir totais toda noite? Aqui não tem noite." | Ataca a condição, e não a ideia. |
| **Lúcia:** "Então a forma que eu usava não serve. O que eu preciso é de um conjunto que já fechou. Vocês têm lotes, ou uma hora anterior que não muda mais?" | Solta a forma, segura o objetivo e pergunta pela condição. |
| **Omar:** "A hora anterior fecha, com atraso de uns minutos." | Entrega um dado que ela não tinha. |
| **Lúcia:** "Eu conferiria por hora fechada. São 24 conferências em vez de uma, cada uma menor. O que eu não sei é quanto dura cada uma no seu volume." | Passa da primeira para a segunda lista e nomeia o que falta. |
| **Omar:** "E se der diferença às três da tarde?" | Testa se ela pensou em gente. |
| **Lúcia:** "Na cooperativa, eu ligava para Dona Zilda. Aqui, quem é a Dona Zilda?" | Mostra que sabia o que sustentava a prática. |
| **Omar:** "Ninguém. É esse o problema." | A entrevista virou trabalho conjunto. |

Lúcia não disse em nenhum momento que já tinha feito aquilo em grande. Também não pediu desculpas por não ter. Repare que a pergunta mais forte da conversa saiu do lugar pequeno: em um sistema com duas pessoas, a falta de quem responda aparece no primeiro dia. Em um grande, ela pode ficar anos escondida atrás de um painel.

# quebre
## Quase tudo o que quebra em grande dá para reproduzir com três máquinas
A regra de três do colega de Lúcia falhou porque o pequeno não avisava. Seria natural concluir que nada do que se aprende em pequeno serve. Um estudo muito citado diz quase o contrário.

Ding Yuan e colegas, da Universidade de Toronto, sortearam 198 falhas graves relatadas por usuários em cinco sistemas distribuídos conhecidos. Eram panes de produção, em geral em conjuntos grandes. Os autores concluíram que 98% delas podiam ser provocadas com **três máquinas ou menos**, e 84% com duas ou uma [@yuan2014, p. 253]. Mais de três quartos cabiam em um teste de unidade [@yuan2014, p. 250].

A lição é ótima para quem vem de lugar pequeno. A maior parte do que derruba sistemas enormes é uma sequência de acontecimentos comum, mal tratada, que se estuda em uma mesa. Os números são de 2014 e de sistemas de dados; os próprios autores avisam que podem não valer para outros tipos [@yuan2014, p. 251].

## E o que não dá aparece onde ninguém tinha como olhar
Agora o outro lado. Tanakorn Leesatapornwongsa e colegas, da Universidade de Chicago, estudaram 38 defeitos que **só** apareciam em tamanho grande. Um exemplo deles, no banco de dados Cassandra: passar de 50 para 100 máquinas corria bem; passar de 200 para 400 deixava o conjunto instável, com máquinas vivas dadas como mortas. No caminho do cálculo havia um trabalho que crescia com o **cubo** do número de máquinas [@leesatapornwongsa2017, p. 24]. De 50 para 400, oito vezes mais máquinas, o cubo dá 512 vezes mais trabalho.

Os autores ensaiaram defeitos desses em vários tamanhos e viram que dois dos três não davam sinal nem com 128 máquinas [@leesatapornwongsa2017, p. 28]. É o teorema da seção "Veja acontecer", acontecendo. E registraram uma desigualdade de que se fala pouco: quando uma cliente relatou um defeito com mais de 500 máquinas, quem foi consertar não tinha acesso a um conjunto daquele tamanho [@leesatapornwongsa2017, p. 25]. A escala grande é um recurso, e poucas pessoas o têm.

::: debate Três máquinas bastam ou cem não bastam?
Os dois títulos parecem se contradizer, e não se contradizem, por três razões.

**Contam coisas diferentes.** Yuan sorteou entre falhas graves em geral. Leesatapornwongsa procurou as que dependem do tamanho. O levantamento de Zhu dá uma ideia da proporção: 444 relatos desse tipo entre mais de 199 mil examinados [@zhu2026, p. 3], ou 0,2%. Como nem todo relato é um defeito, a conta serve como ordem de grandeza.

**Reproduzir não é descobrir.** As três máquinas de Yuan funcionam quando você já sabe a sequência de eventos. Os autores dizem com todas as letras que um conjunto grande aumenta a chance de a sequência acontecer [@yuan2014, p. 253]. Raro vezes muitos é frequente: a mesma conta da primeira passada.

**Há uma exceção dentro do próprio estudo de Yuan**: uma falha que pedia mais de 1.024 máquinas [@yuan2014, p. 253].

Para a entrevista, a combinação vira uma frase defensável: "a maioria das falhas graves eu consigo estudar em pequeno, se souber a sequência; as poucas que dependem do tamanho eu não vou ver, e preciso de outro meio para elas".
:::

```svg alt="Três faixas: descobrir pede volume e tempo; reproduzir pede até três máquinas em 98 por cento dos casos; o que depende do tamanho pede ler o código ou emular" legenda="Três tarefas que a palavra testar mistura. A seta liga as duas primeiras; a faixa tracejada fica de fora do que o sistema pequeno mostra."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="14" y="14" width="372" height="66" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="28" y="41" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">Descobrir</text><text x="28" y="64" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="400">a sequência que quebra</text><text x="374" y="64" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="400">pede volume e tempo</text><rect x="14" y="96" width="372" height="66" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="28" y="123" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">Reproduzir</text><text x="28" y="146" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="400">a sequência já conhecida</text><text x="374" y="146" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="400">até 3 máquinas em 98%</text><rect x="14" y="178" width="372" height="66" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="28" y="205" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">Depende do tamanho</text><text x="28" y="228" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="400">só existe em grande</text><text x="374" y="228" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="400">ler o código, emular</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M200 80V96"/></circle><path d="M200 80V96" stroke="#a9b7c6" stroke-width="2"/></svg>
```

Que outro meio? Zhu e colegas propõem procurar no código os trechos que repetem um passo para cada máquina, arquivo ou pedido, e olhar com desconfiança os que ficam em caminhos críticos, seguram uma trava ou acumulam memória sem limite [@zhu2026, p. 5]. A ferramenta deles achou inteiramente 36 de 55 defeitos conhecidos, em uma só máquina [@zhu2026, p. 2]. É pesquisa recente, em versão preliminar, com sistemas feitos em Java. A pergunta, porém, já serve hoje, sem ferramenta: "neste desenho, o que é repetido uma vez para cada coisa que vai crescer?".

## O conserto também tinha tamanho
A história do Cassandra continua, e a continuação é a melhor parte. A equipe refez o cálculo, que passou a crescer menos. Pouco depois, o sistema ganhou uma novidade: cada máquina passou a valer por 256 máquinas virtuais. O conserto, bom para $N$, encontrou $N \times 256$ e deixou de servir. Foi redesenhado. Um ano depois, o mesmo sintoma voltou por causa de uma trava. Mais tarde, voltou no caso de um conjunto grande ligado do zero, que seguia outro trecho do código [@leesatapornwongsa2017, p. 25].

Quatro vezes o mesmo sintoma, e em nenhuma delas alguém foi descuidado. A cada vez, a lista "mantém" tinha sido escrita para um mundo que mudou depois. Uma transferência não é um carimbo que se dá uma vez. É por isso que a decisão de Lúcia, na primeira passada, traz uma validade: "refaça também se o pedido deixar de consultar todas as máquinas".

## Há panes que só existem perto do limite
Nathan Bronson e colegas descreveram uma família de panes em que o sistema passa meses saudável, recebe um empurrão passageiro e não volta mais, mesmo depois que o empurrão acaba. No exemplo deles, um banco aguenta 300 consultas por segundo e recebe 280. Uma falha de rede de dez segundos faz os pedidos se acumularem e serem repetidos. As repetições dobram a carga para 560, o banco fica lento, a lentidão causa mais repetições, e o ciclo se sustenta sozinho [@bronson2021, p. 222].

Os autores observam que a força desse ciclo costuma crescer com o tamanho, e que por isso ele passa por testes e implantações cuidadosas [@bronson2021, p. 222]. O exemplo com 280 e 300 mostra outra coisa, que interessa a Lúcia: o que decide é a **distância do limite**, e um sistema pequeno e apertado também a tem. Se na cooperativa um relatório pesado já travou o caixa e só reiniciar resolveu, ela viu essa família de perto. A aula [aula:cascata] trata das defesas.

## Às vezes, o erro é aceitar que precisa ser grande
Lúcia parte de uma suposição que ninguém examinou: a de que o jeito do lugar grande é o certo para o problema. Frank McSherry, Michael Isard e Derek Murray compararam sistemas distribuídos famosos com um programa comum, de uma linha de execução, em um computador só. Em um cálculo sobre um grafo de 1,4 bilhão de ligações, sistemas com 128 núcleos levaram de 249 a 857 segundos, e o programa simples, 300 lendo do disco [@mcsherry2015, p. 2].

Os próprios autores dizem que a comparação não é perfeita nem sempre justa [@mcsherry2015, p. 1]. Ela sustenta uma pergunta que alguém com experiência em pequena escala tem autoridade para fazer, com educação: "o que levou vocês a precisar de cem máquinas neste pedido?". Pode haver um ótimo motivo. Pode ser que ninguém lembre. A aula [aula:ordemgrandeza] ensina a conta que antecede a pergunta.

## O programa que funcionou nas mãos de uma organização e sumiu nas do governo
Software é o lado fácil de medir. A transferência mais difícil é a que envolve gente, e o melhor caso que encontramos aconteceu em escolas.

Experimentos na Índia e no oeste do Quênia tinham mostrado que contratar professoras e professores extras, com contrato temporário, melhorava as notas. Em 2009, o governo do Quênia anunciou um programa nacional que chegaria a 18 mil contratos. Bold e colegas conseguiram embutir nele um experimento: 192 escolas de todas as províncias, sorteadas em três grupos de 64. Um não recebia nada. Outro recebia o contrato administrado por uma organização não governamental. O terceiro, o **mesmo** contrato administrado pelo governo [@bold2013, p. 4].

Nas escolas da organização, as notas subiram cerca de 0,18 desvio padrão, parecido com os experimentos antigos. Nas do governo, o efeito não se distinguiu de zero [@bold2013, p. 4].

O que muda quando muda quem executa? Os autores examinaram várias explicações. A geografia não era: a organização obteve efeito em regiões variadas [@bold2013, p. 5]. Nas escolas do governo houve menos visitas de acompanhamento e mais atraso de salário. E houve algo que nenhum piloto poderia ter mostrado. Um punhado de contratos temporários não incomoda ninguém. Dezoito mil contratos mobilizaram o sindicato nacional, que passou a lutar para torná-los permanentes, e a promessa de "contrato renovado conforme o resultado" perdeu a credibilidade justamente onde o governo era o patrão [@bold2013, p. 4-5]. Os autores tratam essa parte como evidência sugestiva, baseada em associações [@bold2013, p. 27].

::: exemplo O equivalente no lugar novo de Lúcia
Na cooperativa, ela combinou com três colegas que ninguém mudaria um cadastro sem avisar. Funcionou por anos. Em um lugar com quarenta equipes, a mesma regra vira uma **política**: precisa de dono, de exceção, de sistema que a faça valer, e afeta metas de gente que não participou da conversa. O texto da regra é igual. A reação a ela só existe em grande.
:::

Vale notar quem conta a história como fracasso. Do ponto de vista das notas, foi. Do ponto de vista de quem trabalhava com contrato precário, a mobilização foi uma conquista: os 18 mil contratados fora do experimento receberam estabilidade [@bold2013, p. 27]. "Não escalou" quase sempre esconde um "para quem".

## Visitas que davam certo em pequeno, em trinta municípios
O Brasil tem um dos testes mais sérios que já se fizeram dessa passagem. Estudos menores na América Latina, com supervisão intensiva, mostravam que visitar famílias em casa e orientar o cuidado ajuda o desenvolvimento das crianças. Em 2016 nasceu o Programa Criança Feliz, com alcance nacional, que em 2022 cobria cerca de 1,4 milhão de crianças [@santos2022, p. 4342].

Uma equipe coordenada pela Universidade Federal de Pelotas acompanhou por três anos 3.242 crianças de 30 municípios, sorteadas para receber ou não o programa. No fim, a nota média de desenvolvimento foi de 203,3 em um grupo e 201,3 no outro, diferença que o estudo não distinguiu de zero [@santos2022, p. 4341].

A primeira leitura seria "visita não funciona". A avaliação da execução conta outra história. Em uma das medições, menos de um terço das crianças do grupo visitado (31,3%) tinha recebido visita no mês anterior [@santos2022, p. 4348]. Em três anos, a média foi de 28 visitas por criança, quando o desenho previa contato semanal. Algumas crianças do grupo de comparação entraram no programa. A pandemia suspendeu as visitas por cerca de um ano. E havia rotatividade alta, salário baixo, treinamento insuficiente e falta de supervisão no campo [@santos2022, p. 4359-4360].

```svg alt="Cem círculos: 31 cheios, com visita no mês anterior, e 69 vazios, sem visita" legenda="Cada círculo é uma em cada cem crianças que deveriam receber visita, segundo o relato das mães em uma das medições. O programa previsto e o programa entregue eram coisas diferentes."
<svg viewBox="0 0 400 220" font-family="system-ui"><rect width="400" height="220" fill="#0f1419"/><text x="200" y="26" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">100 crianças do grupo com visitas</text><circle cx="30" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="48" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="66" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="84" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="102" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="120" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="138" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="156" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="174" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="192" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="210" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="228" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="246" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="264" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="282" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="300" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="318" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="336" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="354" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="372" cy="50" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="30" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="48" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="66" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="84" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="102" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="120" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="138" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="156" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="174" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="192" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="210" cy="72" r="6.5" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="228" cy="72" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="246" cy="72" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="264" cy="72" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="282" cy="72" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="300" cy="72" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="318" cy="72" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="336" cy="72" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="354" cy="72" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="372" cy="72" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="30" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="48" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="66" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="84" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="102" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="120" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="138" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="156" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="174" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="192" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="210" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="228" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="246" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="264" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="282" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="300" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="318" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="336" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="354" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="372" cy="94" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="30" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="48" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="66" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="84" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="102" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="120" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="138" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="156" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="174" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="192" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="210" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="228" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="246" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="264" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="282" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="300" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="318" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="336" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="354" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="372" cy="116" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="30" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="48" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="66" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="84" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="102" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="120" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="138" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="156" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="174" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="192" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="210" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="228" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="246" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="264" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="282" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="300" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="318" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="336" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="354" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="372" cy="138" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="24" cy="172" r="6.5" fill="#34d399"/><text x="40" y="177" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">31 com visita no mês anterior</text><circle cx="24" cy="198" r="6.5" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="40" y="203" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">69 sem visita no mês anterior</text></svg>
```

O que se testou, então, foi o programa **como chegou às casas**, e não a ideia da visita. Os autores dizem isso com clareza e lembram que os resultados positivos da região vinham de intervenções em escala muito menor, com controle de qualidade [@santos2022, p. 4360].

Dá para olhar por dentro. Na tese de Lia Soares, da Universidade de São Paulo, 19 pessoas ligadas ao programa em três cidades paulistas falaram do trabalho: visitadoras, supervisoras, coordenadoras, cuidadoras. As dificuldades se agruparam em torno de burocracia, verba, equipe e acesso a direitos; as qualidades, em torno do vínculo com as famílias [@soares2023, p. 7]. Nenhuma tabela de custo de um piloto traria essas linhas. São 19 pessoas de um estado, e o estudo não pretende medir frequência.

Um programa mais antigo, o Primeira Infância Melhor, do Rio Grande do Sul, completa o quadro. Eduardo Viegas da Silva e colegas compararam 601 crianças atendidas com 601 parecidas e não atendidas. No conjunto, não acharam efeito no desenvolvimento aos quatro anos. Entre as 121 famílias que começaram **durante a gravidez**, a proporção de crianças com atraso foi 60% menor [@viegas2022]. O artigo teve um erro de análise corrigido pela revista, e essas duas conclusões se mantiveram na versão corrigida. O grupo é pequeno e não foi sorteado, então o achado é uma pista. Ela aponta para uma pergunta que serve em qualquer transferência: *a parte que fazia efeito viajou junto?*

## A viagem de volta também quebra
Até aqui, tudo foi do pequeno para o grande. O caminho contrário é tão comum quanto e rende menos conversa, porque quem vem do grande chega com prestígio.

Jorge Aranda, Steve Easterbrook e Greg Wilson estudaram como sete empresas pequenas de software cuidavam de requisitos, isto é, do que o sistema precisa fazer. Encontraram práticas muito diferentes entre si, que funcionavam bem o bastante para cada uma, uma cultura comum forte e a pessoa principal da empresa segurando essa tarefa muito depois de ter delegado outras. Erros de requisito aconteciam e raramente eram catastróficos [@aranda2007]. É um estudo exploratório, de sete casos.

Imagine alguém que chega a uma dessas empresas com o processo de um lugar de mil pessoas: comitê, modelo de documento, três aprovações. Cada peça resolvia um problema de gente que não se conhece. Ali, todo mundo almoça junto. O processo custa o mesmo e resolve um problema que não existe.

As três listas valem na ida e na volta. "Alguém precisa decidir o que entra" se mantém. "Um comitê decide" muda. E "será que a dona da empresa quer mesmo soltar essa decisão?" precisa de uma conversa. Quem vem do grande e diz "lá a gente fazia assim" está pulando a licença do mesmo modo que quem diz "é só pôr mais máquinas".

## Parte do encolhimento era miragem desde o começo
Antes de culpar a escala, desconfie do piloto. Stefano DellaVigna e Elizabeth Linos tiveram acesso a **todos** os experimentos feitos por duas grandes equipes de governo nos Estados Unidos que testam pequenos empurrões de comportamento, como cartas mais claras e lembretes. Compararam 126 deles, com 23 milhões de pessoas, com os publicados em revistas científicas. Nas revistas, o efeito médio era de 8,7 pontos percentuais. Nas equipes de governo, 1,4 [@dellavigna2022].

Seis vezes menor. A explicação óbvia, "perde-se efeito ao crescer", responde por pouco. O modelo deles atribui cerca de 70% da diferença à seleção: revistas publicam os testes que deram certo, e testes com pouca gente só "dão certo" quando exageram. A maior parte do resto vem de as intervenções serem de tipos diferentes [@dellavigna2022].

Omar al-Ubaydli, John List e Dana Suskind organizam as causas do encolhimento em três famílias: a conta que tomou sorte por efeito; as pessoas do teste, que não representavam a população; e a situação do teste, que não se repete, porque quem cuidava era a própria pesquisadora, com o melhor pessoal que conseguiu [@alubaydli2017, p. 1-5].

Lúcia pode passar o próprio caso por essas três peneiras antes que Omar o faça:

1. **Sorte.** "Nunca perdemos um dado em quatro anos" pode ser cuidado ou pode ser falta de ocasião. Quantas vezes alguma coisa tentou dar errado?
2. **Pessoas.** Quem usava o sistema era gente que se conhecia e avisava. No lugar novo, quem usa não sabe o nome de ninguém.
3. **Situação.** Quem mantinha era ela, que tinha escrito cada parte. Outra pessoa conseguiria?

A terceira pergunta é a mais dura para quem trabalhou só. A aula [aula:escalapequena] mostra como transformá-la em prova.

## "Você nunca viu escala" também pode ser um filtro ruim
Falta examinar o uso que se faz desta aula. A frase "ela nunca viu escala" soa técnica, e às vezes é. Outras vezes fecha a porta com um critério que ninguém mediu.

Primeiro, porque prevê pouco: anos e cargos anteriores quase não se ligam ao desempenho [@vaniddekinge2019]. Segundo, porque a oportunidade não foi distribuída com justiça. Quem trabalhou em cidade pequena, em organização social, em empresa familiar, quem mudou de carreira, quem não teve indicação para a empresa famosa, chega com sistemas pequenos por um motivo que nada diz sobre a sua capacidade. Terceiro, porque muita gente em lugar grande cuida de uma parte pequena e nunca viu o conjunto.

Do lado de quem entrevista, a alternativa não é baixar a exigência. É perguntar pelo que se quer saber: "este é um pedido que consulta cem máquinas; o que preocuparia você?". A resposta separa quem raciocina de quem viu, e separa os dois de quem decorou.

Do lado de quem é entrevistado, o risco é o inverso, e a aula seria desonesta se não o dissesse: existe trabalho que só se aprende fazendo. Coordenar uma recuperação às três da manhã com cinco equipes ao telefone não se deduz de uma conta. Se a vaga exige isso desde a primeira semana, "eu testaria" não é resposta. A aula [aula:lacunas] cuida dessa conversa.

## Quando não usar as três listas
- **Quando a pergunta é sobre o passado.** "Conte um problema que você resolveu" pede uma história, na forma de [aula:star]. Abrir três listas ali parece fuga.
- **Quando a decisão é pequena e tem volta.** Se der para experimentar e desfazer em uma tarde, experimente. A ficha custa mais que o erro.
- **Quando você já conhece o destino.** Se trabalhou em um lugar daquele tamanho, conte o que viu.
- **Como escudo.** "Precisa de teste" dito para tudo é outro jeito de não responder. A terceira lista só tem valor se for curta e se cada item trouxer o teste que o tira de lá.

# agora
## Exercícios
::: exercicio 1. De que lista é cada frase?
Lúcia escreveu cinco frases. Diga a lista de cada uma e a licença: motivo, conta ou nenhuma ainda.

1. "Guardar quem mudou cada cadastro e quando."
2. "Mandar o relatório por mensagem para as três pessoas que cuidam do caixa."
3. "Ler o arquivo inteiro na memória antes de somar."
4. "Os clientes toleram dez minutos parados no domingo à noite."
5. "Testar a volta antes de fazer a mudança."
:::

::: solucao
1. **Mantém, por motivo.** Saber quem mudou serve para explicar uma divergência, em qualquer tamanho. O volume do registro muda, e isso é uma segunda frase, para a segunda lista.
2. **Muda, por conta.** Três pessoas viram cem, cem mensagens iguais viram barulho, e ninguém sabe quem responde. O objetivo ("a pessoa certa fica sabendo") se mantém.
3. **Muda, por conta.** O arquivo cresce com os dados e a memória tem teto. É um dos padrões do levantamento de Zhu: acumular sem limite.
4. **Precisa de teste**, ou melhor, de pergunta. É um fato sobre pessoas da cooperativa. Nada autoriza a levá-lo.
5. **Mantém, por motivo.** O jeito de testar muda muito, porque voltar um banco enorme leva horas. A razão para testar cresce com o tamanho.

O erro mais comum é pôr a frase 2 em "mantém" porque avisar é bom. Avisar é o objetivo. Mandar para três pessoas é a forma.
:::

::: exercicio 2. A folga
Uma equipe mediu com precisão de 5% até 20 máquinas e quer prometer algo para 400. Que fator fica em aberto se houver um termo quadrático escondido? E cúbico? Até onde medir para que o quadrático deixe no máximo 25% em aberto?
:::

::: solucao
$N/m = 400/20 = 20$. Quadrático: $1 + 0{,}05 \times 20 = 2$. Cúbico: $1 + 0{,}05 \times 400 = 21$.

Para a última pergunta, é preciso $0{,}05 \times 400/m \le 0{,}25$, ou $m \ge 80$. Medir em 80 máquinas custa muito menos que em 400 e reduz a folga de 100% para 25%. Para o cúbico, com $m = 80$, ainda sobraria $1 + 0{,}05 \times 25 = 2{,}25$. O número de máquinas a alugar depende, portanto, do que a leitura do código já excluiu.
:::

::: exercicio 3. A miniatura do guichê
Um posto terá 8 guichês com fila única. Antes de abrir, a direção ensaia com 2 guichês, pondo um quarto das pessoas para chegar. As quantidades são: chegadas por minuto, tempo de atendimento, número de guichês, espera e paciência (minutos até desistir). Quantas razões sem unidade existem? Quais ficam iguais? O ensaio vai mostrar espera maior ou menor que a real?
:::

::: solucao
São cinco quantidades e uma unidade, o tempo. Logo, quatro razões: ocupação, paciência sobre atendimento, número de guichês e espera sobre atendimento. A quarta é o que se mede. As duas primeiras ficam iguais. O número de guichês não.

Com a mesma ocupação, menos guichês dão **mais** espera por fila, como mostrou a tabela da seção "Veja acontecer". O ensaio será pessimista. Há um efeito contrário, menor: com a espera maior, mais gente desiste no ensaio, e isso encurta a fila. A direção deve anotar as desistências junto com a espera, ou lerá o alívio como sucesso.
:::

::: exercicio 4. Quando o teste pequeno passa a valer
Refaça a conta do teste com um prejuízo de 120, em vez de 200, mantendo o resto. O que muda, e por quê?
:::

::: solucao
Sem teste: arriscar custa $0{,}4 \times 120 = 48$, menos que refazer, por 60. Agora o melhor sem teste é arriscar.

Teste em 10 máquinas: se reprovar, refaz (chance de 12%, custo de 60, ou 7,2). Se passar, arrisca com chance de falha de 31,8% (custo de $0{,}88 \times 0{,}318 \times 120 = 33{,}6$). Com o preço de 3, o total é 43,8. Teste no pico: $15 + 21{,}6 + 0{,}64 \times 0{,}0625 \times 120 = 41{,}4$.

O teste pequeno passou a valer, porque agora um resultado ruim **muda** a decisão: de arriscar para refazer. O instrumento é o mesmo. O que mudou foi a decisão em volta dele.
:::

::: exercicio 5. A frase sedutora
Na reunião, alguém diz: "existe um estudo mostrando que 98% das falhas aparecem com três máquinas, então podemos cortar o teste de carga". Responda em até cinco frases.
:::

::: solucao
"O estudo é bom e diz outra coisa. Ele mostra que, conhecida a sequência de eventos, 98% de 198 falhas graves podiam ser **reproduzidas** com três máquinas. Descobrir a sequência é outra tarefa, e os autores dizem que conjuntos grandes a tornam mais provável. Além disso, tempo de resposta sob carga não é o que ele contou. Eu usaria o resultado para criar mais testes pequenos de tratamento de erro, e manteria o teste de carga para a pergunta que só ele responde."

Uma boa resposta reconhece o estudo, corrige a leitura e propõe um uso. Uma resposta fraca ataca o estudo ou a pessoa.
:::

## Exercício de qualificação: o aviso que derrubou as faltas
Caso fictício, com números inventados. Edna trabalha em uma organização pequena e criou um aviso por mensagem para famílias de creche: "amanhã tem aula; responda se a criança não vier". A secretaria de uma cidade quer adotar a ideia em 300 creches e chamou Edna para conversar. A pergunta é: "isso funciona aqui?".

O que Edna sabe:

- O piloto cobriu 3 creches e 120 famílias. As faltas caíram de 12% em março para 7% em abril.
- No ano anterior, sem aviso, as mesmas creches tiveram 12% em março e 8% em abril.
- No piloto, 95% das famílias tinham telefone próprio. Na cidade, segundo a secretaria, 70% têm, 20% dividem o aparelho com alguém e 10% não têm.
- O programa manda uma mensagem de cada vez, e cada uma leva 2 segundos.
- Quando a família não responde, a própria Edna telefona. São cerca de 40 minutos por dia para as três creches.
- Duas diretoras contaram que as famílias elogiaram "a moça que liga".

::: exercicio O pedido
Escreva o que Edna diria à secretaria em três minutos. Inclua: o que os números do piloto sustentam, uma faixa para o efeito na cidade, as três listas, um teste que mude a decisão e o que a faria desistir.
:::

::: solucao Uma solução comentada
**O que o piloto sustenta.** A queda de 5 pontos não é toda do aviso. No ano anterior, sem ele, já caíra 4 pontos entre março e abril. O ganho atribuível fica perto de 1 ponto, e com três creches nem esse ponto é seguro. Quem apresenta "de 12% para 7%" e cala sobre o ano anterior perde a sala quando alguém perguntar.

**A faixa na cidade.** Se o efeito verdadeiro nas famílias com telefone próprio for de 1 ponto, e nenhum nas outras, a cidade ganha $0{,}7 \times 1 = 0{,}7$ ponto. Se for de 5 pontos, e quem divide o aparelho reagir igual, ganha $0{,}9 \times 5 = 4{,}5$. A resposta honesta é "entre menos de 1 e uns 4 pontos, e eu apostaria perto do começo da faixa".

**Mantém.** Avisar antes, em linguagem clara, com uma resposta possível. Saber quem não respondeu.

**Muda, por conta.** Uma mensagem de cada vez: 120 famílias levavam 4 minutos; 24.000 levariam mais de 13 horas, e o aviso de amanhã chegaria amanhã. Os telefonemas: 40 minutos para 3 creches viram umas 67 horas por dia para 300, ou seja, mais de oito pessoas em tempo integral.

**Precisa de teste.** Se o efeito vem da mensagem ou da ligação. "A moça que liga" é a pista mais importante do caso, e veio como elogio. Se o que funciona é a ligação, a parte barata do programa é a que não faz efeito. Também: como avisar os 30% sem telefone próprio, que podem ser justamente quem mais falta.

**O teste que muda a decisão.** Trinta creches sorteadas em três grupos: nada, só mensagem, mensagem com ligação feita por uma pessoa da secretaria, e não por Edna. Comparar os mesmos meses. Combinar antes: se "só mensagem" empatar com "nada", a cidade não compra o envio de mensagens, e discute se quer pagar as ligações.

**O que a faria desistir.** Descobrir que as faltas vêm de transporte ou de doença. Aviso nenhum traz ônibus.

**O que esta solução não resolve.** Trinta creches talvez sejam poucas para enxergar 1 ponto. Edna deve dizer isso e pedir ajuda a quem calcula tamanho de amostra, em vez de prometer uma certeza que o teste não dará.
:::

| Critério | Fraco | Bom | Excelente |
|---|---|---|---|
| Uso do ano anterior | Não vê | Vê e reduz o efeito | Vê, reduz e diz o que ainda não sabe |
| Conta da mudança | "Precisa de mais gente" | Calcula uma das duas | Calcula as duas e diz qual inviabiliza o plano |
| A ligação | Conta como elogio | Suspeita dela | Desenha o teste para separá-la da mensagem |
| Quem fica de fora | Não cita | Cita os 10% | Percebe que podem ser quem mais falta |
| Tom | Vende ou se desculpa | Informa | Informa e deixa a secretaria decidir melhor |

Há mais de uma resposta defensável. Uma candidata pode propor começar pelas creches com mais faltas, sem sorteio, porque a cidade tem pressa. Ganha rapidez e perde a comparação; se disser isso, a escolha é legítima.

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quem entrevista avalia melhor uma candidata de sistema pequeno quando ela apresenta as três listas, em comparação com quando ela só conta o que fez?

**Método.** Duas versões escritas da mesma resposta, com os mesmos fatos e tamanho parecido. Pessoas que entrevistam em tecnologia recebem uma delas, por sorteio, e dão nota a "raciocínio", "honestidade" e "chamaria para a próxima etapa". Um terceiro grupo recebe a versão que promete ("claro, funciona").

**Dado.** Entre 150 e 300 pessoas, com o plano de análise registrado antes. Guardar o porte da empresa de quem avalia.

**Ameaças à validade.** Texto não é conversa. Quem aceita participar pode gostar mais de respostas reflexivas. A nota não é contratação, e muito menos desempenho. O resultado pode depender do país.

**O que seria surpreendente.** Se a versão que promete ganhar em "chamaria" e perder em "honestidade", o conselho desta aula tem um custo, e as pessoas merecem saber dele.

# lembrar
## O que está firme, o que é razoável e o que é da aula
**Firme.** A conta dos 63% e a folga do teste pequeno são matemática, com as suposições escritas. Quase todas as falhas graves de uma amostra de sistemas distribuídos podiam ser reproduzidas com até três máquinas [@yuan2014, p. 253]. Existe uma classe de falhas que só aparece com o tamanho, documentada em centenas de relatos [@zhu2026, p. 2].

**Razoável, com limites.** Um efeito medido em pequeno costuma aparecer menor em grande, e parte da diferença já era exagero do estudo pequeno [@dellavigna2022]. Quem executa importa tanto quanto o que se executa, no caso do Quênia [@bold2013, p. 4]. Uma parcela do desempenho de uma pessoa fica no lugar onde ela trabalhava [@huckman2006; @groysberg2008].

**Da aula.** As três listas, a divisão das licenças em motivo, conta e teste, e a ficha. Juntamos ideias de várias áreas em um formato para conversa. Não encontramos, nesta busca, um estudo que tenha medido se responder assim ajuda alguém a ser contratado.

## O debate que atravessa a aula
A discussão de fundo é se existe conhecimento geral sobre como construir sistemas ou só uma coleção de lugares. Briand e colegas apostam nos lugares, com generalização lenta [@briand2017, p. 3]. Pearl e Bareinboim apostam em uma teoria de quando se pode passar de um a outro [@pearl2014, p. 14-15].

A posição da aula é que a disputa se resolve caso a caso, pela lista das diferenças. Se você consegue escrever em que os dois lugares diferem e por que isso não importa, use o geral. Se não consegue, está diante de um lugar, e a atitude certa é perguntar.

## Perguntas em aberto
**Dá para achar em uma máquina o que só aparece em mil?** Zhu e colegas consideram a detecção ainda difícil e avisam que o método pode não valer para sistemas fora do ambiente Java [@zhu2026, p. 10]. *Como investigar:* repetir o levantamento em sistemas escritos em outra linguagem e contar que parte das falhas cabe nas mesmas categorias. *Ameaça:* os relatos públicos mostram o que alguém percebeu e quis contar.

**Que parte da experiência viaja?** A metanálise de Van Iddekinge mede quantidade e tipo, e os autores pedem cautela no uso dessas medidas em seleção [@vaniddekinge2019]. Falta saber se a **variedade** das situações vividas prevê melhor que os anos. *Como investigar:* classificar históricos por número de situações distintas e comparar com desempenho depois de um ano. *Ameaça:* só se observa quem foi contratado.

**Quando a reação das pessoas aparece?** Em 3 escolas não há sindicato; em 18 mil contratos, há. Ninguém sabe dizer de antemão em que ponto a reação começa. *Como investigar:* implantar em ondas de tamanho crescente e registrar, a cada onda, quem passou a se opor e por quê. *Ameaça:* a notícia da próxima onda já muda a atual.

## O que faria esta aula mudar de conselho
- Um estudo que mostrasse que quem promete é contratado e depois entrega tanto quanto quem ressalva.
- Evidência de que anos em sistemas grandes, medidos com cuidado, preveem bem o desempenho em sistemas grandes.
- Ferramentas que encontrem, em uma máquina e com poucos alarmes falsos, quase todas as falhas de tamanho. A terceira lista encolheria muito.

## Frases para levar
| Situação | Em vez de | Diga |
|---|---|---|
| "Funcionaria aqui?" | "Claro, é só aumentar." | "O objetivo, sim. A forma, em um ponto não: eu conferia de noite. Vocês têm uma hora em que os números param?" |
| "Você nunca viu esse volume." | "Mas aprendo rápido." | "É verdade. O que eu procuraria primeiro é o que se repete uma vez para cada máquina." |
| "Então o que você traz?" | "Muita dedicação." | "Três cuidados que não dependem do tamanho, e o motivo de cada um." |
| "Quanto tempo ficaria?" | "Uns 200 milissegundos." | "Não sei. Eu mediria com a carga de pico, e o resultado que me faria desistir é este." |
| "E se der errado?" | "Não vai dar." | "O ponto que mais me preocupa é o pedido que junta cem respostas. Eu começaria por uma parte pequena dos usuários, com volta pronta." |

Quem quiser os números por trás de cada frase tem a ficha preenchida. Ela fica com você, e não vai para o papel de Omar.

## Para a segunda-feira
1. Escolha uma prática sua de que se orgulha. Escreva por que ela dava certo e o que havia em volta que ajudava.
2. Complete "era pequeno em..." para dados, carga, máquinas, falhas ao mesmo tempo e gente. Marque onde não era tão pequeno assim.
3. Ache uma coisa no seu trabalho que se repete uma vez para cada item que cresce. Calcule com cem vezes mais.
4. Pegue o último teste que você fez. Que resultado teria mudado a decisão? Se nenhum, por que ele foi feito?
5. Pergunte a alguém de um lugar maior: "o que surpreendeu você quando cresceu?". Escute sem defender o seu.
